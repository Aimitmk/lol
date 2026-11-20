# -*- coding: utf-8 -*-
"""Riot API から全試合（キュー無指定）とタイムラインを取得してキャッシュする。

- account-v1 (asia)  : Riot ID → puuid（このAPIキー用に暗号化された puuid）
- summoner-v4 / league-v4 / champion-mastery-v4 (jp1)
- match-v5 (asia)    : 全試合ID（100件ずつ）→ 試合詳細 + タイムライン
既に保存済みの試合はスキップするので、再実行すると差分だけ取得する。

使い方: uv run python claude_works/lol/fetch_riot.py [--no-timeline]
"""
from __future__ import annotations

import argparse
import time
from collections import Counter
from urllib.parse import quote

from common import (
    GAME_NAME,
    PLATFORM,
    RAW_RIOT,
    REGION,
    TAG_LINE,
    RiotClient,
    ensure_dirs,
    get_api_key,
    load_json,
    save_json,
    setup_console,
)


def main() -> None:
    setup_console()
    ensure_dirs()
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-timeline", action="store_true", help="タイムラインを取得しない")
    args = ap.parse_args()

    rc = RiotClient(get_api_key())

    acct = rc.get(REGION, f"/riot/account/v1/accounts/by-riot-id/{quote(GAME_NAME)}/{quote(TAG_LINE)}")
    save_json(RAW_RIOT / "account.json", acct)
    puuid = acct["puuid"]
    print(f"アカウント: {acct.get('gameName')}#{acct.get('tagLine')}")

    for name, path in [
        ("summoner", f"/lol/summoner/v4/summoners/by-puuid/{puuid}"),
        ("league_entries", f"/lol/league/v4/entries/by-puuid/{puuid}"),
        ("champion_mastery", f"/lol/champion-mastery/v4/champion-masteries/by-puuid/{puuid}"),
    ]:
        data = rc.get(PLATFORM, path, allow_404=True)
        if data is not None:
            save_json(RAW_RIOT / f"{name}.json", data)
        else:
            print(f"  {name}: 404（データなし）")

    # ---- 全試合ID ----
    ids: list[str] = []
    start = 0
    while True:
        batch = rc.get(REGION, f"/lol/match/v5/matches/by-puuid/{puuid}/ids", {"start": start, "count": 100})
        if not batch:
            break
        ids.extend(batch)
        if len(batch) < 100:
            break
        start += 100
    ids = list(dict.fromkeys(ids))  # 重複除去（順序維持）
    save_json(RAW_RIOT / "match_ids.json", ids)
    print(f"試合ID: {len(ids)}件")

    # ---- 試合詳細 + タイムライン ----
    t0 = time.time()
    new_m = new_t = missing_t = 0
    for i, mid in enumerate(ids, 1):
        mpath = RAW_RIOT / "matches" / f"{mid}.json"
        if not mpath.exists():
            m = rc.get(REGION, f"/lol/match/v5/matches/{mid}", allow_404=True)
            if m is not None:
                save_json(mpath, m)
                new_m += 1
        if not args.no_timeline:
            tpath = RAW_RIOT / "timelines" / f"{mid}.json"
            if not tpath.exists():
                t = rc.get(REGION, f"/lol/match/v5/matches/{mid}/timeline", allow_404=True)
                save_json(tpath, t if t is not None else {"_missing": True})
                new_t += 1
                if t is None:
                    missing_t += 1
        if i % 20 == 0 or i == len(ids):
            print(f"  {i}/{len(ids)}  新規 試合{new_m}・タイムライン{new_t}  経過{time.time() - t0:.0f}秒", flush=True)

    # ---- 要約 ----
    qc = Counter()
    for mid in ids:
        mpath = RAW_RIOT / "matches" / f"{mid}.json"
        if mpath.exists():
            info = load_json(mpath)["info"]
            qc[(info.get("queueId"), info.get("gameMode"))] += 1
    print(f"完了: APIリクエスト {rc.request_count}回、新規 試合{new_m}・タイムライン{new_t}（取得不可 {missing_t}）")
    for (q, m), n in qc.most_common():
        print(f"  queueId={q} gameMode={m}: {n}")


if __name__ == "__main__":
    main()
