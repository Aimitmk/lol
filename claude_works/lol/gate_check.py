# -*- coding: utf-8 -*-
"""Riot API 取得直後の確認ゲート。

1. アカウント: account-v1 と LCU の Riot ID 一致、LCU履歴 gameId N と match-v5 JP1_N の重なり
2. キュー: queueId × gameMode × 分類 × 件数・期間・勝敗
3. データ量: 分類 × チャンピオン件数、SR のポジション分布
4. メイヘム: オーグメント項目の有無と値
5. リメイク: gameEndedInEarlySurrender の試合時間
6. タイムラインの有無、パッチ分布
7. LCU（メイヘムの唯一の取得元）: 保持範囲・件数・詳細/タイムライン・オーグメント
8. 変換の検証: 両方にある SR の試合で、LCU→match-v5 変換結果と match-v5 の値を比較
9. ランク件数: match-v5 のソロ/デュオ試合と、クライアントのランク成績（勝敗）の突き合わせ

使い方: uv run python claude_works/lol/gate_check.py
"""
from __future__ import annotations

from collections import Counter, defaultdict
from datetime import datetime

from build_dataset import Static, lcu_game_to_info, participant_row
from common import (
    RAW_LCU,
    RAW_RIOT,
    classify_queue,
    load_ddragon,
    load_json,
    load_queues,
    setup_console,
)


def lcu_sections(acct_puuid: str, lcu_puuid: str) -> None:
    hist = load_json(RAW_LCU / "match_history.json")
    ids = set(load_json(RAW_RIOT / "match_ids.json"))
    print("\n== 7. LCU（クライアントが保持する直近の試合。11/21 は100試合、11/22 は200試合を返した） ==")
    if hist:
        ts = [h["gameCreation"] for h in hist]
        print(f"  {len(hist)}試合  {datetime.fromtimestamp(min(ts) / 1000):%m/%d %H:%M} 〜 {datetime.fromtimestamp(max(ts) / 1000):%m/%d %H:%M}")
        print("  キュー別:", dict(Counter(h["queueId"] for h in hist)))
        only = [h for h in hist if f"{h.get('platformId') or 'JP1'}_{h['gameId']}" not in ids]
        print(f"  match-v5 に無い試合: {len(only)}（キュー別 {dict(Counter(h['queueId'] for h in only))}）")
        may = [h for h in hist if h["queueId"] == 2400]
        n_det = sum((RAW_LCU / "games" / f"{h['gameId']}.json").exists() for h in may)
        n_tl = sum((RAW_LCU / "timelines" / f"{h['gameId']}.json").exists() for h in may)
        with_aug = 0
        for h in may:
            p = RAW_LCU / "games" / f"{h['gameId']}.json"
            if p.exists():
                g = load_json(p)
                pid = next(pi["participantId"] for pi in g["participantIdentities"] if pi["player"].get("puuid") == lcu_puuid)
                st = next(x["stats"] for x in g["participants"] if x["participantId"] == pid)
                with_aug += any(st.get(f"playerAugment{i}") for i in range(1, 7))
        print(f"  メイヘム {len(may)}試合: 詳細 {n_det} / タイムライン {n_tl} / オーグメントあり {with_aug}")

    print("\n== 8. 変換の検証（LCU→match-v5 形式、両方にある SR 試合） ==")
    st = Static()
    fields = ["champion", "win", "kills", "deaths", "assists", "cs", "gold", "dmg_champ", "dmg_taken",
              "dmg_mitigated", "vision", "items_final", "spells", "keystone", "control_wards_bought", "wards_placed"]
    checked, mism = 0, []
    for h in hist:
        mid = f"{h.get('platformId') or 'JP1'}_{h['gameId']}"
        dp = RAW_LCU / "games" / f"{h['gameId']}.json"
        if mid not in ids or not dp.exists():
            continue
        v5 = load_json(RAW_RIOT / "matches" / f"{mid}.json")["info"]
        a = participant_row(next(p for p in v5["participants"] if p.get("puuid") == acct_puuid), st)
        lc = lcu_game_to_info(load_json(dp))
        b = participant_row(next(p for p in lc["participants"] if p.get("puuid") == lcu_puuid), st)
        diffs = {f: (a[f], b[f]) for f in fields if a[f] != b[f]}
        if v5.get("gameDuration") != lc.get("gameDuration"):
            diffs["duration"] = (v5.get("gameDuration"), lc.get("gameDuration"))
        if diffs:
            mism.append((mid, diffs))
        checked += 1
        if checked >= 6:
            break
    print(f"  {checked}試合を比較 → 不一致 {len(mism)}試合")
    for mid, d in mism[:4]:
        print("   ", mid, d)


def ranked_check(rows: list[dict]) -> None:
    print("\n== 9. ランク（ソロ/デュオ）件数の突き合わせ ==")
    solo = sorted((r for r in rows if r["queue"] == 420), key=lambda r: r["start"])
    for r in solo:
        print(f"  {r['start']:%m/%d %H:%M} {r['dur'] // 60:>2}分 {'勝' if r['win'] else '負'}"
              f"{'（リメイク）' if r['remake'] else ''} {r['champ']} {r['pos']}")
    rk = load_json(RAW_LCU / "ranked_stats.json")
    q = next((x for x in rk.get("queues", []) if x.get("queueType") == "RANKED_SOLO_5x5"), {})
    valid = [r for r in solo if not r["remake"]]
    print(f"  match-v5: {len(solo)}試合（リメイク除外 {len(valid)}: {sum(r['win'] for r in valid)}勝"
          f"{sum(not r['win'] for r in valid)}敗） / クライアント: {q.get('wins')}勝{q.get('losses')}敗")


def main() -> None:
    setup_console()
    queues = load_queues()
    champs = {int(c["key"]): c["name"] for c in load_ddragon("champion")["data"].values()}

    # ---- 1. アカウント ----
    acct = load_json(RAW_RIOT / "account.json")
    lcu_me = load_json(RAW_LCU / "current_summoner.json")
    riot_id_api = f"{acct.get('gameName')}#{acct.get('tagLine')}"
    riot_id_lcu = f"{lcu_me.get('gameName')}#{lcu_me.get('tagLine')}"
    ids = load_json(RAW_RIOT / "match_ids.json")
    lcu_hist = load_json(RAW_LCU / "match_history.json") if (RAW_LCU / "match_history.json").exists() else []
    lcu_ids = {f"{g.get('platformId', 'JP1')}_{g['gameId']}" for g in lcu_hist}
    overlap = lcu_ids & set(ids)
    print("== 1. アカウント ==")
    print(f"  Riot API: {riot_id_api} / LCU: {riot_id_lcu} → {'一致' if riot_id_api.lower() == riot_id_lcu.lower() else '不一致!'}")
    print(f"  試合ID接頭辞: {Counter(i.split('_')[0] for i in ids)}")
    print(f"  LCU履歴 {len(lcu_ids)}試合のうち match-v5 に存在: {len(overlap)}  欠け: {sorted(lcu_ids - set(ids))[:5]}")

    # ---- 試合を読む ----
    puuid = acct["puuid"]
    rows = []
    mayhem_aug_samples = []
    keys_by_group: dict[str, set] = defaultdict(set)
    for mid in ids:
        p = RAW_RIOT / "matches" / f"{mid}.json"
        if not p.exists():
            continue
        m = load_json(p)
        info = m["info"]
        me = next((x for x in info["participants"] if x.get("puuid") == puuid), None)
        if me is None:
            print(f"  警告: {mid} に本人が見つからない")
            continue
        group = classify_queue(info.get("queueId", -1), info.get("gameMode", ""), queues)
        keys_by_group[group] |= set(me.keys())
        tl = RAW_RIOT / "timelines" / f"{mid}.json"
        has_tl = tl.exists() and not load_json(tl).get("_missing")
        rows.append({
            "mid": mid,
            "queue": info.get("queueId"),
            "mode": info.get("gameMode"),
            "group": group,
            "start": datetime.fromtimestamp(info.get("gameStartTimestamp", info.get("gameCreation", 0)) / 1000),
            "dur": info.get("gameDuration", 0),
            "ver": ".".join(str(info.get("gameVersion", "")).split(".")[:2]),
            "champ": champs.get(me.get("championId"), me.get("championName")),
            "pos": me.get("teamPosition") or "-",
            "win": bool(me.get("win")),
            "remake": bool(me.get("gameEndedInEarlySurrender")),
            "tl": has_tl,
        })
        if group == "メイヘム" and len(mayhem_aug_samples) < 3:
            mayhem_aug_samples.append({k: v for k, v in me.items() if "ugment" in k.lower()})

    # ---- 2. キュー ----
    print("\n== 2. キュー（queueId × gameMode） ==")
    by_q = defaultdict(list)
    for r in rows:
        by_q[(r["queue"], r["mode"], r["group"])].append(r)
    for (q, mode, g), rs in sorted(by_q.items(), key=lambda kv: -len(kv[1])):
        w = sum(r["win"] for r in rs if not r["remake"])
        l = sum((not r["win"]) for r in rs if not r["remake"])
        desc = queues.get(q, {}).get("description")
        print(f"  {q:>5} {mode:<10} → {g:<8} {len(rs):>4}試合  {w}勝{l}敗  "
              f"{min(r['start'] for r in rs):%m/%d}〜{max(r['start'] for r in rs):%m/%d}  ({desc})")

    # ---- 3. データ量 ----
    print("\n== 3. 分類 × チャンピオン（試合数） ==")
    by_g = defaultdict(Counter)
    for r in rows:
        by_g[r["group"]][r["champ"]] += 1
    for g, c in by_g.items():
        print(f"  [{g}] " + ", ".join(f"{k}:{v}" for k, v in c.most_common()))
    print("\n  SRのポジション分布:")
    for g in ("ランク", "ドラフト", "スイフト"):
        c = Counter(r["pos"] for r in rows if r["group"] == g)
        if c:
            print(f"   [{g}] {dict(c)}")

    # ---- 4. メイヘム ----
    print("\n== 4. メイヘムのオーグメント項目 ==")
    for s in mayhem_aug_samples:
        print("  ", s)
    if "メイヘム" in keys_by_group and "スイフト" in keys_by_group:
        extra = sorted(keys_by_group["メイヘム"] - keys_by_group["スイフト"])
        print("  メイヘムにだけある項目:", extra)

    # ---- 5. リメイク ----
    print("\n== 5. リメイク（gameEndedInEarlySurrender） ==")
    for r in rows:
        if r["remake"]:
            print(f"  {r['mid']} {r['group']} {r['dur'] // 60}分{r['dur'] % 60}秒 win={r['win']}")
    short = [r for r in rows if r["dur"] < 300 and not r["remake"]]
    print(f"  フラグなしで5分未満の試合: {[(r['mid'], r['dur']) for r in short]}")

    # ---- 6. タイムライン・パッチ ----
    print("\n== 6. タイムライン有無・パッチ ==")
    for g in by_g:
        rs = [r for r in rows if r["group"] == g]
        print(f"  [{g}] タイムラインあり {sum(r['tl'] for r in rs)}/{len(rs)}")
    print("  パッチ分布:", dict(Counter(r["ver"] for r in rows)))
    print(f"\n合計 {len(rows)}試合  期間 {min(r['start'] for r in rows):%Y-%m-%d} 〜 {max(r['start'] for r in rows):%Y-%m-%d}")

    lcu_sections(acct["puuid"], lcu_me["puuid"])
    ranked_check(rows)


if __name__ == "__main__":
    main()
