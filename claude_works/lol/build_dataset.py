# -*- coding: utf-8 -*-
"""生JSON（Riot API の試合・タイムライン）→ 分析用CSV。

出力（claude_works/data/processed/）:
  games.csv             自分の1試合=1行（キュー分類、チャンプ属性、主要指標、対面、ビルド、ルーン、スペル、オーグメント、セッション）
  participants.csv      全参加者（チーム内比率やロビー比較用）
  timeline_features.csv 自分の時間帯別指標（@5/@10/@15 の CS・ゴールド・XP と対面差、序盤デス、完成アイテム時刻、スキル順）
  deaths.csv            自分のデス（時刻・座標・キラー）
  purchases.csv         自分の購入（ITEM_UNDO 反映後）
  skills.csv            自分のスキル上げ順

使い方: uv run python claude_works/lol/build_dataset.py
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime, timedelta, timezone

import pandas as pd

from common import (
    PROCESSED,
    RAW_LCU,
    RAW_RIOT,
    STATIC,
    classify_queue,
    ensure_dirs,
    load_ddragon,
    load_json,
    load_queues,
    setup_console,
)

JST = timezone(timedelta(hours=9))
SESSION_GAP_MIN = 45   # これ以上空いたら別セッション
EARLY_DEATH_MIN = 14   # 「序盤デス」の境界（分）
REMAKE_MAX_SEC = 300   # リメイク判定の上限（ゲートで確認済みの値に合わせる）
HEARTSTEEL, WARMOG = 3084, 3083
CONTROL_WARD = 2055
SLOT = {1: "Q", 2: "W", 3: "E", 4: "R"}
SHARD = {
    5001: "体力(成長)", 5002: "物理防御", 5003: "魔法防御", 5005: "攻撃速度", 5007: "スキルヘイスト",
    5008: "アダプティブフォース", 5010: "移動速度", 5011: "体力", 5013: "行動妨害耐性&スロウ耐性",
}


def patch_label(game_version: str) -> str:
    """gameVersion '16.23.xxx' → '26.23'（2026年のクライアント内部番号 16.x = パッチ 26.x）。"""
    parts = str(game_version).split(".")
    if len(parts) < 2 or not parts[0].isdigit():
        return str(game_version)
    major = int(parts[0])
    return f"{major + 10}.{parts[1]}" if 14 <= major <= 20 else f"{major}.{parts[1]}"


class Static:
    def __init__(self) -> None:
        champ_ja = load_ddragon("champion")["data"]
        champ_en = load_ddragon("champion", "en_US")["data"]
        self.champ: dict[int, dict] = {}
        for k, c in champ_ja.items():
            tags = c.get("tags") or []
            info = c.get("info") or {}
            rng = (c.get("stats") or {}).get("attackrange", 0)
            self.champ[int(c["key"])] = {
                "name": c["name"],
                "name_en": champ_en.get(k, {}).get("name", k),
                "cls": tags[0] if tags else "",
                "tags": "/".join(tags),
                "tank": "Tank" in tags,
                "ranged": rng >= 300,
                "dmg": "AP" if info.get("magic", 0) > info.get("attack", 0) else "AD",
                "difficulty": info.get("difficulty"),
            }
        self.item: dict[int, dict] = {}
        for k, it in load_ddragon("item")["data"].items():
            tags = it.get("tags") or []
            gold = (it.get("gold") or {}).get("total", 0)
            boots = "Boots" in tags
            self.item[int(k)] = {
                "name": it.get("name", k),
                "boots_t2": boots and k != "1001" and "1001" in (it.get("from") or []),
                "legendary": (not it.get("into")) and gold >= 2000 and not boots
                and "Consumable" not in tags and "Trinket" not in tags,
            }
        self.spell = {int(s["key"]): s["name"] for s in load_ddragon("summoner")["data"].values()}
        self.perk: dict[int, str] = {}
        for tree in load_ddragon("runesReforged"):
            self.perk[tree["id"]] = tree["name"]
            for slot in tree["slots"]:
                for r in slot["runes"]:
                    self.perk[r["id"]] = r["name"]
        self.aug: dict[int, str] = {}
        p = STATIC / "cdragon" / "cherry-augments_ja_jp.json"
        if p.exists():
            for a in load_json(p):
                if isinstance(a, dict) and a.get("id") is not None:
                    name = (a.get("nameTRA") or a.get("name") or "").strip()
                    # 名前が空のもの（例: 3176 = ヘッドライナー「Pentakill」の特典）は内部名で表示
                    self.aug[a["id"]] = name or f"（{a.get('augmentNameId') or a['id']}）"
        self.queues = load_queues()

    def champ_attr(self, cid: int, key: str, default=None):
        return self.champ.get(cid, {}).get(key, default)

    def item_name(self, iid: int) -> str:
        return self.item.get(iid, {}).get("name", f"item{iid}") if iid else ""


def participant_row(p: dict, st: Static) -> dict:
    ch = p.get("challenges") or {}
    perks = p.get("perks") or {}
    styles = perks.get("styles") or []
    prim = styles[0] if styles else {}
    sub = styles[1] if len(styles) > 1 else {}
    prim_sel = [s.get("perk") for s in prim.get("selections", [])]
    sub_sel = [s.get("perk") for s in sub.get("selections", [])]
    sp = perks.get("statPerks") or {}
    cid = int(p.get("championId") or 0)
    items = [p.get(f"item{i}", 0) or 0 for i in range(7)]
    augs = [p.get(f"playerAugment{i}", 0) or 0 for i in range(1, 7)]
    s1, s2 = int(p.get("summoner1Id") or 0), int(p.get("summoner2Id") or 0)
    spells = sorted([st.spell.get(s1, str(s1)), st.spell.get(s2, str(s2))])
    return {
        "participant_id": p.get("participantId"),
        "team_id": p.get("teamId"),
        "puuid": p.get("puuid"),
        "champion_id": cid,
        "champion": st.champ_attr(cid, "name", p.get("championName")),
        "champion_en": st.champ_attr(cid, "name_en", p.get("championName")),
        "cls": st.champ_attr(cid, "cls", ""),
        "tags": st.champ_attr(cid, "tags", ""),
        "is_tank": st.champ_attr(cid, "tank", False),
        "is_ranged": st.champ_attr(cid, "ranged", False),
        "dmg_type": st.champ_attr(cid, "dmg", ""),
        "difficulty": st.champ_attr(cid, "difficulty"),
        "position": p.get("teamPosition") or "",
        "individual_position": p.get("individualPosition") or "",
        "win": bool(p.get("win")),
        "kills": p.get("kills", 0),
        "deaths": p.get("deaths", 0),
        "assists": p.get("assists", 0),
        "champ_level": p.get("champLevel"),
        "cs": (p.get("totalMinionsKilled", 0) or 0) + (p.get("neutralMinionsKilled", 0) or 0),
        "gold": p.get("goldEarned", 0),
        "dmg_champ": p.get("totalDamageDealtToChampions", 0),
        "dmg_taken": p.get("totalDamageTaken", 0),
        "dmg_mitigated": p.get("damageSelfMitigated", 0),
        "heal": p.get("totalHeal", 0),
        "heal_ally": p.get("totalHealsOnTeammates", 0),
        "shield_ally": p.get("totalDamageShieldedOnTeammates", 0),
        "cc_time": p.get("timeCCingOthers", 0),
        "vision": p.get("visionScore", 0),
        "wards_placed": p.get("wardsPlaced", 0),
        "wards_killed": p.get("wardsKilled", 0),
        "control_wards_bought": p.get("visionWardsBoughtInGame", 0),
        "dmg_buildings": p.get("damageDealtToBuildings", 0),
        "turret_takedowns": p.get("turretTakedowns", 0),
        "dragon_kills": p.get("dragonKills", 0),
        "time_dead": p.get("totalTimeSpentDead", 0),
        "longest_alive": p.get("longestTimeSpentLiving", 0),
        "first_blood": bool(p.get("firstBloodKill")) or bool(p.get("firstBloodAssist")),
        "kp": ch.get("killParticipation"),
        "team_dmg_pct": ch.get("teamDamagePercentage"),
        "taken_on_team_pct": ch.get("damageTakenOnTeamPercentage"),
        "solo_kills": ch.get("soloKills"),
        "lane_cs_10": ch.get("laneMinionsFirst10Minutes"),
        "max_cs_adv_lane": ch.get("maxCsAdvantageOnLaneOpponent"),
        "turret_plates": ch.get("turretPlatesTaken"),
        "skillshots_dodged": ch.get("skillshotsDodged"),
        "spell1": st.spell.get(s1, str(s1)),
        "spell2": st.spell.get(s2, str(s2)),
        "spells": " + ".join(spells),
        "keystone": st.perk.get(prim_sel[0], str(prim_sel[0])) if prim_sel else "",
        "primary_tree": st.perk.get(prim.get("style"), str(prim.get("style"))) if prim else "",
        "secondary_tree": st.perk.get(sub.get("style"), str(sub.get("style"))) if sub else "",
        "primary_runes": " / ".join(st.perk.get(x, str(x)) for x in prim_sel[1:]),
        "secondary_runes": " / ".join(st.perk.get(x, str(x)) for x in sub_sel),
        "shards": " / ".join(SHARD.get(sp.get(k), str(sp.get(k))) for k in ("offense", "flex", "defense") if sp.get(k)),
        "items_final": " / ".join(st.item_name(i) for i in items[:6] if i),
        "item_ids_final": " ".join(str(i) for i in items[:6] if i),
        "has_heartsteel_end": HEARTSTEEL in items,
        "has_warmog_end": WARMOG in items,
        "augments": " / ".join(st.aug.get(a, str(a)) for a in augs if a),
        "augment_ids": " ".join(str(a) for a in augs if a),
    }


def resolve_purchases(events: list[dict], pid: int) -> list[dict]:
    """ITEM_PURCHASED を時系列で並べ、ITEM_UNDO で取り消された購入を除く。"""
    bought: list[dict] = []
    for e in events:
        if e.get("participantId") != pid:
            continue
        t = e.get("type")
        if t == "ITEM_PURCHASED":
            bought.append({"t": e["timestamp"], "item": e.get("itemId")})
        elif t == "ITEM_UNDO" and e.get("beforeId"):
            for i in range(len(bought) - 1, -1, -1):
                if bought[i]["item"] == e["beforeId"]:
                    bought.pop(i)
                    break
    return bought


def frame_val(frames: list[dict], minute: int, pid: int, key: str):
    if minute >= len(frames):
        return None
    pf = (frames[minute].get("participantFrames") or {}).get(str(pid))
    if not pf:
        return None
    if key == "cs":
        return (pf.get("minionsKilled", 0) or 0) + (pf.get("jungleMinionsKilled", 0) or 0)
    return pf.get(key)


def timeline_rows(mid: str, tl: dict, me_pid: int, opp_pid: int | None, pid2champ: dict, st: Static):
    frames = tl["info"]["frames"]
    events = [e for f in frames for e in f.get("events", [])]
    feat: dict = {"match_id": mid}
    for minute in (5, 10, 15):
        for key, name in (("cs", "cs"), ("totalGold", "gold"), ("xp", "xp"), ("level", "level")):
            mine = frame_val(frames, minute, me_pid, key)
            feat[f"{name}_{minute}"] = mine
            if opp_pid:
                theirs = frame_val(frames, minute, opp_pid, key)
                feat[f"opp_{name}_{minute}"] = theirs
                feat[f"{name}_diff_{minute}"] = (mine - theirs) if (mine is not None and theirs is not None) else None

    deaths, kills_15, assists_15 = [], 0, 0
    for e in events:
        if e.get("type") != "CHAMPION_KILL":
            continue
        tmin = e["timestamp"] / 60000
        if e.get("victimId") == me_pid:
            pos = e.get("position") or {}
            deaths.append({
                "match_id": mid,
                "time_min": round(tmin, 2),
                "x": pos.get("x"),
                "y": pos.get("y"),
                "killer": pid2champ.get(e.get("killerId"), "（タワー/ミニオン等）"),
                "n_assist": len(e.get("assistingParticipantIds") or []),
                "killed_by_lane_opp": e.get("killerId") == opp_pid if opp_pid else None,
            })
        elif tmin < 15:
            if e.get("killerId") == me_pid:
                kills_15 += 1
            elif me_pid in (e.get("assistingParticipantIds") or []):
                assists_15 += 1
    feat["deaths_before_10"] = sum(d["time_min"] < 10 for d in deaths)
    feat[f"deaths_before_{EARLY_DEATH_MIN}"] = sum(d["time_min"] < EARLY_DEATH_MIN for d in deaths)
    feat["first_death_min"] = deaths[0]["time_min"] if deaths else None
    feat["kills_before_15"] = kills_15
    feat["assists_before_15"] = assists_15
    feat["solo_deaths_to_opp_before_15"] = sum(
        1 for d in deaths if d["time_min"] < 15 and d["killed_by_lane_opp"] and d["n_assist"] == 0
    )

    feat["wards_placed_before_15"] = sum(
        1 for e in events if e.get("type") == "WARD_PLACED" and e.get("creatorId") == me_pid and e["timestamp"] < 900000
    )
    feat["plates_by_me"] = sum(
        1 for e in events if e.get("type") == "TURRET_PLATE_DESTROYED" and e.get("killerId") == me_pid
    )
    feat["objectives_participated"] = sum(
        1 for e in events if e.get("type") == "ELITE_MONSTER_KILL"
        and (e.get("killerId") == me_pid or me_pid in (e.get("assistingParticipantIds") or []))
    )

    bought = resolve_purchases(events, me_pid)
    purchases = []
    completed = []
    for b in bought:
        info = st.item.get(b["item"], {})
        purchases.append({
            "match_id": mid,
            "time_min": round(b["t"] / 60000, 2),
            "item_id": b["item"],
            "item": st.item_name(b["item"]),
            "legendary": bool(info.get("legendary")),
            "boots_t2": bool(info.get("boots_t2")),
        })
        if info.get("legendary") and b["item"] not in [c[0] for c in completed]:
            completed.append((b["item"], b["t"] / 60000))
    for i in range(3):
        feat[f"item{i + 1}"] = st.item_name(completed[i][0]) if len(completed) > i else ""
        feat[f"item{i + 1}_id"] = completed[i][0] if len(completed) > i else None
        feat[f"item{i + 1}_min"] = round(completed[i][1], 1) if len(completed) > i else None
    boots = next((p for p in purchases if p["boots_t2"]), None)
    feat["boots"] = boots["item"] if boots else ""
    feat["boots_min"] = boots["time_min"] if boots else None
    feat["control_wards_before_15"] = sum(1 for p in purchases if p["item_id"] == CONTROL_WARD and p["time_min"] < 15)
    feat["first_buy"] = " + ".join(p["item"] for p in purchases if p["time_min"] < 1.5)

    skills = []
    for e in events:
        if e.get("type") == "SKILL_LEVEL_UP" and e.get("participantId") == me_pid and e.get("levelUpType", "NORMAL") == "NORMAL":
            skills.append({"match_id": mid, "time_min": round(e["timestamp"] / 60000, 2), "skill": SLOT.get(e.get("skillSlot"), "?")})
    order = "".join(s["skill"] for s in skills)
    feat["skill_first3"] = order[:3]
    feat["skill_order"] = order[:18]
    counts: Counter = Counter()
    reached5: dict[str, int] = {}
    for idx, s in enumerate(skills):
        counts[s["skill"]] += 1
        if s["skill"] in "QWE" and counts[s["skill"]] == 5 and s["skill"] not in reached5:
            reached5[s["skill"]] = idx
    rest = sorted((k for k in "QWE" if k not in reached5), key=lambda k: -counts[k])
    feat["skill_max_order"] = ">".join(sorted(reached5, key=reached5.get) + rest)
    return feat, deaths, purchases, skills


MAIN_GROUPS = {"ランク", "ドラフト", "スイフト", "メイヘム"}


def add_sessions(games: pd.DataFrame) -> pd.DataFrame:
    """セッション（45分以上空いたら区切り）・セッション内の何戦目か・直前の試合結果。

    区切りは全試合（Bot・練習を含む）で判定する。何戦目かと直前の結果は、対象キュー
    （ランク/ドラフト/スイフト/メイヘム）の試合だけで数える（Bot や練習の勝敗を「直前の結果」にしない）。
    """
    games = games.sort_values("start_ts").reset_index(drop=True)
    session_id, idx_in_session, prev_result = [], [], []
    sid, idx, last_end, last_win = 0, 0, None, None
    for _, g in games.iterrows():
        start = g["start_ts"]
        if last_end is None or (start - last_end).total_seconds() / 60 > SESSION_GAP_MIN:
            sid += 1
            idx = 0
            last_win = None
        session_id.append(sid)
        is_main = g["queue_group"] in MAIN_GROUPS
        if is_main:
            idx += 1
        idx_in_session.append(idx if is_main else None)
        prev_result.append("" if last_win is None else ("勝ち" if last_win else "負け"))
        last_end = start + timedelta(seconds=int(g["duration_s"]))
        if is_main and not g["remake"]:
            last_win = bool(g["win"])
    games["session_id"] = session_id
    games["game_in_session"] = idx_in_session
    games["prev_result_in_session"] = prev_result
    return games


# LCU（v4 形式）の stats のうち、match-v5 と同じ名前で使う項目
LCU_STAT_KEYS = [
    "win", "kills", "deaths", "assists", "champLevel", "totalMinionsKilled", "neutralMinionsKilled", "goldEarned",
    "totalDamageDealtToChampions", "totalDamageTaken", "damageSelfMitigated", "totalHeal", "timeCCingOthers",
    "visionScore", "wardsPlaced", "wardsKilled", "visionWardsBoughtInGame", "longestTimeSpentLiving",
    "firstBloodKill", "firstBloodAssist", "gameEndedInEarlySurrender", "gameEndedInSurrender",
    *[f"item{i}" for i in range(7)], *[f"playerAugment{i}" for i in range(1, 7)],
]


def lcu_game_to_info(game: dict) -> dict:
    """LCU の試合詳細（/lol-match-history/v1/games/{id}、v4 形式）を match-v5 の info に近い形へ変換する。

    match-v5 にない項目（challenges、teamPosition、味方への回復/シールド量、死亡時間）は持たない。
    """
    ident = {pi["participantId"]: (pi.get("player") or {}) for pi in game.get("participantIdentities", [])}
    parts = []
    for p in game.get("participants", []):
        s = p.get("stats") or {}
        d = {k: s[k] for k in LCU_STAT_KEYS if k in s}
        d.update({
            "participantId": p.get("participantId"),
            "teamId": p.get("teamId"),
            "puuid": ident.get(p.get("participantId"), {}).get("puuid"),
            "championId": p.get("championId"),
            "summoner1Id": p.get("spell1Id"),
            "summoner2Id": p.get("spell2Id"),
            "teamPosition": "",
            "damageDealtToBuildings": s.get("damageDealtToTurrets", 0),
            "turretTakedowns": s.get("turretKills", 0),
        })
        if s.get("perkPrimaryStyle"):
            d["perks"] = {
                "styles": [
                    {"style": s.get("perkPrimaryStyle"), "selections": [{"perk": s.get(f"perk{i}")} for i in range(4)]},
                    {"style": s.get("perkSubStyle"), "selections": [{"perk": s.get(f"perk{i}")} for i in (4, 5)]},
                ],
                "statPerks": {},
            }
        parts.append(d)
    return {
        "queueId": game.get("queueId"),
        "gameMode": game.get("gameMode"),
        "mapId": game.get("mapId"),
        "gameVersion": game.get("gameVersion"),
        "gameStartTimestamp": game.get("gameCreation"),
        "gameDuration": game.get("gameDuration"),
        "participants": parts,
    }


def process_game(mid: str, info: dict, me_puuid: str, frames: list | None, source: str, st: Static, acc: dict) -> None:
    """1試合分を処理して acc に追加する。frames はタイムラインのフレーム一覧（無ければ None）。"""
    q = info.get("queueId", -1)
    mode = info.get("gameMode", "")
    group = classify_queue(q, mode, st.queues)
    dur = int(info.get("gameDuration", 0))
    start = datetime.fromtimestamp((info.get("gameStartTimestamp") or info.get("gameCreation") or 0) / 1000, JST)
    prows = [participant_row(p, st) for p in info["participants"]]
    for r in prows:
        for iid in str(r["item_ids_final"]).split():
            if int(iid) not in st.item:
                acc["unknown_items"][int(iid)] += 1

    # チーム集計 → チーム内比率
    team = {}
    for tid in {r["team_id"] for r in prows}:
        tr = [r for r in prows if r["team_id"] == tid]
        team[tid] = {
            "kills": sum(r["kills"] for r in tr),
            "dmg": sum(r["dmg_champ"] for r in tr),
            "tanked": sum(r["dmg_taken"] + r["dmg_mitigated"] for r in tr),
            "gold": sum(r["gold"] for r in tr),
        }
    for r in prows:
        t = team[r["team_id"]]
        r["dmg_share"] = r["dmg_champ"] / t["dmg"] if t["dmg"] else None
        r["tank_share"] = (r["dmg_taken"] + r["dmg_mitigated"]) / t["tanked"] if t["tanked"] else None
        r["gold_share"] = r["gold"] / t["gold"] if t["gold"] else None
        r["kp_calc"] = (r["kills"] + r["assists"]) / t["kills"] if t["kills"] else None
        r["n_legendary_end"] = sum(
            1 for i in str(r["item_ids_final"]).split() if st.item.get(int(i), {}).get("legendary")
        )
        acc["parts"].append({"match_id": mid, "queue_id": q, "queue_group": group, "duration_s": dur,
                             "data_source": source, **r})

    me = next((r for r in prows if r["puuid"] == me_puuid), None)
    if me is None:
        print(f"  警告: {mid} に本人が見つからない")
        return
    me_raw = next(p for p in info["participants"] if p.get("puuid") == me_puuid)
    opp = None
    if me["position"]:
        opp = next((r for r in prows if r["team_id"] != me["team_id"] and r["position"] == me["position"]), None)
    early_flag = bool(me_raw.get("gameEndedInEarlySurrender"))
    mins = dur / 60 if dur else None
    g = {
        "match_id": mid,
        "data_source": source,
        "queue_id": q,
        "queue_group": group,
        "queue_name": (st.queues.get(q) or {}).get("description"),
        "game_mode": mode,
        "map_id": info.get("mapId"),
        "patch": patch_label(info.get("gameVersion", "")),
        "start_ts": start,
        "date": start.strftime("%Y-%m-%d"),
        "hour": start.hour,
        "duration_s": dur,
        "duration_min": round(dur / 60, 2),
        "remake": early_flag and dur <= REMAKE_MAX_SEC,
        "early_surrender_flag": early_flag,
        "surrender": bool(me_raw.get("gameEndedInSurrender")),
        **{k: v for k, v in me.items() if k != "puuid"},
        "kda": (me["kills"] + me["assists"]) / max(1, me["deaths"]),
        "cs_per_min": me["cs"] / mins if mins else None,
        "gold_per_min": me["gold"] / mins if mins else None,
        "dmg_per_min": me["dmg_champ"] / mins if mins else None,
        "tanked_per_min": (me["dmg_taken"] + me["dmg_mitigated"]) / mins if mins else None,
        "deaths_per_10min": me["deaths"] / (mins / 10) if mins else None,
        "vision_per_min": me["vision"] / mins if mins else None,
        "team_kills": team[me["team_id"]]["kills"],
        "enemy_kills": sum(t["kills"] for tid, t in team.items() if tid != me["team_id"]),
    }
    if opp:
        g.update({
            "opp_champion": opp["champion"],
            "opp_champion_en": opp["champion_en"],
            "opp_cls": opp["cls"],
            "opp_is_ranged": opp["is_ranged"],
            "opp_dmg_type": opp["dmg_type"],
            "opp_kills": opp["kills"],
            "opp_deaths": opp["deaths"],
            "opp_assists": opp["assists"],
            "opp_cs": opp["cs"],
            "opp_gold": opp["gold"],
            "opp_dmg_champ": opp["dmg_champ"],
            "cs_diff_end": me["cs"] - opp["cs"],
            "gold_diff_end": me["gold"] - opp["gold"],
        })
    acc["games"].append(g)

    if frames:
        pid2champ = {r["participant_id"]: r["champion"] for r in prows}
        feat, ds, ps, ss = timeline_rows(
            mid, {"info": {"frames": frames}}, me["participant_id"], opp["participant_id"] if opp else None, pid2champ, st
        )
        acc["feats"].append(feat)
        for d in ds:
            d.update({"queue_group": group, "position": me["position"], "champion": me["champion"], "win": me["win"]})
        acc["deaths"] += ds
        acc["purchases"] += ps
        acc["skills"] += ss


def main() -> None:
    setup_console()
    ensure_dirs()
    st = Static()
    acc: dict = {"games": [], "parts": [], "feats": [], "deaths": [], "purchases": [], "skills": [],
                 "unknown_items": Counter()}

    # 1) Riot API（match-v5）: メイヘム以外の全試合
    acct = load_json(RAW_RIOT / "account.json")
    ids = load_json(RAW_RIOT / "match_ids.json")
    for mid in ids:
        mp = RAW_RIOT / "matches" / f"{mid}.json"
        if not mp.exists():
            continue
        tp = RAW_RIOT / "timelines" / f"{mid}.json"
        tl = load_json(tp) if tp.exists() else {}
        frames = None if tl.get("_missing") else (tl.get("info") or {}).get("frames")
        process_game(mid, load_json(mp)["info"], acct["puuid"], frames, "match-v5", st, acc)

    # 2) LCU: match-v5 に無い試合（メイヘム＝match-v5 では 403、練習ツール）。クライアントが保持する最新100試合のみ
    window_start = None
    hist_path = RAW_LCU / "match_history.json"
    if hist_path.exists():
        lcu_me = load_json(RAW_LCU / "current_summoner.json")
        hist = load_json(hist_path)
        if hist:
            window_start = datetime.fromtimestamp(min(h["gameCreation"] for h in hist) / 1000, JST)
        known = set(ids)
        for h in hist:
            mid = f"{h.get('platformId') or 'JP1'}_{h['gameId']}"
            dp = RAW_LCU / "games" / f"{h['gameId']}.json"
            if mid in known or not dp.exists():
                continue
            tp = RAW_LCU / "timelines" / f"{h['gameId']}.json"
            frames = load_json(tp).get("frames") if tp.exists() else None
            process_game(mid, lcu_game_to_info(load_json(dp)), lcu_me["puuid"], frames, "LCU", st, acc)

    gdf = add_sessions(pd.DataFrame(acc["games"]))
    # LCU の保持範囲より前はメイヘムの試合が見えない → セッション分析はこの範囲内に限定する
    gdf["in_full_window"] = (gdf["start_ts"] >= window_start) if window_start is not None else True
    out = {
        "games.csv": gdf,
        "participants.csv": pd.DataFrame(acc["parts"]).drop(columns=["puuid"]),
        "timeline_features.csv": pd.DataFrame(acc["feats"]),
        "deaths.csv": pd.DataFrame(acc["deaths"]),
        "purchases.csv": pd.DataFrame(acc["purchases"]),
        "skills.csv": pd.DataFrame(acc["skills"]),
    }
    for name, df in out.items():
        df.to_csv(PROCESSED / name, index=False, encoding="utf-8-sig")
        print(f"{name}: {len(df)}行")
    if acc["unknown_items"]:
        print("Data Dragon 最新版に無いアイテムID:", dict(acc["unknown_items"].most_common(15)))
    print("分類×取得元の試合数:", gdf.groupby(["queue_group", "data_source"]).size().to_dict())
    if window_start is not None:
        print(f"LCU の保持範囲（セッション分析の対象）: {window_start:%Y-%m-%d %H:%M} 以降")


if __name__ == "__main__":
    main()
