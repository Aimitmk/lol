# メタメモ（ナサスのメイヘム用シート。第45波）

作成日: 2026-12-13

| 項目 | 内容 |
|---|---|
| 目的 | 12/13 の依頼「ボリベア、ジグス、レル、ナサス、オレリアンソル、ユナラ、ジグス、エズリアル、ドレイブンのメイヘムのmd fileを作成してください。他にも遠距離である程度強いチャンピオンは含めてください」への調査です。12/13 のあなたの回答で、新しく10体のメイヘム用シートを1枚ずつ作りました（読み手はあなた。ボリベア・オレリオン・ソル・ドレイヴンは前のシートのまま）。このファイルはナサスの分です（依頼の8体の1体） |
| シート | [ナサス（メイヘム用）](../mayhem/cheatsheet_nasus_mayhem_26.23.md) |
| 同じ波のほかの体 | [目次](../common/cheatsheet_champions_26.23.md)の「メイヘム用だけ」の表と「12/13 追記（第45波）」 |
| 取得 | 12/13 02:2x に arammayhem（ティアリストと10体のビルドのページ、オーグメントの84ページ）と wiki（10体のページ・変更履歴・Strategy、ARAM: Mayhem・Module:ChampionData・Module:MapChanges・V26.24）を保存。Data Dragon は 16.24.1 |
| あなたの試合 | processed（12/12 19:08 の build_dataset。595試合）と、processed に無い LCU の20試合（12/13 02:2x の fetch_lcu。メイヘム17試合）をメモリ上で足したもの。build_dataset・analyze は回していない |
| 送ったもの | 外部サイトに送ったのは、チャンピオン名・パッチ・オーグメント名だけです（Riot ID などは送っていない） |
| 取らなかったもの | op.gg と lolalytics（メイヘム用だけのため。第30・35波と同じ） |

---

## 取り方（第45波）
- 保存: 第23波の `fetch23.py`（1ページごとに 2.5秒以上あける。保存済みは飛ばす）。下の表は、このチャンプに関わる行と、共通のページの行だけ。

| 日時 | URL | 結果（HTTP・バイト） |
|---|---|---|
| 2026-12-13 02:27:07 | https://arammayhem.com/tier-list/ | 200 257,022 |
| 2026-12-13 02:27:32 | https://arammayhem.com/build/nasus/ | 200 473,934 |
| 2026-12-13 02:28:44 | https://wiki.leagueoflegends.com/en-us/Nasus | 200 754,782 |
| 2026-12-13 02:28:47 | https://wiki.leagueoflegends.com/en-us/Nasus/Patch_history | 200 325,312 |
| 2026-12-13 02:28:50 | https://wiki.leagueoflegends.com/en-us/Nasus/Strategy | 200 294,847 |
| 2026-12-13 02:29:01 | https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem?action=raw | 200 68,358 |
| 2026-12-13 02:29:04 | https://wiki.leagueoflegends.com/en-us/Module:ChampionData/data?action=raw | 200 392,292 |
| 2026-12-13 02:29:06 | https://wiki.leagueoflegends.com/en-us/Module:MapChanges/data/aram?action=raw | 200 18,232 |
| 2026-12-13 02:29:09 | https://wiki.leagueoflegends.com/en-us/V26.24 | 200 318,666 |
| 2026-12-13 02:29:44 | https://arammayhem.com/augments/armored-impact/ | 200 101,007 |
| 2026-12-13 02:29:49 | https://arammayhem.com/augments/bonk/ | 200 104,652 |
| 2026-12-13 02:30:27 | https://arammayhem.com/augments/escape-plan/ | 200 108,377 |
| 2026-12-13 02:30:36 | https://arammayhem.com/augments/final-form/ | 200 115,158 |
| 2026-12-13 02:30:49 | https://arammayhem.com/augments/goliath/ | 200 154,496 |
| 2026-12-13 02:30:52 | https://arammayhem.com/augments/goredrink/ | 200 114,065 |
| 2026-12-13 02:30:55 | https://arammayhem.com/augments/heavy-hitter/ | 200 124,920 |
| 2026-12-13 02:31:11 | https://arammayhem.com/augments/infinite-recursion/ | 200 171,242 |
| 2026-12-13 02:31:14 | https://arammayhem.com/augments/its-go-time/ | 200 104,971 |
| 2026-12-13 02:31:27 | https://arammayhem.com/augments/mad-scientist/ | 200 135,081 |
| 2026-12-13 02:31:36 | https://arammayhem.com/augments/mystic-punch/ | 200 176,625 |
| 2026-12-13 02:32:02 | https://arammayhem.com/augments/recursion/ | 200 141,877 |
| 2026-12-13 02:32:04 | https://arammayhem.com/augments/scoped-weapons/ | 200 119,398 |
| 2026-12-13 02:32:07 | https://arammayhem.com/augments/scopier-weapons/ | 200 145,224 |
| 2026-12-13 02:32:10 | https://arammayhem.com/augments/scopiest-weapons/ | 200 130,593 |
| 2026-12-13 02:32:29 | https://arammayhem.com/augments/stackosaurusrex/ | 200 113,847 |
| 2026-12-13 02:32:37 | https://arammayhem.com/augments/tank-engine/ | 200 173,187 |
| 2026-12-13 02:32:51 | https://arammayhem.com/augments/the-boom-and-the-bass/ | 200 105,518 |

- 読み取り（第44波の作業フォルダの写しを、このセッションの作業フォルダで直して使った）
  - arammayhem のティアリストとビルド: `aram_w45.py`（中身は `sites_parse.aram()`。ティアリストは見出しと173行が取れなければ止める）。
  - arammayhem のオーグメントの説明文: `aug_w45.py`（「← Back to Augments 名前 レア度 説明 Last updated」の並び。10体のページとコンボ欄に出た84個すべて）。
  - wiki: `wiki_text.py` で本文をテキストにし、エージェントが読んだ（指示書 `wiki_brief_w45.md`。WebFetch は使っていない）。
  - メイヘムの調整: `mayhem_overrides.py`。26.24 の変更: `digest_w45.py`（V26.24 のチャンプの節と ARAM: Mayhem の節）。
  - Data Dragon: 16.24.1 の DD のまとめ（`digest\dd\Nasus.md`・`_items.md`。第44波の作業フォルダで作ったもの）。
  - あなたの試合: `user_w45.py`（user_w35.py の写し）。自己テストは2つ（12/2 の processed で第34・35波の値が出ること、今の processed で集計表 13-2 のユナラ・ナサスの行が出ること）。

## 結果（第45波）

### arammayhem: ティアリスト
- 見出し: 「Updated for Patch 26.24 · Data updated: 2026-12-11」・173体（S+ 7体・S 19体・A 26体・B 17体・C 104体）。
- ナサス（Nasus）: Tier C・#78・勝率 49.86%・クラス Fighter（順位の動きの表示なし）（ティアリストの行）。

### arammayhem: ナサス（26.24・データ日 2026-12-11。スクリプトで取得）
- **見出し**: C・#78（Rank Δ 変化なし（表示なし））・勝率 49.86%・ピック率 5.19%
- **オーグメント**（ページ上の評価・順位 / 全体の評価・順位 / 出現率）
  - プリズム: 大巨人 S#5 / S#15 / 7.60%、超改造スコープ装着 A-#24 / A-#77 / 5.53%、神秘の鉄拳 S-#9 / S-#26 / 5.22%、狂気の化学者 S-#6 / S-#18 / 4.44%、最終形態 A#20 / A#64 / 4.43%、無限再帰 S+#1 / S#5 / 4.08%
  - ゴールド: ボカッ！ A-#32 / A-#83 / 15.79%、アーマーインパクト A+#14 / S-#24 / 9.85%、タンクエンジン S#5 / S#6 / 8.05%、再帰 S-#8 / S#12 / 7.46%、ブーム＆ベース S#4 / S+#4 / 7.22%、改造スコープ装着 A#22 / A#56 / 6.62%
  - シルバー: ヘビーヒッター S#3 / S-#25 / 5.55%、スタックサウルス・レックス S-#7 / A+#35 / 5.22%、スコープ装着 B+#31 / B+#104 / 4.36%、ゴアドリンク S-#6 / A+#33 / 4.32%、始まるぞ B-#38 / B#122 / 4.16%、脱出プラン S#2 / S-#22 / 4.05%
- **コンボ欄**（0件。説明は英語の原文）: 
- **スキル**（最大にする順。ピック率 / 勝率）: Q＞E＞W 37.37% / 47.22%、Q＞W＞E 25.79% / 47.22%、E＞Q＞W 13.66% / 47.25%
- **スタート**（ピック率 / 勝率）: クロース アーマー → チェイン ベスト 1.82% / 64.79%、ルビー クリスタル → シーン 6.12% / 54.35%、ロング ソード → ガーディアン ブレード 1.60% / 54.84%、ブーツ → 詰め替えポーション → シーン 0.89% / 55.57%、ロング ソード → シーン 4.82% / 53.17%
- **靴**: マーキュリー ブーツ 32.79% / 50.40%、プレート スチールキャップ 9.79% / 52.74%、スイフトネス ブーツ 2.56% / 53.74%
- **コア上位5**: 黒炎のトーチ → ライアンドリーの仮面 → リーライ クリスタル セプター（10.04% / 49.42%）、黒炎のトーチ → ライアンドリーの仮面 → シャドウフレイム（3.76% / 48.57%）、黒炎のトーチ → リーライ クリスタル セプター → ライアンドリーの仮面（2.40% / 49.36%）、心の鋼 → アイスボーン ガントレット → スピリット ビサージュ（2.38% / 45.82%）、トリニティ フォース → フローズン ハート → スピリット ビサージュ（1.61% / 49.75%）
- **完成品の上位5**: 心の鋼（40.01% / 44.97%）、スピリット ビサージュ（33.02% / 45.71%）、ライアンドリーの仮面（31.76% / 49.38%）、黒炎のトーチ（30.84% / 49.42%）、トリニティ フォース（27.60% / 46.45%）
- **ページの履歴**（Stats history のスナップショット。日付はスナップショットの日。48件のうち 11/10 以降）

| スナップショット | パッチ | Tier・順位 | 勝率 | ピック率 |
|---|---|---|---|---|
| 2026-11-10 | 26.22 | B・#69 | 50.53% | 5.91% |
| 2026-11-12 | 26.22 | C・#70 | 50.47% | 5.92% |
| 2026-11-13 | 26.22 | C・#72 | 50.46% | 5.90% |
| 2026-11-14 | 26.22 | C・#72 | 50.48% | 5.88% |
| 2026-11-15 | 26.22 | C・#70 | 50.49% | 5.86% |
| 2026-11-16 | 26.22 | C・#70 | 50.49% | 5.82% |
| 2026-11-17 | 26.22 | C・#71 | 50.46% | 5.82% |
| 2026-11-18 | 26.22 | C・#72 | 50.46% | 5.83% |
| 2026-11-19 | 26.22 | C・#71 | 50.45% | 5.83% |
| 2026-11-20 | 26.22 | C・#79 | 49.88% | 5.68% |
| 2026-11-21 | 26.23 | C・#92 | 49.27% | 4.94% |
| 2026-11-23 | 26.23 | C・#98 | 49.12% | 4.77% |
| 2026-11-24 | 26.23 | C・#100 | 49.05% | 4.70% |
| 2026-11-25 | 26.23 | C・#99 | 49.11% | 4.72% |
| 2026-11-27 | 26.23 | C・#92 | 49.27% | 4.80% |
| 2026-11-28 | 26.23 | C・#91 | 49.35% | 4.83% |
| 2026-11-29 | 26.23 | C・#90 | 49.43% | 4.85% |
| 2026-11-30 | 26.23 | C・#89 | 49.48% | 4.86% |
| 2026-12-02 | 26.23 | C・#86 | 49.54% | 4.89% |
| 2026-12-03 | 26.23 | C・#87 | 49.56% | 4.92% |
| 2026-12-05 | 26.23 | C・#88 | 49.57% | 4.93% |
| 2026-12-06 | 26.23 | C・#89 | 49.59% | 4.93% |
| 2026-12-07 | 26.23 | C・#88 | 49.62% | 4.95% |
| 2026-12-10 | 26.23 | C・#88 | 49.62% | 4.97% |
| 2026-12-11 | 26.23 | C・#78 | 49.77% | 5.19% |
| 2026-12-12 | 26.24 | C・#78 | 49.86% | 5.19% |
- スナップショットの日付は、データ日の翌日とみられます（第30波と同じ見方。推測）。

### 11/29 の値（第34波のメタメモ）との比べ

| 体 | 11/29（Tier・順位・勝率・ピック率） | 12/11 | コアの1番目（11/29 → 12/11） | コア5行が同じ | 完成品5行が同じ | 靴3行が同じ |
|---|---|---|---|---|---|---|
| ナサス | 第34波の表に無い | C・#78・49.86%・5.19% | — | — | — | — |
- 「同じ」は、名前・ピック率・勝率が小数まで同じこと。コアと完成品の表が同じなら、サイトの表が更新されていない可能性があります（第44波のケイルと同じ見方）。

### arammayhem: オーグメントの効果（ナサスのページに出た18個）
- 出どころ: 今回取ったオーグメントのページ（12/13 02:3x。ページの「Last updated」は表示のまま）。英語の説明文のまま。
- オーグメントの勝率は載せない（Riot の開発者ポリシー）。

| レア度 | 日本語名 | 英語名 | ページ上の評価・順位 / 全体の評価・順位 / 出現率 | 説明文（出どころ） |
|---|---|---|---|---|
| プリズム | 大巨人 | Goliath | S#5 / S#15 / 7.6% | Grants 35% bonus health, 15% adaptive force, and 50% increased size.（オーグメントのページ。サイトの全体 S #17・ピック率 36.57%・更新 Dec 12, 2026） |
| プリズム | 超改造スコープ装着 | Scopiest Weapons | A-#24 / A-#77 / 5.53% | Gain 250/150 bonus attack range.（オーグメントのページ。サイトの全体 A- #105・ピック率 20.04%・更新 Dec 12, 2026） |
| プリズム | 神秘の鉄拳 | Mystic Punch | S-#9 / S-#26 / 5.22% | Basic attacks on-hit reduce the cooldowns of your abilities by 1.25 seconds.（オーグメントのページ。サイトの全体 S- #28・ピック率 32.13%・更新 Dec 12, 2026） |
| プリズム | 狂気の化学者 | Mad Scientist | S-#6 / S-#18 / 4.44% | Upon acquiring this augment and each time you respawn, gain either 30% adaptive force, 20% bonus health, and 40% increased size or 70 ability haste, 40% bonus movement speed, and 40% reduced size.（オーグメントのページ。サイトの全体 S #20・ピック率 37.46%・更新 Dec 12, 2026） |
| プリズム | 最終形態 | Final Form | A#20 / A#64 / 4.43% | Casting your ultimate ability empowers you for 10 seconds, causing you to gain a shield for 50% of your maximum health, 20% omnivamp, and 30% bonus movement speed for the duration (20 second cooldown).（オーグメントのページ。サイトの全体 A #86・ピック率 21.76%・更新 Dec 12, 2026） |
| プリズム | 無限再帰 | Infinite Recursion | S+#1 / S#5 / 4.08% | Gain 60 ability haste, increased by 3 each time you score a champion takedown.（オーグメントのページ。サイトの全体 S+ #6・ピック率 35.86%・更新 Dec 12, 2026） |
| ゴールド | ボカッ！ | BONK! | A-#32 / A-#83 / 15.79% | Attacks and Abilities empowered by your chosen ability deal additional damage to the target and nearby enemies.（オーグメントのページ。サイトの全体 A- #114・ピック率 8.02%・更新 Dec 12, 2026） |
| ゴールド | アーマーインパクト | Armored Impact | A+#14 / S-#24 / 9.85% | Using an Ability causes your next Attack to deal additional damage based on your Armor.（オーグメントのページ。サイトの全体 S- #26・ピック率 18.62%・更新 Dec 12, 2026） |
| ゴールド | タンクエンジン | Tank Engine | S#5 / S#6 / 8.05% | Scoring a champion takedown generates a stack, stacking infinitely. For each stack, increase your maximum health and size by 5%. Lose 65% of stacks on death.（オーグメントのページ。サイトの全体 S #7・ピック率 34.51%・更新 Dec 12, 2026） |
| ゴールド | 再帰 | Recursion | S-#8 / S#12 / 7.46% | Grants 60 ability haste.（オーグメントのページ。サイトの全体 S #13・ピック率 53.57%・更新 Dec 12, 2026） |
| ゴールド | ブーム＆ベース | The Boom and the Bass | S#4 / S+#4 / 7.22% | After casting an Ability, your next Attack within 6 seconds is faster, deals magic damage On-Hit, and grants you Move Speed decaying over 2 seconds.（オーグメントのページ。サイトの全体 S+ #4・ピック率 46.48%・更新 Dec 12, 2026） |
| ゴールド | 改造スコープ装着 | Scopier Weapons | A#22 / A#56 / 6.62% | Gain 200/100 bonus attack range.（オーグメントのページ。サイトの全体 A+ #71・ピック率 26.76%・更新 Dec 12, 2026） |
| シルバー | ヘビーヒッター | Heavy Hitter | S#3 / S-#25 / 5.55% | Basic attacks deal bonus physical damage equal to 3.5% of your maximum health.（オーグメントのページ。サイトの全体 S- #27・ピック率 25.41%・更新 Dec 12, 2026） |
| シルバー | スタックサウルス・レックス | Stackosaurus Rex | S-#7 / A+#35 / 5.22% | When you gain permanent Stacks of an Ability, gain bonus Stacks on top!（オーグメントのページ。サイトの全体 S- #39・ピック率 6.20%・更新 Dec 12, 2026） |
| シルバー | スコープ装着 | Scoped Weapons | B+#31 / B+#104 / 4.36% | Gain 75/50 bonus attack range.（オーグメントのページ。サイトの全体 B+ #147・ピック率 19.50%・更新 Dec 12, 2026） |
| シルバー | ゴアドリンク | Goredrink | S-#6 / A+#33 / 4.32% | Gain 15% omnivamp.（オーグメントのページ。サイトの全体 S- #37・ピック率 34.05%・更新 Dec 12, 2026） |
| シルバー | 始まるぞ | It's Go Time | B-#38 / B#122 / 4.16% | Activating your chosen ability grants you Movement Speed for its duration.（オーグメントのページ。サイトの全体 B #178・ピック率 6.72%・更新 Dec 12, 2026） |
| シルバー | 脱出プラン | Escape Plan | S#2 / S-#22 / 4.05% | Upon dropping below 35% of your maximum health, gain a shield for 65% of your maximum health, 150% bonus movement speed, and reduced size (75 second cooldown). These effects all decay over 5.5 seconds.（オーグメントのページ。サイトの全体 S- #24・ピック率 31.24%・更新 Dec 12, 2026） |

### arammayhem: コンボ欄
- 0件

### メイヘムの調整（wiki。12/13 02:2x の保存）
- 出典: [ARAM: Mayhem](https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem) の「List of mode overrides」と、Module:ChampionData の aram の値（`mayhem_overrides.py`）。
- メイヘムの調整＝ARAM の調整に、メイヘムの上乗せを重ねたもの。メイヘムの表の「changed to X from Y」の Y は ARAM の値（X がメイヘムでの値）。

| チャンプ | ARAM の調整（Module の aram） | メイヘムの表（原文） | wiki の Last changed（Module。チャンプ全体の最後の変更で、ARAM の値の変更の日ではない） |
|---|---|---|---|
| ナサス（Nasus） | 与えるダメージ −10%、受けるダメージ +5% | 全般: Special modifiers * Damage dealt changed to 0% from -10%. * Damage received changed to 0% from +5%. | V26.24 |
- wiki のページの編集者の注記（原文）: 「In the table below, assume the fork date of the in-game table to be 25.17, per the latest observations」。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとみられ、今の ARAM の値と同じとは限りません（第30波と同じ）。
- 同じページの「Health relic」の行（原文の要約）: 範囲の回復は、減った体力の22%（通常は16%）。マナの回復も、減ったマナの22%（通常は16%）（第30波と同じ）。

### wiki: ARAM の調整の元のデータ（Module:MapChanges/data/aram。12/13 02:2x の保存）
```
["Nasus Q"] = [=[
    * Per-kill stacks changed to {{as|6|Siphoning Strike}}.
    * Per-large-kill stacks changed to {{as|24|Siphoning Strike}}.
    ]=],
```

### 26.24 の変更（wiki V26.24。`digest_w45.py`）
- ナサス（Nasus）: [Fury of the Sands] Fury of the Sands / Bug Fix: Fixed a bug where the aura radius did not increase when gaining size.
- ナサス（11/18 18:45）: 精神の体現 / モッシュモンスター / ドーンブリンガーの誓い / 要塞化 → 26.24 で変わったもの: 無し
- ナサス（11/18 19:09）: ステッドファスター / ステータス！ / 巨人の誓い → 26.24 で変わったもの: 巨人の誓い
- ナサス（11/22 22:29）: 超特大の雪玉！ / ミスティックガード → 26.24 で変わったもの: 無し
- ARAM: Mayhem のオーグメントの変更9個のうち、ナサスのページに出ているもの: 無し

### Data Dragon 16.24.1: スキル説明とヒント（DD のまとめ）

#### ナサス（Nasus・id Nasus・key 75）

- 称号: 砂漠の司書 / タグ: Fighter, Tank / 難易度: 6 / リソース: マナ
- P ソウルイーター（Soul Eater）: 敵の魂のエネルギーを吸い取り、自身のライフスティールが増加する。
- Q サイフォンストライク（Siphoning Strike）: CD 7.5/6.5/5.5/4.5/3.5 / 射程 255 / コスト 20 / 敵を攻撃してダメージを与える。さらに、対象にとどめを刺すと「サイフォンストライク」の威力が増していく。
- W ウィザー（Wither）: CD 15/14/13/12/11 / 射程 700 / コスト 80 / 指定した敵チャンピオンを老化させる。効果時間中、敵の移動速度と攻撃速度が徐々に減少する。
- E スピリットファイア（Spirit Fire）: CD 12 / 射程 650 / コスト 60/70/80/90/100 / 指定範囲に神秘的な炎を呼び寄せ、範囲内の敵にダメージを与えて物理防御を低下させる。
- R アヌビスの怒り（Fury of the Sands）: CD 120/100/80 / 射程 400 / コスト 100 / 巨大化して、強力な砂嵐を身にまとう。砂嵐をまとっている間は、体力と通常攻撃の射程距離が増加する。またその間は、周囲の敵にダメージを与え、「サイフォンストライク」のクールダウンが短くなり、物理防御と魔法防御が増加する。
- allytips（味方向け）:
  - 「サイフォンストライク」でミニオンにとどめを刺すとスタックが増え、ゲーム後半で大きなダメージを与えることができるようになる。
  - 「スピリットファイア」はミニオンにまとめてダメージを与え、効率よく倒すのに役立つ。ただしこのスキルを使うと、範囲内のミニオンすべてにダメージを与えてしまうため、戦線を押しすぎないように注意したい。基本的には「サイフォンストライク」でとどめを刺し、リコールしたいときには「スピリットファイア」でまとめてミニオンを倒すなど、ちょうどいいバランスを見つけよう。
  - あまり防御力が低いと、アルティメットスキル発動中でも簡単にやられてしまう。「サイフォンストライク」はスタックを溜めさえすれば攻撃力が上がるので、防御面の強化に重点を置こう。
- enemytips（敵向け）:
  - アルティメットスキルで変身したナサスはリーグ屈指の強さだ。距離をとって変身がとけるのを待つか、味方と強力して一気に倒そう。
  - 最大レベルまで強化された「ウィザー」は攻撃速度を大きく減少させるため、通常攻撃で戦うタイプのチャンピオンにとって非常にやっかいだ。迂闊にこのスキルの射程距離に入らないようにしよう。
  - ナサスとは一定の距離を保ち、遠距離攻撃で地道に削っていく戦い方が有効だ。ナサスの体力が満タンのときに、足を止めて戦わないように気を付けよう。

### Data Dragon 16.24.1: アイテムの説明（ナサスの表と、あなたの最終ビルド、ほかのプレイヤーの最終ビルドに出たもの。SR の行）
- 出典: DD のまとめ（`_items.md`。HTML を除いた説明）。値が空になっている所は、DD の説明文に数値が入っていないものです。

- **黒炎のトーチ**（Blackfire Torch・2503・2800G）: 魔力80 マナ600 スキルヘイスト20 悪意の炎 ダメージスキルが3秒間、の追加魔法ダメージを与える。 黒炎 「悪意の炎」の影響を受けた敵チャンピオン、エピックモンスター、大型モンスター1体ごとに、魔力が4%増加する。
- **ライアンドリーの仮面**（Liandry's Torment・6653・3000G）: 魔力60 体力300 苦悶 ダメージスキルが敵を燃やし、3秒間、最大体力の2%の魔法ダメージを毎秒与える。 重苦 敵チャンピオンと戦闘状態の間、与えるダメージが毎秒2%(最大6%)増加する。
- **リーライ クリスタル セプター**（Rylai's Crystal Scepter・3116・2600G）: 魔力65 体力400 ライムフロスト 攻撃スキルが、敵に1秒間30%のスロウ効果を与える。
- **シャドウフレイム**（Shadowflame・4645・3200G）: 魔力110 魔法防御貫通15 シンダーブルーム 体力が40%未満の敵に対する魔法ダメージおよび確定ダメージがクリティカルとなり、ダメージが20%増加する。
- **心の鋼**（Heartsteel・3084・3000G）: 体力900 基本体力自動回復100% 巨人の食欲 対象ごとに(0秒) 数秒間、敵チャンピオンの近くにいると、その対象に行う次の通常攻撃が70 + 最大体力の6%の追加物理ダメージを与え、自身は最大体力がそのダメージの10%増加する。 ゴライアス 最大体力1000ごとに、サイズが3%増加する(最大30%)。
- **アイスボーン ガントレット**（Iceborn Gauntlet・6662・2900G）: 体力300 物理防御 50 スキルヘイスト20 追撃 スキル使用後、次の通常攻撃が追加物理ダメージ 通常攻撃時効果を与え、2秒間、スロウ効果を与える凍てつくゾーンを発生させる。
- **スピリット ビサージュ**（Spirit Visage・3065・2700G）: 体力400 魔法防御50 スキルヘイスト10 基本体力自動回復100% 無限の胆力 自身が受けるすべての回復効果とシールド耐久値が25%増加する。
- **トリニティ フォース**（Trinity Force・3078・3333G）: 攻撃力36 攻撃速度30% 体力333 スキルヘイスト15 追撃 スキル使用後、次の通常攻撃で追加物理ダメージ 通常攻撃時効果を与える。 加速 通常攻撃で2秒間、移動速度が20増加する。
- **フローズン ハート**（Frozen Heart・3110・2500G）: 物理防御 75 マナ400 スキルヘイスト20 冬の抱擁 周囲のチャンピオンの攻撃速度を20%低下させる。
- **マーキュリー ブーツ**（Mercury's Treads・3111・1250G）: 魔法防御20 移動速度45 行動妨害耐性30%
- **プレート スチールキャップ**（Plated Steelcaps・3047・1200G）: 物理防御 25 移動速度45 プレート 通常攻撃で受けるダメージを10%軽減する。
- **スイフトネス ブーツ**（Boots of Swiftness・3009・1000G）: 移動速度55 俊足 スロウ効果が25%低下する。
- **クロース アーマー**（Cloth Armor・1029・300G）: 物理防御 15
- **チェイン ベスト**（Chain Vest・1031・800G）: 物理防御 40
- **ルビー クリスタル**（Ruby Crystal・1028・400G）: 体力150
- **シーン**（Sheen・3057・900G）: スキルヘイスト10 追撃 スキル使用後、次の通常攻撃で追加物理ダメージ 通常攻撃時効果を与える。
- **ロング ソード**（Long Sword・1036・350G）: 攻撃力10
- **ガーディアン ブレード**（Guardian's Blade・3177・950G）: 攻撃力30 体力150 スキルヘイスト15
- **ブーツ**（Boots・1001・300G）: 移動速度25
- **詰め替えポーション**（Refillable Potion・2031・150G）: 発動効果(チャージ2回) 体力を12秒間かけて100回復する。 ショップを訪れるとチャージが補充される。
- **自然の力**（Force of Nature・4401・2800G）: 体力400 魔法防御55 移動速度4% 毅然 チャンピオンから魔法ダメージを8回受けると、魔法防御が70、移動速度が6%増加する。
- **ソーンメイル**（Thornmail・3075・2450G）: 体力150 物理防御 75 棘 通常攻撃を受けると、攻撃者に魔法ダメージを与え、対象がチャンピオンだった場合は、3秒間40%の「負傷」を付与する。
- **変幻自在のジャック＝ショー**（Jak'Sho, The Protean・6665・3200G）: 体力350 物理防御 45 魔法防御45 強靭なるヴォイドの子ら チャンピオンとの戦闘を開始してから5秒後に、戦闘終了まで物理防御と魔法防御が30%増加する。
- **ヴォイドの猛火**: 見つからず（`_items.md` の SR の行に無い）
- **ネガトロン クローク**（Negatron Cloak・1057・850G）: 魔法防御45

**材料（Data Dragon 16.24.1 の item.json の `from`。コアに出た完成品）**

- 黒炎のトーチ（2,800G） ＝ ロスト チャプター ＋ 運命の灰
- ライアンドリーの仮面（3,000G） ＝ 悲愴な仮面 ＋ 運命の灰
- リーライ クリスタル セプター（2,600G） ＝ ブラスティング ワンド ＋ ジャイアント ベルト ＋ 増魔の書
- シャドウフレイム（3,200G） ＝ ヘクステック オルタネーター ＋ ムダニ デカイ ロッド
- 心の鋼（3,000G） ＝ ジャイアント ベルト ＋ クリスタル ブレーサー ＋ ジャイアント ベルト
- アイスボーン ガントレット（2,900G） ＝ シーン ＋ ルビー クリスタル ＋ チェイン ベスト
- スピリット ビサージュ（2,700G） ＝ スペクター カウル ＋ キンドルジェム
- トリニティ フォース（3,333G） ＝ シーン ＋ ファージ ＋ ハースバウンド アックス
- フローズン ハート（2,500G） ＝ ワーデン メイル ＋ グレイシャル バックラー

### wiki: ナサス（エージェントの読み取り。`research\nasus_wiki.md` をそのまま入れた）
#### wiki: ナサスのスキル（情報欄の「Last changed」は V26.24）
- **パッシブ**（Soul Eater）: 日本語名は「ソウルイーター」です（DD）。
  - ライフスティールを得ます。値は 10% / 15% / 20%（レベルで変わる）です。
  - 2か所で一致します（説明「Nasus gains 10% / 15% / 20% (based on level) life steal.」と、V26.17「Life steal reduced to 10% / 15% / 20% (based on level) from 12% / 18% / 24% (based on level).」）。
  - 変わるレベルは、HTML のツールチップの値で Lv1 が 10%、Lv7 が 15%、Lv13 が 20% です（`data-top-values="1;7;13"`）。
  - 対象は自分だけです（Targeting input: Passive、Affects: Self）。
  - 味方に使える: いいえ（「Affects: Self」）。
- **Q**（Siphoning Strike）: 日本語名は「サイフォンストライク」です（DD）。
  - コストはマナ 20 です（情報欄と、V3.02「Mana cost reduced to 20 at all ranks」の2か所）。
  - CD は 7.5/6.5/5.5/4.5/3.5 秒です（情報欄と V10.25 の2か所）。
  - CD は効果のあとに始まります（CD のツールチップ「Starts post-effect」。1か所だけ）。
  - 詠唱はありません（「CAST TIME: none」）。Windup Time は 0.167 です（1か所だけ）。
  - 10 秒以内の次の通常攻撃を強化します（1か所だけ）。この攻撃の振りは、止められません（「uncancellable windup」）。
  - 射程が 50 増えます（説明と、V12.19「Bonus attack range increased to 50 units from 25.」の2か所）。通常攻撃の射程 125 と足すと 175 です（計算）。
  - 追加の物理ダメージ: 30/50/70/90/110（+ Q のスタックの 100%）です。
    - 基本値は2か所で一致します（説明と、V26.19「Base damage reduced to 30 / 50 / 70 / 90 / 110 from 40 / 60 / 80 / 100 / 120.」）。
    - スタックの 100% は、説明の1か所だけです。
  - クリティカル: 「Siphoning Strike's flat bonus damage is affected by critical strike modifiers.」（1か所だけ）。スタックの分まで含むかは、書かれていません。
  - スタック: Q の攻撃で対象を倒すと、永続のスタックを 4 得ます。対象がチャンプ・大型ミニオン・大型モンスターなら 10 です。
    - 2か所で一致します（説明と、V26.16「Per-kill stacks increased to 4 from 3.」「Per-large-kill stacks reduced to 10 from 12.」）。
    - **ARAM では 6 と 24 です**（下の表の ARAM differences）。
    - どのミニオンが「大型」かは、ページに書かれていません（見つからず）。
    - スタックは、倒した敵のユニットのすべてで得ます。チャンプ・ミニオン・モンスター・ワード・タワー・ペットです（Notes）。
    - タワー・ワード・ペットは「大型」の一覧（チャンプ・大型ミニオン・大型モンスター）に無いので、4 の側です（説明の文からの読み方）。
    - ジャングルの植物と、タワー以外の建物（インヒビターなど）では得ません（Notes）。
    - ほかの効果で倒れたユニットでは得ません（Notes の例はティアマット）。
    - Patch history には、ガングプランクの「火薬樽」を壊すとスタックを得る記録もあります（V6.17）。
    - 上限は書かれていません。Trivia に「Siphoning Strike infinitely stacks the bonus physical damage of itself.」とあります。
  - 通常攻撃のタイマーをリセットします（説明と V1.0.0.103 の2か所）。
  - ダメージの分類: 基本値もスタックの分も、通常攻撃のダメージ（basic damage）です。スキルのダメージ（spell damage）の印も付くので、スキル用の効果も発動します（Notes）。
  - 女神の涙の「マナフロー」を発動します（Notes）。
  - スペルシールド: Notes の Counters は「Not Blocked」です。Parries は「Blocked」です。
    - 食い違い: V3.13 に「New Effect: Is blocked by spell shields.」とあります。今の Notes と逆です（両方を記録します）。
  - R 中の射程: Q の射程の増加は、R の +50 と重なります（V6.21「Bonus range now stack with the bonus range from Fury of the Sands.」）。
    - 今の値で足すと 125 + 50 + 50 = 225 です（計算。ページに合計の値はありません。V6.21 の当時の合計は 200）。
  - 対象: 自分（Targeting input: Auto、Affects: Self）。
  - 味方に使える: いいえ（「Affects: Self」）。
- **W**（Wither）: 日本語名は「ウィザー」です（DD）。
  - コストはマナ 80、CD は 15/14/13/12/11 秒です（どちらも情報欄と V1.0.0.123 の2か所）。
  - 詠唱は 0.25 秒です（1か所だけ）。
  - 射程は 700 です（中心からの距離。情報欄と、V10.7「Cast range increased to 700 units from 600.」の2か所）。
  - 敵チャンプ1体に使います。時間は 5 秒です（説明の1か所だけ）。
  - スロウ: 最初は 35% です。1 秒ごとに 3/6/9/12/15% 増えます。最大は 47/59/71/83/95% です。
    - 35% は2か所で一致します（説明と、V0.9.25.34「Slow increased to 35% from 32.」）。
    - 1 秒ごとの値も2か所です（欄と V0.9.25.34）。
    - 最大の値は欄の1か所だけです。35% に 1 秒ごとの値を 4 回足した値と一致します（計算）。
  - 攻撃速度の低下（cripple）: スロウの 75% です。最初は 26.25% です。1 秒ごとに 2.25/4.5/6.75/9/11.25% 増えます。最大は 35.25/44.25/53.25/62.25/71.25% です。
    - どれも2か所で一致します（説明か欄と、V12.19「Cripple increased to 75% of slow from 50%.」ほか）。
    - 説明の「 75% of that amount, 」「 26.25%, 」は、表示の切り替えの2つの値です（スロウに対する割合の書き方と、数の書き方）。
  - 最初にかかったとき、相手の通常攻撃の振りを止めます（Notes）。
  - 行動妨害耐性で時間が短くなると、効果の増え方が速くなります。最大の値には、短くなった時間の終わりに届きます（Notes。V1.0.0.123 にも「Slow will reach maximum value even if duration is reduced by Tenacity.」）。
  - スロウ耐性は、攻撃速度の低下には効きません。攻撃速度の低下は、スロウの元の値から計算するためです（Notes）。
  - スロウと攻撃速度の低下は、1つのデバフです。スロウを受けない状態なら、両方とも防がれます（Notes）。
  - 詠唱中に相手が対象にできなくなる・死ぬ・離れる・見えなくなると、取り消されます。CD もコストも使いません（Notes）。
  - スペルシールドで防がれます（Counters: Blocked）。
  - 対象: 敵（Targeting input: Unit、Affects: Enemies）。
  - 味方に使える: いいえ（「Nasus ages the target enemy champion」、「Affects: Enemies」）。
- **E**（Spirit Fire）: 日本語名は「スピリットファイア」です（DD）。
  - コストはマナ 60/70/80/90/100 です（情報欄と V14.11 の2か所）。
  - CD は 12 秒です（情報欄と、V1.0.0.52「Cooldown increased to 12 seconds from 11.」の2か所）。
  - 詠唱は 0.25 秒、射程は 650 です（どちらも1か所だけ。DD も 650）。
  - 範囲の半径は 400、視界の半径は 200 です（欄のツールチップ「Area of effect radius」「Sight radius」。1か所だけ）。
  - 範囲の視界を 2.5 秒得ます（1か所だけ）。
  - 0.264 秒後に、最初の魔法ダメージを与えます（1か所だけ）。
  - 最初のダメージ: 50/80/110/140/170（+ 魔力の 60%）です（説明と、V14.18「Initial base damage reduced to 50 / 80 / 110 / 140 / 170 from 55 / 95 / 135 / 175 / 215.」の2か所。60% は V1.0.0.123 にも）。
  - 炎は 5 秒残ります（説明と、V1.0.0.123「Duration reduced to 5 seconds from 6.」の2か所）。
  - 炎の間、1 秒ごとに 10/16/22/28/34（+ 魔力の 12%）の魔法ダメージを与えます（説明と V14.18 の2か所）。
  - 合計: 100/160/220/280/340（+ 魔力の 120%）です（説明の1か所だけ。最初の値と 5 回分の和と一致します。計算）。
  - 物理防御の低下: 対象の物理防御の 30/35/40/45/50% です（説明と V14.11 の2か所）。
    - 低下は 1 秒残ります（「lingering for 1 second」。1か所だけ）。
  - スペルシールドで防がれません（Counters: Not Blocked）。ダメージの分類は、範囲の持続ダメージ（AOE DOT）です。
  - 対象: 敵（Targeting input: Location、Affects: Enemies）。
  - 味方に使える: いいえ（「Affects: Enemies」）。
- **R**（Fury of the Sands）: 日本語名は「アヌビスの怒り」です（DD）。
  - コストはマナ 100 です（情報欄と、V3.02「Mana cost reduced to 100 from 150.」の2か所）。
  - CD は 120/100/80 秒です（情報欄と、V13.12「Cooldown reduced to 120 / 100 / 80 seconds from 120 at all ranks.」の2か所）。CD は発動時に始まります（ツールチップ「Starts on-cast」）。
  - 詠唱は 0.2 秒です（1か所だけ）。時間は 15 秒です（説明の1か所だけ）。
  - 増加体力: 300/450/600 です（説明と V0.9.25.34 の2か所）。
  - 物理防御と魔法防御: +40/55/70 です（説明と、V10.22「Initial resistances increased to 40 / 55 / 70 from 15 / 35 / 55.」の2か所）。
  - 大きさ: +30/35/40% です（説明と、V12.19「Bonus size increased to 30 / 35 / 40% from 30% at all ranks.」の2か所）。
  - 通常攻撃の射程: +50 です（説明と V3.02 の2か所）。
  - 周りへのダメージ: 0.5 秒ごとに、近くの敵に魔法ダメージを与えます（説明と、V12.19「Damage tick interval reduced to 0.5 seconds per tick from 1 second per tick.」の2か所）。
    - 1回の値: 対象の最大体力の 1.5/2/2.5%（+ 魔力 100 ごとに 0.5%）です（欄の1か所だけ）。
    - 合計: 対象の最大体力の 45/60/75%（+ 魔力 100 ごとに 15%）です（欄の1か所だけ。1回の値の 30 回分と一致します。計算）。
    - 上限: 「capped at 240 per second」です（1か所だけ）。何に対する上限かは、書かれていません。
  - 範囲: 半径 400 +（増えた大きさ 1% ごとに 0.8）です。
    - 2か所で一致します（欄の「400 + 0.8 per 1% bonus size」と、V12.19「Minimum radius of 400 units, which cannot be reduced below this amount. Scales with 0.8 bonus range per 1% bonus size beyond Nasus' base radius of 80 units.」）。
    - R の大きさだけで計算すると、424/428/432 です（計算）。
    - V26.24 で、大きくなっても範囲が広がらなかった不具合が直りました（「Bug Fix: Fixed a bug where the aura radius did not increase when gaining size.」）。
  - R の間、Q の CD は半分になります（説明と、V7.15「the cooldown of Siphoning Strike is reduced by 50%」の2か所）。今の値で 3.75/3.25/2.75/2.25/1.75 秒です（計算。スキルヘイストなし）。
  - 増加体力は、重傷の影響を受けません。「Nasus retains it once the duration ends」とあります（Notes）。
  - ダメージの分類は、範囲の持続ダメージ（AOE DOT）です。V9.6 に「Now triggers effects that are triggered by DoT AoE abilities.」とあります。
  - 対象: 自分（Targeting input: Auto、Affects: Self）。
  - 味方に使える: いいえ（「Affects: Self」）。
- **基本ステータス**: 体力 650（成長 +104）・マナ 326（+62）・体力自動回復 9（+0.9）・マナ自動回復 7.45（+0.5）・物理防御 34（+4.7）・魔法防御 32（+2.05）・攻撃力 67（+4）・移動速度 350・射程 125（近接）・攻撃速度 0.638（成長 +3.48%）です。
  - AS ratio は「N/A」です（基本の攻撃速度と同じ、という意味。ページの説明）。攻撃の振りは 20.14%、クリティカルダメージは 200% です。当たり判定の半径は 80 です。
  - 2か所で一致: 体力（V25.24）・体力の成長（V12.10）・マナの成長（V10.23）・体力自動回復（V8.3）・マナ自動回復（V12.22）・物理防御（V7.22）とその成長（V12.10）・魔法防御（V11.1）とその成長（V12.10）・攻撃力（V7.22）とその成長（V14.11）・移動速度（V1.0.0.152）・射程（V1.0.0.123）・半径 80（V12.19 の R の文）。
  - 食い違い: マナの基本値は、情報欄が 326、V5.22 が「Mana increased to 325.6 from 275.6.」です（両方を記録します）。
  - 1か所だけ（情報欄）: 体力自動回復の成長 0.9・マナ自動回復の成長 0.5・攻撃速度 0.638・その成長 3.48%・攻撃の振り 20.14%。
  - そのほか: クラスは Juggernaut、旧クラスは Fighter・Tank です。射程の種類は Melee、リソースはマナ、ロールは Top です。
  - 難易度: HTML の「This champion has a difficulty rating of 1.」です（テキストの変換で落ちています）。スタイルの欄（Damage 2・Toughness 3・Control 2・Mobility 1・Utility 1）は、テキストにあります。
  - 情報欄の Special statistics（参考）: ARAM のタブは「Damage Dealt -10%」「Damage Received +5%」です（与えるダメージ −10%、受けるダメージ +5%）。
    - **メイヘムの値はこれと違います**。`digest\mayhem_overrides.md` の「Damage dealt changed to 0% from -10%.」「Damage received changed to 0% from +5%.」です。シートには、メイヘムの値を使います。
    - Swiftplay と Arena のタブは空です。ほかのモード（Nexus Blitz・One For All・Ultra Rapid Fire・Ultimate Spellbook）は使いません。
- **値段**: 675 BE / 585 RP（情報欄の「Store price: 675 | 585」。どちらが BE か RP かは、HTML の分類名「675 BE champion」「585 RP champion」で確かめました。1か所だけ）
- **変更履歴**: V26.20〜V26.24 は、V26.24 の1件だけです。
  - V26.24 R: 「Bug Fix: Fixed a bug where the aura radius did not increase when gaining size.」。`digest\v2624_w45.md` と同じ文です（食い違いなし）。
  - それより前で、今のプレイに大きく関わる変更は次の3件です。
  1. V26.19 Q: 「Base damage reduced to 30 / 50 / 70 / 90 / 110 from 40 / 60 / 80 / 100 / 120.」
  2. V26.17 パッシブ: 「Life steal reduced to 10% / 15% / 20% (based on level) from 12% / 18% / 24% (based on level).」
  3. V26.16 Q: 「Per-kill stacks increased to 4 from 3.」「Per-large-kill stacks reduced to 10 from 12.」。ARAM の値は、ARAM differences の 6 と 24 です。
  - Patch history のページとチャンプのページの変更履歴は、同じ内容です（V26.24〜V0.9.25.24）。

#### wiki: モード別の違い（Map-Specific Differences）
| スキル | 違い（原文） |
|---|---|
| パッシブ | ARAM differences: 記載なし / Swiftplay differences: 記載なし |
| Q | ARAM differences: 「Per-kill stacks changed to 6.」「Per-large-kill stacks changed to 24.」 / Swiftplay differences: 記載なし（Nexus Blitz・Arena の違いはあります。使わない） |
| W | ARAM differences: 記載なし / Swiftplay differences: 記載なし |
| E | ARAM differences: 記載なし / Swiftplay differences: 記載なし |
| R | ARAM differences: 記載なし / Swiftplay differences: 記載なし |

- Q の ARAM の値は、3か所で一致します。
  - ページの ARAM differences（上の表）。
  - `dl\wiki\mapchanges_aram_raw.lua` の `["Nasus Q"]`（189〜192 行）: 「Per-kill stacks changed to {{as|6|Siphoning Strike}}.」「Per-large-kill stacks changed to {{as|24|Siphoning Strike}}.」
  - Patch history の Howling Abyss の記録: V6.12「Per-kill stacks increased to 6 from 3.」、V9.1「Per-large-kill stacks increased to 24 from 12.」
- **ARAM: Mayhem** の記載: チャンプのページと Strategy のページには、「Mayhem」の語がありません（テキストと HTML）。
  - Patch history のページは、Howling Abyss の用語説明の「Featured Game Modes」の一覧に「ARAM: Mayhem」の名前があるだけです（テキスト 699 行。HTML の7か所も、同じ一覧の中）。ナサスの調整の文ではありません。
  - メイヘムの調整は `digest\mayhem_overrides.md` にあります（上の基本ステータスの Special statistics を参照）。
- **読めた範囲**: 3つのページのテキストを、全部読みました。
  - Nasus.txt は 1〜2126 行です（版 oldid=3892649。HTML の最終編集は 2025-05-02 11:27）。
  - Nasus_Patch_history.txt は 1〜723 行です（版 oldid=4100507。最終編集は 2026-12-08 20:20）。
  - Nasus_Strategy.txt は 1〜293 行です（版 oldid=3841224。最終編集は 2024-12-16 01:04）。
  - digest\dd\Nasus.md（1〜16 行）、digest\mayhem_overrides.md（1〜21 行）、digest\v2624_w45.md（1〜43 行）も全部読みました。
  - DD の基本ステータスと info は、ローカルの `claude_works\data\static\ddragon\16.24.1\ja_JP\champion.json` の Nasus の項目だけを読みました。
  - HTML は Grep と画面への表示だけで、タブ（data-title）、Special statistics、Map-Specific Differences、値段の分類名、難易度、CD のツールチップ、パッシブのレベルの値、E の範囲のツールチップ、Q のクリティカルの文、R の上限の文、「Mayhem」の語を確かめました。
- **タブの確かめ方**: HTML の Map-Specific Differences のタブは1つ（Q）だけです。
  - 中の見出しは「ARAM differences」「Nexus Blitz differences」「Arena differences」です。
  - パッシブ・W・E・R には、このタブがありません。
  - HTML の `data-title="Swiftplay"` は、情報欄の Special statistics のタブ（中身は空）の1か所だけです。

#### wiki: Strategy（最終編集 2024-12-16。アーカイブ）
- **ページの状態**: 冒頭に、廃止のバナーがあります。
  - 原文: 「Strategy is highly subjective and may become outdated without any notice. Because of this, the League of Legends Wiki has decided to retire strategy pages and would recommend using other platforms (such as YouTube) to find guides.」「This page continues to exist for archive purposes.」
  - 最終編集は、HTML の「This page was last edited on 16 December 2024, at 01:04.」です。
  - 「Runes」の節は、テキストに中身がありません。
- **数え方**: 本文（139〜288 行）の文を、1つずつ数えました（136 文）。
  - 番号は節ごとです。Tips の「Playing As」T1〜T6（139〜143 行）、Tips の「Playing Against」V1〜V13（147〜155 行）、スキルの使い方 A1〜A20（165〜195 行）、アイテム I1〜I37（203〜247 行）、相手から見た対策 C1〜C60（252〜288 行）。
  - 286 行の「…6 stacks instead of 3 Ensure you rush…」は、句点がありません。2文（C57・C58）に分けました。
  - 153 行の「lvl 2-3,he is weaker…」は、1文（V6）のままにしました。
  - 1文の中に、今のページと食い違う点が1つでもあれば、「合わない」にしました。
  - 「合う」は、チャンプのページ（と同じページの用語説明・Patch history）の行で確かめられた文だけです。評価・相性・SR のレーンやジャングルの話・「X が良い」は、「確かめられない」にしました。
  - アイテムとスペルの文は、今あるかだけを見ました。アイテムは digest\dd\_items.md の SR の一覧、名前は names_en_ja.tsv で見ました。勧めとしては使いません。ARAM のアイテム一覧は読んでいません。
- **要約**（メイヘム（ARAM）に関わる文を先に。Strategy の数値は使いません。数字を書くときは、今のページの値です）:
  - ARAM（Howling Abyss）では Q のスタックを溜める機会が少ないので、魔力のビルドのほうが向く、という意見があります（I31。評価なので「確かめられない」）。今の ARAM では、Q のスタックが 6 と 24 に増えます（ARAM differences）。
  - 魔力を積むと、E と R のダメージが増えます。どちらも範囲のダメージなので、複数の敵に効きます（I30）。
  - W で敵を捕まえ、E と R で集団戦に関わります。強い行動妨害（スタンなど）とダッシュはありません。引き撃ちされやすいです（A2・A11・V4・C43）。
  - R は、小さな戦いの終わりまで取っておき、増える体力で敵を誘う使い方もあります（A19）。
  - W で足を遅くしてから E を当て、物理防御を下げてから Q を当てます（W → E → Q。A6・A17）。
  - W は、通常攻撃に頼る相手に強く効きます。スロウと攻撃速度の低下は、時間とともに強くなります（A7・V3・C20）。
  - W は1体にしか使えません。CD も短くありません。狙う相手（多くはキャリー）を選びます（A8）。
  - 相手の行動妨害耐性で、W の時間は短くなります。そのぶん、最大のスロウには早く届きます（A10・C28・C29）。
  - 逃げのスキルはありません（V13）。
  - Q で倒し切ってスタックを溜めることが、ダメージの元です。スタックは消えません（T1・A1・A3・C8）。
  - Q はタワーにも使えます（A5）。
  - Q のダメージにも、ライフスティールが乗ります（I8）。
  - 相手が体力を積むと、R の範囲ダメージが増えます（最大体力の割合のため。C32）。
- **合う（23文）**: T1・V3・V4・V13・A1・A2・A3・A5・A6・A7・A8・A10・A11・A17・A19・I8・I30・C8・C20・C28・C29・C32・C43。
  - T1・A1・A3・C8: Q で倒すと、永続のスタックが増えます（説明）。
  - V3・A7・C20: W の攻撃速度の低下は、最大ランクで最大 71.25% です。
  - V4・V13・A11・C43: ダッシュ・ブリンク・移動速度の増加のスキルがありません。射程の種類は Melee です。情報欄のスタイルの Mobility は 1 です。C43 の補足: R の間は、周りの敵にもダメージを与えます。
  - A2: 強い行動妨害が無い点が合います。W はスロウと攻撃速度の低下だけです。前半の「集団戦で存在感がある」は評価です。
  - A5: タワーを倒しても Q のスタックを得ます（Notes）。Q はタワーにも使えます。スプリットプッシュは SR の話です。
  - A6・A17: W のスロウ、E の物理防御の低下（対象の物理防御の割合）、Q の物理ダメージ、の順が今の仕組みと合います。
  - A8: W は敵チャンプ1体だけに使えます。後半の「most casters can shrug off the effects」は評価で、確かめられません（スロウはかかります）。
  - A10・C28・C29: 行動妨害耐性で時間が短くなり、最大の値に早く届きます（Notes）。
  - A19: R で増加体力を得ます。
  - I8: Q のダメージは通常攻撃のダメージ（basic damage）です。ページの用語説明に「Champion basic attacks, which are all basic damage, apply life steal and on-hit effects」とあります。
  - I30: E（魔力の 60%・1 秒ごとに 12%）と R（魔力 100 ごとに 0.5%）に魔力の係数があり、どちらも範囲のダメージです。
  - C32: R の範囲ダメージは、対象の最大体力の割合です。
- **使わない文（合わない。10文）**:
  - A9（181 行）「With high amounts of cooldown reduction, … (5 seconds duration, 6.6 seconds cooldown).」: % のクールダウン短縮は、今のステータスにありません（DD のアイテムの説明はスキルヘイスト）。6.6 秒は、11 秒の 40% 減の値です（計算）。5 秒は今と合います。
  - A18（193 行）「…while gaining attack damage for an even stronger Siphoning Strike.」: R で攻撃力を得る効果は、V6.21 で無くなりました（「Removed: Converting damage dealt into bonus AD.」）。今の R は、体力・物理防御・魔法防御・大きさ・射程です。前半の「集団戦の始めに使うと、範囲のダメージを与え続ける」は合います。
  - I25（229 行）ブラック クリーバー: 「cooldown reduction」は今のステータスにありません（DD のブラック クリーバーはスキルヘイスト 20）。
    - 前半の「Siphoning Strike's stack-based damage does not proc critical strike」は、今のページの「Siphoning Strike's flat bonus damage is affected by critical strike modifiers.」と食い違うように見えます。ページは、スタックの分を含むかを書いていません。どちらとも決めず、両方を記録します。
    - ブラック クリーバーは、SR の一覧にあります。
  - I26（231 行）フローズン ハート: 「cooldown reduction」は今のステータスにありません（DD のフローズン ハートはスキルヘイスト 20）。アイテムは SR の一覧にあります。
  - I27（233 行）: グレイシャル シュラウド（Glacial Shroud）が、SR のアイテム一覧にありません（対応表には、別のモード用の id 773024 だけ）。アイスボーン ガントレットとシーンはあります。
  - I35（243 行）: Righteous Glory（日本語名見つからず）が、対応表にも SR の一覧にもありません。久遠のカタリストはあります。
  - C4（254 行）: R の範囲ダメージの半径は 400 以上です。通常攻撃の射程 125（近接）より広いので、「requires him to be in melee range to utilize its AoE damage」と合いません。「単体の行動妨害は W だけ」の点は合います。
  - C6（256 行）: R は体力のほかに、物理防御・魔法防御 +40/55/70 も足します（V10.22 から、発動時に全部）。「lacks damage reduction or defensive boosts other than the extra health from his ultimate」と合いません。
  - C31（274 行）: フローズン マレットが、SR のアイテム一覧にありません（対応表には id 4014・773022 と、同じ名前のオーグメント（内部名 GoHFrozenMallet）があります）。リーライ クリスタル セプターはあります。
  - C57（286 行）「…keep a Blinding Dart ready for cannon minions, as these provide 6 stacks instead of 3」: 今の値は 4 と 10 です（ARAM は 6 と 24）。
- **確かめられない（103文）**:
  - Tips の「Playing As」（5文）: T2〜T6。
    - T2〜T4 は SR のレーンの話です。T5・T6 は評価とビルドの勧めです（DD の allytips にも同じ内容があります）。
    - 合う部分のメモ: T4 の「Q のラストヒットと E でまとめて倒すことの釣り合い」は、スタックが Q で倒したときだけ増える仕組み（説明）と合います。
  - Tips の「Playing Against」（10文）: V1・V2・V5〜V12。強さの評価と、SR のレーン・ガンクの話です。V8 のイグナイトは、スペルの勧めです（イグナイトは対応表にあります）。
  - スキルの使い方（7文）: A4・A12〜A16（SR のレーンの押し引きとマナの使い方）、A20（SR のバロンの話。メイヘムにありません）。
    - A13 の「relatively high mana cost」: 今の E は 60〜100、W は 80 です。「高い」かは決められません。
  - アイテム（31文）: I1〜I7・I9〜I24・I28・I29・I31〜I34・I36・I37。
    - 名前の出るアイテム（クロース アーマー・ヌルマジック マント・インフィニティ エッジ・トリニティ フォース・ブラッドサースター・ルインドキング ブレード・シーン・ファージ・ジール・ティアマット・ラヴァナス ハイドラ・バンシー ヴェール・リーライ クリスタル セプター・リッチ ベイン・フローズン ハート・ガーディアン エンジェル・ランデュイン オーメン・デッド マン プレート・スピリット ビサージュ）は、SR のアイテム一覧にあります。勧めとしては使いません。
    - I3 のゴースト・フラッシュは、対応表にあります（スペルの勧めとしては使いません）。
    - I31（237 行）は、ARAM（Howling Abyss）についての意見です（要約で取り上げました）。
    - 合う部分のメモ: I7（パッシブはライフスティール）、I21 の前半（ティアマットなど、ほかの効果で倒れたユニットではスタックを得ない。Notes と同じ）。
    - アイテムの効果の中身は、判定に使っていません。メモ: I13 の「active」は、DD のルインドキング ブレードの説明に見当たりません。I36 の「the empowered attack's slow」は、DD のデッド マン プレートの説明に見当たりません。I11 の「The shield」は、DD のブラッドサースターの「イコルシールド」にあたります。
  - 相手から見た対策（50文）: C1〜C3・C5・C7・C9〜C19・C21〜C27・C30・C33〜C42・C44〜C56・C58〜C60。
    - 評価・相性・SR のレーンとガンク・スプリットプッシュの話です。
    - C22（マスター・イー）: ページの用語説明では、マスター・イーの「ハイランダー」がスロウを防ぎ、攻撃速度の低下を解きます。常に効かないのかは、書かれていません。
    - C24（ソーンメイルが Q のダメージを返す）: アイテムの効果の話です。
    - C47: W の射程は 700 で、通常攻撃の射程より長いです。
    - C49〜C56・C58〜C60: ティーモとの相性の話です。ティーモのスキルの仕組みは、ナサスのページにありません。
    - 名前の出るアイテム（フローズン ハート・ソーンメイル・ラスト ウィスパー）は、SR の一覧にあります。
- **推奨アイテムの表**（文ではないので数えません。勧めとしては使いません）: 5つの表があります（Summoner's Rift、Summoner's Rift (Jungler)、Twisted Treeline、Twisted Treeline (Jungler)、Howling Abyss）。
  - **Howling Abyss の表**（ARAM のマップ）で、SR の一覧にあるもの: ロスト チャプター・体力ポーション・マーキュリー ブーツ・ルーデン エコー・トリニティ フォース・ステラックの篭手・マルモティウスの胃袋・スピリット ビサージュ・フローズン ハート・ソーンメイル・ロッド オブ エイジス（表の名前は「Rod of Ages (Quick Charge)」）・ラバドン デスキャップ・ライアンドリーの仮面・ソーサリー エリクサー。
  - Howling Abyss の表で、一覧に無いもの: Righteous Glory・Oracle's Extract（どちらも日本語名見つからず）、コラプト ポーション（対応表にはあるが、SR の一覧に無い）。ARAM のアイテム一覧は読んでいません。
  - SR の2つの表で、SR の一覧に無いもの: Warding Totem（日本語名見つからず）、グレイシャル シュラウド（別のモード用の id 773024 だけ）、ハンター マチェット（別のモード用の id 771039 だけ）、Stalker's Blade (Cinderhulk)（日本語名見つからず）。
  - Boots of Speed は、対応表では別のモード用の id 771001 の「ブーツ」です。SR の一覧の英語名は「Boots」（id 1001・ブーツ）です。
  - SR の2つの表で、一覧にあるもの: ドラン シールド・体力ポーション・シーン・マーキュリー ブーツ・フローズン ハート・トリニティ フォース・スピリット ビサージュ・デッド マン プレート・ソーンメイル・アイスボーン ガントレット・タイタン ハイドラ・ブラッドサースター・コントロール ワード・アイアン エリクサー・詰め替えポーション。
  - Twisted Treeline の2つの表は、このプロジェクトのキューで使わないマップです。
- **数**: 合う 23 / 合わない 10 / 確かめられない 103（計 136 文）。

#### wiki: DD との違い
- Q の射程: DD は 255 です。wiki の Q には射程の欄がありません。説明は「gain 50 bonus range」です（通常攻撃の射程 125 に足すと 175。計算）。
  - 255 は、175 に当たり判定の半径 80 を足した値と同じです（推測）。
- R の射程: DD は 400 です。wiki は範囲の半径「400 + 0.8 per 1% bonus size」です（R の大きさだけで 424/428/432。計算）。
- 難易度: DD は 6、wiki（HTML）は 1 です。尺度が違うようです（推測）。食い違いとは扱いません。
  - ローカルの DD 16.24.1 の champion.json（`claude_works\data\static`。読むだけ）の info は、attack 7・defense 5・magic 6・difficulty 6 です。
- 基本ステータス: DD の攻撃力の成長（attackdamageperlevel）は 0 です。wiki は +4 です（V14.11 とも一致）。
  - DD 16.24.1 では、173 体すべての攻撃力の成長が 0 です。DD 全体の癖で、ナサスだけの違いではありません。シートは wiki の +4 を使います。
  - ほかの値（体力 650・+104、マナ 326・+62、物理防御 34・+4.7、魔法防御 32・+2.05、攻撃力 67、移動速度 350、射程 125、攻撃速度 0.638・+3.48、体力自動回復 9・+0.9、マナ自動回復 7.45・+0.5）は、wiki と同じです。マナの基本値も、DD は情報欄と同じ 326 です。
- パッシブ: DD の説明に、ライフスティールの値がありません。wiki は 10% / 15% / 20%（Lv1・7・13）です。
- Q: DD の説明に、射程 +50、10 秒、クリティカルの扱い、スタックの数（4・10、ARAM は 6・24）がありません。
- 一致するもの: Q のコスト 20・CD 7.5〜3.5、W のコスト 80・CD 15〜11・射程 700、E のコスト 60〜100・CD 12・射程 650、R のコスト 100・CD 120/100/80。
  - DD の説明の効果（W の移動速度と攻撃速度の低下、E の物理防御の低下、R の体力・射程・物理防御・魔法防御の増加と Q の CD の短縮）も、wiki と合います。
  - タグ: DD は Fighter・Tank、wiki の旧クラスも Fighter・Tank です。

#### 取得できなかった項目（wiki・ナサス）
- 「大型ミニオン」に入るミニオンの種類: 見つからず（ページに定義がありません）。
- R の「capped at 240 per second」が、何に対する上限か: 見つからず（ツールチップもありません）。
- Q のクリティカルの扱いに、スタックの分を含むか: 見つからず（「flat bonus damage」とだけあります）。
- Swiftplay の違い: 5つのスキルとも見つからず（記載なし）。情報欄の Swiftplay のタブも空です。
- ARAM の違い: パッシブ・W・E・R は見つからず（記載なし）。
- ARAM: Mayhem の調整の文: 3つのページに無し（`digest\mayhem_overrides.md` にあります）。
- Strategy の「Runes」の節: テキストに中身がありません。
- 1か所だけで照合できなかった値: Q の 10 秒・Windup 0.167・スタックの 100%・クリティカルの文・CD のツールチップ、W の 5 秒・詠唱 0.25 秒・スロウの最大値、E の詠唱 0.25 秒・射程 650・範囲 400・視界 200・視界 2.5 秒・0.264 秒・合計ダメージ・1 秒残る低下、R の詠唱 0.2 秒・15 秒・1回の割合・合計の割合・240 の上限、基本ステータスの体力自動回復の成長 0.9・マナ自動回復の成長 0.5・攻撃速度 0.638・成長 3.48%・攻撃の振り 20.14%、値段、難易度。
- 食い違い（両方を記録）: Q のスペルシールド（Notes は「Not Blocked」、V3.13 は「Is blocked by spell shields.」）、マナの基本値（情報欄 326、V5.22 は 325.6）、Q のクリティカル（ページの「flat bonus damage is affected by critical strike modifiers」と、Strategy I25 の「stack-based damage does not proc critical strike」）。
- 日本語名見つからず（対応表に無い）: Warding Totem、Stalker's Blade (Cinderhulk)、Righteous Glory、Oracle's Extract。
- 担当外のため読んでいないもの: V26.24 のパッチノート本体（`wikitext\V26.24.txt`）と、ARAM のアイテム一覧。V26.20〜V26.24 の判断は、Patch history のページと `digest\v2624_w45.md` によります。

### あなたの試合: ナサス（`user_w45.py`）

- 入力
  - processed（12/12 19:08 の build_dataset。595試合）: SR は 12/12 18:21 開始の試合まで、メイヘムは 12/12 15:01 開始の試合まで。
  - processed に無い LCU の試合: 20試合（うちメイヘム 17試合。12/13 02:2x の fetch_lcu で入った試合を含む）。build_dataset.py の lcu_game_to_info() と process_game() で、メモリ上だけで同じ形に変換した（集計表には、まだ入っていない）。
  - あなたのメイヘム（リメイクを除く）: 158試合（12/13 02:00 開始の試合まで）。
- 勝率は Wilson の95%区間。10試合未満は（参考）。リメイク・Bot・練習・チュートリアルは勝率から除く。
- LCU の試合は、味方への回復・シールドと死亡時間が0、ポジションと challenges の列が空（CLAUDE.md）。ダメージ比率・被ダメ＋軽減の比率・KP は計算した値（dmg_share・tank_share・kp_calc）。
- **ほかのプレイヤーの節は、集計だけ**です（シートにも集計だけを書く。試合ごとの日時・相手の名前は書かない）。

#### ナサスを使った試合（全キュー。リメイク等も表に残す）

| 開始 | キュー | 取得元 | 勝敗 | K/D/A | ダメージ比率 | 被ダメ＋軽減の比率 | KP（計算） | デス/10分 | 試合時間 | オーグメント | 最終ビルド | 勝率から |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11/18 18:45 | メイヘム | processed | 勝ち | 2/4/40 | 8.8% | 52.1% | 60% | 1.89 | 21.2分 | 精神の体現 / モッシュモンスター / ドーンブリンガーの誓い / 要塞化 | 心の鋼 / ワーモグ アーマー / マーキュリー ブーツ / スピリット ビサージュ / 自然の力 | 入れる |
| 11/18 19:09 | メイヘム | processed | 勝ち | 0/3/16 | 1.2% | 33.1% | 28% | 1.55 | 19.4分 | ステッドファスター / ステータス！ / 巨人の誓い | 心の鋼 / ワーモグ アーマー / マーキュリー ブーツ / ルビー クリスタル / 再生の珠 | 入れる |
| 11/22 22:29 | メイヘム | processed | 負け | 1/3/4 | 14.5% | 35.7% | 56% | 3.23 | 9.3分 | 超特大の雪玉！ / ミスティックガード | 心の鋼 / ワーモグ アーマー / ヌルマジック マント | 入れる |

- 11/18 18:45: 心の鋼（最終ビルド） あり、ワーモグ アーマー あり、聖体（オーグメント） なし。味方のキル 70・相手のキル 43（チームのキルの差）
- 11/18 19:09: 心の鋼（最終ビルド） あり、ワーモグ アーマー あり、聖体（オーグメント） なし。味方のキル 57・相手のキル 41（チームのキルの差）
- 11/22 22:29: 心の鋼（最終ビルド） あり、ワーモグ アーマー あり、聖体（オーグメント） なし。味方のキル 9・相手のキル 16（チームのキルの差）

- **キュー別（勝率に入れる試合）**: メイヘム 2-1 67% [21–94]（参考）
- 11/18 18:45 の試合のダメージ比率は、あなたのメイヘム 158試合（リメイクを除く）の中で 92位。
- 11/18 19:09 の試合のダメージ比率は、あなたのメイヘム 158試合（リメイクを除く）の中で 158位。
- 11/22 22:29 の試合のダメージ比率は、あなたのメイヘム 158試合（リメイクを除く）の中で 38位。

#### メイヘムの同じ試合の同クラスとの比べ（あなたの試合）
- クラスは Data Dragon のタグの1つ目（Fighter = ファイター）。

| 開始 | あなた（ダメ比 / 被ダメ比 / デス/10分 / KDA） | 同クラスの他プレイヤー（人数・チャンプ） | 他の平均（ダメ比 / 被ダメ比 / デス/10分 / KDA） | ダメ比の差 |
|---|---|---|---|---|
| 11/18 18:45 | 8.8% / 52.1% / 1.89 / 10.50 | 1人（レネクトン） | 27.3% / 20.2% / 7.56 / 2.00 | −18.5ポイント |
| 11/18 19:09 | 1.2% / 33.1% / 1.55 / 5.33 | 0人 | — | — |
| 11/22 22:29 | 14.5% / 35.7% / 3.23 / 1.67 | 4人（ブライアー、アーゴット、トリンダメア、イラオイ） | 24.9% / 28.7% / 3.50 / 6.00 | −10.5ポイント |

- 参考（11/18 18:45）: 同じ試合の他プレイヤー全員（9人）の平均のダメージ比率 21.2%、被ダメ＋軽減の比率 16.4%。
- 参考（11/18 19:09）: 同じ試合の他プレイヤー全員（9人）の平均のダメージ比率 22.1%、被ダメ＋軽減の比率 18.5%。
- 参考（11/22 22:29）: 同じ試合の他プレイヤー全員（9人）の平均のダメージ比率 20.6%、被ダメ＋軽減の比率 18.3%。
- **試合ごとの差の平均**: −14.5ポイント（同クラスがいた 2試合 / 3試合。集計表 13-2 と同じ定義）

#### メイヘムで、あなた以外のナサス（あなたを除く両チーム。リメイクを除いた試合。集計だけ）
- （公開するメタメモでは、相手・味方にいたときのあなたのチームの勝敗と、3人未満の体の内訳・範囲・ビルド・オーグメントは載せていない。担当メモ 7章と同じ決まり。数え方は第34・35波と同じ）
- **人数と平均**: 8人。ダメージ比率の平均 **19.1%**、被ダメ＋軽減の比率の平均 31.7%（第34・35波と同じ定義）。
- 内訳: 味方 5人・相手 3人。
- ダメージ比率の範囲: 5.5%〜25.0%（中央値 20.4%）。
- そのナサスたちの K/D/A の平均: 4.8 / 9.5 / 21.6、デス/10分の平均 5.68。
- 最終ビルドに入っていた人数（8人中。多い順の上位12。消耗品・靴も数えた）: マーキュリー ブーツ 6人、フローズン ハート 5人、アイスボーン ガントレット 4人、自然の力 4人、スピリット ビサージュ 4人、ソーンメイル 3人、心の鋼 2人、トリニティ フォース 2人、変幻自在のジャック＝ショー 1人、プレート スチールキャップ 1人、ヴォイドの猛火 1人、ネガトロン クローク 1人
- うち、心の鋼 2人・ワーモグ アーマー 1人。
- オーグメントを選んでいた人数（8人中。多い順の上位12。勝率は出さない）: パワーアップ 2人、タンクエンジン 2人、レッグデー 2人、オムニソウル 1人、シーン アップグレード 1人、ファイヤーフォックス 1人、イカシアの滅亡 1人、二度あることは三度ある 1人、クリムゾン・コバルト 1人、ステータス！ 1人、ゴアドリンク 1人、プロムクイーン 1人

#### ナサスに倒されたデス（deaths の killer がナサス）
- 全キュー 24回、うちメイヘム 7回（processed の deaths.csv と、タイムラインのある LCU の試合）。キュー別: メイヘム 7回、スイフト 6回、ドラフト 6回、ランク 4回、Bot 1回

#### 所持
- 未所持（`champions_minimal` の ownership.owned = False。12/13 02:28 の取得）。この週の無料ローテにも入っていない（freeToPlay = False）

### 型ごとのほかのプレイヤーの平均（共通）（第45波。あなたのメイヘムの試合（リメイクを除く）にいた、あなた以外の全員）

- 範囲: あなたのメイヘム 158試合（10/31 20:25〜12/13 02:00 開始。processed と、processed に無い LCU の 17試合）。
- 届け方は集計表13章の分け方（analyze.py の delivery_map()。DD の値だけで決め、名前の例外は入れない）。

| 型 | 人数 | ダメージ比率の平均 | 被ダメ＋軽減の比率の平均 |
|---|---|---|---|
| 遠隔・スキル型 | 529 | 20.5% | 13.7% |
| 遠隔・通常攻撃型 | 325 | 24.3% | 13.5% |
| 近接・遠隔スキル持ち | 305 | 20.0% | 28.3% |
| 近接・遠隔スキルなし | 263 | 18.9% | 29.5% |
| 全員 | 1422 | 21.0% | 19.7% |

- チームの中の平均は、5人で分けるので 20%（定義から）。
- 回帰（`_selftest.md`）: 12/2 の版で、遠隔・通常攻撃型 252人 23.7%・全員 21.1% は第35波の引用と同じ値が出た。遠隔・スキル型は 424人 20.6% で、第35波の引用（293人 21.9%）と違う。第35波の値は、第34波 8章の35体（デッキの遠隔・スキル型）に限った数とみられる（推測）。この表は、届け方の全体で数えている。

### 所持と無料ローテ（`deck_w45.py`。10体共通の表）
| コミット | 記録の日時 | 体の数 | ジグス | シンドラ | ゼラス | リリア | フェイ | ユナラ | ヴァルス | エズリアル | ナサス | レル | 無料ローテの体の数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 9226967 | 2026-12-10 13:36 | 115 | — | — | — | — | — | — | — | 無料 | — | — | 20 |
| 26cf94d | 2026-11-30 05:38 | 116 | — | — | — | — | — | — | 無料 | — | — | — | 20 |
| d98506d | 2026-11-29 19:47 | 118 | 無料 | 無料 | — | — | 無料 | 無料 | — | — | — | — | 20 |
| a80957b | 2026-11-24 22:26 | 117 | 無料 | 無料 | — | — | 無料 | 無料 | — | — | — | — | 20 |
| 87db255 | 2026-11-21 12:14 | 117 | — | — | — | — | — | — | — | — | — | 無料 | 20 |
| f0ac2b1 | 2026-11-21 01:06 | 116 | — | — | — | — | — | — | — | — | — | 無料 | 20 |
- 「—」はその版のリストに無い（未所持で、その週の無料ローテでもない）。「無料」はその版の週の無料ローテ。
| 体 | BE | RP | 難易度（wiki。1〜3） | herotype | role | rangetype | range | changes（Last changed） |
|---|---|---|---|---|---|---|---|---|
| ジグス | 2400 | 880 | 1 | Mage | Artillery | Ranged | 550 | V26.24 |
| シンドラ | 1575 | 790 | 2 | Mage | Burst | Ranged | 550 | V26.23 |
| ゼラス | 675 | 585 | 1 | Mage | Artillery | Ranged | 525 | V26.17 |
| リリア | 2400 | 880 | 2 | Fighter | Skirmisher | Melee | 325 | V26.20 |
| フェイ | 2400 | 880 | 3 | Mage | Artillery | Ranged | 550 | V26.12 |
| ユナラ | 3150 | 975 | 2 | Marksman | Marksman | Ranged | 575 | V26.20 |
| ヴァルス | 2400 | 880 | 2 | Marksman | Marksman,Artillery | Ranged | 575 | V26.21 |
| エズリアル | 675 | 585 | 3 | Marksman | Marksman | Ranged | 550 | V26.23 |
| ナサス | 675 | 585 | 1 | Fighter | Juggernaut | Melee | 125 | V26.24 |
| レル | 2400 | 880 | 2 | Tank | Vanguard | Melee | 175 | V26.09 |

### 選択画面の扱いと第34波の点（共通の担当メモ `brief\ctx\_common_w45.md` の行）
- 選択画面の決まり（[遠隔シート](../common/cheatsheet_ranged_26.23.md) 3-1）・買う判断・ビルドの決まりは、引用だけで、変えていません。

| 体（slug） | 届け方（集計表13章） | arammayhem（データ日 12/11・26.24） | 11/29（第34波のメタメモ） | コア・完成品の表が 11/29 と同じか | デッキと値段 | 難易度（DD / wiki） | あなた（メイヘム / それ以外） | ほかのプレイヤー（あなたの試合） |
|---|---|---|---|---|---|---|---|---|
| ナサス（`nasus`） | 近接・遠隔スキルなし | C（#78・勝率 49.86%・ピック率 5.19%） | 第34波の表に無い | 比べられない（第34波の表に無い） | 未所持・今週の無料ローテでもない（12/13 02:28 の取得）。これまでのクライアントの記録（保存した所持一覧の版）で無料ローテだったのは 無し（どの版にもいない）。値段 675 BE / 585 RP（wiki） | DD 6 / wiki 1（1〜3） | 3試合 / 0試合 | 8人・19.1%（被ダメ＋軽減 31.7%） |

- **ナサス**: ナサスは **C（#78・勝率 49.86%・ピック率 5.19%）**です（arammayhem。データ日 12/11）。遠隔シート 3-1 にはありません（11/24 の時点で、所持でも無料ローテでもなかった）。今の C は、3-1 の段の決め方では「**交換を探す**」にあたります。届け方は近接・遠隔スキルなし（同じ段の中で最後の型）です。難易度は DD 6 です。

- **ナサス**: 近接なので、第34波の表（遠隔だけ）にありません。0章の「あなたの物差し」は、ダメージ比率と同クラス差だけで書きます。

### 取得できなかった項目（第45波・ナサス）
- arammayhem: 試合数・地域・ランク帯（どのページにも書かれていない）。コアと完成品の表のパッチ（ページに書かれていない。上の 11/29 との比べを参照）。靴とスタートの表のパッチ。
- オーグメントの効果のうち、上の表で「見つからず」の行。説明文が途中で切れているもの（「the required number of」など）は、サイトの表示のまま。
- wiki で読めなかった値は、上の wiki の節の「取得できなかった項目」にあります。

## 取得の不具合と直し方（第45波）
- arammayhem のティアリストを、保存せずに requests の文字列（r.text）で読むと、文字コードの読み違いで「▲」「▼」が化け、173体のうち57体しか取れず、順位もずれました（12/13 の下見）。保存したバイトを UTF-8 で読み、見出しと173行が取れなければ止めるようにしました。
- 第34・35波の作業フォルダ（11/29 の保存ページ・判定の JSON・共通の担当メモ）は、一時フォルダの掃除で消えていました。11/29 の値は、公開している第34波のシートとメタメモから引きました。
- wiki の読み取り（上の wiki の節。エージェントの読み取りのまま）には、「ARAM の値は、メイヘムでもそのまま」のような書き方があります。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとされるため、シートでは「メイヘムでも同じかは確かではない」と書きました（第35波と同じ扱い）。
- Module:ChampionData の「Last changed」は、チャンプ全体の最後の変更のパッチです（ARAM の値がいつ変わったかではない）。はじめの版のシートで、ARAM の値の横に書いて、ARAM の値の変更の日と読める形になっていたので、全部のシートで言い方を直しました（12/13 の点検の指摘）。
- あなたの試合のオーグメントの記録には、名前の無いもの（内部名 GoH_PentakillAug_Generic。Pentakill（ヘッドライナー）の強化の Q・W・E・R（HEAVY・POWER・THRASH・DOOM）と同じ内部名の並び）があります。Pentakill の強化の枠とみられます（推測）。シートでは、内部名を書かずに、そう書きました。
- ナサスのページのスタートの表に「ブーツ → 詰め替えポーション → シーン」の行があり、読み取り（`sites_parse.aram()`）が最初の「Boots」を靴の表の見出しと読み違えて、スタートの2行（ロング ソード → シーン、ブーツ → 詰め替えポーション → シーン）を靴の表に入れていました（12/13 の点検で分かった）。靴の表の見出しを「Core Builds の前の最後の Boots」に直して読み直し、シートも直しました。ほかの9体は、直す前と後で値が同じでした。
- `user_w45.py` の回帰の自己テストで、第35波のシートが引いた「遠隔・スキル型 293人 21.9%」は、届け方の全体（12/2 の版で 424人 20.6%）ではなく、第34波 8章の35体に限った数とみられると分かりました（推測）。ほかの回帰の値（14体の人数と平均、あなたのスレッシュ・スウェイン、遠隔・通常攻撃型 252人 23.7%、全員 21.1%）は一致しました。
