# -*- coding: utf-8 -*-
"""ランク戦の1試合ごとの表（振り返りの md の材料。自動生成）。

入力: data/raw/riot/matches・timelines（match-v5）、data/static（Data Dragon）、
      data/processed（普段の値と自己テスト）
出力: reports/rank_feedback/rank_game_tables.md（上書き。手で編集しない）

使い方:
  uv run python claude_works/lol/rank_review.py                         # 表を作り直す
  uv run python claude_works/lol/rank_review.py --match JP1_616372462   # その試合の節を表示するだけ（書き込まない）

数字の定義は build_dataset.py と同じにする（process_game() をメモリ上で動かす）。
自己テスト: processed にある試合は、games.csv・timeline_features.csv と同じ値になるかを照らす。
合わなければ書き込まずに止まる（build_dataset.py を変えたのに processed を作り直していない、など）。
"""
from __future__ import annotations

import argparse
import bisect
import math
import statistics
import sys
from collections import Counter, defaultdict
from datetime import datetime

import pandas as pd

from analyze import MAP_MAX_X, MAP_MIN, POS_JA, wilson, wr_cell
from build_dataset import EARLY_DEATH_MIN, JST, Static, process_game, resolve_purchases
from common import PROCESSED, RAW_RIOT, REPORTS, load_json, setup_console

OUT_DIR = REPORTS / "rank_feedback"
OUT_PATH = OUT_DIR / "rank_game_tables.md"
MINUS = "−"
QUEUE_JA = {420: "ソロ/デュオ", 440: "フレックス"}
POS_ORDER = ["TOP", "JUNGLE", "MIDDLE", "BOTTOM", "UTILITY"]
TEAM_JA = {100: "青", 200: "赤"}

FLIP_S = MAP_MIN + MAP_MAX_X           # 14750。analyze.py のデス位置と同じ反転（赤チームでも自陣が左下）
ZONE_OWN, ZONE_ENEMY = 5800, 9000      # analyze.py の (x+y)/2 の線（TOP レーンの両外側タワーの位置）
BUY_GAP_MS = 25_000                    # これ以上空いた買い物は、別の帰還
FIGHT_GAP_MS = 15_000                  # これ以内に続いたキルを、ひとまとまりにする
FIGHT_MIN_KILLS = 3
FIGHT_RADIUS = 3500                    # 同じ場所とみなす距離（まとまりの中心から）
AFTER_DEATH_MS = 90_000                # デスの後に、敵が取ったものを見る長さ
EARLY_MS = EARLY_DEATH_MIN * 60_000    # 14分
CONTROL_WARD = 2055
QUEST_TOP = 1200                       # トップレーンクエスト（ITEM_DESTROYED で完了の時刻。メモ: top-quest-teleport）
SUP_STAGES = {3865: "ワールド アトラス", 3866: "ルーニック コンパス", 3867: "世界の恵み"}
TRINKETS = {3340: "ステルス ワード", 3363: "ファーサイト オルタレーション", 3364: "オラクル レンズ"}

# 定石シート（common/cheatsheet_26.23.md）「レーンの5か条」③の苦手な相手
NIGATE_COMMON = {"ダリウス", "モルデカイザー", "チョ＝ガス", "トリンダメア", "ティーモ", "ヨリック"}
# シンジドのランク/ドラフト用シート 0章「足すこと」の2（Lv6 までファームだけにする相手。1試合だけの相手を含む）
NIGATE_SINGED = {"グウェン", "チョ＝ガス", "ダリウス", "セト"}

# タワーの位置（全試合の BUILDING_KILL で確かめた座標）。(チーム, レーン, 段, x, y)
TURRETS = [
    (100, "TOP", "外側", 981, 10441), (100, "TOP", "内側", 1512, 6699), (100, "TOP", "インヒビター前", 1169, 4287),
    (100, "MID", "外側", 5846, 6396), (100, "MID", "内側", 5048, 4812), (100, "MID", "インヒビター前", 3651, 3696),
    (100, "BOT", "外側", 10504, 1029), (100, "BOT", "内側", 6919, 1483), (100, "BOT", "インヒビター前", 4281, 1253),
    (100, "", "ネクサス前", 1748, 2270), (100, "", "ネクサス前", 2177, 1807),
    (200, "TOP", "外側", 4318, 13875), (200, "TOP", "内側", 7943, 13411), (200, "TOP", "インヒビター前", 10481, 13650),
    (200, "MID", "外側", 8955, 8510), (200, "MID", "内側", 9767, 10113), (200, "MID", "インヒビター前", 11134, 11207),
    (200, "BOT", "外側", 13866, 4505), (200, "BOT", "内側", 13327, 8226), (200, "BOT", "インヒビター前", 13624, 10572),
    (200, "", "ネクサス前", 13052, 12612), (200, "", "ネクサス前", 12611, 13084),
]
LANE_JA = {"TOP_LANE": "TOP", "MID_LANE": "MID", "BOT_LANE": "BOT"}
MONSTER_JA = {"BARON_NASHOR": "バロン", "RIFTHERALD": "ヘラルド", "HORDE": "ヴォイドグラブ", "ATAKHAN": "アタカン"}
DRAGON_JA = {"FIRE_DRAGON": "炎", "WATER_DRAGON": "海", "EARTH_DRAGON": "山", "AIR_DRAGON": "風",
             "HEXTECH_DRAGON": "ヘクステック", "CHEMTECH_DRAGON": "ケミテック", "ELDER_DRAGON": "エルダー"}
SLOT_JA = {0: "Q", 1: "W", 2: "E", 3: "R", 63: "パッシブ"}
ROLE_HOW_JA = {"PRIMARY": "1つ目のロール", "SECONDARY": "2つ目のロール", "FILL_PRIMARY": "1つ目の FILL",
               "FILL_SECONDARY": "2つ目の FILL", "AUTOFILL": "自動で決まった（AUTOFILL）"}
ROLE_JA = {"TOP": "TOP", "JUNGLE": "JG", "MIDDLE": "MID", "BOTTOM": "ADC", "UTILITY": "SUP", "FILL": "FILL",
           "UNSELECTED": "選んでいない"}
CHALLENGES = [  # (キー, 表示名, 書式)。意味がはっきりしているものだけ
    ("laneMinionsFirst10Minutes", "10分までに倒したレーンのミニオン", "n"),
    ("maxCsAdvantageOnLaneOpponent", "対面への CS 差の最大", "n"),
    ("maxLevelLeadLaneOpponent", "対面へのレベル差の最大", "n"),
    ("soloKills", "ソロキル", "n"),
    ("killsNearEnemyTurret", "敵のタワーの近くでのキル", "n"),
    ("killsUnderOwnTurret", "自分のタワーの下でのキル", "n"),
    ("outnumberedKills", "数で負けている場面でのキル", "n"),
    ("survivedSingleDigitHpCount", "体力が1桁から生き残った回数", "n"),
    ("skillshotsHit", "当てたスキルショット", "n"),
    ("skillshotsDodged", "よけたスキルショット", "n"),
    ("enemyChampionImmobilizations", "敵の動きを止めた回数", "n"),
    ("controlWardsPlaced", "コントロールワードを置いた数", "n"),
    ("wardTakedowns", "ワードを壊した数（関与を含む）", "n"),
    ("effectiveHealAndShielding", "味方への回復とシールド（実効）", "n"),
    ("killParticipation", "キル関与率", "%"),
    ("teamDamagePercentage", "チームの与ダメに占める割合", "%"),
    ("damageTakenOnTeamPercentage", "チームの被ダメに占める割合", "%"),
]


# ---------------- 書式 ----------------
def isnan(x) -> bool:
    return x is None or (isinstance(x, float) and math.isnan(x)) or x == ""


def mmss(ms) -> str:
    if isnan(ms):
        return "—"
    s = int(ms // 1000)
    return f"{s // 60}:{s % 60:02d}"


def fnum(x, signed: bool = False, dec: int = 0, unit: str = "") -> str:
    if isnan(x):
        return "—"
    v = round(float(x), dec)
    if v == 0:
        v = 0.0
    sign = MINUS if v < 0 else ("+" if signed and v > 0 else "")
    return f"{sign}{abs(v):,.{dec}f}{unit}"


def fpct(x, dec: int = 0) -> str:
    return "—" if isnan(x) else fnum(float(x) * 100, dec=dec, unit="%")


def md_table(lines: list[str], headers: list[str], rows: list[list]) -> None:
    lines.append("| " + " | ".join(headers) + " |")
    lines.append("|" + "|".join("---" for _ in headers) + "|")
    for r in rows:
        lines.append("| " + " | ".join(str(c) for c in r) + " |")
    lines.append("")


# ---------------- 場所 ----------------
def own_view(x: float, y: float, team: int) -> tuple[float, float]:
    """自陣が左下になる座標（赤チームは反対角線で反転。analyze.py と同じ）。"""
    return (FLIP_S - y, FLIP_S - x) if team == 200 else (x, y)


ZONE_NAMES = ("自分の外側タワーより後ろ", "両方の外側タワーの間", "敵の外側タワーより奥")


def zone3(x: float, y: float, team: int) -> str:
    """3分け（analyze.py のデス位置と同じ線。名前は TOP レーンでの意味）。"""
    X, Y = own_view(x, y, team)
    d = (X + Y) / 2
    return ZONE_NAMES[0] if d < ZONE_OWN else (ZONE_NAMES[2] if d > ZONE_ENEMY else ZONE_NAMES[1])


def area(x: float, y: float, team: int) -> str:
    """おおまかな区域（目安）。"""
    X, Y = own_view(x, y, team)
    if X < 4500 and Y < 4500 and X + Y < 8000:
        return "自陣の基地"
    if X > FLIP_S - 4500 and Y > FLIP_S - 4500 and X + Y > 2 * FLIP_S - 8000:
        return "敵の基地"
    if (X < 2700 and Y >= 4500) or (Y > 12100 and X <= 10300) or (X < 4000 and Y > 11000):
        return "TOP レーン"
    if (Y < 2700 and X >= 4500) or (X > 12100 and Y <= 10300) or (Y < 4000 and X > 11000):
        return "BOT レーン"
    if abs(X - Y) < 1400:
        return "MID レーン"
    if abs(X + Y - FLIP_S) < 1400:
        return "川"
    return "自陣のジャングル" if X + Y < FLIP_S else "敵陣のジャングル"


def dist(a: tuple[float, float], b: tuple[float, float]) -> float:
    return math.hypot(a[0] - b[0], a[1] - b[1])


# ---------------- 1試合の材料 ----------------
class Game:
    def __init__(self, mid: str, match: dict, tl: dict, me_puuid: str, st: Static, proc_games: pd.DataFrame | None):
        self.mid = mid
        self.st = st
        self.info = match["info"]
        self.frames = tl["info"]["frames"]
        self.frame_ts = [f.get("timestamp", i * 60000) for i, f in enumerate(self.frames)]
        self.events = sorted((e for f in self.frames for e in f.get("events", [])), key=lambda e: e.get("timestamp", 0))
        self.parts = self.info["participants"]
        self.p = {p["participantId"]: p for p in self.parts}
        self.me_raw = next(p for p in self.parts if p.get("puuid") == me_puuid)
        self.me = self.me_raw["participantId"]
        self.team = self.me_raw["teamId"]
        self.pos = self.me_raw.get("teamPosition") or ""

        acc: dict = {"games": [], "parts": [], "feats": [], "deaths": [], "purchases": [], "skills": [],
                     "unknown_items": Counter()}
        process_game(mid, self.info, me_puuid, self.frames, "match-v5", st, acc)
        self.g = acc["games"][0]
        self.feat = acc["feats"][0] if acc["feats"] else {}
        # 購入の時刻は、丸めた time_min ではなく、記録のミリ秒を使う（ITEM_UNDO は build_dataset と同じ扱い）
        self.bought = resolve_purchases(self.events, self.me_raw["participantId"])
        self.legendary: list[tuple[int, int]] = []
        for b in self.bought:
            if st.item.get(b["item"], {}).get("legendary") and b["item"] not in [x[1] for x in self.legendary]:
                self.legendary.append((b["t"], b["item"]))
        self.boots = next(((b["t"], b["item"]) for b in self.bought if st.item.get(b["item"], {}).get("boots_t2")), None)
        self.start = datetime.fromtimestamp((self.info.get("gameStartTimestamp") or self.info.get("gameCreation")) / 1000, JST)
        self.queue = self.info.get("queueId")
        self.dur_s = int(self.info.get("gameDuration", 0))

        # 対面（process_game と同じ: 相手チームで同じ位置の最初の人）。SUP はボットの2人
        enemies = [p for p in self.parts if p["teamId"] != self.team]
        self.opp = next((p["participantId"] for p in enemies if self.pos and p.get("teamPosition") == self.pos), None)
        self.enemy_by_pos = {p.get("teamPosition"): p["participantId"] for p in reversed(enemies)}
        self.ally_by_pos = {p.get("teamPosition"): p["participantId"] for p in reversed(self.parts) if p["teamId"] == self.team}
        if self.pos == "UTILITY":
            self.lane_opps = [x for x in (self.enemy_by_pos.get("BOTTOM"), self.enemy_by_pos.get("UTILITY")) if x]
        else:
            self.lane_opps = [self.opp] if self.opp else []
        self.enemy_jg = self.enemy_by_pos.get("JUNGLE")

        self.levels: dict[int, list[tuple[int, int]]] = defaultdict(list)
        for e in self.events:
            if e.get("type") == "LEVEL_UP":
                self.levels[e["participantId"]].append((e["timestamp"], e["level"]))
        self.turret_dead: dict[int, int] = {}
        for e in self.events:
            if e.get("type") == "BUILDING_KILL" and e.get("buildingType") == "TOWER_BUILDING":
                pos = e.get("position") or {}
                cands = [(dist((t[3], t[4]), (pos.get("x", 0), pos.get("y", 0))), i)
                         for i, t in enumerate(TURRETS) if t[0] == e.get("teamId")]
                if cands:
                    d, i = min(cands)
                    if d < 400 and i not in self.turret_dead:
                        self.turret_dead[i] = e["timestamp"]
        self.proc = None
        if proc_games is not None:
            r = proc_games[proc_games["match_id"] == mid]
            self.proc = r.iloc[0] if len(r) else None

    # ---- 名前 ----
    def champ(self, pid: int) -> str:
        p = self.p.get(pid)
        if not p:
            return "（ミニオン・タワーなど）"
        return str(self.st.champ_attr(int(p.get("championId") or 0), "name", p.get("championName")) or "?")

    def label(self, pid: int) -> str:
        p = self.p.get(pid)
        if not p:
            return self.champ(pid)
        return f"{self.champ(pid)}（{POS_JA.get(p.get('teamPosition') or '', '-')}）"

    def slug(self, pid: int) -> str:
        return (self.p[pid].get("championName") or "").lower()

    @property
    def remake(self) -> bool:
        return bool(self.g.get("remake"))

    @property
    def win(self) -> bool:
        return bool(self.me_raw.get("win"))

    def result_ja(self) -> str:
        if self.remake:
            return "リメイク"
        return "勝ち" if self.win else "負け"

    def opp_text(self) -> str:
        return "・".join(self.champ(x) for x in self.lane_opps) or "—"

    def title(self) -> str:
        return (f"{self.start:%m/%d %H:%M} {self.champ(self.me)}（{POS_JA.get(self.pos, '-')}）"
                f"対 {self.opp_text()}：{self.result_ja()}")

    def filename(self) -> str:
        opp = "_".join(self.slug(x) for x in self.lane_opps) or "unknown"
        return f"{self.start:%Y%m%d_%H%M}_{self.slug(self.me)}_vs_{opp}_rank.md"

    # ---- 時刻の値 ----
    def level_at(self, pid: int, ts: int) -> int:
        """ts より前のレベル。キルと同じ時刻の LEVEL_UP（そのキルの経験値で上がった分）は入れない。"""
        lv = 1
        for t, l in self.levels.get(pid, []):
            if t < ts:
                lv = max(lv, l)
        return lv

    def frame_index_before(self, ts: int) -> int:
        return max(0, bisect.bisect_right(self.frame_ts, ts) - 1)

    def frame_nearest(self, ts: int) -> int:
        i = self.frame_index_before(ts)
        if i + 1 < len(self.frames) and abs(self.frame_ts[i + 1] - ts) < abs(self.frame_ts[i] - ts):
            return i + 1
        return i

    def pf(self, i: int, pid: int) -> dict:
        return (self.frames[i].get("participantFrames") or {}).get(str(pid)) or {}

    def team_of(self, pid: int) -> int | None:
        p = self.p.get(pid)
        return p["teamId"] if p else None

    def alive_turret_near(self, x: float, y: float, ts: int, own: bool) -> tuple[str, float] | None:
        best = None
        for i, t in enumerate(TURRETS):
            if (t[0] == self.team) != own:
                continue
            if self.turret_dead.get(i, 10**12) <= ts:
                continue
            d = dist((t[3], t[4]), (x, y))
            if best is None or d < best[1]:
                best = (f"{'自分' if own else '敵'}の {t[1] + ' ' if t[1] else ''}{t[2]}タワー", d)
        return best

    def gold_team(self, i: int) -> dict[int, int]:
        out: dict[int, int] = defaultdict(int)
        for pid, p in self.p.items():
            out[p["teamId"]] += self.pf(i, pid).get("totalGold", 0) or 0
        return out

    # ---- イベント ----
    def kills(self) -> list[dict]:
        return [e for e in self.events if e.get("type") == "CHAMPION_KILL"]

    def my_deaths(self) -> list[dict]:
        return [e for e in self.kills() if e.get("victimId") == self.me]

    def involved(self, e: dict) -> list[int]:
        ids = [e.get("killerId")] + list(e.get("assistingParticipantIds") or [])
        return [int(i) for i in ids if isinstance(i, int) and i in self.p]

    def death_shape(self, e: dict) -> str:
        inv = self.involved(e)
        killer = e.get("killerId")
        if killer not in self.p:
            return "処刑（タワー・ミニオンなど）" + (f"。助けた敵 {len(inv)}人" if inv else "")
        n = len(inv)
        if self.pos != "UTILITY":
            if killer in self.lane_opps and n == 1:
                return "対面と1対1"
        elif set(inv) <= set(self.lane_opps):
            return f"ボットの相手だけ（{n}人）"
        tags = []
        if self.enemy_jg in inv:
            tags.append("相手 JG が関わった")
        if any(x in self.lane_opps for x in inv):
            tags.append("対面が関わった")
        return "・".join(tags + [f"敵 {n}人"])

    def dmg_text(self, e: dict) -> tuple[str, dict]:
        champ: dict[int, dict] = {}
        other: Counter = Counter()
        for x in e.get("victimDamageReceived") or []:
            d = (x.get("physicalDamage") or 0) + (x.get("magicDamage") or 0) + (x.get("trueDamage") or 0)
            if d <= 0:
                continue
            t, pid = x.get("type"), x.get("participantId") or 0
            if t == "OTHER" and pid in self.p and self.team_of(pid) == self.team:
                other["味方の名前で記録された分（記録の誤りとみられる）"] += d
            elif t == "OTHER" and pid in self.p:
                c = champ.setdefault(pid, {"total": 0, "basic": 0, "parts": Counter()})
                c["total"] += d
                if x.get("basic"):
                    c["basic"] += d
                else:
                    sn, slot = (x.get("spellName") or "").strip(), x.get("spellSlot")
                    if sn and slot in SLOT_JA:
                        c["parts"][f"{SLOT_JA[slot]}（{sn}）"] += d
                    elif sn:
                        c["parts"][f"その他（{sn}）"] += d
                    else:
                        c["parts"]["名前なし"] += d
            elif t == "MINION":
                other["ミニオン"] += d
            elif t == "TOWER":
                other["タワー"] += d
            elif t == "MONSTER":
                other["モンスター"] += d
            else:
                other["その他"] += d
        total = sum(c["total"] for c in champ.values()) + sum(other.values())
        segs = []
        for pid, c in sorted(champ.items(), key=lambda kv: -kv[1]["total"]):
            inner = []
            if c["basic"]:
                inner.append(f"通常攻撃 {fnum(c['basic'])}")
            inner += [f"{k} {fnum(v)}" for k, v in c["parts"].most_common()]
            segs.append(f"{self.label(pid)} {fnum(c['total'])}〔{'・'.join(inner)}〕")
        for k, v in other.most_common():
            segs.append(f"{k} {fnum(v)}（{fpct(v / total) if total else '—'}）")
        stats = {"total": total, "minion": other.get("ミニオン", 0), "tower": other.get("タワー", 0)}
        return (f"計 {fnum(total)} = " + "、".join(segs)) if segs else "記録なし", stats

    def enemy_gains(self, ts: int) -> str:
        out, plates, allies = [], Counter(), 0
        for e in self.events:
            t = e.get("timestamp", 0)
            if not (ts < t <= ts + AFTER_DEATH_MS):
                continue
            typ = e.get("type")
            if typ == "BUILDING_KILL" and e.get("teamId") == self.team:
                out.append(f"{mmss(t)} {self.building_name(e)}")
            elif typ == "TURRET_PLATE_DESTROYED" and e.get("teamId") == self.team:
                plates[LANE_JA.get(str(e.get("laneType")), "?")] += 1
            elif typ == "ELITE_MONSTER_KILL" and e.get("killerTeamId") in (100, 200) and e.get("killerTeamId") != self.team:
                out.append(f"{mmss(t)} {self.monster_name(e)}")
            elif typ == "CHAMPION_KILL" and self.team_of(e.get("victimId")) == self.team and e.get("victimId") != self.me:
                allies += 1
        if plates:
            out.insert(0, "プレートの記録 " + "・".join(f"{k} {v}件" for k, v in plates.items()))
        if allies:
            out.append(f"味方のデス {allies}")
        return "、".join(out) if out else "なし"

    def building_name(self, e: dict) -> str:
        side = "自分" if e.get("teamId") == self.team else "敵"
        lane = LANE_JA.get(str(e.get("laneType")), "")
        if e.get("buildingType") == "INHIBITOR_BUILDING":
            return f"{side}の {lane} インヒビター"
        tier = {"OUTER_TURRET": "外側", "INNER_TURRET": "内側", "BASE_TURRET": "インヒビター前",
                "NEXUS_TURRET": "ネクサス前"}.get(str(e.get("towerType")), "")
        return f"{side}の {lane} {tier}タワー"

    def monster_name(self, e: dict) -> str:
        m = e.get("monsterType")
        if m == "DRAGON":
            sub = str(e.get("monsterSubType"))
            return f"ドラゴン（{DRAGON_JA.get(sub, sub)}）"
        return MONSTER_JA.get(str(m), str(m))

    def my_role_in(self, e: dict) -> str:
        if e.get("killerId") == self.me:
            return "キル"
        if self.me in (e.get("assistingParticipantIds") or []):
            return "アシスト"
        return ""

    def my_pos_at(self, ts: int) -> tuple[tuple[float, float] | None, int]:
        i = self.frame_nearest(ts)
        pos = self.pf(i, self.me).get("position")
        if not pos:
            return None, 0
        return (pos["x"], pos["y"]), int(round((self.frame_ts[i] - ts) / 1000))

    def trips(self) -> list[dict]:
        """買い物のまとまり（帰還）。ITEM_UNDO で取り消した購入は除く。"""
        evs = []
        for e in self.events:
            if e.get("participantId") != self.me:
                continue
            t = e.get("type")
            if t == "ITEM_PURCHASED":
                evs.append({"t": e["timestamp"], "kind": "buy", "item": e.get("itemId")})
            elif t == "ITEM_SOLD":
                evs.append({"t": e["timestamp"], "kind": "sell", "item": e.get("itemId")})
            elif t == "ITEM_UNDO" and e.get("beforeId"):
                for i in range(len(evs) - 1, -1, -1):
                    if evs[i]["kind"] == "buy" and evs[i]["item"] == e["beforeId"]:
                        evs.pop(i)
                        break
        out: list[dict] = []
        for ev in evs:
            if out and ev["t"] - out[-1]["end"] <= BUY_GAP_MS:
                out[-1]["evs"].append(ev)
                out[-1]["end"] = ev["t"]
            else:
                out.append({"start": ev["t"], "end": ev["t"], "evs": [ev]})
        deaths = [d["timestamp"] for d in self.my_deaths()]
        prev_start = -1
        for tr in out:
            last_death = max((d for d in deaths if d < tr["start"]), default=None)
            tr["after_death"] = last_death is not None and last_death > prev_start
            prev_start = tr["start"]
            i = self.frame_index_before(tr["start"])
            tr["gold_before"] = self.pf(i, self.me).get("currentGold")
            tr["gold_sec"] = int((tr["start"] - self.frame_ts[i]) / 1000)
            tr["cw"] = sum(1 for ev in tr["evs"] if ev["kind"] == "buy" and ev["item"] == CONTROL_WARD)
        return out

    def items_text(self, evs: list[dict], kind: str) -> str:
        c = Counter(self.st.item_name(ev["item"]) for ev in evs if ev["kind"] == kind)
        return "・".join(f"{k}×{v}" if v > 1 else k for k, v in c.items())


# ---------------- 節を書く ----------------
def section_game(n: int, gm: Game, base: dict, lines: list[str]) -> dict:
    """1試合の節を lines に足し、0章の集計に使う値を返す。"""
    L = lines
    me_p = gm.me_raw
    ret: dict = {"n": n, "gm": gm}
    L.append(f"## {n}. {gm.title()}")
    L.append("")
    exists = (OUT_DIR / gm.filename()).exists()
    L.append(f"- 試合 ID: `{gm.mid}`")
    L.append(f"- 振り返りのファイル: " + (f"[{gm.filename()}]({gm.filename()})" if exists else f"（未作成。名前の案: `{gm.filename()}`）"))
    L.append("")
    if gm.remake:
        L.append(f"リメイク（{mmss(gm.dur_s * 1000)}）です。勝敗と振り返りの対象外です。")
        L.append("")
        return ret

    # ---- n-1 基本 ----
    L.append(f"### {n}-1 基本")
    L.append("")
    prefs = (me_p.get("selectedRolePreferences") or "").split(".")
    if len(prefs) >= 4:
        role = (f"1つ目 {ROLE_JA.get(prefs[2], prefs[2])}・2つ目 {ROLE_JA.get(prefs[3], prefs[3])} → "
                f"{ROLE_JA.get(prefs[0], prefs[0])}（{ROLE_HOW_JA.get(prefs[1], prefs[1])}）"
                f"。原文 `{me_p.get('selectedRolePreferences')}`")
    else:
        role = f"原文 `{me_p.get('selectedRolePreferences') or '—'}`"
    surr = bool(me_p.get("gameEndedInSurrender"))
    res = gm.result_ja() + (("（相手の降参）" if gm.win else "（味方の降参）") if surr else "")
    sess = "—"
    if gm.proc is not None and not isnan(gm.proc.get("game_in_session")):
        prev = gm.proc.get("prev_result_in_session")
        sess = (f"その日の連戦の {int(gm.proc['game_in_session'])}試合目（ランク・ドラフト・スイフト・メイヘムを数える）"
                + (f"。前の試合は{prev}" if isinstance(prev, str) and prev else "。最初の試合"))
    rows = [
        ["日時（日本時間）", f"{gm.start:%Y-%m-%d %H:%M}"],
        ["キュー", f"{QUEUE_JA.get(gm.queue, gm.queue)}（queue {gm.queue}）"],
        ["パッチ", gm.g.get("patch")],
        ["試合時間", mmss(gm.dur_s * 1000)],
        ["結果", res],
        ["チーム", f"{TEAM_JA.get(gm.team)}（teamId {gm.team}）"],
        ["ロールの選び方（読みは推測）", role],
        ["連戦", sess],
        ["K/D/A", f"{me_p.get('kills')}/{me_p.get('deaths')}/{me_p.get('assists')}"],
    ]
    md_table(L, ["項目", "値"], rows)

    # ---- n-2 両チーム ----
    L.append(f"### {n}-2 両チーム（名前は出さない）")
    L.append("")
    rows = []
    for tid in (gm.team, 300 - gm.team):
        tparts = sorted((p for p in gm.parts if p["teamId"] == tid),
                        key=lambda p: POS_ORDER.index(p.get("teamPosition")) if p.get("teamPosition") in POS_ORDER else 9)
        for p in tparts:
            pid = p["participantId"]
            mark = "あなた" if pid == gm.me else ("対面" if pid in gm.lane_opps else "")
            rows.append([("味方" if tid == gm.team else "敵") + f"（{TEAM_JA.get(tid)}）",
                         POS_JA.get(p.get("teamPosition") or "", "-"), gm.champ(pid),
                         f"{p.get('kills')}/{p.get('deaths')}/{p.get('assists')}",
                         fnum((p.get("totalMinionsKilled") or 0) + (p.get("neutralMinionsKilled") or 0)),
                         fnum(p.get("goldEarned")), fnum(p.get("totalDamageDealtToChampions")),
                         fnum(p.get("totalDamageTaken")), fnum(p.get("visionScore")), mark])
    md_table(L, ["チーム", "位置", "チャンプ", "K/D/A", "CS", "ゴールド", "与ダメ", "被ダメ", "視界", "印"], rows)
    L.append("試合が終わったときの合計です。勝敗の理由の説明には使いません（CLAUDE.md）。")
    L.append("")

    # ---- n-3 スペル・ルーン・アイテム・スキル ----
    L.append(f"### {n}-3 あなたのスペル・ルーン・アイテム・スキル")
    L.append("")
    s1 = gm.st.spell.get(int(me_p.get("summoner1Id") or 0), "?")
    s2 = gm.st.spell.get(int(me_p.get("summoner2Id") or 0), "?")
    rows = [
        ["サモナースペル（使った回数）", f"D: {s1}（{me_p.get('summoner1Casts')}回）・F: {s2}（{me_p.get('summoner2Casts')}回）"],
        ["キーストーン", gm.g.get("keystone")],
        ["メイン", f"{gm.g.get('primary_tree')}: {gm.g.get('primary_runes')}"],
        ["サブ", f"{gm.g.get('secondary_tree')}: {gm.g.get('secondary_runes')}"],
        ["シャード", gm.g.get("shards")],
        ["最終アイテム", gm.g.get("items_final")],
        ["最初の買い物", gm.feat.get("first_buy") or "—"],
        ["スキル（Lv1〜3・上げた順・最大にした順）",
         f"{gm.feat.get('skill_first3')}・{gm.feat.get('skill_order')}・{gm.feat.get('skill_max_order')}"],
        ["スキルを使った回数", "・".join(f"{k} {me_p.get(f'spell{i}Casts')}" for i, k in enumerate("QWER", 1))],
    ]
    md_table(L, ["項目", "値"], rows)

    # ---- n-4 レーン ----
    L.append(f"### {n}-4 レーン（5・10・15分の記録）")
    L.append("")
    f = gm.feat
    opp_label = gm.label(gm.opp) if gm.opp else "—"
    L.append(f"対面: {opp_label}（同じ位置の相手。build_dataset.py と同じ決め方）。CS はジャングルのモンスターを含みます。")
    L.append("")
    rows = []
    for m in (5, 10, 15):
        rows.append([f"{m}分",
                     f"{fnum(f.get(f'cs_{m}'))} / {fnum(f.get(f'opp_cs_{m}'))}（{fnum(f.get(f'cs_diff_{m}'), True)}）",
                     f"{fnum(f.get(f'gold_{m}'))} / {fnum(f.get(f'opp_gold_{m}'))}（{fnum(f.get(f'gold_diff_{m}'), True)}）",
                     f"{fnum(f.get(f'xp_diff_{m}'), True)}",
                     f"{fnum(f.get(f'level_{m}'))} / {fnum(f.get(f'opp_level_{m}'))}"])
    md_table(L, ["時刻", "CS あなた / 対面（差）", "ゴールド あなた / 対面（差）", "XP の差", "レベル あなた / 対面"], rows)
    if gm.pos == "UTILITY":
        adc = gm.ally_by_pos.get("BOTTOM")
        rows = []
        for m in (5, 10, 15):
            if m >= len(gm.frames):
                continue
            mine = sum(gm.pf(m, x).get("totalGold", 0) or 0 for x in (gm.me, adc) if x)
            theirs = sum(gm.pf(m, x).get("totalGold", 0) or 0 for x in gm.lane_opps)
            rows.append([f"{m}分", fnum(mine), fnum(theirs), fnum(mine - theirs, True)])
        L.append(f"ボットの2対2（味方: あなた＋{gm.label(adc) if adc else '—'}、相手: {gm.opp_text()}）のゴールドの合計")
        L.append("")
        md_table(L, ["時刻", "味方の2人", "相手の2人", "差"], rows)

    # ---- n-5 普段の値 ----
    b = base.get(gm.mid)
    L.append(f"### {n}-5 普段の値との比べ")
    L.append("")
    deaths = gm.my_deaths()
    early = [d for d in deaths if d["timestamp"] < EARLY_MS]
    solo14 = [d for d in early if gm.pos != "UTILITY" and d.get("killerId") in gm.lane_opps and len(gm.involved(d)) == 1]
    ret.update({"early": len(early), "solo14": len(solo14),
                "first_death": deaths[0]["timestamp"] if deaths else None})
    # 比べの物差し: 14分前の1分ごとの記録で、あなたのレベルが対面より下だった回数（1〜13分）
    if gm.opp:
        lv_frames = [(gm.pf(m, gm.me).get("level"), gm.pf(m, gm.opp).get("level"))
                     for m in range(1, min(EARLY_DEATH_MIN, len(gm.frames) - 1))]
        lv_frames = [(a_, b_) for a_, b_ in lv_frames if a_ and b_]
        ret["lv_frames"] = len(lv_frames)
        ret["lv_frames_lower"] = sum(1 for a_, b_ in lv_frames if a_ < b_)
        ret["lv_frames_same"] = sum(1 for a_, b_ in lv_frames if a_ == b_)
    mins = gm.dur_s / 60
    vis_pm = (me_p.get("visionScore") or 0) / mins if mins else None
    if b:
        L.append(f"普段の値: この試合より前の、{b['label']}（n = {b['n']}。processed の値）の中央値です。")
        L.append("")
        rows = [
            ["14分前のデス", fnum(len(early)), fnum(b.get("deaths_before_14"), dec=1)],
            ["14分前の、対面との1対1のデス", fnum(len(solo14)) if gm.pos != "UTILITY" else "—（SUP は数えない）",
             fnum(b.get("solo14"), dec=1) if gm.pos != "UTILITY" else "—"],
            ["最初のデス", mmss(deaths[0]["timestamp"]) if deaths else "なし", mmss(b["first_death_min"] * 60000) if not isnan(b.get("first_death_min")) else "—"],
        ]
        if gm.pos != "UTILITY":
            rows += [["CS差@10", fnum(f.get("cs_diff_10"), True), fnum(b.get("cs_diff_10"), True, 1)],
                     ["ゴールド差@15", fnum(f.get("gold_diff_15"), True), fnum(b.get("gold_diff_15"), True)]]
        rows += [
            ["1つ目の完成品の時刻", (f"{gm.st.item_name(gm.legendary[0][1])}（{mmss(gm.legendary[0][0])}）" if gm.legendary else "なし"),
             mmss(b["item1_min"] * 60000) if not isnan(b.get("item1_min")) else "—"],
            ["15分前に買ったコントロールワード", fnum(f.get("control_wards_before_15")), fnum(b.get("control_wards_before_15"), dec=1)],
            ["視界スコア（1分あたり）", fnum(vis_pm, dec=2), fnum(b.get("vision_per_min"), dec=2)],
        ]
        md_table(L, ["指標", "この試合", "普段（中央値）"], rows)
    else:
        L.append("普段の値: 比べる試合がありません。")
        L.append("")

    # ---- n-6 チームのゴールド差 ----
    L.append(f"### {n}-6 チームのゴールド差とキル数（味方 − 敵）")
    L.append("")
    # 最後のフレームは試合終了の時刻（1分刻みではない）なので、「○分」には使わない
    marks = [m for m in (5, 10, 15, 20, 25, 30, 35, 40) if m < len(gm.frames) - 1]
    last = len(gm.frames) - 1
    heads, gd, kd = [], [], []
    kills = gm.kills()
    for m in marks + [last]:
        ts = gm.frame_ts[m]
        gt = gm.gold_team(m)
        heads.append(f"{m}分" if m in marks else f"最後（{mmss(ts)}）")
        gd.append(fnum(gt[gm.team] - gt[300 - gm.team], True))
        mine_k = sum(1 for e in kills if e["timestamp"] <= ts and gm.team_of(e.get("killerId")) == gm.team)
        their_k = sum(1 for e in kills if e["timestamp"] <= ts and gm.team_of(e.get("victimId")) == gm.team)
        kd.append(f"{mine_k}-{their_k}")
    md_table(L, ["指標"] + heads, [["ゴールド差"] + gd, ["キル（味方-敵）"] + kd])
    ret["team_gold_15"] = None
    if 15 < len(gm.frames):
        gt = gm.gold_team(15)
        ret["team_gold_15"] = gt[gm.team] - gt[300 - gm.team]

    # ---- n-7 デス ----
    L.append(f"### {n}-7 デス（1回ずつ）")
    L.append("")
    L.append("受けたダメージは、記録の `victimDamageReceived`（倒される直前の分）です。出どころは participantId で決めています。"
             "体力と所持金は、デスより前の、1分ごとの記録です。")
    L.append("")
    minion_heavy = tower_hit = jg_forward = nigate_low = 0
    lv_cmp: Counter = Counter()
    opp_name = gm.champ(gm.opp) if gm.opp else ""
    nigate = opp_name in NIGATE_COMMON or (gm.champ(gm.me) == "シンジド" and opp_name in NIGATE_SINGED)
    for k, d in enumerate(deaths, 1):
        ts = d["timestamp"]
        killer = d.get("killerId")
        helpers = [x for x in (d.get("assistingParticipantIds") or []) if x in gm.p]
        pos = d.get("position") or {}
        x, y = pos.get("x", 0), pos.get("y", 0)
        my_lv = gm.level_at(gm.me, ts)
        k_lv = gm.level_at(killer, ts) if killer in gm.p else None
        dtext, dst = gm.dmg_text(d)
        own_t = gm.alive_turret_near(x, y, ts, own=True)
        en_t = gm.alive_turret_near(x, y, ts, own=False)
        i = gm.frame_index_before(ts)
        sec = int((ts - gm.frame_ts[i]) / 1000)
        mine_pf, k_pf = gm.pf(i, gm.me), gm.pf(i, killer) if killer in gm.p else {}
        bought_between = any(e.get("type") == "ITEM_PURCHASED" and e.get("participantId") == gm.me
                             and gm.frame_ts[i] < e["timestamp"] <= ts for e in gm.events)
        died_between = any(gm.frame_ts[i] < x["timestamp"] < ts for x in deaths)
        hp = mine_pf.get("championStats") or {}
        khp = k_pf.get("championStats") or {}
        z = zone3(x, y, gm.team)
        shape = gm.death_shape(d)
        bounty = d.get("bounty")
        minion_share = dst["minion"] / dst["total"] if dst["total"] else 0
        if ts < EARLY_MS:
            if minion_share >= 0.2:
                minion_heavy += 1
            if dst["tower"] > 0:
                tower_hit += 1
            if gm.enemy_jg in gm.involved(d) and z in ZONE_NAMES[1:]:
                jg_forward += 1
            if nigate and killer in gm.lane_opps and my_lv <= 5:
                nigate_low += 1
            if shape == "対面と1対1" and k_lv:
                cmp_ = "lower" if my_lv < k_lv else ("same" if my_lv == k_lv else "higher")
                lv_cmp[cmp_] += 1
                if "first_solo_cmp" not in ret:
                    ret["first_solo_cmp"] = cmp_
        L.append(f"- **デス{k} {mmss(ts)}**（レベル: あなた {my_lv}" + (f"／{gm.champ(killer)} {k_lv}" if k_lv else "") + "）")
        L.append(f"  - 倒した相手: {gm.label(killer)}。助けた相手: {('、'.join(gm.label(h) for h in helpers)) or 'なし'}。形: **{shape}**")
        L.append(f"  - 場所: {z}（3分け）・{area(x, y, gm.team)}（区域の目安）。座標 ({x}, {y})")
        L.append("  - 残っていた一番近いタワー: "
                 + "、".join(f"{t[0]} {fnum(t[1])}" for t in (own_t, en_t) if t))
        L.append(f"  - 受けたダメージ: {dtext}")
        if hp.get("health") == 0:
            note = "（記録の時刻には、あなたは倒されていた。体力と所持金は当てにならない）"
        elif died_between:
            note = "（この間に、あなたは一度倒されている。体力と所持金は当てにならない）"
        elif bought_between:
            note = "（この間に買い物＝帰還があった。体力と所持金は当てにならない）"
        else:
            note = "（この間に買い物なし → デスのときの所持金は少なくともこの額）"
        L.append(f"  - デスの{sec}秒前の記録: 体力 {fnum(hp.get('health'))}/{fnum(hp.get('healthMax'))}"
                 + (f"（{gm.champ(killer)} {fnum(khp.get('health'))}/{fnum(khp.get('healthMax'))}"
                    + ("。相手はその時刻に倒されていた" if khp.get("health") == 0 else "") + "）" if khp else "")
                 + f"、所持金 {fnum(mine_pf.get('currentGold'))}G" + note)
        L.append(f"  - あなたを倒した賞金: {fnum(bounty)}G。90秒以内に敵が取ったもの: {gm.enemy_gains(ts)}")
    if not deaths:
        L.append("デスはありません。")
    L.append("")
    ret.update({"solo14_lower": lv_cmp["lower"], "solo14_same": lv_cmp["same"], "solo14_higher": lv_cmp["higher"]})
    ret.update({"minion_heavy": minion_heavy, "tower_hit": tower_hit, "jg_forward": jg_forward,
                "nigate": nigate, "nigate_low": nigate_low,
                "before3": sum(1 for d in deaths if d["timestamp"] < 180_000)})

    # ---- n-8 キル・アシスト ----
    L.append(f"### {n}-8 キル・アシスト")
    L.append("")
    rows = []
    for e in kills:
        r = gm.my_role_in(e)
        if not r:
            continue
        pos = e.get("position") or {}
        others = [gm.label(x) for x in gm.involved(e) if x != gm.me]
        rows.append([mmss(e["timestamp"]), r, gm.label(e.get("victimId")), "、".join(others) or "なし",
                     f"{zone3(pos.get('x', 0), pos.get('y', 0), gm.team)}・{area(pos.get('x', 0), pos.get('y', 0), gm.team)}"])
    if rows:
        md_table(L, ["時刻", "あなた", "倒した相手", "一緒に関わった味方", "場所（3分け・区域の目安）"], rows)
    else:
        L.append("キルもアシストもありません。")
        L.append("")

    # ---- n-9 オブジェクト ----
    L.append(f"### {n}-9 オブジェクトとタワー")
    L.append("")
    rows = []
    for e in gm.events:
        typ = e.get("type")
        if typ not in ("ELITE_MONSTER_KILL", "BUILDING_KILL"):
            continue
        ts = e["timestamp"]
        if typ == "ELITE_MONSTER_KILL":
            kt = e.get("killerTeamId")
            # killerTeamId 300 は、どちらのチームでもない（ヘラルドが取られずに消えたとき。12/15 に見つけた）
            what, team = gm.monster_name(e), ("味方" if kt == gm.team else ("敵" if kt in (100, 200) else "なし（消えた）"))
        else:
            what = gm.building_name(e)
            team = "敵" if e.get("teamId") == gm.team else "味方"
        r = gm.my_role_in(e) or "—"
        if r != "—" and team == "敵":
            r = f"{r}の記録（敵が取ったもの。取り合いの場にいた印とみられる。推測）"
        where = "—"
        if r == "—":
            mp, off = gm.my_pos_at(ts)
            ep = e.get("position") or {}
            if mp and ep:
                where = (f"{fnum(dist(mp, (ep['x'], ep['y'])))}（{area(mp[0], mp[1], gm.team)}。"
                         f"{abs(off)}秒{'後' if off > 0 else '前'}の記録）")
        rows.append([mmss(ts), what, team, r, where])
    if rows:
        md_table(L, ["時刻", "取ったもの", "取ったチーム", "あなた", "参加しなかったときの、あなたとの距離（目安）"], rows)
    plates = Counter()
    for e in gm.events:
        if e.get("type") == "TURRET_PLATE_DESTROYED":
            owner = "自分" if e.get("teamId") == gm.team else "敵"
            plates[(owner, LANE_JA.get(str(e.get("laneType")), "?"))] += 1
    if plates:
        L.append("プレートの記録（TURRET_PLATE_DESTROYED。試合全体）: "
                 + "、".join(f"{o}の {l} {v}件" for (o, l), v in sorted(plates.items()))
                 + f"。そのうち、あなたが最後の一撃を入れた記録: {fnum(gm.feat.get('plates_by_me'))}件")
        L.append("")

    # ---- n-10 集団戦 ----
    L.append(f"### {n}-10 集団戦（{FIGHT_GAP_MS // 1000}秒以内・{FIGHT_RADIUS:,}以内の場所で続いたキルが{FIGHT_MIN_KILLS}つ以上）")
    L.append("")
    clusters: list[list[dict]] = []
    for e in kills:
        ep = e.get("position") or {}
        here = (ep.get("x", 0), ep.get("y", 0))
        target = None
        for c in reversed(clusters):
            if e["timestamp"] - c[-1]["timestamp"] > FIGHT_GAP_MS:
                continue
            cx = statistics.mean((k.get("position") or {}).get("x", 0) for k in c)
            cy = statistics.mean((k.get("position") or {}).get("y", 0) for k in c)
            if dist(here, (cx, cy)) <= FIGHT_RADIUS:
                target = c
                break
        if target is not None:
            target.append(e)
        else:
            clusters.append([e])
    rows = []
    for c in clusters:
        if len(c) < FIGHT_MIN_KILLS:
            continue
        ours = sum(1 for e in c if gm.team_of(e.get("victimId")) != gm.team)
        theirs = len(c) - ours
        roles = Counter(gm.my_role_in(e) for e in c if gm.my_role_in(e))
        died = any(e.get("victimId") == gm.me for e in c)
        cx = statistics.mean((e.get("position") or {}).get("x", 0) for e in c)
        cy = statistics.mean((e.get("position") or {}).get("y", 0) for e in c)
        inv = "・".join([f"{k} {v}" for k, v in roles.items()] + (["デス"] if died else []))
        if not inv:
            mp, off = gm.my_pos_at(c[0]["timestamp"])
            inv = (f"関わりなし（距離 {fnum(dist(mp, (cx, cy)))}・{area(mp[0], mp[1], gm.team)}。目安）" if mp else "関わりなし")
        rows.append([f"{mmss(c[0]['timestamp'])}〜{mmss(c[-1]['timestamp'])}", f"{ours}-{theirs}",
                     f"{zone3(cx, cy, gm.team)}・{area(cx, cy, gm.team)}", inv])
    if rows:
        md_table(L, ["時刻", "倒した数（味方-敵）", "場所（3分け・区域の目安）", "あなた"], rows)
    else:
        L.append("ありません。")
        L.append("")

    # ---- n-11 帰還と買い物 ----
    L.append(f"### {n}-11 帰還と買い物")
    L.append("")
    trips = gm.trips()
    rows = []
    for k, tr in enumerate(trips):
        kind = "開始時" if k == 0 and tr["start"] < 90_000 else ("デスの後" if tr["after_death"] else "自分で帰った")
        sold = gm.items_text(tr["evs"], "sell")
        rows.append([mmss(tr["start"]), kind,
                     (f"{fnum(tr['gold_before'])}G（{tr['gold_sec']}秒前）" if tr["gold_before"] is not None else "—"),
                     gm.items_text(tr["evs"], "buy") + (f"（売った: {sold}）" if sold else ""), tr["cw"]])
    md_table(L, ["時刻", "種類（目安）", "直前の分の所持金", "買った物", "コントロールワード"], rows)
    returns = [tr for k, tr in enumerate(trips) if not (k == 0 and tr["start"] < 90_000)]
    cw_total = sum(tr["cw"] for tr in trips)
    returns14 = [tr for tr in returns if tr["start"] < EARLY_MS]
    cw14 = sum(tr["cw"] for tr in trips if tr["start"] < EARLY_MS)
    ret.update({"returns14": len(returns14), "cw14": cw14,
                "returns14_death": sum(1 for tr in returns14 if tr["after_death"])})
    leg = [f"{gm.st.item_name(i)}（{mmss(t)}）" for t, i in gm.legendary]
    L.append(f"- 帰還（開始時を除く買い物のまとまり）: {len(returns)}回（14分前 {len(returns14)}回）。"
             f"コントロールワード: 全体 {cw_total}個（14分前 {cw14}個）")
    L.append(f"- 完成品（買った順）: {'、'.join(leg) or 'なし'}")
    if gm.boots:
        L.append(f"- 靴: {gm.st.item_name(gm.boots[1])}（{mmss(gm.boots[0])}）")
    quest = next((e for e in gm.events if e.get("type") == "ITEM_DESTROYED" and e.get("participantId") == gm.me
                  and e.get("itemId") == QUEST_TOP), None)
    if gm.pos == "TOP":
        L.append(f"- TOP のクエスト完了（トップレーンクエストが消えた時刻）: {mmss(quest['timestamp']) if quest else '記録なし'}")
        ret["quest"] = quest["timestamp"] if quest else None
    if gm.pos == "UTILITY":
        st_txt = []
        for iid, name in SUP_STAGES.items():
            e = next((e for e in gm.events if e.get("type") == "ITEM_DESTROYED" and e.get("participantId") == gm.me
                      and e.get("itemId") == iid), None)
            st_txt.append(f"{name}が消えた時刻 {mmss(e['timestamp']) if e else 'なし'}")
        L.append("- サポートアイテムの段階: " + "、".join(st_txt))
    L.append("")

    # ---- n-12 視界 ----
    L.append(f"### {n}-12 視界")
    L.append("")
    wards = [e for e in gm.events if e.get("type") == "WARD_PLACED" and e.get("creatorId") == gm.me]
    wk = [e for e in gm.events if e.get("type") == "WARD_KILL" and e.get("killerId") == gm.me]
    wt = Counter(e.get("wardType") for e in wards)
    wt15 = Counter(e.get("wardType") for e in wards if e["timestamp"] < 900_000)
    rows = [[k, wt15.get(k, 0), v] for k, v in wt.most_common()]
    if rows:
        md_table(L, ["置いたワードの種類（記録の名前）", "15分前", "全体"], rows)
    tr_txt = [f"{TRINKETS[b['item']]}（{mmss(b['t'])}）" for b in gm.bought if b["item"] in TRINKETS]
    L.append(f"- 壊したワード: {len(wk)}個（15分前 {sum(1 for e in wk if e['timestamp'] < 900_000)}個）。"
             f"視界スコア: {fnum(me_p.get('visionScore'))}（1分あたり {fnum(vis_pm, dec=2)}）")
    cw_buys = sum(1 for b in gm.bought if b["item"] == CONTROL_WARD)
    L.append(f"- コントロールワード: 買い物の記録で {cw_buys}個（15分前 {fnum(gm.feat.get('control_wards_before_15'))}個）。"
             f"試合の記録の `visionWardsBoughtInGame` は {me_p.get('visionWardsBoughtInGame')}"
             + (("（買い物の記録と違う。SUP のロールクエストの分などが入るとみられる。推測）" if gm.pos == "UTILITY"
                 else "（買い物の記録と違う。理由は記録からは分からない）")
                if me_p.get("visionWardsBoughtInGame") != cw_buys else "") + "。"
             f"トリンケットの交換: {'、'.join(tr_txt) or 'なし'}")
    L.append("")

    # ---- n-13 定石と照らす材料 ----
    L.append(f"### {n}-13 定石と照らす材料（記録で確かめられるものだけ）")
    L.append("")
    if gm.pos != "UTILITY":
        rows = [
            ["最優先（14分前に、対面との1対1で死なない）", f"{len(solo14)}回（14分前のデスは {len(early)}回）"],
            ["開始3分は、対面と戦わない（シンジド・ガレンのシート0章）", f"3:00 より前のデス {ret['before3']}回"],
            ["定石③（苦手な相手には Lv6 までファームだけ）",
             f"対面 {opp_name} は、一覧に{'入る' if nigate else '入らない'}"
             + (f"。あなたが Lv5 以下のときに対面に倒された回数 {nigate_low}（14分前）" if nigate else "")],
            ["定石②（相手のミニオンが多いときは仕掛けない）",
             f"14分前のデスで、受けたダメージの2割以上がミニオンだった回数 {minion_heavy}（ミニオンの数は記録に無い。目安）"],
            ["定石④（相手 JG の位置が分からないときは、川の角より前に出ない）",
             f"14分前に、中央か敵陣側で、相手 JG が関わったデス {jg_forward}回（相手 JG が見えていたかは記録に無い）"],
            ["定石⑤（帰るたびにコントロールワード）", f"14分前の帰還 {len(returns14)}回、そのうちに買ったコントロールワード {cw14}個"],
            ["タワーの攻撃を受けたデス（14分前）", f"{tower_hit}回（受けたダメージに TOWER があるもの）"],
            ["定石①（体力が半分を切り、相手の方が多いなら下がる）", "判定しない（体力は1分ごとの記録だけ）"],
        ]
    else:
        frames_bot = Counter()
        for m in range(2, min(15, len(gm.frames))):
            pos = gm.pf(m, gm.me).get("position")
            if pos:
                frames_bot[area(pos["x"], pos["y"], gm.team)] += 1
        tot = sum(frames_bot.values())
        lane14 = [d for d in early if set(gm.involved(d)) <= set(gm.lane_opps)]
        rows = [
            ["SUP ②（序盤はボットにいる）",
             f"2〜14分の記録 {tot}回のうち BOT レーン {frames_bot.get('BOT レーン', 0)}回（区域の目安。"
             + "、".join(f"{k} {v}" for k, v in frames_bot.most_common() if k != "BOT レーン") + "）"],
            ["SUP ③（コントロールワードを常に1個）", f"15分前に買った {fnum(gm.feat.get('control_wards_before_15'))}個、置いた（全体）{wt.get('CONTROL_WARD', 0)}個"],
            ["SUP ④（2対2の線引き）", f"14分前のデス {len(early)}回のうち、ボットの相手だけに倒された {len(lane14)}回"],
            ["SUP ⑤（味方に使うスキルは1つ）", f"スキルを使った回数は {n}-3。どれが味方に使ったかは記録に無い"],
            ["定石⑤（帰るたびにコントロールワード）", f"14分前の帰還 {len(returns14)}回、そのうちに買ったコントロールワード {cw14}個"],
        ]
        ret["sup"] = True
    md_table(L, ["決まり（シートの言葉を短くしたもの）", "この試合の記録"], rows)

    # ---- n-14 記録の補足 ----
    ch = me_p.get("challenges") or {}
    rows = []
    for key, name, fmt in CHALLENGES:
        v = ch.get(key)
        if v is None:
            continue
        rows.append([name, f"`{key}`", fpct(v) if fmt == "%" else fnum(v, dec=0 if float(v).is_integer() else 1)])
    if rows:
        L.append(f"### {n}-14 記録の補足（challenges）")
        L.append("")
        md_table(L, ["項目", "記録の名前", "値"], rows)
    return ret


# ---------------- 普段の値 ----------------
def baselines(games: list[Game]) -> dict[str, dict]:
    try:
        g = pd.read_csv(PROCESSED / "games.csv", encoding="utf-8-sig", dtype={"patch": str})
        tf = pd.read_csv(PROCESSED / "timeline_features.csv", encoding="utf-8-sig")
        de = pd.read_csv(PROCESSED / "deaths.csv", encoding="utf-8-sig")
    except FileNotFoundError:
        return {}
    g = g.merge(tf, on="match_id", how="left")
    g = g[g["queue_group"].isin(["ドラフト", "ランク"]) & (~g["remake"].astype(bool))].copy()
    g["vision_per_min"] = g["vision"] / g["duration_min"]
    g["start_dt"] = pd.to_datetime(g["start_ts"], utc=True)
    solo = de[(de["time_min"] < EARLY_DEATH_MIN) & (de["killed_by_lane_opp"] == True) & (de["n_assist"] == 0)]  # noqa: E712
    g["solo14"] = g["match_id"].map(solo.groupby("match_id").size()).fillna(0)
    out = {}
    for gm in games:
        champ, pos = gm.champ(gm.me), gm.pos
        # この試合より前に始まった試合だけ（試合を足しても、前の章の値が変わらないように。12/15 のユーザーの回答）
        before = g[(g["start_dt"] < gm.start) & (g["match_id"] != gm.mid)]
        pool = before[(before["champion"] == champ) & (before["position"] == pos)]
        label = f"ドラフト＋ランクの{champ}（{POS_JA.get(pos, pos)}）"
        if len(pool) < 5:
            pool = before[before["position"] == pos]
            label = f"ドラフト＋ランクの {POS_JA.get(pos, pos)}（チャンプを問わない）"
        if not len(pool):
            continue
        d = {"label": label, "n": len(pool)}
        for c in ("deaths_before_14", "solo14", "first_death_min", "cs_diff_10", "gold_diff_15", "item1_min",
                  "control_wards_before_15", "vision_per_min"):
            s = pd.to_numeric(pool[c], errors="coerce").dropna()
            d[c] = float(s.median()) if len(s) else None
        out[gm.mid] = d
    return out


# ---------------- 自己テスト ----------------
CHECK_FEATS = ["cs_5", "cs_10", "cs_15", "cs_diff_5", "cs_diff_10", "cs_diff_15", "gold_diff_5", "gold_diff_10",
               "gold_diff_15", "xp_diff_10", "xp_diff_15", "level_diff_10", "deaths_before_10", "deaths_before_14",
               "first_death_min", "kills_before_15", "assists_before_15", "solo_deaths_to_opp_before_15",
               "wards_placed_before_15", "plates_by_me", "objectives_participated", "item1", "item1_min", "item2",
               "item2_min", "item3", "boots", "boots_min", "control_wards_before_15", "first_buy", "skill_order",
               "skill_max_order"]
CHECK_GAMES = ["champion", "opp_champion", "team_id", "win", "kills", "deaths", "assists", "duration_s", "remake"]


def same(a, b) -> bool:
    if isnan(a) and isnan(b):
        return True
    if isnan(a) or isnan(b):
        return False
    try:
        return abs(float(a) - float(b)) < 1e-6
    except (TypeError, ValueError):
        return str(a) == str(b)


def self_test(games: list[Game]) -> tuple[int, int, list[str]]:
    try:
        tf = pd.read_csv(PROCESSED / "timeline_features.csv", encoding="utf-8-sig").set_index("match_id")
        gs = pd.read_csv(PROCESSED / "games.csv", encoding="utf-8-sig").set_index("match_id")
    except FileNotFoundError:
        print("  processed が無いので、processed との照合は飛ばす")
        tf = gs = pd.DataFrame()
    errors, checked = [], 0
    for gm in games:
        # イベントと試合の記録の数
        k = sum(1 for e in gm.kills() if e.get("killerId") == gm.me)
        a = sum(1 for e in gm.kills() if gm.me in (e.get("assistingParticipantIds") or []))
        d = len(gm.my_deaths())
        for name, mine, rec in (("キル", k, gm.me_raw.get("kills")), ("アシスト", a, gm.me_raw.get("assists")),
                                ("デス", d, gm.me_raw.get("deaths"))):
            if mine != rec:
                errors.append(f"{gm.mid}: {name}の数が試合の記録と違う（タイムライン {mine}・記録 {rec}）")
        if gm.mid not in tf.index or gm.mid not in gs.index:
            print(f"  {gm.mid}: processed に無い（照らさない）")
            continue
        checked += 1
        for c in CHECK_FEATS:
            if not same(gm.feat.get(c), tf.at[gm.mid, c]):
                errors.append(f"{gm.mid}: timeline_features.{c} が違う（いま {gm.feat.get(c)!r}・processed {tf.at[gm.mid, c]!r}）")
        for c in CHECK_GAMES:
            mine = gm.g.get(c)
            rec = gs.at[gm.mid, c]
            if isinstance(mine, bool):
                rec = str(rec) == "True"
            if not same(mine, rec):
                errors.append(f"{gm.mid}: games.{c} が違う（いま {mine!r}・processed {rec!r}）")
    return checked, len(games), errors


# ---------------- 0章 ----------------
def section_overview(rets: list[dict], lines: list[str]) -> None:
    L = lines
    L.append("## 0. 一覧と全体")
    L.append("")
    L.append("### 0-1 試合の一覧")
    L.append("")
    rows = []
    for r in rets:
        gm: Game = r["gm"]
        f = gm.feat
        name = gm.filename()
        link = f"[開く]({name})" if (OUT_DIR / name).exists() else "（未作成）"
        if gm.remake:
            rows.append([f"{r['n']}章", f"{gm.start:%m/%d %H:%M}", QUEUE_JA.get(gm.queue, gm.queue), gm.g.get("patch"),
                         f"{gm.champ(gm.me)}（{POS_JA.get(gm.pos, '-')}）", gm.opp_text(), "リメイク",
                         mmss(gm.dur_s * 1000), "—", "—", "—", "—", "—", "—", "対象外"])
            continue
        item1 = f"{gm.st.item_name(gm.legendary[0][1])}（{mmss(gm.legendary[0][0])}）" if gm.legendary else "なし"
        rows.append([f"{r['n']}章", f"{gm.start:%m/%d %H:%M}", QUEUE_JA.get(gm.queue, gm.queue), gm.g.get("patch"),
                     f"{gm.champ(gm.me)}（{POS_JA.get(gm.pos, '-')}）", gm.opp_text(), gm.result_ja(),
                     mmss(gm.dur_s * 1000), f"{gm.me_raw.get('kills')}/{gm.me_raw.get('deaths')}/{gm.me_raw.get('assists')}",
                     f"{r['early']}" + (f"（{r['solo14']}）" if not r.get("sup") else "（—）"),
                     mmss(r["first_death"]) if r["first_death"] is not None else "なし",
                     fnum(f.get("cs_diff_10"), True), fnum(f.get("gold_diff_15"), True), item1, link])
    md_table(L, ["章", "日時", "キュー", "パッチ", "チャンプ（位置）", "対面", "結果", "時間", "K/D/A",
                 "14分前デス（うち対面と1対1）", "最初のデス", "CS差@10", "ゴールド差@15", "1つ目の完成品", "ファイル"], rows)
    L.append("SUP の「対面」は相手のボットの2人です。SUP の CS差・ゴールド差は、相手の SUP との差です（参考にならないので、本文では使いません）。")
    L.append("")

    valid = [r for r in rets if not r["gm"].remake]
    L.append("### 0-2 勝敗（リメイクを除く）")
    L.append("")
    groups = [("全体", valid),
              ("ソロ/デュオ", [r for r in valid if r["gm"].queue == 420]),
              ("フレックス", [r for r in valid if r["gm"].queue == 440])]
    by_champ: dict[str, list] = defaultdict(list)
    for r in valid:
        by_champ[f"{r['gm'].champ(r['gm'].me)}（{POS_JA.get(r['gm'].pos, '-')}）"].append(r)
    groups += sorted(by_champ.items(), key=lambda kv: -len(kv[1]))
    rows = []
    for name, rs in groups:
        w = sum(1 for r in rs if r["gm"].win)
        rows.append([name, len(rs), f"{w}-{len(rs) - w}", wr_cell(w, len(rs))])
    md_table(L, ["まとまり", "試合", "勝-負", "勝率 [95%]"], rows)
    L.append("`[ ]` は Wilson の95%の範囲です。「（参考）」は10試合未満です。")
    L.append("")

    top = [r for r in valid if r["gm"].pos == "TOP"]
    L.append("### 0-3 勝ちと負けの比べ（TOP の試合。15分までの指標だけ）")
    L.append("")
    L.append("勝敗の結果でもある、試合終了時の合計は使いません（CLAUDE.md）。試合が少ないので、すべて参考です。")
    L.append("")

    def vals(rs, key):
        out = []
        for r in rs:
            v = r.get(key) if key in r else r["gm"].feat.get(key)
            out.append(v)
        return out

    def fmt_list(vs, conv):
        xs = [v for v in vs if not isnan(v)]
        if not xs:
            return "—"
        return f"平均 {conv(statistics.mean(xs))}（{' / '.join(conv(v) for v in vs if not isnan(v))}）"

    wins = [r for r in top if r["gm"].win]
    losses = [r for r in top if not r["gm"].win]
    metrics = [
        ("14分前のデス", "early", lambda v: fnum(v, dec=1) if not float(v).is_integer() else fnum(v)),
        ("14分前の、対面との1対1のデス", "solo14", lambda v: fnum(v, dec=1) if not float(v).is_integer() else fnum(v)),
        ("最初のデス（分）", "first_death", lambda v: mmss(v)),
        ("CS差@10", "cs_diff_10", lambda v: fnum(v, True, 1 if not float(v).is_integer() else 0)),
        ("ゴールド差@15", "gold_diff_15", lambda v: fnum(v, True)),
        ("チームのゴールド差@15", "team_gold_15", lambda v: fnum(v, True)),
        ("15分前に買ったコントロールワード", "control_wards_before_15", lambda v: fnum(v, dec=1) if not float(v).is_integer() else fnum(v)),
    ]
    rows = []
    for name, key, conv in metrics:
        rows.append([name, fmt_list(vals(wins, key), conv), fmt_list(vals(losses, key), conv)])
    md_table(L, ["指標", f"勝ち（{len(wins)}試合）", f"負け（{len(losses)}試合）"], rows)
    L.append("最初のデスの平均は、デスがあった試合だけで出しています。")
    L.append("")

    L.append("### 0-4 定石と照らす材料の集計（TOP の試合）")
    L.append("")
    rows = []
    for name, key in [("14分前のデス（全部）", "early"), ("14分前の、対面との1対1のデス", "solo14"),
                      ("　そのうち、あなたのレベルが相手より下", "solo14_lower"),
                      ("　そのうち、レベルが同じ", "solo14_same"),
                      ("　そのうち、あなたのレベルが相手より上", "solo14_higher"),
                      ("3:00 より前のデス", "before3"),
                      ("苦手な相手に Lv5 以下で倒された（14分前）", "nigate_low"),
                      ("ミニオンから2割以上を受けたデス（14分前）", "minion_heavy"),
                      ("中央か敵陣側で、相手 JG が関わったデス（14分前）", "jg_forward"),
                      ("タワーの攻撃を受けたデス（14分前）", "tower_hit"),
                      ("14分前の帰還", "returns14"), ("そのうち、デスの後の帰還", "returns14_death"),
                      ("14分前に買ったコントロールワード", "cw14")]:
        cells = []
        for rs in (wins, losses, top):
            s = sum(r.get(key) or 0 for r in rs)
            g_ = sum(1 for r in rs if (r.get(key) or 0) > 0)
            cells.append(f"{s}（{g_}試合）")
        rows.append([name] + cells)
    for name, key in [("（比べ）1〜13分の1分ごとの記録で、あなたのレベルが対面より下", "lv_frames_lower"),
                      ("（比べ）1〜13分の1分ごとの記録で、レベルが同じ", "lv_frames_same")]:
        cells = []
        for rs in (wins, losses, top):
            k_ = sum(r.get(key) or 0 for r in rs)
            n_ = sum(r.get("lv_frames") or 0 for r in rs)
            cells.append(f"{k_}/{n_}（{fpct(k_ / n_) if n_ else '—'}）")
        rows.append([name] + cells)
    for name, val in [("試合で最初の1対1のデス: あなたのレベルが相手より下", "lower"),
                      ("試合で最初の1対1のデス: レベルが同じ", "same"),
                      ("試合で最初の1対1のデス: あなたのレベルが相手より上", "higher")]:
        rows.append([name] + [f"{sum(1 for r in rs if r.get('first_solo_cmp') == val)}試合" for rs in (wins, losses, top)])
    md_table(L, ["材料", f"勝ち（{len(wins)}試合）", f"負け（{len(losses)}試合）", f"TOP 全体（{len(top)}試合）"], rows)
    L.append("値は「合計（それがあった試合の数）」です。苦手な相手は、定石シートの「レーンの5か条」③と、シンジドのシート 0章の一覧です。"
             "レベルは、LEVEL_UP の記録から出した、デスより前のレベルです（そのキルで上がった分は入れない）。")
    L.append("")

    L.append("### 0-5 ロールの選び方（`selectedRolePreferences`。読みは推測）")
    L.append("")
    cnt = Counter()
    for r in rets:
        pr = (r["gm"].me_raw.get("selectedRolePreferences") or "").split(".")
        if len(pr) >= 4:
            cnt[(ROLE_JA.get(pr[2], pr[2]), ROLE_JA.get(pr[3], pr[3]), ROLE_JA.get(pr[0], pr[0]), ROLE_HOW_JA.get(pr[1], pr[1]))] += 1
    rows = [[a, b, c, d, v] for (a, b, c, d), v in cnt.most_common()]
    md_table(L, ["1つ目", "2つ目", "決まったロール", "どちらで決まったか", "試合（リメイクを含む）"], rows)

    L.append("### 0-6 表の読み方")
    L.append("")
    L.append("- 時刻は、記録の `timestamp`（ミリ秒）を m:ss にしたものです（秒は切り捨て）。processed の `time_min` は小数第2位で丸めてあるので、1秒ずれることがあります。")
    L.append(f"- 「14分前」は {EARLY_DEATH_MIN}:00 より前です（build_dataset.py の `EARLY_DEATH_MIN`。シートと同じ線）。processed の `solo_deaths_to_opp_before_15` は15分前の数です。")
    L.append("- 「対面と1対1」は、倒した相手が対面で、助けた敵がいないデスです（シートと同じ）。SUP は、相手のボットの2人だけに倒されたデスを別に数えます。")
    L.append("- 「3分け」は、自陣を左下にそろえた座標の (x+y)/2 で分けます。5,800 未満が「自分の外側タワーより後ろ」、9,000 を超えると「敵の外側タワーより奥」、その間が「両方の外側タワーの間」です（集計表のデス位置と同じ線）。名前は TOP レーンでの意味です。TOP レーンでは、線が両方の外側タワーの位置にほぼ一致します。ほかの場所では、マップを斜めに3つに分けた目安です。")
    L.append("- 「区域」は、座標から決めたおおまかな目安です（レーン・川・ジャングル・基地）。")
    L.append("- 「残っていた一番近いタワー」は、その時刻までに壊されていないタワーのうち、デスの座標に一番近いものと、その距離です。")
    L.append("- 受けたダメージは `victimDamageReceived` です。名前の欄は誤ることがあるので、participantId でチャンプを決めています。"
             "スキルの名前は、記録に名前があるものだけ書きます。Q〜R はスロットの番号から出しているので、名前と合わないことがあります（例: malphitecleave が Q）。"
             "味方の participantId で記録された分は、記録の誤りとみて、チャンプ別から外しています。")
    L.append("- 「取ったチーム」の「なし（消えた）」は、記録の killerTeamId が 300（どちらのチームでもない）のものです。"
             "試合の記録（両チームの objectives）でも、どちらも取っていないので、取られずに消えたとみられます（推測。ヘラルドで出る）。")
    L.append("- 「プレートの記録」は TURRET_PLATE_DESTROYED の件数です。1つの外側タワーで5件を超えることがあり、14:00 より後にも出ます。プレートの枚数と同じかは、確かめていません。")
    L.append("- デスの「レベル」は、デスの時刻より前の LEVEL_UP から出したレベルです。キルと同じ時刻のレベルアップ（そのキルの経験値で上がった分）は入れていません。戦っていたときのレベルに近い値です。")
    L.append("- 「直前の分の記録」は、1分ごとの記録のうち、デスより前で一番近いものです。何秒前かを添えています。")
    L.append(f"- 帰還は、{BUY_GAP_MS // 1000}秒以上空いた買い物を別の帰還として数えます。「デスの後」は、前の帰還の後にデスがあったものです（目安）。")
    L.append(f"- 集団戦は、{FIGHT_GAP_MS // 1000}秒以内に、まとまりの中心から {FIGHT_RADIUS:,} 以内の場所で続いたキル（どちらのチームでも）が{FIGHT_MIN_KILLS}つ以上のものです。")
    L.append("- 「普段の値」は、processed の、ドラフト＋ランクの同じチャンプ・同じ位置の試合のうち、この試合より前に始まった試合の中央値です。5試合未満なら、この試合より前の、同じ位置のすべてのチャンプで出します。後から試合を足しても、前の章の普段の値は変わりません（processed を同じ定義で作り直す限り）。")
    L.append("")


# ---------------- main ----------------
def ranked_ids() -> list[str]:
    ids = []
    for p in sorted((RAW_RIOT / "matches").glob("*.json")):
        m = load_json(p)
        info = m.get("info") or {}
        if info.get("queueId") in QUEUE_JA:
            ids.append((info.get("gameStartTimestamp") or info.get("gameCreation") or 0, p.stem))
    return [mid for _, mid in sorted(ids)]


def main() -> None:
    setup_console()
    ap = argparse.ArgumentParser(description="ランク戦の1試合ごとの表")
    ap.add_argument("--match", nargs="*", help="この試合の節を表示するだけ（ファイルは書かない）")
    args = ap.parse_args()

    st = Static()
    me_puuid = load_json(RAW_RIOT / "account.json")["puuid"]
    try:
        proc_games = pd.read_csv(PROCESSED / "games.csv", encoding="utf-8-sig")
    except FileNotFoundError:
        proc_games = None
    games = []
    for mid in ranked_ids():
        tp = RAW_RIOT / "timelines" / f"{mid}.json"
        tl = load_json(tp) if tp.exists() else {}
        if not tl or tl.get("_missing"):
            print(f"  {mid}: タイムラインが無いので飛ばす")
            continue
        games.append(Game(mid, load_json(RAW_RIOT / "matches" / f"{mid}.json"), tl, me_puuid, st, proc_games))
    print(f"ランク戦: {len(games)}試合")

    checked, total, errors = self_test(games)
    if errors:
        print("自己テストで合わない値があります（書き込みません）:")
        for e in errors:
            print("  " + e)
        sys.exit(1)
    print(f"自己テスト: processed と一致 {checked}/{total}（processed に無い試合は照らしていない）")

    base = baselines(games)
    body: list[str] = []
    rets = []
    for n, gm in enumerate(games, 1):
        sec: list[str] = []
        rets.append(section_game(n, gm, base, sec))
        if args.match is None or gm.mid in args.match:
            body += sec
    if args.match is not None:
        print("\n".join(body))
        return

    head = [
        "# ランク戦の1試合ごとの表（自動生成）",
        "",
        f"生成: {datetime.now():%Y-%m-%d %H:%M}　/　生成元: `claude_works/lol/rank_review.py`",
        "",
        f"材料: raw の match-v5 の試合とタイムライン（ランク戦 {len(games)}試合）。普段の値と自己テストは processed"
        f"（games.csv の更新 {datetime.fromtimestamp((PROCESSED / 'games.csv').stat().st_mtime):%Y-%m-%d %H:%M}）。",
        "",
        "このファイルは上書きされます。手で編集しないでください。1試合ごとの振り返り（手書き）は、同じフォルダの "
        "`<日時>_<チャンプ>_vs_<相手>_rank.md` で、目次は [00_index_rank.md](00_index_rank.md) です。",
        "",
        "ほかのプレイヤーの名前は出しません（チャンプ名と位置だけ）。",
        "",
    ]
    over: list[str] = []
    section_overview(rets, over)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as fp:
        fp.write("\n".join(head + over + body).rstrip("\n") + "\n")
    print(f"書き込み: {OUT_PATH}（{len(head + over + body)}行）")


if __name__ == "__main__":
    main()
