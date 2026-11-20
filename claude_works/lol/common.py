# -*- coding: utf-8 -*-
"""LoL戦績分析の共通モジュール。

- パス定義・アカウント定数
- .env 読み込み（RIOT_API_KEY）
- Riot API クライアント（レート制限・リトライ付き）
- LCU（起動中クライアントのローカルAPI）クライアント（GET のみ）
- JSON 保存/読込、静的データ読込、キュー分類

秘密情報（APIキー、LCUパスワード）は print もファイル保存もしない。
"""
from __future__ import annotations

import collections
import json
import os
import sys
import time
from pathlib import Path
from typing import Any

import requests

# ---------- パス ----------
# Claude が作る成果物（コード・データ・レポート）は claude_works/ 配下。my_works/ はユーザー自身の作業用。
ROOT = Path(__file__).resolve().parents[2]
WORKS = ROOT / "claude_works"
DATA = WORKS / "data"
RAW_RIOT = DATA / "raw" / "riot"
RAW_LCU = DATA / "raw" / "lcu"
STATIC = DATA / "static"
PROCESSED = DATA / "processed"
REPORTS = WORKS / "reports"
FIGURES = REPORTS / "figures"

# ---------- アカウント ----------
GAME_NAME = "Aim"
TAG_LINE = "PAN6"
PLATFORM = "jp1"  # summoner-v4 / league-v4 / champion-mastery-v4
REGION = "asia"   # account-v1 / match-v5（JP1 → ASIA）

DEFAULT_LOCKFILE = Path(r"C:\Riot Games\League of Legends\lockfile")


def setup_console() -> None:
    """パイプ出力でも日本語が化けないよう stdout/stderr を UTF-8 に統一する。"""
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if reconfigure is not None:
            try:
                reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def ensure_dirs() -> None:
    for p in (RAW_RIOT / "matches", RAW_RIOT / "timelines", RAW_LCU, STATIC, PROCESSED, FIGURES):
        p.mkdir(parents=True, exist_ok=True)


def save_json(path: Path, obj: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
    os.replace(tmp, path)


def load_json(path: Path) -> Any:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


# ---------- .env ----------
KEY_HELP = (
    "\nAPIキーの入手: https://developer.riotgames.com/ にRiotアカウントでログイン → "
    "ダッシュボードの DEVELOPMENT API KEY をコピー（期限切れなら「I'm not a robot」→ REGENERATE API KEY）→ "
    "プロジェクト直下の .env の RIOT_API_KEY= の右側に貼って保存してから再実行してください。"
)


def _read_text_any(path: Path) -> str:
    """UTF-8（BOM有無）/ UTF-16（BOM付き）/ cp932 のどれで保存されていても読む。"""
    raw = path.read_bytes()
    if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
        return raw.decode("utf-16")
    try:
        return raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        return raw.decode("cp932", errors="replace")


def load_env(path: Path = ROOT / ".env") -> dict[str, str]:
    env: dict[str, str] = {}
    if not path.exists():
        return env
    for line in _read_text_any(path).replace("\x00", "").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        env[k.strip()] = v.strip().strip('"').strip("'")
    return env


def get_api_key() -> str:
    key = os.environ.get("RIOT_API_KEY") or load_env().get("RIOT_API_KEY", "")
    if not key:
        raise SystemExit("RIOT_API_KEY が見つかりません。" + KEY_HELP)
    if "xxxxxxxx" in key.lower():
        raise SystemExit(".env の RIOT_API_KEY がサンプル値（RGAPI-xxxxxxxx-...）のままです。" + KEY_HELP)
    if not key.startswith("RGAPI-"):
        print("注意: RIOT_API_KEY が 'RGAPI-' で始まっていません（そのまま試します）。", file=sys.stderr)
    return key


# ---------- Riot API ----------
class RateLimiter:
    """アプリ単位のレート制限（ルーティング値ごと）。開発キー: 20回/1秒・100回/2分。"""

    def __init__(self, limits=((20, 1.0), (100, 120.0)), margin: float = 0.95):
        self.limits = [(max(1, int(n * margin)), w) for n, w in limits]
        self.max_window = max(w for _, w in self.limits)
        self.history: dict[str, collections.deque] = collections.defaultdict(collections.deque)

    def wait(self, key: str) -> None:
        dq = self.history[key]
        while True:
            now = time.monotonic()
            while dq and now - dq[0] >= self.max_window:
                dq.popleft()
            sleep_for = 0.0
            for n, w in self.limits:
                recent = [t for t in dq if now - t < w]
                if len(recent) >= n:
                    sleep_for = max(sleep_for, w - (now - recent[-n]) + 0.05)
            if sleep_for <= 0:
                dq.append(now)
                return
            time.sleep(sleep_for)


class RiotAPIError(Exception):
    pass


class RiotClient:
    def __init__(self, api_key: str):
        self.session = requests.Session()
        self.session.headers.update({"X-Riot-Token": api_key, "User-Agent": "personal-lol-analysis/1.0"})
        self.limiter = RateLimiter()
        self.request_count = 0

    def get(self, routing: str, path: str, params: dict | None = None, allow_404: bool = False) -> Any:
        url = f"https://{routing}.api.riotgames.com{path}"
        for attempt in range(8):
            self.limiter.wait(routing)
            try:
                r = self.session.get(url, params=params, timeout=30)
            except requests.RequestException as e:
                wait = min(60, 2 ** attempt)
                print(f"  通信エラー（{type(e).__name__}）: {wait}秒後に再試行", file=sys.stderr)
                time.sleep(wait)
                continue
            self.request_count += 1
            if r.status_code == 200:
                return r.json()
            if r.status_code == 404 and allow_404:
                return None
            if r.status_code == 429:
                wait = float(r.headers.get("Retry-After", "10"))
                print(f"  429（レート制限）: {wait:.0f}秒待機", file=sys.stderr)
                time.sleep(wait + 0.5)
                continue
            if r.status_code in (500, 502, 503, 504):
                wait = min(60, 2 ** attempt)
                print(f"  HTTP {r.status_code}: {wait}秒後に再試行", file=sys.stderr)
                time.sleep(wait)
                continue
            if r.status_code == 401:
                raise SystemExit("HTTP 401: APIキーが認識されません（期限切れ・再発行で無効化・入力ミス）。" + KEY_HELP)
            if r.status_code == 403:
                raise SystemExit(
                    f"HTTP 403: アクセスが拒否されました（{path}）。キーの期限切れのほか、公開APIで提供されていない"
                    "データ（例: メイヘムの試合は match-v5 で 403。メイヘムは fetch_lcu.py で取得）でも 403 になります。"
                    + KEY_HELP
                )
            raise RiotAPIError(f"HTTP {r.status_code}: {path} :: {r.text[:200]}")
        raise RiotAPIError(f"リトライ上限に達しました: {path}")


# ---------- LCU（ローカルクライアントAPI） ----------
class LCUClient:
    """起動中の League クライアントのローカルAPI。GET のみ使う。"""

    def __init__(self, lockfile: Path | None = None):
        lf = lockfile or Path(
            os.environ.get("LOL_LOCKFILE") or load_env().get("LOL_LOCKFILE") or str(DEFAULT_LOCKFILE)
        )
        if not lf.exists():
            raise SystemExit("LoLクライアントの lockfile が見つかりません。クライアントを起動してから再実行してください。")
        parts = lf.read_text(encoding="utf-8").strip().split(":")
        if len(parts) < 5:
            raise SystemExit("lockfile の形式が想定と違います。")
        _name, _pid, port, password, protocol = parts[:5]
        self.base = f"{protocol}://127.0.0.1:{port}"
        self.session = requests.Session()
        self.session.auth = ("riot", password)
        self.session.verify = False  # localhost の自己署名証明書
        self.session.headers.update({"Accept": "application/json"})
        import urllib3

        urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

    def get(self, path: str, params: dict | None = None) -> tuple[int, Any]:
        try:
            r = self.session.get(self.base + path, params=params, timeout=30)
        except requests.RequestException as e:
            return -1, {"error": type(e).__name__}
        try:
            body = r.json()
        except ValueError:
            body = r.text[:500]
        return r.status_code, body


# ---------- 静的データ ----------
def ddragon_version() -> str:
    return load_json(STATIC / "ddragon_version.json")["version"]


def load_ddragon(name: str, locale: str = "ja_JP", version: str | None = None) -> Any:
    v = version or ddragon_version()
    return load_json(STATIC / "ddragon" / v / locale / f"{name}.json")


def load_queues() -> dict[int, dict]:
    p = STATIC / "queues.json"
    if not p.exists():
        return {}
    return {q["queueId"]: q for q in load_json(p)}


# ---------- キュー分類 ----------
RANKED_QUEUES = {420: "ランク(ソロ/デュオ)", 440: "ランク(フレックス)"}
DRAFT_QUEUES = {400}
SWIFT_QUEUES = {480}
BOT_QUEUES = {830, 840, 850, 870, 880, 890}
# メイヘムの gameMode 文字列（queues.json: 2400 = "ARAM: Mayhem"、LCU履歴で gameMode=KIWI を確認済み）
MAYHEM_GAME_MODES: set[str] = {"KIWI"}


def classify_queue(queue_id: int, game_mode: str, queues_meta: dict[int, dict]) -> str:
    """ランク / ドラフト / スイフト / メイヘム / ARAM / Bot / チュートリアル / その他 に分類。"""
    desc = (queues_meta.get(queue_id, {}).get("description") or "").lower()
    if queue_id in RANKED_QUEUES:
        return "ランク"
    if queue_id in DRAFT_QUEUES:
        return "ドラフト"
    if queue_id == 3140 or game_mode.upper() == "PRACTICETOOL" or "practice" in desc:
        return "練習"  # 3140 = Multiplayer Practice Tool Custom（CommunityDragon の queues で確認）
    if queue_id in SWIFT_QUEUES or "swiftplay" in desc:
        return "スイフト"
    if "mayhem" in desc or game_mode.upper() in MAYHEM_GAME_MODES:
        return "メイヘム"
    if queue_id in BOT_QUEUES or "co-op" in desc or "bot" in desc:
        return "Bot"
    if 2000 <= queue_id <= 2020 or "tutorial" in desc:
        return "チュートリアル"
    if queue_id == 450 or game_mode.upper() == "ARAM":
        return "ARAM"
    return "その他"
