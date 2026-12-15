# -*- coding: utf-8 -*-
"""メイヘムの1試合ごとの表（振り返りの md の材料。自動生成）。

入力: data/raw/lcu/games・timelines（queueId 2400。本人は raw/lcu/current_summoner.json の puuid）、
      連戦を数えるための全キューの試合（raw/riot/matches と raw/lcu/games）、data/static（Data Dragon・CommunityDragon）、
      data/processed（自己テスト）、reports のシート（メイヘム用シートの作成日と、遠隔シート 3-1 の段）
出力: reports/mayhem_feedback/mayhem_game_tables.md（上書き。手で編集しない）

使い方:
  uv run python claude_works/lol/mayhem_review.py                          # 表を作り直す
  uv run python claude_works/lol/mayhem_review.py --match JP1_616230009    # その試合の節を表示するだけ（書き込まない）
  uv run python claude_works/lol/mayhem_review.py --skeleton DIR           # 1試合の md の下書きを DIR に出す（表は書き込まない）
  uv run python claude_works/lol/mayhem_review.py --since 2026-11-20       # 章を作る範囲の始まり（既定 2026-11-20）
  uv run python claude_works/lol/mayhem_review.py --rebuild-written        # 手書きの振り返りがある章も作り直す

数字の定義は build_dataset.py・analyze.py と同じにする（process_game() をメモリ上で動かす。processed は書き換えない）。
普段の値は「この試合より前のメイヘム（リメイクを除く）」の中央値。後から試合を足しても、前の試合の値は変わらない。
ただし、シートが後から増えたときや、連戦の最初の試合が後から公式 API に入ったときは、作り直すと前の章の一部
（シートの行、「開始から」）が変わる（12/10・12/15 に見つけた）。手書きの md はその章の値を引いているので、
手書きの振り返りがある試合の章は、作り直さずに今の表から写して残す（written_chapters()）。
--rebuild-written で全部作り直したときは、手書きの md の決まった表も直す。
下書きの「決まった表」（fixed_blocks()）は、手書きの md にそのまま入れる。点検では、md の中の表がこの関数の出力と同じかを見る。
自己テスト: タイムラインの K/D/A と試合の記録、processed にある試合は games.csv・timeline_features.csv・deaths.csv・
participants.csv（同クラスとの差）と照らす。合わなければ書き込まずに止まる。
"""
from __future__ import annotations

import argparse
import bisect
import math
import re
import statistics
import sys
from collections import Counter
from dataclasses import dataclass
from datetime import date, datetime
from pathlib import Path

import pandas as pd

from analyze import CLS_JA, KINDS, delivery_map, delivery_map_sheet, wr_cell
from build_dataset import HEARTSTEEL, JST, WARMOG, Static, add_sessions, lcu_game_to_info, process_game
from common import PROCESSED, RAW_LCU, RAW_RIOT, REPORTS, STATIC, load_ddragon, load_json, setup_console

OUT_DIR = REPORTS / "mayhem_feedback"
OUT_PATH = OUT_DIR / "mayhem_game_tables.md"
SHEET_DIR = REPORTS / "mayhem"
RANGED_SHEET = REPORTS / "common" / "cheatsheet_ranged_26.23.md"
MAYHEM_QUEUE = 2400
DEFAULT_SINCE = "2026-11-20"
MINUS = "−"
TEAM_JA = {100: "青", 200: "赤"}
RARITY_JA = {"kSilver": "シルバー", "kGold": "ゴールド", "kPrismatic": "プリズム", "kEventChoice": "イベント"}
MULTI_JA = {2: "ダブルキル", 3: "トリプルキル", 4: "クアドラキル", 5: "ペンタキル"}
THORNMAIL = 3075
HOLY_NAME = "聖体"
AVOID_AUGS = ("聖体", "ドーンブリンガーの誓い", "巨人の誓い")   # メイヘム攻略シート 7章の、どのチャンプにも共通の名前
TANK_SHARE_GOAL = 0.15                                        # 攻略シート 8章・11/20 のレポート（タンク系＝Tank タグ）
HW_RULE_CHANGE = datetime(2026, 12, 2, 12, 0, tzinfo=JST)    # 心の鋼・ワーモグの決まりの変更（12/2。メモ: heartsteel-warmog-rule）
FRIEND_ONLY_SHEETS = {"briar", "jarvaniv", "nilah", "orianna", "tristana", "vex"}   # 味方用だけのメイヘム用シート
SHEET_ALIAS = {"viktor": "viktor_you"}                                              # ビクターはあなた用を使う
SAME_CHAMP_MIN = 3
LONG_SESSION_H = 4      # 12/5 のレポート 2-7（連戦の開始から4時間以上）

NEAR_MS = 10_000        # デスの前後でほかのキルを見る長さ
NEAR_DIST = 2500        # 同じ場所とみなす距離
TOWER_NEAR = 1000       # これより近い敵のタワーだけ書く
FIGHT_GAP_MS = 15_000   # これ以内に続いたキルを、ひとまとまりにする
FIGHT_RADIUS = 3000     # 同じ場所とみなす距離（まとまりの中心から）
FIGHT_MIN_KILLS = 3
FLOW_MINUTES = (5, 10, 15, 20, 25)

# ARAM（mapId 12）のタワーの位置。全メイヘムの BUILDING_KILL で確かめた座標（一番多い値）。(チーム, 段, x, y)
TURRETS = [
    (100, "外側", 4943, 4929), (100, "内側", 3809, 3829), (100, "ネクサス前", 2061, 2575), (100, "ネクサス前", 2506, 2110),
    (200, "外側", 7885, 7773), (200, "内側", 9002, 8850), (200, "ネクサス前", 10337, 10574), (200, "ネクサス前", 10784, 10109),
]
S_OUTER = {100: (4943 + 4929) / 2, 200: (7885 + 7773) / 2}   # 外側タワーの (x+y)/2
ZONE_NAMES = ("自分の外側タワーより後ろ", "両方の外側タワーの間", "敵の外側タワーより奥")
UNRECORDED = ("- 記録に無いので判定しないこと: 提示されたチャンプとベンチ、オーグメントの振り直し、買った順と時刻、"
              "立ち回り（当てる・下がる）、受けたダメージの内訳と体力。")


# ---------------- 書式 ----------------
def isnan(x) -> bool:
    return x is None or (isinstance(x, float) and math.isnan(x)) or x == ""


def mmss(ms) -> str:
    if isnan(ms):
        return "—"
    s = int(float(ms) // 1000)
    return f"{s // 60}:{s % 60:02d}"


def sec_mmss(s) -> str:
    return "—" if isnan(s) else mmss(float(s) * 1000)


def fnum(x, signed: bool = False, dec: int = 0, unit: str = "") -> str:
    if isnan(x):
        return "—"
    v = round(float(x), dec)
    if v == 0:
        v = 0.0
    sign = MINUS if v < 0 else ("+" if signed and v > 0 else "")
    return f"{sign}{abs(v):,.{dec}f}{unit}"


def fpct(x, dec: int = 1) -> str:
    return "—" if isnan(x) else fnum(float(x) * 100, dec=dec, unit="%")


def fpt(x) -> str:
    return "—" if isnan(x) else fnum(float(x) * 100, signed=True, dec=1, unit="pt")


def md_table(lines: list[str], headers: list[str], rows: list[list]) -> None:
    lines.append("| " + " | ".join(headers) + " |")
    lines.append("|" + "|".join("---" for _ in headers) + "|")
    for r in rows:
        lines.append("| " + " | ".join(str(c) for c in r) + " |")
    lines.append("")


def med(vals) -> float | None:
    v = [float(x) for x in vals if not isnan(x)]
    return statistics.median(v) if v else None


def md_date(d: date | datetime) -> str:
    return f"{d.month}/{d.day}"


def hours_text(sec: float) -> str:
    m = int(sec // 60)
    return f"{m // 60}時間{m % 60}分" if m >= 60 else f"{m}分"


def dist(a: tuple[float, float], b: tuple[float, float]) -> float:
    return math.hypot(a[0] - b[0], a[1] - b[1])


def zone3(x: float, y: float, team: int) -> str:
    """3分け。ARAM は1本道なので、(x+y)/2 を両チームの外側タワーの位置と比べる。"""
    s = (x + y) / 2
    if team == 100:
        own, enemy = s < S_OUTER[100], s > S_OUTER[200]
    else:
        own, enemy = s > S_OUTER[200], s < S_OUTER[100]
    return ZONE_NAMES[0] if own else (ZONE_NAMES[2] if enemy else ZONE_NAMES[1])


# ---------------- 共通の材料 ----------------
@dataclass
class Ctx:
    st: Static
    dd_id: dict[int, str]
    aug_rarity: dict[int, str]
    kind: dict[int, str]
    tiers: dict[str, tuple[str, str]]
    sessions: pd.DataFrame
    session_start: dict[int, datetime]


def ranged_tiers() -> dict[str, tuple[str, str]]:
    """遠隔シート 3-1 の表から、チャンプ名 → (段, 届け方)。生成のときに読む。"""
    out: dict[str, tuple[str, str]] = {}
    if not RANGED_SHEET.exists():
        return out
    text = RANGED_SHEET.read_text(encoding="utf-8")
    if "### 3-1." not in text:
        return out
    sec = text.split("### 3-1.", 1)[1].split("### 3-2.", 1)[0]
    for line in sec.splitlines():
        if not line.startswith("| ") or line.startswith("| 段"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3:
            continue
        tier = cells[0].replace("*", "")
        for name in cells[2].split("、"):
            nm = re.sub(r"（.*?）", "", name).strip()
            if nm:
                out.setdefault(nm, (tier, cells[1]))
    return out


def session_table(st: Static) -> pd.DataFrame:
    """全キューの試合で連戦を数える（build_dataset.main() と同じ集め方。processed に無い raw の試合も入る）。"""
    acc: dict = {"games": [], "parts": [], "feats": [], "deaths": [], "purchases": [], "skills": [],
                 "unknown_items": Counter()}
    acct = load_json(RAW_RIOT / "account.json")
    ids = load_json(RAW_RIOT / "match_ids.json")
    for mid in ids:
        mp = RAW_RIOT / "matches" / f"{mid}.json"
        if mp.exists():
            process_game(mid, load_json(mp)["info"], acct["puuid"], None, "match-v5", st, acc)
    lcu_me = load_json(RAW_LCU / "current_summoner.json")
    known = set(ids)
    for h in load_json(RAW_LCU / "match_history.json"):
        mid = f"{h.get('platformId') or 'JP1'}_{h['gameId']}"
        dp = RAW_LCU / "games" / f"{h['gameId']}.json"
        if mid in known or not dp.exists():
            continue
        known.add(mid)
        process_game(mid, lcu_game_to_info(load_json(dp)), lcu_me["puuid"], None, "LCU", st, acc)
    gdf = add_sessions(pd.DataFrame(acc["games"]))
    return gdf.set_index("match_id")


def load_context() -> Ctx:
    st = Static()
    dd_id = {int(c["key"]): c["id"] for c in load_ddragon("champion")["data"].values()}
    aug_rarity: dict[int, str] = {}
    p = STATIC / "cdragon" / "cherry-augments_ja_jp.json"
    if p.exists():
        for a in load_json(p):
            if isinstance(a, dict) and a.get("id") is not None:
                rar = str(a.get("rarity") or "?")
                aug_rarity[a["id"]] = RARITY_JA.get(rar, rar)
    kind = delivery_map_sheet(delivery_map())
    sessions = session_table(st)
    session_start: dict[int, datetime] = {}
    for sid, ts in zip(sessions["session_id"], sessions["start_ts"]):
        sid = int(sid)
        if sid not in session_start or ts < session_start[sid]:
            session_start[sid] = ts
    return Ctx(st, dd_id, aug_rarity, kind, ranged_tiers(), sessions, session_start)


def sheet_for(slug: str) -> tuple[Path | None, date | None, str]:
    """メイヘム用シート（あなた用）の場所と作成日。味方用だけの体は None。"""
    s = SHEET_ALIAS.get(slug, slug)
    if s in FRIEND_ONLY_SHEETS:
        return None, None, "friend"
    p = SHEET_DIR / f"cheatsheet_{s}_mayhem_26.23.md"
    if not p.exists():
        return None, None, "none"
    m = re.search(r"作成日: (\d{4})-(\d{2})-(\d{2})", p.read_text(encoding="utf-8")[:3000])
    return p, (date(int(m.group(1)), int(m.group(2)), int(m.group(3))) if m else None), "ok"


# ---------------- 1試合の材料 ----------------
class MayhemGame:
    def __init__(self, mid: str, game: dict, tl: dict, me_puuid: str, ctx: Ctx):
        self.mid = mid
        self.ctx = ctx
        self.st = ctx.st
        self.raw = game
        self.info = lcu_game_to_info(game)
        self.frames = tl.get("frames") or []
        self.frame_ts = [f.get("timestamp", i * 60000) for i, f in enumerate(self.frames)]
        self.events = sorted((e for f in self.frames for e in f.get("events", [])), key=lambda e: e.get("timestamp", 0))
        self.parts = self.info["participants"]
        self.p = {p["participantId"]: p for p in self.parts}
        self.me_raw = next(p for p in self.parts if p.get("puuid") == me_puuid)
        self.me = self.me_raw["participantId"]
        self.team = self.me_raw["teamId"]
        self.enemy_team = 200 if self.team == 100 else 100
        self.stats = {pp["participantId"]: (pp.get("stats") or {}) for pp in game.get("participants", [])}
        acc: dict = {"games": [], "parts": [], "feats": [], "deaths": [], "purchases": [], "skills": [],
                     "unknown_items": Counter()}
        process_game(mid, self.info, me_puuid, self.frames or None, "LCU", self.st, acc)
        self.g = acc["games"][0]
        self.feat = acc["feats"][0] if acc["feats"] else {}
        self.death_rows = acc["deaths"]
        self.rows = {r["participant_id"]: r for r in acc["parts"]}
        self.start = datetime.fromtimestamp(game["gameCreation"] / 1000, JST)
        self.dur_s = int(game.get("gameDuration", 0))
        self.cid = int(self.me_raw.get("championId") or 0)
        self.slug = ctx.dd_id.get(self.cid, str(self.cid)).lower()
        self.sheet, self.sheet_date, self.sheet_state = sheet_for(self.slug)
        self.sess = ctx.sessions.loc[mid] if mid in ctx.sessions.index else None
        self.turret_dead: dict[int, int] = {}
        for e in self.events:
            if e.get("type") == "BUILDING_KILL" and e.get("buildingType") == "TOWER_BUILDING":
                pos = e.get("position") or {}
                cands = [(dist((t[2], t[3]), (pos.get("x", 0), pos.get("y", 0))), i)
                         for i, t in enumerate(TURRETS) if t[0] == e.get("teamId")]
                if cands:
                    d, i = min(cands)
                    if d < 400 and i not in self.turret_dead:
                        self.turret_dead[i] = e["timestamp"]

    # ---- 名前と属性 ----
    def champ(self, pid) -> str:
        p = self.p.get(pid)
        if not p:
            return "タワー・ミニオンなど"
        return str(self.st.champ_attr(int(p.get("championId") or 0), "name", "?"))

    def cls_ja(self, pid) -> str:
        r = self.rows.get(pid) or {}
        return CLS_JA.get(r.get("cls", ""), r.get("cls", "") or "?")

    def kind(self, pid) -> str:
        p = self.p.get(pid)
        return self.ctx.kind.get(int(p.get("championId") or 0), "?") if p else "?"

    def team_of(self, pid) -> int | None:
        p = self.p.get(pid)
        return p["teamId"] if p else None

    @property
    def remake(self) -> bool:
        return bool(self.g.get("remake"))

    @property
    def win(self) -> bool:
        return bool(self.g.get("win"))

    def result_ja(self) -> str:
        if self.remake:
            return "リメイク"
        return "勝ち" if self.win else "負け"

    def title(self) -> str:
        return f"{md_date(self.start)} {self.start:%H:%M} {self.champ(self.me)}：{self.result_ja()}"

    def filename(self) -> str:
        return f"{self.start:%Y%m%d_%H%M}_{self.slug}_mayhem.md"

    def tier(self) -> tuple[str, str] | None:
        return self.ctx.tiers.get(self.champ(self.me))

    def is_tank(self) -> bool:
        return bool(self.st.champ_attr(self.cid, "tank", False))

    # ---- 時刻の値 ----
    def frame_index_before(self, ts: int) -> int:
        return max(0, bisect.bisect_right(self.frame_ts, ts) - 1)

    def pf(self, i: int, pid) -> dict:
        if not self.frames:
            return {}
        return (self.frames[i].get("participantFrames") or {}).get(str(pid)) or {}

    def gold_team(self, i: int) -> dict[int, int]:
        out = {100: 0, 200: 0}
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

    def my_role_in(self, e: dict) -> str:
        if e.get("killerId") == self.me:
            return "キル"
        if self.me in (e.get("assistingParticipantIds") or []):
            return "アシスト"
        return ""

    def team_kills_until(self, ts: int) -> tuple[int, int]:
        mine = sum(1 for e in self.kills() if e["timestamp"] <= ts and self.team_of(e.get("killerId")) == self.team)
        theirs = sum(1 for e in self.kills() if e["timestamp"] <= ts and self.team_of(e.get("killerId")) == self.enemy_team)
        return mine, theirs

    def towers_until(self, ts: int) -> tuple[int, int]:
        tw = [e for e in self.events if e.get("type") == "BUILDING_KILL" and e.get("buildingType") == "TOWER_BUILDING"
              and e["timestamp"] <= ts]
        return sum(1 for e in tw if e.get("teamId") == self.enemy_team), sum(1 for e in tw if e.get("teamId") == self.team)

    def enemy_turret_near(self, x: float, y: float, ts: int) -> tuple[str, float] | None:
        best = None
        for i, t in enumerate(TURRETS):
            if t[0] == self.team or self.turret_dead.get(i, 10**12) <= ts:
                continue
            d = dist((t[2], t[3]), (x, y))
            if best is None or d < best[1]:
                best = (f"敵の{t[1]}タワー", d)
        return best

    def near_kills(self, e: dict) -> tuple[int, int]:
        """デスの前後10秒・2,500以内の、ほかのキル（倒れた味方, 倒れた敵）。"""
        ts = e["timestamp"]
        ep = e.get("position") or {}
        here = (ep.get("x", 0), ep.get("y", 0))
        ally = enemy = 0
        for k in self.kills():
            if k is e or abs(k["timestamp"] - ts) > NEAR_MS:
                continue
            kp = k.get("position") or {}
            if dist(here, (kp.get("x", 0), kp.get("y", 0))) > NEAR_DIST:
                continue
            if self.team_of(k.get("victimId")) == self.team:
                ally += 1
            else:
                enemy += 1
        return ally, enemy

    def death_info(self) -> list[dict]:
        out, prev = [], None
        for e in self.my_deaths():
            ts = e["timestamp"]
            ep = e.get("position") or {}
            x, y = ep.get("x", 0), ep.get("y", 0)
            killer = e.get("killerId")
            enemies = [i for i in self.involved(e) if self.team_of(i) == self.enemy_team]
            ally, enemy = self.near_kills(e)
            i = self.frame_index_before(ts)
            out.append({
                "ts": ts, "killer": self.champ(killer) if killer in self.p else "タワー・ミニオンなど",
                "n_enemy": len(enemies), "enemies": [self.champ(j) for j in enemies],
                "zone": zone3(x, y, self.team), "turret": self.enemy_turret_near(x, y, ts),
                "near_ally": ally, "near_enemy": enemy, "gap": (ts - prev) if prev is not None else None,
                "lv_me": self.pf(i, self.me).get("level"),
                "lv_killer": self.pf(i, killer).get("level") if killer in self.p else None,
                "lv_ts": self.frame_ts[i] if self.frames else None,
            })
            prev = ts
        return out

    def fights(self) -> list[dict]:
        clusters: list[list[dict]] = []
        for e in self.kills():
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
        my_death_ts = [d["timestamp"] for d in self.my_deaths()]
        out = []
        for c in clusters:
            if len(c) < FIGHT_MIN_KILLS:
                continue
            ours = sum(1 for e in c if self.team_of(e.get("victimId")) == self.enemy_team)
            roles = Counter(self.my_role_in(e) for e in c if self.my_role_in(e))
            died = any(e.get("victimId") == self.me for e in c)
            cx = statistics.mean((e.get("position") or {}).get("x", 0) for e in c)
            cy = statistics.mean((e.get("position") or {}).get("y", 0) for e in c)
            note = ""
            if not roles and not died:
                recent = [t for t in my_death_ts if c[0]["timestamp"] - 60_000 <= t < c[0]["timestamp"]]
                if recent:
                    note = f"（{mmss(recent[-1])} にあなたのデス）"
            out.append({"start": c[0]["timestamp"], "end": c[-1]["timestamp"], "ours": ours, "theirs": len(c) - ours,
                        "zone": zone3(cx, cy, self.team), "roles": roles, "died": died,
                        "involved": bool(roles) or died, "note": note})
        return out

    # ---- 物差し ----
    def dmg_rank(self, pid) -> int:
        r = self.rows[pid]
        return 1 + sum(1 for x in self.rows.values() if x["team_id"] == r["team_id"] and x["dmg_champ"] > r["dmg_champ"])

    def peers(self, key: str) -> list[dict]:
        me = self.rows[self.me]
        if key == "cls":
            return [x for x in self.rows.values() if x["participant_id"] != self.me and x["cls"] == me["cls"]]
        k = self.ctx.kind.get(me["champion_id"])
        return [x for x in self.rows.values() if x["participant_id"] != self.me and self.ctx.kind.get(x["champion_id"]) == k]

    def peer_diff(self, key: str = "cls") -> float | None:
        me = self.rows[self.me]
        vals = [x["dmg_share"] for x in self.peers(key) if not isnan(x["dmg_share"])]
        if not vals or isnan(me["dmg_share"]):
            return None
        return me["dmg_share"] - statistics.mean(vals)

    def peer_text(self, key: str) -> str:
        ps = self.peers(key)
        if not ps:
            return "—（いない）"
        side = lambda x: "味方" if x["team_id"] == self.team else "敵"  # noqa: E731
        who = "・".join(f"{x['champion']}（{side(x)}）{fpct(x['dmg_share'])}" for x in ps)
        return f"{fpt(self.peer_diff(key))}（比べた相手: {who}）"

    def metrics(self) -> dict:
        g = self.g
        d = self.my_deaths()
        return {
            "dmg_share": g.get("dmg_share"), "peer": self.peer_diff("cls"), "peer_kind": self.peer_diff("kind"),
            "dmg_per_min": g.get("dmg_per_min"), "kills": g.get("kills"), "kp": g.get("kp_calc"),
            "d10": g.get("deaths_per_10min"), "first_death_s": (d[0]["timestamp"] / 1000) if d else None,
            "longest_alive_s": g.get("longest_alive"), "tank_share": g.get("tank_share"),
        }

    # ---- ビルド ----
    def augments(self) -> list[int]:
        s = self.stats[self.me]
        return [a for a in (s.get(f"playerAugment{i}", 0) or 0 for i in range(1, 7)) if a]

    def items(self) -> list[int]:
        s = self.stats[self.me]
        return [i for i in (s.get(f"item{k}", 0) or 0 for k in range(6)) if i]

    def aug_name(self, a: int) -> str:
        return self.st.aug.get(a, str(a))

    def has_holy(self) -> bool:
        return any(self.aug_name(a).strip() == HOLY_NAME for a in self.augments())

    def build_rows(self) -> list[list[str]]:
        augs = " → ".join(f"{self.aug_name(a)}（{self.ctx.aug_rarity.get(a, '?')}）" for a in self.augments()) or "なし"
        items = " / ".join(self.st.item_name(i) for i in self.items()) or "なし"
        marks = [self.st.item_name(i) for i in (HEARTSTEEL, WARMOG, THORNMAIL) if i in self.items()]
        if self.has_holy():
            marks.append(HOLY_NAME)
        return [["オーグメント（記録の順）", augs], ["最後の持ち物", items], ["スペル", self.g.get("spells") or "—"],
                ["心の鋼・ワーモグ アーマー・ソーンメイル・聖体", "・".join(marks) + "あり" if marks else "どれも無し"]]


# ---------------- 普段の値 ----------------
BASE_ROWS = [  # (キー, 表示名, 書式)
    ("dmg_share", "ダメージ比率", "pct"),
    ("peer", "同じ試合の同クラスとの差", "pt"),
    ("dmg_per_min", "1分あたりのダメージ", "n"),
    ("kills", "キル", "n"),
    ("kp", "キル関与", "pct0"),
    ("d10", "デス/10分", "d2"),
    ("first_death_s", "最初のデス", "sec"),
    ("longest_alive_s", "生き残った最長時間", "sec"),
    ("tank_share", "被ダメ＋軽減の比率", "pct"),
]


def fmt_val(v, f: str) -> str:
    if isnan(v):
        return "—"
    return {"pct": fpct(v), "pct0": fpct(v, dec=0), "pt": fpt(v), "n": fnum(v), "d2": fnum(v, dec=2),
            "sec": sec_mmss(v)}[f]


def baselines(games: list[MayhemGame], mets: dict[str, dict]) -> dict[str, dict]:
    """この試合より前のメイヘム（リメイクを除く）の中央値。全体・同じ届け方・同じチャンプ。"""
    valid = [g for g in games if not g.remake]
    out = {}
    for gm in games:
        prior = [g for g in valid if g.start < gm.start]
        groups = {
            "all": prior,
            "kind": [g for g in prior if g.kind(g.me) == gm.kind(gm.me)],
            "champ": [g for g in prior if g.cid == gm.cid],
        }
        d = {}
        for name, grp in groups.items():
            d[name] = {"n": len(grp)}
            for key, _, _ in BASE_ROWS:
                d[name][key] = med(mets[g.mid][key] for g in grp)
            d[name]["n_peer"] = sum(1 for g in grp if not isnan(mets[g.mid]["peer"]))
        out[gm.mid] = d
    return out


# ---------------- 決まった表（手書きの md にそのまま入れる） ----------------
def session_hours(gm: MayhemGame) -> float | None:
    """連戦の最初の試合の開始から、この試合の開始までの時間（時間）。"""
    s = gm.sess
    if s is None or isnan(s.get("session_id")):
        return None
    start0 = gm.ctx.session_start.get(int(s["session_id"]))
    return (gm.start - start0).total_seconds() / 3600 if start0 is not None else None


def session_line(gm: MayhemGame) -> str:
    """連戦の開始から4時間以上の試合にだけ付ける1行（12/5 のレポート 2-7 の「区切りを入れる」）。"""
    h = session_hours(gm)
    if h is None or h < LONG_SESSION_H:
        return ""
    return (f"- 連戦の開始から{hours_text(h * 3600)}の試合でした。長く続ける日は、途中で区切りを入れます"
            "（[12/5 のレポート](../20261205_lol_report.md) 2-7）。")


def session_text(gm: MayhemGame) -> str:
    s = gm.sess
    if s is None or isnan(s.get("game_in_session")):
        return "連戦の何試合目かは記録から出せない"
    k = int(s["game_in_session"])
    if k == 1:
        return "その連戦の最初の試合"
    start0 = gm.ctx.session_start.get(int(s["session_id"]))
    since = (gm.start - start0).total_seconds() if start0 is not None else None
    prev = s.get("prev_result_in_session")
    prev_txt = f"前の試合は{prev}" if not isnan(prev) else "前の試合の結果なし"
    return f"連戦の{k}試合目（開始から{hours_text(since)}。{prev_txt}）" if since is not None else f"連戦の{k}試合目（{prev_txt}）"


def note_text(gm: MayhemGame) -> str:
    parts = []
    if gm.sheet is None:
        what = "味方用のものだけです" if gm.sheet_state == "friend" else "ありません"
        parts.append(f"このチャンプのメイヘム用シート（あなた用）は{what}。定石シート 6章の「クラス別テンプレ」とメイヘム攻略シートで振り返ります")
    elif gm.sheet_date is None:
        parts.append("シートの作成日が読めませんでした")
    elif gm.sheet_date > gm.start.date():
        parts.append(f"シートを作る前の試合です（シートの作成日 {md_date(gm.sheet_date)}）。今のシートで振り返ります")
    elif gm.sheet_date == gm.start.date():
        parts.append(f"シートを作った日の試合です（作成日 {md_date(gm.sheet_date)}。試合の前か後かは分かりません）。今のシートで振り返ります")
    else:
        parts.append(f"シートを作った後の試合です（シートの作成日 {md_date(gm.sheet_date)}）")
    if gm.sheet is not None:
        parts.append("シートの「あなたのデータ」は、この試合を数えていることがあるので、裏づけに使いません")
    if gm.start < HW_RULE_CHANGE:
        parts.append("心の鋼・ワーモグ アーマーの決まりが変わった 12/2 より前の試合です（今の決まりで照らします）")
    return "。".join(parts)


def sheets_text(gm: MayhemGame) -> str:
    links = []
    if gm.sheet is not None:
        you = "（あなた用）" if gm.sheet.name.endswith("_you_mayhem_26.23.md") else ""
        links.append(f"[{gm.champ(gm.me)}のメイヘム用シート{you}](../mayhem/{gm.sheet.name})")
    if gm.kind(gm.me) == "遠隔・通常攻撃型":
        links.append("[ケイトリン・アッシュ型のシート](../mayhem/cheatsheet_mayhem_hack_caitlyn_ashe_26.23.md)")
    links.append("[遠隔シート](../common/cheatsheet_ranged_26.23.md) 3-1・3-2")
    links.append("[メイヘム攻略シート](../mayhem/cheatsheet_mayhem_hack_26.23.md)")
    if gm.sheet is None:
        links.append("[定石シート](../common/cheatsheet_26.23.md) 6章")
    return "、".join(links)


def numbers_block(gm: MayhemGame, base: dict, mets: dict) -> list[str]:
    b = base[gm.mid]
    m = mets[gm.mid]
    show_champ = b["champ"]["n"] >= SAME_CHAMP_MIN
    heads = ["指標", "この試合", f"普段（この試合より前のメイヘム・{b['all']['n']}試合の中央値）",
             f"同じ届け方（{gm.kind(gm.me)}・{b['kind']['n']}試合）"]
    if show_champ:
        heads.append(f"同じチャンプ（{b['champ']['n']}試合）")
    rows = []
    for key, label, f in BASE_ROWS:
        this = fmt_val(m[key], f)
        if key == "dmg_share":
            this = f"{this}（チーム{gm.dmg_rank(gm.me)}位）"
        if key == "peer":
            label = "同じ試合の同クラスとの差（いた試合の中央値）"
            if isnan(m[key]):
                this = "—（同じクラスのほかのプレイヤーなし）"
        row = [label, this, fmt_val(b["all"][key], f), fmt_val(b["kind"][key], f)]
        if show_champ:
            row.append(fmt_val(b["champ"][key], f))
        rows.append(row)
    L: list[str] = []
    md_table(L, heads, rows)
    if not show_champ:
        L.append(f"- 同じチャンプの列は、この試合より前の{gm.champ(gm.me)}が{b['champ']['n']}試合なので出していません"
                 f"（{SAME_CHAMP_MIN}試合以上で出します）。")
        L.append("")
    return L


def deaths_block(gm: MayhemGame) -> list[str]:
    L: list[str] = []
    rows = []
    for k, d in enumerate(gm.death_info(), 1):
        place = d["zone"]
        if d["turret"] and d["turret"][1] < TOWER_NEAR:
            place += f"・{d['turret'][0]}まで {fnum(d['turret'][1])}"
        near = ("ほかのキルなし" if not (d["near_ally"] or d["near_enemy"])
                else f"味方のデス {d['near_ally']}・敵のデス {d['near_enemy']}")
        rows.append([k, mmss(d["ts"]), f"{d['killer']}（{d['n_enemy']}人）", place, near,
                     mmss(d["gap"]) if d["gap"] is not None else "—"])
    if rows:
        md_table(L, ["#", "時刻", "あなたを倒した敵（関わった敵の数）", "場所", "前後10秒のほかのキル", "前のデスから"], rows)
    else:
        L += ["デスはありません。", ""]
    return L


def flow_table(gm: MayhemGame) -> list[str]:
    L: list[str] = []
    if len(gm.frames) < 2:
        return ["記録が短いので、流れの表はありません。", ""]
    last = len(gm.frames) - 1
    cols = [(f"{m}分", m, gm.frame_ts[m]) for m in FLOW_MINUTES if m < last]
    cols.append((f"終了（{mmss(gm.dur_s * 1000)}）", last, 10**12))
    gold, kills, towers = ["チームのゴールド差"], ["キル（味方-敵）"], ["壊したタワー（味方-敵）"]
    for _, i, ts in cols:
        gt = gm.gold_team(i)
        gold.append(fnum(gt[gm.team] - gt[gm.enemy_team], signed=True))
        a, b = gm.team_kills_until(ts)
        kills.append(f"{a}-{b}")
        a, b = gm.towers_until(ts)
        towers.append(f"{a}-{b}")
    md_table(L, ["指標"] + [c[0] for c in cols], [gold, kills, towers])
    return L


def flow_block(gm: MayhemGame) -> list[str]:
    L = flow_table(gm)
    fs = gm.fights()
    k = sum(1 for f in fs if f["involved"])
    L.append(f"- 集団戦（{FIGHT_GAP_MS // 1000}秒以内・{FIGHT_RADIUS:,}以内の場所で続いたキルが{FIGHT_MIN_KILLS}つ以上）: "
             f"{len(fs)}回。あなたが関わった（キル・アシスト・デス）のは{k}回。")
    L.append("")
    return L


def build_block(gm: MayhemGame) -> list[str]:
    L: list[str] = []
    md_table(L, ["項目", "この試合"], gm.build_rows())
    return L


def header_block(gm: MayhemGame, n: int) -> list[str]:
    g = gm.g
    rows = [
        ["試合", f"ARAM: メイヘム・パッチ {g.get('patch')}・{mmss(gm.dur_s * 1000)}・{TEAM_JA.get(gm.team, '?')}チーム。"
                 f"{session_text(gm)}"],
        ["あなた", f"{gm.champ(gm.me)}（{gm.cls_ja(gm.me)}・{gm.kind(gm.me)}）{g['kills']}/{g['deaths']}/{g['assists']}"],
        ["数字の出どころ", f"[{OUT_PATH.name}]({OUT_PATH.name}) の{n}章（自動生成）"],
        ["使うシート", sheets_text(gm)],
        ["注意", note_text(gm)],
    ]
    L: list[str] = []
    md_table(L, ["項目", "内容"], rows)
    return L


def fixed_blocks(gm: MayhemGame, n: int, base: dict, mets: dict) -> dict[str, str]:
    """手書きの md に、そのまま（1字も変えずに）入れる部分。点検はこの出力と比べる。"""
    def j(lines: list[str]) -> str:
        return "\n".join(lines).rstrip("\n")
    out = {
        "title": f"# メイヘムの振り返り — {gm.title()}",
        "header": j(header_block(gm, n)),
        "numbers": j(numbers_block(gm, base, mets)),
        "unrecorded": UNRECORDED,
        "deaths": j(deaths_block(gm)),
        "flow": j(flow_block(gm)),
        "build": j(build_block(gm)),
    }
    if session_line(gm):
        out["session"] = session_line(gm)
    return out


def skeleton(gm: MayhemGame, n: int, base: dict, mets: dict, today: date) -> str:
    b = fixed_blocks(gm, n, base, mets)
    w = "〔書く: "
    parts = [
        b["title"], "", f"作成日: {today:%Y-%m-%d}", "", b["header"], "",
        "## 0. この試合の分かれ目（ここだけ読めばOK）",
        f"{w}その試合だけの分かれ目（見立て）を1〜2文。物差し（ダメージ・キル・自分のペース）の3つ。良かったこと（1〜2）。"
        "次の試合で変えること（最大3。1つ目が一番大事）〕", "",
        "## 1. 数字の要点", b["numbers"], "", f"{w}表から言えること（1〜3行）〕", "",
        "## 2. 決まりと照らす", f"{w}判定の表（| 決まり（シートの言葉を短くしたもの） | この試合の記録 | 判定 |）〕", "",
        b["unrecorded"], "",
        "## 3. デスの振り返り", b["deaths"], "", f"{w}要点（分かれ目になったデスを中心に。1〜4行）〕", "",
        "## 4. 試合の流れ", b["flow"], "", f"{w}要点（1〜3行）〕", "",
        "## 5. ビルド・オーグメント（今のシートと比べる）", b["build"], "", f"{w}今のシートとの比べ（表か箇条書き）〕", "",
        "## 6. 次にやること", f"{w}1〜3。シートの章を添える〕",
    ]
    if "session" in b:
        parts += ["", b["session"]]
    return "\n".join(parts) + "\n"


# ---------------- 章を書く ----------------
def section_game(n: int, gm: MayhemGame, base: dict, mets: dict, lines: list[str]) -> None:
    L = lines
    L.append(f"## {n}. {gm.title()}")
    L.append("")
    fn = gm.filename()
    if gm.remake:
        L.append(f"試合: {gm.mid}。リメイク（{mmss(gm.dur_s * 1000)}）なので、振り返りは作りません。")
        L.append("")
        return
    link = f"[{fn}]({fn})" if (OUT_DIR / fn).exists() else f"（未作成。名前の案: `{fn}`）"
    L.append(f"試合: {gm.mid}。振り返り: {link}")
    L.append("")
    g = gm.g
    m = mets[gm.mid]

    # ---- n-1 基本 ----
    L.append(f"### {n}-1 基本")
    L.append("")
    res = gm.result_ja()
    if g.get("surrender"):
        res += "（相手チームの降参で終了）" if gm.win else "（味方チームの降参で終了）"
    tier = gm.tier()
    if gm.sheet is not None:
        sheet = f"[{gm.sheet.name}](../mayhem/{gm.sheet.name})（作成日 {gm.sheet_date or '読めず'}）"
    else:
        sheet = "味方用のシートだけ（あなた用は無し）" if gm.sheet_state == "friend" else "無し"
    rows = [
        ["日時", f"{gm.start:%Y-%m-%d %H:%M}（JST）"],
        ["パッチ", g.get("patch")],
        ["時間", mmss(gm.dur_s * 1000)],
        ["結果", res],
        ["チーム", TEAM_JA.get(gm.team, "?")],
        ["あなた", f"{gm.champ(gm.me)}（{gm.cls_ja(gm.me)}・{gm.kind(gm.me)}）・{g['kills']}/{g['deaths']}/{g['assists']}"
                f"・最後のレベル {g.get('champ_level')}"],
        ["連戦", session_text(gm)],
        ["メイヘム用シート", sheet],
        ["遠隔シート 3-1 の段", f"{tier[0]}（{tier[1]}）" if tier else "表に無い"],
        ["心の鋼・ワーモグ アーマーの決まり", "12/2 の変更より前の試合" if gm.start < HW_RULE_CHANGE else "12/2 の変更の後の試合"],
    ]
    md_table(L, ["項目", "値"], rows)

    # ---- n-2 両チーム ----
    L.append(f"### {n}-2 両チーム（名前は出さない）")
    L.append("")
    rows = []
    order = sorted(gm.rows.values(), key=lambda r: (r["team_id"] != gm.team, -r["dmg_champ"]))
    for r in order:
        pid = r["participant_id"]
        rows.append(["味方" if r["team_id"] == gm.team else "敵", r["champion"], gm.cls_ja(pid), gm.kind(pid),
                     f"{r['kills']}/{r['deaths']}/{r['assists']}", fnum(r["dmg_champ"]),
                     f"{fpct(r['dmg_share'])}（{gm.dmg_rank(pid)}位）", fpct(r["tank_share"]),
                     "あなた" if pid == gm.me else ""])
    md_table(L, ["チーム", "チャンプ", "クラス", "届け方", "K/D/A", "チャンプへのダメージ", "ダメージ比率（チーム内の順位）",
                 "被ダメ＋軽減の比率", "印"], rows)

    # ---- n-3 あなたの物差し ----
    L.append(f"### {n}-3 あなたの物差し（ダメージ・キル・自分のペースの目安）")
    L.append("")
    s = gm.stats[gm.me]
    multi = int(s.get("largestMultiKill") or 0)
    tk, ek = int(g.get("team_kills") or 0), int(g.get("enemy_kills") or 0)
    excl = ((tk - g["kills"]) / ek) if ek else None
    earned, spent = int(s.get("goldEarned") or 0), int(s.get("goldSpent") or 0)
    rows = [
        ["チャンプへのダメージ", f"{fnum(g['dmg_champ'])}（物理 {fnum(s.get('physicalDamageDealtToChampions'))}・"
                              f"魔法 {fnum(s.get('magicDamageDealtToChampions'))}・確定 {fnum(s.get('trueDamageDealtToChampions'))}）"],
        ["ダメージ比率（チーム内の順位）", f"{fpct(g['dmg_share'])}（{gm.dmg_rank(gm.me)}位）"],
        ["同じ試合の同クラスとの差", gm.peer_text("cls")],
        ["同じ試合の同じ届け方との差", gm.peer_text("kind")],
        ["1分あたりのダメージ", fnum(g.get("dmg_per_min"))],
        ["キル（マルチキルの最大）", f"{g['kills']}（{MULTI_JA.get(multi, 'なし') if multi >= 2 else 'なし'}）"],
        ["キル関与", fpct(g.get("kp_calc"), dec=0)],
        ["デス（デス/10分）", f"{g['deaths']}（{fnum(g.get('deaths_per_10min'), dec=2)}）"],
        ["最初のデス", fmt_val(m["first_death_s"], "sec")],
        ["生き残った最長時間", fmt_val(m["longest_alive_s"], "sec")],
        ["被ダメ＋軽減の比率", fpct(g.get("tank_share"))],
        ["回復の合計（試合の記録 totalHeal。味方への回復も入る）", fnum(g.get("heal"))],
        ["敵の動きを止めた時間（秒。試合の記録 timeCCingOthers）", fnum(g.get("cc_time"))],
        ["チームのキル（味方-敵）", f"{tk}-{ek}"],
        ["自分を除いたキルの差", f"{fnum(excl, dec=2)}（（{tk} {MINUS} {g['kills']}）÷ {ek}）" if excl is not None else "—"],
        ["使い残しのゴールド（獲得 − 使用）", f"{fnum(earned - spent)}（{fnum(earned)} {MINUS} {fnum(spent)}）"],
    ]
    md_table(L, ["指標", "値"], rows)

    # ---- n-4 普段との比べ ----
    L.append(f"### {n}-4 普段との比べ（この試合より前のメイヘム。リメイクを除く。中央値）")
    L.append("")
    L += numbers_block(gm, base, mets)

    # ---- n-5 スペル・アイテム・オーグメント ----
    L.append(f"### {n}-5 スペル・アイテム・オーグメント")
    L.append("")
    L += build_block(gm)
    legend = sum(1 for i in gm.items() if gm.st.item.get(i, {}).get("legendary"))
    L.append(f"- 最後の持ち物のうち、完成品（Data Dragon の判定）は{legend}個。")
    L.append("- オーグメントの勝率は出しません（Riot の開発者ポリシー）。")
    L.append("")

    # ---- n-6 デス ----
    L.append(f"### {n}-6 デス（1回ずつ）")
    L.append("")
    rows = []
    for k, d in enumerate(gm.death_info(), 1):
        tw = f"{d['turret'][0]} {fnum(d['turret'][1])}" if d["turret"] else "—"
        near = ("ほかのキルなし" if not (d["near_ally"] or d["near_enemy"])
                else f"味方のデス {d['near_ally']}・敵のデス {d['near_enemy']}")
        lv = (f"{d['lv_me']} / {d['lv_killer'] if d['lv_killer'] is not None else '—'}（{mmss(d['lv_ts'])} の記録）"
              if d["lv_me"] is not None else "—")
        rows.append([k, mmss(d["ts"]), d["killer"], f"{d['n_enemy']}人（{'・'.join(d['enemies']) or '—'}）", d["zone"], tw,
                     near, mmss(d["gap"]) if d["gap"] is not None else "—", lv])
    if rows:
        md_table(L, ["#", "時刻", "あなたを倒した敵", "関わった敵", "場所（3分け）", "一番近い敵のタワー（残っていたもの）",
                     "前後10秒のほかのキル", "前のデスから", "レベル（あなた / あなたを倒した敵。直前の記録）"], rows)
    else:
        L += ["デスはありません。", ""]

    # ---- n-7 キル・アシスト ----
    L.append(f"### {n}-7 キル・アシスト")
    L.append("")
    rows = []
    for e in gm.kills():
        role = gm.my_role_in(e)
        if not role:
            continue
        allies = [gm.champ(i) for i in gm.involved(e) if i != gm.me and gm.team_of(i) == gm.team]
        ep = e.get("position") or {}
        rows.append([mmss(e["timestamp"]), role, gm.champ(e.get("victimId")), "・".join(allies) or "—",
                     zone3(ep.get("x", 0), ep.get("y", 0), gm.team)])
    if rows:
        md_table(L, ["時刻", "あなた", "倒れた敵", "一緒に関わった味方", "場所（3分け）"], rows)
    else:
        L += ["ありません。", ""]

    # ---- n-8 集団戦 ----
    L.append(f"### {n}-8 集団戦（{FIGHT_GAP_MS // 1000}秒以内・{FIGHT_RADIUS:,}以内の場所で続いたキルが{FIGHT_MIN_KILLS}つ以上）")
    L.append("")
    rows = []
    for f in gm.fights():
        inv = "・".join([f"{k} {f['roles'][k]}" for k in ("キル", "アシスト") if f["roles"].get(k)]
                       + (["デス"] if f["died"] else []))
        rows.append([f"{mmss(f['start'])}〜{mmss(f['end'])}", f"{f['ours']}-{f['theirs']}", f["zone"],
                     inv or f"関わりなし{f['note']}"])
    if rows:
        md_table(L, ["時刻", "倒した数（味方-敵）", "場所（3分け）", "あなた"], rows)
    else:
        L += ["ありません。", ""]

    # ---- n-9 試合の流れ ----
    L.append(f"### {n}-9 試合の流れ")
    L.append("")
    L += flow_table(gm)
    blds = []
    for e in gm.events:
        if e.get("type") != "BUILDING_KILL":
            continue
        side = "自分" if e.get("teamId") == gm.team else "敵"
        if e.get("buildingType") == "INHIBITOR_BUILDING":
            nm = f"{side}のインヒビター"
        else:
            tier_ja = {"OUTER_TURRET": "外側", "INNER_TURRET": "内側", "NEXUS_TURRET": "ネクサス前"}.get(str(e.get("towerType")), "")
            nm = f"{side}の{tier_ja}タワー"
        blds.append(f"{mmss(e['timestamp'])} {nm}")
    L.append("- 建物（壊された時刻）: " + ("、".join(blds) if blds else "なし"))
    L.append("")

    # ---- n-10 決まりと照らす材料 ----
    L.append(f"### {n}-10 決まりと照らす材料（記録で決められるものだけ）")
    L.append("")
    items = gm.items()
    avoid = [gm.aug_name(a) for a in gm.augments() if gm.aug_name(a).strip() in AVOID_AUGS]
    deaths = gm.death_info()
    if gm.is_tank():
        tank_txt = f"{fpct(g['dmg_share'])}（15% {'以上' if g['dmg_share'] >= TANK_SHARE_GOAL else '未満'}）"
    else:
        tank_txt = "当てはまらない（Tank タグの無いチャンプ）"
    rows = [
        ["遠隔シート 3-1 の段", f"{tier[0]}（{tier[1]}）" if tier else "表に無い"],
        ["聖体", "選んだ" if gm.has_holy() else "選んでいない"],
        ["攻略シート 7章の、どのチャンプにも共通の避けるオーグメント（聖体・ドーンブリンガーの誓い・巨人の誓い）",
         "・".join(avoid) if avoid else "無し"],
        [f"{gm.st.item_name(HEARTSTEEL)}（終了時）", "持っていた" if HEARTSTEEL in items else "持っていない"],
        [f"{gm.st.item_name(WARMOG)}（終了時）", "持っていた" if WARMOG in items else "持っていない"],
        [f"{gm.st.item_name(THORNMAIL)}（終了時。買った順は記録に無い）", "持っていた" if THORNMAIL in items else "持っていない"],
        ["タンク系（Tank タグ）のダメージ比率 15% 以上（攻略シート 8章）", tank_txt],
        ["敵の外側タワーより奥のデス", f"{sum(1 for d in deaths if d['zone'] == ZONE_NAMES[2])}回（デス {len(deaths)}回のうち）"],
        [f"敵のタワー（残っていたもの）まで {TOWER_NEAR:,} 未満のデス",
         f"{sum(1 for d in deaths if d['turret'] and d['turret'][1] < TOWER_NEAR)}回"],
        ["前後10秒にほかのキルが無いデス", f"{sum(1 for d in deaths if not (d['near_ally'] or d['near_enemy']))}回"],
    ]
    md_table(L, ["項目", "この試合の記録"], rows)
    L.append(UNRECORDED)
    L.append("")


# ---------------- 0章 ----------------
def section_overview(scope: list[MayhemGame], all_games: list[MayhemGame], mets: dict, lines: list[str]) -> None:
    L = lines
    valid = [g for g in scope if not g.remake]
    L.append("## 0. 一覧と全体")
    L.append("")
    L.append("### 0-1 試合の一覧")
    L.append("")
    rows = []
    for n, gm in enumerate(scope, 1):
        fn = gm.filename()
        if gm.remake:
            link = "—（リメイク）"
        else:
            link = f"[開く]({fn})" if (OUT_DIR / fn).exists() else f"未作成（`{fn}`）"
        g = gm.g
        m = mets[gm.mid]
        rows.append([n, f"{md_date(gm.start)} {gm.start:%H:%M}", f"{gm.champ(gm.me)}（{gm.kind(gm.me)}）", gm.result_ja(),
                     mmss(gm.dur_s * 1000), f"{g['kills']}/{g['deaths']}/{g['assists']}",
                     "—" if gm.remake else f"{fpct(g['dmg_share'])}（{gm.dmg_rank(gm.me)}位）",
                     "—" if gm.remake else fpt(m["peer"]), "—" if gm.remake else fnum(g.get("deaths_per_10min"), dec=2), link])
    md_table(L, ["#", "日時", "チャンプ（届け方）", "結果", "時間", "K/D/A", "ダメージ比率（チーム内の順位）", "同クラス差",
                 "デス/10分", "振り返り"], rows)

    L.append("### 0-2 勝敗（リメイクを除く）")
    L.append("")
    rows = [["全体", len(valid), f"{sum(g.win for g in valid)}-{sum(not g.win for g in valid)}",
             wr_cell(sum(g.win for g in valid), len(valid))]]
    for k in KINDS:
        grp = [g for g in valid if g.kind(g.me) == k]
        if grp:
            rows.append([k, len(grp), f"{sum(g.win for g in grp)}-{sum(not g.win for g in grp)}",
                         wr_cell(sum(g.win for g in grp), len(grp))])
    champs = Counter(g.champ(g.me) for g in valid)
    for c, nn in sorted(champs.items(), key=lambda kv: (-kv[1], kv[0])):
        grp = [g for g in valid if g.champ(g.me) == c]
        rows.append([c, nn, f"{sum(g.win for g in grp)}-{sum(not g.win for g in grp)}", wr_cell(sum(g.win for g in grp), nn)])
    md_table(L, ["まとまり", "試合", "勝-負", "勝率 [95%]"], rows)
    L.append("- `[ ]` は Wilson の95%の範囲です。「（参考）」は10試合未満です。勝敗は物差しの外で、添えるだけです。")
    L.append("")

    L.append("### 0-3 物差しの値（届け方別。中央値。同クラス差は、同クラスがいた試合の中央値）")
    L.append("")
    rows = []
    for label, grp in [("全体", valid)] + [(k, [g for g in valid if g.kind(g.me) == k]) for k in KINDS]:
        if not grp:
            continue
        ms = [mets[g.mid] for g in grp]
        n_peer = sum(1 for x in ms if not isnan(x["peer"]))
        rows.append([label, len(grp), fpct(med(x["dmg_share"] for x in ms)), f"{fpt(med(x['peer'] for x in ms))}（{n_peer}試合）",
                     fnum(med(x["kills"] for x in ms)), fpct(med(x["kp"] for x in ms), dec=0),
                     fnum(med(x["d10"] for x in ms), dec=2), fpct(med(x["tank_share"] for x in ms))])
    md_table(L, ["届け方", "試合", "ダメージ比率", "同クラス差", "キル", "キル関与", "デス/10分", "被ダメ＋軽減の比率"], rows)

    L.append("### 0-4 デスの形（リメイクを除く）")
    L.append("")
    ds = [d for g in valid for d in g.death_info()]
    nd = len(ds)

    def cnt(cond) -> str:
        k = sum(1 for d in ds if cond(d))
        return f"{k}（{fpct(k / nd, dec=0) if nd else '—'}）"
    rows = [
        ["デス（全部）", str(nd)],
        [f"場所: {ZONE_NAMES[0]}", cnt(lambda d: d["zone"] == ZONE_NAMES[0])],
        [f"場所: {ZONE_NAMES[1]}", cnt(lambda d: d["zone"] == ZONE_NAMES[1])],
        [f"場所: {ZONE_NAMES[2]}", cnt(lambda d: d["zone"] == ZONE_NAMES[2])],
        [f"敵のタワー（残っていたもの）まで {TOWER_NEAR:,} 未満", cnt(lambda d: d["turret"] and d["turret"][1] < TOWER_NEAR)],
        ["前後10秒にほかのキルが無い", cnt(lambda d: not (d["near_ally"] or d["near_enemy"]))],
        ["前後10秒に味方のデスがある", cnt(lambda d: d["near_ally"] > 0)],
        ["前後10秒に敵のデスがある", cnt(lambda d: d["near_enemy"] > 0)],
        ["関わった敵が1人", cnt(lambda d: d["n_enemy"] == 1)],
        ["関わった敵が2人", cnt(lambda d: d["n_enemy"] == 2)],
        ["関わった敵が3人以上", cnt(lambda d: d["n_enemy"] >= 3)],
        ["倒した敵がチャンプでない（タワー・ミニオンなど）", cnt(lambda d: d["killer"] == "タワー・ミニオンなど")],
        ["開始3分より前", cnt(lambda d: d["ts"] < 180_000)],
    ]
    md_table(L, ["形", "回数（デスに占める割合）"], rows)

    L.append("### 0-5 ビルドの決まりの記録（リメイクを除く）")
    L.append("")
    tanks = [g for g in valid if g.is_tank()]
    rows = [
        ["聖体を選んだ試合", sum(g.has_holy() for g in valid)],
        [f"{scope[0].st.item_name(HEARTSTEEL)}を終了時に持っていた試合", sum(HEARTSTEEL in g.items() for g in valid)],
        [f"{scope[0].st.item_name(WARMOG)}を終了時に持っていた試合", sum(WARMOG in g.items() for g in valid)],
        ["両方を持っていた試合", sum(HEARTSTEEL in g.items() and WARMOG in g.items() for g in valid)],
        ["　そのうち、Tank タグの無いチャンプ", sum(HEARTSTEEL in g.items() and WARMOG in g.items() and not g.is_tank() for g in valid)],
        [f"{scope[0].st.item_name(THORNMAIL)}を終了時に持っていた試合", sum(THORNMAIL in g.items() for g in valid)],
        ["タンク系（Tank タグ）の試合", len(tanks)],
        ["　そのうち、ダメージ比率 15% 以上", sum(g.g["dmg_share"] >= TANK_SHARE_GOAL for g in tanks)],
    ]
    md_table(L, ["項目", "試合"], rows)

    L.append("### 0-6 選んだオーグメント（採用数だけ。勝率は出さない）")
    L.append("")
    ac: Counter = Counter()
    rar: dict[str, str] = {}
    for g in valid:
        for a in set(g.augments()):
            nm = g.aug_name(a)
            ac[nm] += 1
            rar[nm] = g.ctx.aug_rarity.get(a, "?")
    rows = [[nm, rar[nm], k] for nm, k in sorted(ac.items(), key=lambda kv: (-kv[1], kv[0]))]
    md_table(L, ["オーグメント", "レア度", "選んだ試合"], rows)

    L.append("### 0-7 連戦の開始からの時間（リメイクを除く）")
    L.append("")
    rows = []
    buckets = [("2時間未満", 0, 2), ("2〜4時間", 2, 4), ("4時間以上", 4, 99)]
    for label, lo, hi in buckets:
        grp = []
        for g in valid:
            s = g.sess
            if s is None:
                continue
            st0 = g.ctx.session_start.get(int(s["session_id"]))
            h = (g.start - st0).total_seconds() / 3600 if st0 is not None else None
            if h is not None and lo <= h < hi:
                grp.append(g)
        if grp:
            ms = [mets[g.mid] for g in grp]
            rows.append([label, len(grp), f"{sum(g.win for g in grp)}-{sum(not g.win for g in grp)}",
                         wr_cell(sum(g.win for g in grp), len(grp)), fpct(med(x["dmg_share"] for x in ms)),
                         fpt(med(x["peer"] for x in ms)), fnum(med(x["d10"] for x in ms), dec=2)])
    md_table(L, ["連戦の開始からの時間（試合の開始時）", "試合", "勝-負", "勝率 [95%]", "ダメージ比率（中央値）",
                 "同クラス差（中央値）", "デス/10分（中央値）"], rows)

    L.append("### 0-8 表の読み方")
    L.append("")
    first = min(g.start for g in all_games if not g.remake)
    for t in [
        "- **ダメージ比率**: チャンプへのダメージ ÷ チームの合計（build_dataset.py の `dmg_share`）。5人が同じなら 20%。",
        "- **同じ試合の同クラスとの差**: あなたのダメージ比率 − 同じ試合の同じ主クラス（Data Dragon の最初のタグ）のほかのプレイヤー"
        "（敵味方とも）の平均（analyze.py の `mayhem_peer_diff()` と同じ）。いない試合は「—」。",
        "- **届け方・同じ届け方との差**: 遠隔シート 3-2 の4つの型（analyze.py の `delivery_map_sheet()`。シンジドとミス・フォーチュンは"
        "遠隔・スキル型、スウェインは近接・遠隔スキル持ち）。差は、同じ試合の同じ届け方のほかのプレイヤーの平均との差。",
        "- **キル関与**: （キル＋アシスト）÷ チームのキル（`kp_calc`）。**被ダメ＋軽減の比率**: （受けたダメージ＋軽減したダメージ）"
        "÷ チームの合計（`tank_share`）。**生き残った最長時間**は試合の記録（longestTimeSpentLiving）。",
        f"- **普段**: この試合より前のメイヘム（{first:%m/%d} から。リメイクを除く）の中央値。同じチャンプは{SAME_CHAMP_MIN}試合以上のときだけ。"
        "あとから試合を足しても、前の試合の普段の値は変わりません。",
        "- **場所（3分け）**: ARAM は1本道なので、(x+y)/2 を両チームの外側タワーの位置と比べて分けます（タワーの座標は、全メイヘムの"
        "建物の記録から）。**敵のタワーまで**は、そのときに残っていた敵のタワー（外側・内側・ネクサス前）の一番近いものとの距離です。"
        "タワーの攻撃を受けたかどうかは記録に無いので、分かりません。",
        f"- **前後10秒のほかのキル**: デスの前後{NEAR_MS // 1000}秒・{NEAR_DIST:,}以内に起きた、ほかのキル（倒れた味方・倒れた敵）の数です。"
        "近くに誰がいたかは記録に無いので、「ほかのキルなし」でも近くに味方がいたことはありえます（「1人で倒れた」とは書きません）。"
        "集団戦のまとめ方（下）とは数え方が違うので、集団戦の表の行と合わないことがあります（例: 「ほかのキルなし」のデスが、"
        "集団戦の行の終わりの時刻と同じ）。",
        "- **レベル**: デスの直前の1分ごとの記録の値です（メイヘムの記録にはレベルアップの時刻がありません）。",
        f"- **集団戦**: {FIGHT_GAP_MS // 1000}秒以内・{FIGHT_RADIUS:,}以内の場所で続いたキルが{FIGHT_MIN_KILLS}つ以上のまとまり。"
        "まとめ方しだいで、始まりと終わりの時刻は変わります。「関わりなし（m:ss にあなたのデス）」の注記は、その集団戦の始まりの"
        "前60秒以内にあなたのデスがあったときだけ付けます（復活していたかどうかは記録に無い）。",
        "- **タンク系**: Data Dragon のタグに Tank があるチャンプ（2つ目のタグも含むので、シン・ジャオ・ガレン・シンジド・ナサスなども入る。"
        "集計表の9章と同じ数え方）。メイヘム攻略シート 8章のダメージ比率 15% は、型B のタンク向けの目標です。",
        "- **キル（味方-敵）**: そのチームのチャンプが倒した数（タワー・ミニオンなどによるデスは入りません）。終了の列は、チームのキルの"
        "合計と同じです。**チームのゴールド差**: 1分ごとの記録の、チームの合計ゴールドの差。",
        "- **連戦**: build_dataset.py の `add_sessions()`（45分以上空いたら別の連戦。何試合目かは、ランク・ドラフト・スイフト・メイヘムで"
        "数える）。全キューの試合（processed に無い raw の試合も）から数えます。",
        "- **段**: 遠隔シート 3-1 の表（このファイルを作るときに読む）。**オーグメント**は試合の記録の枠の順で、選んだ順とは限りません。",
        "- **記録に無いもの**: 買った順と時刻、受けたダメージの内訳、体力、賞金、提示されたチャンプとベンチ、オーグメントの振り直し、"
        "近くに誰がいたか、立ち回り。ルーンはメイヘムでは無効です。",
    ]:
        L.append(t)
    L.append("")


# ---------------- 自己テスト ----------------
CHECK_GAMES = ["champion", "team_id", "win", "kills", "deaths", "assists", "duration_s", "remake", "dmg_share", "tank_share",
               "kp_calc", "deaths_per_10min", "dmg_per_min", "augments", "items_final"]
CHECK_SESS = ["game_in_session", "prev_result_in_session"]
CHECK_FEATS = ["first_death_min", "deaths_before_10", "deaths_before_14", "kills_before_15", "assists_before_15"]


def same(a, b) -> bool:
    if isnan(a) and isnan(b):
        return True
    if isnan(a) or isnan(b):
        return False
    try:
        return abs(float(a) - float(b)) < 1e-6
    except (TypeError, ValueError):
        return str(a) == str(b)


def self_test(games: list[MayhemGame]) -> tuple[int, list[str]]:
    errors: list[str] = []
    for gm in games:
        k = sum(1 for e in gm.kills() if e.get("killerId") == gm.me)
        a = sum(1 for e in gm.kills() if gm.me in (e.get("assistingParticipantIds") or []))
        d = len(gm.my_deaths())
        for name, mine, rec in (("キル", k, gm.g["kills"]), ("アシスト", a, gm.g["assists"]), ("デス", d, gm.g["deaths"])):
            if mine != rec:
                errors.append(f"{gm.mid}: {name}の数が試合の記録と違う（タイムライン {mine}・記録 {rec}）")
        if gm.frames and not gm.remake:
            tk, ek = gm.team_kills_until(10**12)
            if (tk, ek) != (gm.g["team_kills"], gm.g["enemy_kills"]):
                errors.append(f"{gm.mid}: チームのキルがタイムラインと違う（{tk}-{ek}・記録 {gm.g['team_kills']}-{gm.g['enemy_kills']}）")
        if gm.sess is None:
            errors.append(f"{gm.mid}: 連戦の表に無い")
    try:
        gs = pd.read_csv(PROCESSED / "games.csv", encoding="utf-8-sig", dtype={"patch": str}).set_index("match_id")
        tf = pd.read_csv(PROCESSED / "timeline_features.csv", encoding="utf-8-sig").set_index("match_id")
        de = pd.read_csv(PROCESSED / "deaths.csv", encoding="utf-8-sig")
        pp = pd.read_csv(PROCESSED / "participants.csv", encoding="utf-8-sig")
    except FileNotFoundError:
        print("  processed が無いので、processed との照合は飛ばす")
        return 0, errors
    from analyze import mayhem_peer_diff
    allg = gs.reset_index()
    peer = mayhem_peer_diff(pd.DataFrame(allg[allg["queue_group"] == "メイヘム"]), pp)
    checked = 0
    for gm in games:
        if gm.mid not in gs.index:
            continue
        checked += 1
        for c in CHECK_GAMES:
            mine, rec = gm.g.get(c), gs.at[gm.mid, c]
            if isinstance(mine, bool):
                rec = str(rec) == "True"
            if not same(mine, rec):
                errors.append(f"{gm.mid}: games.{c} が違う（いま {mine!r}・processed {rec!r}）")
        for c in CHECK_SESS:
            if not same(gm.sess.get(c) if gm.sess is not None else None, gs.at[gm.mid, c]):
                errors.append(f"{gm.mid}: games.{c} が違う（いま {gm.sess.get(c) if gm.sess is not None else None!r}・"
                              f"processed {gs.at[gm.mid, c]!r}）")
        if gm.mid in tf.index:
            for c in CHECK_FEATS:
                if not same(gm.feat.get(c), tf.at[gm.mid, c]):
                    errors.append(f"{gm.mid}: timeline_features.{c} が違う（いま {gm.feat.get(c)!r}・processed {tf.at[gm.mid, c]!r}）")
        mine_d = [(r["time_min"], r["killer"], r["n_assist"]) for r in gm.death_rows]
        rec_d = list(de.loc[de["match_id"] == gm.mid, ["time_min", "killer", "n_assist"]].itertuples(index=False, name=None))
        if len(mine_d) != len(rec_d) or any(not (same(x[0], y[0]) and x[1] == y[1] and same(x[2], y[2]))
                                            for x, y in zip(mine_d, rec_d)):
            errors.append(f"{gm.mid}: deaths.csv の行が違う")
        if not same(gm.peer_diff("cls"), peer.get(gm.mid)):
            errors.append(f"{gm.mid}: 同クラスとの差が analyze.py と違う（いま {gm.peer_diff('cls')!r}・{peer.get(gm.mid)!r}）")
    return checked, errors


# ---------------- 前の表から写す章 ----------------
CHAPTER_SPLIT = re.compile(r"(?m)^(?=## \d+\. )")
WRITTEN_LINK = re.compile(r"(?m)^試合: (\S+?)。振り返り: \[([^\]]+_mayhem\.md)\]\(\2\)$")


def written_chapters() -> dict[str, tuple[int, list[str]]]:
    """今の表で、手書きの振り返りへのリンクがあり、そのファイルが今もある章。{試合 ID: (章番号, 章の行)}。

    行は章の見出しから最後の行まで（後ろの空行は含めない）。main() は、作り直さずにこの行を写す。
    """
    if not OUT_PATH.exists():
        return {}
    out: dict[str, tuple[int, list[str]]] = {}
    for part in CHAPTER_SPLIT.split(OUT_PATH.read_text(encoding="utf-8")):
        m = re.match(r"## (\d+)\. ", part)
        if not m or m.group(1) == "0":
            continue
        link = WRITTEN_LINK.search(part)
        if link and (OUT_DIR / link.group(2)).exists():
            out[link.group(1)] = (int(m.group(1)), part.rstrip("\n").split("\n"))
    return out


# ---------------- まとめて作る ----------------
def mayhem_ids() -> list[tuple[str, int]]:
    out = []
    for p in (RAW_LCU / "games").glob("*.json"):
        g = load_json(p)
        if g.get("queueId") == MAYHEM_QUEUE:
            out.append((g.get("gameCreation") or 0, f"{g.get('platformId') or 'JP1'}_{g['gameId']}", int(g["gameId"])))
    return [(mid, gid) for _, mid, gid in sorted(out)]


def build_all(since: str) -> tuple[Ctx, list[MayhemGame], list[MayhemGame], dict, dict]:
    ctx = load_context()
    me_puuid = load_json(RAW_LCU / "current_summoner.json")["puuid"]
    games = []
    for mid, gid in mayhem_ids():
        tp = RAW_LCU / "timelines" / f"{gid}.json"
        tl = load_json(tp) if tp.exists() else {}
        if not tl or tl.get("_missing"):
            print(f"  {mid}: タイムラインが無いので飛ばす")
            continue
        games.append(MayhemGame(mid, load_json(RAW_LCU / "games" / f"{gid}.json"), tl, me_puuid, ctx))
    cut = datetime.fromisoformat(since).replace(tzinfo=JST)
    scope = [g for g in games if g.start >= cut]
    mets = {g.mid: g.metrics() for g in games}
    base = baselines(games, mets)
    return ctx, games, scope, mets, base


def main() -> None:
    setup_console()
    ap = argparse.ArgumentParser(description="メイヘムの1試合ごとの表")
    ap.add_argument("--match", nargs="*", help="この試合の節を表示するだけ（ファイルは書かない）")
    ap.add_argument("--since", default=DEFAULT_SINCE, help="章を作る範囲の始まり（YYYY-MM-DD。既定 2026-11-20）")
    ap.add_argument("--skeleton", metavar="DIR", help="1試合の md の下書きを DIR に出す（表は書き込まない）")
    ap.add_argument("--rebuild-written", action="store_true",
                    help="手書きの振り返りがある試合の章も作り直す（既定は、今の表から写して残す）")
    args = ap.parse_args()

    _, games, scope, mets, base = build_all(args.since)
    print(f"メイヘム: {len(games)}試合（章を作るのは {args.since} 以降の {len(scope)}試合）")
    checked, errors = self_test(games)
    if errors:
        print("自己テストで合わない値があります（書き込みません）:")
        for e in errors:
            print("  " + e)
        sys.exit(1)
    print(f"自己テスト: 全{len(games)}試合でタイムラインと記録が一致。processed と一致 {checked}/{len(games)}"
          "（processed に無い試合は照らしていない）")

    if args.skeleton:
        out = Path(args.skeleton)
        out.mkdir(parents=True, exist_ok=True)
        today = datetime.now(JST).date()
        k = 0
        for n, gm in enumerate(scope, 1):
            if gm.remake:
                continue
            with open(out / gm.filename(), "w", encoding="utf-8", newline="\n") as fp:
                fp.write(skeleton(gm, n, base, mets, today))
            k += 1
        print(f"下書き: {out}（{k}ファイル）")
        return

    if args.rebuild_written:
        frozen: dict[str, tuple[int, list[str]]] = {}
    elif args.since != DEFAULT_SINCE:
        frozen = {}
        print(f"--since が既定（{DEFAULT_SINCE}）と違い、章番号が今の表と合わないので、前の表から写しません。")
    else:
        frozen = written_chapters()
        lost = sorted(set(frozen) - {g.mid for g in scope})
        if lost:
            print(f"前の表で振り返りがあるのに、今は作らない試合: {', '.join(lost)}（タイムラインが無いなど）")
    body: list[str] = []
    kept = 0
    for n, gm in enumerate(scope, 1):
        sec: list[str] = []
        if gm.mid in frozen:
            old_n, old_lines = frozen[gm.mid]
            if old_n != n:
                print(f"{gm.mid}: 前の表では{old_n}章、今は{n}章です（前に試合が足された）。書き込みません。"
                      "--rebuild-written で作り直し、手書きの md の「数字の出どころ」の章番号と決まった表を直してください。")
                sys.exit(1)
            sec = old_lines + [""]
            kept += 1
        else:
            section_game(n, gm, base, mets, sec)
        if args.match is None or gm.mid in args.match:
            body += sec
    if args.match is not None:
        print("\n".join(body))
        return

    head = [
        "# メイヘムの1試合ごとの表（自動生成）",
        "",
        f"生成: {datetime.now():%Y-%m-%d %H:%M}　/　生成元: `claude_works/lol/mayhem_review.py`",
        "",
        f"材料: raw の LCU の試合とタイムライン（メイヘム {len(games)}試合。章を作るのは {args.since} 以降の {len(scope)}試合）。"
        "連戦は全キューの試合から数えます（processed に無い試合はメモリ上で足す）。自己テストは processed"
        f"（games.csv の更新 {datetime.fromtimestamp((PROCESSED / 'games.csv').stat().st_mtime):%Y-%m-%d %H:%M}）。",
        "",
        "このファイルは上書きされます。手で編集しないでください。1試合ごとの振り返り（手書き）は、同じフォルダの "
        "`<日時>_<チャンプ>_mayhem.md` で、目次は [00_index_mayhem.md](00_index_mayhem.md) です。",
        "",
        (f"手書きの振り返りがある試合の章（{kept}章）は、前の表から写して残しています。作り直すと、シートが後から増えたときや、"
         "連戦の最初の試合が後から公式 API に入ったときに、前の章の一部（シートの行、「開始から」）が変わるためです。"
         if kept else "すべての章を、今の記録とシートで作りました。"),
        "",
        "ほかのプレイヤーの名前は出しません（チャンプ名だけ）。オーグメントの勝率は出しません。",
        "",
    ]
    over: list[str] = []
    section_overview(scope, games, mets, over)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="\n") as fp:
        fp.write("\n".join(head + over + body).rstrip("\n") + "\n")
    print(f"書き込み: {OUT_PATH}（{len(head + over + body)}行。前の表から写した章 {kept}）")


if __name__ == "__main__":
    main()
