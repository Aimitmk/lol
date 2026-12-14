# メタメモ（リリアのメイヘム用シート。第45波）

作成日: 2026-12-13

| 項目 | 内容 |
|---|---|
| 目的 | 12/13 の依頼「ボリベア、ジグス、レル、ナサス、オレリアンソル、ユナラ、ジグス、エズリアル、ドレイブンのメイヘムのmd fileを作成してください。他にも遠距離である程度強いチャンピオンは含めてください」への調査です。12/13 のあなたの回答で、新しく10体のメイヘム用シートを1枚ずつ作りました（読み手はあなた。ボリベア・オレリオン・ソル・ドレイヴンは前のシートのまま）。このファイルはリリアの分です（ほかの遠隔（Tier B 以上でシートが無かった5体）の1体） |
| シート | [リリア（メイヘム用）](../mayhem/cheatsheet_lillia_mayhem_26.23.md) |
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
| 2026-12-13 02:27:18 | https://arammayhem.com/build/lillia/ | 200 488,398 |
| 2026-12-13 02:28:03 | https://wiki.leagueoflegends.com/en-us/Lillia | 200 681,255 |
| 2026-12-13 02:28:06 | https://wiki.leagueoflegends.com/en-us/Lillia/Patch_history | 200 412,399 |
| 2026-12-13 02:28:09 | https://wiki.leagueoflegends.com/en-us/Lillia/Strategy | 404 |
| 2026-12-13 02:29:01 | https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem?action=raw | 200 68,358 |
| 2026-12-13 02:29:04 | https://wiki.leagueoflegends.com/en-us/Module:ChampionData/data?action=raw | 200 392,292 |
| 2026-12-13 02:29:06 | https://wiki.leagueoflegends.com/en-us/Module:MapChanges/data/aram?action=raw | 200 18,232 |
| 2026-12-13 02:29:09 | https://wiki.leagueoflegends.com/en-us/V26.24 | 200 318,666 |
| 2026-12-13 02:29:38 | https://arammayhem.com/augments/adapt/ | 200 155,495 |
| 2026-12-13 02:29:47 | https://arammayhem.com/augments/bees/ | 200 96,924 |
| 2026-12-13 02:29:52 | https://arammayhem.com/augments/back-to-basics/ | 200 169,611 |
| 2026-12-13 02:30:17 | https://arammayhem.com/augments/dont-blink/ | 200 130,918 |
| 2026-12-13 02:30:33 | https://arammayhem.com/augments/eureka/ | 200 173,754 |
| 2026-12-13 02:30:47 | https://arammayhem.com/augments/giant-slayer/ | 200 159,567 |
| 2026-12-13 02:30:52 | https://arammayhem.com/augments/goredrink/ | 200 114,065 |
| 2026-12-13 02:31:08 | https://arammayhem.com/augments/infernal-conduit/ | 200 134,335 |
| 2026-12-13 02:31:11 | https://arammayhem.com/augments/infinite-recursion/ | 200 171,242 |
| 2026-12-13 02:31:22 | https://arammayhem.com/augments/leg-day/ | 200 108,462 |
| 2026-12-13 02:31:27 | https://arammayhem.com/augments/mad-scientist/ | 200 135,081 |
| 2026-12-13 02:31:44 | https://arammayhem.com/augments/phenomenal-evil/ | 200 136,650 |
| 2026-12-13 02:31:47 | https://arammayhem.com/augments/purist-caster/ | 200 142,137 |
| 2026-12-13 02:32:02 | https://arammayhem.com/augments/recursion/ | 200 141,877 |
| 2026-12-13 02:32:13 | https://arammayhem.com/augments/shrink-engine/ | 200 170,280 |
| 2026-12-13 02:32:26 | https://arammayhem.com/augments/spin-to-win/ | 200 117,006 |
| 2026-12-13 02:32:59 | https://arammayhem.com/augments/transmute-prismatic/ | 200 111,172 |
| 2026-12-13 02:33:21 | https://arammayhem.com/augments/warlock-juicebox/ | 200 104,989 |

- 読み取り（第44波の作業フォルダの写しを、このセッションの作業フォルダで直して使った）
  - arammayhem のティアリストとビルド: `aram_w45.py`（中身は `sites_parse.aram()`。ティアリストは見出しと173行が取れなければ止める）。
  - arammayhem のオーグメントの説明文: `aug_w45.py`（「← Back to Augments 名前 レア度 説明 Last updated」の並び。10体のページとコンボ欄に出た84個すべて）。
  - wiki: `wiki_text.py` で本文をテキストにし、エージェントが読んだ（指示書 `wiki_brief_w45.md`。WebFetch は使っていない）。
  - メイヘムの調整: `mayhem_overrides.py`。26.24 の変更: `digest_w45.py`（V26.24 のチャンプの節と ARAM: Mayhem の節）。
  - Data Dragon: 16.24.1 の DD のまとめ（`digest\dd\Lillia.md`・`_items.md`。第44波の作業フォルダで作ったもの）。
  - あなたの試合: `user_w45.py`（user_w35.py の写し）。自己テストは2つ（12/2 の processed で第34・35波の値が出ること、今の processed で集計表 13-2 のユナラ・ナサスの行が出ること）。

## 結果（第45波）

### arammayhem: ティアリスト
- 見出し: 「Updated for Patch 26.24 · Data updated: 2026-12-11」・173体（S+ 7体・S 19体・A 26体・B 17体・C 104体）。
- リリア（Lillia）: Tier S・#16・勝率 53.54%・クラス Fighter（順位の動きの表示なし）（ティアリストの行）。

### arammayhem: リリア（26.24・データ日 2026-12-11。スクリプトで取得）
- **見出し**: S・#16（Rank Δ 変化なし（表示なし））・勝率 53.54%・ピック率 7.72%
- **オーグメント**（ページ上の評価・順位 / 全体の評価・順位 / 出現率）
  - プリズム: 獄炎路 A+#11 / A+#27 / 17.96%、エウレカ S-#4 / S#11 / 12.52%、無限再帰 S+#1 / S#5 / 6.82%、初志貫徹 S#2 / S#7 / 6.59%、ジャイアント スレイヤー A+#8 / S-#21 / 6.58%、狂気の化学者 S-#6 / S-#14 / 3.99%
  - ゴールド: 大魔導師のジュースボックス A+#10 / S-#16 / 18.88%、縮小エンジン S-#5 / S#6 / 16.94%、ブンブン！ S#2 / S+#2 / 12.95%、再帰 S-#6 / S#9 / 12.64%、偉大なる悪 A+#12 / A+#25 / 10.61%、変質: プリズム S#3 / S+#3 / 9.55%
  - シルバー: 勝利への回転 A#11 / A#39 / 11.55%、瞬きより速く A-#18 / A-#55 / 6.16%、変力装置 S-#5 / A+#28 / 5.98%、ゴアドリンク S-#4 / A+#23 / 5.90%、レッグデー A#12 / A#41 / 5.71%、純粋なるキャスター S-#6 / A+#29 / 5.62%
- **コンボ欄**（1件。説明は英語の原文）: Infernal Conduit（S・Strong）「Passive burn stacks multiple layers of Infernal Conduit.」
- **スキル**（最大にする順。ピック率 / 勝率）: Q＞E＞W 39.13% / 58.00%、Q＞W＞E 25.11% / 57.67%、E＞Q＞W 13.84% / 57.23%
- **スタート**（ピック率 / 勝率）: ロスト チャプター 21.87% / 54.16%、増魔の書 → 運命の灰 2.17% / 55.19%、ムダニ デカイ ロッド 0.96% / 57.41%、増魔の書 → ガーディアン オーブ 1.58% / 55.49%、ヘクステック オルタネーター 0.76% / 56.22%
- **靴**: ソーサラー シューズ 19.44% / 51.42%、マーキュリー ブーツ 5.58% / 49.99%、スイフトネス ブーツ 3.71% / 53.39%
- **コア上位5**: 黒炎のトーチ → ライアンドリーの仮面 → リーライ クリスタル セプター（20.01% / 57.43%）、黒炎のトーチ → ライアンドリーの仮面 → リフトメーカー（11.59% / 62.05%）、黒炎のトーチ → ライアンドリーの仮面 → シャドウフレイム（5.51% / 58.53%）、黒炎のトーチ → ライアンドリーの仮面 → ラバドン デスキャップ（4.77% / 62.55%）、黒炎のトーチ → ライアンドリーの仮面 → コズミック ドライブ（3.54% / 57.74%）
- **完成品の上位5**: ライアンドリーの仮面（89.79% / 59.07%）、黒炎のトーチ（82.95% / 59.30%）、リーライ クリスタル セプター（43.47% / 56.44%）、リフトメーカー（41.23% / 59.23%）、ラバドン デスキャップ（29.82% / 58.72%）
- **ページの履歴**（Stats history のスナップショット。日付はスナップショットの日。48件のうち 11/10 以降）

| スナップショット | パッチ | Tier・順位 | 勝率 | ピック率 |
|---|---|---|---|---|
| 2026-11-10 | 26.22 | S・#12 | 53.80% | 8.16% |
| 2026-11-12 | 26.22 | S・#12 | 53.80% | 8.12% |
| 2026-11-13 | 26.22 | S・#12 | 53.77% | 8.10% |
| 2026-11-14 | 26.22 | S・#12 | 53.75% | 8.07% |
| 2026-11-15 | 26.22 | S・#12 | 53.72% | 8.04% |
| 2026-11-16 | 26.22 | S・#12 | 53.71% | 8.00% |
| 2026-11-17 | 26.22 | S・#12 | 53.70% | 8.00% |
| 2026-11-18 | 26.22 | S・#12 | 53.68% | 7.99% |
| 2026-11-19 | 26.22 | S・#12 | 53.67% | 7.99% |
| 2026-11-20 | 26.22 | S・#13 | 53.54% | 7.94% |
| 2026-11-21 | 26.23 | S・#14 | 53.10% | 8.10% |
| 2026-11-23 | 26.23 | S・#14 | 53.01% | 8.12% |
| 2026-11-24 | 26.23 | S・#14 | 52.96% | 8.13% |
| 2026-11-25 | 26.23 | S・#14 | 52.99% | 8.11% |
| 2026-11-27 | 26.23 | S・#14 | 53.10% | 8.04% |
| 2026-11-28 | 26.23 | S・#14 | 53.13% | 8.01% |
| 2026-11-29 | 26.23 | S・#14 | 53.15% | 7.98% |
| 2026-11-30 | 26.23 | S・#14 | 53.16% | 7.96% |
| 2026-12-02 | 26.23 | S・#14 | 53.19% | 7.94% |
| 2026-12-03 | 26.23 | S・#14 | 53.20% | 7.93% |
| 2026-12-05 | 26.23 | S・#14 | 53.20% | 7.93% |
| 2026-12-06 | 26.23 | S・#14 | 53.21% | 7.92% |
| 2026-12-07 | 26.23 | S・#14 | 53.23% | 7.91% |
| 2026-12-10 | 26.23 | S・#14 | 53.24% | 7.89% |
| 2026-12-11 | 26.23 | S・#16 | 53.56% | 7.74% |
| 2026-12-12 | 26.24 | S・#16 | 53.54% | 7.72% |
- スナップショットの日付は、データ日の翌日とみられます（第30波と同じ見方。推測）。

### 11/29 の値（第34波のメタメモ）との比べ

| 体 | 11/29（Tier・順位・勝率・ピック率） | 12/11 | コアの1番目（11/29 → 12/11） | コア5行が同じ | 完成品5行が同じ | 靴3行が同じ |
|---|---|---|---|---|---|---|
| リリア | 第34波の表に無い | S・#16・53.54%・7.72% | — | — | — | — |
- 「同じ」は、名前・ピック率・勝率が小数まで同じこと。コアと完成品の表が同じなら、サイトの表が更新されていない可能性があります（第44波のケイルと同じ見方）。

### arammayhem: オーグメントの効果（リリアのページに出た18個）
- 出どころ: 今回取ったオーグメントのページ（12/13 02:3x。ページの「Last updated」は表示のまま）。英語の説明文のまま。
- オーグメントの勝率は載せない（Riot の開発者ポリシー）。

| レア度 | 日本語名 | 英語名 | ページ上の評価・順位 / 全体の評価・順位 / 出現率 | 説明文（出どころ） |
|---|---|---|---|---|
| プリズム | 獄炎路 | Infernal Conduit | A+#11 / A+#27 / 17.96% | Your Abilities apply an infinitely stacking Burn, dealing 2 to 20 (+ 2.8% bonus AD) (+ 1.2% AP) magic damage per second for 3 seconds. All your Burn effects lower your basic Ability Cooldowns by 0.08 seconds when they damage enemy champions.（オーグメントのページ。サイトの全体 A+ #46・ピック率 21.30%・更新 Dec 12, 2026） |
| プリズム | エウレカ | Eureka | S-#4 / S#11 / 12.52% | Gain ability haste equal to 30% AP.（オーグメントのページ。サイトの全体 S #15・ピック率 45.22%・更新 Dec 12, 2026） |
| プリズム | 無限再帰 | Infinite Recursion | S+#1 / S#5 / 6.82% | Gain 60 ability haste, increased by 3 each time you score a champion takedown.（オーグメントのページ。サイトの全体 S+ #6・ピック率 35.86%・更新 Dec 12, 2026） |
| プリズム | 初志貫徹 | Back To Basics | S#2 / S#7 / 6.59% | Your champion abilities deal 35% increased damage and you gain 70 ability haste and 35% increased healing and shielding from all sources, but your ultimate ability is permanently sealed.（オーグメントのページ。サイトの全体 S #11・ピック率 31.81%・更新 Dec 12, 2026） |
| プリズム | ジャイアント スレイヤー | Giant Slayer | A+#8 / S-#21 / 6.58% | Become tiny, reducing your size by 75% and gaining 30% bonus movement speed. Additionally, deal 10;15;25;30 bonus damage against enemy champions with greater size than you.（オーグメントのページ。サイトの全体 S- #35・ピック率 28.26%・更新 Dec 12, 2026） |
| プリズム | 狂気の化学者 | Mad Scientist | S-#6 / S-#14 / 3.99% | Upon acquiring this augment and each time you respawn, gain either 30% adaptive force, 20% bonus health, and 40% increased size or 70 ability haste, 40% bonus movement speed, and 40% reduced size.（オーグメントのページ。サイトの全体 S #20・ピック率 37.46%・更新 Dec 12, 2026） |
| ゴールド | 大魔導師のジュースボックス | Warlock Juicebox | A+#10 / S-#16 / 18.88% | Gain the required number of Omnivamp.（オーグメントのページ。サイトの全体 S #22・ピック率 35.67%・更新 Dec 12, 2026） |
| ゴールド | 縮小エンジン | Shrink Engine | S-#5 / S#6 / 16.94% | Scoring a champion takedown generates a stack, stacking infinitely. For each stack, gain 10 ability haste and 2% bonus movement speed, and reduce your size by 4%. Lose 65% of stacks on death. Size reduction is capped at 80% (20 stacks).（オーグメントのページ。サイトの全体 S #9・ピック率 50.02%・更新 Dec 12, 2026） |
| ゴールド | ブンブン！ | BEES!!! | S#2 / S+#2 / 12.95% | Your abilities occasionally fling an exploding beehive at your enemies that deals damage, slows, and applies On-Hit effects.（オーグメントのページ。サイトの全体 S+ #2・ピック率 54.93%・更新 Dec 12, 2026） |
| ゴールド | 再帰 | Recursion | S-#6 / S#9 / 12.64% | Grants 60 ability haste.（オーグメントのページ。サイトの全体 S #13・ピック率 53.57%・更新 Dec 12, 2026） |
| ゴールド | 偉大なる悪 | Phenomenal Evil | A+#12 / A+#25 / 10.61% | Gain Phenomenal Evil Power. Phenomenal Evil Power: Generate a permanent stack of Phenomenal Evil each time you damage an enemy champion with ability damage. This effect cannot trigger more than once every second globally and once every 3 seconds from the same cast instance. For each stack, gain 1 ability power. If this is your second augment, start with 40 Phenomenal Evil stacks, granting you 40 ability power.（オーグメントのページ。サイトの全体 S- #40・ピック率 26.07%・更新 Dec 12, 2026） |
| ゴールド | 変質: プリズム | Transmute: Prismatic | S#3 / S+#3 / 9.55% | Gain one random Prismatic augment, excluding the other two offerings in your current assortment.（オーグメントのページ。サイトの全体 S+ #3・ピック率 57.35%・更新 Dec 12, 2026） |
| シルバー | 勝利への回転 | Spin To Win | A#11 / A#39 / 11.55% | Your spinning abilities deal 30% increased damage and benefit from 30 ability haste.（オーグメントのページ。サイトの全体 A #74・ピック率 16.13%・更新 Dec 12, 2026） |
| シルバー | 瞬きより速く | Don't Blink | A-#18 / A-#55 / 6.16% | Deal 1% increased damage per 10 movement speed you have more than the target.（オーグメントのページ。サイトの全体 A- #107・ピック率 6.57%・更新 Dec 12, 2026） |
| シルバー | 変力装置 | ADAPt | S-#5 / A+#28 / 5.98% | Convert all of your bonus attack damage into ability power at a rate of 1 ability power per 0.6 bonus attack damage. Additionally, increase your ability power by 15%.（オーグメントのページ。サイトの全体 A+ #48・ピック率 38.02%・更新 Dec 12, 2026） |
| シルバー | ゴアドリンク | Goredrink | S-#4 / A+#23 / 5.9% | Gain 15% omnivamp.（オーグメントのページ。サイトの全体 S- #37・ピック率 34.05%・更新 Dec 12, 2026） |
| シルバー | レッグデー | Leg Day | A#12 / A#41 / 5.71% | Gain 50 bonus movement speed and 40% slow resist.（オーグメントのページ。サイトの全体 A #80・ピック率 21.58%・更新 Dec 12, 2026） |
| シルバー | 純粋なるキャスター | Purist - Caster | S-#6 / A+#29 / 5.62% | Convert all of your bonus attack speed into ability haste at a rate of 0.65 ability haste per 1% bonus attack speed. Additionally, your abilities' total cooldowns are reduced by 10%.（オーグメントのページ。サイトの全体 A+ #53・ピック率 40.82%・更新 Dec 12, 2026） |

### arammayhem: コンボ欄
- Infernal Conduit（S・Strong）: 「Passive burn stacks multiple layers of Infernal Conduit.」

### メイヘムの調整（wiki。12/13 02:2x の保存）
- 出典: [ARAM: Mayhem](https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem) の「List of mode overrides」と、Module:ChampionData の aram の値（`mayhem_overrides.py`）。
- メイヘムの調整＝ARAM の調整に、メイヘムの上乗せを重ねたもの。メイヘムの表の「changed to X from Y」の Y は ARAM の値（X がメイヘムでの値）。

| チャンプ | ARAM の調整（Module の aram） | メイヘムの表（原文） | wiki の Last changed（Module。チャンプ全体の最後の変更で、ARAM の値の変更の日ではない） |
|---|---|---|---|
| リリア（Lillia） | 与えるダメージ −5%、受けるダメージ +5% | 表に無し（ARAM の調整のまま） | V26.20 |
- wiki のページの編集者の注記（原文）: 「In the table below, assume the fork date of the in-game table to be 25.17, per the latest observations」。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとみられ、今の ARAM の値と同じとは限りません（第30波と同じ）。
- 同じページの「Health relic」の行（原文の要約）: 範囲の回復は、減った体力の22%（通常は16%）。マナの回復も、減ったマナの22%（通常は16%）（第30波と同じ）。

### wiki: ARAM の調整の元のデータ（Module:MapChanges/data/aram。12/13 02:2x の保存）
```
["Lillia E"] = [=[
    * Cooldown changed to {{ap|18 to 14}} seconds.
    ]=],
```

### 26.24 の変更（wiki V26.24。`digest_w45.py`）
- リリア（Lillia）: 調整なし（Champions の節に名前が無い）
- ARAM: Mayhem のオーグメントの変更9個のうち、リリアのページに出ているもの: 無し

### Data Dragon 16.24.1: スキル説明とヒント（DD のまとめ）

#### リリア（Lillia・id Lillia・key 876）

- 称号: はにかみ屋の花 / タグ: Fighter, Mage / 難易度: 8 / リソース: マナ
- P 夢を集める大枝（Dream-Laden Bough）: スキルでチャンピオンかモンスターを攻撃すると、最大体力に応じた追加ダメージを継続的に与える。
- Q 花開く風（Blooming Blows）: CD 6/5.5/5/4.5/4 / 射程 450 / コスト 65 / 自動効果で、スキルが敵に命中するたびに増加移動速度のスタックを獲得する。発動効果で周囲の敵に魔法ダメージを与え、端にいる対象には追加確定ダメージを与える。
- W ひゃっ、あぶない！（Watch Out! Eep!）: CD 14/13/12/11/10 / 射程 500 / コスト 50 / 周囲の敵にダメージを与える。中央にいた敵には、より大きなダメージを与える。
- E コロコロの種（Swirlseed）: CD 12 / 射程 700 / コスト 70 / 落下時に当たった敵にダメージとスロウ効果を与える種を投げる。何にも当たらなかった場合は、壁か対象に当たるまで転がり続ける。
- R 夢見の子守唄（Lilting Lullaby）: CD 150/130/110 / 射程 1600 / コスト 50 / 「夢のかけら」を受けているすべての敵に眠気を付与してから眠らせる。眠った敵は、強制的に目覚めさせられた際に追加ダメージを受ける。
- allytips（味方向け）:
  - （なし）
- enemytips（敵向け）:
  - （なし）

### Data Dragon 16.24.1: アイテムの説明（リリアの表と、あなたの最終ビルド、ほかのプレイヤーの最終ビルドに出たもの。SR の行）
- 出典: DD のまとめ（`_items.md`。HTML を除いた説明）。値が空になっている所は、DD の説明文に数値が入っていないものです。

- **黒炎のトーチ**（Blackfire Torch・2503・2800G）: 魔力80 マナ600 スキルヘイスト20 悪意の炎 ダメージスキルが3秒間、の追加魔法ダメージを与える。 黒炎 「悪意の炎」の影響を受けた敵チャンピオン、エピックモンスター、大型モンスター1体ごとに、魔力が4%増加する。
- **ライアンドリーの仮面**（Liandry's Torment・6653・3000G）: 魔力60 体力300 苦悶 ダメージスキルが敵を燃やし、3秒間、最大体力の2%の魔法ダメージを毎秒与える。 重苦 敵チャンピオンと戦闘状態の間、与えるダメージが毎秒2%(最大6%)増加する。
- **リーライ クリスタル セプター**（Rylai's Crystal Scepter・3116・2600G）: 魔力65 体力400 ライムフロスト 攻撃スキルが、敵に1秒間30%のスロウ効果を与える。
- **リフトメーカー**（Riftmaker・4633・3100G）: 魔力70 体力350 スキルヘイスト15 ヴォイドの邪念 敵チャンピオンとの戦闘中、自身の与えるダメージが毎秒2%増加する(最大8%)。効果が最大になっている間はオムニヴァンプが増加する。 ヴォイドの浸食 増加体力の2%にあたる魔力を獲得する。
- **シャドウフレイム**（Shadowflame・4645・3200G）: 魔力110 魔法防御貫通15 シンダーブルーム 体力が40%未満の敵に対する魔法ダメージおよび確定ダメージがクリティカルとなり、ダメージが20%増加する。
- **ラバドン デスキャップ**（Rabadon's Deathcap・3089・3500G）: 魔力130 マジカルオーパス 合計魔力を30%増加させる。
- **コズミック ドライブ**（Cosmic Drive・4629・3000G）: 魔力70 体力350 スキルヘイスト25 移動速度4% スペルダンス チャンピオンに魔法ダメージまたは確定ダメージを与えると、4秒間移動速度が増加する。
- **ソーサラー シューズ**（Sorcerer's Shoes・3020・1100G）: 魔法防御貫通12 移動速度45
- **マーキュリー ブーツ**（Mercury's Treads・3111・1250G）: 魔法防御20 移動速度45 行動妨害耐性30%
- **スイフトネス ブーツ**（Boots of Swiftness・3009・1000G）: 移動速度55 俊足 スロウ効果が25%低下する。
- **ロスト チャプター**（Lost Chapter・3802・1200G）: 魔力40 マナ300 スキルヘイスト10 啓発 レベルアップすると最大マナの20%を3秒かけて回復する。
- **増魔の書**（Amplifying Tome・1052・400G）: 魔力20
- **運命の灰**（Fated Ashes・2508・900G）: 魔力30 発火 ダメージスキルが3秒間かけて15の追加魔法ダメージを与える。 モンスターには追加で45の魔法ダメージを与える。
- **ムダニ デカイ ロッド**（Needlessly Large Rod・1058・1200G）: 魔力65
- **ガーディアン オーブ**（Guardian's Orb・3112・950G）: 魔力50 体力150 治癒: 5秒ごとに、マナを10回復する。マナを獲得できない場合は、代わりに体力を15回復する。
- **ヘクステック オルタネーター**（Hextech Alternator・3145・1100G）: 魔力45 レヴド チャンピオンにダメージを与えると追加魔法ダメージを与える。
- **ロッド オブ エイジス**（Rod of Ages・6657・2600G）: 魔力45 体力350 マナ500 時空の超越者 このアイテムの付与ステータスは、60秒ごとに体力が10、マナが30、魔力が3ずつ増加する。この効果は10回までスタックする。最大スタックになると、チャンピオンレベルが1増加する。 久遠 チャンピオンからダメージを受けると、ダメージの10%をマナとして回復する。 スキルを発動すると消費したマナの25%分の体力を回復する。
- **ゾーニャの砂時計**（Zhonya's Hourglass・3157・3250G）: 魔力105 物理防御 50 時間停止 2.5秒間固有時停止状態になる。
- **ジャイアント ベルト**（Giant's Belt・1011・900G）: 体力350
- **ヴォイド スタッフ**（Void Staff・3135・3000G）: 魔力95 魔法防御貫通40%

**材料（Data Dragon 16.24.1 の item.json の `from`。コアに出た完成品）**

- 黒炎のトーチ（2,800G） ＝ ロスト チャプター ＋ 運命の灰
- ライアンドリーの仮面（3,000G） ＝ 悲愴な仮面 ＋ 運命の灰
- リーライ クリスタル セプター（2,600G） ＝ ブラスティング ワンド ＋ ジャイアント ベルト ＋ 増魔の書
- リフトメーカー（3,100G） ＝ 悲愴な仮面 ＋ フィンディッシュの古書
- シャドウフレイム（3,200G） ＝ ヘクステック オルタネーター ＋ ムダニ デカイ ロッド
- ラバドン デスキャップ（3,500G） ＝ ムダニ デカイ ロッド ＋ ムダニ デカイ ロッド
- コズミック ドライブ（3,000G） ＝ キンドルジェム ＋ エーテル ウィスプ ＋ フィンディッシュの古書

### wiki: リリア（エージェントの読み取り。`research\lillia_wiki.md` をそのまま入れた）
#### wiki: リリアのスキル（情報欄の「Last changed」は V26.20）
- **パッシブ**（Dream-Laden Bough・夢を集める大枝）: スキルが当たった敵に、「夢のかけら」（Dream Dust）を付けます。最大体力に応じた魔法ダメージを 3秒 かけて与え、同じ間、リリアが回復します。
  - ダメージ（2つの表示）: 「5% (+ 1.25% per 100 AP) of the target's maximum health total magic damage over 3 seconds」（3秒の合計）と、「0.83% (+ 0.2083% per 100 AP) of the target's maximum health magic damage every 0.5 seconds」（0.5秒ごと）です。
  - モンスターへの上限は、合計 70 – 180、0.5秒ごと 11.67 – 30 です（レベルで変わる）。吹き出しの値の並びは 41 個で、表示は 18 列までです（displayMaxColumn=18）。18番目が 180 と 30 です。
  - 回復（2つの表示）: 3秒の合計で、大型モンスターから 39（＋魔力の15%）、チャンピオンから 6 – 90（レベルで変わる）（＋魔力の30%）です。0.5秒ごとでは、6.5（＋魔力の2.5%）と 1 – 15（＋魔力の5%）です。
  - 2体目からの回復は、1体ごとに 15% の効果になります（原文「reduced to 15% effectiveness for each target afflicted beyond the first」）。モンスターからの回復は、1体ずつだけです。
  - チャンピオンからの回復の吹き出しの式は「6 + ((90-6)/17)*(x-1)*(0.7025+0.0175*(x-1))」で、18番目が 90 です。
  - ダメージは、持続ダメージ（persistent）と間接ダメージ（indirect）の扱いです。スキルの効果（spell effects）は発動します。
  - 持続ダメージと間接ダメージでは、眠っている敵は起きません（睡眠は解けません。用語の説明「persistent damage cannot interrupt sleep」）。
  - R をかけること自体では、夢のかけらは付きません。R で眠った敵を起こすダメージ（追加ダメージ）では付きます（原文「Lilting Lullaby's application does not apply Dream Dust, but its triggering damage does.」）。
  - 夢のかけらは、シールドや無敵でダメージが入らなくても付きます。スペルシールドで当たりが防がれたときは、付きません。
  - R を覚えていると、夢のかけらの付いた敵に印が出ます。
  - 味方に使える: いいえ（Affects: Enemies）。
- **Q**（Blooming Blows・花開く風）: コストはマナ 65、クールダウンは 6/5.5/5/4.5/4秒、詠唱は 0.25秒です。範囲は外側 485、内側 225 です。
  - 自動効果（Prance）: スキルが敵に1体でも当たると、Prance のスタックが1つ付きます。6.5秒 続き、当たるたびに時間が戻ります。最大 4 スタックです。時間が切れると、1.5秒ごとに1つずつ消えます。
  - 1スタックごとに、増加移動速度 3/4/5/6/7%（＋魔力100ごとに 3%）です。最大は 12/16/20/24/28%（＋魔力100ごとに 12%）です。
  - 発動: 周りの敵に、魔法ダメージ 35/45/55/65/75（＋魔力の35%）を与えます。
  - 範囲の外側の縁に当たった敵は、同じ量の確定ダメージも受けます（原文「Enemies hit within the outer edge of the area additionally take the same amount as bonus true damage.」）。合計は 70/90/110/130/150（＋魔力の70%）です。
  - 外側の縁は、欄の INNER RADIUS 225 より外で、EFFECT RADIUS 485 までとみられます（推測）。
  - 詠唱中も動けます。
  - 詠唱中は、狙いの補助のために、通常攻撃の射程が「to 275」「by 50」になります（2つの表示。325 から 50 短い 275）。
  - スペルシールドに止められても、Prance のスタックは付きます。
  - Module:ChampionData では、Q の名前が「Blooming Blows」と「Prance」の2つです。ページでは、Prance は Q の自動効果のスタックの名前です。
  - 味方に使える: いいえ（Affects: Self, Enemies。Self は自分の移動速度）。
- **W**（Watch Out! Eep!・ひゃっ、あぶない！）: コストはマナ 50、クールダウンは 14/13/12/11/10秒、詠唱時間は None です。
  - 詠唱時間の吹き出し: 「Dash starts immediately before a 0.25 cast time, but actual delay is 0.6 to 0.75 seconds」です。
  - 射程は「500 • 350」です。吹き出しで、500 は範囲の中心までの射程、350 はダッシュの最大距離です。
  - 範囲は外側 250、中心 65 です（吹き出し「Outer radius」「Epicenter radius」）。
  - 目標地点の 150 手前まで、0.759秒 かけてダッシュします。地形は越えません。ただし、一部の壁の縁は飛び越えられます。
  - 目標地点の周りの敵に、魔法ダメージ 80/100/120/140/160（＋魔力の35%）を与えます。
  - 中心の敵は、ダメージが 200% 増えます。240/300/360/420/480（＋魔力の105%）です。
  - ミニオンには 50% のダメージです。40/50/60/70/80（＋魔力の17.5%）、中心は 120/150/180/210/240（＋魔力の52.5%）です。
  - 打ち下ろすまで（0.767秒）は、動けません（注）。
  - グラウンド（Grounded）の間は使えません。ノックダウンで止まります。
  - スペルシールドに止められます。
  - 味方に使える: いいえ（Affects: Enemies）。
- **E**（Swirlseed・コロコロの種）: コストはマナ 70、クールダウンは 12秒、詠唱は 0.4秒です。
  - 射程は「700 • Global」です。吹き出しで、700 は投げる射程、Global は転がる弾の射程です。
  - 範囲は 150 です（吹き出し「Detonation radius, estimated」）。幅は 120 です（吹き出し「Lobbed and rolling seed missile width (lobbed seed missile does not collide by itself)」）。
  - 速さは「5000 • 1400」です。5000 は投げた弾、1400 は転がる弾の速さです。
  - 欄の「QUEUE THRESHOLD: 0.5」は、使えるようになる前に入力を受け付ける時間です（吹き出し）。
  - 目標地点に種を投げます。種は、前へずっと転がります（原文「rolls forward indefinitely」）。
  - 地面にある種が敵か地形に当たると、はじけます。扇の範囲の敵に、魔法ダメージ 60/85/110/135/160（＋魔力の50%）を与えます。
  - 当たった敵を、40% スロウ 3秒 にし、2秒 見えるようにします。
  - 投げる始点は、詠唱の始めの位置です。転がる向きは、詠唱の終わりの位置で決まります。
  - スペルシールドがあっても、種ははじけ、周りの敵に当たります。
  - 飛び道具を壊す効果に当たると、転がる種ははじけます。投げた弾が壊されたときは、はじけません。ブラウムの 不破の盾 に投げた弾が止められると、ダメージは 0 で、扇の範囲も出ません。
  - 転がっている間、地形に当たる場所が表示されます。
  - ARAM の違い: クールダウンは 18/17/16/15/14秒 です（下のモード別の違い）。
  - 味方に使える: いいえ（Affects: Enemies）。
- **R**（Lilting Lullaby・夢見の子守唄）: コストはマナ 50、クールダウンは 150/130/110秒、詠唱は 0.4秒、射程は Global です（吹き出し「or 19500」）。
  - 欄の「QUEUE THRESHOLD: 0.05」は、使えるようになる前に入力を受け付ける時間です。
  - 夢のかけらが付いた敵チャンピオン全員に、子守唄をかけます。夢のかけらの付いた敵チャンピオンがいないと、使えません。
  - 子守唄は 0.3秒後に届きます（1か所だけ）。眠気（drowsy）を 1.5秒 与え、その間 10% スロウにします。
  - 眠気の後、睡眠（sleep）になります。睡眠は 2.5/2.75/3秒 です。
  - 眠っている敵が、チャンピオン・大型モンスター・タワーから、持続ダメージでないダメージを受けると、目が覚めます。そのとき、追加の魔法ダメージ 100/150/200（＋魔力の40%）を受けます。
  - 追加ダメージは、リリアのダメージとして扱われ、リリアの魔法防御貫通が効きます。
  - 詠唱中も動けます。
  - スペルシールドの注は、「Spell shield will not prevent falling asleep nor block the wake-up damage.」と「The lullaby's drowsy application will be blocked.」です。どういう場合に眠気が防がれて、睡眠は防がれないのかは、ページからは分かりません。
  - 詠唱中や飛んでいる間に、対象指定不可になった敵や、別の空間にいる敵には当たりません。
  - R をかけること自体では、タワーに狙われません。目を覚ますダメージで狙われます。
  - 用語の説明（Patch_history のページ）: 睡眠は、ミニオン・小型と中型のモンスターのダメージと、軽減後 10 以下のダメージでは解けません。眠気の終わりに、行動妨害無効や変位無効だと、睡眠になりません。眠気の時間は行動妨害耐性で短くならず、睡眠の時間は短くなります。
  - 味方に使える: いいえ（Affects: Enemies）。
- **基本ステータス**: 体力 605（＋105/Lv）、マナ 410（＋50）、体力自動回復 2.5（＋0.55）、マナ自動回復 11.5（＋0.95）（どちらも5秒あたり）、物理防御 24（＋4.5）、攻撃力 61（＋3.1）、魔法防御 32（＋1.55）、会心ダメージ 200%、移動速度 330、通常攻撃の射程 325、攻撃速度 0.625（AS ratio は N/A＝基本と同じ、振りかぶり 14.706%、Bonus AS「+2.7%」）です。
  - 通常攻撃の射程と分類: 情報欄の Attack range は 325、Range type は Melee（近接）です。Module:ChampionData も rangetype「Melee」、range 325 で同じです。
  - Trivia にも「Lillia has the longest base attack range for a melee character in the game at 325 attack range.」とあります。
  - V12.22 で「Range type changed to melee from ranged.」です。それまでは遠隔の扱いでした。
  - 当たり判定の半径（Gameplay radius）は 65、選択の半径は 135 です。近接なので、通常攻撃の弾の速さの欄はありません。
  - 情報欄の Class は Skirmisher（旧分類 Fighter・Mage）、Adaptive type は Magic、ロールは Jungle です。
  - 情報欄の評価は、Damage 3、Toughness 1、Control 2、Mobility 2、Utility 2 です。Difficulty は「difficulty rating of 2」です（HTML の title）。
  - 値は、Module:ChampionData（`dl\wiki\championdata_raw.lua`）と一致しました。
  - 変更履歴とも一致しました（V26.19 の物理防御 24、V12.22 の体力 605・体力の成長 105、V14.22 の物理防御の成長 4.5、V12.10 の魔法防御の成長 1.55、V11.18 の体力自動回復 2.5・成長 0.55、V11.1 の魔法防御 32）。
- **値段**: 2400 BE / 880 RP（HTML のカテゴリ「2400 BE champion」「880 RP champion」で、どちらが BE かを確かめました。Module の be・rp も同じです）
- **変更履歴**:
  - V26.20〜V26.24 の変更は、V26.20 だけです。V26.21〜V26.24 の見出しはありません（`digest\v2624_w45.md` の「リリア: 調整なし」と合います）。
  - V26.20（R）「Sleep duration increased to 2.5 / 2.75 / 3 seconds from 2.5 at all ranks.」
  - それより前の大きな変更（1）V26.19（基本ステータス）「Base armor increased to 24 from 22.」、（R）「Sleep duration increased to 2.5 seconds from 2.」
  - それより前の大きな変更（2）V26.05（R）「Base damage reduced to 100 / 150 / 200 from 150 / 200 / 250.」「AP ratio reduced to 40% AP from 45% AP.」「Cooldown increased to 150 / 130 / 110 seconds from 140 / 120 / 100.」、（Q）「AP ratio increased to 35% AP from 30% AP.」
  - それより前の大きな変更（3）V25.06（E）「Cooldown reduced to 12 seconds from 14.」、（R）夢のかけらが切れかけのときに R を使うと、届くまでの時間だけ夢のかけらが延びるようになりました（「Now extends the duration of Dream Dust on the target by a period equal to the travel time if cast while expiring on the target.」）。
- **味方に使える技の数**: 0 です。パッシブ・W・E・R は Affects: Enemies、Q は Self, Enemies です。
- **照合**（ページの中の2か所。本体ページの変更履歴と Patch_history のページは同じ一覧なので、1つと数えました）:
  - 2か所で一致: パッシブの 5%（説明・V12.23 hotfix）、3秒（説明・V10.15）、魔力100ごとの 1.25%（V14.3）、モンスターへの上限 70〜180（V26.08）、チャンピオンからの回復 6〜90（V13.8）と魔力の30%（V13.8）、大型モンスターからの回復の魔力の15%（V26.05）、2体目からの 15%（V14.14）。
  - 2か所で一致: Q のコストと CD（欄・V11.14）、範囲 225/485・詠唱 0.25秒（欄・V10.15）、ダメージ（V12.23 hotfix）と係数 35%（V26.05）、スタックの 6.5秒（V11.18）・最大4・1.5秒ごと・移動速度の値と係数（V11.14）。
  - 2か所で一致: W のコスト・CD・範囲 65/250（欄・V10.15）、射程 500（欄・V10.15）、ダメージ（V12.7）と係数 35%（V11.14）、中心の +200%・ミニオンに 50%・目標地点の 150 手前へのダッシュ（説明・V10.15「rushes to 150 units in front of the target area」）。
  - 2か所で一致: E のコスト・詠唱 0.4秒・射程 700/Global・範囲 150・幅 120（欄・V10.15）、CD 12秒（欄・V25.06）、ダメージ（V14.14）と係数 50%（V25.07）、スロウ 40%（V11.14）・3秒と見える 2秒（V10.15）。
  - 2か所で一致: R のコスト・詠唱 0.4秒・Global（欄・V10.15）、CD とダメージと係数（V26.05）、睡眠 2.5/2.75/3秒（説明・V26.20）、眠気 1.5秒（V10.15）、スロウ 10%（V11.14）。
  - 2か所で一致: 通常攻撃の射程 325（情報欄・Trivia）、Range type の Melee（情報欄・V12.22）。
  - 1か所だけ: パッシブの 0.5秒ごとの値（11.67〜30・6.5・1〜15）、W のダッシュ最大 350、E の速さ 5000/1400・QUEUE THRESHOLD 0.5、R の届くまでの 0.3秒・QUEUE THRESHOLD 0.05・「or 19500」、Q の詠唱中の射程 275。
  - 食い違い1（W のダッシュの時間）: 説明は「over 0.759 seconds」、注は「over 0.6 to 0.767 seconds, but cannot move before the strike goes off at 0.767 seconds」です。どちらの数にも、0.75秒をゲームの刻みに丸めた、という吹き出しがあります（「0.75 seconds, but rounded up to the next game tick.」「0.6 to 0.75 seconds, but rounded to the next game tick」）。V10.15 の記載は「over 0.75 seconds」です。
  - 食い違い2（R とスペルシールド）: 注は「Spell shield will not prevent falling asleep」で、その下に「The lullaby's drowsy application will be blocked.」とあります。上の R の項目に、両方を写しました。

#### wiki: モード別の違い（Map-Specific Differences）
| スキル | 違い（原文） |
|---|---|
| パッシブ | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena differences だけある。使わない） |
| Q | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena differences だけある。使わない） |
| W | ARAM differences: 記載なし / Swiftplay differences: 記載なし |
| E | ARAM differences: 「Cooldown changed to 18 / 17 / 16 / 15 / 14 seconds.」 / Swiftplay differences: 記載なし |
| R | ARAM differences: 記載なし / Swiftplay differences: 記載なし |
| 全体（情報欄の Special statistics） | ARAM のタブ: 「Damage Dealt」「-5%」、「Damage Received」「+5%」 / Swiftplay のタブ: 空（値なし） |

- E の ARAM の違い: クールダウンが 18/17/16/15/14秒 になります。通常（SR）の 12秒 より長く、ランク1で +6秒、ランク5で +2秒 です。メイヘムでも、この ARAM の値のままです（`digest\mayhem_overrides.md` でメイヘムの表に無し）。
- この違いがどのモードのものかは、HTML で確かめました。E の Map-Specific Differences の見出しは、アイコン「Aram」と文字「ARAM」の「ARAM differences」で、編集リンクは `Module:MapChanges/data/aram` です。
- ARAM の調整の元のデータ（`dl\wiki\mapchanges_aram_raw.lua`）の `["Lillia E"]` は、「* Cooldown changed to {{ap|18 to 14}} seconds.」です。ページでは「18 / 17 / 16 / 15 / 14」と表示されています。中身は同じです。
- ほかの編集リンクは2つで、どちらも `Module:MapChanges/data/ar`（Arena。パッシブと Q）です。Swiftplay（`data/swift`）のリンクはありません。
- 全体の補正（ARAM のタブ）: 与えるダメージ −5%、受けるダメージ +5% です。テキストの変換ではタブ名が落ちていたので、HTML の data-title で確かめました。
- この値は、Module:ChampionData の aram（dmg_dealt 0.95、dmg_taken 1.05）と、`digest\mayhem_overrides.md`（与えるダメージ −5%、受けるダメージ +5%。メイヘムの表に無し）と一致しました。
- ほかのタブ（Arena は空。Nexus Blitz・One For All・Ultra Rapid Fire・Ultimate Spellbook には値あり）は、使わないので省略します。
- **ARAM: Mayhem** の記載: 読めた範囲に無し。2つのページの HTML に「Mayhem」「KIWI」の語は0件です。「ARAM」の語は、情報欄のタブ名、E の ARAM differences、用語の説明（ARAM のルール）にだけあります。
- **読めた範囲**:
  - `wikitext\Lillia.txt`: 1〜970行と 1450〜1901行を読みました。情報欄は 1〜204行、スキルは 206〜656行、スキンは 657〜961行、ページ内の変更履歴は 962〜1456行、Trivia は 1457〜1469行、用語集は 1470〜1901行です。
  - ページ内の変更履歴（962〜1456行）は、Patch_history のページ（11〜505行）と、空行を除いた 245行が同じでした（スクリプトで比べました）。そのため、971〜1449行は Patch_history のページで読みました。
  - `wikitext\Lillia_Patch_history.txt`: 1〜793行（全部）。変更履歴は 13〜504行、用語集は 506〜793行です。
  - Strategy: ページなし（`wikitext\Lillia_Strategy.txt` と `dl\wiki\Lillia_Strategy.html` はありません）。
  - HTML（`dl\wiki\Lillia.html`・`Lillia_Patch_history.html`）は、Grep とスクリプトで次を確かめました。情報欄のタブ名（data-title）、値段のカテゴリ、Difficulty の title、Map-Specific Differences の編集リンクと E の ARAM の見出し、スキルの欄の吹き出し（W・E・R の値の意味）、レベルの値の並びと式、ゲームの刻みの吹き出し。
  - 版: 本体 oldid=3993738、Patch_history oldid=4078190（各ページの「Retrieved from」）。

#### wiki: Strategy（ページなし）
- Strategy のページは無い（12/13 の取得で 404）

#### wiki: DD との違い
- Q の射程: DD は 450 です。wiki は、範囲の外側 485、内側 225 です。シートは wiki の値を使います。
- R の射程: DD は 1600 です。wiki は Global（吹き出し「or 19500」）です。シートは wiki の値を使います。
- E の射程: DD は 700 です。wiki の投げる射程 700 と同じです。wiki には、転がる弾の Global もあります。
- E のクールダウン: DD は 12 です。wiki の通常の値と同じです。ARAM（メイヘム）では 18/17/16/15/14 です（DD には、モード別の値はありません）。
- パッシブの説明: DD は「最大体力に応じた追加ダメージを継続的に与える」だけで、回復がありません。wiki は、同じ時間だけリリアが回復します（チャンピオンから 6〜90（＋魔力の30%））。
- DD のヒント: allytips と enemytips は、どちらもありません。
- 難易度: DD は 8 です。wiki は「difficulty rating of 2」です。尺度が違うとみられます（推測）。
- 分類: DD のタグ「Fighter, Mage」は、wiki の旧分類（Legacy class）と同じです。wiki の今のクラスは Skirmisher です。
- 一致したもの: Q の CD 6/5.5/5/4.5/4・コスト 65、W の CD 14/13/12/11/10・射程 500・コスト 50、E の CD 12・射程 700・コスト 70、R の CD 150/130/110・コスト 50。
- 一致したもの（説明）: Q（スキルが当たると移動速度のスタック、外側に追加の確定ダメージ）、W（中央の敵により大きなダメージ）、E（当たらなければ壁か対象に当たるまで転がる）、R（夢のかけらの付いた敵に眠気から睡眠、起こされると追加ダメージ）。

#### 取得できなかった項目（wiki・リリア）
- パッシブ・Q・W・R の ARAM の違い: 見つからず（ARAM の違いは E だけ）。
- スキルごとの Swiftplay の違い: 見つからず（記載なし）。情報欄の Swiftplay のタブも空です。
- ARAM: Mayhem の記載: 見つからず。
- V26.21〜V26.24 の変更: 見つからず。この範囲の見出しは V26.20 だけです。
- Strategy: 見つからず（ページなし。12/13 の取得で 404）。
- ミニオンへのダメージの増減: W の 50% だけで、ほかのスキルは見つからず。
- E の種が転がる時間・距離の上限: 見つからず（「indefinitely」とだけ）。
- E の範囲 150 の正確な値: 見つからず（吹き出しが「estimated」）。
- R とスペルシールド: 眠気が防がれて睡眠は防がれない場合があるのか、見つからず（注の2文だけ）。
- パッシブの値の並びが 41 個ある理由: 見つからず。

### あなたの試合: リリア（`user_w45.py`）

- 入力
  - processed（12/12 19:08 の build_dataset。595試合）: SR は 12/12 18:21 開始の試合まで、メイヘムは 12/12 15:01 開始の試合まで。
  - processed に無い LCU の試合: 20試合（うちメイヘム 17試合。12/13 02:2x の fetch_lcu で入った試合を含む）。build_dataset.py の lcu_game_to_info() と process_game() で、メモリ上だけで同じ形に変換した（集計表には、まだ入っていない）。
  - あなたのメイヘム（リメイクを除く）: 158試合（12/13 02:00 開始の試合まで）。
- 勝率は Wilson の95%区間。10試合未満は（参考）。リメイク・Bot・練習・チュートリアルは勝率から除く。
- LCU の試合は、味方への回復・シールドと死亡時間が0、ポジションと challenges の列が空（CLAUDE.md）。ダメージ比率・被ダメ＋軽減の比率・KP は計算した値（dmg_share・tank_share・kp_calc）。
- **ほかのプレイヤーの節は、集計だけ**です（シートにも集計だけを書く。試合ごとの日時・相手の名前は書かない）。

#### リリアを使った試合（全キュー。リメイク等も表に残す）
- 0試合（全キュー）

#### メイヘムの同じ試合の同クラスとの比べ（あなたの試合）
- メイヘムで使った試合なし

#### メイヘムで、あなた以外のリリア（あなたを除く両チーム。リメイクを除いた試合。集計だけ）
- （公開するメタメモでは、相手・味方にいたときのあなたのチームの勝敗と、3人未満の体の内訳・範囲・ビルド・オーグメントは載せていない。担当メモ 7章と同じ決まり。数え方は第34・35波と同じ）
- **人数と平均**: 16人。ダメージ比率の平均 **23.4%**、被ダメ＋軽減の比率の平均 20.1%（第34・35波と同じ定義）。
- 内訳: 味方 6人・相手 10人。
- ダメージ比率の範囲: 9.3%〜35.5%（中央値 25.0%）。
- そのリリアたちの K/D/A の平均: 10.2 / 9.1 / 21.3、デス/10分の平均 4.92。
- 最終ビルドに入っていた人数（16人中。多い順の上位12。消耗品・靴も数えた）: ライアンドリーの仮面 16人、リフトメーカー 13人、黒炎のトーチ 12人、ソーサラー シューズ 9人、リーライ クリスタル セプター 5人、コズミック ドライブ 5人、ラバドン デスキャップ 5人、マーキュリー ブーツ 4人、ロッド オブ エイジス 3人、ゾーニャの砂時計 3人、ジャイアント ベルト 2人、ヴォイド スタッフ 2人
- うち、心の鋼 0人・ワーモグ アーマー 0人。
- オーグメントを選んでいた人数（16人中。多い順の上位12。勝率は出さない）: 偉大なる悪 3人、ジュエル ガントレット 3人、勝利への回転 3人、再帰 3人、エウレカ 3人、究極の目覚め 2人、一発屋 2人、瞬きより速く 2人、魔帝 2人、超エキサイティン！ 2人、ファイヤーフォックス 2人、オーシャンソウル 2人

#### リリアに倒されたデス（deaths の killer がリリア）
- 全キュー 23回、うちメイヘム 16回（processed の deaths.csv と、タイムラインのある LCU の試合）。キュー別: メイヘム 16回、スイフト 7回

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
| リリア（`lillia`） | 遠隔・スキル型 | S（#16・勝率 53.54%・ピック率 7.72%） | 第34波の表に無い | 比べられない（第34波の表に無い） | 未所持・今週の無料ローテでもない（12/13 02:28 の取得）。これまでのクライアントの記録（保存した所持一覧の版）で無料ローテだったのは 無し（どの版にもいない）。値段 2400 BE / 880 RP（wiki） | DD 8 / wiki 2（1〜3） | 0試合 / 0試合 | 16人・23.4%（被ダメ＋軽減 20.1%） |

- **リリア**: リリアは **S（#16・勝率 53.54%・ピック率 7.72%）**です（arammayhem。データ日 12/11）。遠隔シート 3-1 にはありません。DD の難易度が 8 なので、第34波 8-4 の決まりで「**好みに合わない**」にあたり、扱いは「交換（好みに合わない）」です（12/13 のあなたの回答）。Tier の決まりだけなら、今の S は「取る」にあたります。届け方は、集計表13章の分け方（通常攻撃の射程 300 以上が遠隔）で遠隔・スキル型ですが、DD の通常攻撃の射程は 325 で、wiki の Module:ChampionData の rangetype は Melee（近接）です。

- **リリア**: 第34波の表にありません（11/29 の時点でデッキにいなかった）。点は数えていません（このシートでも数え直さない）。

### 取得できなかった項目（第45波・リリア）
- arammayhem: 試合数・地域・ランク帯（どのページにも書かれていない）。コアと完成品の表のパッチ（ページに書かれていない。上の 11/29 との比べを参照）。靴とスタートの表のパッチ。
- オーグメントの効果のうち、上の表で「見つからず」の行。説明文が途中で切れているもの（「the required number of」など）は、サイトの表示のまま。
- wiki で読めなかった値は、上の wiki の節の「取得できなかった項目」にあります。

## 取得の不具合と直し方（第45波）
- arammayhem のティアリストを、保存せずに requests の文字列（r.text）で読むと、文字コードの読み違いで「▲」「▼」が化け、173体のうち57体しか取れず、順位もずれました（12/13 の下見）。保存したバイトを UTF-8 で読み、見出しと173行が取れなければ止めるようにしました。
- 第34・35波の作業フォルダ（11/29 の保存ページ・判定の JSON・共通の担当メモ）は、一時フォルダの掃除で消えていました。11/29 の値は、公開している第34波のシートとメタメモから引きました。
- wiki の読み取り（上の wiki の節。エージェントの読み取りのまま）には、「ARAM の値は、メイヘムでもそのまま」のような書き方があります。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとされるため、シートでは「メイヘムでも同じかは確かではない」と書きました（第35波と同じ扱い）。
- Module:ChampionData の「Last changed」は、チャンプ全体の最後の変更のパッチです（ARAM の値がいつ変わったかではない）。はじめの版のシートで、ARAM の値の横に書いて、ARAM の値の変更の日と読める形になっていたので、全部のシートで言い方を直しました（12/13 の点検の指摘）。
- あなたの試合のオーグメントの記録には、名前の無いもの（内部名 GoH_PentakillAug_Generic。Pentakill（ヘッドライナー）の強化の Q・W・E・R（HEAVY・POWER・THRASH・DOOM）と同じ内部名の並び）があります。Pentakill の強化の枠とみられます（推測）。シートでは、内部名を書かずに、そう書きました。
- `user_w45.py` の回帰の自己テストで、第35波のシートが引いた「遠隔・スキル型 293人 21.9%」は、届け方の全体（12/2 の版で 424人 20.6%）ではなく、第34波 8章の35体に限った数とみられると分かりました（推測）。ほかの回帰の値（14体の人数と平均、あなたのスレッシュ・スウェイン、遠隔・通常攻撃型 252人 23.7%、全員 21.1%）は一致しました。
