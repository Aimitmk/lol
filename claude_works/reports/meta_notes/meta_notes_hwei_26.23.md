# メタメモ（フェイのメイヘム用シート。第45波）

作成日: 2026-12-13

| 項目 | 内容 |
|---|---|
| 目的 | 12/13 の依頼「ボリベア、ジグス、レル、ナサス、オレリアンソル、ユナラ、ジグス、エズリアル、ドレイブンのメイヘムのmd fileを作成してください。他にも遠距離である程度強いチャンピオンは含めてください」への調査です。12/13 のあなたの回答で、新しく10体のメイヘム用シートを1枚ずつ作りました（読み手はあなた。ボリベア・オレリオン・ソル・ドレイヴンは前のシートのまま）。このファイルはフェイの分です（ほかの遠隔（Tier B 以上でシートが無かった5体）の1体） |
| シート | [フェイ（メイヘム用）](../mayhem/cheatsheet_hwei_mayhem_26.23.md) |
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
| 2026-12-13 02:27:20 | https://arammayhem.com/build/hwei/ | 200 487,896 |
| 2026-12-13 02:28:11 | https://wiki.leagueoflegends.com/en-us/Hwei | 200 757,116 |
| 2026-12-13 02:28:14 | https://wiki.leagueoflegends.com/en-us/Hwei/Patch_history | 200 453,490 |
| 2026-12-13 02:28:16 | https://wiki.leagueoflegends.com/en-us/Hwei/Strategy | 404 |
| 2026-12-13 02:29:01 | https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem?action=raw | 200 68,358 |
| 2026-12-13 02:29:04 | https://wiki.leagueoflegends.com/en-us/Module:ChampionData/data?action=raw | 200 392,292 |
| 2026-12-13 02:29:06 | https://wiki.leagueoflegends.com/en-us/Module:MapChanges/data/aram?action=raw | 200 18,232 |
| 2026-12-13 02:29:09 | https://wiki.leagueoflegends.com/en-us/V26.24 | 200 318,666 |
| 2026-12-13 02:29:38 | https://arammayhem.com/augments/adapt/ | 200 155,495 |
| 2026-12-13 02:29:47 | https://arammayhem.com/augments/bees/ | 200 96,924 |
| 2026-12-13 02:29:52 | https://arammayhem.com/augments/back-to-basics/ | 200 169,611 |
| 2026-12-13 02:30:11 | https://arammayhem.com/augments/cruelty/ | 200 134,697 |
| 2026-12-13 02:30:25 | https://arammayhem.com/augments/erosion/ | 200 113,051 |
| 2026-12-13 02:30:33 | https://arammayhem.com/augments/eureka/ | 200 173,754 |
| 2026-12-13 02:31:00 | https://arammayhem.com/augments/homeguard/ | 200 117,081 |
| 2026-12-13 02:31:05 | https://arammayhem.com/augments/ice-cold/ | 200 128,752 |
| 2026-12-13 02:31:08 | https://arammayhem.com/augments/infernal-conduit/ | 200 134,335 |
| 2026-12-13 02:31:11 | https://arammayhem.com/augments/infinite-recursion/ | 200 171,242 |
| 2026-12-13 02:31:16 | https://arammayhem.com/augments/jeweled-gauntlet/ | 200 189,123 |
| 2026-12-13 02:31:30 | https://arammayhem.com/augments/magic-missile/ | 200 142,730 |
| 2026-12-13 02:31:44 | https://arammayhem.com/augments/phenomenal-evil/ | 200 136,650 |
| 2026-12-13 02:31:53 | https://arammayhem.com/augments/quest-wooglets-witchcap/ | 200 140,235 |
| 2026-12-13 02:32:02 | https://arammayhem.com/augments/recursion/ | 200 141,877 |
| 2026-12-13 02:32:13 | https://arammayhem.com/augments/shrink-engine/ | 200 170,280 |
| 2026-12-13 02:33:02 | https://arammayhem.com/augments/twin-fire/ | 200 109,225 |
| 2026-12-13 02:33:16 | https://arammayhem.com/augments/upgrade-zhonyas/ | 200 113,566 |
| 2026-12-13 02:33:21 | https://arammayhem.com/augments/warlock-juicebox/ | 200 104,989 |

- 読み取り（第44波の作業フォルダの写しを、このセッションの作業フォルダで直して使った）
  - arammayhem のティアリストとビルド: `aram_w45.py`（中身は `sites_parse.aram()`。ティアリストは見出しと173行が取れなければ止める）。
  - arammayhem のオーグメントの説明文: `aug_w45.py`（「← Back to Augments 名前 レア度 説明 Last updated」の並び。10体のページとコンボ欄に出た84個すべて）。
  - wiki: `wiki_text.py` で本文をテキストにし、エージェントが読んだ（指示書 `wiki_brief_w45.md`。WebFetch は使っていない）。
  - メイヘムの調整: `mayhem_overrides.py`。26.24 の変更: `digest_w45.py`（V26.24 のチャンプの節と ARAM: Mayhem の節）。
  - Data Dragon: 16.24.1 の DD のまとめ（`digest\dd\Hwei.md`・`_items.md`。第44波の作業フォルダで作ったもの）。
  - あなたの試合: `user_w45.py`（user_w35.py の写し）。自己テストは2つ（12/2 の processed で第34・35波の値が出ること、今の processed で集計表 13-2 のユナラ・ナサスの行が出ること）。

## 結果（第45波）

### arammayhem: ティアリスト
- 見出し: 「Updated for Patch 26.24 · Data updated: 2026-12-11」・173体（S+ 7体・S 19体・A 26体・B 17体・C 104体）。
- フェイ（Hwei）: Tier A・#47・勝率 52.56%・クラス Mage・順位の動き ▲2（ティアリストの行）。

### arammayhem: フェイ（26.24・データ日 2026-12-11。スクリプトで取得）
- **見出し**: A・#47（Rank Δ ▲2）・勝率 52.56%・ピック率 4.51%
- **オーグメント**（ページ上の評価・順位 / 全体の評価・順位 / 出現率）
  - プリズム: 獄炎路 A+#10 / A+#23 / 15.38%、エウレカ S-#4 / S#11 / 12.97%、ジュエル ガントレット S#3 / S#8 / 9.00%、無限再帰 S+#1 / S#5 / 6.95%、クエスト: ウーグレット ウィッチキャップ A+#8 / S-#20 / 5.07%、初志貫徹 S#2 / S#7 / 4.63%
  - ゴールド: 縮小エンジン S-#5 / S#6 / 14.26%、ブンブン！ S#2 / S+#2 / 12.82%、大魔導師のジュースボックス S-#9 / S-#14 / 12.46%、マジックミサイル A#16 / A#45 / 11.58%、再帰 S-#6 / S#9 / 10.95%、偉大なる悪 A+#11 / S-#21 / 9.38%
  - シルバー: 変力装置 S-#3 / A+#24 / 9.06%、結氷 B+#16 / A-#60 / 8.74%、ツインファイア A+#8 / A+#35 / 7.62%、ホームガード S#2 / S-#19 / 7.57%、ゾーニャ アップグレード A-#13 / A#46 / 5.38%、浸食 A#10 / A#38 / 5.07%
- **コンボ欄**（1件。説明は英語の原文）: Cruelty（A・Strong）「EE pulling multiple targets makes one enemy take multiple Cruelty procs.」
- **スキル**（最大にする順。ピック率 / 勝率）: Q＞E＞W 40.03% / 52.28%、Q＞W＞E 25.38% / 51.92%、E＞Q＞W 12.33% / 51.48%
- **スタート**（ピック率 / 勝率）: 女神の涙 → ガーディアン オーブ 3.27% / 53.61%、増魔の書 → ガーディアン オーブ 1.64% / 54.11%、ロスト チャプター 32.00% / 52.95%、運命の灰 → 女神の涙 5.42% / 53.04%、詰め替えポーション → ロスト チャプター 13.72% / 51.43%
- **靴**: ソーサラー シューズ 37.11% / 49.93%、アイオニア ブーツ 6.97% / 49.87%、スイフトネス ブーツ 1.04% / 52.25%
- **コア上位5**: 黒炎のトーチ → ライアンドリーの仮面 → シャドウフレイム（25.01% / 53.16%）、黒炎のトーチ → ライアンドリーの仮面 → ラバドン デスキャップ（6.74% / 57.10%）、黒炎のトーチ → シャドウフレイム → ラバドン デスキャップ（3.34% / 51.68%）、黒炎のトーチ → ライアンドリーの仮面 → リーライ クリスタル セプター（2.75% / 52.07%）、ルーデン エコー → シャドウフレイム → ラバドン デスキャップ（2.59% / 49.18%）
- **完成品の上位5**: 黒炎のトーチ（77.55% / 55.09%）、ライアンドリーの仮面（75.48% / 54.27%）、シャドウフレイム（62.29% / 51.57%）、ラバドン デスキャップ（47.61% / 51.27%）、ヴォイド スタッフ（23.33% / 49.70%）
- **ページの履歴**（Stats history のスナップショット。日付はスナップショットの日。48件のうち 11/10 以降）

| スナップショット | パッチ | Tier・順位 | 勝率 | ピック率 |
|---|---|---|---|---|
| 2026-11-10 | 26.22 | A・#49 | 52.32% | 4.68% |
| 2026-11-12 | 26.22 | A・#50 | 52.34% | 4.64% |
| 2026-11-13 | 26.22 | A・#51 | 52.33% | 4.62% |
| 2026-11-14 | 26.22 | A・#51 | 52.36% | 4.60% |
| 2026-11-15 | 26.22 | A・#51 | 52.39% | 4.58% |
| 2026-11-16 | 26.22 | A・#52 | 52.40% | 4.57% |
| 2026-11-17 | 26.22 | A・#52 | 52.40% | 4.56% |
| 2026-11-18 | 26.22 | A・#51 | 52.40% | 4.55% |
| 2026-11-19 | 26.22 | A・#51 | 52.40% | 4.54% |
| 2026-11-20 | 26.22 | A・#47 | 52.88% | 4.52% |
| 2026-11-21 | 26.23 | B・#55 | 52.23% | 4.34% |
| 2026-11-23 | 26.23 | B・#58 | 51.98% | 4.30% |
| 2026-11-24 | 26.23 | B・#59 | 51.87% | 4.24% |
| 2026-11-25 | 26.23 | B・#59 | 51.94% | 4.22% |
| 2026-11-27 | 26.23 | B・#58 | 52.13% | 4.21% |
| 2026-11-28 | 26.23 | B・#58 | 52.14% | 4.26% |
| 2026-11-29 | 26.23 | B・#59 | 52.16% | 4.32% |
| 2026-11-30 | 26.23 | B・#59 | 52.18% | 4.37% |
| 2026-12-02 | 26.23 | B・#59 | 52.18% | 4.42% |
| 2026-12-03 | 26.23 | B・#55 | 52.20% | 4.44% |
| 2026-12-05 | 26.23 | B・#55 | 52.20% | 4.45% |
| 2026-12-06 | 26.23 | B・#53 | 52.21% | 4.46% |
| 2026-12-07 | 26.23 | B・#53 | 52.23% | 4.47% |
| 2026-12-10 | 26.23 | B・#56 | 52.26% | 4.47% |
| 2026-12-11 | 26.23 | A・#49 | 52.50% | 4.48% |
| 2026-12-12 | 26.24 | A・#47 | 52.56% | 4.51% |
- スナップショットの日付は、データ日の翌日とみられます（第30波と同じ見方。推測）。

### 11/29 の値（第34波のメタメモ）との比べ

| 体 | 11/29（Tier・順位・勝率・ピック率） | 12/11 | コアの1番目（11/29 → 12/11） | コア5行が同じ | 完成品5行が同じ | 靴3行が同じ |
|---|---|---|---|---|---|---|
| フェイ | B・#59・52.18%・4.37% | A・#47・52.56%・4.51% | 黒炎のトーチ → ライアンドリーの仮面 → シャドウフレイム（25.01% / 53.16%） → 黒炎のトーチ → ライアンドリーの仮面 → シャドウフレイム（25.01% / 53.16%） | 同じ | 同じ | 違う |
- 「同じ」は、名前・ピック率・勝率が小数まで同じこと。コアと完成品の表が同じなら、サイトの表が更新されていない可能性があります（第44波のケイルと同じ見方）。

### arammayhem: オーグメントの効果（フェイのページに出た18個）
- 出どころ: 今回取ったオーグメントのページ（12/13 02:3x。ページの「Last updated」は表示のまま）。英語の説明文のまま。
- オーグメントの勝率は載せない（Riot の開発者ポリシー）。

| レア度 | 日本語名 | 英語名 | ページ上の評価・順位 / 全体の評価・順位 / 出現率 | 説明文（出どころ） |
|---|---|---|---|---|
| プリズム | 獄炎路 | Infernal Conduit | A+#10 / A+#23 / 15.38% | Your Abilities apply an infinitely stacking Burn, dealing 2 to 20 (+ 2.8% bonus AD) (+ 1.2% AP) magic damage per second for 3 seconds. All your Burn effects lower your basic Ability Cooldowns by 0.08 seconds when they damage enemy champions.（オーグメントのページ。サイトの全体 A+ #46・ピック率 21.30%・更新 Dec 12, 2026） |
| プリズム | エウレカ | Eureka | S-#4 / S#11 / 12.97% | Gain ability haste equal to 30% AP.（オーグメントのページ。サイトの全体 S #15・ピック率 45.22%・更新 Dec 12, 2026） |
| プリズム | ジュエル ガントレット | Jeweled Gauntlet | S#3 / S#8 / 9.0% | Your abilities can now critically strike for (145% + bonus critical damage) damage. Additionally, gain 25% (+ 4.5% per 100 AP) critical strike chance. If both Jeweled Gauntlet and Vulnerability are equipped, only rolls the critical strike chance of the augment that has the higher critical damage (or either if equal).（オーグメントのページ。サイトの全体 S #12・ピック率 59.75%・更新 Dec 12, 2026） |
| プリズム | 無限再帰 | Infinite Recursion | S+#1 / S#5 / 6.95% | Gain 60 ability haste, increased by 3 each time you score a champion takedown.（オーグメントのページ。サイトの全体 S+ #6・ピック率 35.86%・更新 Dec 12, 2026） |
| プリズム | クエスト: ウーグレット ウィッチキャップ | Quest: Wooglet's Witchcap | A+#8 / S-#20 / 5.07% | Gain a Needlessly Large Rod. Quest: Obtain Rabadon's Deathcap and Zhonya's Hourglass. Reward: Upon completing your Quest, convert the items you obtained for the quest into Wooglet's Witchcap.（オーグメントのページ。サイトの全体 S- #38・ピック率 19.36%・更新 Dec 12, 2026） |
| プリズム | 初志貫徹 | Back To Basics | S#2 / S#7 / 4.63% | Your champion abilities deal 35% increased damage and you gain 70 ability haste and 35% increased healing and shielding from all sources, but your ultimate ability is permanently sealed.（オーグメントのページ。サイトの全体 S #11・ピック率 31.81%・更新 Dec 12, 2026） |
| ゴールド | 縮小エンジン | Shrink Engine | S-#5 / S#6 / 14.26% | Scoring a champion takedown generates a stack, stacking infinitely. For each stack, gain 10 ability haste and 2% bonus movement speed, and reduce your size by 4%. Lose 65% of stacks on death. Size reduction is capped at 80% (20 stacks).（オーグメントのページ。サイトの全体 S #9・ピック率 50.02%・更新 Dec 12, 2026） |
| ゴールド | ブンブン！ | BEES!!! | S#2 / S+#2 / 12.82% | Your abilities occasionally fling an exploding beehive at your enemies that deals damage, slows, and applies On-Hit effects.（オーグメントのページ。サイトの全体 S+ #2・ピック率 54.93%・更新 Dec 12, 2026） |
| ゴールド | 大魔導師のジュースボックス | Warlock Juicebox | S-#9 / S-#14 / 12.46% | Gain the required number of Omnivamp.（オーグメントのページ。サイトの全体 S #22・ピック率 35.67%・更新 Dec 12, 2026） |
| ゴールド | マジックミサイル | Magic Missile | A#16 / A#45 / 11.58% | Dealing damage to an enemy champion with an ability within 1000 units fires 3 missiles at them that each deal true damage equal to 0.33% of the target's maximum health, increased to up to 1% based on distance travelled. This effect can only trigger once every 6 seconds from the same cast.（オーグメントのページ。サイトの全体 A #92・ピック率 21.58%・更新 Dec 12, 2026） |
| ゴールド | 再帰 | Recursion | S-#6 / S#9 / 10.95% | Grants 60 ability haste.（オーグメントのページ。サイトの全体 S #13・ピック率 53.57%・更新 Dec 12, 2026） |
| ゴールド | 偉大なる悪 | Phenomenal Evil | A+#11 / S-#21 / 9.38% | Gain Phenomenal Evil Power. Phenomenal Evil Power: Generate a permanent stack of Phenomenal Evil each time you damage an enemy champion with ability damage. This effect cannot trigger more than once every second globally and once every 3 seconds from the same cast instance. For each stack, gain 1 ability power. If this is your second augment, start with 40 Phenomenal Evil stacks, granting you 40 ability power.（オーグメントのページ。サイトの全体 S- #40・ピック率 26.07%・更新 Dec 12, 2026） |
| シルバー | 変力装置 | ADAPt | S-#3 / A+#24 / 9.06% | Convert all of your bonus attack damage into ability power at a rate of 1 ability power per 0.6 bonus attack damage. Additionally, increase your ability power by 15%.（オーグメントのページ。サイトの全体 A+ #48・ピック率 38.02%・更新 Dec 12, 2026） |
| シルバー | 結氷 | Ice Cold | B+#16 / A-#60 / 8.74% | Your slowing effects reduce the movement speed of targets by an additional 100.（オーグメントのページ。サイトの全体 A- #124・ピック率 19.37%・更新 Dec 12, 2026） |
| シルバー | ツインファイア | Twin Fire | A+#8 / A+#35 / 7.62% | Damaging abilities launch 1 (+ 1 per 33.33% critical strike chance) firecracker missiles at the target that each deal 10 to 30 (+ 7% bonus AD) (+ 7% AP) magic damage (5 second cooldown). Additionally, gain 25% critical strike chance.（オーグメントのページ。サイトの全体 A #73・ピック率 31.27%・更新 Dec 12, 2026） |
| シルバー | ホームガード | Homeguard | S#2 / S-#19 / 7.57% | Gain 100% bonus movement speed. This bonus is lost for 3 seconds after taking damage from champions.（オーグメントのページ。サイトの全体 S- #36・ピック率 25.38%・更新 Dec 12, 2026） |
| シルバー | ゾーニャ アップグレード | Upgrade Zhonya's | A-#13 / A#46 / 5.38% | Upgrades Seeker's Armguard, Wooglet's Witchcap, and Zhonya's Hourglass, empowering Stasis to allow you to move during its active effect and granting 50% bonus movement speed during Stasis. Additionally, the cooldown of Zhonya's Hourglass Stasis is reduced to 45 seconds.（オーグメントのページ。サイトの全体 A #97・ピック率 19.09%・更新 Dec 12, 2026） |
| シルバー | 浸食 | Erosion | A#10 / A#38 / 5.07% | Each instance of damage dealt to an enemy reduces their armor and magic resistance by 1.5% for 4 seconds, stacking up to 20 times for a total of 30% resistances reduction.（オーグメントのページ。サイトの全体 A #83・ピック率 18.78%・更新 Dec 12, 2026） |

### arammayhem: コンボ欄
- Cruelty（A・Strong）: 「EE pulling multiple targets makes one enemy take multiple Cruelty procs.」
- コンボ欄にだけ出るオーグメント（冷酷な一撃。このチャンプのページの表に無いので、ページ上の評価と出現率は無い）の効果: Immobilizing or grounding an enemy champion summons a comet above them that lands at their current location after 1 second, dealing 50 to 150 (+ 40% AP) (+ 4% of your maximum health) magic damage to enemies within the area (6 second cooldown per target per cast instance).（オーグメントのページ。サイトの全体 B+ #154・ピック率 9.22%・更新 Dec 12, 2026）

### メイヘムの調整（wiki。12/13 02:2x の保存）
- 出典: [ARAM: Mayhem](https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem) の「List of mode overrides」と、Module:ChampionData の aram の値（`mayhem_overrides.py`）。
- メイヘムの調整＝ARAM の調整に、メイヘムの上乗せを重ねたもの。メイヘムの表の「changed to X from Y」の Y は ARAM の値（X がメイヘムでの値）。

| チャンプ | ARAM の調整（Module の aram） | メイヘムの表（原文） | wiki の Last changed（Module。チャンプ全体の最後の変更で、ARAM の値の変更の日ではない） |
|---|---|---|---|
| フェイ（Hwei） | 与えるダメージ −5% | スキル: General * Abilities' damage to minions increased to 100% from 60%. | V26.12 |
- wiki のページの編集者の注記（原文）: 「In the table below, assume the fork date of the in-game table to be 25.17, per the latest observations」。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとみられ、今の ARAM の値と同じとは限りません（第30波と同じ）。
- 同じページの「Health relic」の行（原文の要約）: 範囲の回復は、減った体力の22%（通常は16%）。マナの回復も、減ったマナの22%（通常は16%）（第30波と同じ）。

### wiki: ARAM の調整の元のデータ（Module:MapChanges/data/aram。12/13 02:2x の保存）
```
["Hwei Signature of the Visionary"] = [=[
    * Deals 80% damage to minions (60% total).
    ]=],
["Hwei Devastating Fire"] = [=[
    * Deals 80% damage to minions (60% total).
    ]=],
["Hwei Severing Bolt"] = [=[
    * Dealt 80% damage to minions (60% total).
    ]=],
["Hwei Molten Fissure"] = [=[
    * Deals 80% damage to minions (60% total).
    ]=],
["Hwei Stirring Lights"] = [=[
    * Deals 80% damage to minions (60% total).
    ]=],
["Hwei Grim Visage"] = [=[
    * Deals 80% damage to minions (60% total).
    ]=],
["Hwei Gaze of the Abyss"] = [=[
    * Deals 80% damage to minions (60% total).
    ]=],
["Hwei Crushing Maw"] = [=[
    * Deals 80% damage to minions (60% total).
    ]=],
["Hwei Spiraling Despair"] = [=[
    * Deals 80% damage to minions (60% total).
    ]=],
```

### 26.24 の変更（wiki V26.24。`digest_w45.py`）
- フェイ（Hwei）: 調整なし（Champions の節に名前が無い）
- ARAM: Mayhem のオーグメントの変更9個のうち、フェイのページに出ているもの: 無し

### Data Dragon 16.24.1: スキル説明とヒント（DD のまとめ）

#### フェイ（Hwei・id Hwei・key 910）

- 称号: 夢想家 / タグ: Mage, Support / 難易度: 9 / リソース: マナ
- P 夢想家の銘（Signature of the Visionary）: スキルで敵チャンピオンにダメージを与えると、最後の仕上げとなるサインを施せるよう、対象を下塗りする。 2つ目の攻撃スキルを敵に命中させるとサインが完成し、対象の足元に残る。少しするとサインは爆発し、範囲内のすべての敵に魔法ダメージを与える。
- Q 題材: 厄災（Subject: Disaster）: CD 10/9/8/7/6 / 射程 0 / コスト 80/90/100/110/120 / 終わりなき厄災を思い描き、壊滅的な一撃を描く力を得る。 このスキルは、フェイのスキルを攻撃スキル「荒廃の炎」、「断ち切る稲妻」、「沸き立つ大地」に置き換える。
- W 題材: 静謐（Subject: Serenity）: CD 18/17.5/17/16.5/16 / 射程 0 / コスト 90/95/100/105/110 / 終わりなき静穏を思い描き、爽快な作品を描く力を得る。 このスキルは、フェイのスキルを補助系スキル「流るる蒼」、「内省の泉」、「迸る光彩」に置き換える。
- E 題材: 苦悩（Subject: Torment）: CD 12/11.5/11/10.5/10 / 射程 0 / コスト 50/55/60/65/70 / 終わりなき苦悩を思い描き、支配欲に満ちた表情を描く力を得る。 このスキルは、フェイのスキルを行動妨害スキル「恐怖の形相」、「深淵の眼差し」、「粉砕の牙」に置き換える。
- R 絶望の渦（Spiraling Despair）: CD 120/100/80 / 射程 1300 / コスト 100 / 純粋なる絶望のビジョンを描く。最初に命中した敵チャンピオンが拡大する絵画の中心となり、周囲の敵にスロウ効果とダメージを与える。ビジョンは最大サイズに達するか、最初に命中したチャンピオンがデスすると爆発する。
- allytips（味方向け）:
  - 冷静になって、呼吸を整え、集中しよう。
  - 一筆一筆に、正確さと計画性が求められる。
- enemytips（敵向け）:
  - フェイは敵の位置を予測して立ち回る必要があり、スキルを即座に発動できないので、相手にするときは奇襲が有効だ。
  - フェイの強力な稲妻は発生までに時間がかかるが、こちらが孤立していた、または移動不能効果を受けていた場合、より多くのダメージを受けてしまう。
  - フェイに対しては、「苦悩」スキル発動直後を狙って猛攻を仕掛けよう。

### Data Dragon 16.24.1: アイテムの説明（フェイの表と、あなたの最終ビルド、ほかのプレイヤーの最終ビルドに出たもの。SR の行）
- 出典: DD のまとめ（`_items.md`。HTML を除いた説明）。値が空になっている所は、DD の説明文に数値が入っていないものです。

- **黒炎のトーチ**（Blackfire Torch・2503・2800G）: 魔力80 マナ600 スキルヘイスト20 悪意の炎 ダメージスキルが3秒間、の追加魔法ダメージを与える。 黒炎 「悪意の炎」の影響を受けた敵チャンピオン、エピックモンスター、大型モンスター1体ごとに、魔力が4%増加する。
- **ライアンドリーの仮面**（Liandry's Torment・6653・3000G）: 魔力60 体力300 苦悶 ダメージスキルが敵を燃やし、3秒間、最大体力の2%の魔法ダメージを毎秒与える。 重苦 敵チャンピオンと戦闘状態の間、与えるダメージが毎秒2%(最大6%)増加する。
- **シャドウフレイム**（Shadowflame・4645・3200G）: 魔力110 魔法防御貫通15 シンダーブルーム 体力が40%未満の敵に対する魔法ダメージおよび確定ダメージがクリティカルとなり、ダメージが20%増加する。
- **ラバドン デスキャップ**（Rabadon's Deathcap・3089・3500G）: 魔力130 マジカルオーパス 合計魔力を30%増加させる。
- **リーライ クリスタル セプター**（Rylai's Crystal Scepter・3116・2600G）: 魔力65 体力400 ライムフロスト 攻撃スキルが、敵に1秒間30%のスロウ効果を与える。
- **ルーデン エコー**（Luden's Echo・6655・2750G）: 魔力100 マナ600 スキルヘイスト10 エコー ダメージスキルが6発のエコーを放ち、対象と周囲の敵に追加魔法ダメージを与える。残りのエコーはメインの対象に向かって放たれ、20%のダメージを与える。
- **ヴォイド スタッフ**（Void Staff・3135・3000G）: 魔力95 魔法防御貫通40%
- **ソーサラー シューズ**（Sorcerer's Shoes・3020・1100G）: 魔法防御貫通12 移動速度45
- **アイオニア ブーツ**（Ionian Boots of Lucidity・3158・900G）: スキルヘイスト10 移動速度45 アイオニアン・インサイト 10のサモナースペルヘイストを獲得する。
- **スイフトネス ブーツ**（Boots of Swiftness・3009・1000G）: 移動速度55 俊足 スロウ効果が25%低下する。
- **女神の涙**（Tear of the Goddess・3070・400G）: マナ240 マナフロー (8秒、最大4チャージ) スキルが命中すると最大マナが3(相手がチャンピオンの場合は2倍)増加する。最大360。 手助け 通常攻撃がミニオンに5の物理ダメージを追加で与える。
- **ガーディアン オーブ**（Guardian's Orb・3112・950G）: 魔力50 体力150 治癒: 5秒ごとに、マナを10回復する。マナを獲得できない場合は、代わりに体力を15回復する。
- **増魔の書**（Amplifying Tome・1052・400G）: 魔力20
- **ロスト チャプター**（Lost Chapter・3802・1200G）: 魔力40 マナ300 スキルヘイスト10 啓発 レベルアップすると最大マナの20%を3秒かけて回復する。
- **運命の灰**（Fated Ashes・2508・900G）: 魔力30 発火 ダメージスキルが3秒間かけて15の追加魔法ダメージを与える。 モンスターには追加で45の魔法ダメージを与える。
- **詰め替えポーション**（Refillable Potion・2031・150G）: 発動効果(チャージ2回) 体力を12秒間かけて100回復する。 ショップを訪れるとチャージが補充される。
- **ストームサージ**（Stormsurge・4646・2800G）: 魔力90 魔法防御貫通15 移動速度6% ストームレイダー チャンピオンに対して、2.5秒以内にその最大体力の25%にあたるダメージを与えると、対象に「スコール」を付与する。 スコール 2秒後、の魔法ダメージを与える。「スコール」が発動する前に対象が倒されると、周囲の敵にダメージを与える。
- **ムダニ デカイ ロッド**（Needlessly Large Rod・1058・1200G）: 魔力65
- **枯死の宝石**（Blighting Jewel・4630・1100G）: 魔力25 魔法防御貫通13%
- **クリプトブルーム**（Cryptbloom・3137・3000G）: 魔力75 魔法防御貫通30% スキルヘイスト20 死から命へ 自身がダメージを与えたチャンピオンが3秒以内に倒されると、その残骸から新星が発生する。この新星は体力を回復する。
- **エーテル ウィスプ**（Aether Wisp・3113・900G）: 魔力30 移動速度4%

**材料（Data Dragon 16.24.1 の item.json の `from`。コアに出た完成品）**

- 黒炎のトーチ（2,800G） ＝ ロスト チャプター ＋ 運命の灰
- ライアンドリーの仮面（3,000G） ＝ 悲愴な仮面 ＋ 運命の灰
- シャドウフレイム（3,200G） ＝ ヘクステック オルタネーター ＋ ムダニ デカイ ロッド
- ラバドン デスキャップ（3,500G） ＝ ムダニ デカイ ロッド ＋ ムダニ デカイ ロッド
- リーライ クリスタル セプター（2,600G） ＝ ブラスティング ワンド ＋ ジャイアント ベルト ＋ 増魔の書
- ルーデン エコー（2,750G） ＝ ロスト チャプター ＋ ヘクステック オルタネーター

### wiki: フェイ（エージェントの読み取り。`research\hwei_wiki.md` をそのまま入れた）
#### wiki: フェイのスキル（情報欄の「Last changed」は V26.12）
- **スキルの構成と操作の手数**（フェイだけの仕組み）:
  - Q・W・E は「題材（Subject）」です。押すと「気分（mood）」に入り、その題材の3つの呪文と「Wash Brush」が使えるようになります（原文「Hwei enters a disastrous mood, gaining access to its abilities as well as Wash Brush. He will exit the mood upon casting any of them.」）。
  - 呪文は9つです。wiki の表記は QQ・QW・QE・WQ・WW・WE・EQ・EW・EE です（題材のキー → 呪文のキー）。
  - 呪文1つに、キーを2回押します（QQ などの表記から。「2回押す」という文は、ページにありません）。
  - Wash Brush の表記は QR・WR・ER です（原文「Toggle - QR, WR, ER」）。気分に入るキー（Q・W・E）と、抜けるキー（R）の並びです。気分に入った後に抜けるのは、R の1回です（表記から）。
  - R は、気分に入っていないときだけ使えます（原文「Spiraling Despair can only be cast if Hwei has not entered a mood.」）。キーは1回です。
  - Trivia の原文: 「Hwei is currently the champion with the largest number of abilities in League of Legends: 11 when excluding his subject selection spells, and 15 when including them.」
  - コストと CD は、題材（Q・W・E）の欄にだけあります。9つの呪文の欄には、コストと CD の欄がありません。
  - 題材のコストのツールチップは「Consumes upon using a basic ability」、CD のツールチップは「Starts upon using a basic ability」です（HTML。テキストの変換では落ちていた）。
  - つまり、気分に入っただけでは、マナも CD も使いません。呪文を使ったときに、その題材のコストを払い、題材の CD が始まります（ツールチップから）。
  - 同じ題材の3つの呪文は、題材の CD を1つ分け合います（欄の構成、ツールチップ、「He will exit the mood upon casting any of them.」から。「share」の語での明記はありません）。
  - 別の題材どうしは、CD を分け合いません。V14.5「Bug Fix: Subjects no longer sometimes share the cooldown of the last used basic spell.」があります。
  - Wash Brush: コストも CD も使わずに、気分を抜けます（原文「Hwei exits his current mood without incurring its ability cost or cooldown, toggling it off.」）。欄の値は「CAST TIME: none」だけです。
  - Wash Brush は、気分に入っているときだけ使えます。詠唱を止める行動妨害を受けている間も使えます（原文「Wash Brush can only be cast if Hwei has entered a mood, and can be used while affected by cast-inhibiting crowd control.」）。
  - 気分に入っている間は、その題材のランクを上げられません（原文「Hwei cannot rank up this ability while he is in a mood.」。Q・W・E の注記に1つずつ）。
  - 題材の切り替えは、スキルの使用として数えません。Spellblade（日本語名見つからず）などの「スキルを使ったとき」の効果は出ません（原文「Toggled abilities do not count as ability activations for the purposes of on-cast effects such as Spellblade」）。
  - 日本語名: 9つの呪文の日本語名は、DD の Q・W・E の説明に、並びだけで出ます（例: Q「攻撃スキル「荒廃の炎」、「断ち切る稲妻」、「沸き立つ大地」に置き換える」）。wiki の並び（QQ・QW・QE など）と同じ順で対応させました。Wash Brush の日本語名は見つからず（DD に無い）。
- **パッシブ**（Signature of the Visionary）: 日本語名は「夢想家の銘」です（DD）。
  - 欄の値: 「EFFECT RADIUS: 285」（端から）だけです。ツールチップは「Center of marked champion to edge of other units」です。
  - 印: ダメージを与えるスキルが当たった敵に、4秒の印を付けます（原文「Hwei's damaging abilities mark enemies hit for 4 seconds.」）。
  - 爆発: 印の付いた敵に、続けてダメージを与えるスキルを当てると、印を消費します。0.85秒後に、足元が爆発します（原文「Subsequent damaging abilities against marked targets consume the mark to create an explosion beneath them, dealing 40 – 285 (based on level) (+ 35% AP) bonus magic damage to enemies in the area after a 0.85-second delay.」）。
  - 短い説明の原文は「Damaging them with a different ability consumes the mark」です（「別のスキル」）。詳しい説明は「Subsequent damaging abilities」です。両方を記録します。
  - 同じ詠唱（cast instance）では、印を付けて、そのまま消費することはできません。迸る光彩（WE）で強化されていても同じです（原文「The mark cannot be triggered from the same cast instance of an ability, even if the triggering ability was empowered by Stirring Lights.」）。
  - ダメージ: 40〜285（レベルで上がる）（＋魔力の35%）の魔法ダメージです。範囲内の敵すべてに当たります。
  - レベルごとの値（HTML のツールチップ）: Lv1 40、Lv2 54.41、Lv3 68.82、Lv4 83.24、Lv5 97.65、Lv6 112.06、Lv7 126.47、Lv8 140.88、Lv9 155.29、Lv10 169.71、Lv11 184.12、Lv12 198.53、Lv13 212.94、Lv14 227.35、Lv15 241.76、Lv16 256.18、Lv17 270.59、Lv18 285 です。
  - 同じツールチップに、Lv19 以降の値も続きます（Lv19 299.41 …、最後は 616.47）。どのモードの値かは書かれていません。
  - 位置: 爆発は、消費したスキルが当たったときに敵がいた場所で起きます。0.85秒の間に、敵は範囲から逃げられます（原文「the explosion is at the location of where they were hit, not where they are at the end of the delay.」「The target who had their mark consumed is able to escape the area of the explosion within the delay period.」）。
  - 重なり: 複数の爆発が、同時に同じ敵に当たります（原文「Enemies can be damaged by multiple explosions at once.」）。
  - スペルシールド: 印・消費・爆発のどれも防がれます（原文「Spell shield will block both the mark and its consumption as well as the detonation.」）。
  - 表示: 範囲の表示が、実際に当たる範囲より小さく出ます。意図しない動き（bug）と書かれています（原文「The indicator for the effect telegraphs an unusually smaller radius than it actually hits.」。HTML のツールチップ「This is not intended.」。テキストの変換では「(bug)」が落ちていた）。
  - 照合: 40〜285 は V26.08「Base damage increased to 40 – 285 (based on level) from 35 – 230 (based on level).」と一致します。35% は V25.18「AP ratio increased to 35% AP from 30% AP.」と一致します。4秒・0.85秒・285 は、V13.24 の追加時の説明（Patch_history）と一致します。
  - 味方に使える: いいえ（「Affects: Self, Enemies」）。
- **Q**（Subject: Disaster）: 日本語名は「題材: 厄災」です（DD）。
  - 欄の値: コスト マナ 80/90/100/110/120、クールダウン 10/9/8/7/6 秒、詠唱 なし（「CAST TIME: none」）です。
  - 照合: コストは V13.24（12月7日のホットフィックス）「Mana cost reduced to 80 / 90 / 100 / 110 / 120 from 100 / 105 / 110 / 115 / 120.」と DD に一致します。CD は、欄・Patch_history のページ末尾のツールチップ・V13.24 の追加時・DD で一致します。
  - **QQ**（Devastating Fire）: 日本語名は「荒廃の炎」です（DD の並びから）。
    - 欄の値: 詠唱 0.25秒、射程 800（中心から）・1075（端から）、爆発の範囲 175（端から）、幅 140（端から）、速度 2000 です。
    - 1075 のツールチップは「Range + explosion at end that is located 100 units past the missile end position」です。800＋100＋175＝1075 です（計算で確認）。175 のツールチップは「Explosion at end」です。
    - 発動: 指定した方向に火の玉を投げます。最初に当たった敵か、最大の射程で爆発し、周りの敵すべてに魔法ダメージを与えます（原文「explodes upon colliding with the first enemy or reaching maximum range, dealing magic damage to all nearby enemies.」）。
    - ダメージ: 50/80/110/140/170（＋魔力の80%）（＋対象の最大体力の 3/4/5/6/7%）です。最大体力の分は、モンスターには 250 までです。
    - 照合: 基本ダメージは V14.21「Base damage reduced to 50 / 80 / 110 / 140 / 170 from 60 / 90 / 120 / 150 / 180.」と一致します。80% は V26.12「AP ratio increased to 80% AP from 70% AP.」と一致します。3/4/5/6/7% は V14.11 と一致します。射程 800・速度 2000・詠唱 0.25秒は、V13.24 の追加時と一致します。
    - 1か所だけ: 1075・爆発の範囲 175・幅 140 です。
    - 撃つ位置: 詠唱が終わったときの位置から撃ちます。
    - 防がれるもの: スペルシールドと、飛び道具を止めるスキル（ヤスオ・ブラウム・サミーラ・メル）に防がれます（「Projectile: Blocked」）。
    - 味方に使える: いいえ（「Affects: Enemies」）。
  - **QW**（Severing Bolt）: 日本語名は「断ち切る稲妻」です（DD の並びから）。
    - 欄の値: 詠唱 0.5秒、射程 1900（TARGET RANGE）、効果範囲 225 です。
    - 発動: 指定した地点に、1秒後に雷が落ちます。範囲内の敵に魔法ダメージです（原文「strike at the target location after 1 second」）。「1 second」のツールチップは「From start of cast time」です（詠唱の開始から1秒）。
    - ダメージ: 60/85/110/135/160（＋魔力の30%）です。
    - 追加の条件: 短い説明は「Isolated or immobilized enemies are dealt increased damage based on their missing health.」です。詳しい説明は「If Severing Bolt hits only one enemy or immobilized enemies, it deals increased damage based on the target's missing health.」です（「孤立」＝1人だけに当たったとき）。
    - 倍率: 欄の名前は「Maximum Damage Increase」で、値は 200/237.5/275/312.5/350% です。注記では、これは合計の倍率です（原文「The list below shows the total damage multiplier at various thresholds as a percentage of the base/non-increased damage.」「Rank 1: 100% – 200%」…「Rank 5: 100% – 350%」）。
    - 倍率は、対象の失った体力で決まります。HTML のツールチップでは、失った体力 0% で 100%、10% ごとに同じ幅で増え、100% で最大です（例: ランク5は 100%・125%・150% … 350%）。
    - 体力が満タンの敵には、1人だけに当たっても、倍率は 100% です（ツールチップの値から）。
    - 最大ダメージ（「Maximum Damage」）: 120/201.875/302.5/421.875/560（＋魔力の 60/71.25/82.5/93.75/105%）です。基本値×倍率と一致します（計算で確認。例: 160×3.5＝560、30%×3.5＝105%）。
    - 追加分は、モンスターには 300 までです。
    - ミニオンと非エピックのモンスターには 50% です（原文「Severing Bolt deals 50% damage to minions and non-epic monsters.」）。
    - 照合: 基本ダメージは V25.04「Base damage reduced to 60 / 85 / 110 / 135 / 160 from 80 / 100 / 120 / 140 / 160.」と一致します。30% は V26.12「AP ratio increased to 30% AP from 25% AP.」と一致します。1秒・1900・詠唱 0.5秒は、V13.24 の追加時と一致します。効果範囲 225 は、欄の1か所だけです。
    - 倍率の書き方の違い: 数（200/237.5/275/312.5/350%）は、V13.24 の追加時と同じです。追加時の原文は「Severing Bolt deals 200 / 237.5 / 275 / 312.5 / 350% increased damage based on the target's missing health.」で、今の注記（合計の倍率。100% から始まる）とは書き方が違います。今の注記と「Maximum Damage」の値（基本値×倍率）は、合計の倍率として計算が合います。
    - 射程の外を指定すると、射程に入るまで歩いてから撃ちます。スペルシールドに防がれます。Projectile の欄はありません。
    - 味方に使える: いいえ（「Affects: Enemies」）。
  - **QE**（Molten Fissure）: 日本語名は「沸き立つ大地」です（DD の並びから）。
    - 欄の値: 詠唱 0.35秒、射程 1200、効果範囲 225（中心から）、幅 225（中心から）です。
    - 発動: 指定した方向に道を描きます。0.6秒後、撃った位置から順に、0.2秒ごとに爆発します。爆発は合計7回です（原文「After 0.6 seconds, the path erupts into volcanic explosions every 0.2 seconds from the point of cast, for a total of 7 explosions.」）。
    - ツールチップ: 0.6秒は「From start of cast time」、0.2秒は「Estimated」です。
    - 爆発のダメージ: 1回 20/35/50/65/80（＋魔力の30%）です。衝撃波は、同じ敵に1回だけ当たります（原文「The shockwaves can only hit each enemy once.」）。
    - 溶岩の裂け目: 爆発ごとに裂け目が残ります。2.5秒続きます。0.25秒ごとに魔法ダメージを与え、35% スロウします。複数の裂け目のダメージは重なります（原文「Enemies may be damaged by multiple fissures at once.」）。
    - 裂け目のダメージ: 1刻み 5/8.75/12.5/16.25/20（＋魔力の6%）です。合計（「Total Fissure Magic Damage」）は 50/87.5/125/162.5/200（＋魔力の60%）です。合計は1刻みの10倍です（計算で確認。2.5秒÷0.25秒＝10）。
    - ミニオンには 60%、モンスターには 135% です。
    - スロウの重なり: 恐怖の形相（EQ）・粉砕の牙（EE）・絶望の渦（R）のスロウと、掛け算で重なります（原文「Molten Fissure's slow stacks multiplicatively with the slows applied by Grim Visage, Crushing Maw, and Spiraling Despair.」）。
    - V26.08 の開発者のメモ: フェイのスキルのスロウどうしは重なり、ほかの出どころ（味方・アイテムなど）のスロウとは重ならない、という変更です（原文「this change causes all slows sourced from Hwei's abilities stack with each other but prevents them from stacking with slows from any other source.」）。
    - 撃つ位置: 詠唱を始めたときの位置から撃ちます。
    - スペルシールド: 爆発は防がれます。溶岩の継続ダメージは防がれません。「Projectile: Blocked」です。
    - 照合: 爆発と裂け目のダメージ・係数は V25.23 と一致します。35% は V26.12「Slow increased to 35% from 30%.」と一致します。2.5秒・0.25秒・ミニオン 60%・モンスター 135%・詠唱 0.35秒は、V13.24 の追加時と一致します。
    - 1か所だけ: 射程 1200・効果範囲 225・幅 225 です。
    - 1か所だけ（変更履歴に無い）: 0.6秒・0.2秒・7回です。V13.24 の追加時は「After 0.7 seconds, the path erupts into volcanic explosions every 0.175 seconds」で、回数の記載はありません。0.7 → 0.6、0.175 → 0.2 の変更は、変更履歴に見つかりません。
    - 味方に使える: いいえ（「Affects: Enemies」）。
- **W**（Subject: Serenity）: 日本語名は「題材: 静謐」です（DD）。
  - 欄の値: コスト マナ 90/95/100/105/110、クールダウン 18/17.5/17/16.5/16 秒、詠唱 なしです。
  - 照合: コストと CD は、V13.24 の追加時・DD と一致します。CD は、ページ末尾のツールチップとも一致します。
  - **WQ**（Fleeting Current）: 日本語名は「流るる蒼」です（DD の並びから）。
    - 欄の値: 詠唱 0.25秒、射程 1200、幅 225 です。
    - 発動: 指定した方向に、水の流れの道を作ります。中にいるフェイと味方のチャンピオンに、移動速度とすり抜け（ghosting）を 0.5秒与えます。中にいる間、0.125秒ごとに更新します。
    - 道の時間: 4/4.5/5/5.5/6 秒です。
    - 移動速度: 30/32.5/35/37.5/40%（＋魔力100ごとに 3%）です。
    - 詠唱中も動けます（原文「Hwei can move during Fleeting Current's cast time.」）。撃つ位置は、詠唱を始めたときの位置です。
    - 飛び道具を止めるスキルに止められません（「Projectile: Not Blocked」）。
    - 照合: 移動速度と係数は V25.18「Base bonus movement speed increased to 30 / 32.5 / 35 / 37.5 / 40% from 20 / 22.5 / 25 / 27.5 / 30%.」「Bonus movement speed AP ratio increased to 3% per 100 AP from 2% per 100 AP.」と一致します。時間・0.5秒・0.125秒は、V13.24 の追加時と一致します。
    - 1か所だけ: 射程 1200・幅 225 です。
    - 味方に使える: はい（原文「grants him and allied champions bonus movement speed and ghosting」。「Affects: Self, Allies」）。
  - **WW**（Pool of Reflection）: 日本語名は「内省の泉」です（DD の並びから）。
    - 欄の値: 詠唱 0.3秒、射程 650（TARGET RANGE）、効果範囲 350 です。
    - 発動: 指定した地点に、水たまりを3秒作ります。中にいるフェイと味方のチャンピオンに、シールドを与えます。シールドは詠唱の開始で付き、中にいる間 0.5秒ずつ続きます。
    - 更新: 中にいる間、0.264秒ごとに更新して強くなります。0.264秒のツールチップは「0.25 seconds, but rounded up to the next game tick.」です。
    - シールド（フェイ）: 最初 50/70/90/110/130（＋魔力の30%）、1刻みで +8.33/11.67/15/18.33/21.67（＋魔力の5%）、最大 100/140/180/220/260（＋魔力の60%）です。
    - シールド（味方）: フェイの値の 85% です。最初 42.5/59.5/76.5/93.5/110.5（＋魔力の25.5%）、1刻み 7.08/9.92/12.75/15.58/18.42（＋魔力の4.25%）、最大 85/119/153/187/221（＋魔力の51%）です。フェイの値の 0.85倍と一致します（計算で確認）。
    - 注記: 最大まで、約1.5秒かかります（原文「it takes approximately 1.5 seconds to gain the full shield.」）。
    - 注記: ダメージを防ぐと、シールドは上限まで戻ります。防げる量の合計は、上限よりずっと大きくなります（原文「The shield will be regenerated back to its cap if it mitigates damage. The total amount of shield that can be generated given damage mitigated is far greater than this cap.」）。
    - 注記: 最初の量は、1〜2刻み分ずれます（原文「The initial shield amount is inconsistent due to one or two ticks of the bonus shield being granted on-cast.」）。
    - 照合: 最大 100/140/180/220/260 と味方 85% は、V26.04「Maximum base shield increased to 100 / 140 / 180 / 220 / 260 from 100 / 125 / 150 / 175 / 200.」「Ally shield strength increased to 85% from 75%.」と一致します。3秒・0.264秒・詠唱 0.3秒は、V13.24 の追加時と一致します。
    - 1か所だけ（変更履歴に無い）: 最初の量と1刻みの量です。V13.24 の追加時は、最初 45/55/65/75/85（＋魔力の30%）、1刻み 3.75/4.58/5.42/6.25/7.08（＋魔力の2.5%）、最大 90/110/130/150/170 でした。V26.04 の「from 100 / 125 / 150 / 175 / 200」までの変更も、変更履歴に見つかりません。
    - 1か所だけ: 射程 650・効果範囲 350 です。
    - 射程の外を指定すると、射程に入るまで歩いてから撃ちます。
    - 味方に使える: はい（原文「grants him and allied champions a shield」。「Affects: Self, Allies」）。
  - **WE**（Stirring Lights）: 日本語名は「迸る光彩」です（DD の並びから）。
    - 欄の値: 「CAST TIME: none」だけです。
    - 発動: 9秒以内の、次の3回の通常攻撃かスキルの命中に、魔法ダメージを足し、マナを回復します（原文「empower his next 3 basic attacks or ability hits within 9 seconds to each deal bonus magic damage and restore mana.」）。
    - ダメージ: 1回 20/30/40/50/60（＋魔力の15%）です。3回で 60/90/120/150/180（＋魔力の45%）です。
    - マナ: 1回 45/50/55/60/65 です。3回で 135/150/165/180/195 です。
    - ミニオンとモンスター: 範囲のスキルで付けたときは 50% です（10/15/20/25/30（＋魔力の7.5%））。注記で挙がるスキルは、荒廃の炎（QQ）・断ち切る稲妻（QW）・沸き立つ大地（QE）・粉砕の牙（EE）・絶望の渦（R）です。
    - スペルシールド: 追加ダメージは防がれません。スキルで付けたときも同じです。これは意図しない動き（bug）と書かれています（原文「Spell shield will not block the bonus damage even if it is applied by an ability.」。HTML のツールチップ「This is not intended.」。テキストの変換では「(bug)」が落ちていた）。
    - ダメージの種類: Proc damage です。
    - 照合: ダメージと係数は V25.04（「Base damage per hit reduced to 20 / 30 / 40 / 50 / 60 from 25 / 35 / 45 / 55 / 65.」「AP ratio per hit reduced to 15% AP from 20% AP.」）と一致します。9秒・3回・マナ・50% は、V13.24 の追加時と一致します。
    - 味方に使える: いいえ（「Affects: Self, Enemies」）。
  - **味方に使う技の数**: 呪文で数えると2つ（WQ・WW）、キー（題材）で数えると1つ（W）です。2つは同じ題材の呪文です。W の CD 1回につき、使えるのは WQ・WW・WE のどれか1つです（「He will exit the mood upon casting any of them.」と CD のツールチップから）。
- **E**（Subject: Torment）: 日本語名は「題材: 苦悩」です（DD）。
  - 欄の値: コスト マナ 50/55/60/65/70、クールダウン 12/11.5/11/10.5/10 秒、詠唱 なしです。
  - 照合: CD は V26.12「Cooldown reduced to 12 / 11.5 / 11 / 10.5 / 10 seconds from 13 / 12.5 / 12 / 11.5 / 11.」・ページ末尾のツールチップ（Patch_history）・DD と一致します。コストは V13.24 の追加時と DD に一致します。
  - **EQ**（Grim Visage）: 日本語名は「恐怖の形相」です（DD の並びから）。
    - 欄の値: 詠唱 0.25秒、射程 1100、幅 140（端から）、速度 1300 です。
    - 発動: 指定した方向に顔を飛ばします。最初に当たった敵に、魔法ダメージを与えます。ノックダウンし、恐怖（fear）させ、同じ時間スロウします（原文「deals magic damage to the first enemy hit, knocks them down, and fears them for a duration, as well as slows them by 70% – 99% (based on distance from Hwei) for the same duration.」）。
    - ダメージ: 70/110/150/190/230（＋魔力の65%）です。
    - 行動妨害の時間（「Disable Duration」）: 1/1.125/1.25/1.375/1.5 秒です。
    - スロウ: 70%〜99% です。当たったときのフェイからの距離で上がります。HTML の式は「70% + 1% for every 38 units the target is away from Hwei at the time of being hit」です。距離 0 で 70%、300 で 78%、600 で 86%、900 で 94%、1100 で 99% です。
    - スロウは、沸き立つ大地（QE）・粉砕の牙（EE）・絶望の渦（R）のスロウと、掛け算で重なります。
    - 撃つ位置: 詠唱が終わったときの位置から撃ちます。スペルシールドと、飛び道具を止めるスキルに防がれます（「Projectile: Blocked」）。
    - 照合: 基本ダメージは V14.1（1月12日のホットフィックス）「Base damage increased to 70 / 110 / 150 / 190 / 230 from 60 / 90 / 120 / 150 / 180.」と一致します。65% は V25.18 と一致します。時間は V14.2「Fear duration increased to 1 / 1.125 / 1.25 / 1.375 / 1.5 seconds from 1 at all ranks.」と一致します。
    - 1か所だけ: 射程 1100・幅 140・速度 1300 です。
    - 1か所だけ（変更履歴に無い）: スロウの 70% とノックダウンです。V13.24 の追加時は「slowed by 60% – 99% (based on distance from Hwei)」で、ノックダウンの語はありません。60% → 70% の変更は、変更履歴に見つかりません。
    - 味方に使える: いいえ（「Affects: Enemies」）。
  - **EW**（Gaze of the Abyss）: 日本語名は「深淵の眼差し」です（DD の並びから）。
    - 欄の値: 詠唱 0.25秒、射程 900（TARGET RANGE）、効果範囲 350・600・450（視界）、速度 1700 です。
    - 3つの範囲は、別々の値です（表示の切り替えではない）。ツールチップは、350「Trigger radius」、600「Maximum launch range」、450「Sight radius」です。速度 1700 のツールチップは「Launch speed」です。
    - 発動: 指定した地点に目玉を投げます。着くと0.2秒で広がり、3秒続きます。範囲の視界が取れます（「area」のツールチップ「Can see into brush and terrain」）。
    - 狙い: 置いてから0.7秒後、いちばん近い、見えている敵チャンピオンに狙いを付けます。いなければ、敵チャンピオンが範囲に入るまで、そこに残ります（原文「After 0.7 seconds of being placed, the eye locks onto the nearest visible enemy champion or otherwise remains there until an enemy champion is in range.」）。
    - 命中: 狙ったら0.3秒後に飛びます。最初に当たった敵に、魔法ダメージ・2.5秒の可視化（true sight）・スネア（root）を与えます（原文「collides with the first enemy hit to deal magic damage, reveal them for 2.5 seconds, and root them for a duration.」）。
    - ダメージ: 70/110/150/190/230（＋魔力の65%）です。
    - スネアの時間: 1.2/1.4/1.6/1.8/2 秒です。
    - 注記: 狙われた敵は、弾が飛ぶ間も見えます。弾の道は点線で出ます。
    - 注記の原文: 「Its launch range is about as wide as its vision range.」「This is not to be confused with the eye's border which is the trigger range.」
    - 食い違い（範囲）: 注記は「飛ぶ範囲は、視界とほぼ同じ」です。ツールチップでは、飛ぶ範囲 600、視界 450 です。両方を記録します。
    - 食い違い（狙うまでの時間）: 本文は「After 0.7 seconds of being placed」です。V13.24（12月12日のホットフィックス）は「Seeking delay reduced to 0.65 seconds from 0.7.」です。両方を記録します。
    - スペルシールドと、飛び道具を止めるスキルに防がれます（「Projectile: Blocked」）。射程の外を指定すると、歩いてから撃ちます。
    - 照合: 基本ダメージは V14.1（1月12日のホットフィックス）、65% は V25.18 と一致します。3秒・0.3秒・600 は、V13.24（12月12日のホットフィックス）「Duration changed to 3 seconds from 1.35–3 seconds based on cast distance.」「Launch delay reduced to 0.3 seconds from 0.35.」「Maximum launch range increased to 600 from 500.」と一致します。スネアの時間・2.5秒・350 は、V13.24 の追加時と一致します。
    - 1か所だけ: 射程 900・視界 450・速度 1700・広がる 0.2秒 です。
    - 味方に使える: いいえ（「Affects: Enemies」）。
  - **EE**（Crushing Maw）: 日本語名は「粉砕の牙」です（DD の並びから）。
    - 欄の値: 詠唱 0.35秒、射程 800（TARGET RANGE）、「RANGE」680、「WIDTH」340 です。
    - 680 と 340 は、あごの長方形1つの長さと幅です（ツールチップ「Single rectangle length, see details」「Single rectangle width, see details」）。あごは、角度の付いた2つの長方形です（原文「The jaws are made of two rectangles in an angle of each other.」）。置ける距離は 800 です。
    - 発動: 指定した地点にあごを出します。0.6秒後に閉じ、範囲の敵に魔法ダメージを与え、スロウします。0.6秒のツールチップは「From start of cast time」です。
    - 引き寄せ: 閉じたときに中心にいない敵は、中心へ引き寄せられます（airborne）（原文「Enemies that are not standing at the center when the jaw snaps are pulled there.」）。引き寄せが終わってから、スロウが掛かります。
    - ダメージ: 70/110/150/190/230（＋魔力の65%）です。
    - スロウ: 40/47.5/55/62.5/70% です。1.25秒で弱まります。
    - スロウは、QE・EQ・R のスロウと、掛け算で重なります。
    - スペルシールドに防がれます。Projectile の欄はありません。射程の外を指定すると、歩いてから撃ちます。
    - 照合: 基本ダメージは V14.1（1月12日のホットフィックス）、65% は V25.18 と一致します。スロウ・1.25秒・詠唱 0.35秒は、V13.24 の追加時と一致します。
    - 1か所だけ: 射程 800・680・340 です。
    - 1か所だけ（変更履歴に無い）: 0.6秒です。V13.24 の追加時は「snaps after 0.627 seconds」です。変更の記載は見つかりません。
    - 味方に使える: いいえ（「Affects: Enemies」）。
- **R**（Spiraling Despair）: 日本語名は「絶望の渦」です（DD）。
  - 欄の値: コスト マナ 100、クールダウン 120/100/80 秒、詠唱 0.25秒、射程 1340（端から）、効果範囲 500（中心から）、幅 180（端から）、速度 1400 です。
  - ツールチップ: 1340 は「1300 missile travel distance plus 40 to-edge radius check if nothing has been hit yet」、500 は「Aura maximum radius/detonation radius when aura times out」、180 は「Missile full width」です。
  - 発動: 指定した方向に、塊を撃ちます。最初に当たった敵チャンピオンに、3秒かけて広がるオーラを付けます。対象は可視化され、オーラの範囲の視界も取れます。
  - 原文は「collides with the first enemy champion hit」です。ミニオンでは止まらないとみられます（推測）。
  - オーラの中の敵: 0.25秒ごとに、魔法ダメージと「絶望（Despair）」のスタックを1つ受けます。
  - オーラのダメージ: 1刻み 2.5/5/7.5（＋魔力の1.25%）、合計 30/60/90（＋魔力の15%）です。合計は1刻みの12倍です（計算で確認。3秒÷0.25秒＝12）。
  - 絶望: 1スタックごとに、0.25秒、10% スロウします。最大12スタックです（原文「For each stack, the target is slowed by 10% for 0.25 seconds, stacking up to 12 times.」）。
  - 爆発: 3秒が終わるか、対象が倒れると、オーラが爆発します。範囲の敵に魔法ダメージを与え、絶望のスタックを消します。
  - 爆発のダメージ: 200/325/450（＋魔力の80%）です。
  - 最大の合計（「Maximum Total Damage」）: 230/385/540（＋魔力の95%）です。オーラの合計と爆発の和に一致します（計算で確認）。
  - スロウは、QE・EQ・EE のスロウと、掛け算で重なります。
  - 気分に入っている間は使えません。
  - スペルシールド: オーラ・爆発・最初の絶望のスタックを防げます。飛び道具を止めるスキルに止められます（「Projectile: Blocked」）。
  - 撃つ位置: 詠唱が終わったときの位置から撃ちます。
  - 照合: CD は V26.04「Cooldown reduced to 120 / 100 / 80 seconds from 140 / 115 / 80.」・ページ末尾のツールチップ・DD と一致します。爆発は V25.08「Explosion base damage increased to 200 / 325 / 450 from 200 / 300 / 400.」と一致します。幅 180 は V14.1（1月12日のホットフィックス）「Missile width increased to 180 from 160.」と一致します。射程 1340・効果範囲 500・速度 1400・コスト 100・3秒・12スタックは、V13.24 の追加時と一致します。
  - DD の射程は 1300 です（下の「DD との違い」）。
  - 味方に使える: いいえ（「Affects: Enemies」）。
- **基本ステータス**: 体力 580（＋109/Lv）、マナ 480（＋30）、体力自動回復 5.5（＋0.55）、マナ自動回復 7.5（＋0.75）（どちらも5秒あたり）、物理防御 21（＋4.7）、魔法防御 30（＋1.3）、攻撃力 54（＋3.3）、移動速度 330、通常攻撃の射程 550（遠隔）です。
  - 攻撃速度 0.69、AS ratio 0.658、Bonus AS「+2.5%」、攻撃の振りかぶり 18.729%、弾速 2800、会心ダメージ 200% です。Bonus AS の 2.5 は、DD の attackspeedperlevel 2.5 と同じ値です。
  - 当たり判定の半径（Gameplay radius）65、選択の半径 135、Pathing radius 35、選択の高さ 180、通常攻撃の索敵範囲（Acq. radius）600 です。
  - 照合（変更履歴）: 体力 580・マナ 480・移動速度 330 は V13.24（12月12日のホットフィックス）と一致します。体力の成長 109 は V14.1（1月12日のホットフィックス）、物理防御 21 は V14.1 と一致します。ほかの値は、情報欄の1か所だけです。
  - DD の champion.json（16.24.1）とは、攻撃力の成長を除いて、すべて同じです（下の「DD との違い」）。
  - 情報欄のほかの値: 分類 Artillery（旧分類 Mage・Support）、リソース マナ、射程の種類 Ranged、適応型 Magic、役割 Middle・Support、タグ AoE・Long Range・Magic、発売日 2023-12-05 です。
  - 難易度: 3 です（HTML「This champion has a difficulty rating of 3.」。テキストの変換では落ちていた）。評価は Damage 3、Toughness 1、Control 3、Mobility 1、Utility 2 です。スタイルは 90 です（「Exclusively uses basic attacks.」と「Exclusively uses abilities.」の間の目盛り）。
- **値段**: 2400 BE / 880 RP（情報欄の「Store price: 2400 | 880」。どちらが BE・RP かは、HTML のカテゴリ名「2400 BE champion」「880 RP champion」で確認しました）。
- **変更履歴**: V26.20〜V26.24 は、読めた範囲に変更なし。Patch_history の最新の見出しは V26.12 です（情報欄の Last changed と、本体ページの変更履歴の節も同じ）。`digest\v2624_w45.md` の「フェイ: 調整なし」と、食い違いはありません。
  - V26.12（最新）: QQ「AP ratio increased to 80% AP from 70% AP.」、QW「AP ratio increased to 30% AP from 25% AP.」、QE「Slow increased to 35% from 30%.」、E「Cooldown reduced to 12 / 11.5 / 11 / 10.5 / 10 seconds from 13 / 12.5 / 12 / 11.5 / 11.」。
  - それより前の大きな変更（1）V26.08: パッシブ「Base damage increased to 40 – 285 (based on level) from 35 – 230 (based on level).」。QE と R のスロウ「New Effect: Slows now stack with Grim Visage's and Crushing Maw's slows at diminishing value.」「Removed: Slows no longer stack with other slows sourced from allies, items, etc.」。
  - それより前の大きな変更（2）V26.04: WW「Maximum base shield increased to 100 / 140 / 180 / 220 / 260 from 100 / 125 / 150 / 175 / 200.」「Ally shield strength increased to 85% from 75%.」。R「Cooldown reduced to 120 / 100 / 80 seconds from 140 / 115 / 80.」。
  - それより前の大きな変更（3）V25.18: WQ の移動速度（上の照合を参照）。EQ・EW・EE「AP ratio increased to 65% AP from 60% AP.」。パッシブ「AP ratio increased to 35% AP from 30% AP.」。

#### wiki: モード別の違い（Map-Specific Differences）
| スキル | 違い（原文） |
|---|---|
| パッシブ | ARAM differences: 「Deals 80% damage to minions (60% total).」 / Swiftplay differences: 記載なし |
| Q | 題材（Subject: Disaster）: 記載なし。QQ の ARAM differences: 「Deals 80% damage to minions (60% total).」 / QW の ARAM differences: 「Dealt 80% damage to minions (60% total).」（原文のまま「Dealt」） / QE の ARAM differences: 「Deals 80% damage to minions (60% total).」 / Swiftplay differences: 記載なし |
| W | 題材（Subject: Serenity）: Arena differences だけ（「Cooldown changed to 12 / 11.5 / 11 / 10.5 / 10 seconds.」。使わない）。WQ・WW: 記載なし。WE の ARAM differences: 「Deals 80% damage to minions (60% total).」 / Swiftplay differences: 記載なし |
| E | 題材（Subject: Torment）: Arena differences だけ（「Cooldown changed to 12 / 11.5 / 11 / 10.5 / 10 seconds.」。使わない）。EQ・EW・EE の ARAM differences: どれも「Deals 80% damage to minions (60% total).」 / Swiftplay differences: 記載なし |
| R | ARAM differences: 「Deals 80% damage to minions (60% total).」 / Swiftplay differences: 記載なし |

- **Wash Brush**: 違いは記載なし。
- **ARAM の違いの数**: 9つです（P・QQ・QW・QE・WE・EQ・EW・EE・R）。`dl\wiki\mapchanges_aram_raw.lua` のフェイのキー9つ（「Hwei Signature of the Visionary」「Hwei Devastating Fire」「Hwei Severing Bolt」「Hwei Molten Fissure」「Hwei Stirring Lights」「Hwei Grim Visage」「Hwei Gaze of the Abyss」「Hwei Crushing Maw」「Hwei Spiraling Despair」）と、数も中身も一致します。「Hwei Severing Bolt」のキーも「Dealt」です。
  - キーが無いのは、ダメージを与えない WQ・WW と、3つの題材と Wash Brush です。
  - 「(60% total)」の内訳は、ページに説明がありません。
- **確かめ方**: 元の HTML のタブ名（data-title）で確かめました。「Map-Specific Differences」の欄は5つ（P・Q・W・E・R）です。中身は ARAM differences 9つと、Arena differences 2つ（W と E の題材）だけです。data-title="Swiftplay" は、情報欄の補正のタブに1つあるだけです。
- **チャンピオン全体の補正**（情報欄の「Special statistics」）:
  - ARAM のタブ: 「Damage Dealt」「-5%」、「Damage Received」「+0%」です。与えるダメージ −5%、受けるダメージ ±0% です。`digest\mayhem_overrides.md` の「ARAM の調整（Module の aram）」（与えるダメージ −5%）と同じです。
  - Swiftplay のタブと Arena のタブ: 値が無く、空です。
  - ほかのタブ（Nexus Blitz・One For All・Ultra Rapid Fire・Ultimate Spellbook）は、どれも「+0%」「+0%」です。使わないので、これ以上は書きません。
  - テキストの変換では、どの値がどのモードかが分かりません（タブ名が落ちて、5組の値だけが並ぶ）。HTML で確かめました。
- **ARAM: Mayhem** の記載: 読めた範囲に無し。本体ページと Patch_history の、HTML とテキストのどれにも「Mayhem」の語がありません。
  - 参考（`digest\mayhem_overrides.md`）: フェイのメイヘムの表の原文は「General * Abilities' damage to minions increased to 100% from 60%.」です。「from 60%」は、上の9つの「(60% total)」と同じ値です。
  - メイヘムでは、この9つのミニオンへのダメージが 100% になるとみられます（推測）。QW の 50%・QE の 60% など、SR から元々ある減りまで消えるかは、書かれていません。
- **読めた範囲**:
  - 本体ページのテキスト `wikitext\Hwei.txt`: 1〜2343行（全部）。情報欄と基本ステータスは 1〜206行、スキルは 208〜1289行、スキンは 1291〜1434行、Trivia は 1436〜1453行、ページ内の変更履歴は 1455〜1900行、用語集・参考文献は 1902〜2343行です。
  - Patch_history `wikitext\Hwei_Patch_history.txt`: 1〜826行（全部）。
  - Strategy: ページが無いので、読んでいません（404）。
  - 元の HTML `dl\wiki\Hwei.html`: タブ名（data-title）、Notes のタブ、ツールチップ（title 属性）、レベルごとの値（data-bot-values）と式（data-displayformula）、値段のカテゴリ、難易度、フッターを、スクリプトで探しました。
  - フッター: 本体ページ「This page was last edited on 17 July 2026, at 19:49.」、Patch_history「This page was last edited on 9 June 2026, at 21:47.」。
  - `dl\wiki\mapchanges_aram_raw.lua`: フェイのキーの行（82〜108行）。
  - `dl\wiki\championdata_raw.lua`: フェイの項目（「difficulty」3、aram の「dmg_dealt」0.95、「changes」V26.12、「be」2400、「rp」880）。情報欄の値と一致します。
  - `dl\wiki\aram_mayhem_raw.txt`: フェイの行（798〜801行。「Abilities' damage to minions increased to 100% from 60%.」）。`digest\mayhem_overrides.md` と同じ文です。
  - DD `digest\dd\Hwei.md`: 1〜15行（全部）。DD の champion.json（16.24.1 と 16.23.1 の en_US。`claude_works\data\static\ddragon\`）の stats と info。
  - `digest\mayhem_overrides.md`（全部）、`digest\v2624_w45.md`（全部）、`wikitext\V26.24.txt` の「Hwei」の検索（該当なし）。

#### wiki: Strategy（見つからず。ページが 404）
- Strategy のページは無い（12/13 の取得で 404）。

#### wiki: DD との違い
- R の射程: DD は 1300、wiki は 1340 です。wiki のツールチップは「1300 missile travel distance plus 40 to-edge radius check if nothing has been hit yet」で、1300＋40 の値です。
- Q・W・E の射程: DD は 0 です。wiki の題材の欄にも、射程はありません。射程は、9つの呪文の欄にだけあります。
- 難易度: DD の info.difficulty は 9 です。wiki は 3（「This champion has a difficulty rating of 3.」）です。両方を記録します。
- DD の info のほかの値（champion.json）: attack 7、defense 1、magic 8 です。wiki の評価（Damage 3、Toughness 1、Control 3、Mobility 1、Utility 2）とは、項目が違います。
- パッシブの対象: DD は「スキルで敵チャンピオンにダメージを与えると、…対象を下塗りする」で、チャンピオンだけです。wiki の本文は「mark enemies hit」で、チャンピオンに限っていません。範囲のツールチップは「Center of marked champion」です。
- パッシブの爆発の条件: DD は「2つ目の攻撃スキルを敵に命中させるとサインが完成し」です。wiki は「a different ability」（短い説明）と「Subsequent damaging abilities」（詳しい説明）です。同じ詠唱では消費できない、という注記は wiki にだけあります。
- 攻撃力の成長: DD の champion.json は 0 です。wiki は +3.3 です。DD の 0 は、16.24.1 と 16.23.1 の173体すべてで同じなので、フェイだけの違いではありません。
- 同じもの: Q・W・E・R のクールダウンとコスト。基本ステータス（体力・マナ・自動回復・物理防御・魔法防御・移動速度・射程・攻撃速度・攻撃速度の成長）。
- DD の enemytips の「強力な稲妻は発生までに時間がかかるが、…孤立していた、または移動不能効果を受けていた場合、より多くのダメージを受けてしまう」は、wiki の QW と合います。

#### 取得できなかった項目（wiki・フェイ）
- Strategy のページ（12/13 の取得で 404）。
- 9つの呪文の、英語名と日本語名の対応表（DD の説明の並びで対応させた）。Wash Brush の日本語名（DD に無い）。
- 「(60% total)」の内訳（ページに説明なし）。
- メイヘムで、QW の 50%・QE の 60% のミニオンへの減りが残るか（書かれていない）。
- 変更履歴に無い値の変更の時期: EQ のスロウ 60% → 70% とノックダウン、QE の 0.7秒 → 0.6秒と 0.175秒 → 0.2秒、EE の 0.627秒 → 0.6秒、WW の最初の量・1刻みの量と、最大 90/110/130/150/170 → 100/125/150/175/200。
- EW の狙うまでの時間（本文 0.7秒、変更履歴 0.65秒）と、飛ぶ範囲（注記「視界とほぼ同じ」、ツールチップ 600・450）。どちらが正しいかは分かりません。
- Swiftplay の違い（どのスキルにも記載なし。情報欄の Swiftplay のタブも空）。

### あなたの試合: フェイ（`user_w45.py`）

- 入力
  - processed（12/12 19:08 の build_dataset。595試合）: SR は 12/12 18:21 開始の試合まで、メイヘムは 12/12 15:01 開始の試合まで。
  - processed に無い LCU の試合: 20試合（うちメイヘム 17試合。12/13 02:2x の fetch_lcu で入った試合を含む）。build_dataset.py の lcu_game_to_info() と process_game() で、メモリ上だけで同じ形に変換した（集計表には、まだ入っていない）。
  - あなたのメイヘム（リメイクを除く）: 158試合（12/13 02:00 開始の試合まで）。
- 勝率は Wilson の95%区間。10試合未満は（参考）。リメイク・Bot・練習・チュートリアルは勝率から除く。
- LCU の試合は、味方への回復・シールドと死亡時間が0、ポジションと challenges の列が空（CLAUDE.md）。ダメージ比率・被ダメ＋軽減の比率・KP は計算した値（dmg_share・tank_share・kp_calc）。
- **ほかのプレイヤーの節は、集計だけ**です（シートにも集計だけを書く。試合ごとの日時・相手の名前は書かない）。

#### フェイを使った試合（全キュー。リメイク等も表に残す）
- 0試合（全キュー）

#### メイヘムの同じ試合の同クラスとの比べ（あなたの試合）
- メイヘムで使った試合なし

#### メイヘムで、あなた以外のフェイ（あなたを除く両チーム。リメイクを除いた試合。集計だけ）
- （公開するメタメモでは、相手・味方にいたときのあなたのチームの勝敗と、3人未満の体の内訳・範囲・ビルド・オーグメントは載せていない。担当メモ 7章と同じ決まり。数え方は第34・35波と同じ）
- **人数と平均**: 16人。ダメージ比率の平均 **22.9%**、被ダメ＋軽減の比率の平均 12.9%（第34・35波と同じ定義）。
- 内訳: 味方 6人・相手 10人。
- ダメージ比率の範囲: 10.4%〜36.5%（中央値 23.7%）。
- そのフェイたちの K/D/A の平均: 9.4 / 8.0 / 26.2、デス/10分の平均 4.34。
- 最終ビルドに入っていた人数（16人中。多い順の上位12。消耗品・靴も数えた）: シャドウフレイム 16人、ソーサラー シューズ 12人、黒炎のトーチ 10人、ライアンドリーの仮面 9人、ルーデン エコー 7人、ラバドン デスキャップ 7人、ストームサージ 6人、ムダニ デカイ ロッド 4人、ヴォイド スタッフ 4人、枯死の宝石 2人、クリプトブルーム 1人、エーテル ウィスプ 1人
- うち、心の鋼 0人・ワーモグ アーマー 0人。
- オーグメントを選んでいた人数（16人中。多い順の上位12。勝率は出さない）: 大魔導師のジュースボックス 5人、究極再帰 4人、一発屋 4人、腕利きスナイパー 3人、浸食 3人、無限再帰 2人、ブルーバリア 2人、エウレカ 2人、再帰 2人、マジックミサイル 2人、ジュエル ガントレット 2人、ツインファイア 2人

#### フェイに倒されたデス（deaths の killer がフェイ）
- 全キュー 23回、うちメイヘム 16回（processed の deaths.csv と、タイムラインのある LCU の試合）。キュー別: メイヘム 16回、スイフト 6回、ランク 1回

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
| フェイ（`hwei`） | 遠隔・スキル型 | A（#47・勝率 52.56%・ピック率 4.51%。▲2） | B・#59・52.18%・4.37% | コア 同じ・完成品 同じ・靴 違う | 未所持・今週の無料ローテでもない（12/13 02:28 の取得）。これまでのクライアントの記録（保存した所持一覧の版）で無料ローテだったのは 11/24・11/29 の記録。値段 2400 BE / 880 RP（wiki） | DD 9 / wiki 3（1〜3） | 0試合 / 0試合 | 16人・22.9%（被ダメ＋軽減 12.9%） |

- **フェイ**: フェイは **A（#47・勝率 52.56%・ピック率 4.51%。▲2）**です（arammayhem。データ日 12/11）。遠隔シート 3-1 では「**交換（好みに合わない）**」の行にあります（11/23 は #59 B・無料ローテ。右の列: 攻略シート 6章（操作が難しい・アサシン・回復役・支援役））。DD の難易度は 9 です。判断は「交換（好みに合わない）」のままです（12/13 のあなたの回答）。Tier の決まりだけなら、今の A は「取ってよい」にあたります。

- **フェイ**: 8-4 の下の「好みに合わない体」の表: 「| フェイ | 3-1 で交換（好みに合わない） | 4 | 2 | #59 B・52.18% | 無料ローテ（11/24 に見た） |」。B で **4/6**、A で 2/6（メタメモの表: M1 ○・M2 ○・M3 ○・M4 — DD 9・M5 — 1/5・M6 ○）。好みに合わない体なので、並べ方には入っていない（点は参考）。

### 取得できなかった項目（第45波・フェイ）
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
