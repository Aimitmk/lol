# -*- coding: utf-8 -*-
"""静的データの取得（APIキー不要）。

- Data Dragon: champion / item / runesReforged / summoner（ja_JP・en_US）、map11 画像
- Riot 開発者向け静的JSON: queues / maps / gameModes / gameTypes
- CommunityDragon: オーグメント定義の候補（取れたものだけ保存）

使い方: uv run python claude_works/lol/fetch_static.py [--version 26.22.1 ...]
  --version を付けると、その Data Dragon バージョンも追加取得する（古いパッチのアイテム名解決用）。
"""
from __future__ import annotations

import argparse
import sys
import time

import requests

from common import STATIC, ensure_dirs, save_json, setup_console

DD = "https://ddragon.leagueoflegends.com"
DD_FILES = ["champion", "item", "runesReforged", "summoner"]
DD_LOCALES = ["ja_JP", "en_US"]
RIOT_STATIC = "https://static.developer.riotgames.com/docs/lol"
RIOT_STATIC_FILES = ["queues", "maps", "gameModes", "gameTypes"]
# オーグメント定義の候補（存在しないものは 404 になるだけ）
CDRAGON_CANDIDATES = {
    "cherry-augments_ja_jp.json": "https://raw.communitydragon.org/latest/plugins/rcp-be-lol-game-data/global/ja_jp/v1/cherry-augments.json",
    "cherry-augments_default.json": "https://raw.communitydragon.org/latest/plugins/rcp-be-lol-game-data/global/default/v1/cherry-augments.json",
    "cdragon_arena_ja_jp.json": "https://raw.communitydragon.org/latest/cdragon/arena/ja_jp.json",
    "cdragon_arena_en_us.json": "https://raw.communitydragon.org/latest/cdragon/arena/en_us.json",
}

session = requests.Session()
session.headers.update({"User-Agent": "personal-lol-analysis/1.0"})


def get_json(url: str):
    for attempt in range(4):
        try:
            r = session.get(url, timeout=30)
        except requests.RequestException:
            time.sleep(2 ** attempt)
            continue
        if r.status_code == 200:
            return r.json()
        if r.status_code == 404:
            return None
        time.sleep(2 ** attempt)
    return None


def fetch_ddragon_version(version: str) -> list[str]:
    """指定バージョンの Data Dragon JSON を保存。失敗したファイル名を返す。"""
    failed = []
    for loc in DD_LOCALES:
        for name in DD_FILES:
            out = STATIC / "ddragon" / version / loc / f"{name}.json"
            if out.exists():
                continue
            data = get_json(f"{DD}/cdn/{version}/data/{loc}/{name}.json")
            if data is None:
                failed.append(f"{version}/{loc}/{name}")
                continue
            save_json(out, data)
    return failed


def main() -> None:
    setup_console()
    ensure_dirs()
    ap = argparse.ArgumentParser()
    ap.add_argument("--version", nargs="*", default=[], help="追加で取得する Data Dragon バージョン")
    args = ap.parse_args()

    versions = get_json(f"{DD}/api/versions.json")
    if not versions:
        raise SystemExit("Data Dragon のバージョン一覧を取得できませんでした。")
    latest = versions[0]
    save_json(STATIC / "ddragon_versions.json", versions)
    save_json(STATIC / "ddragon_version.json", {"version": latest})
    print(f"Data Dragon 最新: {latest}")

    failed = fetch_ddragon_version(latest)
    for v in args.version:
        if v in versions:
            failed += fetch_ddragon_version(v)
        else:
            print(f"  バージョン {v} は Data Dragon に存在しません")

    map_png = STATIC / "map11.png"
    if not map_png.exists():
        r = session.get(f"{DD}/cdn/{latest}/img/map/map11.png", timeout=30)
        if r.status_code == 200:
            map_png.write_bytes(r.content)
        else:
            failed.append("map11.png")

    for name in RIOT_STATIC_FILES:
        data = get_json(f"{RIOT_STATIC}/{name}.json")
        if data is None:
            failed.append(f"{name}.json")
        else:
            save_json(STATIC / f"{name}.json", data)

    got = []
    for fname, url in CDRAGON_CANDIDATES.items():
        data = get_json(url)
        if data is not None:
            save_json(STATIC / "cdragon" / fname, data)
            got.append(fname)
    print(f"CommunityDragon 取得: {got or 'なし'}")

    if failed:
        print("取得失敗:", ", ".join(failed), file=sys.stderr)
    print("静的データの取得完了")


if __name__ == "__main__":
    main()
