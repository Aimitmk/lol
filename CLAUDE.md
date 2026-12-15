# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## このプロジェクト

1人のプレイヤーの LoL 戦績を集めて分析する、個人用のスクリプト集。
- 対象: `claude_works/lol/common.py` の `GAME_NAME` / `TAG_LINE`、サーバーは JP1。
- 目的: キュー（ランク／ドラフト／スイフト／メイヘム）ごとに、勝率を上げるためのプレイ改善と、ポジション・チャンピオン・アイテム・スペル・ルーンの見直しを提案する。
- 依頼の原文（目的、好み、避けたいこと）は `my_works/prompts/` にある。

- Claude が作るもの（コード・データ・レポート）は、すべて `claude_works/` に置く。`my_works/` はユーザーの作業場所なので、読むだけにする。
- `.env`（`RIOT_API_KEY`、任意で `LOL_LOCKFILE`）と、LoL クライアントの `lockfile`（LCU のパスワードを含む）は、開かず、表示もしない。スクリプトが自分で読み込む。書式は `.env.example` を参照。

## 環境とコマンド

uv の仮想プロジェクト（`package = false`、Python 3.12、`.venv/`）。
- 依存は `pyproject.toml` に追加してから `uv sync` する。
- スクリプトはプロジェクト直下から、ファイルパスで実行する。同じフォルダから `from common import ...` しているので、`python -m` では動かない。

| `uv run python claude_works/lol/…` | 前提 | 役割 |
|---|---|---|
| `fetch_static.py [--version X ...]` | なし（キー不要） | Data Dragon（ja_JP / en_US）、queues などの静的 JSON、CommunityDragon のオーグメント定義、マップ画像 |
| `fetch_lcu.py [--details GAMEID ...]` | LoL クライアントが起動・ログイン中 | ローカル API（GET のみ）から、試合履歴、試合詳細、メイヘムのタイムライン、ランク成績など |
| `fetch_riot.py [--no-timeline]` | `.env` に有効な `RIOT_API_KEY`（開発キーは24時間で失効） | match-v5 の全試合とタイムライン、アカウント・ランク・熟練度 |
| `gate_check.py` | 3つの fetch が済んでいる | 取得後の確認（Riot ID の一致、キュー分類、件数、LCU からの変換の検証、ランク件数の突き合わせ）。表示だけ |
| `build_dataset.py` | fetch_static と fetch_riot が済んでいる（LCU は任意）。オフラインで動く | 生 JSON → `data/processed/*.csv` |
| `analyze.py` | build_dataset が済んでいる。オフラインで動く | CSV → `reports/analysis_tables.md` と `reports/figures/*.png`（上書きする） |
| `rank_review.py [--match ID ...]` | fetch_static と fetch_riot が済んでいる（processed は自己テストと普段の値に使う）。オフラインで動く | ランク戦の1試合ごとの表 → `reports/rank_feedback/rank_game_tables.md`（上書きする）。`--match` は表示だけで、書き込まない |
| `mayhem_review.py [--match ID ...] [--since YYYY-MM-DD] [--skeleton DIR] [--rebuild-written]` | fetch_static と fetch_lcu が済んでいる（連戦を数えるのに raw/riot も読む。processed は自己テストに使う）。オフラインで動く | メイヘムの1試合ごとの表 → `reports/mayhem_feedback/mayhem_game_tables.md`（上書きする。章は `--since` 以降、既定 2026-11-20）。手書きの振り返りがある試合の章は、作り直さずに今の表から写す（`--rebuild-written` で全部作り直す。そのときは手書きの md の決まった表も直す）。`--match` は表示だけ。`--skeleton` は、手書きの md の下書き（決まった表入り）を DIR に出す |

- 通常の順番は fetch_static → fetch_lcu → fetch_riot → gate_check → build_dataset → analyze。
- fetch 系は保存済みのファイルを飛ばす。再実行すると、差分だけを取得する。
- テストとリンターはない。取得結果の確認は `gate_check.py` の出力で行う。

## データの流れと2つの取得元

`data/static/` → `data/raw/{riot,lcu}/` → `data/processed/*.csv` → `reports/`
- すべて `claude_works/` の下にある。
- パスは `common.py` の定数で、`__file__` から決まる。

- **メイヘム（queueId 2400、gameMode `KIWI`）は、match-v5 では 403 になる。**
  - 取得元は LCU だけで、クライアントは最新100試合しか保持しない。
  - `fetch_lcu.py` は、`raw/lcu/match_history.json` に gameId で統合し、古い分も残す。数日おきに実行しないと、メイヘムの記録が欠ける。
  - LCU の保持範囲より前の期間は、メイヘムが見えない。そのため、連戦（セッション）の分析は `games.csv` の `in_full_window` 列で絞る。
- Riot API の 403 は、キーの期限切れのほか、公開 API に無いデータ（メイヘム）でも返る。
- **puuid は Riot API と LCU で値が違う**（Riot API の puuid は、API キーごとに暗号化されている）。本人を探すときは次の puuid を使う。
  - match-v5 側: `raw/riot/account.json`
  - LCU 側: `raw/lcu/current_summoner.json`
- 試合 ID の対応: LCU の `gameId` N = match-v5 の `JP1_N`（接頭辞は `platformId`）。
- `build_dataset.py` の処理:
  - match-v5 の全試合と、match-v5 に無い LCU の試合（メイヘム、練習ツール）を、同じ `process_game()` で処理する。
  - LCU の試合は、先に `lcu_game_to_info()` で match-v5 の形に寄せる。どちらの取得元かは `data_source` 列（`match-v5` / `LCU`）で分かる。
  - LCU の試合詳細は v4 形式で、`teamPosition` と `challenges` が無い。そのため、LCU の試合の列は次のようになる。
    - 空になる列: `position`、対面の `opp_*` 列、`challenges` から取る列（`kp`、`team_dmg_pct`、`solo_kills` など）。
    - 計算される列: `kp_calc`、`dmg_share`、`tank_share`。メイヘムの分析はこれらを使う。
    - 0 が入る列（欠損ではない）: `heal_ally`、`shield_ally`、`time_dead`、`dragon_kills`。`LCU_STAT_KEYS` に含まれないため。メイヘムで平均を取ると、エラーにならずに0になる。
  - LCU のタイムラインには購入イベントが無い。アイテムは、試合終了時の所持品で判定する。
- タイムラインが 404 の試合には `{"_missing": true}` を保存し、再取得しないようにしている。
- パッチ表記: `gameVersion` と Data Dragon の `16.23` が、公式パッチの `26.23` にあたる（`patch_label()`）。統計サイトも `16.xx` と表記する。
- Data Dragon は、最新版（`data/static/ddragon_version.json`）だけを読む。
  - `fetch_static.py --version` で古い版も保存できるが、`load_ddragon()` の呼び出し元は、どれもバージョンを指定していない。
  - 最新版に無いアイテム ID は、`build_dataset.py` が最後に表示する。

## キュー分類

`common.classify_queue()` は、日本語のラベル（ランク／ドラフト／スイフト／メイヘム／ARAM／Bot／チュートリアル／練習／その他）を返す。
- この文字列は、そのまま CSV の `queue_group` 列の値になる。
- 次の箇所でも、キーとして使われている。
  - `build_dataset.py` の `MAIN_GROUPS`
  - `analyze.py` の `MAIN_GROUPS` / `SR_GROUPS` / `EXCLUDED_GROUPS` / `SR_BUCKETS`
  - `gate_check.py` の文字列
- ラベルを変えるときは、これらをすべてそろえる。
- メイヘムの判定は2か所に分かれている。
  - `classify_queue`: `queues.json` の説明文か、gameMode `KIWI` で判定する。
  - `fetch_lcu.py` と `gate_check.py`: queueId `2400` を直接使う。

## 分析とレポートのルール

- 勝率には Wilson の95%区間を付ける。10試合未満は「（参考）」とする。
- 次の試合は勝率から除外する。
  - リメイク（`gameEndedInEarlySurrender` かつ300秒以下）
  - Bot、練習、チュートリアル
- サモナーズリフトは、「スイフト」と「ドラフト＋ランク」に分けて集計する。スイフトは経済と試合時間が違うため。
- 勝ち試合と負け試合の比較には、15分までの指標だけを使う。試合終了時の合計値は、勝敗の結果でもあるため。
- メイヘムには対面が無い。チーム内の比率と、同じ試合で同じクラスを使った他プレイヤーとの比較で評価する。
- オーグメントは、Riot の開発者ポリシーに合わせて勝率を出さず、採用数だけを集計する。
- `reports/analysis_tables.md` は自動生成なので、手で編集しない。
- `reports/` のほかの .md は手書きで、数字は集計表とメタメモから引く。置き場所は、キューごとのフォルダに分ける。
  - 本文: `reports/*_lol_report.md`（直下。集計表と `figures/` も直下）
  - チャンプ別シート: `reports/ranked_draft/`・`reports/swift/`・`reports/mayhem/` の `cheatsheet_<チャンプ>_<キュー>_<パッチ>.md`
  - メイヘム攻略シート: `reports/mayhem/cheatsheet_mayhem_hack_*.md`
  - キューをまたぐシート（定石、ロール別、チャンプ別シートの目次、遠隔、設定）: `reports/common/cheatsheet_*.md`
  - ランク戦の1試合ごとの振り返り: `reports/rank_feedback/<YYYYMMDD_HHMM>_<チャンプ>_vs_<相手>_rank.md`（目次は `reports/rank_feedback/00_index_rank.md`）。数字は `reports/rank_feedback/rank_game_tables.md`（自動生成。手で編集しない）から引く
  - メイヘムの1試合ごとの振り返り: `reports/mayhem_feedback/<YYYYMMDD_HHMM>_<チャンプ>_mayhem.md`（目次は `reports/mayhem_feedback/00_index_mayhem.md`）。数字は `reports/mayhem_feedback/mayhem_game_tables.md`（自動生成。手で編集しない）から引く。表（決まった部分）は `mayhem_review.py --skeleton` の下書きのまま入れ、文だけを手で書く
  - 外部統計のメモ: `reports/meta_notes/meta_notes_*.md`
  - フォルダに入れても、ファイル名のキュー名は残す。エディタのタブで見分けるため。
  - md どうしのリンクは、そのファイルからの相対パスで書く（例: `swift/` のシートから定石シートへは `../common/cheatsheet_26.23.md`）。
- 外部統計（op.gg、lolalytics、arammayhem など）は、出典を付けて `reports/meta_notes/meta_notes_*.md` に残す。
  - 取れなかった項目は「見つからず」と書き、推測で埋めない。
  - 外部サイトを調べるときは、チャンピオン名とパッチだけを使う。Riot ID などの個人情報は使わない。

## 実装上の約束

- 各スクリプトは、最初に `setup_console()` を呼ぶ。stdout と stderr を UTF-8 にして、Windows のパイプ出力でも日本語が文字化けしないようにするため。
- CSV は `utf-8-sig` で書いているので、読むときも `encoding="utf-8-sig"` を指定する。
- LCU は非公式 API なので、GET だけを使う。エンドポイントの成否は `raw/lcu/_status.json` に記録される。
