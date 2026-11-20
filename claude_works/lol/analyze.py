# -*- coding: utf-8 -*-
"""分析: processed CSV → 集計表（Markdown）と図（PNG）。

出力:
  claude_works/reports/analysis_tables.md  自動生成の集計表（レポート本文の根拠）
  claude_works/reports/figures/*.png        図

方針:
  - 勝率は Wilson 95% 区間付き、n<10 は「参考」。リメイク・Bot・練習・チュートリアルは勝率から除外
  - スイフトは経済（10分時点のゴールドが約2倍）と試合時間が違うため、SR の表は「スイフト」と「ドラフト＋ランク」に分ける
  - 勝ち/負け比較は 15 分までの指標に限る（終了時の合計は結果でもあるため）
  - メイヘムは match-v5 では取得できない（403）ため、LCU が保持する最新100試合（11/12〜）から。
    対面がないのでチーム内比率で評価し、同じ試合の同クラスの他プレイヤーと比べる。
    LCU のタイムラインには購入イベントが無いので、心の鋼などは終了時の所持品で判定する
  - セッション（連戦）分析は、メイヘムも見える LCU の保持範囲（in_full_window）に限定する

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
      "クライアント（LCU）が保持する最新100試合から取得 → **メイヘムは "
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


def lobby_benchmark(parts: pd.DataFrame, g: pd.DataFrame) -> None:
    """同じ試合・同じポジションの他プレイヤーとの比較（同じ実力帯の基準として使う）。"""
    h(3, "同じ試合の同ポジション（自分以外の9人中の該当者）との比較")
    v = valid(g)
    rows = []
    for bucket, groups in SR_BUCKETS:
        sr = v[v["queue_group"].isin(groups)]
        if sr.empty:
            continue
        pp = mark_me(parts, sr)
        for pos in ["TOP", "JUNGLE", "MIDDLE"]:
            mine = pp[pp["is_me"] & (pp["position"] == pos)]
            others = pp[(~pp["is_me"]) & (pp["position"] == pos)]
            if mine.empty:
                continue
            for label, col, fmt in [("CS/分", "cs_per_min", "{:.1f}"), ("デス/10分", "deaths_per_10min", "{:.2f}"),
                                    ("視界スコア/分", "vision_per_min", "{:.2f}"), ("ダメージ/分", "dmg_per_min", "{:.0f}"),
                                    ("コントロールワード購入/試合", "control_wards_bought", "{:.1f}"),
                                    ("建物へのダメージ/試合", "dmg_buildings", "{:.0f}")]:
                rows.append([bucket, POS_JA[pos], label, num(mine[col].mean(), fmt), num(others[col].mean(), fmt),
                             len(mine), len(others)])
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
        ax.set_title("連戦の何戦目か・直前の結果と勝率（11/12〜）")
        p(f"![連戦と勝率]({save(fig, 'session_winrate.png')})")
    rows = []
    for lo, hi, lab in [(0, 6, "0–6時"), (6, 12, "6–12時"), (12, 18, "12–18時"), (18, 22, "18–22時"), (22, 24, "22–24時")]:
        x = v[(v["hour"] >= lo) & (v["hour"] < hi)]
        if len(x):
            rows.append([lab, len(x), wr_cell(int(x["win"].sum()), len(x))])
    md_table(["時間帯(JST)", "試合", "勝率 [95%区間]"], rows)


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
    out = REPORTS / "analysis_tables.md"
    out.write_text("\n".join(OUT), encoding="utf-8")
    print(f"書き出し: {out}")
    print(f"図: {sorted(x.name for x in FIGURES.glob('*.png'))}")


if __name__ == "__main__":
    main()
