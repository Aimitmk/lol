# メタメモ（シンドラのメイヘム用シート。第45波）

作成日: 2026-12-13

| 項目 | 内容 |
|---|---|
| 目的 | 12/13 の依頼「ボリベア、ジグス、レル、ナサス、オレリアンソル、ユナラ、ジグス、エズリアル、ドレイブンのメイヘムのmd fileを作成してください。他にも遠距離である程度強いチャンピオンは含めてください」への調査です。12/13 のあなたの回答で、新しく10体のメイヘム用シートを1枚ずつ作りました（読み手はあなた。ボリベア・オレリオン・ソル・ドレイヴンは前のシートのまま）。このファイルはシンドラの分です（ほかの遠隔（Tier B 以上でシートが無かった5体）の1体） |
| シート | [シンドラ（メイヘム用）](../mayhem/cheatsheet_syndra_mayhem_26.23.md) |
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
| 2026-12-13 02:27:12 | https://arammayhem.com/build/syndra/ | 200 491,398 |
| 2026-12-13 02:27:46 | https://wiki.leagueoflegends.com/en-us/Syndra | 200 925,073 |
| 2026-12-13 02:27:49 | https://wiki.leagueoflegends.com/en-us/Syndra/Patch_history | 200 458,549 |
| 2026-12-13 02:27:52 | https://wiki.leagueoflegends.com/en-us/Syndra/Strategy | 200 208,302 |
| 2026-12-13 02:29:01 | https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem?action=raw | 200 68,358 |
| 2026-12-13 02:29:04 | https://wiki.leagueoflegends.com/en-us/Module:ChampionData/data?action=raw | 200 392,292 |
| 2026-12-13 02:29:06 | https://wiki.leagueoflegends.com/en-us/Module:MapChanges/data/aram?action=raw | 200 18,232 |
| 2026-12-13 02:29:09 | https://wiki.leagueoflegends.com/en-us/V26.24 | 200 318,666 |
| 2026-12-13 02:29:38 | https://arammayhem.com/augments/adapt/ | 200 155,495 |
| 2026-12-13 02:29:41 | https://arammayhem.com/augments/archmage/ | 200 106,701 |
| 2026-12-13 02:29:47 | https://arammayhem.com/augments/bees/ | 200 96,924 |
| 2026-12-13 02:29:55 | https://arammayhem.com/augments/blue-barrier/ | 200 98,318 |
| 2026-12-13 02:30:11 | https://arammayhem.com/augments/cruelty/ | 200 134,697 |
| 2026-12-13 02:30:33 | https://arammayhem.com/augments/eureka/ | 200 173,754 |
| 2026-12-13 02:31:00 | https://arammayhem.com/augments/homeguard/ | 200 117,081 |
| 2026-12-13 02:31:11 | https://arammayhem.com/augments/infinite-recursion/ | 200 171,242 |
| 2026-12-13 02:31:16 | https://arammayhem.com/augments/jeweled-gauntlet/ | 200 189,123 |
| 2026-12-13 02:31:27 | https://arammayhem.com/augments/mad-scientist/ | 200 135,081 |
| 2026-12-13 02:31:39 | https://arammayhem.com/augments/no-mana-no-problem/ | 200 100,601 |
| 2026-12-13 02:31:53 | https://arammayhem.com/augments/quest-wooglets-witchcap/ | 200 140,235 |
| 2026-12-13 02:32:02 | https://arammayhem.com/augments/recursion/ | 200 141,877 |
| 2026-12-13 02:32:13 | https://arammayhem.com/augments/shrink-engine/ | 200 170,280 |
| 2026-12-13 02:32:59 | https://arammayhem.com/augments/transmute-prismatic/ | 200 111,172 |
| 2026-12-13 02:33:13 | https://arammayhem.com/augments/upgrade-stormsurge/ | 200 98,947 |
| 2026-12-13 02:33:16 | https://arammayhem.com/augments/upgrade-zhonyas/ | 200 113,566 |
| 2026-12-13 02:33:21 | https://arammayhem.com/augments/warlock-juicebox/ | 200 104,989 |
| 2026-12-13 02:33:27 | https://arammayhem.com/augments/witchful-thinking/ | 200 108,385 |

- 読み取り（第44波の作業フォルダの写しを、このセッションの作業フォルダで直して使った）
  - arammayhem のティアリストとビルド: `aram_w45.py`（中身は `sites_parse.aram()`。ティアリストは見出しと173行が取れなければ止める）。
  - arammayhem のオーグメントの説明文: `aug_w45.py`（「← Back to Augments 名前 レア度 説明 Last updated」の並び。10体のページとコンボ欄に出た84個すべて）。
  - wiki: `wiki_text.py` で本文をテキストにし、エージェントが読んだ（指示書 `wiki_brief_w45.md`。WebFetch は使っていない）。
  - メイヘムの調整: `mayhem_overrides.py`。26.24 の変更: `digest_w45.py`（V26.24 のチャンプの節と ARAM: Mayhem の節）。
  - Data Dragon: 16.24.1 の DD のまとめ（`digest\dd\Syndra.md`・`_items.md`。第44波の作業フォルダで作ったもの）。
  - あなたの試合: `user_w45.py`（user_w35.py の写し）。自己テストは2つ（12/2 の processed で第34・35波の値が出ること、今の processed で集計表 13-2 のユナラ・ナサスの行が出ること）。

## 結果（第45波）

### arammayhem: ティアリスト
- 見出し: 「Updated for Patch 26.24 · Data updated: 2026-12-11」・173体（S+ 7体・S 19体・A 26体・B 17体・C 104体）。
- シンドラ（Syndra）: Tier B・#61・勝率 50.69%・クラス Mage（順位の動きの表示なし）（ティアリストの行）。

### arammayhem: シンドラ（26.24・データ日 2026-12-11。スクリプトで取得）
- **見出し**: B・#61（Rank Δ 変化なし（表示なし））・勝率 50.69%・ピック率 5.15%
- **オーグメント**（ページ上の評価・順位 / 全体の評価・順位 / 出現率）
  - プリズム: エウレカ S-#4 / S-#11 / 18.34%、ジュエル ガントレット S#3 / S#8 / 12.73%、魔帝 A#12 / A#35 / 8.47%、無限再帰 S+#1 / S#5 / 8.31%、クエスト: ウーグレット ウィッチキャップ A+#8 / A+#22 / 7.02%、狂気の化学者 S-#5 / S-#13 / 4.62%
  - ゴールド: ストームサージ アップグレード A+#13 / A+#28 / 15.67%、縮小エンジン S-#5 / S#6 / 12.71%、再帰 S-#6 / S#9 / 12.22%、大魔導師のジュースボックス A+#10 / S-#15 / 12.16%、ブンブン！ S#2 / S+#2 / 10.42%、変質: プリズム S#3 / S+#3 / 9.51%
  - シルバー: 変力装置 S-#4 / A+#25 / 11.31%、ホームガード S#2 / S-#20 / 8.49%、魔法的思考 A#11 / A#37 / 7.84%、ゾーニャ アップグレード A-#15 / A#47 / 7.56%、マナなんていらない B+#17 / A-#59 / 4.34%、ブルーバリア S#1 / S-#17 / 2.50%
- **コンボ欄**（1件。説明は英語の原文）: Cruelty（S・Strong）「Pairs with E for massive AoE CC into double Cruelty proc. Truly disgusting.」
- **スキル**（最大にする順。ピック率 / 勝率）: Q＞E＞W 38.88% / 51.68%、Q＞W＞E 26.06% / 51.62%、E＞Q＞W 12.62% / 51.35%
- **スタート**（ピック率 / 勝率）: ロスト チャプター 31.04% / 52.24%、ヘクステック オルタネーター 2.22% / 52.78%、ムダニ デカイ ロッド 2.30% / 52.19%、詰め替えポーション → ロスト チャプター 14.95% / 50.74%、増魔の書 → ガーディアン オーブ 3.29% / 50.87%
- **靴**: ソーサラー シューズ 42.04% / 50.06%、アイオニア ブーツ 4.26% / 48.55%、スイフトネス ブーツ 1.06% / 51.38%
- **コア上位5**: ルーデン エコー → シャドウフレイム → ラバドン デスキャップ（23.85% / 52.44%）、ルーデン エコー → シャドウフレイム → ストームサージ（8.44% / 50.57%）、ルーデン エコー → ストームサージ → シャドウフレイム（7.32% / 50.55%）、ルーデン エコー → シャドウフレイム → ヴォイド スタッフ（3.85% / 48.50%）、ルーデン エコー → ラバドン デスキャップ → シャドウフレイム（3.48% / 56.93%）
- **完成品の上位5**: シャドウフレイム（81.65% / 51.37%）、ルーデン エコー（72.90% / 51.74%）、ラバドン デスキャップ（63.99% / 52.33%）、ヴォイド スタッフ（38.00% / 50.76%）、ストームサージ（33.97% / 51.65%）
- **ページの履歴**（Stats history のスナップショット。日付はスナップショットの日。48件のうち 11/10 以降）

| スナップショット | パッチ | Tier・順位 | 勝率 | ピック率 |
|---|---|---|---|---|
| 2026-11-10 | 26.22 | B・#67 | 50.50% | 6.17% |
| 2026-11-12 | 26.22 | B・#66 | 50.46% | 6.18% |
| 2026-11-13 | 26.22 | B・#66 | 50.46% | 6.17% |
| 2026-11-14 | 26.22 | B・#67 | 50.47% | 6.16% |
| 2026-11-15 | 26.22 | B・#66 | 50.48% | 6.17% |
| 2026-11-16 | 26.22 | B・#66 | 50.47% | 6.20% |
| 2026-11-17 | 26.22 | B・#65 | 50.46% | 6.21% |
| 2026-11-18 | 26.22 | B・#65 | 50.44% | 6.23% |
| 2026-11-19 | 26.22 | B・#64 | 50.42% | 6.25% |
| 2026-11-20 | 26.22 | B・#64 | 49.89% | 6.59% |
| 2026-11-21 | 26.23 | A・#51 | 50.24% | 6.40% |
| 2026-11-23 | 26.23 | A・#49 | 50.30% | 6.35% |
| 2026-11-24 | 26.23 | B・#53 | 50.31% | 6.27% |
| 2026-11-25 | 26.23 | B・#53 | 50.29% | 6.25% |
| 2026-11-27 | 26.23 | A・#51 | 50.26% | 6.25% |
| 2026-11-28 | 26.23 | B・#53 | 50.27% | 6.18% |
| 2026-11-29 | 26.23 | B・#54 | 50.32% | 6.12% |
| 2026-11-30 | 26.23 | B・#53 | 50.34% | 6.06% |
| 2026-12-02 | 26.23 | A・#52 | 50.38% | 5.96% |
| 2026-12-03 | 26.23 | B・#54 | 50.40% | 5.90% |
| 2026-12-05 | 26.23 | B・#53 | 50.42% | 5.87% |
| 2026-12-06 | 26.23 | A・#52 | 50.44% | 5.86% |
| 2026-12-07 | 26.23 | B・#57 | 50.46% | 5.81% |
| 2026-12-10 | 26.23 | B・#55 | 50.47% | 5.75% |
| 2026-12-11 | 26.23 | B・#61 | 50.67% | 5.15% |
| 2026-12-12 | 26.24 | B・#61 | 50.69% | 5.15% |
- スナップショットの日付は、データ日の翌日とみられます（第30波と同じ見方。推測）。

### 11/29 の値（第34波のメタメモ）との比べ

| 体 | 11/29（Tier・順位・勝率・ピック率） | 12/11 | コアの1番目（11/29 → 12/11） | コア5行が同じ | 完成品5行が同じ | 靴3行が同じ |
|---|---|---|---|---|---|---|
| シンドラ | B・#53・50.34%・6.06% | B・#61・50.69%・5.15% | ルーデン エコー → シャドウフレイム → ラバドン デスキャップ（23.85% / 52.44%） → ルーデン エコー → シャドウフレイム → ラバドン デスキャップ（23.85% / 52.44%） | 同じ | 同じ | 違う |
- 「同じ」は、名前・ピック率・勝率が小数まで同じこと。コアと完成品の表が同じなら、サイトの表が更新されていない可能性があります（第44波のケイルと同じ見方）。

### arammayhem: オーグメントの効果（シンドラのページに出た18個）
- 出どころ: 今回取ったオーグメントのページ（12/13 02:3x。ページの「Last updated」は表示のまま）。英語の説明文のまま。
- オーグメントの勝率は載せない（Riot の開発者ポリシー）。

| レア度 | 日本語名 | 英語名 | ページ上の評価・順位 / 全体の評価・順位 / 出現率 | 説明文（出どころ） |
|---|---|---|---|---|
| プリズム | エウレカ | Eureka | S-#4 / S-#11 / 18.34% | Gain ability haste equal to 30% AP.（オーグメントのページ。サイトの全体 S #15・ピック率 45.22%・更新 Dec 12, 2026） |
| プリズム | ジュエル ガントレット | Jeweled Gauntlet | S#3 / S#8 / 12.73% | Your abilities can now critically strike for (145% + bonus critical damage) damage. Additionally, gain 25% (+ 4.5% per 100 AP) critical strike chance. If both Jeweled Gauntlet and Vulnerability are equipped, only rolls the critical strike chance of the augment that has the higher critical damage (or either if equal).（オーグメントのページ。サイトの全体 S #12・ピック率 59.75%・更新 Dec 12, 2026） |
| プリズム | 魔帝 | Archmage | A#12 / A#35 / 8.47% | Casting a spell refunds part of another random spell's cooldown, based on the cooldown of the spell you cast.（オーグメントのページ。サイトの全体 A #77・ピック率 39.63%・更新 Dec 12, 2026） |
| プリズム | 無限再帰 | Infinite Recursion | S+#1 / S#5 / 8.31% | Gain 60 ability haste, increased by 3 each time you score a champion takedown.（オーグメントのページ。サイトの全体 S+ #6・ピック率 35.86%・更新 Dec 12, 2026） |
| プリズム | クエスト: ウーグレット ウィッチキャップ | Quest: Wooglet's Witchcap | A+#8 / A+#22 / 7.02% | Gain a Needlessly Large Rod. Quest: Obtain Rabadon's Deathcap and Zhonya's Hourglass. Reward: Upon completing your Quest, convert the items you obtained for the quest into Wooglet's Witchcap.（オーグメントのページ。サイトの全体 S- #38・ピック率 19.36%・更新 Dec 12, 2026） |
| プリズム | 狂気の化学者 | Mad Scientist | S-#5 / S-#13 / 4.62% | Upon acquiring this augment and each time you respawn, gain either 30% adaptive force, 20% bonus health, and 40% increased size or 70 ability haste, 40% bonus movement speed, and 40% reduced size.（オーグメントのページ。サイトの全体 S #20・ピック率 37.46%・更新 Dec 12, 2026） |
| ゴールド | ストームサージ アップグレード | Upgrade Stormsurge | A+#13 / A+#28 / 15.67% | When Stormsurge applies Squall, it now detonates in an area, dealing additional damage and marking enemies with a secondary Squall.（オーグメントのページ。サイトの全体 A+ #57・ピック率 30.47%・更新 Dec 12, 2026） |
| ゴールド | 縮小エンジン | Shrink Engine | S-#5 / S#6 / 12.71% | Scoring a champion takedown generates a stack, stacking infinitely. For each stack, gain 10 ability haste and 2% bonus movement speed, and reduce your size by 4%. Lose 65% of stacks on death. Size reduction is capped at 80% (20 stacks).（オーグメントのページ。サイトの全体 S #9・ピック率 50.02%・更新 Dec 12, 2026） |
| ゴールド | 再帰 | Recursion | S-#6 / S#9 / 12.22% | Grants 60 ability haste.（オーグメントのページ。サイトの全体 S #13・ピック率 53.57%・更新 Dec 12, 2026） |
| ゴールド | 大魔導師のジュースボックス | Warlock Juicebox | A+#10 / S-#15 / 12.16% | Gain the required number of Omnivamp.（オーグメントのページ。サイトの全体 S #22・ピック率 35.67%・更新 Dec 12, 2026） |
| ゴールド | ブンブン！ | BEES!!! | S#2 / S+#2 / 10.42% | Your abilities occasionally fling an exploding beehive at your enemies that deals damage, slows, and applies On-Hit effects.（オーグメントのページ。サイトの全体 S+ #2・ピック率 54.93%・更新 Dec 12, 2026） |
| ゴールド | 変質: プリズム | Transmute: Prismatic | S#3 / S+#3 / 9.51% | Gain one random Prismatic augment, excluding the other two offerings in your current assortment.（オーグメントのページ。サイトの全体 S+ #3・ピック率 57.35%・更新 Dec 12, 2026） |
| シルバー | 変力装置 | ADAPt | S-#4 / A+#25 / 11.31% | Convert all of your bonus attack damage into ability power at a rate of 1 ability power per 0.6 bonus attack damage. Additionally, increase your ability power by 15%.（オーグメントのページ。サイトの全体 A+ #48・ピック率 38.02%・更新 Dec 12, 2026） |
| シルバー | ホームガード | Homeguard | S#2 / S-#20 / 8.49% | Gain 100% bonus movement speed. This bonus is lost for 3 seconds after taking damage from champions.（オーグメントのページ。サイトの全体 S- #36・ピック率 25.38%・更新 Dec 12, 2026） |
| シルバー | 魔法的思考 | Witchful Thinking | A#11 / A#37 / 7.84% | Grants 20 to 80 ability power.（オーグメントのページ。サイトの全体 A #81・ピック率 27.54%・更新 Dec 12, 2026） |
| シルバー | ゾーニャ アップグレード | Upgrade Zhonya's | A-#15 / A#47 / 7.56% | Upgrades Seeker's Armguard, Wooglet's Witchcap, and Zhonya's Hourglass, empowering Stasis to allow you to move during its active effect and granting 50% bonus movement speed during Stasis. Additionally, the cooldown of Zhonya's Hourglass Stasis is reduced to 45 seconds.（オーグメントのページ。サイトの全体 A #97・ピック率 19.09%・更新 Dec 12, 2026） |
| シルバー | マナなんていらない | No Mana, No Problem | B+#17 / A-#59 / 4.34% | All mana from your items is converted to Ability Power.（オーグメントのページ。サイトの全体 A- #119・ピック率 17.16%・更新 Dec 12, 2026） |
| シルバー | ブルーバリア | Blue Barrier | S#1 / S-#17 / 2.5% | Gain a Shield whenever you cast an Ability based on the mana cost.（オーグメントのページ。サイトの全体 S- #32・ピック率 11.30%・更新 Dec 12, 2026） |

### arammayhem: コンボ欄
- Cruelty（S・Strong）: 「Pairs with E for massive AoE CC into double Cruelty proc. Truly disgusting.」
- コンボ欄にだけ出るオーグメント（冷酷な一撃。このチャンプのページの表に無いので、ページ上の評価と出現率は無い）の効果: Immobilizing or grounding an enemy champion summons a comet above them that lands at their current location after 1 second, dealing 50 to 150 (+ 40% AP) (+ 4% of your maximum health) magic damage to enemies within the area (6 second cooldown per target per cast instance).（オーグメントのページ。サイトの全体 B+ #154・ピック率 9.22%・更新 Dec 12, 2026）

### メイヘムの調整（wiki。12/13 02:2x の保存）
- 出典: [ARAM: Mayhem](https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem) の「List of mode overrides」と、Module:ChampionData の aram の値（`mayhem_overrides.py`）。
- メイヘムの調整＝ARAM の調整に、メイヘムの上乗せを重ねたもの。メイヘムの表の「changed to X from Y」の Y は ARAM の値（X がメイヘムでの値）。

| チャンプ | ARAM の調整（Module の aram） | メイヘムの表（原文） | wiki の Last changed（Module。チャンプ全体の最後の変更で、ARAM の値の変更の日ではない） |
|---|---|---|---|
| シンドラ（Syndra） | 与えるダメージ +5%、スキルヘイスト +5 | 表に無し（ARAM の調整のまま） | V26.23 |
- wiki のページの編集者の注記（原文）: 「In the table below, assume the fork date of the in-game table to be 25.17, per the latest observations」。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとみられ、今の ARAM の値と同じとは限りません（第30波と同じ）。
- 同じページの「Health relic」の行（原文の要約）: 範囲の回復は、減った体力の22%（通常は16%）。マナの回復も、減ったマナの22%（通常は16%）（第30波と同じ）。

### wiki: ARAM の調整の元のデータ（Module:MapChanges/data/aram。12/13 02:2x の保存）
- Syndra の行は見つからず（このモジュールに、このチャンプのスキルごとの ARAM の調整の行が無い）。

### 26.24 の変更（wiki V26.24。`digest_w45.py`）
- シンドラ（Syndra）: 調整なし（Champions の節に名前が無い）
- ARAM: Mayhem のオーグメントの変更9個のうち、シンドラのページに出ているもの: 無し

### Data Dragon 16.24.1: スキル説明とヒント（DD のまとめ）

#### シンドラ（Syndra・id Syndra・key 134）

- 称号: 暗黒の女王 / タグ: Mage / 難易度: 8 / リソース: マナ
- P 絶大なる魔力（Transcendent）: チャンピオンレベルの上昇および敵へのダメージによって「怒りの破片」を集め、スキルをアップグレードできる。 ダークスフィア: チャージ数が1増加する ダークフォース: 追加確定ダメージを与える 闇の波導: 幅が増加し、すべての対象にスロウ効果を付与する 魔力の奔流: 体力が低下している対象にとどめを刺す
- Q ダークスフィア（Dark Sphere）: CD 7 / 射程 800 / コスト 40/45/50/55/60 / 闇のエネルギーの球体をつくりだし、敵に魔法ダメージを与える。 球体は一定時間消滅せず、他のスキルで操作することもできる。
- W ダークフォース（Force of Will）: CD 13/12/11/10/9 / 射程 925 / コスト 60/70/80/90/100 / 発生中の「ダークスフィア」または敵ミニオンや中立モンスター1体を持ち上げて投げ飛ばす。 投げ飛ばされた「ダークスフィア」およびミニオンや中立モンスターが命中した敵は魔法ダメージを受け、移動速度が低下する。
- E 闇の波導（Scatter the Weak）: CD 17/16.5/16/15.5/15 / 射程 650 / コスト 60 / 敵ユニットおよび発生中の「ダークスフィア」をノックバックし、魔法ダメージを与える。 このスキルでノックバックした「ダークスフィア」が敵ユニットに命中した場合は、さらにスタン効果を付与する。
- R 魔力の奔流（Unleashed Power）: CD 120/100/80 / 射程 675 / コスト 100 / 発生中のすべての「ダークスフィア」で敵チャンピオン1体を集中攻撃する。
- allytips（味方向け）:
  - アルティメットスキルは、なるべく多くの「ダークスフィア」が発生している状況で発動することで、最大限のダメージを狙える。
  - 敵チャンピオンにはまず「ダークフォース」を命中させ、続けて「ダークスフィア」で追撃しよう。スロウ状態になっているので、よけられるリスクが少ない。
  - いずれかのスキルを、なるべく早くランク5にしよう。最大レベルに達したスキルには、強力な追加効果がつく。
- enemytips（敵向け）:
  - シンドラと対峙する時は、早めにブーツを購入しよう。彼女のスキルを避けるには移動速度が重要だ。
  - 「闇の波導」はクールダウンが長い。このスキル発動直後のシンドラは無防備になるので、その隙を突いて攻撃しよう。
  - シンドラのスキルは、最大ランクに達すると追加効果が解放され、発動時の見た目も変化する。

### Data Dragon 16.24.1: アイテムの説明（シンドラの表と、あなたの最終ビルド、ほかのプレイヤーの最終ビルドに出たもの。SR の行）
- 出典: DD のまとめ（`_items.md`。HTML を除いた説明）。値が空になっている所は、DD の説明文に数値が入っていないものです。

- **ルーデン エコー**（Luden's Echo・6655・2750G）: 魔力100 マナ600 スキルヘイスト10 エコー ダメージスキルが6発のエコーを放ち、対象と周囲の敵に追加魔法ダメージを与える。残りのエコーはメインの対象に向かって放たれ、20%のダメージを与える。
- **シャドウフレイム**（Shadowflame・4645・3200G）: 魔力110 魔法防御貫通15 シンダーブルーム 体力が40%未満の敵に対する魔法ダメージおよび確定ダメージがクリティカルとなり、ダメージが20%増加する。
- **ラバドン デスキャップ**（Rabadon's Deathcap・3089・3500G）: 魔力130 マジカルオーパス 合計魔力を30%増加させる。
- **ストームサージ**（Stormsurge・4646・2800G）: 魔力90 魔法防御貫通15 移動速度6% ストームレイダー チャンピオンに対して、2.5秒以内にその最大体力の25%にあたるダメージを与えると、対象に「スコール」を付与する。 スコール 2秒後、の魔法ダメージを与える。「スコール」が発動する前に対象が倒されると、周囲の敵にダメージを与える。
- **ヴォイド スタッフ**（Void Staff・3135・3000G）: 魔力95 魔法防御貫通40%
- **ソーサラー シューズ**（Sorcerer's Shoes・3020・1100G）: 魔法防御貫通12 移動速度45
- **アイオニア ブーツ**（Ionian Boots of Lucidity・3158・900G）: スキルヘイスト10 移動速度45 アイオニアン・インサイト 10のサモナースペルヘイストを獲得する。
- **スイフトネス ブーツ**（Boots of Swiftness・3009・1000G）: 移動速度55 俊足 スロウ効果が25%低下する。
- **ロスト チャプター**（Lost Chapter・3802・1200G）: 魔力40 マナ300 スキルヘイスト10 啓発 レベルアップすると最大マナの20%を3秒かけて回復する。
- **ヘクステック オルタネーター**（Hextech Alternator・3145・1100G）: 魔力45 レヴド チャンピオンにダメージを与えると追加魔法ダメージを与える。
- **ムダニ デカイ ロッド**（Needlessly Large Rod・1058・1200G）: 魔力65
- **詰め替えポーション**（Refillable Potion・2031・150G）: 発動効果(チャージ2回) 体力を12秒間かけて100回復する。 ショップを訪れるとチャージが補充される。
- **増魔の書**（Amplifying Tome・1052・400G）: 魔力20
- **ガーディアン オーブ**（Guardian's Orb・3112・950G）: 魔力50 体力150 治癒: 5秒ごとに、マナを10回復する。マナを獲得できない場合は、代わりに体力を15回復する。
- **黒炎のトーチ**（Blackfire Torch・2503・2800G）: 魔力80 マナ600 スキルヘイスト20 悪意の炎 ダメージスキルが3秒間、の追加魔法ダメージを与える。 黒炎 「悪意の炎」の影響を受けた敵チャンピオン、エピックモンスター、大型モンスター1体ごとに、魔力が4%増加する。
- **ゾーニャの砂時計**（Zhonya's Hourglass・3157・3250G）: 魔力105 物理防御 50 時間停止 2.5秒間固有時停止状態になる。
- **ウーグレット ウィッチキャップ**: 見つからず（`_items.md` の SR の行に無い）
- **セラフ エンブレイス**: 見つからず（`_items.md` の SR の行に無い）

**材料（Data Dragon 16.24.1 の item.json の `from`。コアに出た完成品）**

- ルーデン エコー（2,750G） ＝ ロスト チャプター ＋ ヘクステック オルタネーター
- シャドウフレイム（3,200G） ＝ ヘクステック オルタネーター ＋ ムダニ デカイ ロッド
- ラバドン デスキャップ（3,500G） ＝ ムダニ デカイ ロッド ＋ ムダニ デカイ ロッド
- ストームサージ（2,800G） ＝ ヘクステック オルタネーター ＋ エーテル ウィスプ
- ヴォイド スタッフ（3,000G） ＝ 枯死の宝石 ＋ ブラスティング ワンド

### wiki: シンドラ（エージェントの読み取り。`research\syndra_wiki.md` をそのまま入れた）
#### wiki: シンドラのスキル（情報欄の「Last changed」は V26.23）
- **パッシブ**（Transcendent・絶大なる魔力）: 「怒りの破片」（Splinters of Wrath）を集めます。数に応じて、各スキルが強くなります。最大 120 スタックです（原文「stacking up to 120 times」）。
  - 溜まり方1: 敵チャンピオンに、4秒以内にスキルのダメージを2回与えると、1 / 2 / 3 個です（レベルで変わる）。HTML の吹き出しの切り替えは「data-top-values="1;11;18"」です。
  - 同じ相手からは、数秒に1回だけです（原文「This cannot occur on the same target more than once every few seconds.」）。欄の「TARGET IMMUNITY: 8」で、8秒です。
  - 溜まり方2: スキルのランクを上げると、5 個です。上限は 85 個です（原文「Ranking up an ability with any skill points beyond level 1 grants 5 Splinters, up to 85.」）。
  - 溜まり方3: 大型ミニオンを倒すと、1 個です。
  - 敵から破片を集めると、マナを 20 – 239（レベルで変わる）回復します。破片は 0.6秒かけて届きます。
  - マナの値は、HTML の吹き出しに 20 個並んでいます（20;24;28;32;36;40;46;52;58;64;79;94;109;124;139;159;179;199;219;239）。18番目は 199 です。V26.18 の履歴は「20 – 199」です（下の照合）。
  - 120 個でも、敵から破片を集めるとマナは回復します。スタックは増えません。
  - 120 個で「Transcendence」になり、魔力が 15% 増えます。ほかの魔力の倍率とは、足し算です（原文「stacks additively with other ability power multipliers」）。
  - 強化の段階（各スキルの説明から）: 40 個で Q、60 個で W、80 個で E、100 個で R、120 個で魔力 +15% です。スキルの最後の強化は、100 個の R です。
  - 段階に届くと、スキルの見た目も変わります（注「when they reach their Splinter of Wrath thresholds」）。
  - 味方に使える: いいえ（Affects: Self）。
- **Q**（Dark Sphere・ダークスフィア）: コストはマナ 40/45/50/55/60、クールダウンは 7秒、詠唱時間は none、射程は 800、範囲（半径）は 210 です。
  - 0.6秒後に、目標地点に球が出ます。周りの敵に、魔法ダメージ 90/125/160/195/230（＋魔力の70%）を与えます。
  - 球は 6秒、地面に残ります（1か所だけ）。ほかのスキルで使えます。
  - 破片 40 個: チャージを溜めます。最大 2 です（原文「periodically stock a Dark Sphere charge, up to a maximum of 2」）。
  - チャージの間隔は 1.25秒です（STATIC COOLDOWN。吹き出し「Unaffected by ability haste」）。1つ溜まる時間は 7秒です（RECHARGE）。
  - R の自動効果で、Q にスキルヘイスト 10/20/30 が付きます。
  - 球は、地形の中にも作れます。ただし、W で地形の中へは投げられません。
  - 同時に置ける球の数に、上限はありません（原文「There is no limit as to how many Dark Spheres can be active at a time.」）。
  - 最大射程より遠くを狙うと、最大射程に出ます（「Target at maximum range (clamped)」）。
  - スペルシールドに止められます。
  - 味方に使える: いいえ（Affects: Enemies）。
- **W**（Force of Will・ダークフォース）: コストはマナ 60/70/80/90/100、クールダウンは 13/12/11/10/9秒、詠唱時間は none、範囲（半径）は 225 です。
  - クールダウンは、効果の後から数えます（吹き出し「Starts post-effect」）。
  - 射程は「925 • 950 • 500」です。吹き出しで、925 は掴む射程、950 は投げる射程、500 は目標地点から近い対象を探す範囲です。
  - 1回目: 目標地点から 500 以内の、球・敵ミニオン・エピック以外のモンスターを掴みます。5秒、手元に持ちます（5秒は1か所だけ）。
  - 球を掴むと、球の時間が戻ります（1回目だけ。投げたときは戻りません）。ミニオンとモンスターは、ステイシス（stasis）になります。
  - 掴む優先は、ページの中で食い違います（下の照合）。
  - 2回目: 目標地点へ投げます。着地で、対象と周りの敵に魔法ダメージ 70/100/130/160/190（＋魔力の65%）を与えます。
  - 当たった全員を、25% スロウ 1.5秒 にします（1.5秒は1か所だけ）。落ちる間、着地点の周りが見えます。
  - 破片 60 個: 追加の確定ダメージ「12% (+ 2% per 100 AP)」を与えます。表示は 8.4/12/15.6/19.2/22.8（＋魔力の 9.2/9.8/10.4/11/11.6%）（＋1.14% AP）² です。
  - 「(+ 1.14% AP)」の後の上付きの「2」は、テキストの変換で落ちていました。HTML は「(+ 1.<small>14</small>% AP)<sup>2</sup>」です。魔力の2乗の項とみられます（推測）。
  - 合計（魔法＋確定）の表示は 78.4/112/145.6/179.2/212.8（＋魔力の 74.2/74.8/75.4/76/76.6%）（＋1.14% AP）² です。
  - 1回目は、「スキル使用時」の効果（Spellblade など）に数えません。2回目は数えます。
  - 敵のペットも掴めます（シャコの びっくり箱 など）。アニーのティバーズは、掴まれている間も周りを焼きます。
  - 掴んだミニオン・モンスターの行動妨害は、全部解けます。掴んだときに、球以外の対象は倒れません。
  - 投げた対象は、飛び道具を防ぐ効果に止められません（「Projectile: Not Blocked」）。スペルシールドには止められます。
  - テレポートやリコールを使うと、W は止まり、持っているものを落とします。時間内に投げないと、持っているものを放します。
  - 味方に使える: いいえ（Affects: Enemies）。
- **E**（Scatter the Weak・闇の波導）: コストはマナ 60、クールダウンは 17/16.5/16/15.5/15秒、詠唱は 0.25秒です。
  - 射程は「700 • 800 • 1300」です。800 は球（吹き出し「Dark Spheres」）、1300 は押された球の最大距離です（吹き出し「Maximum push range of 1200 with 100 bonus hit range of Spheres from Syndra's location at the time they are hit」）。700 は扇の射程です（吹き出し無し。V3.13「Range increased to 700 from 650.」）。
  - 幅は「120 • 200」です。120 は扇を作る1本ずつの弾、200 は押された球の弾の幅です。
  - 角度は「56° • 84°」です。84° は破片 80 個の強化です（吹き出し「Transcendent bonus」）。
  - 速さは「2500 • 2000」です。2500 は見える扇の弾、2000 は押された球の速さです。さらに、見えない弾が 1600 と 1100 の速さで2回出ます。遅れて出た球だけに当たります（吹き出し）。
  - 扇に当たった敵: 魔法ダメージ 60/95/130/165/200（＋魔力の60%）を受けます。近いほど遠くへ押されます。400 押され、シンドラから最大 800 までです。地形は越えません。
  - 押された球: 950 押され、シンドラから最大 1200 までです（近さで変わる）。球に当たった敵は 70 押され、1.25秒 スタンします。スタンの間は見えます（revealed）。
  - 球に当たった敵は、扇で当たっていなければ、同じダメージも受けます。
  - 破片 80 個: 角度が 84° になります。当たった敵を 70% スロウ 1.25秒 にします。スロウは、押し終わってから始まります。球に当たった敵は、スタンが終わってから始まります。
  - 押す向きは、シンドラから真っすぐ外向きです。ばらつきはありません。
  - 地形の中の球は、空いた所までさらに押されます。越えられない地形なら、逆の向きに押されます。
  - 球の時間は、押し終わるまで切れません。
  - ヤスオの 風殺の壁 に当たった部分は止められます。押された球も、壁で止まります。
  - 詠唱の終わりの位置から撃ちます。
  - 行動妨害の種類は、ノックバック（Airborne）とスタンです。破片 80 個からスロウも付きます。
  - 味方に使える: いいえ（Affects: Enemies）。
- **R**（Unleashed Power・魔力の奔流）: コストはマナ 100、クールダウンは 120/100/80秒、詠唱は 0.25秒、射程は 675 です。
  - クールダウンは、発動時から数えます（吹き出し「Starts on-cast」）。
  - 欄の「EFFECT RADIUS: 3000」は、球を集める範囲です（吹き出し「Dark Sphere grab range」）。
  - 自動効果: Q にスキルヘイスト 10/20/30 を与えます。
  - 発動: 球を 3 個作り、近くの球を最大 4 個加えます。集めた球を、対象の敵チャンピオン1体にぶつけます。
  - 球1個ごとに、魔法ダメージ 80/120/160（＋魔力の20%）です。最小（3個）は 240/360/480（＋魔力の60%）、最大（7個）は 560/840/1120（＋魔力の140%）です。
  - その後、球は対象のそばに 6秒 残ります。
  - 破片 100 個: 当てたダメージで、対象の体力が最大体力の 15% 未満になるなら、処刑します（原文「execute the target if it would damage them to below 15% of their maximum health」）。
  - 効果は、詠唱の始めに起きます。始めた後は、倒されても止まりません（原文「cannot be interrupted by any means, including death or resurrection」）。
  - 球が飛んでいる間に対象が対象指定不可になると、球は壊れませんが、効果は無くなります。
  - スペルシールドは、球1個のダメージだけを防ぎます。
  - 飛び道具を防ぐ効果（ヤスオ・ブラウム・サミーラ・メルの技）に止められます（「Projectile: Blocked」）。
  - W で持っている球と、E で押されている球は、R に入りません。
  - 敵チャンピオンに使うと、周りの敵ミニオンに狙われます（「Minion Aggro: Drawn」）。
  - 味方に使える: いいえ（Affects: Enemies）。
- **基本ステータス**: 体力 583（＋100/Lv）、マナ 480（＋40）、体力自動回復 6.5（＋0.6）、マナ自動回復 8（＋0.8）（どちらも5秒あたり）、物理防御 25（＋4）、攻撃力 54（＋2.9）、魔法防御 30（＋1.3）、会心ダメージ 200%、移動速度 330、通常攻撃の射程 550、攻撃速度 0.658（AS ratio 0.625、振りかぶり 18.75%、Bonus AS「+2%」）、通常攻撃の弾の速さ 1800 です。
  - 当たり判定の半径（Gameplay radius）は 65 です。
  - 情報欄の Range type は Ranged、Class は Burst（旧分類 Mage）、Adaptive type は Magic、ロールは Middle です。
  - 情報欄の評価は、Damage 3、Toughness 1、Control 2、Mobility 1、Utility 1 です。Difficulty は「difficulty rating of 2」です（HTML の title）。
  - 値は、Module:ChampionData（`dl\wiki\championdata_raw.lua`）と全部一致しました。
  - 変更履歴とも一致しました（V26.12 の体力 583、V25.19 の体力の成長 100・物理防御の成長 4、V8.9 のマナ 480・マナ自動回復 8、V9.13 のマナの成長 40、V13.22 の攻撃速度 0.658、V11.1 の攻撃力 54・物理防御 25、V12.10 の魔法防御の成長 1.3、V8.3 の体力自動回復 6.5、V1.0.0.152 の移動速度 330）。
- **値段**: 1575 BE / 790 RP（HTML のカテゴリ「1575 BE champion」「790 RP champion」で、どちらが BE かを確かめました。Module の be・rp も同じです）
- **変更履歴**:
  - V26.20〜V26.24 の変更は、V26.23 だけです。V26.24 の見出しはありません（`digest\v2624_w45.md` の「シンドラ: 調整なし」と合います）。
  - V26.23（E）「Mana cost increased to 60 from 50.」「Cooldown increased to 17 / 16.5 / 16 / 15.5 / 15 seconds from 15 at all ranks.」。ランク1で +2秒、ランク5は同じです。
  - それより前の大きな変更（1）V26.18（パッシブ）「Splinter of Wrath mana restored reduced to 20 – 199 (based on level) from 20 – 215 (based on level).」、（W）「Cooldown increased to 13 / 12 / 11 / 10 / 9 seconds from 12 / 11 / 10 / 9 / 8.」
  - それより前の大きな変更（2）V26.12（基本ステータス）「Base health increased to 583 from 563.」、（Q）「Base damage increased to 90 / 125 / 160 / 195 / 230 from 80 / 115 / 150 / 185 / 220.」「AP ratio increased to 70% AP from 65% AP.」
  - それより前の大きな変更（3）V12.19 - Gameplay Update: パッシブが、今の「怒りの破片」の形になりました（「New Innate: Syndra collects up to 120 Splinters of Wrath, enhancing each of her abilities based on the number collected」）。それまでは、スキルが最大ランクで強くなる形でした。Q の CD も「Cooldown increased to 7 seconds from 4.」です。
- **味方に使える技の数**: 0 です。パッシブは Affects: Self、Q・W・E・R は Affects: Enemies です。
- **照合**（ページの中の2か所。本体ページの変更履歴と Patch_history のページは同じ一覧なので、1つと数えました）:
  - 2か所で一致: Q のコスト（V12.19）、Q の CD 7（欄の COOLDOWN と RECHARGE、V12.19）、Q のダメージと係数（V26.12）、Q のチャージ2つと 1.25秒（V12.19）。
  - 2か所で一致: W の CD（V26.18）、W のダメージ（V26.04）と係数（V14.22）、W のスロウ 25%（V25.08）、W の確定ダメージ 12% と魔力100ごとの 2%（V12.23）、W の探す範囲 500（説明・V12.19）、投げる射程 950（V1.0.0.148）、範囲 225（V7.11）。
  - 2か所で一致: E のコストと CD（V26.23）、E のダメージと係数（V25.08）、E の射程 700（V3.13）、スタン 1.25秒（V12.19）、角度 56°・84° と 70% スロウ 1.25秒（V12.19）、押された球の 1200（説明・吹き出し）。
  - 2か所で一致: R の CD（V7.1）、R の球1個のダメージ（V26.04）と係数（V25.08）、球の数（説明の「3 + 最大4」と、One for All の注「The damage is still capped at 7 spheres」）、Q へのスキルヘイスト 10/20/30 と処刑の 15%（V12.19）。
  - 2か所で一致: パッシブの 120 個・魔力 +15%・4秒・1/2/3 個・5 個・大型ミニオン 1 個・0.6秒（V12.19）、同じ相手の 8秒（欄の TARGET IMMUNITY と V12.19「more than once every 8 seconds」）。
  - 1か所だけ: Q の射程 800・範囲 210・0.6秒・球の 6秒、W の射程 925・持つ 5秒・スロウの 1.5秒・コスト（DD も同じ）、E の詠唱 0.25秒・押す距離（400・800・950・70）、R の射程 675（DD も同じ）・集める範囲 3000・球の 6秒、パッシブの上限 85。
  - 食い違い1（パッシブのマナ）: 本文は「20 – 239 (based on level)」、V26.18 は「20 – 199 (based on level)」です。吹き出しの値は 20 個で、18番目が 199 です。19・20番目は 219・239 です。なぜ 20 個あるのかは、ページに書かれていません。
  - 食い違い2（パッシブのマナの式）: 吹き出しの式は「15 + 4 per level until level 6, then + 6 per level until level 10, then + 15 per level until level 15, then + 20 per level.」です。この式を Lv1 に当てはめると 19 で、値の並びの最初の 20 と 1 違うとみられます（推測）。Lv6 からの増え方（+6・+15・+20）は、値の並びと合います。
  - 食い違い3（W の掴む優先）: 説明は「She prioritizes grabbing the nearest unit, then Dark Spheres.」（Syndra.txt L383）です。注は「Grabbing prioritizes Dark Spheres.」（L465）です。どちらが今の仕様かは、ページからは決められません。

#### wiki: モード別の違い（Map-Specific Differences）
| スキル | 違い（原文） |
|---|---|
| パッシブ | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena differences の「New Effect: Gains 10 Splinters of Wrath per round.」だけある。使わない） |
| Q | ARAM differences: 記載なし / Swiftplay differences: 記載なし（One for All differences だけある。使わない） |
| W | ARAM differences: 記載なし / Swiftplay differences: 記載なし |
| E | ARAM differences: 記載なし / Swiftplay differences: 記載なし |
| R | ARAM differences: 記載なし / Swiftplay differences: 記載なし（One for All differences だけある。使わない） |
| 全体（情報欄の Special statistics） | ARAM のタブ: 「Damage Dealt」「+5%」、「Damage Received」「+0%」、「Ability Haste」「+5」 / Swiftplay のタブ: 空（値なし） |

- スキルごとのモードは、HTML の Map-Specific Differences の編集リンクで確かめました。リンクは3つだけです（`Module:MapChanges/data/ar` がパッシブ、`Module:MapChanges/data/ofa` が Q と R）。ARAM（`data/aram`）と Swiftplay（`data/swift`）のリンクはありません。
- ARAM の調整の元のデータ（`dl\wiki\mapchanges_aram_raw.lua`）にも、シンドラのキーはありません。
- 全体の補正（ARAM のタブ）: 与えるダメージ +5%、受けるダメージ +0%、スキルヘイスト +5 です。テキストの変換ではタブ名が落ちていたので、HTML の data-title で確かめました。
- この値は、Module:ChampionData の aram（dmg_dealt 1.05、ability_haste 5）と、`digest\mayhem_overrides.md`（与えるダメージ +5%、スキルヘイスト +5。メイヘムの表に無し）と一致しました。メイヘムでも、この ARAM の調整のままです。
- ほかのタブ（Arena は空。Nexus Blitz・One For All・Ultra Rapid Fire・Ultimate Spellbook には値あり）は、使わないので省略します。
- **ARAM: Mayhem** の記載: 読めた範囲に無し。3つのページの HTML に「Mayhem」「KIWI」の語は0件です。「ARAM」の語も、情報欄のタブ名の1か所だけです。
- **読めた範囲**:
  - `wikitext\Syndra.txt`: 1〜2756行（全部）。情報欄は 1〜210行、スキルは 212〜692行、スキンは 693〜1215行、ページ内の変更履歴は 1216〜2152行、Trivia と用語集は 2153〜2756行です。
  - `wikitext\Syndra_Patch_history.txt`: 1〜1148行（全部）。変更履歴は 13〜946行、用語集は 948〜1148行です。
  - `wikitext\Syndra_Strategy.txt`: 1〜252行（全部）。
  - 本体ページの変更履歴（L1216〜2152）と Patch_history のページ（L11〜947）は、空行を除いた 466行が同じでした（スクリプトで比べました）。
  - HTML（`dl\wiki\Syndra.html`・`Syndra_Patch_history.html`・`Syndra_Strategy.html`）は、Grep とスクリプトで次を確かめました。情報欄のタブ名（data-title）、値段のカテゴリ、Difficulty の title、Map-Specific Differences の編集リンク、スキルの欄の吹き出し（W・E・R の値の意味、Q の 1.25 と 7、W・R の CD の数え始め）、パッシブの値の並びと式、W の確定ダメージの上付き「2」、Strategy の最終編集日・埋め込み動画・空の節。
  - 版: 本体 oldid=4024662、Patch_history oldid=4095242、Strategy oldid=3841256（各ページの「Retrieved from」）。
  - Strategy に出るアイテムの有無は、プロジェクトの DD 16.24.1（`claude_works\data\static\ddragon\16.24.1` の item.json）と、`digest\names_en_ja.tsv` で見ました。

#### wiki: Strategy（最終編集 2024-12-16 01:05。アーカイブ）
- バナーの原文: 「Strategy is highly subjective and may become outdated without any notice. Because of this, the League of Legends Wiki has decided to retire strategy pages and would recommend using other platforms (such as YouTube) to find guides.」「This page continues to exist for archive purposes.」
- フッターの原文: 「This page was last edited on 16 December 2024, at 01:05.」
- 中身は、Gameplay（発売時の紹介記事）、Tips、Tricks（Ability Usage・Item Usage・Countering）です。Champion Spotlight は、埋め込みの動画（YouTube）です。ネットに出ないので、見ていません。Mastery Usage は空です。
- 本文の多くは、V12.19 の作り直しより前の形（スキルが最大ランクで強くなる形）で書かれています。クールダウン短縮（%）・クインテッセンス・マスタリーも、昔の仕組みです。
- **要約**（合う文だけ。メイヘムで使う集団戦と、遠くからの削りを先に。数値は、本体ページの今の値です）:
  - 集団戦では、後ろにいます。シンドラは打たれ弱いためです（L168。情報欄の Toughness 1）。
  - 主なダメージの Q と W は射程が長いので、後ろから戦えます（L170。Q 800、W は掴む 925・投げる 950）。
  - R は射程が短めです。相手から見ると、いちばん近い人が R で狙われやすいです（L234a。R 675）。
  - 自分の前に Q の球を置き、すぐ E で押すと、遠くまで届くスタンになります（L160。球は最大 1200 まで押され、スタンは 1.25秒）。
  - 近づいてきた敵には、Q の球から E でスタンさせます。まだ来るなら、もう1つ Q、W、R でとどめを狙います（L174a・L174b）。
  - W を当てた相手はスロウになるので、続く Q を避けにくくなります（L103・L148a。W は 25% スロウ 1.5秒、Q は 0.6秒後に出る）。
  - 基本の流れは Q→Q→W→E で、ダメージ・スロウ・スタンを続けて入れます（L138。Q を続けて2回撃てるのは、破片 40 個のチャージから）。
  - W で球を掴むと、球の残り時間が戻ります。E の向きを作り直したり、球を溜めたりできます（L46b）。
  - R は、場に球が多いときに使うと、ダメージが大きくなります（L101・L48b。作る3個に、近くの球を最大4個加える。1個ごとにダメージ）。
  - R の CD は長いので、1回の集団戦で使えるのは1回です。いつ・どこで使うかを考えます（L176c。120/100/80秒）。
  - R の直後に E を使うと、R で残った球でスタンを狙えます（L162。R の球は、対象のそばに 6秒 残る）。
  - 逃げるとき、Q と W は詠唱がないので、足が止まりません。E は詠唱が 0.25秒あるので、使う前に追っ手との距離を考えます（L166a・L166b）。
  - W は、敵のペット（アニーのティバーズなど）も掴んで投げられます。掴んだティバーズの周りのダメージは続きます（L154・L156）。
  - 相手から見ると: E を使った後は、CD が長いので狙い目です（L111・L218）。逃げのスキルが無く、飛び込みに弱いです（L220。情報欄の Mobility 1）。動き続けると、Q が当たりにくくなります（L216）。Q の球を作り続けるときは、R の準備です（L224）。W と E は範囲なので、2人で攻めるときは離れます（L222a）。
- **Strategy の文の照合**:
  - 数えた対象: 本文の文 129文です。L は Syndra_Strategy.txt の行です。同じ行に文が2つ以上あるときは、前から a・b・c… と呼びます。
  - 数えないもの: 冒頭の引用（L2）、バナー（L5・L7）、見出し、署名（L12）、L14 の告知の3文（a・b・d。発表の場所と時期だけ）、Recommended Items の表（L58〜L94）、空の節（Champion Spotlight は動画、Mastery Usage は空）。
  - 決め方: 「合う」は、今の本体ページ（スキルの説明・欄・注・情報欄）に根拠があるものです。強さ・相性・操作の好みの文は「確かめられない」です。半分だけ合う文は、文の主な主張で分けました。アイテムが主な話題の文は、アイテムが今あるかだけを見ました（あれば「確かめられない」、無ければ「合わない」）。アイテムの文は、勧めとしては使いません。
  - 合う（42）:
    - スキルの仕組みの説明: L14c、L24（今は破片 80 個で 84°）、L28a、L28b、L32、L34a、L34b、L38a、L38b、L44a、L44c、L46b、L48b
    - R と球の数: L101、L224（作る3個＋近くの最大4個）
    - W のスロウの後の Q: L103、L148a（W は 25% スロウ 1.5秒、Q は 0.6秒後）
    - E の CD が長い: L111、L218（17〜15秒）
    - 基本の流れ: L138（Q を続けて2回は、破片 40 個のチャージから）
    - 詠唱の有無: L142a、L142b、L144b、L166a（Q・W は CAST TIME: none）、L166b（E は 0.25秒）
    - モンスター・ペット・テレポート: L150（SR の話。メイヘムのマップには中立モンスターがいないとみられます（推測））、L154、L156、L158（W の注）
    - 遠くのスタンと、近づく敵への反撃: L160、L162、L174a、L174b
    - 打たれ弱さと射程: L168（Toughness 1）、L170（Q 800・W 925/950）、L234a（R 675）
    - R は1回の戦いで1回: L176c（CD 120/100/80）
    - 相手から: L216（Q の 0.6秒）、L220（Mobility 1。ダッシュのスキルが無い）、L222a（W・E は範囲）、L222b（スタンの後のスロウは、破片 80 個から）、L226（情報欄の Class は Burst）
  - 確かめられない（71）:
    - 強さ・評価の文: L44b、L46a、L46c、L48a、L48c、L130a、L130b、L132、L134、L136、L176a、L176b、L184a、L198、L228a、L228b、L230a、L230b
    - 発売前の開発の話: L50a、L50b、L50c
    - 操作の好み・上げ順: L122a、L124a、L124b、L126b
    - ページの中で食い違う仕様に関わる: L126a（W の掴む優先。上の照合の食い違い3）
    - ページに書かれていない細かい仕様: L148b（W の投げの飛ぶ時間）、L164a、L164b（敵が球と自分の間にいるときの動き）、L232
    - SR のレーン・地形の話: L140、L144a、L146、L152
    - 相性（ほかのチャンプのスキル）: L238a、L238b、L238c、L238d、L240、L242a、L242b（L238d の根拠の一部「対象指定不可で R の効果が無くなる」は、R の注と合います）
    - アイテム・ビルドの文（名前の出るアイテムは今もある）: L109、L182、L186、L188、L190a、L190b、L190c、L190d、L192a、L192b、L194a、L194b、L194c、L196a、L196b、L196c、L204a、L204b、L206a、L206b、L206c、L208a、L208b、L208c、L208d、L210a、L210b、L214、L236a、L236b（L236b の根拠の一部「対象指定不可で R の効果が無くなる」は、R の注と合います）
  - 合わない（16）＝**使わない文**:
    - L18「Each of Syndra's normal abilities gain an extra effect at max rank.」→ 今は「怒りの破片」の数（40・60・80・100）で強くなります（V12.19 の作り直し）。
    - L20「Dark Sphere: Spheres deal bonus damage to champions.」→ 今の Q の強化は、チャージが2つになることです。チャンプへの追加ダメージはありません。
    - L22「Force of Will: Increases the slowing duration.」→ 今の W の強化は、追加の確定ダメージです。スロウは 25%・1.5秒で、強化で変わりません。
    - L42「harnessing all active Dark Spheres」→ 今の R は、3個を作り、近くの球を最大4個加えます。全部の球ではありません（最大7個）。
    - L50d「you'll now get an increase in your slow's duration when Force of Will reaches Rank 5.」→ L22 と同じ理由です。
    - L105「Get one of your spells to rank 5 as quickly as possible, they gain powerful bonus effects at max rank.」→ L18 と同じ理由です。ランクを上げてもらえるのは、破片 5 個です。
    - L113「At max rank Syndra's spells gain bonus effects and change in appearance.」→ 今は、破片の段階で強化と見た目が変わります。
    - L120「It is recommended to get one of your spells to rank 5 as quickly as possible to benefit from its Transcendent bonus.」→ L105 と同じ理由です。
    - L122b「This will increase the damage versus champions, while the other Transcendent bonuses offer improved utility but no extra damage.」→ Q の強化はダメージではありません。W（確定ダメージ）と R（処刑）の強化が、ダメージを増やします。
    - L128「To get out 4 bonus Dark Spheres (the maximum possible) you need more than 30% cooldown reduction」→ Q の CD は今 7秒（V12.19 で 4秒から）で、破片 40 個でチャージが2つになります。クールダウン短縮（%）の前提が、今と違います。「最大4個」だけは、今の R（「grabs up to 4 nearby live ones」）と合います。
    - L172「(before rank 3 the range is quite short)」→ 今の R の射程は 675 だけで、ランクで変わりません。ランク3で伸びるのは、昔の仕様です（V1.0.0.154「Now increases range on Unleashed Power by 75 at max rank.」）。
    - L184b「Athene's Unholy Grail provides every stat she needs; AP, CDR, and mana regen.」→ Athene's Unholy Grail（日本語名見つからず）は、DD 16.24.1 にも名前の対応表にもありません。
    - L200a「If you use two flat cooldown reduction quintessences, alongside masteries」→ クインテッセンスとマスタリーは、今の DD のルーン（runesReforged.json）にありません（0件）。
    - L200b「This opens your build path to get less cooldown and more damage」→ L200a と同じ前提です。
    - L202「masteries, Ionian Boots of Lucidity and a Athene's Unholy Grail or Morellonomicon for max cooldown reduction」→ L184b・L200a と同じ理由です（アイオニア ブーツ・モレロノミコンは、今もあります）。
    - L234b「(warning: at rank 3 Unleashed Power's range is increased by 75 units)」→ L172 と同じ理由です。
  - **数**: 合う 42・合わない 16・確かめられない 71（合計 129）。
- **Recommended Items の表**（文ではないので、数に入れません。勧めとしては使いません。有無は DD 16.24.1 で見ました）:
  - Summoner's Rift の表で、今もあるもの: ドラン リング（1056）、体力ポーション（2003）、ロスト チャプター（3802）、フィンディッシュの古書（3108）、ソーサラー シューズ（3020）、モレロノミコン（3165）、ヴォイド スタッフ（3135）、ルーデン エコー（6655）、ゾーニャの砂時計（3157）、ラバドン デスキャップ（3089）、アークエンジェル スタッフ（3003）、バンシー ヴェール（3102）、ライアンドリーの仮面（6653。英語名「Liandry's Torment」）、コントロール ワード（2055）、ソーサリー エリクサー（2139）。
  - 名前が変わったもの: Boots of Speed は、SR では ブーツ（1001。英語名「Boots」）です。
  - 無いもの: Warding Totem（日本語名見つからず）。今のトリンケットは ステルス ワード（3340）です。
  - Item Usage の文に出るアイテムで、今もあるもの: リーライ クリスタル セプター（3116）、ロッド オブ エイジス（6657）、女神の涙（3070）、マナムネ（3004）、ムラマナ（3042。マナムネから変わり、直接は買えない）、リッチ ベイン（3100）、アイオニア ブーツ（3158）、アビサル マスク（8020）、ガーディアン エンジェル（3026）。
  - DD の Howling Abyss（マップ 12）の印: コントロール ワード（2055）は false です。ガーディアン エンジェルは 3026 が false、773026 が true です。上のほかの ID は true です。
  - Twisted Treeline と Howling Abyss の表: 空です。

#### wiki: DD との違い
- E の射程: DD は 650 です。wiki は「700 • 800 • 1300」（扇 700、球 800、押された球の最大 1300）です。650 は、V3.13（「Range increased to 700 from 650.」）より前の値と同じです。DD の値が古いままの可能性があります（推測）。シートは wiki の値を使います。
- W の射程: DD は 925 です。wiki の掴む射程 925 と同じです。wiki には、投げる射程 950 と、探す範囲 500 もあります。
- パッシブの強化の条件: DD のパッシブの説明には、破片の数（40・60・80・100・120）がありません。
- DD のヒント: allytips「いずれかのスキルを、なるべく早くランク5にしよう。最大レベルに達したスキルには、強力な追加効果がつく。」と、enemytips「シンドラのスキルは、最大ランクに達すると追加効果が解放され、発動時の見た目も変化する。」は、V12.19 より前の形です。wiki は、破片の数で強くなります。
- パッシブの溜まり方: DD は「チャンピオンレベルの上昇および敵へのダメージによって」です。wiki は、スキルのランクを上げたとき（5 個）、敵へのスキルダメージ（1/2/3 個）、大型ミニオン（1 個）です。言い方の違いで、値の違いではありません。
- 難易度: DD は 8 です。wiki は「difficulty rating of 2」です。尺度が違うとみられます（推測）。
- 分類: DD のタグ「Mage」は、wiki の旧分類（Legacy class）と同じです。wiki の今のクラスは Burst です。
- 一致したもの: Q の CD 7・射程 800・コスト 40/45/50/55/60、W の CD 13/12/11/10/9・コスト 60/70/80/90/100、E の CD 17/16.5/16/15.5/15・コスト 60、R の CD 120/100/80・射程 675・コスト 100。
- 一致したもの（説明）: パッシブの強化の中身（Q はチャージが1増える、W は追加確定ダメージ、E は幅が広がりスロウ、R は体力の低い対象にとどめ）。
- DD のヒントと Strategy が同じもの: allytips「敵チャンピオンにはまず「ダークフォース」を命中させ、続けて「ダークスフィア」で追撃しよう。」は L103 と、enemytips「「闇の波導」はクールダウンが長い。」は L111 と、enemytips「早めにブーツを購入しよう」は L109 と同じ内容です。

#### 取得できなかった項目（wiki・シンドラ）
- スキルごとの ARAM の違い: 見つからず。どのスキルにも「ARAM differences」がありません（Arena はパッシブ、One for All は Q・R だけ）。
- スキルごとの Swiftplay の違い: 見つからず（記載なし）。情報欄の Swiftplay のタブも空です。
- ARAM: Mayhem の記載: 見つからず。
- V26.20〜V26.22・V26.24 の変更: 見つからず。この範囲の見出しは V26.23 だけです。
- ミニオンとモンスターへのダメージの増減: 見つからず。
- W で投げた対象が飛ぶ時間: 見つからず。
- E のノックバックで空中にいる時間: 見つからず。
- パッシブの「1 / 2 / 3」が切り替わるレベル: 本文に無し。HTML の data-top-values は「1;11;18」です（Lv1・11・18 で切り替わるとみられます（推測））。
- パッシブのマナの値が 20 個並ぶ理由: 見つからず。
- パッシブの上限「85」の意味: 見つからず。17回 × 5 個と同じ数です（推測）。
- W の掴む優先（近いもの優先か、球優先か）: 説明と注が食い違い、今の仕様は見つからず。
- W の確定ダメージの「(+ 1.14% AP)²」の意味: 説明が見つからず（魔力の2乗の項とみられます（推測））。
- R の「EFFECT RADIUS: 3000」の説明: 吹き出しの「Dark Sphere grab range」だけで、本文に無し。
- Strategy の Champion Spotlight: 埋め込みの動画で、見つからず（オフラインのため）。
- Strategy の Mastery Usage と、Twisted Treeline・Howling Abyss の推奨アイテム: 見つからず（空）。

### あなたの試合: シンドラ（`user_w45.py`）

- 入力
  - processed（12/12 19:08 の build_dataset。595試合）: SR は 12/12 18:21 開始の試合まで、メイヘムは 12/12 15:01 開始の試合まで。
  - processed に無い LCU の試合: 20試合（うちメイヘム 17試合。12/13 02:2x の fetch_lcu で入った試合を含む）。build_dataset.py の lcu_game_to_info() と process_game() で、メモリ上だけで同じ形に変換した（集計表には、まだ入っていない）。
  - あなたのメイヘム（リメイクを除く）: 158試合（12/13 02:00 開始の試合まで）。
- 勝率は Wilson の95%区間。10試合未満は（参考）。リメイク・Bot・練習・チュートリアルは勝率から除く。
- LCU の試合は、味方への回復・シールドと死亡時間が0、ポジションと challenges の列が空（CLAUDE.md）。ダメージ比率・被ダメ＋軽減の比率・KP は計算した値（dmg_share・tank_share・kp_calc）。
- **ほかのプレイヤーの節は、集計だけ**です（シートにも集計だけを書く。試合ごとの日時・相手の名前は書かない）。

#### シンドラを使った試合（全キュー。リメイク等も表に残す）
- 0試合（全キュー）

#### メイヘムの同じ試合の同クラスとの比べ（あなたの試合）
- メイヘムで使った試合なし

#### メイヘムで、あなた以外のシンドラ（あなたを除く両チーム。リメイクを除いた試合。集計だけ）
- （公開するメタメモでは、相手・味方にいたときのあなたのチームの勝敗と、3人未満の体の内訳・範囲・ビルド・オーグメントは載せていない。担当メモ 7章と同じ決まり。数え方は第34・35波と同じ）
- **人数と平均**: 10人。ダメージ比率の平均 **19.7%**、被ダメ＋軽減の比率の平均 13.8%（第34・35波と同じ定義）。
- 内訳: 味方 7人・相手 3人。
- ダメージ比率の範囲: 8.1%〜43.6%（中央値 18.0%）。
- そのシンドラたちの K/D/A の平均: 4.8 / 7.7 / 16.5、デス/10分の平均 5.40。
- 最終ビルドに入っていた人数（10人中。多い順の上位12。消耗品・靴も数えた）: ソーサラー シューズ 8人、ルーデン エコー 7人、ストームサージ 5人、シャドウフレイム 5人、ラバドン デスキャップ 4人、ヘクステック オルタネーター 3人、黒炎のトーチ 3人、ゾーニャの砂時計 2人、詰め替えポーション 2人、増魔の書 1人、ウーグレット ウィッチキャップ 1人、セラフ エンブレイス 1人
- うち、心の鋼 0人・ワーモグ アーマー 0人。
- オーグメントを選んでいた人数（10人中。多い順の上位12。勝率は出さない）: 魔法的思考 3人、連鎖反応 2人、ヘクステック ソウル 2人、パンとバター 2人、エウレカ 2人、狂気の化学者 1人、ウーグレット ウィッチキャップ 1人、素早さの追求 1人、精神の体現 1人、再帰 1人、ヤケドするぜ 1人、ピンボール 1人

#### シンドラに倒されたデス（deaths の killer がシンドラ）
- 全キュー 5回、うちメイヘム 1回（processed の deaths.csv と、タイムラインのある LCU の試合）。キュー別: スイフト 4回、メイヘム 1回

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
| シンドラ（`syndra`） | 遠隔・スキル型 | B（#61・勝率 50.69%・ピック率 5.15%） | B・#53・50.34%・6.06% | コア 同じ・完成品 同じ・靴 違う | 未所持・今週の無料ローテでもない（12/13 02:28 の取得）。これまでのクライアントの記録（保存した所持一覧の版）で無料ローテだったのは 11/24・11/29 の記録。値段 1575 BE / 790 RP（wiki） | DD 8 / wiki 2（1〜3） | 0試合 / 0試合 | 10人・19.7%（被ダメ＋軽減 13.8%） |

- **シンドラ**: シンドラは **B（#61・勝率 50.69%・ピック率 5.15%）**です（arammayhem。データ日 12/11）。遠隔シート 3-1 では「**交換（好みに合わない）**」の行にあります（11/23 は #53 B・無料ローテ。右の列: 攻略シート 6章（操作が難しい・アサシン・回復役・支援役））。DD の難易度は 8 です。判断は「交換（好みに合わない）」のままです（12/13 のあなたの回答）。Tier の決まりだけなら、今の B は「取ってよい」にあたります。

- **シンドラ**: 8-4 の下の「好みに合わない体」の表: 「| シンドラ | 3-1 で交換（好みに合わない） | 5 | 2 | #53 B・50.34% | 無料ローテ（11/24 に見た） |」。B で **5/6**、A で 2/6（メタメモの表: M1 ○・M2 ○・M3 ○・M4 — DD 8・M5 ○ 4/5・M6 ○）。好みに合わない体なので、並べ方には入っていない（点は参考）。

### 取得できなかった項目（第45波・シンドラ）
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
