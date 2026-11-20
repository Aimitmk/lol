# -*- coding: utf-8 -*-
"""起動中の LoL クライアント（LCU）から情報を取得する（GET のみ・APIキー不要）。

取得するもの: 現在のサモナー、地域、ランク、ルーンページ、熟練度、所持チャンピオン、
アイテムセット、試合履歴一覧（最新100試合・保存済み分と統合）、全試合の詳細、
メイヘムのタイムライン（match-v5 はメイヘムを 403 で返さないため、メイヘムの唯一の取得元）、career-stats（取れれば）。
エンドポイントは非公式で変わりうるため、失敗したものは _status.json に記録する。

使い方: uv run python claude_works/lol/fetch_lcu.py [--details GAMEID ...]
  --details: 指定した gameId の試合詳細も取得（メイヘムのオーグメント確認などに使う）
"""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime

from common import RAW_LCU, LCUClient, ensure_dirs, load_json, save_json, setup_console


def fetch(lcu: LCUClient, status: dict, name: str, path: str, params: dict | None = None):
    code, body = lcu.get(path, params)
    status[name] = {"path": path, "status": code}
    if code == 200:
        save_json(RAW_LCU / f"{name}.json", body)
        return body
    return None


def fetch_match_history(lcu: LCUClient, status: dict) -> list[dict]:
    """試合履歴一覧を取得（クライアントは最新100試合まで）。過去に保存した分とは gameId で統合する。

    20件ずつのページングは 2ページ目以降が返らないため、endIndex を大きく取って1回で取得する。
    新しい試合をすると古い試合から押し出されるので、保存済みの分は消さずに残す。
    """
    path = "/lol-match-history/v1/products/lol/current-summoner/matches"
    out_path = RAW_LCU / "match_history.json"
    games: dict[int, dict] = {g["gameId"]: g for g in load_json(out_path)} if out_path.exists() else {}
    before = len(games)
    code, body = lcu.get(path, {"begIndex": 0, "endIndex": 199})
    if code == 200 and isinstance(body, dict):
        for g in (body.get("games") or {}).get("games") or []:
            if g.get("gameId") is not None:
                games[g["gameId"]] = g
    status["match_history"] = {"path": path, "status": code, "games": len(games), "new": len(games) - before}
    ordered = sorted(games.values(), key=lambda g: g.get("gameCreation", 0), reverse=True)
    save_json(out_path, ordered)
    return ordered


def fetch_game_details(lcu: LCUClient, status: dict, history: list[dict]) -> None:
    """全試合の詳細（10人分）と、メイヘム（match-v5 では 403）のタイムラインを保存。既存はスキップ。"""
    new_d = new_t = fail = 0
    for g in history:
        gid = g["gameId"]
        dp = RAW_LCU / "games" / f"{gid}.json"
        if not dp.exists():
            code, body = lcu.get(f"/lol-match-history/v1/games/{gid}")
            if code == 200 and isinstance(body, dict):
                save_json(dp, body)
                new_d += 1
            else:
                fail += 1
        if g.get("queueId") == 2400:
            tp = RAW_LCU / "timelines" / f"{gid}.json"
            if not tp.exists():
                code, body = lcu.get(f"/lol-match-history/v1/game-timelines/{gid}")
                if code == 200 and isinstance(body, dict):
                    save_json(tp, body)
                    new_t += 1
                else:
                    fail += 1
    status["game_details"] = {"new_details": new_d, "new_mayhem_timelines": new_t, "failed": fail}


def main() -> None:
    setup_console()
    ensure_dirs()
    ap = argparse.ArgumentParser()
    ap.add_argument("--details", nargs="*", type=int, default=[], help="試合詳細を取得する gameId")
    args = ap.parse_args()

    lcu = LCUClient()
    status: dict = {}

    me = fetch(lcu, status, "current_summoner", "/lol-summoner/v1/current-summoner")
    if not me:
        raise SystemExit("current-summoner を取得できませんでした（クライアントにログインしていますか？）")
    fetch(lcu, status, "region_locale", "/riotclient/region-locale")
    fetch(lcu, status, "ranked_stats", "/lol-ranked/v1/current-ranked-stats")
    fetch(lcu, status, "perk_pages", "/lol-perks/v1/pages")
    fetch(lcu, status, "champion_mastery", "/lol-champion-mastery/v1/local-player/champion-mastery")
    fetch(lcu, status, "owned_champions_minimal", "/lol-champions/v1/owned-champions-minimal")
    sid = me.get("summonerId")
    if sid:
        fetch(lcu, status, "champions_minimal", f"/lol-champions/v1/inventories/{sid}/champions-minimal")
        fetch(lcu, status, "item_sets", f"/lol-item-sets/v1/item-sets/{sid}/sets")
    puuid = me.get("puuid")
    if puuid:
        fetch(lcu, status, "career_stats_games", f"/lol-career-stats/v1/summoner-games/{puuid}")

    history = fetch_match_history(lcu, status)
    fetch_game_details(lcu, status, history)

    for gid in args.details:
        fetch(lcu, status, f"game_{gid}", f"/lol-match-history/v1/games/{gid}")

    # 過去の実行結果とマージして保存（--details の記録を消さない）
    status_path = RAW_LCU / "_status.json"
    prev = load_json(status_path) if status_path.exists() else {}
    prev.update(status)
    save_json(status_path, prev)

    # ---- 要約（秘密情報は出さない） ----
    print(f"サモナー: {me.get('gameName')}#{me.get('tagLine')}  レベル {me.get('summonerLevel')}")
    print("エンドポイント状況:")
    for name, st in status.items():
        extra = {k: v for k, v in st.items() if k not in ("path", "status")}
        print(f"  {name:28s} {st.get('status', '')} {extra if extra else ''}")
    if history:
        qc = Counter((g.get("queueId"), g.get("gameMode")) for g in history)
        first = datetime.fromtimestamp(min(g.get("gameCreation", 0) for g in history) / 1000)
        last = datetime.fromtimestamp(max(g.get("gameCreation", 0) for g in history) / 1000)
        print(f"履歴一覧: {len(history)}試合（{first:%Y-%m-%d} 〜 {last:%Y-%m-%d}）")
        for (q, m), n in qc.most_common():
            print(f"  queueId={q} gameMode={m}: {n}")


if __name__ == "__main__":
    main()
