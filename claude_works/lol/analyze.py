# -*- coding: utf-8 -*-
"""分析: processed CSV → 集計表（Markdown）と図（PNG）。

出力:
  claude_works/reports/analysis_tables.md  自動生成の集計表（レポート本文の根拠）
  claude_works/reports/figures/*.png        図

方針:
  - 勝率は Wilson 95% 区間付き、n<10 は「参考」。リメイク・Bot・練習・チュートリアルは勝率から除外
  - スイフトは経済（10分時点のゴールドが約2倍）と試合時間が違うため、SR の表は「スイフト」と「ドラフト＋ランク」に分ける
  - 勝ち/負け比較は 15 分までの指標に限る（終了時の合計は結果でもあるため）
  - メイヘムは match-v5 では取得できない（403）ため、LCU（クライアントが保持する直近の試合。保存済みの分と統合）から。
    対面がないのでチーム内比率で評価し、同じ試合の同クラスの他プレイヤーと比べる。
    LCU のタイムラインには購入イベントが無いので、心の鋼などは終了時の所持品で判定する
  - セッション（連戦）分析は、メイヘムも見える LCU の保持範囲（in_full_window）に限定する
  - 11章（時期別の推移）と12章（信頼性）の検定は numpy と math だけで行う（置換検定、ブートストラップ、
    Fisher の正確検定、Holm 補正）。乱数シードは固定なので、同じデータなら同じ値になる
  - 13章（ダメージの届け方）は、Data Dragon の通常攻撃の射程と info（attack・magic）だけで、
    近接／遠隔・スキル型／遠隔・通常攻撃型に機械的に分ける（名前で決める例外は入れない）

使い方: uv run python claude_works/lol/analyze.py
"""
from __future__ import annotations

import math
from datetime import datetime

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from matplotlib.ticker import PercentFormatter  # noqa: E402

from common import FIGURES, PROCESSED, RAW_LCU, RAW_RIOT, REPORTS, STATIC, load_ddragon, load_json, setup_console  # noqa: E402

SR_GROUPS = ["ランク", "ドラフト", "スイフト"]
MAIN_GROUPS = ["ランク", "ドラフト", "スイフト", "メイヘム"]
EXCLUDED_GROUPS = {"Bot", "チュートリアル", "練習"}
SR_BUCKETS = [("スイフト", ["スイフト"]), ("ドラフト＋ランク", ["ドラフト", "ランク"])]
POS_JA = {"TOP": "TOP", "JUNGLE": "JG", "MIDDLE": "MID", "BOTTOM": "ADC", "UTILITY": "SUP"}
CLS_JA = {"Tank": "タンク", "Fighter": "ファイター", "Mage": "メイジ", "Assassin": "アサシン",
          "Marksman": "マークスマン", "Support": "サポート"}
HEARTSTEEL, WARMOG = 3084, 3083
MAP_MIN, MAP_MAX_X, MAP_MAX_Y = -120, 14870, 14980

# dataviz 既定パレット（ライト面）
SURFACE, INK, INK2, MUTED, GRID, AXIS = "#fcfcfb", "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7"
S1, S2, S3 = "#2a78d6", "#eb6834", "#1baf7a"

OUT: list[str] = []  # Markdown 行


# ---------------- 汎用 ----------------
def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return float("nan"), float("nan")
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return max(0.0, c - h), min(1.0, c + h)


def wr_cell(k: int, n: int) -> str:
    if n == 0:
        return "—"
    lo, hi = wilson(k, n)
    return f"{k / n * 100:.0f}% [{lo * 100:.0f}–{hi * 100:.0f}]" + ("（参考）" if n < 10 else "")


def isnan(x) -> bool:
    return x is None or (isinstance(x, float) and math.isnan(x))


def num(x, fmt: str = "{:.1f}") -> str:
    return "—" if isnan(x) else fmt.format(x)


def pct(x) -> str:
    return "—" if isnan(x) else f"{x * 100:.0f}%"


def md_table(headers: list[str], rows: list[list]) -> None:
    OUT.append("| " + " | ".join(headers) + " |")
    OUT.append("|" + "|".join("---" for _ in headers) + "|")
    for r in rows:
        OUT.append("| " + " | ".join(str(c) for c in r) + " |")
    OUT.append("")


def h(level: int, text: str) -> None:
    OUT.append("#" * level + " " + text)
    OUT.append("")


def p(text: str) -> None:
    OUT.append(text)
    OUT.append("")


def col_mean(df: pd.DataFrame, col: str):
    return df[col].mean() if col in df else float("nan")


def setup_mpl() -> None:
    names = {f.name for f in font_manager.fontManager.ttflist}
    for cand in ("Yu Gothic", "Meiryo", "MS Gothic", "Noto Sans CJK JP"):
        if cand in names:
            plt.rcParams["font.family"] = cand
            break
    plt.rcParams.update({
        "figure.facecolor": SURFACE, "axes.facecolor": SURFACE, "savefig.facecolor": SURFACE,
        "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
        "text.color": INK, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.6,
        "axes.spines.top": False, "axes.spines.right": False, "axes.axisbelow": True,
        "font.size": 10, "axes.titlesize": 12, "axes.titleweight": "bold", "axes.titlelocation": "left",
    })


def forest(ax, labels, k, n, color=S1, ref: float | None = 0.5) -> None:
    """勝率の点＋95%区間（1系列）。"""
    y = np.arange(len(labels))[::-1]
    pts = [ki / ni if ni else np.nan for ki, ni in zip(k, n)]
    lo = [wilson(ki, ni)[0] for ki, ni in zip(k, n)]
    hi = [wilson(ki, ni)[1] for ki, ni in zip(k, n)]
    if ref is not None:
        ax.axvline(ref, color=AXIS, linewidth=1, zorder=1)
    ax.hlines(y, lo, hi, color=color, linewidth=2, zorder=2)
    ax.plot(pts, y, "o", color=color, markersize=8, markeredgecolor=SURFACE, markeredgewidth=2, zorder=3)
    for yi, pi, ni in zip(y, pts, n):
        if not np.isnan(pi):
            ax.text(1.02, yi, f"{pi * 100:.0f}%（{ni}試合）", va="center", fontsize=9, color=INK2,
                    transform=ax.get_yaxis_transform())
    ax.set_yticks(y, labels)
    ax.set_xlim(0, 1)
    ax.xaxis.set_major_formatter(PercentFormatter(1.0))
    ax.grid(axis="y", visible=False)


def save(fig, name: str) -> str:
    path = FIGURES / name
    fig.savefig(path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    return f"figures/{name}"


def patch_key(s) -> tuple:
    try:
        return tuple(int(x) for x in str(s).split("."))
    except ValueError:
        return (999,)


def naive(ts: pd.Series) -> pd.Series:
    """タイムゾーン付きの時刻を、JST の壁時計のまま tz なしにする（週や日付の区切り用）。"""
    return ts.dt.tz_localize(None) if getattr(ts.dt, "tz", None) is not None else ts


# ---------------- 統計（numpy と math だけ。乱数シードは固定） ----------------
SEED = 20261122
N_PERM = 10000
N_BOOT = 5000
Z_A, Z_B = 1.959964, 0.841621  # 両側5%、検出力80%
# 前回レポート（20261120_lol_report.md。データは 11/19 まで）。この日以降の試合を「後」として比べる
REPORT_BASELINE = "2026-11-20"
# 11章の「レポートごとの期間別」: 本文レポートのデータの区切り（JST の壁時計。下限以上・上限未満）。
# 11/20 のレポートはデータが 11/19 まで。11/22 のレポートは 11/22 17:03 開始の試合（スイフト111試合目）まで。
# 11/24 のレポートは 11/24 21:41 開始の試合まで（この3期間で書いた）。
# 期間を足すと、最新の期間に試合がたまるまで、チャンプ別の表が出ない。次のレポートで要るときに足す。
# 小節の見出しと説明の文（11/20・11/22）は section_report_periods の中に書いてあるので、足すときは一緒に直す
REPORT_PERIODS = [("〜11/19", None, "2026-11-20"),
                  ("11/20〜11/22夕", "2026-11-20", "2026-11-22 17:04"),
                  ("11/22夕〜", "2026-11-22 17:04", None)]
# 11章の「11/24・11/30・12/2・12/5・12/10・12/12・12/15 のレポートの後」（11/30 追加。12/2 に 11/30、12/5 に 12/2、12/10 に 12/5、
# 12/12 に 12/10、12/15 に 12/12、12/18 に 12/15 の区切りを足した）:
# 11/24 のレポートは 11/24 21:41:19 開始の試合まで（games.csv で確認。次の試合は 11/25 00:31 開始）。
# 11/30 のレポートは 11/30 01:01:52 開始の試合まで（games.csv で確認。次の試合は 11/30 15:02 開始）。
# 12/2 のレポートは 12/2 11:57:06 開始の練習まで（games.csv で確認。集計に入る最後の試合は 12/2 00:47 開始のメイヘム。
# 次の試合は 12/2 17:57 開始）。
# 12/5 のレポートは 12/5 01:55:57 開始の試合（ソロのランク）まで（games.csv で確認。次の試合は 12/5 12:00 開始のドラフト）。
# 12/10 のレポートは 12/10 01:04:11 開始の試合（スイフト）まで（games.csv で確認。次の試合は 12/10 13:47 開始の Bot で、
# 勝率に入る次の試合は 12/10 21:41 開始のスイフト。そのため、その期間の名前は「12/10夜〜」。12/15 に「12/10夜〜12/12夕」に閉じた）。
# 12/12 のレポートは 12/12 18:21:49 開始の練習まで（games.csv で確認。勝率に入る最後の試合は 12/12 17:54 開始のスイフト。
# 次の試合は 12/12 19:39 開始のメイヘム。そのため、その期間の名前は「12/12夜〜」。12/18 に「12/12夜〜12/14夜」に閉じた）。
# 12/15 のレポートは 12/14 23:49:35 開始の練習まで（games.csv で確認。勝率に入る最後の試合は 12/14 23:07 開始のランク。
# 次の試合は 12/15 17:59 開始の練習で、勝率に入る次の試合は 12/15 18:06 開始のドラフト。そのため、最新の期間の名前は「12/15夕〜」）。
# REPORT_PERIODS の「11/22夕〜」は、11/24 以降のレポートの判定の目安（11/22 夕方からの期間も目標以下）に
# 使うので、まとめたまま残す。分けた10期間は、新しい小節（section_since_last_report）だけで使う。
# 区切りの名前は日付にした（12/2 の版までは PREV_REPORT_CUT＝11/24、LAST_REPORT_CUT＝11/30 だった）
REPORT_CUT_1124 = "2026-11-24 21:42"
REPORT_CUT_1130 = "2026-11-30 01:02"
REPORT_CUT_1202 = "2026-12-02 11:58"
REPORT_CUT_1205 = "2026-12-05 01:56"
REPORT_CUT_1210 = "2026-12-10 01:05"
REPORT_CUT_1212 = "2026-12-12 18:22"
REPORT_CUT_1215 = "2026-12-14 23:50"  # 名前はレポートの日付（12/15）。区切りの時刻は 12/14
# (レポートの日付, 区切り, そのレポートに入っている最後の試合)。小節の見出しと説明の文は、ここから作る
REPORT_CUTS = [("11/24", REPORT_CUT_1124, "11/24 21:41 開始の試合"),
               ("11/30", REPORT_CUT_1130, "11/30 01:01 開始の試合"),
               ("12/2", REPORT_CUT_1202, "12/2 11:57 開始の試合（練習）"),
               ("12/5", REPORT_CUT_1205, "12/5 01:55 開始の試合（ソロのランク）"),
               ("12/10", REPORT_CUT_1210, "12/10 01:04 開始の試合（スイフト）"),
               ("12/12", REPORT_CUT_1212, "12/12 18:21 開始の試合（練習）"),
               ("12/15", REPORT_CUT_1215, "12/14 23:49 開始の試合（練習）")]
SPLIT_PERIODS = REPORT_PERIODS[:-1] + [("11/22夕〜11/24夜", REPORT_PERIODS[-1][1], REPORT_CUT_1124),
                                       ("11/24夜〜11/30未明", REPORT_CUT_1124, REPORT_CUT_1130),
                                       ("11/30午後〜12/2昼", REPORT_CUT_1130, REPORT_CUT_1202),
                                       ("12/2夕〜12/5未明", REPORT_CUT_1202, REPORT_CUT_1205),
                                       ("12/5昼〜12/10未明", REPORT_CUT_1205, REPORT_CUT_1210),
                                       ("12/10夜〜12/12夕", REPORT_CUT_1210, REPORT_CUT_1212),
                                       ("12/12夜〜12/14夜", REPORT_CUT_1212, REPORT_CUT_1215),
                                       ("12/15夕〜", REPORT_CUT_1215, None)]
# 追跡している組み合わせ（チャンプ, ポジション, キュー）。11/24 の後はモルガナ（SUP）の方が多かったので、
# 「最新の期間で一番多い組み合わせ」を自動で選ぶと、この表が消える。そのため固定する
TRACKED_COMBO = ("シンジド", "TOP", "スイフト")
# 期間別・キュー別の連戦で、区間と p 値を出すのに要る連戦（セッション）の数。少ないと、その日の調子の違いと区別できない
MIN_SESSIONS_FOR_TEST = 5
# 11章「前と後」のメイヘム: 11/22 のレポート 4-1 で決めた、判定に使う試合数（後の、同クラスがいた試合で数える。
# 「同じ試合の同クラスとの差」の 8pt の変化を見分ける目安）。これ以上になったら差の検定を出す（12/5 に足した）
MAYHEM_JUDGE_N = 30
# 13章の「追跡」: 遠隔の見直しシート（cheatsheet_ranged_26.23.md）で、メイヘムの並べ方を今の決まり（案C）にした時刻（JST）。
# これより後のメイヘムだけを数える。11/23 版の起点は 2026-11-24 03:38 だった（近接を2つに分けて並べ方が変わったので、やり直した）
RANGE_BASELINE = "2026-11-25 19:40"
# 13章のダメージの届け方（4つ）。表の行はこの順。近接どうしの比べでは、最後の「近接・遠隔スキルなし」を基準にする
KINDS = ["遠隔・スキル型", "遠隔・通常攻撃型", "近接・遠隔スキル持ち", "近接・遠隔スキルなし"]
MELEE_BASE = "近接・遠隔スキルなし"
# 近接・遠隔スキル持ち（DD の id）。決め方は meta_notes_ranged_26.23.md の第23波「判定の基準」:
# 近接で、Q・W・E のどれかが、敵にダメージ・射程600以上・クールダウン10秒以下（どちらも最大ランク）・本人が相手のほうへ
# 移動しない。DD 16.23.1 のチャンプ別 JSON で判定し、通った技を目で確かめて直した（直した点はメタメモの判定表）。
# 新しいチャンプやパッチでの変更は入らないので、DD の版を上げたら見直す（入っていない近接は「近接・遠隔スキルなし」）
MELEE_RANGED_SKILL = frozenset({
    "Ambessa", "Belveth", "Braum", "Camille", "Chogath", "Diana", "DrMundo", "Ekko", "Evelynn", "Galio", "Gangplank",
    "Gnar", "Gragas", "Illaoi", "Irelia", "JarvanIV", "Kassadin", "Katarina", "Kayle", "Kayn", "Khazix", "Kled", "Locke",
    "Malphite", "Mordekaiser", "Naafiri", "Nilah", "Nocturne", "Nunu", "Olaf", "Ornn", "Rell", "Rengar", "Rumble",
    "Sejuani", "Shaco", "Shyvana", "Sion", "Skarner", "Sylas", "TahmKench", "Talon", "Viego", "XinZhao", "Yorick",
    "Zac", "Zed",
})


def _arr(x) -> np.ndarray:
    a = pd.to_numeric(pd.Series(list(x), dtype=object), errors="coerce").to_numpy(dtype=float)
    return a[~np.isnan(a)]


def perm_test(a, b, iters: int = N_PERM) -> tuple[float, float]:
    """平均の差（a − b）と、置換検定の両側 p 値。0/1 を渡せば勝率の差になる。"""
    a, b = _arr(a), _arr(b)
    if len(a) < 2 or len(b) < 2:
        return float("nan"), float("nan")
    obs = a.mean() - b.mean()
    pool = np.concatenate([a, b])
    rng = np.random.default_rng(SEED)
    perm = pool[np.argsort(rng.random((iters, len(pool))), axis=1)]
    d = perm[:, : len(a)].mean(axis=1) - perm[:, len(a):].mean(axis=1)
    return float(obs), float((np.sum(np.abs(d) >= abs(obs) - 1e-12) + 1) / (iters + 1))


def boot_ci_diff(a, b, iters: int = N_BOOT) -> tuple[float, float]:
    """平均の差（a − b）の95%ブートストラップ区間（パーセンタイル法）。"""
    a, b = _arr(a), _arr(b)
    if len(a) < 2 or len(b) < 2:
        return float("nan"), float("nan")
    rng = np.random.default_rng(SEED)
    d = (a[rng.integers(0, len(a), (iters, len(a)))].mean(axis=1)
         - b[rng.integers(0, len(b), (iters, len(b)))].mean(axis=1))
    lo, hi = np.percentile(d, [2.5, 97.5])
    return float(lo), float(hi)


def sign_flip_test(d, iters: int = N_PERM) -> float:
    """「平均が0」に対する符号反転検定（同じ試合の中での差）の両側 p 値。"""
    d = _arr(d)
    if len(d) < 2:
        return float("nan")
    rng = np.random.default_rng(SEED)
    m = (rng.choice([-1.0, 1.0], (iters, len(d))) * np.abs(d)).mean(axis=1)
    return float((np.sum(np.abs(m) >= abs(d.mean()) - 1e-12) + 1) / (iters + 1))


def cluster_boot_ci(values, clusters, iters: int = N_BOOT) -> tuple[float, float]:
    """連戦（セッション）単位で再標本化した、平均の95%区間。

    同じ連戦の試合は似た結果になりやすい（調子、時間帯）。試合を独立とみなす区間より広くなる。
    """
    df = pd.DataFrame({"v": pd.to_numeric(pd.Series(list(values), dtype=object), errors="coerce"),
                       "c": list(clusters)}).dropna()
    if df.empty:
        return float("nan"), float("nan")
    agg = df.groupby("c")["v"].agg(["sum", "count"])
    s, n = agg["sum"].to_numpy(float), agg["count"].to_numpy(float)
    rng = np.random.default_rng(SEED)
    idx = rng.integers(0, len(s), (iters, len(s)))
    lo, hi = np.percentile(s[idx].sum(axis=1) / n[idx].sum(axis=1), [2.5, 97.5])
    return float(lo), float(hi)


def cluster_boot_ci_diff(a, ca, b, cb, iters: int = N_BOOT) -> tuple[float, float]:
    """平均の差（a − b）の95%区間を、それぞれの群の中で連戦（セッション）単位に再標本化して求める。"""
    def prep(vals, cl):
        df = pd.DataFrame({"v": pd.to_numeric(pd.Series(list(vals), dtype=object), errors="coerce"), "c": list(cl)}).dropna()
        agg = df.groupby("c")["v"].agg(["sum", "count"])
        return agg["sum"].to_numpy(float), agg["count"].to_numpy(float)

    sa, na = prep(a, ca)
    sb, nb = prep(b, cb)
    if len(sa) < 2 or len(sb) < 2:
        return float("nan"), float("nan")
    rng = np.random.default_rng(SEED)
    ia = rng.integers(0, len(sa), (iters, len(sa)))
    ib = rng.integers(0, len(sb), (iters, len(sb)))
    d = sa[ia].sum(axis=1) / na[ia].sum(axis=1) - sb[ib].sum(axis=1) / nb[ib].sum(axis=1)
    lo, hi = np.percentile(d, [2.5, 97.5])
    return float(lo), float(hi)


def fisher_exact(a: int, b: int, c: int, d: int) -> float:
    """2×2 表 [[a, b], [c, d]] の Fisher の正確検定（両側）。"""
    n, r1, c1 = a + b + c + d, a + b, a + c
    lo, hi = max(0, c1 - (n - r1)), min(r1, c1)
    total = math.comb(n, c1)
    probs = {x: math.comb(r1, x) * math.comb(n - r1, c1 - x) / total for x in range(lo, hi + 1)}
    p0 = probs[a]
    return min(1.0, sum(q for q in probs.values() if q <= p0 * (1 + 1e-7)))


def holm(pvals: list[float]) -> list[float]:
    """Holm 法で補正した p 値（NaN はそのまま）。たくさん検定すると、偶然の「有意」が混ざるのを抑える。"""
    idx = sorted((i for i, q in enumerate(pvals) if not isnan(q)), key=lambda i: pvals[i])
    adj = [float("nan")] * len(pvals)
    running = 0.0
    for rank, i in enumerate(idx):
        running = max(running, min(1.0, (len(idx) - rank) * pvals[i]))
        adj[i] = running
    return adj


def n_two_props(p1: float, p2: float) -> int:
    """勝率 p1 と p2 を見分けるのに要る、1群あたりの試合数（両側5%、検出力80%）。"""
    pbar = (p1 + p2) / 2
    top = (Z_A * math.sqrt(2 * pbar * (1 - pbar)) + Z_B * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2
    return math.ceil(top / (p1 - p2) ** 2)


def n_two_means(sd: float, delta: float) -> int:
    """平均の差 delta を見分けるのに要る、1群あたりの試合数（両側5%、検出力80%、正規近似）。"""
    return math.ceil(2 * ((Z_A + Z_B) * sd / delta) ** 2)


def trend_test(y, iters: int = N_PERM) -> tuple[float, float, int]:
    """時刻順に並べた指標 y について、試合の順番との順位相関（Spearman）と、置換検定の両側 p 値。"""
    yv = pd.to_numeric(pd.Series(list(y), dtype=object), errors="coerce")
    x = pd.Series(np.arange(len(yv)), dtype=float)[yv.notna().to_numpy()]
    yv = yv.dropna()
    if len(yv) < 5:
        return float("nan"), float("nan"), len(yv)
    xr = np.array(x.rank(), dtype=float)  # コピー（pandas の copy-on-write で読み取り専用になるのを避ける）
    yr = np.array(yv.rank(), dtype=float)
    xr -= xr.mean()
    yr -= yr.mean()
    den = math.sqrt(float((xr ** 2).sum() * (yr ** 2).sum()))
    if den == 0:
        return float("nan"), float("nan"), len(yv)
    r = float((xr * yr).sum() / den)
    rng = np.random.default_rng(SEED)
    rp = (yr[np.argsort(rng.random((iters, len(yr))), axis=1)] @ xr) / den
    return r, float((np.sum(np.abs(rp) >= abs(r) - 1e-12) + 1) / (iters + 1)), len(yv)


def pfmt(q) -> str:
    return "—" if isnan(q) else ("<0.001" if q < 0.001 else f"{q:.3f}")


def verdict(p_raw, p_adj) -> str:
    if isnan(p_raw):
        return "—"
    if not isnan(p_adj) and p_adj < 0.05:
        return "✅ 偶然とは考えにくい"
    if p_raw < 0.10:
        return "△ 向きはあるが確かではない"
    return "❌ 偶然の範囲"


# ---------------- 読み込み ----------------
def load() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    g = pd.read_csv(PROCESSED / "games.csv", encoding="utf-8-sig", parse_dates=["start_ts"], dtype={"patch": str})
    tf = pd.read_csv(PROCESSED / "timeline_features.csv", encoding="utf-8-sig")
    g = g.merge(tf, on="match_id", how="left").copy()
    parts = pd.read_csv(PROCESSED / "participants.csv", encoding="utf-8-sig")
    deaths = pd.read_csv(PROCESSED / "deaths.csv", encoding="utf-8-sig")
    g["pos_ja"] = g["position"].fillna("").map(lambda x: POS_JA.get(x, "-"))
    for c in ("remake", "win", "is_tank", "in_full_window"):
        g[c] = g[c].astype(bool)
    return g, parts, deaths


def valid(g: pd.DataFrame) -> pd.DataFrame:
    return g[(~g["remake"]) & (~g["queue_group"].isin(EXCLUDED_GROUPS))]


def mark_me(parts: pd.DataFrame, games: pd.DataFrame) -> pd.DataFrame:
    """participants に is_me と分あたり指標を付ける（games に含まれる試合だけ）。"""
    me_keys = set(zip(games["match_id"], games["participant_id"]))
    pp = parts[parts["match_id"].isin(games["match_id"])].copy()
    pp["is_me"] = [(m, pid) in me_keys for m, pid in zip(pp["match_id"], pp["participant_id"])]
    pp["mins"] = pp["duration_s"] / 60
    pp["cs_per_min"] = pp["cs"] / pp["mins"]
    pp["deaths_per_10min"] = pp["deaths"] / (pp["mins"] / 10)
    pp["vision_per_min"] = pp["vision"] / pp["mins"]
    pp["dmg_per_min"] = pp["dmg_champ"] / pp["mins"]
    pp["kda"] = (pp["kills"] + pp["assists"]) / pp["deaths"].clip(lower=1)
    return pp


# ---------------- 各セクション ----------------
def section_overview(g: pd.DataFrame) -> None:
    h(2, "1. データ概要")
    start, end = g["start_ts"].min(), g["start_ts"].max()
    p(f"- 期間: {start:%Y-%m-%d} 〜 {end:%Y-%m-%d}（全{len(g)}試合、うちリメイク{int(g['remake'].sum())}試合）")
    p("- 取得元: メイヘム以外は Riot API（match-v5）。メイヘムは match-v5 で取得できない（403）ため、"
      "クライアント（LCU）が保持する直近の試合から取得（保存済みの分と統合） → **メイヘムは "
      f"{g.loc[g['queue_group'] == 'メイヘム', 'start_ts'].min():%m/%d}〜 の分のみ**")
    p(f"- パッチ: {', '.join(f'{k}: {v}試合' for k, v in g['patch'].value_counts().sort_index().items())}")
    rows = []
    v = valid(g)
    for grp, sub in g.groupby("queue_group"):
        vs = v[v["queue_group"] == grp]
        k, n = int(vs["win"].sum()), len(vs)
        top = ", ".join(f"{c}({m})" for c, m in sub["champion"].value_counts().head(4).items())
        rows.append([grp, len(sub), f"{k}-{n - k}" if n else "—", wr_cell(k, n) if n else "（勝率対象外）",
                     num(sub["duration_min"].mean(), "{:.1f}分"), top])
    order = {k: i for i, k in enumerate(MAIN_GROUPS)}
    rows.sort(key=lambda r: order.get(r[0], 99))
    md_table(["分類", "試合", "勝-敗", "勝率 [95%区間]", "平均時間", "主なチャンプ(試合)"], rows)


def section_queue_figure(g: pd.DataFrame) -> None:
    v = valid(g)
    labels, k, n = [], [], []
    for grp in MAIN_GROUPS:
        sub = v[v["queue_group"] == grp]
        if len(sub):
            labels.append(grp)
            k.append(int(sub["win"].sum()))
            n.append(len(sub))
    fig, ax = plt.subplots(figsize=(7.5, 0.55 * len(labels) + 1.2))
    forest(ax, labels, k, n)
    ax.set_title("キュー別の勝率（点=勝率、線=95%区間、縦線=50%）")
    p(f"![キュー別勝率]({save(fig, 'queue_winrate.png')})")


def section_champions(g: pd.DataFrame) -> None:
    h(2, "2. キュー × チャンピオン")
    v = valid(g)
    for grp in MAIN_GROUPS:
        sub = v[v["queue_group"] == grp]
        if sub.empty:
            p(f"**{grp}**: データなし")
            continue
        h(3, grp)
        rows = []
        for champ, s in sorted(sub.groupby("champion"), key=lambda kv: -len(kv[1])):
            k, n = int(s["win"].sum()), len(s)
            pos = "/".join(s["pos_ja"].value_counts().index[:2]) if grp != "メイヘム" else CLS_JA.get(s["cls"].iloc[0], s["cls"].iloc[0])
            rows.append([champ, pos, n, wr_cell(k, n), num(s["kda"].mean(), "{:.2f}"),
                         num(s["deaths_per_10min"].mean(), "{:.2f}"), num(s["cs_per_min"].mean()),
                         num(s["dmg_per_min"].mean(), "{:.0f}"), pct(s["dmg_share"].mean()), pct(s["tank_share"].mean())])
        md_table(["チャンプ", "ポジション/クラス", "試合", "勝率 [95%区間]", "KDA", "デス/10分", "CS/分", "ダメージ/分",
                  "チーム内ダメージ比率", "チーム内被ダメ比率"], rows)


def section_positions(g: pd.DataFrame) -> None:
    h(2, "3. サモナーズリフトのポジション別")
    v = valid(g)
    for bucket, groups in SR_BUCKETS:
        sr = v[v["queue_group"].isin(groups)]
        if sr.empty:
            continue
        h(3, bucket)
        rows = []
        for pos, s in sorted(sr.groupby("pos_ja"), key=lambda kv: -len(kv[1])):
            k, n = int(s["win"].sum()), len(s)
            champs = ", ".join(f"{c}({m})" for c, m in s["champion"].value_counts().head(4).items())
            rows.append([pos, n, wr_cell(k, n), num(s["cs_per_min"].mean()), num(s["deaths_per_10min"].mean(), "{:.2f}"),
                         pct(s["kp_calc"].mean()), champs])
        md_table(["ポジション", "試合", "勝率 [95%区間]", "CS/分", "デス/10分", "キル関与率", "チャンプ"], rows)


# 3章「同じ試合の同ポジション」の指標。ADC と SUP の行は 11/30 に足した（11/24 の後に SUP の試合が増えたため）。
# SUP は、CS と建物へのダメージの代わりに、キル関与率とワードの数を並べる（"%" は割合で表示）
LOBBY_POSITIONS = ["TOP", "JUNGLE", "MIDDLE", "BOTTOM", "UTILITY"]
LOBBY_METRICS = [("CS/分", "cs_per_min", "{:.1f}"), ("デス/10分", "deaths_per_10min", "{:.2f}"),
                 ("視界スコア/分", "vision_per_min", "{:.2f}"), ("ダメージ/分", "dmg_per_min", "{:.0f}"),
                 ("コントロールワード購入/試合", "control_wards_bought", "{:.1f}"),
                 ("建物へのダメージ/試合", "dmg_buildings", "{:.0f}")]
LOBBY_METRICS_SUP = [("デス/10分", "deaths_per_10min", "{:.2f}"), ("キル関与率", "kp_calc", "%"),
                     ("視界スコア/分", "vision_per_min", "{:.2f}"), ("ワード設置/試合", "wards_placed", "{:.1f}"),
                     ("ワード破壊/試合", "wards_killed", "{:.1f}"),
                     ("コントロールワード購入/試合", "control_wards_bought", "{:.1f}"),
                     ("ダメージ/分", "dmg_per_min", "{:.0f}")]


def lobby_benchmark(parts: pd.DataFrame, g: pd.DataFrame) -> None:
    """同じ試合・同じポジションの他プレイヤーとの比較（同じ実力帯の基準として使う）。"""
    h(3, "同じ試合の同ポジション（自分以外の9人中の該当者）との比較")
    p("- SUP は、CS と建物へのダメージの代わりに、キル関与率とワードの数を並べる（ADC と SUP の行は 11/30 から）。"
      "試合終了時の値なので、勝敗の影響を含む。")
    v = valid(g)
    rows = []
    for bucket, groups in SR_BUCKETS:
        sr = v[v["queue_group"].isin(groups)]
        if sr.empty:
            continue
        pp = mark_me(parts, sr)
        for pos in LOBBY_POSITIONS:
            mine = pp[pp["is_me"] & (pp["position"] == pos)]
            others = pp[(~pp["is_me"]) & (pp["position"] == pos)]
            if mine.empty:
                continue
            for label, col, fmt in (LOBBY_METRICS_SUP if pos == "UTILITY" else LOBBY_METRICS):
                if fmt == "%":
                    a, b = pct(mine[col].mean()), pct(others[col].mean())
                else:
                    a, b = num(mine[col].mean(), fmt), num(others[col].mean(), fmt)
                rows.append([bucket, POS_JA[pos], label, a, b, len(mine), len(others)])
    md_table(["キュー", "ポジション", "指標", "自分（平均）", "同じ試合の同ポジ（平均）", "自分n", "比較n"], rows)


def section_early(g: pd.DataFrame) -> None:
    h(2, "4. 序盤（〜15分）の指標：タイムラインから")
    v = valid(g)
    for bucket, groups in SR_BUCKETS:
        sr = v[v["queue_group"].isin(groups) & v["cs_10"].notna()]
        if sr.empty:
            continue
        h(3, f"{bucket}：チャンピオン別")
        rows = []
        for champ, s in sorted(sr.groupby("champion"), key=lambda kv: -len(kv[1])):
            rows.append([champ, len(s), num(s["cs_10"].mean()), num(col_mean(s, "cs_diff_10"), "{:+.1f}"),
                         num(col_mean(s, "gold_diff_10"), "{:+.0f}"), num(col_mean(s, "gold_diff_15"), "{:+.0f}"),
                         num(col_mean(s, "xp_diff_15"), "{:+.0f}"), num(s["deaths_before_14"].mean(), "{:.2f}"),
                         num(s["first_death_min"].median(), "{:.1f}分"), num(s["solo_deaths_to_opp_before_15"].mean(), "{:.2f}"),
                         num(s["wards_placed_before_15"].mean()), num(s["control_wards_before_15"].mean(), "{:.2f}")])
        md_table(["チャンプ", "試合", "CS@10", "対面CS差@10", "対面ゴールド差@10", "対面ゴールド差@15", "対面XP差@15",
                  "14分前デス", "初デス(中央値)", "対面へのソロデス(15分前)", "ワード設置(15分前)", "Cワード購入(15分前)"], rows)

        h(3, f"{bucket}：勝ち試合と負け試合の差（15分までの指標のみ）")
        metrics = [("CS@10", "cs_10", "{:.1f}"), ("対面CS差@10", "cs_diff_10", "{:+.1f}"),
                   ("対面ゴールド差@10", "gold_diff_10", "{:+.0f}"), ("対面ゴールド差@15", "gold_diff_15", "{:+.0f}"),
                   ("対面XP差@15", "xp_diff_15", "{:+.0f}"), ("10分前デス", "deaths_before_10", "{:.2f}"),
                   ("14分前デス", "deaths_before_14", "{:.2f}"), ("15分前キル", "kills_before_15", "{:.2f}"),
                   ("15分前アシスト", "assists_before_15", "{:.2f}"), ("ワード設置(15分前)", "wards_placed_before_15", "{:.1f}")]
        w, l = sr[sr["win"]], sr[~sr["win"]]
        rows = [[label, num(col_mean(w, col), fmt), num(col_mean(l, col), fmt), len(w), len(l)]
                for label, col, fmt in metrics if col in sr]
        md_table(["指標（平均）", "勝ち試合", "負け試合", "勝ちn", "負けn"], rows)


def section_deaths_map(g: pd.DataFrame, deaths: pd.DataFrame) -> None:
    d = deaths.merge(g[["match_id", "team_id", "remake"]], on="match_id", how="left")
    d = d[d["queue_group"].isin(SR_GROUPS) & (~d["remake"].astype(bool)) & d["x"].notna()].copy()
    if d.empty:
        return
    h(3, "デス位置（SR・自陣を左下にそろえて表示）")
    # 赤チームの試合は「反対角線」で反転する（x' = S - y, y' = S - x）。
    # 点対称だと TOP と BOT のレーンが入れ替わってしまうため。この反転なら自陣=左下・TOPレーン=左辺と上辺のまま。
    red = d["team_id"] == 200
    s_ = MAP_MIN + MAP_MAX_X
    rx, ry = d.loc[red, "x"].copy(), d.loc[red, "y"].copy()
    d.loc[red, "x"] = s_ - ry
    d.loc[red, "y"] = s_ - rx
    d["early"] = d["time_min"] < 14
    img = plt.imread(STATIC / "map11.png")
    fig, axes = plt.subplots(1, 2, figsize=(11, 5.8))
    rows = []
    for ax, (bucket, groups) in zip(axes, SR_BUCKETS):
        x = d[d["queue_group"].isin(groups)]
        ax.imshow(img, extent=(MAP_MIN, MAP_MAX_X, MAP_MIN, MAP_MAX_Y), alpha=0.55)
        late, early = x[~x["early"]], x[x["early"]]
        ax.scatter(late["x"], late["y"], s=40, color=S1, edgecolor=SURFACE, linewidth=1.5,
                   label=f"14分以降（{len(late)}）", zorder=3)
        ax.scatter(early["x"], early["y"], s=40, color=S2, edgecolor=SURFACE, linewidth=1.5,
                   label=f"14分より前（{len(early)}）", zorder=4)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.grid(False)
        for s in ax.spines.values():
            s.set_visible(False)
        ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.01), ncol=2, frameon=False, fontsize=9)
        n_games = g[g["queue_group"].isin(groups) & ~g["remake"]].shape[0]
        ax.set_title(f"{bucket}（{n_games}試合のデス）")
        # (x+y)/2 で3分割。TOPレーンでは、自分の外側タワー（約5700）と敵の外側タワー（約9100）の位置にほぼ一致する
        diag = (x["x"] + x["y"]) / 2
        z_own, z_mid, z_enemy = "自陣側（自分の外側タワーより後ろ）", "レーン中央付近（両外側タワーの間）", "敵陣側（敵の外側タワーより奥）"
        zone = np.where(diag < 5800, z_own, np.where(diag > 9000, z_enemy, z_mid))
        for z in [z_own, z_mid, z_enemy]:
            mask = zone == z
            rows.append([bucket, z, int(mask.sum()), int((mask & x["early"].to_numpy()).sum())])
    fig.suptitle("デス位置（自陣＝左下、敵陣＝右上。TOPレーン＝左辺〜上辺、BOTレーン＝下辺〜右辺）",
                 x=0.01, ha="left", fontweight="bold")
    p(f"![デス位置]({save(fig, 'deaths_map.png')})")
    md_table(["キュー", "エリア（マップ対角線で3分割。TOPレーン基準の目安）", "デス数", "うち14分前"], rows)
    kc = d[d["early"]]["killer"].value_counts().head(8)
    if len(kc):
        p("14分前のデスのキラー上位（SR全体）: " + ", ".join(f"{k}({v})" for k, v in kc.items()))


def section_matchups(g: pd.DataFrame) -> None:
    h(2, "5. TOP のマッチアップ（自分のチャンプ別）")
    v = valid(g)
    for bucket, groups in SR_BUCKETS:
        top = v[v["queue_group"].isin(groups) & (v["position"] == "TOP") & v["opp_champion"].notna()]
        for champ, s in sorted(top.groupby("champion"), key=lambda kv: -len(kv[1])):
            if len(s) < 2:
                continue
            h(3, f"{bucket}：{champ}（{len(s)}試合）")
            rows = []
            for opp, o in sorted(s.groupby("opp_champion"), key=lambda kv: (-len(kv[1]), kv[0])):
                rng = "遠" if str(o["opp_is_ranged"].iloc[0]) == "True" else "近"
                rows.append([opp, f"{rng}/{o['opp_dmg_type'].iloc[0]}", len(o), f"{int(o['win'].sum())}-{int((~o['win']).sum())}",
                             num(col_mean(o, "gold_diff_10"), "{:+.0f}"), num(col_mean(o, "gold_diff_15"), "{:+.0f}"),
                             num(o["solo_deaths_to_opp_before_15"].sum(), "{:.0f}")])
            md_table(["対面", "遠近/ダメージ", "試合", "勝-敗", "ゴールド差@10", "ゴールド差@15", "対面へのソロデス計(15分前)"], rows)
            agg = []
            rng_s = s["opp_is_ranged"].astype(str)
            for label, mask in [("対面が遠距離", rng_s == "True"), ("対面が近接", rng_s == "False"),
                                ("対面がAP寄り", s["opp_dmg_type"] == "AP"), ("対面がAD寄り", s["opp_dmg_type"] == "AD")]:
                x = s[mask]
                agg.append([label, len(x), wr_cell(int(x["win"].sum()), len(x)) if len(x) else "—",
                            num(col_mean(x, "gold_diff_15"), "{:+.0f}")])
            md_table(["対面の属性", "試合", "勝率 [95%区間]", "ゴールド差@15（平均）"], agg)


def counts_with_wr(s: pd.DataFrame, col: str, top: int = 5) -> str:
    out = []
    for val, x in sorted(s.groupby(col), key=lambda kv: -len(kv[1]))[:top]:
        if isnan(val) or val == "":
            continue
        out.append(f"{val}: {len(x)}試合 {int(x['win'].sum())}勝")
    return "<br>".join(out) if out else "—"


def section_builds(g: pd.DataFrame) -> None:
    h(2, "6. ビルド・ルーン・スペル・スキル順の使用状況（SR）")
    p("※ 試合数が少ないため勝率比較は参考。推奨はレポート本文で 26.23 の外部統計と並べて示す。"
      "完成時刻はスイフトの方が早い（経済が違う）ため分けて表示。")
    v = valid(g)
    sr = v[v["queue_group"].isin(SR_GROUPS)]
    rows = []
    for champ, s in sorted(sr.groupby("champion"), key=lambda kv: -len(kv[1])):
        if len(s) < 3:
            continue
        t_sw = s[s["queue_group"] == "スイフト"]["item1_min"].median()
        t_dr = s[s["queue_group"] != "スイフト"]["item1_min"].median()
        rows.append([f"{champ}（{len(s)}）", counts_with_wr(s, "keystone"), counts_with_wr(s, "secondary_tree", 3),
                     counts_with_wr(s, "spells"), counts_with_wr(s, "item1"),
                     f"{num(t_sw, '{:.1f}分')} / {num(t_dr, '{:.1f}分')}",
                     counts_with_wr(s, "boots", 3), counts_with_wr(s, "skill_max_order", 3), counts_with_wr(s, "first_buy", 3)])
    md_table(["チャンプ（試合）", "キーストーン", "サブツリー", "スペル", "最初の完成アイテム",
              "完成時刻 中央値（スイフト / ドラフト＋ランク）", "靴", "スキル上げ順", "初期購入"], rows)


def section_sessions(g: pd.DataFrame) -> None:
    v = valid(g)
    v = v[v["queue_group"].isin(MAIN_GROUPS) & v["in_full_window"]]
    h(2, "7. 連戦・時間帯（メイヘムも見える期間のみ）")
    if v.empty:
        p("データなし")
        return
    p(f"対象: {v['start_ts'].min():%m/%d %H:%M}〜{v['start_ts'].max():%m/%d %H:%M} の {len(v)}試合"
      "（ランク/ドラフト/スイフト/メイヘム。これより前はメイヘムの記録が取れないため除外）")
    idx = v["game_in_session"].clip(upper=4).map({1: "1戦目", 2: "2戦目", 3: "3戦目", 4: "4戦目以降"})
    rows, labels, k, n = [], [], [], []
    for lab in ["1戦目", "2戦目", "3戦目", "4戦目以降"]:
        x = v[idx == lab]
        rows.append([lab, len(x), wr_cell(int(x["win"].sum()), len(x)) if len(x) else "—"])
        if len(x):
            labels.append(lab)
            k.append(int(x["win"].sum()))
            n.append(len(x))
    for lab, key in [("直前の試合で負けた後", "負け"), ("直前の試合で勝った後", "勝ち")]:
        x = v[v["prev_result_in_session"] == key]
        rows.append([lab, len(x), wr_cell(int(x["win"].sum()), len(x)) if len(x) else "—"])
        if len(x):
            labels.append(lab)
            k.append(int(x["win"].sum()))
            n.append(len(x))
    md_table(["条件", "試合", "勝率 [95%区間]"], rows)
    n_sessions = v["session_id"].nunique()
    p(f"セッション数（45分以上空いたら区切り）: {n_sessions}、1セッション平均 {len(v) / max(1, n_sessions):.1f}試合、"
      f"最長 {int(v.groupby('session_id').size().max())}試合")
    if labels:
        fig, ax = plt.subplots(figsize=(7.5, 0.55 * len(labels) + 1.2))
        forest(ax, labels, k, n)
        ax.set_title(f"連戦の何戦目か・直前の結果と勝率（{v['start_ts'].min():%m/%d}〜）")
        p(f"![連戦と勝率]({save(fig, 'session_winrate.png')})")
    rows = []
    for lo, hi, lab in [(0, 6, "0–6時"), (6, 12, "6–12時"), (12, 18, "12–18時"), (18, 22, "18–22時"), (22, 24, "22–24時")]:
        x = v[(v["hour"] >= lo) & (v["hour"] < hi)]
        if len(x):
            rows.append([lab, len(x), wr_cell(int(x["win"].sum()), len(x))])
    md_table(["時間帯(JST)", "試合", "勝率 [95%区間]"], rows)
    section_sessions_by_queue(v, g)


SESSION_QUEUE_BUCKETS = [("スイフト", ["スイフト"]), ("ドラフト＋ランク", ["ドラフト", "ランク"]), ("メイヘム", ["メイヘム"])]


def section_sessions_by_queue(v: pd.DataFrame, g: pd.DataFrame) -> None:
    """7章の追加: 連戦の影響を、キューを分けて見る（上の表は、4戦目以降の多くがメイヘムで、キューが混ざっている）。

    v は7章の対象（LCU の保持範囲・主な4キュー・リメイク除外）。g は全試合（連戦の開始時刻を、Bot・練習も含めて取る）。
    検定は1キューに1つだけ、前もって決めたもの（1〜3戦目 と 4戦目以降）。両方を含む連戦ごとに差を出し、
    連戦を単位に符号反転検定する（同じ連戦の試合は似た結果になりやすいため、試合単位では甘くなる）。
    """
    h(3, "キュー別の連戦")
    p("- 上の表はキューが混ざっている（4戦目以降の多くがメイヘムで、メイヘムはもともと勝率が低い）。キューごとに分けた。")
    p("- 何戦目か: 上の表と同じく、キューをまたいで数える（Bot・練習は数えない）。"
      "連戦の開始からの時間: その連戦の最初の試合（Bot・練習を含む）の開始から、その試合の開始まで。")
    p(f"- 検定は、1キューにつき前もって決めた1つだけ（「1〜3戦目」と「4戦目以降」）。両方を含む連戦ごとに"
      "「4戦目以降の勝率 − 1〜3戦目の勝率」を出し、その平均を、連戦を単位にした符号反転検定で調べた。"
      f"補正なしの検定なので、p<0.05 でも「△ まで」とする。両方を含む連戦が{MIN_SESSIONS_FOR_TEST}未満のキューは判定しない。")
    if v.empty:
        p("データなし")
        return
    sess_start = naive(g.groupby("session_id")["start_ts"].min())
    hrs = (naive(v["start_ts"]) - v["session_id"].map(sess_start)).dt.total_seconds() / 3600
    idx = v["game_in_session"]
    conds = [("1〜3戦目", idx <= 3), ("4〜6戦目", (idx >= 4) & (idx <= 6)), ("7戦目以降", idx >= 7),
             ("開始から2時間未満", hrs < 2), ("開始から2〜4時間", (hrs >= 2) & (hrs < 4)), ("開始から4時間以上", hrs >= 4)]
    rows = []
    for name, groups in SESSION_QUEUE_BUCKETS:
        in_q = v["queue_group"].isin(groups)
        if not in_q.any():
            continue
        for lab, mask in conds:
            x = v[in_q & mask]
            rows.append([name, lab, len(x), wr_cell(int(x["win"].sum()), len(x)), x["session_id"].nunique()])
    md_table(["キュー", "条件", "試合", "勝率 [95%区間]", "連戦の数"], rows)

    rows = []
    for name, groups in SESSION_QUEUE_BUCKETS:
        x = v[v["queue_group"].isin(groups)]
        if x.empty:
            continue
        early, late = x[x["game_in_session"] <= 3], x[x["game_in_session"] >= 4]
        both = sorted(set(early["session_id"]) & set(late["session_id"]))
        if not both:
            rows.append([name, 0, "—", "—", "—", "—", "—", "— 連戦が少なく判定できない（参考）"])
            continue
        e, l = early[early["session_id"].isin(both)], late[late["session_id"].isin(both)]
        d = (l.groupby("session_id")["win"].mean() - e.groupby("session_id")["win"].mean()).astype(float)
        q = sign_flip_test(d)
        size = x[x["session_id"].isin(both)].groupby("session_id").size()
        big = size.idxmax()
        d_ex = d.drop(big)
        big_day = x.loc[x["session_id"] == big, "start_ts"].min()
        ex_cell = (f"{num(d_ex.mean() * 100, '{:+.0f}pt')}（{big_day:%m/%d} の {int(size[big])}試合を除く）"
                   if len(d_ex) else "—")
        if len(both) < MIN_SESSIONS_FOR_TEST:
            judge = "— 連戦が少なく判定できない（参考）"
        elif not isnan(q) and q < 0.10:
            judge = "△ 向きはあるが確かではない"
        else:
            judge = "❌ 偶然の範囲"
        rows.append([name, len(both), wr_cell(int(e["win"].sum()), len(e)), wr_cell(int(l["win"].sum()), len(l)),
                     num(d.mean() * 100, "{:+.0f}pt"), pfmt(q), ex_cell, judge])
    md_table(["キュー", "両方を含む連戦", "1〜3戦目の勝率（その連戦の試合）", "4戦目以降の勝率（同）",
              "連戦ごとの差の平均（後 − 前）", "p値（符号反転・連戦単位）", "一番大きい連戦を除いた差", "判定"], rows)


def section_duration(g: pd.DataFrame) -> None:
    h(2, "8. 試合時間と勝率（SR）")
    v = valid(g)
    rows = []
    for grp in SR_GROUPS:
        s = v[v["queue_group"] == grp]
        for lo, hi in [(0, 20), (20, 25), (25, 30), (30, 35), (35, 99)]:
            x = s[(s["duration_min"] >= lo) & (s["duration_min"] < hi)]
            if len(x):
                rows.append([grp, f"{lo}–{hi if hi < 99 else ''}分", len(x), wr_cell(int(x["win"].sum()), len(x)),
                             int(x["surrender"].sum())])
    md_table(["キュー", "試合時間", "試合", "勝率 [95%区間]", "降参で終了"], rows)


def section_mayhem(g: pd.DataFrame, parts: pd.DataFrame) -> None:
    h(2, "9. メイヘム（LCU から取得した分）")
    v = valid(g)
    m = v[v["queue_group"] == "メイヘム"].copy()
    if m.empty:
        p("データなし")
        return
    k = int(m["win"].sum())
    p(f"対象: {m['start_ts'].min():%m/%d}〜{m['start_ts'].max():%m/%d} の {len(m)}試合　勝率 {wr_cell(k, len(m))}")

    h(3, "クラス別（自分が使ったチャンプの主クラス）")
    rows = []
    for cls, s in sorted(m.groupby("cls"), key=lambda kv: -len(kv[1])):
        rows.append([CLS_JA.get(cls, cls), len(s), wr_cell(int(s["win"].sum()), len(s)), pct(s["dmg_share"].mean()),
                     pct(s["tank_share"].mean()), num(s["deaths_per_10min"].mean(), "{:.2f}"),
                     ", ".join(s["champion"].value_counts().head(5).index)])
    md_table(["クラス", "試合", "勝率 [95%区間]", "ダメージ比率", "被ダメ+軽減比率", "デス/10分", "チャンプ"], rows)

    # ロビー基準: 同じ試合の同クラスの他プレイヤー
    pp = mark_me(parts, m)
    h(3, "同じ試合の同クラスの他プレイヤーとの比較（ロビー基準）")
    p("比率はチーム内（5人）での割合。5人均等なら20%。他プレイヤーは両チームの同クラス全員。")
    rows = []
    for cls in m["cls"].value_counts().index:
        mine = pp[pp["is_me"] & (pp["cls"] == cls)]
        others = pp[(~pp["is_me"]) & (pp["cls"] == cls)]
        if mine.empty:
            continue
        rows.append([CLS_JA.get(cls, cls), len(mine), len(others),
                     f"{pct(mine['dmg_share'].mean())} / {pct(others['dmg_share'].mean())}",
                     f"{pct(mine['tank_share'].mean())} / {pct(others['tank_share'].mean())}",
                     f"{num(mine['deaths_per_10min'].mean(), '{:.2f}')} / {num(others['deaths_per_10min'].mean(), '{:.2f}')}",
                     f"{num(mine['kda'].mean(), '{:.2f}')} / {num(others['kda'].mean(), '{:.2f}')}",
                     f"{pct(mine['win'].mean())} / {pct(others['win'].mean())}"])
    md_table(["クラス", "自分n", "他n", "ダメージ比率（自分/他）", "被ダメ+軽減比率（自分/他）", "デス/10分（自分/他）",
              "KDA（自分/他）", "勝率（自分/他）"], rows)

    # タンク（Tank タグを含む）の試合
    h(3, "タンク系（Tank タグを含む）チャンプの試合")
    tank_me = pp[pp["is_me"] & (pp["is_tank"] == True)]  # noqa: E712
    tank_ot = pp[(~pp["is_me"]) & (pp["is_tank"] == True)]  # noqa: E712
    hs = m["item_ids_final"].fillna("").astype(str).str.split().apply(lambda xs: str(HEARTSTEEL) in xs)
    wm = m["item_ids_final"].fillna("").astype(str).str.split().apply(lambda xs: str(WARMOG) in xs)
    tk = m["is_tank"]
    p(f"- 自分のタンク系 {int(tk.sum())}試合のうち、終了時に心の鋼あり {int((hs & tk).sum())}・なし {int((~hs & tk).sum())}"
      f"（ワーモグも持っていたのは {int((hs & wm & tk).sum())}）。"
      "「なし」が少なすぎるため、心の鋼の有無での比較は行わず、同じ試合の他のタンクと比べる。")
    p(f"- タンク系以外のチャンプで心の鋼を買った試合: {int((hs & ~tk).sum())}／{int((~tk).sum())}"
      f"（{', '.join(m.loc[hs & ~tk, 'champion'].value_counts().head(8).index)}）")
    rows = []
    for label, x in [("自分（タンク系）", tank_me), ("同じ試合の他のタンク系", tank_ot)]:
        rows.append([label, len(x), pct(x["win"].mean()), num(x["dmg_per_min"].mean(), "{:.0f}"), pct(x["dmg_share"].mean()),
                     pct(x["tank_share"].mean()), num(x["deaths_per_10min"].mean(), "{:.2f}"), num(x["kda"].mean(), "{:.2f}")])
    md_table(["", "試合", "勝率", "ダメージ/分", "ダメージ比率", "被ダメ+軽減比率", "デス/10分", "KDA"], rows)
    section_mayhem_figure(tank_me, tank_ot)

    aug = m["augments"].fillna("").astype(str)
    cb = aug.str.contains("聖体")
    p(f"- 「聖体」（体力+1250・与ダメージ−10%）を選んだ試合: {int(cb.sum())}／{len(m)}"
      f"（そのときのダメージ比率 平均 {pct(m.loc[cb, 'dmg_share'].mean())}、選ばなかった試合 {pct(m.loc[~cb, 'dmg_share'].mean())}。参考値）")

    h(3, "チャンプ別（メイヘム）")
    rows = []
    for champ, s in sorted(m.groupby("champion"), key=lambda kv: -len(kv[1])):
        rows.append([champ, CLS_JA.get(s["cls"].iloc[0], s["cls"].iloc[0]), len(s), f"{int(s['win'].sum())}-{int((~s['win']).sum())}",
                     pct(s["dmg_share"].mean()), pct(s["tank_share"].mean()), num(s["kda"].mean(), "{:.2f}"),
                     s.sort_values("start_ts")["items_final"].iloc[-1]])
    md_table(["チャンプ", "クラス", "試合", "勝-敗", "ダメージ比率", "被ダメ比率", "KDA", "最新試合の最終ビルド"], rows)

    # オーグメント（Riot の開発者ポリシーに合わせ、勝率は出さず採用数のみ）
    has_aug = aug.str.len() > 0
    h(3, "選んだオーグメント（多い順・採用数のみ）")
    p(f"オーグメントの記録がある試合: {int(has_aug.sum())}/{len(m)}")
    rows_a = []
    for _, r in m[has_aug].iterrows():
        for a in str(r["augments"]).split(" / "):
            if a and a != "nan":
                rows_a.append((a, r["cls"], r["champion"]))
    if rows_a:
        df = pd.DataFrame(rows_a, columns=["aug", "cls", "champ"])
        rows = [[a, len(x), ", ".join(CLS_JA.get(c, c) for c in x["cls"].value_counts().index[:3]),
                 ", ".join(x["champ"].value_counts().index[:3])]
                for a, x in sorted(df.groupby("aug"), key=lambda kv: -len(kv[1]))[:25]]
        md_table(["オーグメント", "採用数", "そのときのクラス", "そのときのチャンプ"], rows)


def section_mayhem_figure(tank_me: pd.DataFrame, tank_ot: pd.DataFrame) -> None:
    mine = tank_me["dmg_share"].dropna()
    ref = tank_ot["dmg_share"].dropna()
    if mine.empty:
        return
    fig, ax = plt.subplots(figsize=(7.5, 2.6))
    rng = np.random.default_rng(0)
    y = np.ones(len(mine)) + rng.uniform(-0.12, 0.12, len(mine))
    if len(ref):
        ax.axvspan(ref.quantile(0.25), ref.quantile(0.75), color=GRID, alpha=0.8, zorder=1)
        ax.axvline(ref.median(), color=MUTED, linewidth=1.5, zorder=2)
        ax.text(ref.median(), 1.55, f"同じ試合の他のタンク系 中央値{ref.median() * 100:.0f}%（帯=中央50%）",
                ha="center", fontsize=8.5, color=INK2)
    ax.axvline(0.2, color=AXIS, linewidth=1, zorder=1)
    ax.scatter(mine, y, s=40, color=S1, edgecolor=SURFACE, linewidth=1.5, zorder=3)
    ax.plot([mine.median()] * 2, [0.7, 1.3], color=INK, linewidth=2, zorder=4)
    ax.set_yticks([1], [f"自分のタンク系（{len(mine)}試合）"])
    ax.set_ylim(0.5, 1.8)
    ax.xaxis.set_major_formatter(PercentFormatter(1.0))
    ax.set_xlabel("チーム内ダメージ比率（1試合=1点、黒線=自分の中央値、灰縦線=20%=5人均等）")
    ax.grid(axis="y", visible=False)
    ax.set_title("メイヘムのタンク系試合：チーム内ダメージ比率")
    p(f"![メイヘムのタンク系のダメージ比率]({save(fig, 'mayhem_tank_damage_share.png')})")


def section_account() -> None:
    h(2, "10. アカウント情報（Riot API / クライアント）")
    league = RAW_RIOT / "league_entries.json"
    if league.exists():
        rows = [[e.get("queueType"), f"{e.get('tier')} {e.get('rank')}", e.get("leaguePoints"), e.get("wins"), e.get("losses")]
                for e in load_json(league)]
        md_table(["キュー", "ランク", "LP", "勝", "敗"], rows)
    own_p = RAW_LCU / "owned_champions_minimal.json"
    if own_p.exists():
        champ = {int(c["key"]): c for c in load_ddragon("champion")["data"].values()}
        owned = [champ[c["id"]] for c in load_json(own_p) if (c.get("ownership") or {}).get("owned") and c["id"] in champ]
        rows = []
        for tag in ["Tank", "Fighter", "Mage", "Assassin", "Marksman", "Support"]:
            xs = sorted((c for c in owned if (c.get("tags") or [""])[0] == tag), key=lambda c: c["info"]["difficulty"])
            rows.append([CLS_JA.get(tag, tag), len(xs), ", ".join(f"{c['name']}({c['info']['difficulty']})" for c in xs)])
        p(f"所持チャンピオン: {len(owned)}体（括弧内は Data Dragon の難易度 1〜10）")
        md_table(["主クラス", "数", "チャンプ（難易度の低い順）"], rows)


# ---------------- 追加の節（1章の小節、11章、12章） ----------------
def section_patches(g: pd.DataFrame) -> None:
    h(3, "パッチ × キュー")
    p("セルは「有効試合数（勝-敗）」で、リメイクを除く。「その他」は4キュー以外（Bot・練習・ARAM など）の試合数。"
      "パッチは公式の表記（26.xx）で、統計サイトやクライアント内部の 16.xx にあたる。")
    v = valid(g)
    rows = []
    for patch, s in sorted(g.groupby("patch"), key=lambda kv: patch_key(kv[0])):
        vs = v[v["patch"] == patch]
        cells = []
        for grp in MAIN_GROUPS:
            x = vs[vs["queue_group"] == grp]
            k = int(x["win"].sum())
            cells.append(f"{len(x)}（{k}-{len(x) - k}）" if len(x) else "—")
        other = int((~s["queue_group"].isin(MAIN_GROUPS)).sum())
        rows.append([patch, f"{s['start_ts'].min():%m/%d}〜{s['start_ts'].max():%m/%d}", *cells, other or "—", len(s)])
    md_table(["パッチ", "期間", *MAIN_GROUPS, "その他", "計（リメイクを含む）"], rows)


def mayhem_peer_diff(m: pd.DataFrame, parts: pd.DataFrame) -> pd.Series:
    """メイヘムの試合ごとの「自分のダメージ比率 − 同じ試合の同クラス（敵味方とも）の平均」。同クラスがいない試合は入れない。"""
    pp = mark_me(parts, m)
    out = {}
    for mid, grp in pp.groupby("match_id"):
        me = grp[grp["is_me"]]
        if me.empty:
            continue
        others = grp[(~grp["is_me"]) & (grp["cls"] == me["cls"].iloc[0])]
        if len(others):
            out[mid] = me["dmg_share"].iloc[0] - others["dmg_share"].mean()
    return pd.Series(out, dtype=float)


def sr_top(g: pd.DataFrame) -> pd.DataFrame:
    v = valid(g)
    return v[v["queue_group"].isin(SR_GROUPS) & (v["position"] == "TOP")].sort_values("start_ts")


TREND_METRICS = [
    ("勝率", "win", "{:.0%}"),
    ("14分前デス", "deaths_before_14", "{:.2f}"),
    ("対面へのソロデス(15分前)", "solo_deaths_to_opp_before_15", "{:.2f}"),
    ("CS@10", "cs_10", "{:.1f}"),
    ("対面ゴールド差@15", "gold_diff_15", "{:+.0f}"),
    ("Cワード購入/試合", "control_wards_bought", "{:.1f}"),
]


def signed(fmt: str) -> str:
    return fmt if "+" in fmt else fmt.replace("{:", "{:+", 1)


def section_trends(g: pd.DataFrame, parts: pd.DataFrame) -> None:
    h(2, "11. 時期別の推移")
    p("プレイ歴が短いので、上達（学習）とパッチの変化が同じ時間軸で重なり、ここでは区別できない。"
      "「傾向」は、試合を時刻順に並べた順番と指標の順位相関（Spearman）で、p 値は置換検定"
      "（p<0.05 なら、時期による変化は偶然とは考えにくい）。試合を独立とみなした検定なので、連戦の影響がある分だけ甘めに出る。")
    top = sr_top(g)
    for bucket, groups in SR_BUCKETS:
        s = top[top["queue_group"].isin(groups)]
        if s.empty:
            continue
        h(3, f"{bucket}（SR の TOP）：パッチ別")
        rows = []
        for patch, x in sorted(s.groupby("patch"), key=lambda kv: patch_key(kv[0])):
            rows.append([patch, len(x), wr_cell(int(x["win"].sum()), len(x)), num(x["deaths_before_14"].mean(), "{:.2f}"),
                         num(x["solo_deaths_to_opp_before_15"].mean(), "{:.2f}"), num(x["cs_10"].mean()),
                         num(x["gold_diff_15"].mean(), "{:+.0f}"), num(x["control_wards_bought"].mean())])
        md_table(["パッチ", "試合", "勝率 [95%区間]", "14分前デス", "対面へのソロデス(15分前)", "CS@10",
                  "対面ゴールド差@15", "Cワード購入/試合"], rows)
        rows = []
        for label, col, _ in TREND_METRICS:
            r, q, n = trend_test(s[col])
            rows.append([label, num(r, "{:+.2f}"), pfmt(q), n])
        md_table(["指標", "傾向（順位相関。＋なら後の試合ほど大きい）", "p値", "n"], rows)

    v = valid(g)
    m = v[v["queue_group"] == "メイヘム"].sort_values("start_ts").copy()
    if not m.empty:
        m["peer_diff"] = m["match_id"].map(mayhem_peer_diff(m, parts))
        m["holy"] = m["augments"].fillna("").astype(str).str.contains("聖体")
        h(3, "メイヘム：週別")
        p("「同じ試合の同クラスとの差」は、試合ごとに「自分のダメージ比率 − 同じ試合の同クラス（敵味方とも）の平均」を出し、"
          "それを平均したもの（同クラスがいない試合は除く）。")
        rows = []
        for per, x in m.groupby(naive(m["start_ts"]).dt.to_period("W-SUN")):
            rows.append([f"{per.start_time:%m/%d}〜{per.end_time:%m/%d}", len(x), wr_cell(int(x["win"].sum()), len(x)),
                         pct(x["dmg_share"].mean()), num(x["peer_diff"].mean() * 100, "{:+.1f}pt"),
                         f"{int(x['holy'].sum())}/{len(x)}"])
        md_table(["週（月〜日）", "試合", "勝率 [95%区間]", "ダメージ比率（自分）", "同じ試合の同クラスとの差（平均）",
                  "聖体を選んだ試合"], rows)
        rows = []
        for label, col in [("勝率", "win"), ("ダメージ比率", "dmg_share"), ("同じ試合の同クラスとの差", "peer_diff")]:
            r, q, n = trend_test(m[col])
            rows.append([label, num(r, "{:+.2f}"), pfmt(q), n])
        md_table(["指標", "傾向（順位相関。＋なら後の試合ほど大きい）", "p値", "n"], rows)
    section_baseline(g, parts)
    section_report_periods(g, parts)
    section_since_last_report(g, parts)


def section_baseline(g: pd.DataFrame, parts: pd.DataFrame) -> None:
    base = pd.Timestamp(REPORT_BASELINE)
    h(3, f"前回レポート（{base:%m/%d}）の前と後")
    v = valid(g).copy()
    v["after"] = (naive(v["start_ts"]) >= base).to_numpy()
    n_after = v[v["after"]].groupby("queue_group").size()
    p(f"後（{base:%m/%d}〜）の試合: " + (", ".join(f"{k} {n}" for k, n in n_after.items()) or "なし")
      + "。後の期間は短いので、記述として読む（区間付き）。")
    sr = v[v["queue_group"].isin(SR_GROUPS)]
    after = sr[sr["after"]]
    if not after.empty:
        combos = sorted(after.groupby(["champion", "pos_ja", "queue_group"]), key=lambda kv: -len(kv[1]))
        rows = [[c, pos, grp, len(x), f"{int(x['win'].sum())}-{len(x) - int(x['win'].sum())}"] for (c, pos, grp), x in combos]
        md_table(["後に SR で使ったチャンプ", "ポジション", "キュー", "試合", "勝-敗"], rows)
        # 後の期間で一番多い「チャンプ × ポジション × キュー」を、前の同じ組み合わせと比べる（チャンプや経済の違いを混ぜない）
        champ, pos, grp = combos[0][0]
        same = sr[(sr["champion"] == champ) & (sr["pos_ja"] == pos) & (sr["queue_group"] == grp)]
        pre, post = same[~same["after"]], same[same["after"]]
        s_pre, s_post = pre["session_id"].nunique(), post["session_id"].nunique()
        h(4, f"{grp}の{champ}（{pos}）：前 {len(pre)}試合（{s_pre}セッション） / 後 {len(post)}試合（{s_post}セッション）")
        if s_post < 5:
            p(f"後の試合は {s_post} つの連戦（セッション）だけ。試合単位の p 値は、連戦ごとの調子の差を含まないので甘めに出る。"
              "連戦単位の区間も、セッションが少ないと不安定。")
        rows = []
        for label, col, fmt in TREND_METRICS + [("Cワード購入(15分前)", "control_wards_before_15", "{:.2f}")]:
            d, q = perm_test(post[col], pre[col])
            lo, hi = boot_ci_diff(post[col], pre[col])
            clo, chi = cluster_boot_ci_diff(post[col], post["session_id"], pre[col], pre["session_id"])
            if col == "win":
                rows.append([label, wr_cell(int(pre["win"].sum()), len(pre)), wr_cell(int(post["win"].sum()), len(post)),
                             num(d * 100, "{:+.0f}pt"), f"[{num(lo * 100, '{:+.0f}')}, {num(hi * 100, '{:+.0f}')}]pt",
                             f"[{num(clo * 100, '{:+.0f}')}, {num(chi * 100, '{:+.0f}')}]pt", pfmt(q)])
            else:
                rows.append([label, num(pre[col].mean(), fmt), num(post[col].mean(), fmt), num(d, signed(fmt)),
                             f"[{num(lo, signed(fmt))}, {num(hi, signed(fmt))}]",
                             f"[{num(clo, signed(fmt))}, {num(chi, signed(fmt))}]", pfmt(q)])
        md_table(["指標", "前", "後", "差（後 − 前）", "95%区間（試合単位）", "95%区間（連戦単位）", "p値（置換検定・試合単位）"], rows)
        rows = []
        for patch, x in sorted(same.groupby("patch"), key=lambda kv: patch_key(kv[0])):
            rows.append([patch, len(x), int(x["after"].sum()), wr_cell(int(x["win"].sum()), len(x)),
                         num(x["deaths_before_14"].mean(), "{:.2f}"), num(x["cs_10"].mean()),
                         num(x["control_wards_bought"].mean())])
        p("同じ組み合わせのパッチ別（変化が前回レポートの前から始まっていたかを見るため）:")
        md_table(["パッチ", "試合", "うち後", "勝率 [95%区間]", "14分前デス", "CS@10", "Cワード購入/試合"], rows)

    m = v[v["queue_group"] == "メイヘム"].copy()
    if len(m) and m["after"].any():
        m["peer_diff"] = m["match_id"].map(mayhem_peer_diff(m, parts))
        ids = m["item_ids_final"].fillna("").astype(str).str.split()
        m["hs_wm"] = ids.apply(lambda xs: str(HEARTSTEEL) in xs and str(WARMOG) in xs)
        m["holy"] = m["augments"].fillna("").astype(str).str.contains("聖体")
        rows = []
        for label, x in [("前", m[~m["after"]]), ("後", m[m["after"]])]:
            nt = x[~x["is_tank"]]
            rows.append([label, len(x), wr_cell(int(x["win"].sum()), len(x)), pct(x["dmg_share"].mean()),
                         num(x["peer_diff"].mean() * 100, "{:+.1f}pt"), f"{int(x['holy'].sum())}/{len(x)}",
                         f"{int(nt['hs_wm'].sum())}/{len(nt)}"])
        h(4, "メイヘム")
        md_table(["", "試合", "勝率 [95%区間]", "ダメージ比率", "同じ試合の同クラスとの差", "聖体を選んだ試合",
                  "タンク系以外で心の鋼＋ワーモグ"], rows)
        pre_d = m.loc[~m["after"], "peer_diff"].dropna() * 100
        post_d = m.loc[m["after"], "peer_diff"].dropna() * 100
        if len(post_d) < MAYHEM_JUDGE_N:
            p(f"- 同じ試合の同クラスとの差の判定（11/22 のレポート 4-1）: 後の、同クラスがいた試合は{len(post_d)}。"
              f"{MAYHEM_JUDGE_N}以上になったら、差の検定を出す。")
        else:
            d, q = perm_test(post_d, pre_d)
            lo, hi = boot_ci_diff(post_d, pre_d)
            s_pre, s_post = m.loc[pre_d.index, "session_id"], m.loc[post_d.index, "session_id"]
            clo, chi = cluster_boot_ci_diff(post_d, s_post, pre_d, s_pre)
            p(f"同じ試合の同クラスとの差の検定（11/22 のレポート 4-1 の約束。後の、同クラスがいた試合が{MAYHEM_JUDGE_N}以上に"
              "なったので出す。同クラスがいない試合は除く）:")
            md_table(["指標", "前（同クラスがいた試合）", "後（同）", "差（後 − 前）", "95%区間（試合単位）", "95%区間（連戦単位）",
                      "p値（置換検定・試合単位）"],
                     [["同じ試合の同クラスとの差",
                       f"{num(pre_d.mean(), '{:+.1f}')}pt（{len(pre_d)}試合・{s_pre.nunique()}連戦）",
                       f"{num(post_d.mean(), '{:+.1f}')}pt（{len(post_d)}試合・{s_post.nunique()}連戦）",
                       num(d, "{:+.1f}pt"), f"[{num(lo, '{:+.1f}')}, {num(hi, '{:+.1f}')}]pt",
                       f"[{num(clo, '{:+.1f}')}, {num(chi, '{:+.1f}')}]pt", pfmt(q)]])


def report_period(ts: pd.Series, periods: list | None = None) -> pd.Series:
    """試合の開始時刻（JST）を、期間名にする（既定は REPORT_PERIODS）。"""
    t = naive(ts)
    out = pd.Series(None, index=ts.index, dtype=object)
    for label, lo, hi in (periods or REPORT_PERIODS):
        mask = pd.Series(True, index=ts.index)
        if lo is not None:
            mask &= t >= pd.Timestamp(lo)
        if hi is not None:
            mask &= t < pd.Timestamp(hi)
        out[mask] = label
    return out


def section_report_periods(g: pd.DataFrame, parts: pd.DataFrame) -> None:
    """11章の追加: 前の小節（11/20 の前と後）の「後」を、本文レポートの区切りで分けた内訳。記述が主。"""
    labels = [x[0] for x in REPORT_PERIODS]
    last, prev = labels[-1], labels[-2]
    h(3, "レポートごとの期間別（11/20・11/22 のレポートで区切る）")
    p("- 上の「前と後」の「後」を、11/22 のレポートで2つに分けた内訳。11/22 のレポートには、11/22 17:03 開始の試合までが入っている。"
      f"期間は「{labels[0]}」（11/20 のレポートの範囲）、「{labels[1]}」（11/22 のレポートで足した範囲）、「{labels[2]}」（その後）。")
    p(f"- 最新の期間は短いので、記述として読む。差の区間と p 値は、比べる2つの期間の連戦（セッション）がどちらも"
      f"{MIN_SESSIONS_FOR_TEST}以上のときだけ出す（連戦が少ないと、その日の調子の違いと区別できないため）。"
      "補正なしの検定なので、p<0.05 でも「△ まで」とする。")
    v = valid(g).copy()
    v["period"] = report_period(v["start_ts"])

    rows = []
    for lab in labels:
        x = v[v["period"] == lab]
        cells = []
        for grp in MAIN_GROUPS:
            y = x[x["queue_group"] == grp]
            k = int(y["win"].sum())
            cells.append(f"{len(y)}（{k}-{len(y) - k}）" if len(y) else "—")
        span = f"{x['start_ts'].min():%m/%d}〜{x['start_ts'].max():%m/%d}" if len(x) else "—"
        rows.append([lab, span, *cells])
    md_table(["期間", "試合の日付", *MAIN_GROUPS], rows)
    p("括弧は勝-敗。リメイク・Bot・練習を除く。メイヘムは 10/31 から（クライアントの保持範囲）。")

    sr = v[v["queue_group"].isin(SR_GROUPS)]
    lat = sr[sr["period"] == last]
    if lat.empty:
        p(f"{last}の SR の試合はまだない。")
    else:
        combos = sorted(lat.groupby(["champion", "pos_ja", "queue_group"]), key=lambda kv: -len(kv[1]))
        rows = [[c, pos, grp, len(x), f"{int(x['win'].sum())}-{len(x) - int(x['win'].sum())}"] for (c, pos, grp), x in combos]
        md_table([f"{last}に SR で使ったチャンプ", "ポジション", "キュー", "試合", "勝-敗"], rows)
        # 最新の期間で一番多い「チャンプ × ポジション × キュー」を、期間ごとに並べる（チャンプや経済の違いを混ぜない）
        champ, pos, grp = combos[0][0]
        same = sr[(sr["champion"] == champ) & (sr["pos_ja"] == pos) & (sr["queue_group"] == grp)]
        by = {lab: same[same["period"] == lab] for lab in labels}
        ses = {lab: by[lab]["session_id"].nunique() for lab in labels}
        a, b = by[last], by[prev]
        ok = ses[last] >= MIN_SESSIONS_FOR_TEST and ses[prev] >= MIN_SESSIONS_FOR_TEST
        gate = f"—（連戦が {ses[prev]} と {ses[last]}。{MIN_SESSIONS_FOR_TEST}以上で出す）"
        h(4, f"{grp}の{champ}（{pos}）：期間別")
        rows = [["試合（連戦）", *[f"{len(by[lab])}（{ses[lab]}）" for lab in labels], "", "", ""]]
        for label, col, fmt in TREND_METRICS + [("Cワード購入(15分前)", "control_wards_before_15", "{:.2f}")]:
            if col == "win":
                vals = [wr_cell(int(by[lab]["win"].sum()), len(by[lab])) for lab in labels]
            else:
                vals = [num(by[lab][col].mean(), fmt) for lab in labels]
            d, q = perm_test(a[col], b[col])
            diff = num(d * 100, "{:+.0f}pt") if col == "win" else num(d, signed(fmt))
            if not ok:
                rows.append([label, *vals, diff, gate, "—"])
                continue
            clo, chi = cluster_boot_ci_diff(a[col], a["session_id"], b[col], b["session_id"])
            if col == "win":
                ci = f"[{num(clo * 100, '{:+.0f}')}, {num(chi * 100, '{:+.0f}')}]pt"
            else:
                ci = f"[{num(clo, signed(fmt))}, {num(chi, signed(fmt))}]"
            rows.append([label, *vals, diff, ci, pfmt(q)])
        md_table(["指標", *labels, f"差（{last} − {prev}）", "95%区間（連戦単位）", "p値（置換検定・試合単位）"], rows)

    m = v[v["queue_group"] == "メイヘム"].copy()
    if len(m):
        m["peer_diff"] = m["match_id"].map(mayhem_peer_diff(m, parts))
        ids = m["item_ids_final"].fillna("").astype(str).str.split()
        m["hs_wm"] = ids.apply(lambda xs: str(HEARTSTEEL) in xs and str(WARMOG) in xs)
        m["holy"] = m["augments"].fillna("").astype(str).str.contains("聖体")
        h(4, "メイヘム：期間別")
        p("- 「タンク系」は Tank タグを含むチャンプ（9章と同じ。11/20 のレポートの目標は、ダメージ比率 9% → 15%以上）。")
        p("- 「主クラスがタンク以外で心の鋼＋ワーモグ」は、11/20 のレポート 7-2 のルール（両方を積んでよいのは、主クラスがタンクのときだけ）"
          "に合わせた数え方。上の「前と後」の「タンク系以外で心の鋼＋ワーモグ」は Tank タグで分けているので、"
          "ガレン・セト・ナサスのような Tank タグ付きのファイターが入らない。")
        rows = []
        for lab in labels:
            x = m[m["period"] == lab]
            if x.empty:
                rows.append([lab, 0, "—", "—", "—", 0, "—", "—", "—"])
                continue
            d = x["peer_diff"].dropna()
            t = x[x["is_tank"]]
            nt = x[x["cls"] != "Tank"]
            rows.append([lab, len(x), wr_cell(int(x["win"].sum()), len(x)), pct(x["dmg_share"].mean()),
                         num(d.mean() * 100, "{:+.1f}pt") + ("（参考）" if 0 < len(d) < 10 else ""), len(d),
                         f"{pct(t['dmg_share'].mean())}（{len(t)}試合）",
                         f"{int(x['holy'].sum())}/{len(x)}", f"{int(nt['hs_wm'].sum())}/{len(nt)}"])
        md_table(["期間", "試合", "勝率 [95%区間]", "ダメージ比率", "同じ試合の同クラスとの差（平均）", "同クラスがいた試合",
                  "タンク系の試合のダメージ比率", "聖体を選んだ試合", "主クラスがタンク以外で心の鋼＋ワーモグ"], rows)

    dr = v[v["queue_group"].isin(["ドラフト", "ランク"]) & (v["pos_ja"] == "TOP")]
    h(4, "ドラフト＋ランク（TOP）：期間別")
    p("11/22 のレポートの方針「スイフトで身についた『序盤に死なない』と『コントロールワード』を持ち込み、次の10試合で14分前のデスを確かめる」の進み具合。")
    rows = []
    for lab in labels:
        x = dr[dr["period"] == lab]
        k = int(x["win"].sum())
        champs = ", ".join(f"{c}({n})" for c, n in x["champion"].value_counts().items())
        rows.append([lab, f"{len(x)}" + ("（参考）" if 0 < len(x) < 10 else ""), f"{k}-{len(x) - k}" if len(x) else "—",
                     num(x["deaths_before_14"].mean(), "{:.2f}"), num(x["cs_10"].mean()),
                     num(x["control_wards_bought"].mean()), champs or "—"])
    md_table(["期間", "試合", "勝-敗", "14分前デス", "CS@10", "Cワード購入/試合", "チャンプ"], rows)


def section_since_last_report(g: pd.DataFrame, parts: pd.DataFrame) -> None:
    """11章の追加（11/30。12/2 に 11/30、12/5 に 12/2、12/10 に 12/5、12/12 に 12/10、12/15 に 12/12、12/18 に 12/15 の区切りを足した）: 11/24 以降のレポートの後の内訳。記述が主。

    前の小節（レポートごとの期間別）は、11/24 以降のレポートの判定の目安に使うので変えない。
    ここでは「11/22夕〜」を、REPORT_CUTS（11/24・11/30・12/2・12/5・12/10・12/12・12/15）の区切りで8つに分ける。
    """
    labels = [x[0] for x in SPLIT_PERIODS]
    last, prev = labels[-1], labels[-2]
    since22 = labels[2:]  # 11/22 夕方からの期間（上の小節の「11/22夕〜」を分けたもの）
    h(3, f"{'・'.join(d for d, _, _ in REPORT_CUTS)} のレポートの後（"
         + "・".join(f"{pd.Timestamp(c):%m/%d %H:%M}〜" for _, c, _ in REPORT_CUTS) + "）")
    p("- " + "、".join(f"{d} のレポートには {g0}まで" for d, _, g0 in REPORT_CUTS) + "が入っている。"
      f"上の「レポートごとの期間別」の「11/22夕〜」を、ここでは「{'」「'.join(since22)}」の{len(since22)}つに分ける。"
      "上の表は、11/24 以降のレポートの判定の目安（11/22 夕方からの期間も目標以下）に使うので、まとめたまま残してある。")
    p(f"- 最新の期間は短いので、記述として読む。差の区間と p 値は、比べる2つの期間の連戦（セッション）がどちらも"
      f"{MIN_SESSIONS_FOR_TEST}以上のときだけ出す。補正なしの検定なので、p<0.05 でも「△ まで」とする。")
    lcu_path = RAW_LCU / "match_history.json"
    hist = load_json(lcu_path) if lcu_path.exists() else []
    v5 = g[g["data_source"] == "match-v5"]
    if hist and len(v5):
        lcu_last = datetime.fromtimestamp(max(x.get("gameCreation", 0) for x in hist) / 1000)
        v5_last = naive(v5["start_ts"]).max()
        gap = ("LCU の記録より後のメイヘムは、ここに入っていない。" if lcu_last < v5_last - pd.Timedelta(minutes=5)
               else "LCU も、Riot API の最後の試合まで入っている。")
        p(f"- メイヘムと練習は、クライアント（LCU）からだけ取れる。LCU の記録は {lcu_last:%m/%d %H:%M} 開始の試合まで、"
          f"Riot API（match-v5）の記録は {v5_last:%m/%d %H:%M} 開始の試合まで。" + gap)
    v = valid(g).copy()
    v["period"] = report_period(v["start_ts"], SPLIT_PERIODS)

    rows = []
    for lab in labels:
        x = v[v["period"] == lab]
        cells = []
        for grp in MAIN_GROUPS:
            y = x[x["queue_group"] == grp]
            k = int(y["win"].sum())
            cells.append(f"{len(y)}（{k}-{len(y) - k}）" if len(y) else "—")
        span = f"{x['start_ts'].min():%m/%d}〜{x['start_ts'].max():%m/%d}" if len(x) else "—"
        rows.append([lab, span, *cells])
    md_table(["期間", "試合の日付", *MAIN_GROUPS], rows)
    p("括弧は勝-敗。リメイク・Bot・練習を除く。")

    sr = v[v["queue_group"].isin(SR_GROUPS)]
    pos_cols = ["TOP", "JG", "MID", "ADC", "SUP"]
    h(4, "SR のポジション × 期間")
    p("セルは「試合（勝-敗）」。リメイクを除く。ポジションは match-v5 の teamPosition。")
    rows = []
    for bucket, groups in SR_BUCKETS:
        b = sr[sr["queue_group"].isin(groups)]
        for lab in labels:
            x = b[b["period"] == lab]
            cells = []
            for pos in pos_cols:
                y = x[x["pos_ja"] == pos]
                k = int(y["win"].sum())
                cells.append(f"{len(y)}（{k}-{len(y) - k}）" if len(y) else "—")
            rows.append([bucket, lab, len(x), *cells])
    md_table(["キュー", "期間", "試合", *pos_cols], rows)

    def metrics(x: pd.DataFrame) -> list[str]:
        return [num(x["deaths_before_14"].mean(), "{:.2f}"), num(x["deaths_per_10min"].mean(), "{:.2f}"),
                pct(x["kp_calc"].mean()), num(x["vision_per_min"].mean(), "{:.2f}"), num(x["control_wards_bought"].mean())]

    mh = ["14分前デス", "デス/10分", "キル関与率", "視界スコア/分", "Cワード購入/試合"]
    lat = sr[sr["period"] == last]
    if lat.empty:
        p(f"{last}の SR の試合はまだない。")
    else:
        h(4, f"{last}に SR で使ったチャンプ")
        rows = []
        for (c, pos, grp), x in sorted(lat.groupby(["champion", "pos_ja", "queue_group"]), key=lambda kv: -len(kv[1])):
            k = int(x["win"].sum())
            rows.append([c, pos, grp, len(x), f"{k}-{len(x) - k}", *metrics(x)])
        md_table(["チャンプ", "ポジション", "キュー", "試合", "勝-敗", *mh], rows)
        h(4, f"{prev}と{last}の SR：ポジション別")
        p(f"- 最新のレポートの後（{last}）と、その1つ前の期間（{prev}）を並べる（12/2 の版から。11/30 の版は「11/24夜〜」の1期間だけ）。"
          "ポジションは、最新の期間で試合が多い順。「同じ試合の同ポジション」との比べは3章（全期間）。")
        rows = []
        for bucket, groups in SR_BUCKETS:
            b = sr[sr["queue_group"].isin(groups) & sr["period"].isin([prev, last])]
            order = b[b["period"] == last]["pos_ja"].value_counts()
            for pos in list(order.index) + [x for x in b["pos_ja"].dropna().unique() if x not in order.index]:
                for lab in [prev, last]:
                    x = b[(b["pos_ja"] == pos) & (b["period"] == lab)]
                    if x.empty:
                        continue
                    k = int(x["win"].sum())
                    champs = ", ".join(f"{c}({n})" for c, n in x["champion"].value_counts().items())
                    rows.append([bucket, pos, lab, f"{len(x)}（{x['session_id'].nunique()}）", wr_cell(k, len(x)),
                                 *metrics(x), champs])
        md_table(["キュー", "ポジション", "期間", "試合（連戦）", "勝率 [95%区間]", *mh, "チャンプ"], rows)

    def combo_table(champ: str, pos: str, grp: str) -> None:
        same = sr[(sr["champion"] == champ) & (sr["pos_ja"] == pos) & (sr["queue_group"] == grp)]
        by = {lab: same[same["period"] == lab] for lab in labels}
        ses = {lab: by[lab]["session_id"].nunique() for lab in labels}
        a, b = by[last], by[prev]
        ok = ses[last] >= MIN_SESSIONS_FOR_TEST and ses[prev] >= MIN_SESSIONS_FOR_TEST
        gate = f"—（連戦が {ses[prev]} と {ses[last]}。{MIN_SESSIONS_FOR_TEST}以上で出す）"
        rows = [["試合（連戦）", *[f"{len(by[lab])}（{ses[lab]}）" for lab in labels], "", "", ""]]
        for label, col, fmt in TREND_METRICS + [("Cワード購入(15分前)", "control_wards_before_15", "{:.2f}")]:
            if col == "win":
                vals = [wr_cell(int(by[lab]["win"].sum()), len(by[lab])) for lab in labels]
            else:
                vals = [num(by[lab][col].mean(), fmt) for lab in labels]
            d, q = perm_test(a[col], b[col])
            diff = num(d * 100, "{:+.0f}pt") if col == "win" else num(d, signed(fmt))
            if not ok:
                rows.append([label, *vals, diff, gate, "—"])
                continue
            clo, chi = cluster_boot_ci_diff(a[col], a["session_id"], b[col], b["session_id"])
            ci = (f"[{num(clo * 100, '{:+.0f}')}, {num(chi * 100, '{:+.0f}')}]pt" if col == "win"
                  else f"[{num(clo, signed(fmt))}, {num(chi, signed(fmt))}]")
            rows.append([label, *vals, diff, ci, pfmt(q)])
        md_table(["指標", *labels, f"差（{last} − {prev}）", "95%区間（連戦単位）", "p値（置換検定・試合単位）"], rows)

    champ, pos, grp = TRACKED_COMBO
    h(4, f"{grp}の{champ}（{pos}）：レポートの区切りで分けた期間（追跡中の組み合わせ）")
    combo_table(champ, pos, grp)
    if not lat.empty:
        (c0, pos0, grp0), x0 = sorted(lat.groupby(["champion", "pos_ja", "queue_group"]), key=lambda kv: -len(kv[1]))[0]
        if (c0, pos0, grp0) != TRACKED_COMBO:
            earlier = sr[(sr["champion"] == c0) & (sr["pos_ja"] == pos0) & (sr["queue_group"] == grp0) & (sr["period"] != last)]
            if len(earlier):
                h(4, f"{grp0}の{c0}（{pos0}）：レポートの区切りで分けた期間（{last}で一番多い組み合わせ）")
                combo_table(c0, pos0, grp0)
            else:
                p(f"- {last}で一番多い組み合わせは、{grp0}の{c0}（{pos0}。{len(x0)}試合）。{last}より前の試合が無いので、"
                  "期間の比べは出さない（上のチャンプの表を参照）。")

    m = v[v["queue_group"] == "メイヘム"].copy()
    if not (m["period"] == last).any():
        p(f"- {last}のメイヘム: 0試合。")
    else:
        m["peer_diff"] = m["match_id"].map(mayhem_peer_diff(m, parts))
        ids = m["item_ids_final"].fillna("").astype(str).str.split()
        m["hs_wm"] = ids.apply(lambda xs: str(HEARTSTEEL) in xs and str(WARMOG) in xs)
        m["holy"] = m["augments"].fillna("").astype(str).str.contains("聖体")
        h(4, "メイヘム：レポートの区切りで分けた期間（11/22 夕方から）")
        p("列の意味は、上の「メイヘム：期間別」と同じ。")
        rows = []
        for lab in since22:
            x = m[m["period"] == lab]
            if x.empty:
                rows.append([lab, 0, "—", "—", "—", 0, "—", "—", "—"])
                continue
            d = x["peer_diff"].dropna()
            t = x[x["is_tank"]]
            nt = x[x["cls"] != "Tank"]
            rows.append([lab, len(x), wr_cell(int(x["win"].sum()), len(x)), pct(x["dmg_share"].mean()),
                         num(d.mean() * 100, "{:+.1f}pt") + ("（参考）" if 0 < len(d) < 10 else ""), len(d),
                         f"{pct(t['dmg_share'].mean())}（{len(t)}試合）",
                         f"{int(x['holy'].sum())}/{len(x)}", f"{int(nt['hs_wm'].sum())}/{len(nt)}"])
        md_table(["期間", "試合", "勝率 [95%区間]", "ダメージ比率", "同じ試合の同クラスとの差（平均）", "同クラスがいた試合",
                  "タンク系の試合のダメージ比率", "聖体を選んだ試合", "主クラスがタンク以外で心の鋼＋ワーモグ"], rows)

    dr = v[v["queue_group"].isin(["ドラフト", "ランク"]) & (v["pos_ja"] == "TOP")]
    n_since = int(dr["period"].isin(since22).sum())  # 11/22 夕方から（[prev, last] だと 11/22夕〜11/24夜 の分が落ちる）
    if not (dr["period"] == last).any():
        p(f"- {last}のドラフト＋ランクの TOP: 0試合。11/22 夕方からは{n_since}試合"
          "（11/22 のレポートの「次の10試合で14分前のデスを確かめる」の進み具合）。")
    else:
        h(4, "ドラフト＋ランク（TOP）：レポートの区切りで分けた期間（11/22 夕方から）")
        p(f"11/22 夕方からは{n_since}試合（11/22 のレポートの「次の10試合で14分前のデスを確かめる」の進み具合）。")
        rows = []
        for lab in since22:
            x = dr[dr["period"] == lab]
            k = int(x["win"].sum())
            champs = ", ".join(f"{c}({n})" for c, n in x["champion"].value_counts().items())
            rows.append([lab, f"{len(x)}" + ("（参考）" if 0 < len(x) < 10 else ""), f"{k}-{len(x) - k}" if len(x) else "—",
                         num(x["deaths_before_14"].mean(), "{:.2f}"), num(x["cs_10"].mean()),
                         num(x["control_wards_bought"].mean()), champs or "—"])
        md_table(["期間", "試合", "勝-敗", "14分前デス", "CS@10", "Cワード購入/試合", "チャンプ"], rows)


def section_reliability(g: pd.DataFrame, parts: pd.DataFrame) -> None:
    h(2, "12. 信頼性（サンプル数と主張の検定）")
    p("- 勝率の区間: Wilson は試合を独立とみなした95%区間。「連戦単位」は、セッション（45分以上空いたら区切り）ごとに"
      "まとめて再標本化した95%区間で、同じ日の連戦が似た結果になる分だけ広くなる。セッションが10未満のときは不安定なので（参考）。")
    p("- 主張の検定: 前回レポート（20261120）の主な結論を検定した。比べ方は前回と同じ。ただし、メイヘムの聖体と"
      "心の鋼＋ワーモグの2つは、クラスの違いが混ざらないよう「同じ試合の同クラスとの差」で比べた（同クラスがいない試合は除くので、"
      "前回より試合数が減る）。平均の差は置換検定、勝率の差は Fisher の正確検定、同じ試合の中での差は符号反転検定。"
      "区間はブートストラップ（メイヘムの差は連戦単位）。")
    p("- 判定: ✅ = Holm 補正の後も p<0.05（偶然とは考えにくい）／ △ = 補正前の p<0.10（向きはあるが確かではない）／"
      " ❌ = それ以外（偶然の範囲）。どれも「差があるか」の判定で、原因までは示さない。")
    v = valid(g)

    h(3, "キュー別の勝率：試合単位の区間と、連戦単位の区間")
    rows = []
    for grp in MAIN_GROUPS:
        s = v[v["queue_group"] == grp]
        if s.empty:
            continue
        k, n = int(s["win"].sum()), len(s)
        lo, hi = cluster_boot_ci(s["win"], s["session_id"])
        big = s.groupby("session_id").size().idxmax()
        b, rest = s[s["session_id"] == big], s[s["session_id"] != big]
        kb = int(b["win"].sum())
        n_ses = s["session_id"].nunique()
        rows.append([grp, n, wr_cell(k, n), f"[{lo * 100:.0f}–{hi * 100:.0f}]" + ("（参考）" if n_ses < 10 else ""), n_ses,
                     f"{b['start_ts'].min():%m/%d} の {len(b)}試合（{kb}-{len(b) - kb}）",
                     wr_cell(int(rest["win"].sum()), len(rest))])
    md_table(["キュー", "試合", "勝率 [Wilson 95%]", "連戦単位の95%区間", "セッション数", "一番大きいセッション",
              "それを除いた勝率"], rows)

    claims: list[dict] = []

    def mean_claim(claim: str, comp: str, a, b, fmt: str) -> None:
        d, q = perm_test(a, b)
        lo, hi = boot_ci_diff(a, b)
        claims.append({"claim": claim, "comp": comp, "diff": num(d, fmt), "ci": f"[{num(lo, fmt)}, {num(hi, fmt)}]",
                       "p": q, "n": f"{len(_arr(a))} / {len(_arr(b))}", "nmin": min(len(_arr(a)), len(_arr(b)))})

    def wr_claim(claim: str, comp: str, a: pd.DataFrame, b: pd.DataFrame) -> None:
        ka, kb = int(a["win"].sum()), int(b["win"].sum())
        ok = len(a) > 0 and len(b) > 0
        q = fisher_exact(ka, len(a) - ka, kb, len(b) - kb) if ok else float("nan")
        d = ka / len(a) - kb / len(b) if ok else float("nan")
        lo, hi = boot_ci_diff(a["win"], b["win"])
        claims.append({"claim": claim, "comp": f"{comp}（{ka}-{len(a) - ka} 対 {kb}-{len(b) - kb}）",
                       "diff": num(d * 100, "{:+.0f}pt"), "ci": f"[{num(lo * 100, '{:+.0f}')}, {num(hi * 100, '{:+.0f}')}]pt",
                       "p": q, "n": f"{len(a)} / {len(b)}", "nmin": min(len(a), len(b))})

    for bucket, groups in SR_BUCKETS:
        sr = v[v["queue_group"].isin(groups) & v["cs_10"].notna()]
        w, l = sr[sr["win"]], sr[~sr["win"]]
        mean_claim(f"{bucket}: 負け試合は14分前のデスが多い", "14分前デス（勝ち − 負け）",
                   w["deaths_before_14"], l["deaths_before_14"], "{:+.2f}")
        mean_claim(f"{bucket}: 負け試合は15分で対面に離される", "対面ゴールド差@15（勝ち − 負け）",
                   w["gold_diff_15"], l["gold_diff_15"], "{:+.0f}")
        if bucket != "スイフト":
            mean_claim(f"{bucket}: 勝ち試合は10分の CS が多い", "CS@10（勝ち − 負け）", w["cs_10"], l["cs_10"], "{:+.1f}")

    m = v[v["queue_group"] == "メイヘム"].copy()
    if not m.empty:
        m["peer_diff"] = m["match_id"].map(mayhem_peer_diff(m, parts))
        d = m["peer_diff"].dropna()
        lo, hi = cluster_boot_ci(d, m.loc[d.index, "session_id"])
        claims.append({"claim": "メイヘム: 同じ試合の同クラスよりダメージを出せていない",
                       "comp": f"ダメージ比率（自分 − 同じ試合の同クラス）。下回った試合 {int((d < 0).sum())}/{len(d)}",
                       "diff": num(d.mean() * 100, "{:+.1f}pt"), "ci": f"[{lo * 100:+.1f}, {hi * 100:+.1f}]pt（連戦単位）",
                       "p": sign_flip_test(d), "n": f"{len(d)}", "nmin": len(d)})
        holy = m["augments"].fillna("").astype(str).str.contains("聖体")
        mean_claim("メイヘム: 聖体を選んだ試合はダメージが低い", "同じ試合の同クラスとの差（聖体あり − なし）",
                   m.loc[holy, "peer_diff"] * 100, m.loc[~holy, "peer_diff"] * 100, "{:+.1f}pt")
        ids = m["item_ids_final"].fillna("").astype(str).str.split()
        both = ids.apply(lambda xs: str(HEARTSTEEL) in xs and str(WARMOG) in xs)
        fighter = m["cls"] == "Fighter"
        mean_claim("メイヘム（ファイター）: 心の鋼とワーモグを両方積むとダメージが低い",
                   "同じ試合の同クラスとの差（両方 − それ以外）",
                   m.loc[fighter & both, "peer_diff"] * 100, m.loc[fighter & ~both, "peer_diff"] * 100, "{:+.1f}pt")

    srv = v[v["queue_group"].isin(SR_GROUPS)]
    top_opp = srv[(srv["position"] == "TOP") & srv["opp_champion"].notna()]
    gar = top_opp[top_opp["champion"] == "ガレン"]
    wr_claim("ガレン（SR の TOP）: AP寄りの対面に弱い", "勝率（対面 AP寄り − AD寄り）",
             gar[gar["opp_dmg_type"] == "AP"], gar[gar["opp_dmg_type"] == "AD"])
    gs = srv[srv["champion"] == "ガレン"]
    spells = gs["spells"].fillna("").astype(str)
    wr_claim("ガレン（SR）: ゴーストの時期は負けが多い", "勝率（イグナイト − ゴースト）",
             gs[spells.str.contains("イグナイト")], gs[spells.str.contains("ゴースト")])
    sin = top_opp[top_opp["champion"] == "シンジド"]
    wr_claim("シンジド（SR の TOP）: AP寄りと AD寄りで差がある", "勝率（対面 AP寄り − AD寄り）",
             sin[sin["opp_dmg_type"] == "AP"], sin[sin["opp_dmg_type"] == "AD"])
    rng_s = sin["opp_is_ranged"].astype(str)
    wr_claim("シンジド（SR の TOP）: 遠距離の対面が苦手", "勝率（対面 遠距離 − 近接）", sin[rng_s == "True"], sin[rng_s == "False"])
    sw = v[v["queue_group"] == "スイフト"]
    wr_claim("スイフト: 20分を超えると勝ちやすい（降参の影響を含む）", "勝率（20分以上 − 20分未満）",
             sw[sw["duration_min"] >= 20], sw[sw["duration_min"] < 20])

    h(3, "前回レポートの主な結論の検定")
    adj = holm([c["p"] for c in claims])
    p(f"{len(claims)}個をまとめて検定した（Holm 補正もこの{len(claims)}個で行う）。差は「比べたもの」の括弧内の順に引いた値。")
    p("比べる片方が10試合未満で、補正後も p<0.05 にならないものは「試合が少なく判定できない（参考）」とする"
      "（差が無いという意味ではない）。")
    md_table(["前回の結論", "比べたもの", "差", "95%区間", "p値", "Holm 補正後", "n", "判定"],
             [[c["claim"], c["comp"], c["diff"], c["ci"], pfmt(c["p"]), pfmt(a), c["n"],
               verdict(c["p"], a) if c["nmin"] >= 10 or (not isnan(a) and a < 0.05) else "— 試合が少なく判定できない（参考）"]
              for c, a in zip(claims, adj)])

    h(3, "必要な試合数の目安（両側5%、検出力80%）")
    md_table(["見分けたい2つの勝率", "1群あたりの試合数"],
             [[f"{p1:.0%} と {p2:.0%}（差 {round((p2 - p1) * 100)}pt）", n_two_props(p1, p2)]
              for p1, p2 in [(0.50, 0.60), (0.45, 0.60), (0.40, 0.60), (0.35, 0.65)]])
    sd = sr_top(g)["deaths_before_14"].std()
    if not isnan(sd):
        md_table([f"見分けたい14分前デスの差（SR の TOP。標準偏差 {sd:.2f}回）", "1群あたりの試合数"],
                 [[f"{dlt}回", n_two_means(sd, dlt)] for dlt in (0.5, 1.0)])
    if not m.empty:
        dd = m["peer_diff"].dropna() * 100
        if len(dd) > 2:
            md_table([f"見分けたいメイヘムの「同じ試合の同クラスとの差」の変化（標準偏差 {dd.std():.1f}pt。"
                      f"同クラスがいる試合は {len(dd)}/{len(m)}）", "1群あたりの試合数（同クラスがいる試合）"],
                     [[f"{dlt}pt", n_two_means(dd.std(), dlt)] for dlt in (3, 5, 8)])
    rows = []
    for n_ in (10, 20, 30, 50, 100, 200, 400):
        lo, hi = wilson(n_ // 2, n_)
        rows.append([n_, f"±{(hi - lo) / 2 * 100:.0f}pt"])
    md_table(["試合数", "勝率50%のときの95%区間の幅（Wilson）"], rows)


# ---------------- 13章: ダメージの届け方 ----------------
def delivery_map() -> dict[int, str]:
    """チャンプごとの「ダメージの届け方」。Data Dragon の値（と MELEE_RANGED_SKILL）だけで機械的に決める（名前で決める例外は入れない）。

    近接: 通常攻撃の射程が300未満（build_dataset の is_ranged と同じ線）。MELEE_RANGED_SKILL に入っていれば
      「近接・遠隔スキル持ち」、それ以外は「近接・遠隔スキルなし」
    遠隔・スキル型: 遠隔で info.magic ≥ info.attack（同点はスキル型。TF は 6/6）
    遠隔・通常攻撃型: 遠隔で info.attack > info.magic
    info が両方0の体（セラフィーンなど）は、最初のタグが Marksman なら通常攻撃型、それ以外はスキル型
    """
    out: dict[int, str] = {}
    for c in load_ddragon("champion")["data"].values():
        info = c.get("info") or {}
        atk, mag = info.get("attack", 0), info.get("magic", 0)
        tags = c.get("tags") or []
        if (c.get("stats") or {}).get("attackrange", 0) < 300:
            kind = "近接・遠隔スキル持ち" if c["id"] in MELEE_RANGED_SKILL else MELEE_BASE
        elif atk == 0 and mag == 0:
            kind = "遠隔・通常攻撃型" if tags[:1] == ["Marksman"] else "遠隔・スキル型"
        else:
            kind = "遠隔・スキル型" if mag >= atk else "遠隔・通常攻撃型"
        out[int(c["key"])] = kind
    return out


def mayhem_peer_diff_kind(m: pd.DataFrame, parts: pd.DataFrame, dmap: dict[int, str]) -> pd.Series:
    """メイヘムの試合ごとの「自分のダメージ比率 − 同じ試合の同じ届け方（敵味方とも）の平均」。いない試合は入れない。"""
    pp = mark_me(parts, m)
    pp["kind"] = pp["champion_id"].map(dmap)
    out = {}
    for mid, grp in pp.groupby("match_id"):
        me = grp[grp["is_me"]]
        if me.empty:
            continue
        others = grp[(~grp["is_me"]) & (grp["kind"] == me["kind"].iloc[0])]
        if len(others):
            out[mid] = me["dmg_share"].iloc[0] - others["dmg_share"].mean()
    return pd.Series(out, dtype=float)


def check_kinds(m: pd.DataFrame) -> None:
    """届け方の列に、KINDS に無い値（例外の名前の書き違いなど）が無いことを確かめる。黙って表から落とさないため。"""
    bad = sorted(set(m["kind"].dropna()) - set(KINDS))
    if bad or m["kind"].isna().any():
        raise ValueError(f"13章: KINDS に無い届け方 {bad}、または届け方が空の試合 {int(m['kind'].isna().sum())}")


def range_rows(m: pd.DataFrame) -> list[list]:
    """13-1・13-4 の表の行（届け方ごとに、全試合と「心の鋼・聖体の試合を除く」の2行）。"""
    check_kinds(m)
    rows = []
    for kind in KINDS:
        for label, x in [(kind, m[m["kind"] == kind]),
                         ("　うち心の鋼・聖体の試合を除く", m[(m["kind"] == kind) & ~m["tankbuild"]])]:
            if x.empty:
                rows.append([label, 0] + ["—"] * 9)
                continue
            d = x["peer_diff"].dropna()
            lo, hi = cluster_boot_ci(d, x.loc[d.index, "session_id"]) if len(d) >= 2 else (float("nan"), float("nan"))
            dk = x["peer_diff_kind"].dropna()
            ref = "（参考）" if 0 < len(d) < 10 else ""
            rows.append([label, len(x), wr_cell(int(x["win"].sum()), len(x)), pct(x["dmg_share"].mean()),
                         num(d.mean() * 100, "{:+.1f}pt") + ref if len(d) else "—",
                         f"[{num(lo * 100, '{:+.1f}')}, {num(hi * 100, '{:+.1f}')}]pt" if len(d) >= 2 else "—",
                         len(d), num(dk.mean() * 100, "{:+.1f}pt") if len(dk) else "—",
                         pct(x["tank_share"].mean()), pct(x["kp_calc"].mean()), num(x["deaths_per_10min"].mean(), "{:.2f}")])
    return rows


RANGE_HEADERS = ["届け方", "試合", "勝率 [95%区間]", "ダメージ比率", "同じ試合の同クラスとの差（平均）", "その95%区間（連戦単位）",
                 "同クラスがいた試合", "同じ試合の同じ届け方との差（平均）", "被ダメ+軽減比率", "KP", "デス/10分"]


def range_tests(m: pd.DataFrame) -> list[list]:
    """届け方どうしの「同じ試合の同クラスとの差」の比較（置換検定・試合単位）。

    基準は「近接・遠隔スキルなし」。最後の2行は、11/23 の比べ方（近接を1つにまとめたもの）との、つながりを見る参考。
    """
    check_kinds(m)
    rows = []
    base = m[m["kind"] == MELEE_BASE]
    melee_all = m[m["kind"].str.startswith("近接")]
    pairs = []
    for kind in [k for k in KINDS if k != MELEE_BASE]:
        a = m[m["kind"] == kind]
        pairs += [(f"{kind} − {MELEE_BASE}", a, base),
                  (f"{kind} − {MELEE_BASE}（心の鋼・聖体の試合を除く）", a[~a["tankbuild"]], base[~base["tankbuild"]])]
    sk = m[m["kind"] == "遠隔・スキル型"]
    pairs += [("参考: 遠隔・スキル型 − 近接（2つの合計。11/23 の比べ方）", sk, melee_all),
              ("参考: 遠隔・スキル型 − 近接（2つの合計。心の鋼・聖体の試合を除く）", sk[~sk["tankbuild"]],
               melee_all[~melee_all["tankbuild"]])]
    for label, a, b in pairs:
        da, db = a["peer_diff"].dropna() * 100, b["peer_diff"].dropna() * 100
        d, q = perm_test(da, db)
        lo, hi = boot_ci_diff(da, db)
        ref = "（参考）" if min(len(da), len(db)) < 10 else ""
        rows.append([label, num(d, "{:+.1f}pt"), f"[{num(lo, '{:+.1f}')}, {num(hi, '{:+.1f}')}]pt", pfmt(q),
                     f"{len(da)} / {len(db)}{ref}"])
    return rows


def section_range(g: pd.DataFrame, parts: pd.DataFrame) -> None:
    h(2, "13. ダメージの届け方（近接・遠隔）")
    p("- 届け方は4つ。Data Dragon の値で機械的に分けた。**遠隔・スキル型** = 遠隔（通常攻撃の射程が300以上。is_ranged と同じ線）で"
      " info.magic ≥ info.attack（同点はスキル型）。**遠隔・通常攻撃型** = 遠隔で info.attack > info.magic。"
      "info が両方0の体は、最初のタグが Marksman なら通常攻撃型、それ以外はスキル型。")
    p("- 近接は2つに分けた（11/24 から）。**近接・遠隔スキル持ち** = Q・W・E のどれかが、敵にダメージ・射程600以上・"
      "クールダウン10秒以下（どちらも最大ランク）・本人が相手のほうへ移動しない、をすべて満たす。**近接・遠隔スキルなし** = それ以外の近接。"
      f"DD 16.23.1 のチャンプ別 JSON で判定し、通った技を目で確かめたもの（近接90体のうち {len(MELEE_RANGED_SKILL)}体。"
      "判定表はメタメモ meta_notes_ranged_26.23.md の第23波）。")
    p("- 既存の dmg_type 列（AP/AD）は「>」で判定しているため、TF（attack 6・magic 6）が AD になる。この章では使わない。"
      "名前で決める例外（シンジド、メイヘムの AP 型ミス・フォーチュンなど）は、シートの選び方と 13-4 の2つ目の表だけで使い、ほかの表には入れない。")
    p("- 「同じ試合の同クラスとの差」は 9・11・12章と同じ（自分のダメージ比率 − 同じ試合の同クラスの平均。同クラスがいない試合は除く）。"
      "「同じ届け方との差」は、同じ試合の同じ届け方の他プレイヤー（敵味方とも）の平均との差。"
      "「心の鋼・聖体の試合」は、終了時に心の鋼を持っていた試合か、聖体を選んだ試合（タンク型のビルドが混ざるのを除くため）。")
    dmap = delivery_map()
    v = valid(g)
    m = v[v["queue_group"] == "メイヘム"].copy()
    if m.empty:
        p("データなし")
        return
    m["kind"] = m["champion_id"].map(dmap)
    check_kinds(m)
    m["peer_diff"] = m["match_id"].map(mayhem_peer_diff(m, parts))
    m["peer_diff_kind"] = m["match_id"].map(mayhem_peer_diff_kind(m, parts, dmap))
    ids = m["item_ids_final"].fillna("").astype(str).str.split()
    holy = m["augments"].fillna("").astype(str).str.contains("聖体")
    m["tankbuild"] = ids.apply(lambda xs: str(HEARTSTEEL) in xs) | holy

    h(3, "13-1. メイヘム：届け方別")
    p(f"対象: {m['start_ts'].min():%m/%d}〜{m['start_ts'].max():%m/%d} の {len(m)}試合。"
      "区間は連戦（セッション）単位で再標本化した95%区間。同クラスがいた試合が10未満の平均は（参考）。")
    md_table(RANGE_HEADERS, range_rows(m))
    p("届け方どうしの比較（同じ試合の同クラスとの差。差は「比べたもの」の左 − 右。置換検定・試合単位、区間はブートストラップ）:")
    md_table(["比べたもの", "差", "95%区間", "p値", "n（左 / 右）"], range_tests(m))
    pp = mark_me(parts, m)
    pp["kind"] = pp["champion_id"].map(dmap)
    ot = pp[~pp["is_me"]]
    p("参考: 同じ試合の他プレイヤーの、届け方別のダメージ比率（平均）: "
      + "、".join(f"{k} {pct(ot.loc[ot['kind'] == k, 'dmg_share'].mean())}（{int((ot['kind'] == k).sum())}人）" for k in KINDS))

    h(4, "届け方 × クラス（自分の試合）")
    rows = []
    for (kind, cls), x in sorted(m.groupby(["kind", "cls"]), key=lambda kv: (KINDS.index(kv[0][0]), -len(kv[1]))):
        d = x["peer_diff"].dropna()
        rows.append([kind, CLS_JA.get(cls, cls), len(x), wr_cell(int(x["win"].sum()), len(x)), pct(x["dmg_share"].mean()),
                     (num(d.mean() * 100, "{:+.1f}pt") + ("（参考）" if len(d) < 10 else "")) if len(d) else "—", len(d)])
    md_table(["届け方", "クラス", "試合", "勝率 [95%区間]", "ダメージ比率", "同じ試合の同クラスとの差（平均）", "同クラスがいた試合"], rows)

    h(3, "13-2. メイヘム：チャンプ別（遠隔はすべて、近接は3試合以上）")
    rows = []
    for champ, x in sorted(m.groupby("champion"), key=lambda kv: (KINDS.index(kv[1]["kind"].iloc[0]), -len(kv[1]))):
        kind = x["kind"].iloc[0]
        if kind.startswith("近接") and len(x) < 3:
            continue
        d = x["peer_diff"].dropna()
        k = int(x["win"].sum())
        rows.append([champ, kind, CLS_JA.get(x["cls"].iloc[0], x["cls"].iloc[0]), len(x), f"{k}-{len(x) - k}",
                     pct(x["dmg_share"].mean()), num(d.mean() * 100, "{:+.1f}pt") if len(d) else "—", len(d),
                     f"{int(x['tankbuild'].sum())}/{len(x)}"])
    md_table(["チャンプ", "届け方", "クラス", "試合", "勝-敗", "ダメージ比率", "同じ試合の同クラスとの差（平均）",
              "同クラスがいた試合", "心の鋼・聖体の試合"], rows)
    p("試合が少ないチャンプの値は、どれも（参考）。")

    h(3, "13-3. SR：対面とのダメージの比べ（チャンプ × ポジション、3試合以上）")
    p("- 試合終了時の合計なので、勝ち負けの比較には使わない（勝った試合ほど長く戦えて、合計も増えるため）。")
    p("- 「ダメージ比率」はチーム内（5人）の割合。対面は、同じポジションの相手。「比」は 自分のダメージ ÷ 対面のダメージ の中央値。")
    srv = v[v["queue_group"].isin(SR_GROUPS)].copy()
    srv["kind"] = srv["champion_id"].map(dmap)
    known = srv[(srv["position"].fillna("") != "") & srv["opp_champion"].notna()]
    opp = parts[["match_id", "team_id", "position", "dmg_share"]].rename(
        columns={"team_id": "o_team", "position": "o_pos", "dmg_share": "opp_share"})
    k2 = known.merge(opp, on="match_id", how="left")
    k2 = k2[(k2["o_team"] != k2["team_id"]) & (k2["o_pos"] == k2["position"])].copy()
    k2["share_diff"] = k2["dmg_share"] - k2["opp_share"]
    k2["ratio"] = (k2["dmg_champ"] / k2["opp_dmg_champ"]).replace([np.inf, -np.inf], np.nan)
    for bucket, groups in SR_BUCKETS:
        s = k2[k2["queue_group"].isin(groups)]
        rows = []
        for (champ, pos), x in sorted(s.groupby(["champion", "pos_ja"]), key=lambda kv: -len(kv[1])):
            if len(x) < 3:
                continue
            rows.append([champ, pos, x["kind"].iloc[0], f"{len(x)}" + ("（参考）" if len(x) < 10 else ""),
                         f"{pct(x['dmg_share'].mean())} / {pct(x['opp_share'].mean())}",
                         num(x["share_diff"].mean() * 100, "{:+.1f}pt"), num(x["ratio"].median(), "{:.2f}")])
        h(4, bucket)
        md_table(["チャンプ", "ポジション", "届け方", "試合", "ダメージ比率（自分 / 対面）", "差（平均）", "比（中央値）"], rows)
    p(f"ポジションか対面が分からない SR の試合（クライアントから取った試合など）は、入れていない: {len(srv) - len(known)}試合"
      f"（SR の {len(srv)}試合のうち）。")

    base = pd.Timestamp(RANGE_BASELINE)
    h(3, f"13-4. 追跡：{base:%m/%d %H:%M} より後のメイヘム")
    p("遠隔の見直しシート（cheatsheet_ranged_26.23.md）で、メイヘムの並べ方を今の決まり（案C: 遠隔・スキル型 → 遠隔・通常攻撃型 → "
      "近接・遠隔スキル持ち → 近接・遠隔スキルなし）にした後の試合だけ。選び方を変えた効果を見るための表。"
      "目安: 同クラスがいた「遠隔・スキル型」の試合が約30になったら、**同じ期間の「近接・遠隔スキルなし」**と比べる（昔の値とは比べない）。"
      "差が8ポイント以上小さければ、選び方の効果とみる（30試合ずつで見分けられる大きさ。12章の「必要な試合数の目安」）。"
      "遠隔・通常攻撃型と近接・遠隔スキル持ちも、30試合たまったら同じように比べる（参考）。")
    p("表は2つ。1つ目はこの章の機械的な分け方。2つ目は、シートの並べ方と同じ分け方（名前の例外を入れたもの: "
      "シンジドとミス・フォーチュンは遠隔・スキル型、スウェインは近接・遠隔スキル持ち）。**選び方の効果の判定には、2つ目を使う**（シートの6章）。")
    after = m[naive(m["start_ts"]) > base]
    if after.empty:
        p("まだありません。")
    else:
        h(4, "機械的な分け方")
        md_table(RANGE_HEADERS, range_rows(after))
        md_table(["比べたもの", "差", "95%区間", "p値", "n（左 / 右）"], range_tests(after))
        h(4, "シートの並べ方と同じ分け方（名前の例外を入れたもの。判定に使う）")
        dmap_ex = delivery_map_sheet(dmap)
        ex = after.copy()
        ex["kind"] = ex["champion_id"].map(dmap_ex)
        ex["peer_diff_kind"] = ex["match_id"].map(mayhem_peer_diff_kind(ex, parts, dmap_ex))
        md_table(RANGE_HEADERS, range_rows(ex))
        md_table(["比べたもの", "差", "95%区間", "p値", "n（左 / 右）"], range_tests(ex))


def delivery_map_sheet(dmap: dict[int, str]) -> dict[int, str]:
    """シート（cheatsheet_ranged_26.23.md）の並べ方と同じ分け方。機械的な分け方に、名前の例外を入れる。

    シンジド（Q の毒の軌跡）とミス・フォーチュン（メイヘムの AP 型）は遠隔・スキル型。
    スウェイン（11/23 は「近接と同じ扱い」）は、11/24 の第23波で、近接の決まりを Q・W・E に当てて決め直した
    （Q 死の手が射程750・クールダウン3で通る）ので、近接・遠隔スキル持ちと同じ扱い。
    """
    out = dict(dmap)
    exc = {"Singed": "遠隔・スキル型", "MissFortune": "遠隔・スキル型", "Swain": "近接・遠隔スキル持ち"}
    for c in load_ddragon("champion")["data"].values():
        if c["id"] in exc:
            out[int(c["key"])] = exc[c["id"]]
    return out


def main() -> None:
    setup_console()
    setup_mpl()
    FIGURES.mkdir(parents=True, exist_ok=True)
    g, parts, deaths = load()
    OUT.append("# 集計表（自動生成）")
    OUT.append("")
    p(f"生成: {datetime.now():%Y-%m-%d %H:%M}　/　生成元: `claude_works/lol/analyze.py`")
    section_overview(g)
    section_queue_figure(g)
    section_patches(g)
    section_champions(g)
    section_positions(g)
    lobby_benchmark(parts, g)
    section_early(g)
    section_deaths_map(g, deaths)
    section_matchups(g)
    section_builds(g)
    section_sessions(g)
    section_duration(g)
    section_mayhem(g, parts)
    section_account()
    section_trends(g, parts)
    section_reliability(g, parts)
    section_range(g, parts)
    out = REPORTS / "analysis_tables.md"
    out.write_text("\n".join(OUT), encoding="utf-8")
    print(f"書き出し: {out}")
    print(f"図: {sorted(x.name for x in FIGURES.glob('*.png'))}")


if __name__ == "__main__":
    main()
