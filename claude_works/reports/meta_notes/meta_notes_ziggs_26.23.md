# メタメモ（ジグスのメイヘム用シート。第45波）

作成日: 2026-12-13

| 項目 | 内容 |
|---|---|
| 目的 | 12/13 の依頼「ボリベア、ジグス、レル、ナサス、オレリアンソル、ユナラ、ジグス、エズリアル、ドレイブンのメイヘムのmd fileを作成してください。他にも遠距離である程度強いチャンピオンは含めてください」への調査です。12/13 のあなたの回答で、新しく10体のメイヘム用シートを1枚ずつ作りました（読み手はあなた。ボリベア・オレリオン・ソル・ドレイヴンは前のシートのまま）。このファイルはジグスの分です（依頼の8体の1体） |
| シート | [ジグス（メイヘム用）](../mayhem/cheatsheet_ziggs_mayhem_26.23.md) |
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
| 2026-12-13 02:27:10 | https://arammayhem.com/build/ziggs/ | 200 495,705 |
| 2026-12-13 02:27:37 | https://wiki.leagueoflegends.com/en-us/Ziggs | 200 796,437 |
| 2026-12-13 02:27:40 | https://wiki.leagueoflegends.com/en-us/Ziggs/Patch_history | 200 330,105 |
| 2026-12-13 02:27:43 | https://wiki.leagueoflegends.com/en-us/Ziggs/Strategy | 200 131,514 |
| 2026-12-13 02:29:01 | https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem?action=raw | 200 68,358 |
| 2026-12-13 02:29:04 | https://wiki.leagueoflegends.com/en-us/Module:ChampionData/data?action=raw | 200 392,292 |
| 2026-12-13 02:29:06 | https://wiki.leagueoflegends.com/en-us/Module:MapChanges/data/aram?action=raw | 200 18,232 |
| 2026-12-13 02:29:09 | https://wiki.leagueoflegends.com/en-us/V26.24 | 200 318,666 |
| 2026-12-13 02:29:47 | https://arammayhem.com/augments/bees/ | 200 96,924 |
| 2026-12-13 02:30:25 | https://arammayhem.com/augments/erosion/ | 200 113,051 |
| 2026-12-13 02:30:33 | https://arammayhem.com/augments/eureka/ | 200 173,754 |
| 2026-12-13 02:30:38 | https://arammayhem.com/augments/forged-by-the-master/ | 200 102,734 |
| 2026-12-13 02:30:44 | https://arammayhem.com/augments/from-downtown/ | 200 105,287 |
| 2026-12-13 02:31:00 | https://arammayhem.com/augments/homeguard/ | 200 117,081 |
| 2026-12-13 02:31:08 | https://arammayhem.com/augments/infernal-conduit/ | 200 134,335 |
| 2026-12-13 02:31:11 | https://arammayhem.com/augments/infinite-recursion/ | 200 171,242 |
| 2026-12-13 02:31:16 | https://arammayhem.com/augments/jeweled-gauntlet/ | 200 189,123 |
| 2026-12-13 02:31:27 | https://arammayhem.com/augments/mad-scientist/ | 200 135,081 |
| 2026-12-13 02:31:30 | https://arammayhem.com/augments/magic-missile/ | 200 142,730 |
| 2026-12-13 02:31:41 | https://arammayhem.com/augments/ocean-soul/ | 200 121,999 |
| 2026-12-13 02:31:44 | https://arammayhem.com/augments/phenomenal-evil/ | 200 136,650 |
| 2026-12-13 02:31:47 | https://arammayhem.com/augments/purist-caster/ | 200 142,137 |
| 2026-12-13 02:31:53 | https://arammayhem.com/augments/quest-wooglets-witchcap/ | 200 140,235 |
| 2026-12-13 02:32:02 | https://arammayhem.com/augments/recursion/ | 200 141,877 |
| 2026-12-13 02:32:13 | https://arammayhem.com/augments/shrink-engine/ | 200 170,280 |
| 2026-12-13 02:33:02 | https://arammayhem.com/augments/twin-fire/ | 200 109,225 |

- 読み取り（第44波の作業フォルダの写しを、このセッションの作業フォルダで直して使った）
  - arammayhem のティアリストとビルド: `aram_w45.py`（中身は `sites_parse.aram()`。ティアリストは見出しと173行が取れなければ止める）。
  - arammayhem のオーグメントの説明文: `aug_w45.py`（「← Back to Augments 名前 レア度 説明 Last updated」の並び。10体のページとコンボ欄に出た84個すべて）。
  - wiki: `wiki_text.py` で本文をテキストにし、エージェントが読んだ（指示書 `wiki_brief_w45.md`。WebFetch は使っていない）。
  - メイヘムの調整: `mayhem_overrides.py`。26.24 の変更: `digest_w45.py`（V26.24 のチャンプの節と ARAM: Mayhem の節）。
  - Data Dragon: 16.24.1 の DD のまとめ（`digest\dd\Ziggs.md`・`_items.md`。第44波の作業フォルダで作ったもの）。
  - あなたの試合: `user_w45.py`（user_w35.py の写し）。自己テストは2つ（12/2 の processed で第34・35波の値が出ること、今の processed で集計表 13-2 のユナラ・ナサスの行が出ること）。

## 結果（第45波）

### arammayhem: ティアリスト
- 見出し: 「Updated for Patch 26.24 · Data updated: 2026-12-11」・173体（S+ 7体・S 19体・A 26体・B 17体・C 104体）。
- ジグス（Ziggs）: Tier B・#60・勝率 49.68%・クラス Mage・順位の動き ▼4（ティアリストの行）。

### arammayhem: ジグス（26.24・データ日 2026-12-11。スクリプトで取得）
- **見出し**: B・#60（Rank Δ ▼4）・勝率 49.68%・ピック率 6.86%
- **オーグメント**（ページ上の評価・順位 / 全体の評価・順位 / 出現率）
  - プリズム: エウレカ S-#4 / S-#11 / 16.76%、獄炎路 A+#9 / A+#23 / 12.21%、ジュエル ガントレット S#3 / S#8 / 11.03%、無限再帰 S#1 / S#5 / 7.71%、クエスト: ウーグレット ウィッチキャップ A+#8 / A+#21 / 5.26%、狂気の化学者 S-#5 / S-#13 / 3.42%
  - ゴールド: 縮小エンジン S-#5 / S#6 / 16.13%、ブンブン！ S#2 / S+#2 / 13.66%、マジックミサイル A#15 / A#43 / 13.14%、再帰 S-#6 / S#9 / 11.89%、偉大なる悪 A+#12 / A+#22 / 9.17%、ロングシュート A#19 / A-#48 / 8.45%
  - シルバー: ツインファイア A+#8 / A#33 / 9.47%、ホームガード S#2 / S-#20 / 7.75%、マスターに鍛えられて S-#5 / A+#26 / 3.86%、オーシャンソウル A-#12 / A#40 / 2.58%、浸食 A#10 / A#36 / 2.16%、純粋なるキャスター S-#4 / A+#25 / 9.53%
- **コンボ欄**（0件。説明は英語の原文）: 
- **スキル**（最大にする順。ピック率 / 勝率）: Q＞E＞W 40.12% / 49.49%、Q＞W＞E 25.42% / 49.22%、E＞Q＞W 12.55% / 48.85%
- **スタート**（ピック率 / 勝率）: 女神の涙 → ガーディアン オーブ 2.49% / 51.09%、詰め替えポーション → ロスト チャプター 16.71% / 49.77%、運命の灰 → 女神の涙 4.85% / 49.92%、ロスト チャプター 31.15% / 49.67%、サファイア クリスタル → 増魔の書 → 輝きのモート → 女神の涙 1.39% / 50.86%
- **靴**: ソーサラー シューズ 40.81% / 48.48%、アイオニア ブーツ 8.62% / 48.03%、スイフトネス ブーツ 0.74% / 49.15%
- **コア上位5**: 黒炎のトーチ → ライアンドリーの仮面 → シャドウフレイム（13.34% / 50.52%）、ルーデン エコー → シャドウフレイム → ラバドン デスキャップ（5.20% / 48.38%）、ルーデン エコー → ライアンドリーの仮面 → シャドウフレイム（4.96% / 48.56%）、黒炎のトーチ → ライアンドリーの仮面 → ラバドン デスキャップ（4.34% / 53.36%）、ルーデン エコー → シャドウフレイム → ライアンドリーの仮面（2.39% / 46.95%）
- **完成品の上位5**: ライアンドリーの仮面（66.86% / 50.15%）、シャドウフレイム（58.57% / 48.47%）、黒炎のトーチ（51.67% / 50.93%）、ラバドン デスキャップ（48.80% / 48.89%）、ルーデン エコー（43.87% / 48.56%）
- **ページの履歴**（Stats history のスナップショット。日付はスナップショットの日。48件のうち 11/10 以降）

| スナップショット | パッチ | Tier・順位 | 勝率 | ピック率 |
|---|---|---|---|---|
| 2026-11-10 | 26.22 | C・#97 | 47.94% | 6.51% |
| 2026-11-12 | 26.22 | C・#101 | 47.95% | 6.46% |
| 2026-11-13 | 26.22 | C・#101 | 47.96% | 6.42% |
| 2026-11-14 | 26.22 | C・#101 | 47.97% | 6.38% |
| 2026-11-15 | 26.22 | C・#101 | 48.00% | 6.34% |
| 2026-11-16 | 26.22 | C・#101 | 48.00% | 6.40% |
| 2026-11-17 | 26.22 | C・#99 | 47.99% | 6.49% |
| 2026-11-18 | 26.22 | C・#99 | 47.98% | 6.56% |
| 2026-11-19 | 26.22 | C・#97 | 47.98% | 6.62% |
| 2026-11-20 | 26.22 | B・#56 | 49.44% | 7.39% |
| 2026-11-21 | 26.23 | C・#75 | 49.06% | 6.43% |
| 2026-11-23 | 26.23 | C・#82 | 48.95% | 6.26% |
| 2026-11-24 | 26.23 | C・#84 | 48.91% | 6.17% |
| 2026-11-25 | 26.23 | C・#85 | 48.95% | 6.13% |
| 2026-11-27 | 26.23 | C・#84 | 49.15% | 6.09% |
| 2026-11-28 | 26.23 | C・#84 | 49.21% | 6.08% |
| 2026-11-29 | 26.23 | C・#83 | 49.27% | 6.07% |
| 2026-11-30 | 26.23 | C・#79 | 49.32% | 6.06% |
| 2026-12-02 | 26.23 | C・#78 | 49.36% | 6.03% |
| 2026-12-03 | 26.23 | C・#77 | 49.40% | 6.01% |
| 2026-12-05 | 26.23 | C・#77 | 49.40% | 6.05% |
| 2026-12-06 | 26.23 | C・#76 | 49.41% | 6.11% |
| 2026-12-07 | 26.23 | C・#77 | 49.41% | 6.20% |
| 2026-12-10 | 26.23 | C・#78 | 49.41% | 6.26% |
| 2026-12-11 | 26.23 | B・#56 | 49.75% | 6.84% |
| 2026-12-12 | 26.24 | B・#60 | 49.68% | 6.86% |
- スナップショットの日付は、データ日の翌日とみられます（第30波と同じ見方。推測）。

### 11/29 の値（第34波のメタメモ）との比べ

| 体 | 11/29（Tier・順位・勝率・ピック率） | 12/11 | コアの1番目（11/29 → 12/11） | コア5行が同じ | 完成品5行が同じ | 靴3行が同じ |
|---|---|---|---|---|---|---|
| ジグス | C・#79・49.32%・6.06% | B・#60・49.68%・6.86% | 黒炎のトーチ → ライアンドリーの仮面 → シャドウフレイム（13.34% / 50.52%） → 黒炎のトーチ → ライアンドリーの仮面 → シャドウフレイム（13.34% / 50.52%） | 同じ | 同じ | 違う |
- 「同じ」は、名前・ピック率・勝率が小数まで同じこと。コアと完成品の表が同じなら、サイトの表が更新されていない可能性があります（第44波のケイルと同じ見方）。

### arammayhem: オーグメントの効果（ジグスのページに出た18個）
- 出どころ: 今回取ったオーグメントのページ（12/13 02:3x。ページの「Last updated」は表示のまま）。英語の説明文のまま。
- オーグメントの勝率は載せない（Riot の開発者ポリシー）。

| レア度 | 日本語名 | 英語名 | ページ上の評価・順位 / 全体の評価・順位 / 出現率 | 説明文（出どころ） |
|---|---|---|---|---|
| プリズム | エウレカ | Eureka | S-#4 / S-#11 / 16.76% | Gain ability haste equal to 30% AP.（オーグメントのページ。サイトの全体 S #15・ピック率 45.22%・更新 Dec 12, 2026） |
| プリズム | 獄炎路 | Infernal Conduit | A+#9 / A+#23 / 12.21% | Your Abilities apply an infinitely stacking Burn, dealing 2 to 20 (+ 2.8% bonus AD) (+ 1.2% AP) magic damage per second for 3 seconds. All your Burn effects lower your basic Ability Cooldowns by 0.08 seconds when they damage enemy champions.（オーグメントのページ。サイトの全体 A+ #46・ピック率 21.30%・更新 Dec 12, 2026） |
| プリズム | ジュエル ガントレット | Jeweled Gauntlet | S#3 / S#8 / 11.03% | Your abilities can now critically strike for (145% + bonus critical damage) damage. Additionally, gain 25% (+ 4.5% per 100 AP) critical strike chance. If both Jeweled Gauntlet and Vulnerability are equipped, only rolls the critical strike chance of the augment that has the higher critical damage (or either if equal).（オーグメントのページ。サイトの全体 S #12・ピック率 59.75%・更新 Dec 12, 2026） |
| プリズム | 無限再帰 | Infinite Recursion | S#1 / S#5 / 7.71% | Gain 60 ability haste, increased by 3 each time you score a champion takedown.（オーグメントのページ。サイトの全体 S+ #6・ピック率 35.86%・更新 Dec 12, 2026） |
| プリズム | クエスト: ウーグレット ウィッチキャップ | Quest: Wooglet's Witchcap | A+#8 / A+#21 / 5.26% | Gain a Needlessly Large Rod. Quest: Obtain Rabadon's Deathcap and Zhonya's Hourglass. Reward: Upon completing your Quest, convert the items you obtained for the quest into Wooglet's Witchcap.（オーグメントのページ。サイトの全体 S- #38・ピック率 19.36%・更新 Dec 12, 2026） |
| プリズム | 狂気の化学者 | Mad Scientist | S-#5 / S-#13 / 3.42% | Upon acquiring this augment and each time you respawn, gain either 30% adaptive force, 20% bonus health, and 40% increased size or 70 ability haste, 40% bonus movement speed, and 40% reduced size.（オーグメントのページ。サイトの全体 S #20・ピック率 37.46%・更新 Dec 12, 2026） |
| ゴールド | 縮小エンジン | Shrink Engine | S-#5 / S#6 / 16.13% | Scoring a champion takedown generates a stack, stacking infinitely. For each stack, gain 10 ability haste and 2% bonus movement speed, and reduce your size by 4%. Lose 65% of stacks on death. Size reduction is capped at 80% (20 stacks).（オーグメントのページ。サイトの全体 S #9・ピック率 50.02%・更新 Dec 12, 2026） |
| ゴールド | ブンブン！ | BEES!!! | S#2 / S+#2 / 13.66% | Your abilities occasionally fling an exploding beehive at your enemies that deals damage, slows, and applies On-Hit effects.（オーグメントのページ。サイトの全体 S+ #2・ピック率 54.93%・更新 Dec 12, 2026） |
| ゴールド | マジックミサイル | Magic Missile | A#15 / A#43 / 13.14% | Dealing damage to an enemy champion with an ability within 1000 units fires 3 missiles at them that each deal true damage equal to 0.33% of the target's maximum health, increased to up to 1% based on distance travelled. This effect can only trigger once every 6 seconds from the same cast.（オーグメントのページ。サイトの全体 A #92・ピック率 21.58%・更新 Dec 12, 2026） |
| ゴールド | 再帰 | Recursion | S-#6 / S#9 / 11.89% | Grants 60 ability haste.（オーグメントのページ。サイトの全体 S #13・ピック率 53.57%・更新 Dec 12, 2026） |
| ゴールド | 偉大なる悪 | Phenomenal Evil | A+#12 / A+#22 / 9.17% | Gain Phenomenal Evil Power. Phenomenal Evil Power: Generate a permanent stack of Phenomenal Evil each time you damage an enemy champion with ability damage. This effect cannot trigger more than once every second globally and once every 3 seconds from the same cast instance. For each stack, gain 1 ability power. If this is your second augment, start with 40 Phenomenal Evil stacks, granting you 40 ability power.（オーグメントのページ。サイトの全体 S- #40・ピック率 26.07%・更新 Dec 12, 2026） |
| ゴールド | ロングシュート | From Downtown | A#19 / A-#48 / 8.45% | QUEST: Snipe the required number of enemy champions with abilities REWARD: Send a meteor at Sniped enemy champions, dealing Magic damage in an area around them（オーグメントのページ。サイトの全体 A #101・ピック率 13.52%・更新 Dec 12, 2026） |
| シルバー | ツインファイア | Twin Fire | A+#8 / A#33 / 9.47% | Damaging abilities launch 1 (+ 1 per 33.33% critical strike chance) firecracker missiles at the target that each deal 10 to 30 (+ 7% bonus AD) (+ 7% AP) magic damage (5 second cooldown). Additionally, gain 25% critical strike chance.（オーグメントのページ。サイトの全体 A #73・ピック率 31.27%・更新 Dec 12, 2026） |
| シルバー | ホームガード | Homeguard | S#2 / S-#20 / 7.75% | Gain 100% bonus movement speed. This bonus is lost for 3 seconds after taking damage from champions.（オーグメントのページ。サイトの全体 S- #36・ピック率 25.38%・更新 Dec 12, 2026） |
| シルバー | マスターに鍛えられて | Forged By The Master | S-#5 / A+#26 / 3.86% | Increase your Item and Augment damage by the required number of.（オーグメントのページ。サイトの全体 A+ #55・ピック率 29.96%・更新 Dec 12, 2026） |
| シルバー | オーシャンソウル | Ocean Soul | A-#12 / A#40 / 2.58% | Grants the Ocean Dragon Soul, which has a modified base heal value of 100, or a different Dragon Soul if you aleady have it.（オーグメントのページ。サイトの全体 A #88・ピック率 14.26%・更新 Dec 12, 2026） |
| シルバー | 浸食 | Erosion | A#10 / A#36 / 2.16% | Each instance of damage dealt to an enemy reduces their armor and magic resistance by 1.5% for 4 seconds, stacking up to 20 times for a total of 30% resistances reduction.（オーグメントのページ。サイトの全体 A #83・ピック率 18.78%・更新 Dec 12, 2026） |
| シルバー | 純粋なるキャスター | Purist - Caster | S-#4 / A+#25 / 9.53% | Convert all of your bonus attack speed into ability haste at a rate of 0.65 ability haste per 1% bonus attack speed. Additionally, your abilities' total cooldowns are reduced by 10%.（オーグメントのページ。サイトの全体 A+ #53・ピック率 40.82%・更新 Dec 12, 2026） |

### arammayhem: コンボ欄
- 0件

### メイヘムの調整（wiki。12/13 02:2x の保存）
- 出典: [ARAM: Mayhem](https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem) の「List of mode overrides」と、Module:ChampionData の aram の値（`mayhem_overrides.py`）。
- メイヘムの調整＝ARAM の調整に、メイヘムの上乗せを重ねたもの。メイヘムの表の「changed to X from Y」の Y は ARAM の値（X がメイヘムでの値）。

| チャンプ | ARAM の調整（Module の aram） | メイヘムの表（原文） | wiki の Last changed（Module。チャンプ全体の最後の変更で、ARAM の値の変更の日ではない） |
|---|---|---|---|
| ジグス（Ziggs） | 与えるダメージ −8%、受けるダメージ +20%、スキルヘイスト −20 | 全般: Special modifiers * Damage dealt changed to -10% from -13%. * Damage received changed to +10% from +20%.<br>スキル: General * Abilities' damage to minions increased to 100% from 60%. | V26.24 |
- wiki のページの編集者の注記（原文）: 「In the table below, assume the fork date of the in-game table to be 25.17, per the latest observations」。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとみられ、今の ARAM の値と同じとは限りません（第30波と同じ）。
- 同じページの「Health relic」の行（原文の要約）: 範囲の回復は、減った体力の22%（通常は16%）。マナの回復も、減ったマナの22%（通常は16%）（第30波と同じ）。

### wiki: ARAM の調整の元のデータ（Module:MapChanges/data/aram。12/13 02:2x の保存）
```
["Ziggs I"] = [=[
    * Damage to structures changed to 150%.
    ]=],
["Ziggs Q"] = [=[
    * AP ratio changed to {{as|{{ap|60 to 70}}% AP}}.
    * Deals 80% damage to minions (60% total).
    ]=],
["Ziggs W"] = [=[
    * Tower execute threshold changed to {{as|{{ap|12.5 to 22.5}}% of turret's '''maximum''' health}}.
    * Deals 80% damage to minions (60% total).
    ]=],
["Ziggs E"] = [=[
    * First hit AP ratio changed to {{as|{{ap|25 to 35}}% AP}}.
    * Field duration changed to 7 seconds.
    * Deals 80% damage to minions (60% total).
    ]=],
["Ziggs R"] = [=[
    * Deals 80% damage to minions (60% total).
    ]=],
```

### 26.24 の変更（wiki V26.24。`digest_w45.py`）
- ジグス（Ziggs）: Stats / Base mana reduced to 420 from 480. / Mana growth increased to 40 from 23.5. / [Satchel Charge] Satchel Charge / Base damage increased to 70 / 115 / 160 / 205 / 250 from 70 / 105 / 140 / 175 / 210.
- ジグス（12/12 23:58）: 運命の武器 / 変力装置 / 魔法的思考 / 超特大の雪玉！ → 26.24 で変わったもの: 無し
- ARAM: Mayhem のオーグメントの変更9個のうち、ジグスのページに出ているもの: 無し

### Data Dragon 16.24.1: スキル説明とヒント（DD のまとめ）

#### ジグス（Ziggs・id Ziggs・key 115）

- 称号: ヘクス爆薬のエキスパート / タグ: Mage / 難易度: 4 / リソース: マナ
- P ショートヒューズ（Short Fuse）: 一定時間ごとに、次の通常攻撃に追加魔法ダメージがつく。スキルを使用するたびに、次の追加ダメージまでの時間が短くなる。
- Q バウンドボム（Bouncing Bomb）: CD 6/5.5/5/4.5/4 / 射程 850 / コスト 50/55/60/65/70 / 地面にバウンドする爆弾を投げ、魔法ダメージを与える。
- W エンジニアボム（Satchel Charge）: CD 20/18/16/14/12 / 射程 1000 / コスト 80 / 発動から少し遅れて、またはスキルを再発動した時に起爆するヨードルグレネードを投げる。爆発は敵に魔法ダメージを与えて弾き飛ばす。ジグスも弾き飛ばされるがダメージは受けない。 体力が減った敵タワーをエンジニアボムで「ヘクスプロード」して破壊できる。
- E ヘクステックマイン（Hexplosive Minefield）: CD 16 / 射程 900 / コスト 70/80/90/100/110 / 地面に地雷を複数設置する。敵が接触すると爆発し、魔法ダメージとスロウ効果を与える。同じ敵が地雷を起爆させた場合は与えるダメージが減少する。
- R メガインフェルノボム（Mega Inferno Bomb）: CD 120/95/70 / 射程 5000 / コスト 100 / 究極の発明品「メガインフェルノボム」は射程距離が極めて長く、爆破範囲中央部にいる敵はさらに大ダメージを受ける。
- allytips（味方向け）:
  - 味方と敵が交戦している地点から遠く離れていても「メガインフェルノボム」で支援できる。マップをよくみて戦況を常に把握しよう。
  - 「ヘクステックマイン」で敵の移動速度を低下させれば、他のスキルで狙いやすくなる。
  - 敵を追跡したり敵から逃げたりするときは「エンジニアボム」で自分を吹き飛ばして壁を飛び越える技が有効。逃げる敵を自分側に吹き飛ばして追いかける方法も大いに役立つ。
- enemytips（敵向け）:
  - ジグスが設置する地雷に注意！踏むとスロウ効果に陥り、他のスキルで追撃されやすくなってしまう。
  - ジグスのスキルの大半はクールダウンが長い。スキル使用直後に攻撃を仕掛けよう。
  - アルティメットスキルの「メガインフェルノボム」は爆破範囲の中心にいるとより大きなダメージを受けてしまう。

### Data Dragon 16.24.1: アイテムの説明（ジグスの表と、あなたの最終ビルド、ほかのプレイヤーの最終ビルドに出たもの。SR の行）
- 出典: DD のまとめ（`_items.md`。HTML を除いた説明）。値が空になっている所は、DD の説明文に数値が入っていないものです。

- **黒炎のトーチ**（Blackfire Torch・2503・2800G）: 魔力80 マナ600 スキルヘイスト20 悪意の炎 ダメージスキルが3秒間、の追加魔法ダメージを与える。 黒炎 「悪意の炎」の影響を受けた敵チャンピオン、エピックモンスター、大型モンスター1体ごとに、魔力が4%増加する。
- **ライアンドリーの仮面**（Liandry's Torment・6653・3000G）: 魔力60 体力300 苦悶 ダメージスキルが敵を燃やし、3秒間、最大体力の2%の魔法ダメージを毎秒与える。 重苦 敵チャンピオンと戦闘状態の間、与えるダメージが毎秒2%(最大6%)増加する。
- **シャドウフレイム**（Shadowflame・4645・3200G）: 魔力110 魔法防御貫通15 シンダーブルーム 体力が40%未満の敵に対する魔法ダメージおよび確定ダメージがクリティカルとなり、ダメージが20%増加する。
- **ルーデン エコー**（Luden's Echo・6655・2750G）: 魔力100 マナ600 スキルヘイスト10 エコー ダメージスキルが6発のエコーを放ち、対象と周囲の敵に追加魔法ダメージを与える。残りのエコーはメインの対象に向かって放たれ、20%のダメージを与える。
- **ラバドン デスキャップ**（Rabadon's Deathcap・3089・3500G）: 魔力130 マジカルオーパス 合計魔力を30%増加させる。
- **ソーサラー シューズ**（Sorcerer's Shoes・3020・1100G）: 魔法防御貫通12 移動速度45
- **アイオニア ブーツ**（Ionian Boots of Lucidity・3158・900G）: スキルヘイスト10 移動速度45 アイオニアン・インサイト 10のサモナースペルヘイストを獲得する。
- **スイフトネス ブーツ**（Boots of Swiftness・3009・1000G）: 移動速度55 俊足 スロウ効果が25%低下する。
- **女神の涙**（Tear of the Goddess・3070・400G）: マナ240 マナフロー (8秒、最大4チャージ) スキルが命中すると最大マナが3(相手がチャンピオンの場合は2倍)増加する。最大360。 手助け 通常攻撃がミニオンに5の物理ダメージを追加で与える。
- **ガーディアン オーブ**（Guardian's Orb・3112・950G）: 魔力50 体力150 治癒: 5秒ごとに、マナを10回復する。マナを獲得できない場合は、代わりに体力を15回復する。
- **詰め替えポーション**（Refillable Potion・2031・150G）: 発動効果(チャージ2回) 体力を12秒間かけて100回復する。 ショップを訪れるとチャージが補充される。
- **ロスト チャプター**（Lost Chapter・3802・1200G）: 魔力40 マナ300 スキルヘイスト10 啓発 レベルアップすると最大マナの20%を3秒かけて回復する。
- **運命の灰**（Fated Ashes・2508・900G）: 魔力30 発火 ダメージスキルが3秒間かけて15の追加魔法ダメージを与える。 モンスターには追加で45の魔法ダメージを与える。
- **サファイア クリスタル**（Sapphire Crystal・1027・300G）: マナ300
- **増魔の書**（Amplifying Tome・1052・400G）: 魔力20
- **輝きのモート**（Glowing Mote・2022・250G）: スキルヘイスト5
- **ストームサージ**（Stormsurge・4646・2800G）: 魔力90 魔法防御貫通15 移動速度6% ストームレイダー チャンピオンに対して、2.5秒以内にその最大体力の25%にあたるダメージを与えると、対象に「スコール」を付与する。 スコール 2秒後、の魔法ダメージを与える。「スコール」が発動する前に対象が倒されると、周囲の敵にダメージを与える。
- **ヴォイド スタッフ**（Void Staff・3135・3000G）: 魔力95 魔法防御貫通40%
- **ホライゾン フォーカス**（Horizon Focus・4628・2700G）: 魔力75 スキルヘイスト25 ハイパーショット 射程600以上でチャンピオンにスキルダメージを与えると、そのチャンピオンを6秒間可視化する。 フォーカス 「ハイパーショット」を発動させると、対象から1400ユニット以内にいる他のすべての敵チャンピオンを3秒間可視化する。
- **マリグナンス**（Malignance・3118・2700G）: 魔力90 マナ600 スキルヘイスト15 嘲り 20のアルティメットスキルヘイストを獲得する。 憎悪の霧 アルティメットスキルでチャンピオンにダメージを与えると、対象の足元の地面が燃え上がり、3秒間、毎秒の魔法ダメージを与えて、対象の魔法防御を低下させる。
- **クリプトブルーム**（Cryptbloom・3137・3000G）: 魔力75 魔法防御貫通30% スキルヘイスト20 死から命へ 自身がダメージを与えたチャンピオンが3秒以内に倒されると、その残骸から新星が発生する。この新星は体力を回復する。

**材料（Data Dragon 16.24.1 の item.json の `from`。コアに出た完成品）**

- 黒炎のトーチ（2,800G） ＝ ロスト チャプター ＋ 運命の灰
- ライアンドリーの仮面（3,000G） ＝ 悲愴な仮面 ＋ 運命の灰
- シャドウフレイム（3,200G） ＝ ヘクステック オルタネーター ＋ ムダニ デカイ ロッド
- ルーデン エコー（2,750G） ＝ ロスト チャプター ＋ ヘクステック オルタネーター
- ラバドン デスキャップ（3,500G） ＝ ムダニ デカイ ロッド ＋ ムダニ デカイ ロッド

### wiki: ジグス（エージェントの読み取り。`research\ziggs_wiki.md` をそのまま入れた）
#### wiki: ジグスのスキル（情報欄の「Last changed」は V26.24）
- **パッシブ**（Short Fuse）: 日本語名は「ショートヒューズ」です（DD）。
  - 欄の値: 「STATIC COOLDOWN: 12」と「SPEED: 1500」です。
  - ツールチップ: 「STATIC COOLDOWN」は「Unaffected by ability haste」、12 は「Cooldown starts on-attack」、1500 は「Attack missile speed, same as basic attacks」です。
  - 効果: 一定時間ごとに、次の通常攻撃が強くなります。追加の魔法ダメージは 20〜184（レベルで上がる）（＋魔力の50%）です（原文「Periodically, Ziggs empowers his next basic attack to deal 20 – 184 (based on level) (+ 50% AP) bonus magic damage」）。
  - レベルごとの値（HTML のツールチップ）: Lv1 20、Lv2 24、Lv3 28、Lv4 32、Lv5 36、Lv6 40、Lv7 48、Lv8 56、Lv9 64、Lv10 72、Lv11 80、Lv12 88、Lv13 100、Lv14 112、Lv15 124、Lv16 136、Lv17 148、Lv18 160 です。
  - 同じツールチップに、Lv19 172 と Lv20 184 も続きます。本文の「184」は Lv20 の値です。どのモードの値かは書かれていません。
  - 式（ツールチップ）: 「16 + 4 per level up to 6, then + 8 per level up to 12, then + 12 per level up to 18」です。
  - 建物への追加（「 」「 」の2つの表示）: 1つ目は「increased by 75% against structures.」、2つ目は「increased to 35 – 322 (based on level) (+ 87.5% AP) against structures.」です。35〜322 も Lv20 までの値で、Lv18 は 280 です（ツールチップ）。
  - 縮む量: スキルを使うたびに、CD が 4/5/6 秒縮みます（原文「Short Fuse's cooldown is reduced by 4 / 5 / 6 (based on level) seconds whenever Ziggs casts an ability.」）。レベルの区切りは Lv1・Lv7・Lv13 です（ツールチップ）。
  - 縮むのは、スキルの詠唱の開始のときです（原文「The cooldown reduction is granted at the start of the abilities' cast time.」）。
  - スキルヘイストでは縮みません（ツールチップ「Unaffected by ability haste」）。
  - 注記: ワードには発動しません。盲目で外れると、CD にはなりますが、ダメージは出ません。回避・ブロックとの関係は「PENDING FOR TEST」です。
  - スペルシールドに防がれません（「Spell shield: Not Blocked」）。ダメージの種類は Proc damage です。
  - 照合: 50% は V10.16「AP ratio increased to 50% AP at all levels from 30% / 40% / 50% (based on level) AP.」と一致します。建物 175%（＋75%）・35〜280（Lv18）・87.5% は V14.18「Structure damage reduced to 175% from 250%.」と一致します。4/5/6 秒は V6.9 と一致します。基本の Lv18 の 160 は、V4.2 の「20 – 160 (based on level)」と一致します。
  - 12秒は、欄と Patch_history のページ末尾のツールチップ（「STATIC CD: 12」）の2か所で一致します。
  - 味方に使える: いいえ（「Affects: Enemies」）。
- **Q**（Bouncing Bomb）: 日本語名は「バウンドボム」です（DD）。
  - 欄の値: コスト マナ 50/55/60/65/70、クールダウン 6/5.5/5/4.5/4 秒、詠唱 0.25秒、射程 850（TARGET RANGE）、「RANGE」1400、「COLLISION RADIUS」180（中心から）、効果範囲 240（中心から）、速度 1700 です。
  - ツールチップ: 850 は「Cast range」、1400 は「Maximum range with bounces, excluding explosion radius」、180 は「Hit detection on bounces」、240 は「Explosion radius」、1700 は「Initial missile」です。
  - 発動: 指定した地点に爆弾を投げます。爆弾は、前へ最大2回跳ねます（原文「bounces forward up to two times」）。短い説明は「bounces twice forward」です。
  - 跳ね方: 跳ねる距離は、最初に投げた距離で決まります。1回の跳ねは、距離にかかわらず 0.495秒です（原文「with the distance traveled each time being based on how far it was originally thrown and each bounce occurring over 0.495 seconds regardless of distance.」）。
  - 爆発: 敵の近くに落ちたとき、地形の中に落ちたとき、最後の跳ねのときに爆発します。周りの敵に魔法ダメージを与えます（原文「The bomb explodes upon landing near an enemy, within terrain, or the final bounce, dealing magic damage to nearby enemies.」）。
  - ダメージ: 80/130/180/230/280（＋魔力の 60/65/70/75/80%）です。
  - 射程の外を指定すると、最大の射程に投げます（「Target at maximum range (clamped)」）。跳ねる向きは、指定した元の地点に合わせます（原文「towards the pre-clamped cast location, causing the bounces to adjust their angle accordingly.」）。
  - 投げる位置: 詠唱が終わったときの位置から投げます。
  - ユニットや地形の上を越えて、投げたり跳ねたりできます（原文「Bouncing Bomb can be thrown or bounce over units/terrain.」）。
  - スペルシールド: 爆発のダメージは防がれます。範囲のほかの敵には当たります。飛び道具を止めるスキル（ヤスオ・ブラウム・サミーラ・メル）に防がれます（「Projectile: Blocked」）。
  - 照合: ダメージと係数は V25.14「Base damage reduced to 80 / 130 / 180 / 230 / 280 from 85 / 135 / 185 / 235 / 285.」「AP ratio changed to 60 / 65 / 70 / 75 / 80% AP from 65% AP at all ranks.」と一致します。コストは V5.6、180 は V13.20「Collision radius increased to 180 units from 150.」と一致します。
  - CD は、欄・Patch_history のページ末尾のツールチップ・DD の3か所で一致します（変更履歴に CD の変更はありません）。射程 850 は DD と一致します。
  - 1か所だけ: 1400・240・速度 1700・0.495秒・詠唱 0.25秒です。
  - 味方に使える: いいえ（「Affects: Enemies」）。
- **W**（Satchel Charge）: 日本語名は「エンジニアボム」です（DD）。
  - 欄の値: コスト マナ 80、クールダウン 20/18/16/14/12 秒、詠唱 0.25秒、射程 1000（TARGET RANGE）、効果範囲 325（中心から）・400（視界）、速度 1750 です。
  - ツールチップ: CD は「Starts on-cast」、325 は「Satchel explosion radius」、400 は「Satchel sight radius」、1750 は「Missile speed」です。
  - 発動: 指定した地点に爆弾を投げます。爆弾は4秒残り、範囲の視界が取れます。時間内にもう一度押すと爆発します。時間が切れると、自動で爆発します。
  - 飛んでいる間にもう一度押すと、落ちたときにすぐ爆発します（原文「If recast while in flight, the charge will explode immediately upon landing.」）。
  - 敵: 爆発で魔法ダメージを与え、0.5秒かけて、爆発の中心から最大 500 の所までノックバックします。地形は越えません（原文「knock them back over 0.5 seconds up to 500 units away from the center of the explosion, though not through terrain.」）。
  - 飛ぶ距離: 中心に近いほど遠くへ飛びます。真上にいると、まっすぐ上に飛びます（原文「Satchel Charge's distance increases with proximity to the charge, resulting in being knocked straight up when aligned directly on top of it.」）。
  - ジグス自身: 爆発に当たると、中心から最大 825 の所までダッシュします（原文「If this hits Ziggs, he will dash up to 825 units away from the center.」）。ダッシュ中も、ほかのスキルを使えます（原文「He can cast any of his abilities during the dash.」）。
  - 跳ばないとき: 移動不能（immobilized）か、移動スキル封じ（grounded）のときは跳びません。テレポート中も跳びません。リコール中は跳びます。
  - ダッシュは、ノックダウンなどで止められます（「Knockdown: Interrupted」。ツールチップ「This mobility ability is a dash and will be interrupted by displacement or knockdown effects.」）。
  - ダメージ: 70/115/160/205/250（＋魔力の50%）です。
  - タワーの処刑（「Demolition Threshold」）: 最大体力の 25/27.5/30/32.5/35% より少ない敵タワーを、爆発で壊します。タワーには raw damage、ほかには area damage です。
  - Spellblade（日本語名見つからず）: 最初の投げは、スキルの使用に数えます。手で爆発させるのは、数えません。
  - スペルシールドと、飛び道具を止めるスキルに防がれます。
  - 照合: ダメージは V26.24「Base damage increased to 70 / 115 / 160 / 205 / 250 from 70 / 105 / 140 / 175 / 210.」と `digest\v2624_w45.md` に一致します。50% は V9.16、CD は V14.3「Cooldown reduced to 20 / 18 / 16 / 14 / 12 seconds from 24 / 21 / 18 / 15 / 12.」、コスト 80 は V13.23、速度 1750 は V3.9、範囲 325 は V3.13、処刑の割合は V6.9 と一致します。
  - CD は、ページ末尾のツールチップと DD とも一致します。射程 1000 は DD と一致します。
  - 食い違い（自分の跳ぶ距離）: 本文は 825 です。V10.2 は「Self knockback distance increased to 500 units from 400.」です。825 への変更は、変更履歴に見つかりません。両方を記録します。
  - 1か所だけ: 4秒・0.5秒・敵の 500・視界 400 です。
  - 味方に使える: いいえ（「Affects: Enemies / Self」。味方は書かれていない）。
- **E**（Hexplosive Minefield）: 日本語名は「ヘクステックマイン」です（DD）。
  - 欄の値: コスト マナ 70/80/90/100/110、クールダウン 16 秒（全ランク）、詠唱 0.25秒、射程 900（TARGET RANGE）、効果範囲 335・135（どちらも中心から）、速度 1550 です。
  - ツールチップ: 335 は「Effective minefield radius」、135 は「Detection and explosion radius of each individual mine」、1550 は「Travel speed to cast location」です。
  - 発動: 指定した地点に、地雷を11個まきます。範囲の視界が2秒取れます。0.5秒後に作動し、最大10秒残ります（原文「Ziggs scatters a cluster of 11 proximity mines over the target location that grant sight of the area for 2 seconds, arming after 0.5 seconds and lasting for up to 10 seconds.」）。
  - 0.5秒のツールチップは「travel time of the mines spreading out plus a brief delay」です。
  - 地雷: 敵か地形に触れると爆発します。魔法ダメージを与え、1.5秒スロウします。爆発の周りの視界が2秒取れます。
  - 同じ敵への減り: 2個目からは 40% です（原文「An enemy takes 40% damage from subsequent mines.」）。
  - ダメージ（1個目）: 30/70/110/150/190（＋魔力の 25/30/35/40/45%）です。
  - ダメージ（2個目から）: 12/28/44/60/76（＋魔力の 10/12/14/16/18%）です。1個目の 40% と一致します（計算で確認）。
  - 最大の合計: 150/350/550/750/950（＋魔力の 125/150/175/200/225%）です。1個目と、2個目からの10個（11個すべて）の和に一致します（計算で確認。例: 30＋12×10＝150、25%＋10%×10＝125%）。
  - スロウ: 10/20/30/40/50%（1.5秒）です。
  - 並び方: 内側の輪に3個（半径は「pending for test」）、外側の輪に8個（半径 200）です。角度は毎回ランダムです。
  - 届く範囲: 地雷1個の範囲が 135 なので、中心から最大 335 です。少し短いことが多いです（原文「It will often be slightly less as the minefield is not guaranteed to be angled the right way for this.」）。
  - プレイヤーが作った地形では、爆発しません。スペルシールドは、1回の爆発だけを防ぎます。飛び道具を止めるスキルに防がれます（「Projectile: Blocked」）。
  - 照合: ダメージ・2個目から・最大の基本値・スロウは V11.16 と一致します。係数は V25.14「AP ratio changed to 25 / 30 / 35 / 40 / 45% AP from 30% AP at all ranks.」と一致します。コスト・1.5秒・40% は V1.0.0.135 と一致します。
  - CD 16 は、欄・ページ末尾のツールチップ・DD の3か所で一致します。射程 900 は DD と一致します。2個目からの係数（10/12/14/16/18%）は、変更履歴にありません（計算では 40% と合う）。
  - 食い違い（地雷1個の範囲）: 欄とツールチップは 135 です。V3.13 は「Detonation radius per mine increased to 150 from 135.」です。その後の変更は、変更履歴に見つかりません。両方を記録します。
  - 1か所だけ: 11個・0.5秒・10秒・2秒・速度 1550 です。
  - 味方に使える: いいえ（「Affects: Enemies」）。
- **R**（Mega Inferno Bomb）: 日本語名は「メガインフェルノボム」です（DD）。
  - 欄の値: コスト マナ 100、クールダウン 120/95/70 秒、詠唱 0.375秒、射程 5000（TARGET RANGE）、効果範囲 525（中心から）・600（視界）、「INNER RADIUS」250（中心から）、速度 2250 です。
  - ツールチップ: 525 は「Explosion radius」、600 は「Area reveal radius」です。
  - 発動: 指定した地点に爆弾を飛ばします。範囲の視界が4秒取れます。着くと爆発し、魔法ダメージを与えます。中心（epicenter）の外の敵には 65% です（原文「The bomb explodes upon arrival to deal magic damage to enemies hit, reduced to 65% against those outside of the epicenter.」）。
  - ダメージ（中心）: 300/500/700（＋魔力の100%）です。
  - ダメージ（外側）: 195/325/455（＋魔力の65%）です。中心の 65% と一致します（計算で確認）。
  - 着くまでの時間: 最大の射程では、詠唱の開始から 2.64秒です。2700 以内では 1.617秒です（原文「Mega Inferno Bomb takes 2.64 seconds from the start of the cast time to land when cast at maximum range (reduced to 1.617 seconds from the start of the cast time when casting within 2700 units).」）。2700 のツールチップは「Estimated」です。
  - 2700 以内は、飛ぶ時間が一定です。それより遠いと、飛ぶ時間は距離÷速度です。
  - 視界: 詠唱が終わるとすぐに始まります。茂みの中と、地形の向こうも見えます（原文「can see into brush and across terrain.」）。
  - 味方には、爆発の少し前まで、範囲の表示が見えません（原文「Allies cannot see Mega Inferno Bomb's area indicator until shortly before the blast.」）。
  - スペルシールドに防がれます。飛び道具を止めるスキルには止められません（「Projectile: Not Blocked」）。
  - 照合: 中心のダメージと係数は V25.14「Maximum base damage increased to 300 / 500 / 700 from 300 / 450 / 600.」「Maximum AP ratio reduced to 100% AP from 110% AP.」と一致します。外側は V25.15「Outer radius damage reduced to 65% from 66.6%.」と一致します。CD は V9.16「Cooldown reduced to 120 / 95 / 70 seconds from 120 / 105 / 90.」・ページ末尾のツールチップ・DD と一致します。速度 2250 と 2700 は V11.12 と一致します。射程 5000 とコスト 100 は DD と一致します。
  - 食い違い（時間）: V11.12 は「Minimum travel time of 1.2 seconds unchanged.」です。注記は「1.617 seconds from the start of the cast time」です。2つの測り方の関係は、書かれていません。両方を記録します。
  - 古い変更: V6.9「Removed: Double damage against minions.」で、ミニオンへの2倍は無くなっています。
  - 1か所だけ: 詠唱 0.375秒・250・600・4秒・2.64秒・1.617秒です。
  - 味方に使える: いいえ（「Affects: Enemies」）。
- **基本ステータス**: 体力 606（＋106/Lv）、マナ 420（＋40）、体力自動回復 6.5（＋0.6）、マナ自動回復 8（＋0.8）（どちらも5秒あたり）、物理防御 21（＋4.7）、魔法防御 30（＋1.3）、攻撃力 55（＋3.1）、移動速度 325、通常攻撃の射程 550（遠隔）です。
  - 攻撃速度 0.656、AS ratio「N/A」（攻撃速度と同じ値、という意味。用語集の原文「show the AS ratio as "N/A" if the two are equal」）、Bonus AS「+2%」、攻撃の振りかぶり 20%、弾速 1500、会心ダメージ 200% です。
  - 当たり判定の半径（Gameplay radius）55、選択の半径 100、Pathing radius 30、選択の高さ 110、通常攻撃の索敵範囲（Acq. radius）800 です。
  - 照合（変更履歴）: マナ 420・成長 40 は V26.24「Base mana reduced to 420 from 480.」「Mana growth increased to 40 from 23.5.」と一致します。体力 606・成長 106・魔法防御の成長 1.3 は V12.10、物理防御 21・成長 4.7 は V14.3、攻撃力 55 は V13.23、マナ自動回復 8 は V8.9、体力自動回復 6.5 は V8.3、移動速度 325 は V4.11、射程 550 は V4.5、振りかぶり 20% は V13.22 と一致します。
  - 攻撃力の成長 3.1・魔法防御 30・自動回復の成長・攻撃速度 0.656 は、情報欄の1か所だけです（Module:ChampionData の値とは一致）。
  - DD の champion.json（16.24.1）とは、攻撃力の成長を除いて、すべて同じです（マナ 420・成長 40 も同じ）。
  - 情報欄のほかの値: 分類 Artillery（旧分類 Mage）、リソース マナ、射程の種類 Ranged、適応型 Magic、役割 Bottom、タグ Long Range・AoE・Magic、発売日 2012-02-01 です。
  - 難易度: 1 です（HTML「This champion has a difficulty rating of 1.」。Module:ChampionData の「difficulty」も 1）。評価は Damage 3、Toughness 1、Control 2、Mobility 2、Utility 1 です。スタイルは 90 です。
  - Trivia の原文: 「Ziggs is the first (so far only) champion to have all his abilities (except innates) be the same type (ground-targeted area of effect).」
- **値段**: 2400 BE / 880 RP（情報欄の「Store price: 2400 | 880」。どちらが BE・RP かは、HTML のカテゴリ名「2400 BE champion」「880 RP champion」で確認しました。Module:ChampionData も「be」2400、「rp」880）。
- **変更履歴**: V26.24 が最新です（情報欄の Last changed と同じ）。V26.20〜V26.23 は、読めた範囲に変更なし（V26.24 の次は V26.03）。
  - V26.24: 「Base mana reduced to 420 from 480.」「Mana growth increased to 40 from 23.5.」、W「Base damage increased to 70 / 115 / 160 / 205 / 250 from 70 / 105 / 140 / 175 / 210.」。`digest\v2624_w45.md`（wiki V26.24 のページ）と同じで、食い違いはありません。本体ページの変更履歴の節も同じです。
  - V26.03: 「Bug Fix: Fixed an issue where his VO wouldn't trigger during his Run animation.」（声だけ）。
  - それより前の大きな変更（1）V25.14: Q のダメージと係数（上の照合）、E「AP ratio changed to 25 / 30 / 35 / 40 / 45% AP from 30% AP at all ranks.」、R の中心「300 / 500 / 700」「100% AP」。
  - それより前の大きな変更（2）V25.15: R「Outer radius damage reduced to 65% from 66.6%.」。
  - それより前の大きな変更（3）V14.18: パッシブ「Structure damage reduced to 175% from 250%.」。

#### wiki: モード別の違い（Map-Specific Differences）
| スキル | 違い（原文） |
|---|---|
| パッシブ | ARAM differences: 「Damage to structures changed to 150%.」 / Swiftplay differences: 記載なし（ほかに Arena differences「AP ratio changed to 75% AP.」。使わない） |
| Q | ARAM differences: 「AP ratio changed to 60 / 62.5 / 65 / 67.5 / 70% AP.」「Deals 80% damage to minions (60% total).」 / Swiftplay differences: 「AP ratio changed to 75% AP.」（ほかに Arena differences。使わない） |
| W | ARAM differences: 「Tower execute threshold changed to 12.5 / 15 / 17.5 / 20 / 22.5% of turret's maximum health.」「Deals 80% damage to minions (60% total).」 / Swiftplay differences: 「Cooldown changed to 18 / 16 / 14 / 12 / 10 seconds.」（ほかに Arena differences。使わない） |
| E | ARAM differences: 「First hit AP ratio changed to 25 / 27.5 / 30 / 32.5 / 35% AP.」「Field duration changed to 7 seconds.」「Deals 80% damage to minions (60% total).」 / Swiftplay differences: 記載なし（ほかに Arena differences。使わない） |
| R | ARAM differences: 「Deals 80% damage to minions (60% total).」 / Swiftplay differences: 記載なし（ほかに Arena differences。使わない） |

- **ARAM の違いの数**: 5つ（I・Q・W・E・R）です。`dl\wiki\mapchanges_aram_raw.lua` の「Ziggs I」「Ziggs Q」「Ziggs W」「Ziggs E」「Ziggs R」（373〜391行）と、数も中身も一致します。lua の書き方は「{{ap|60 to 70}}」などで、ページでは「60 / 62.5 / 65 / 67.5 / 70」と5段階に展開されています。
- **SR の値との比べ**（ページの値から）:
  - パッシブ: 建物へは、SR が +75%（175%）、ARAM が 150% です。
  - Q: 係数は、SR が 60/65/70/75/80%、ARAM が 60/62.5/65/67.5/70% です。ランク1は同じで、ランク5は 10ポイント低いです（計算）。
  - W: 処刑の割合は、SR が 25/27.5/30/32.5/35%、ARAM が 12.5/15/17.5/20/22.5% です。どのランクも 12.5ポイント低いです（計算）。
  - E: 1個目の係数は、SR が 25/30/35/40/45%、ARAM が 25/27.5/30/32.5/35% です。2個目からの係数（SR 10/12/14/16/18%）が ARAM で変わるかは、書かれていません。
  - E: 地雷の残る時間は、SR が最大10秒、ARAM が7秒です。
  - ミニオン: Q・W・E・R とも「Deals 80% damage to minions (60% total).」です。「(60% total)」の内訳は、ページに説明がありません。
- **Swiftplay の違い**（1行ずつ）: Q「AP ratio changed to 75% AP.」、W「Cooldown changed to 18 / 16 / 14 / 12 / 10 seconds.」。パッシブ・E・R は記載なし。
- **確かめ方**: 元の HTML のタブ名（data-title）で確かめました。「Map-Specific Differences」の欄は5つ（P・Q・W・E・R）です。中身は、ARAM differences 5つ、Swiftplay differences 2つ（Q・W）、Arena differences 5つです。
- **チャンピオン全体の補正**（情報欄の「Special statistics」）:
  - ARAM のタブ: 「Damage Dealt」「-8%」、「Damage Received」「+20%」、「Ability Haste」「-20」です。与えるダメージ −8%、受けるダメージ +20%、スキルヘイスト −20 です。
  - Module:ChampionData（`dl\wiki\championdata_raw.lua`）の aram も、「dmg_dealt」0.92、「dmg_taken」1.2、「ability_haste」−20 で、同じです。`digest\mayhem_overrides.md` の「ARAM の調整」（−8%・+20%・−20）とも同じです。
  - Swiftplay のタブ: 値が無く、空です。
  - Arena のタブ: 体力の成長だけが違います（「606 (+ 123)」「606 – 2697」。Module の「ar」の「hp_lvl」17）。使いません。
  - ほかのタブ: Nexus Blitz（−5% / +0% / スキルヘイスト −10）、One For All（+0% / −5%）、Ultra Rapid Fire と Ultimate Spellbook（+0% / +0%）です。使いません。
  - テキストの変換では、どの値がどのモードかが分かりません（タブ名が落ちて、値だけが並ぶ）。HTML で確かめました。
- **ARAM: Mayhem** の記載: 読めた範囲に無し。本体ページ・Patch_history・Strategy の、HTML とテキストのどれにも「Mayhem」の語がありません。
  - 参考（`digest\mayhem_overrides.md` と `dl\wiki\aram_mayhem_raw.txt` 1143〜1148行）: ジグスのメイヘムの表の原文は「Damage dealt changed to -10% from -13%.」「Damage received changed to +10% from +20%.」「Abilities' damage to minions increased to 100% from 60%.」です。
  - **食い違い（与えるダメージ）**: メイヘムの表の「from -13%」は、ARAM の値（−8%）と合いません。3つを記録します。ARAM のタブ −8%、Module の aram 0.92（−8%）、メイヘムの表「from -13%」（メイヘムでの値は −10%）です。どれが正しいかは、ページからは分かりません。
  - 受けるダメージの「from +20%」は、ARAM のタブ（+20%）と合います。ミニオンの「from 60%」は、ARAM の違いの「(60% total)」と同じ値です。
  - スキルヘイスト −20 は、メイヘムの表にありません。ARAM: Mayhem のページの説明（「ARAM: Mayhem features all overrides from regular ARAM plus an additional layer of overrides」）から、メイヘムでも −20 のままとみられます（推測）。
  - パッシブの CD（12秒）は、スキルヘイストで縮みません（ツールチップ「Unaffected by ability haste」）。なので、スキルヘイスト −20 の影響も受けません（ツールチップから）。
- **読めた範囲**:
  - 本体ページのテキスト `wikitext\Ziggs.txt`: 1〜2408行（全部）。情報欄と基本ステータスは 1〜220行、スキルは 222〜763行、スキンは 765〜1193行、ページ内の変更履歴は 1195〜1824行、Trivia は 1826〜1867行、用語集・参考文献は 1869〜2408行です。
  - Patch_history `wikitext\Ziggs_Patch_history.txt`: 1〜761行（全部）。
  - Strategy `wikitext\Ziggs_Strategy.txt`: 1〜139行（全部）。
  - 元の HTML `dl\wiki\Ziggs.html`: タブ名（data-title）、Notes のタブ、ツールチップ（title 属性）、レベルごとの値（data-bot-values）と式（data-displayformula）、値段のカテゴリ、難易度、フッターを、スクリプトで探しました。`dl\wiki\Ziggs_Strategy.html` は、推奨アイテムの表・バナー・フッターを探しました。
  - フッター: 本体ページ「This page was last edited on 29 September 2026, at 17:57.」、Patch_history「This page was last edited on 8 December 2026, at 20:21.」、Strategy「This page was last edited on 16 December 2024, at 01:06.」。
  - 本体ページのフッターは9月ですが、情報欄（Last changed V26.24）・マナ・W のダメージは、V26.24 の値です。Module のデータから表示しているためとみられます（推測）。
  - `dl\wiki\mapchanges_aram_raw.lua`: ジグスのキーの行（373〜391行）。`dl\wiki\championdata_raw.lua`: ジグスの項目（全部）。`dl\wiki\aram_mayhem_raw.txt`: ジグスの行（1143〜1148行）。
  - DD `digest\dd\Ziggs.md`: 1〜16行（全部）。DD の champion.json と item.json（16.24.1 の en_US。`claude_works\data\static\ddragon\`）。
  - `digest\mayhem_overrides.md`（全部）、`digest\v2624_w45.md`（全部）、`wikitext\V26.24.txt` のジグスの節（437〜447行）。

#### wiki: Strategy（最終編集 2024-12-16 01:06。アーカイブ）
- バナーの原文: 「the League of Legends Wiki has decided to retire strategy pages and would recommend using other platforms (such as YouTube) to find guides.」「This page continues to exist for archive purposes.」
- フッターの原文: 「This page was last edited on 16 December 2024, at 01:06.」（`dl\wiki\Ziggs_Strategy.html`）
- 節: 「Champion Spotlight」（テキスト無し）、「Recommended Items」、「Tips」（Playing As・Playing Against）、「Tricks」（Ability Usage・Mastery Usage・Item Usage・Countering）です。「Mastery Usage」は、見出しだけで中身がありません。
- 「Recommended Items」の表（Summoner's Rift・Twisted Treeline・Howling Abyss）は、見出しの「Starting」だけで、アイテムがありません。HTML でも同じです。
- 「Tips」の6段落は、DD の allytips・enemytips とほぼ同じ内容です。
- **要約**（照合で「合う」だった文から。メイヘムに関わるものを先に。数値は使いません）:
  - 遠くからの削り: R は射程がとても長いので、離れた所の戦いにも撃てます（S1）。
  - R の置き方: 敵チームの多くに当たる所に置きます（S13）。中心にいる敵ほど、大きなダメージになります（S8・S46）。
  - E の使い方: 地雷でスロウさせると、ほかのスキルが当てやすくなります（S2・S5）。
  - 連携: W で敵を地雷の中へ飛ばし、スロウの間に R を当てます（S19）。W と E で、敵の動く向きを決め、Q や R を当てやすくします（S25）。
  - W で引き寄せる: 爆弾を敵の向こう側で爆発させると、敵を自分の方へ飛ばせます。通常攻撃やスキルの届く距離に入れられます（S20）。
  - W を残す: 集団戦では W を残しておき、逃げるためか、チャネリング（詠唱を続けるスキル）を止めるために使います（S21）。
  - W で自分を飛ばす: 追うときにも逃げるときにも使えます（S3）。W を置いて近くに立つと、すぐに跳べるので、相手は近づきにくくなります（S24）。
  - 味方との合わせ: R は、味方の範囲の行動妨害と合わせやすいです（S16）。
  - 視界: W・E・R で、霧の中の視界が取れます（S17）。茂みの中まで見えると書かれているのは R だけです（本体ページ）。
  - 相手から見た弱点: ジグスは動けるスキルが少なく、柔らかく、よけやすいスキルに頼ります（S53）。スキルを使った後が狙い目です（S6・S7・S45）。
  - 相手から見た弱点: Q は、跳ねる間に下をくぐってよけられます（S41）。
  - 相手から見た弱点: スペルシールドは、地雷1個しか防げません。W か R のために残すのがよいです（S49〜S51）。
- **Strategy の文の照合**（単位は1つの文です。見出し・バナー・冒頭の引用「Some things must remain buried.」は数えません。全62文です。S は文の番号です）:
  - 合う（34）:
    - S1「Even if you're far from a fight you can still help from afar with Mega Inferno Bomb.」→ R の射程は 5000 です。
    - S2「Slowing your enemies with Hexplosive Minefield makes it easier to land other abilities.」→ E の地雷は 10〜50% のスロウ（1.5秒）です。
    - S3「Knocking yourself over walls with Satchel Charge can be great when chasing after or escaping from enemies.」→ W の爆発で、ジグスは最大 825 ダッシュします。壁を越える点は、本体ページに明記がありません。DD の allytips に「壁を飛び越える技が有効」とあります。
    - S4「Don't step on Ziggs' mines!」→ 地雷は、敵が触れると爆発します。
    - S5「They'll slow you and make it much easier for him to hit you with his other abilities.」→ S2 と同じです。
    - S6「Many of Ziggs' abilities have long cooldowns.」→ W 20〜12秒、E 16秒（ランクで縮まない）、R 120/95/70秒です。DD の enemytips も「スキルの大半はクールダウンが長い」です。
    - S7「Try catching him just after he's used his abilities.」→ S6 と同じです。守りのスキルは、W のダッシュだけです。
    - S8「Ziggs' ultimate, Mega Inferno Bomb, deals more damage in the center of the explosion.」→ 中心の外は 65% です。
    - S9「The increased damage from Short Fuse can be used to better last hit minions or harass an enemy champion.」→ パッシブは、次の通常攻撃に魔法ダメージを足します（ワードには発動しない）。
    - S10「Mega Inferno Bomb can be used on enemies near a turret to force them to back off.」→ R の射程と範囲ダメージが前提で、合います。相手が下がるかは、確かめられません。
    - S13「Place your Mega Inferno Bomb where it will hit most of the enemy team.」→ R は範囲 525 の範囲ダメージです。
    - S16「Mega Inferno Bomb works well with a strong allied AoE crowd control, like Amumu's Curse of the Sad Mummy or Sona's Crescendo.」→ R は、落ちるまで 1.617〜2.64秒かかります。アムム・ソナのスキルは、このページで確かめられません。
    - S17「Satchel Charge, Hexplosive Minefield (when placed/detonated by enemies), and Mega Inferno Bomb will grant vision inside brush and in the fog of war.」→ W（4秒）・E（まいたとき2秒、爆発のとき2秒）・R（4秒）は、どれも視界が取れます。茂みの中が見えると書かれているのは R だけです。
    - S18「You can use Mega Inferno Bomb's great range to gank other lanes efficiently.」→ 射程 5000 が前提で、合います。ほかのレーンは SR の話です。
    - S19「You can use Satchel Charge to throw an enemy into a Hexplosive Minefield and quickly you can use the slow to land a perfect Mega Inferno Bomb.」→ W のノックバック（最大 500）、E のスロウ、R で合います。
    - S20「If your passive is up, or an enemy is escaping, you can use Satchel Charge to bounce the enemy towards you to put them into autoattack/skill range.」→ 敵は、爆発の中心から離れる向きに飛びます。
    - S21「It's recommended to save Satchel Charge in teamfights to make a quick escape for or to interrupt channeled spells such as Katarina's Death Lotus, and Karthus' Requiem.」→ ノックバックは airborne です。本体ページの用語集では、airborne はチャネリングを止めます（原文「Interrupts ... all channeled and charged abilities」）。カタリナ・カーサスのスキルは、このページで確かめられません。
    - S22「Bouncing Bomb has a fast travel time meaning it is a strong tool for harass especially when combined with Short Fuse to play the hit and run game.」→ Q は速度 1700、CD 6〜4秒です。
    - S23「Satchel Charge can be used offensively too.」→ W は、ダメージとノックバックがあります。
    - S24「Placing it in the middle of your lane and walking around it will make your lane opponents scared of getting too close, as you can activate it for a huge leap.」→ 爆弾は4秒残り、いつでも爆発させて跳べます。
    - S25「Satchel Charge combined with Hexplosive Minefield is a very powerful zoning tool, and can force your enemy to walk in the direction you choose, making it easy to land a Bouncing Bomb or a Mega Inferno Bomb.」→ W のノックバックと E の地雷で合います。
    - S26「Hexplosive Minefield can choke off large portions of jungle routes which effectively deters chasing enemy champions.」→ 地雷は中心から最大 335 に広がり、最大10秒（ARAM は7秒）残ります。ジャングルは SR の話です。
    - S30「Ziggs naturally suffers from long cooldowns and the high mana costs.」→ CD の部分は S6 と同じです。マナ: ランク1の1周のコストは 50＋80＋70＋100＝300 で、基本マナ 420 の7割ほどです（計算）。ほかのチャンピオンとの比べは、確かめられません。
    - S41「With proper timing, Ziggs' Bouncing Bomb can be dodged by running underneath it in between bounces.」→ 爆弾はユニットの上を越えて跳ね、敵の近くに落ちたときに爆発します。
    - S42「Try to avoid fighting Ziggs in the jungle, as Hexplosive Minefield can block off potential escape routes and the narrow pathways make it easier for him to land all his abilities, including Mega Inferno Bomb.」→ S26 と同じです。ジャングルは SR の話です。
    - S43「Ziggs deals mostly magic damage.」→ 4つのスキルとパッシブは、どれも魔法ダメージです。
    - S44「Building magic resistance items will reduce your damage taken.」→ 本体ページの用語集では、魔法ダメージは魔法防御で減ります。
    - S45「All of Ziggs' spells except Bouncing Bomb have a very long cooldown at early levels; engage him after he finishes casting his abilities.」→ ランク1で W 20秒、E 16秒、R 120秒、Q 6秒です。
    - S46「Stay away from the center of his Mega Inferno Bomb, as the spell will deal less damage if you are outside the center.」→ S8 と同じです。
    - S48「Stay away from his Hexplosive Minefield to avoid the slow.」→ S2 と同じです。
    - S49「Keep in mind that spell shields will only allow you to avoid a single Minefield.」→ 注記の原文「Spell shield will block the effects of a single detonation.」と合います。
    - S50「All other will still detonate.」→ S49 と同じです。
    - S51「Don't use spellshields to block that ability; instead save them for Satchel Charge or Mega Inferno Bomb」→ W と R は、スペルシールドに防がれます（「Spell shield: Blocked」）。
    - S53「Ziggs is not very mobile, is squishy, and is reliant on abilities that are rather easy to dodge.」→ 評価は Mobility 2・Toughness 1 です。動けるスキルは W だけです。スキルはどれも地点指定の範囲で、飛ぶ時間か遅れがあります（Trivia の原文「ground-targeted area of effect」）。
  - 合わない（1）＝ **使わない文**:
    - S27「Bouncing Bomb's range is greater than the enemy's vision range when thrown at maximum range with three bounces.」→ 今の Q は「bounces forward up to two times」（短い説明は「bounces twice forward」）で、「three bounces」と合いません。最初の着地を数えた言い方の可能性もあります（推測）。敵の視界の広さは、このページにありません。
  - 確かめられない（27）:
    - S11「It is also a very effective means of lane control, especially when your jungler is pre-occupied elsewhere or too low to gank a lane.」→ SR のレーンとジャングルの話です。
    - S12「Also extremely efficient at objective stealing, but requires vision and good timing due to delay.」→ 遅れの部分は合います（1.617〜2.64秒）。中立の大型モンスターを取る強さは、確かめられません。
    - S14「Mega Inferno Bomb is excellent to ruin an enemy push: it can wipe out an army of minions and heavily damage several enemy champions, …」→ ミニオンへの2倍は V6.9 で無くなりました。ARAM ではミニオンに「80%（60% total）」です。ミニオンの体力はこのページに無いので、ウェーブを倒せるかは確かめられません。
    - S15「Wait for the enemy team to be as close as possible without risking to damage allied turret for maximum efficiency.」→ 意味があいまいです。R は敵だけに当たります（「Affects: Enemies」）。
    - S28「Enemies won't be able to see the bombs until the last second, so use this to effectively land Bouncing Bomb harass at a safe distance.」→ S27（合わない）を前提にした文です。敵の視界の広さは、このページにありません。
    - S29「Using Ignite on a fleeing foe allows you to land Mega Inferno Bomb and pick up a kill.」→ イグナイトの効果は、このページにありません。
    - S31「Itemize to counteract these deficiencies.」→ アイテムの話です。
    - S32「Morellonomicon is a strong item on Ziggs, providing AP, cooldown reduction, and mana regeneration.」→ アイテムの性能です。モレロノミコンは DD にあります。
    - S33「Sheen works well with Short Fuse.」→ アイテムとの関係は、このページにありません。シーンは DD にあります。
    - S34「It can be later turned into Lich Bane.」→ アイテムの話です。リッチ ベインは DD にあります。
    - S35「Athene's Unholy Grail gives Ziggs everything he needs, intense mana regeneration, cooldown reduction, and of course ability power.」→ Athene's Unholy Grail（日本語名見つからず）は、DD 16.24.1 にありません。
    - S36「Grabbing an early Chalice of Harmony is good laning choice because of its high Mana regeneration and magic resistance, …」→ 調和の聖杯は、DD に id 773028 だけがあります（map 12 は true、map 11 は false）。
    - S37「Additionally, consider building Tear of the Goddess, as his Bouncing Bomb is spammable in high ranks and cooldown reduction.」→ Q の CD はランク5で4秒で、短いのは合います。女神の涙は DD にあります。アイテムの勧めは確かめられません。
    - S38「This can later be built into an Archangel's Staff and later Seraph's Embrace which will grant Ziggs more protection for some mana cost.」→ アークエンジェル スタッフとセラフ エンブレイスは DD にあります（セラフ エンブレイスは purchasable が false）。
    - S39「Getting early Boots of Speed will allow you to better avoid Bouncing Bomb.」→ アイテムの話です。「Boots of Speed」の名前は DD に id 771001 だけで、id 1001 の名前は「Boots」（日本語はどちらもブーツ）です。
    - S40「Later in the game, it can be upgraded into Boots of Swiftness giving you an easier time avoiding all of his spells.」→ スイフトネス ブーツは DD にあります。
    - S47「You can tell when where it will land by the circle it creates before it lands.」→ 本体ページには「味方には爆発の少し前まで表示が見えない」とだけあります。敵に円が見えるかは、書かれていません。
    - S52「Ziggs main champion counterpicks tend to be assassins with strong gap closers.」→ 相性の話です。
    - S54「For those reasons, champions like Zed, LeBlanc, and Katarina.」→ ゼド・ルブラン・カタリナのキットは、このページにありません（文が途中で切れている）。
    - S55「They all have means of avoiding Hexplosive Minefield and killing Ziggs.」→ S54 と同じです。
    - S56「Other assassin worthy of mention is Master Yi.」→ マスター・イーのキットは、このページにありません。
    - S57「He has difficulties dodging Hexplosive Minefield, but that is not a problem since he can't be slowed, …」→ S56 と同じです。
    - S58「Apart from assassins, champions such as Vladimir and Nidalee have the sustain needed to shrug off Ziggs' poke.」→ ブラッドミア・ニダリーのキットは、このページにありません。
    - S59「Nidalee also has the mobility needed to dodge Ziggs' abilities, while Vladimir scales extremely well into late game.」→ S58 と同じです。
    - S60「Other options to deal with Ziggs include: champions that can rival his range (Xerath, Syndra) or very mobile mages (Ahri, Kennen)」→ ゼラス・シンドラ・アーリ・ケネンの射程と機動力は、このページにありません。
    - S61「Ziggs excels at countering short ranged or melee champions that have weak sustain and no gap closers, including but not limited to Cho'Gath, Ryze, Swain, and Orianna.」→ チョ＝ガス・ライズ・スウェイン・オリアナのキットは、このページにありません。
    - S62「Avoid playing them against Ziggs.」→ S61 と同じです。
  - 数: 合う 34、合わない 1、確かめられない 27（合計 62）。
  - アイテムの文（S31〜S40）は、今のアイテムがあるかだけを、DD 16.24.1 の item.json で見ました。勧めとしては使いません。

#### wiki: DD との違い
- 難易度: DD の info.difficulty は 4 です。wiki は 1（「This champion has a difficulty rating of 1.」。Module:ChampionData も 1）です。両方を記録します。
- DD の info のほかの値（champion.json）: attack 2、defense 4、magic 9 です。wiki の評価（Damage 3、Toughness 1、Control 2、Mobility 2、Utility 1）とは、項目が違います。
- パッシブ: DD は「一定時間ごとに、次の通常攻撃に追加魔法ダメージがつく。スキルを使用するたびに、次の追加ダメージまでの時間が短くなる。」だけです。建物への追加（+75%）と、数値（12秒、4/5/6 秒）は wiki にだけあります。
- W: DD は「体力が減った敵タワーを…破壊できる」で、割合がありません。wiki は 25/27.5/30/32.5/35%（ARAM は 12.5/15/17.5/20/22.5%）です。
- W: DD は「ジグスも弾き飛ばされるがダメージは受けない」です。wiki は「dash up to 825 units away from the center」で、ジグスがダメージを受けないとは書いていません（「Affects: Enemies / Self」）。
- E: DD は「同じ敵が地雷を起爆させた場合は与えるダメージが減少する」で、割合がありません。wiki は 40% です。
- 攻撃力の成長: DD の champion.json は 0 です。wiki は +3.1 です。DD の 0 は、16.24.1 と 16.23.1 の173体すべてで同じなので、ジグスだけの違いではありません。
- 同じもの: クールダウン（Q 6/5.5/5/4.5/4、W 20/18/16/14/12、E 16、R 120/95/70）、コスト（Q 50/55/60/65/70、W 80、E 70/80/90/100/110、R 100）、射程（Q 850、W 1000、E 900、R 5000）。基本ステータス（V26.24 のマナ 420・成長 40 を含む）。
- Q の「RANGE 1400」（跳ねを含む最大）は、wiki にだけあります。

#### 取得できなかった項目（wiki・ジグス）
- Strategy の「Recommended Items」の表の中身（テキストと HTML のどちらも、見出しの「Starting」だけ）。「Champion Spotlight」（テキスト無し）。「Mastery Usage」（見出しだけ）。
- E の内側の輪の半径（「radius pending for test」）。
- パッシブと、回避・ブロックとの関係（「PENDING FOR TEST」）。
- ARAM の E の、2個目からの地雷の係数（「First hit」の値だけが書かれている）。
- 「(60% total)」の内訳（ページに説明なし）。
- ARAM の与えるダメージの食い違い（ARAM のタブと Module は −8%、メイヘムの表は「from -13%」）の、どちらが正しいか。
- W の自分の跳ぶ距離（本文 825、V10.2 は 500）と、E の地雷1個の範囲（欄 135、V3.13 は 150）の、どちらが正しいか。
- R の飛ぶ時間（V11.12 の 1.2秒と、注記の 1.617秒）の関係。
- パッシブの Lv19・Lv20 の値（172・184）が、どのモードの値か。
- Swiftplay のパッシブ・E・R の違い（記載なし。情報欄の Swiftplay のタブも空）。

### あなたの試合: ジグス（`user_w45.py`）

- 入力
  - processed（12/12 19:08 の build_dataset。595試合）: SR は 12/12 18:21 開始の試合まで、メイヘムは 12/12 15:01 開始の試合まで。
  - processed に無い LCU の試合: 20試合（うちメイヘム 17試合。12/13 02:2x の fetch_lcu で入った試合を含む）。build_dataset.py の lcu_game_to_info() と process_game() で、メモリ上だけで同じ形に変換した（集計表には、まだ入っていない）。
  - あなたのメイヘム（リメイクを除く）: 158試合（12/13 02:00 開始の試合まで）。
- 勝率は Wilson の95%区間。10試合未満は（参考）。リメイク・Bot・練習・チュートリアルは勝率から除く。
- LCU の試合は、味方への回復・シールドと死亡時間が0、ポジションと challenges の列が空（CLAUDE.md）。ダメージ比率・被ダメ＋軽減の比率・KP は計算した値（dmg_share・tank_share・kp_calc）。
- **ほかのプレイヤーの節は、集計だけ**です（シートにも集計だけを書く。試合ごとの日時・相手の名前は書かない）。

#### ジグスを使った試合（全キュー。リメイク等も表に残す）

| 開始 | キュー | 取得元 | 勝敗 | K/D/A | ダメージ比率 | 被ダメ＋軽減の比率 | KP（計算） | デス/10分 | 試合時間 | オーグメント | 最終ビルド | 勝率から |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 12/12 23:58 | メイヘム | LCU だけ | 負け | 5/12/25 | 15.7% | 11.8% | 65% | 7.59 | 15.8分 | 運命の武器 / 変力装置 / 魔法的思考 / 超特大の雪玉！ | ルーデン エコー / ソーサラー シューズ / シャドウフレイム / ストームサージ / 枯死の宝石 / ブラスティング ワンド | 入れる |

- 12/12 23:58: 心の鋼（最終ビルド） なし、ワーモグ アーマー なし、聖体（オーグメント） なし。味方のキル 46・相手のキル 55（チームのキルの差）

- **キュー別（勝率に入れる試合）**: メイヘム 0-1 0% [0–79]（参考）
- 12/12 23:58 の試合のダメージ比率は、あなたのメイヘム 158試合（リメイクを除く）の中で 28位。

#### メイヘムの同じ試合の同クラスとの比べ（あなたの試合）
- クラスは Data Dragon のタグの1つ目（Mage = メイジ）。

| 開始 | あなた（ダメ比 / 被ダメ比 / デス/10分 / KDA） | 同クラスの他プレイヤー（人数・チャンプ） | 他の平均（ダメ比 / 被ダメ比 / デス/10分 / KDA） | ダメ比の差 |
|---|---|---|---|---|
| 12/12 23:58 | 15.7% / 11.8% / 7.59 / 2.50 | 2人（オーロラ、オレリオン・ソル） | 28.4% / 14.1% / 6.32 / 3.75 | −12.7ポイント |

- 参考（12/12 23:58）: 同じ試合の他プレイヤー全員（9人）の平均のダメージ比率 20.5%、被ダメ＋軽減の比率 20.9%。
- **試合ごとの差の平均**: −12.7ポイント（同クラスがいた 1試合 / 1試合。集計表 13-2 と同じ定義）

#### メイヘムで、あなた以外のジグス（あなたを除く両チーム。リメイクを除いた試合。集計だけ）
- （公開するメタメモでは、相手・味方にいたときのあなたのチームの勝敗と、3人未満の体の内訳・範囲・ビルド・オーグメントは載せていない。担当メモ 7章と同じ決まり。数え方は第34・35波と同じ）
- **人数と平均**: 11人。ダメージ比率の平均 **28.0%**、被ダメ＋軽減の比率の平均 9.2%（第34・35波と同じ定義）。
- 内訳: 味方 4人・相手 7人。
- ダメージ比率の範囲: 16.3%〜48.2%（中央値 22.9%）。
- そのジグスたちの K/D/A の平均: 11.4 / 7.0 / 28.4、デス/10分の平均 3.75。
- 最終ビルドに入っていた人数（11人中。多い順の上位12。消耗品・靴も数えた）: シャドウフレイム 9人、ソーサラー シューズ 7人、ルーデン エコー 7人、ラバドン デスキャップ 7人、ライアンドリーの仮面 5人、ストームサージ 5人、ヴォイド スタッフ 3人、ホライゾン フォーカス 2人、黒炎のトーチ 2人、マリグナンス 2人、ロスト チャプター 2人、クリプトブルーム 1人
- うち、心の鋼 0人・ワーモグ アーマー 0人。
- オーグメントを選んでいた人数（11人中。多い順の上位12。勝率は出さない）: ツインファイア 4人、究極再帰 2人、変力装置 2人、偉大なる悪 2人、ヘビー 2人、（GoH_PentakillAug_Generic） 2人、ジュエル ガントレット 2人、無限再帰 2人、マジックミサイル 2人、一発屋 2人、ブンブン！ 2人、アーフのチャンピオン 1人

#### ジグスに倒されたデス（deaths の killer がジグス）
- 全キュー 21回、うちメイヘム 11回（processed の deaths.csv と、タイムラインのある LCU の試合）。キュー別: メイヘム 11回、Bot 6回、スイフト 4回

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
| ジグス（`ziggs`） | 遠隔・スキル型 | B（#60・勝率 49.68%・ピック率 6.86%。▼4） | C・#79・49.32%・6.06% | コア 同じ・完成品 同じ・靴 違う | 未所持・今週の無料ローテでもない（12/13 02:28 の取得）。これまでのクライアントの記録（保存した所持一覧の版）で無料ローテだったのは 11/24・11/29 の記録。値段 2400 BE / 880 RP（wiki） | DD 4 / wiki 1（1〜3） | 1試合 / 0試合 | 11人・28.0%（被ダメ＋軽減 9.2%） |

- **ジグス**: ジグスは **B（#60・勝率 49.68%・ピック率 6.86%。▼4）**です（arammayhem。データ日 12/11）。遠隔シート 3-1（11/23）では「交換を探す」の段の遠隔・スキル型の行（#84 C・無料ローテ）でした。今は B なので、3-1 の段の決め方（Tier が S+・S なら「取る」、A・B なら「取ってよい」、C なら「交換を探す」）では「**取ってよい**」にあたります（3-1 の表は変えていません）。届け方は遠隔・スキル型で、同じ段の中では先に取る型です（同じ段の中は、遠隔・スキル型 → 遠隔・通常攻撃型 → 近接・遠隔スキル持ち → 近接・遠隔スキルなしの順）。難易度は DD 4 で、好みに合わないの決まり（難易度 8 以上・主クラスがアサシン・味方に使う技が2つ以上）には当たりません。

- **ジグス**: 8-4（35体の表）の14番目: 「| 14 | ジグス | 4 | 2 | ○ | ○ | — | ○ | — 1/5 | ○ | #79 C・49.32% | 交換を探す | 無料ローテ（11/24 に見た） | −10%／+10% | 0 | 9人・27.2% | なし |」。TF・アーリ型の6つ（B）で **4/6**、ケイトリン・アッシュの6つ（A）で 2/6。B の中身（メタメモ）: M1 W 1000、M2 W ノックバック（自分も飛ぶ）・E スロウ、M3 —（W は CD 12秒、E 900 は CD 16秒、Q 850）、M4 DD 4、M5 — 1/5、M6 ジュエル ガントレット（11.46%）・縮小エンジン（15.63%）・ブンブン！（13.80%）・変力装置（8.45%）・ヘクステック ソウル（4.71%）。A の中身（メタメモの表の列は T1・T3・T5・T6。T2 は M2、T4 は M4 と同じ決め方）: T1 —（基本 550）、T2 ○（M2 と同じ）、T3 —（W 1000 は CD 12秒）、T4 ○（M4 と同じ。DD 4）、T5 — 0/5、T6 — なし。

### 取得できなかった項目（第45波・ジグス）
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
