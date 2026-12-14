# メタメモ（ゼラスのメイヘム用シート。第45波）

作成日: 2026-12-13

| 項目 | 内容 |
|---|---|
| 目的 | 12/13 の依頼「ボリベア、ジグス、レル、ナサス、オレリアンソル、ユナラ、ジグス、エズリアル、ドレイブンのメイヘムのmd fileを作成してください。他にも遠距離である程度強いチャンピオンは含めてください」への調査です。12/13 のあなたの回答で、新しく10体のメイヘム用シートを1枚ずつ作りました（読み手はあなた。ボリベア・オレリオン・ソル・ドレイヴンは前のシートのまま）。このファイルはゼラスの分です（ほかの遠隔（Tier B 以上でシートが無かった5体）の1体） |
| シート | [ゼラス（メイヘム用）](../mayhem/cheatsheet_xerath_mayhem_26.23.md) |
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
| 2026-12-13 02:27:15 | https://arammayhem.com/build/xerath/ | 200 462,319 |
| 2026-12-13 02:27:54 | https://wiki.leagueoflegends.com/en-us/Xerath | 200 746,624 |
| 2026-12-13 02:27:57 | https://wiki.leagueoflegends.com/en-us/Xerath/Patch_history | 200 292,998 |
| 2026-12-13 02:28:00 | https://wiki.leagueoflegends.com/en-us/Xerath/Strategy | 200 211,799 |
| 2026-12-13 02:29:01 | https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem?action=raw | 200 68,358 |
| 2026-12-13 02:29:04 | https://wiki.leagueoflegends.com/en-us/Module:ChampionData/data?action=raw | 200 392,292 |
| 2026-12-13 02:29:06 | https://wiki.leagueoflegends.com/en-us/Module:MapChanges/data/aram?action=raw | 200 18,232 |
| 2026-12-13 02:29:09 | https://wiki.leagueoflegends.com/en-us/V26.24 | 200 318,666 |
| 2026-12-13 02:29:38 | https://arammayhem.com/augments/adapt/ | 200 155,495 |
| 2026-12-13 02:29:47 | https://arammayhem.com/augments/bees/ | 200 96,924 |
| 2026-12-13 02:30:33 | https://arammayhem.com/augments/eureka/ | 200 173,754 |
| 2026-12-13 02:30:44 | https://arammayhem.com/augments/from-downtown/ | 200 105,287 |
| 2026-12-13 02:30:57 | https://arammayhem.com/augments/hextech-soul/ | 200 108,638 |
| 2026-12-13 02:31:00 | https://arammayhem.com/augments/homeguard/ | 200 117,081 |
| 2026-12-13 02:31:11 | https://arammayhem.com/augments/infinite-recursion/ | 200 171,242 |
| 2026-12-13 02:31:16 | https://arammayhem.com/augments/jeweled-gauntlet/ | 200 189,123 |
| 2026-12-13 02:31:27 | https://arammayhem.com/augments/mad-scientist/ | 200 135,081 |
| 2026-12-13 02:31:30 | https://arammayhem.com/augments/magic-missile/ | 200 142,730 |
| 2026-12-13 02:31:53 | https://arammayhem.com/augments/quest-wooglets-witchcap/ | 200 140,235 |
| 2026-12-13 02:31:59 | https://arammayhem.com/augments/recoil/ | 200 98,045 |
| 2026-12-13 02:32:13 | https://arammayhem.com/augments/shrink-engine/ | 200 170,280 |
| 2026-12-13 02:33:02 | https://arammayhem.com/augments/twin-fire/ | 200 109,225 |
| 2026-12-13 02:33:05 | https://arammayhem.com/augments/ultimate-revolution/ | 200 133,277 |
| 2026-12-13 02:33:13 | https://arammayhem.com/augments/upgrade-stormsurge/ | 200 98,947 |
| 2026-12-13 02:33:16 | https://arammayhem.com/augments/upgrade-zhonyas/ | 200 113,566 |
| 2026-12-13 02:33:27 | https://arammayhem.com/augments/witchful-thinking/ | 200 108,385 |

- 読み取り（第44波の作業フォルダの写しを、このセッションの作業フォルダで直して使った）
  - arammayhem のティアリストとビルド: `aram_w45.py`（中身は `sites_parse.aram()`。ティアリストは見出しと173行が取れなければ止める）。
  - arammayhem のオーグメントの説明文: `aug_w45.py`（「← Back to Augments 名前 レア度 説明 Last updated」の並び。10体のページとコンボ欄に出た84個すべて）。
  - wiki: `wiki_text.py` で本文をテキストにし、エージェントが読んだ（指示書 `wiki_brief_w45.md`。WebFetch は使っていない）。
  - メイヘムの調整: `mayhem_overrides.py`。26.24 の変更: `digest_w45.py`（V26.24 のチャンプの節と ARAM: Mayhem の節）。
  - Data Dragon: 16.24.1 の DD のまとめ（`digest\dd\Xerath.md`・`_items.md`。第44波の作業フォルダで作ったもの）。
  - あなたの試合: `user_w45.py`（user_w35.py の写し）。自己テストは2つ（12/2 の processed で第34・35波の値が出ること、今の processed で集計表 13-2 のユナラ・ナサスの行が出ること）。

## 結果（第45波）

### arammayhem: ティアリスト
- 見出し: 「Updated for Patch 26.24 · Data updated: 2026-12-11」・173体（S+ 7体・S 19体・A 26体・B 17体・C 104体）。
- ゼラス（Xerath）: Tier B・#68・勝率 49.49%・クラス Mage（順位の動きの表示なし）（ティアリストの行）。

### arammayhem: ゼラス（26.24・データ日 2026-12-11。スクリプトで取得）
- **見出し**: B・#68（Rank Δ 変化なし（表示なし））・勝率 49.49%・ピック率 6.78%
- **オーグメント**（ページ上の評価・順位 / 全体の評価・順位 / 出現率）
  - プリズム: エウレカ S-#4 / S#10 / 17.58%、ジュエル ガントレット S#3 / S#7 / 15.37%、無限再帰 S#1 / S#4 / 7.72%、クエスト: ウーグレット ウィッチキャップ A+#8 / A+#21 / 7.35%、究極進化 B#25 / B-#87 / 4.13%、狂気の化学者 S-#5 / S-#12 / 3.93%
  - ゴールド: 縮小エンジン S#4 / S#5 / 14.92%、ブンブン！ S#2 / S+#2 / 12.88%、ストームサージ アップグレード A+#12 / A+#26 / 12.42%、マジックミサイル A#14 / A#42 / 10.48%、反動 B+#27 / B+#60 / 9.03%、ロングシュート A#18 / A-#47 / 8.36%
  - シルバー: 変力装置 S-#4 / A+#23 / 10.84%、魔法的思考 A#10 / A#34 / 8.51%、ホームガード S#2 / S-#19 / 8.07%、ツインファイア A#9 / A+#32 / 7.69%、ゾーニャ アップグレード A-#14 / A#44 / 5.18%、ヘクステック ソウル B+#18 / B#72 / 5.08%
- **コンボ欄**（0件。説明は英語の原文）: 
- **スキル**（最大にする順。ピック率 / 勝率）: Q＞E＞W 36.82% / 49.61%、Q＞W＞E 29.73% / 50.10%、E＞Q＞W 11.89% / 49.42%
- **スタート**（ピック率 / 勝率）: 詰め替えポーション → ロスト チャプター 15.59% / 49.39%、ヘクステック オルタネーター 1.43% / 51.14%、サファイア クリスタル → 増魔の書 → 輝きのモート → 女神の涙 2.36% / 49.18%、ロスト チャプター 33.40% / 48.68%、女神の涙 → ガーディアン オーブ 2.58% / 49.03%
- **靴**: ソーサラー シューズ 42.07% / 47.89%、アイオニア ブーツ 3.73% / 48.20%、スイフトネス ブーツ 0.80% / 50.13%
- **コア上位5**: ルーデン エコー → シャドウフレイム → ラバドン デスキャップ（17.24% / 50.16%）、ルーデン エコー → ホライゾン フォーカス → シャドウフレイム（6.33% / 48.69%）、ルーデン エコー → シャドウフレイム → ホライゾン フォーカス（4.86% / 48.69%）、ルーデン エコー → シャドウフレイム → ストームサージ（3.58% / 49.50%）、黒炎のトーチ → ライアンドリーの仮面 → シャドウフレイム（3.15% / 51.87%）
- **完成品の上位5**: シャドウフレイム（72.22% / 49.80%）、ルーデン エコー（71.61% / 50.83%）、ラバドン デスキャップ（59.34% / 50.24%）、ヴォイド スタッフ（31.74% / 48.15%）、ホライゾン フォーカス（30.93% / 49.84%）
- **ページの履歴**（Stats history のスナップショット。日付はスナップショットの日。48件のうち 11/10 以降）

| スナップショット | パッチ | Tier・順位 | 勝率 | ピック率 |
|---|---|---|---|---|
| 2026-11-10 | 26.22 | C・#75 | 49.06% | 7.12% |
| 2026-11-12 | 26.22 | C・#76 | 49.07% | 7.05% |
| 2026-11-13 | 26.22 | C・#76 | 49.07% | 7.02% |
| 2026-11-14 | 26.22 | C・#78 | 49.05% | 6.99% |
| 2026-11-15 | 26.22 | C・#77 | 49.04% | 6.96% |
| 2026-11-16 | 26.22 | C・#77 | 49.04% | 6.93% |
| 2026-11-17 | 26.22 | C・#77 | 49.03% | 6.92% |
| 2026-11-18 | 26.22 | C・#78 | 49.03% | 6.92% |
| 2026-11-19 | 26.22 | C・#78 | 49.02% | 6.91% |
| 2026-11-20 | 26.22 | C・#74 | 49.52% | 6.88% |
| 2026-11-21 | 26.23 | C・#82 | 48.83% | 6.70% |
| 2026-11-23 | 26.23 | C・#83 | 48.67% | 6.66% |
| 2026-11-24 | 26.23 | C・#83 | 48.62% | 6.64% |
| 2026-11-25 | 26.23 | C・#81 | 48.73% | 6.65% |
| 2026-11-27 | 26.23 | C・#76 | 48.96% | 6.69% |
| 2026-11-28 | 26.23 | C・#76 | 49.04% | 6.71% |
| 2026-11-29 | 26.23 | C・#73 | 49.10% | 6.72% |
| 2026-11-30 | 26.23 | C・#73 | 49.16% | 6.74% |
| 2026-12-02 | 26.23 | C・#72 | 49.23% | 6.76% |
| 2026-12-03 | 26.23 | B・#69 | 49.29% | 6.77% |
| 2026-12-05 | 26.23 | B・#69 | 49.30% | 6.77% |
| 2026-12-06 | 26.23 | B・#69 | 49.34% | 6.77% |
| 2026-12-07 | 26.23 | B・#68 | 49.38% | 6.77% |
| 2026-12-10 | 26.23 | B・#68 | 49.40% | 6.77% |
| 2026-12-11 | 26.23 | B・#68 | 49.48% | 6.77% |
| 2026-12-12 | 26.24 | B・#68 | 49.49% | 6.78% |
- スナップショットの日付は、データ日の翌日とみられます（第30波と同じ見方。推測）。

### 11/29 の値（第34波のメタメモ）との比べ

| 体 | 11/29（Tier・順位・勝率・ピック率） | 12/11 | コアの1番目（11/29 → 12/11） | コア5行が同じ | 完成品5行が同じ | 靴3行が同じ |
|---|---|---|---|---|---|---|
| ゼラス | 第34波の表に無い | B・#68・49.49%・6.78% | — | — | — | — |
- 「同じ」は、名前・ピック率・勝率が小数まで同じこと。コアと完成品の表が同じなら、サイトの表が更新されていない可能性があります（第44波のケイルと同じ見方）。

### arammayhem: オーグメントの効果（ゼラスのページに出た18個）
- 出どころ: 今回取ったオーグメントのページ（12/13 02:3x。ページの「Last updated」は表示のまま）。英語の説明文のまま。
- オーグメントの勝率は載せない（Riot の開発者ポリシー）。

| レア度 | 日本語名 | 英語名 | ページ上の評価・順位 / 全体の評価・順位 / 出現率 | 説明文（出どころ） |
|---|---|---|---|---|
| プリズム | エウレカ | Eureka | S-#4 / S#10 / 17.58% | Gain ability haste equal to 30% AP.（オーグメントのページ。サイトの全体 S #15・ピック率 45.22%・更新 Dec 12, 2026） |
| プリズム | ジュエル ガントレット | Jeweled Gauntlet | S#3 / S#7 / 15.37% | Your abilities can now critically strike for (145% + bonus critical damage) damage. Additionally, gain 25% (+ 4.5% per 100 AP) critical strike chance. If both Jeweled Gauntlet and Vulnerability are equipped, only rolls the critical strike chance of the augment that has the higher critical damage (or either if equal).（オーグメントのページ。サイトの全体 S #12・ピック率 59.75%・更新 Dec 12, 2026） |
| プリズム | 無限再帰 | Infinite Recursion | S#1 / S#4 / 7.72% | Gain 60 ability haste, increased by 3 each time you score a champion takedown.（オーグメントのページ。サイトの全体 S+ #6・ピック率 35.86%・更新 Dec 12, 2026） |
| プリズム | クエスト: ウーグレット ウィッチキャップ | Quest: Wooglet's Witchcap | A+#8 / A+#21 / 7.35% | Gain a Needlessly Large Rod. Quest: Obtain Rabadon's Deathcap and Zhonya's Hourglass. Reward: Upon completing your Quest, convert the items you obtained for the quest into Wooglet's Witchcap.（オーグメントのページ。サイトの全体 S- #38・ピック率 19.36%・更新 Dec 12, 2026） |
| プリズム | 究極進化 | Ultimate Revolution | B#25 / B-#87 / 4.13% | Casting your ultimate ability resets its cooldown immediately after its effect starts or has elapsed (75 second cooldown, reset upon death).（オーグメントのページ。サイトの全体 B- #191・ピック率 21.05%・更新 Dec 12, 2026） |
| プリズム | 狂気の化学者 | Mad Scientist | S-#5 / S-#12 / 3.93% | Upon acquiring this augment and each time you respawn, gain either 30% adaptive force, 20% bonus health, and 40% increased size or 70 ability haste, 40% bonus movement speed, and 40% reduced size.（オーグメントのページ。サイトの全体 S #20・ピック率 37.46%・更新 Dec 12, 2026） |
| ゴールド | 縮小エンジン | Shrink Engine | S#4 / S#5 / 14.92% | Scoring a champion takedown generates a stack, stacking infinitely. For each stack, gain 10 ability haste and 2% bonus movement speed, and reduce your size by 4%. Lose 65% of stacks on death. Size reduction is capped at 80% (20 stacks).（オーグメントのページ。サイトの全体 S #9・ピック率 50.02%・更新 Dec 12, 2026） |
| ゴールド | ブンブン！ | BEES!!! | S#2 / S+#2 / 12.88% | Your abilities occasionally fling an exploding beehive at your enemies that deals damage, slows, and applies On-Hit effects.（オーグメントのページ。サイトの全体 S+ #2・ピック率 54.93%・更新 Dec 12, 2026） |
| ゴールド | ストームサージ アップグレード | Upgrade Stormsurge | A+#12 / A+#26 / 12.42% | When Stormsurge applies Squall, it now detonates in an area, dealing additional damage and marking enemies with a secondary Squall.（オーグメントのページ。サイトの全体 A+ #57・ピック率 30.47%・更新 Dec 12, 2026） |
| ゴールド | マジックミサイル | Magic Missile | A#14 / A#42 / 10.48% | Dealing damage to an enemy champion with an ability within 1000 units fires 3 missiles at them that each deal true damage equal to 0.33% of the target's maximum health, increased to up to 1% based on distance travelled. This effect can only trigger once every 6 seconds from the same cast.（オーグメントのページ。サイトの全体 A #92・ピック率 21.58%・更新 Dec 12, 2026） |
| ゴールド | 反動 | Recoil | B+#27 / B+#60 / 9.03% | One of your abilities will launch you backwards when you fire it.（オーグメントのページ。サイトの全体 B+ #133・ピック率 9.59%・更新 Dec 12, 2026） |
| ゴールド | ロングシュート | From Downtown | A#18 / A-#47 / 8.36% | QUEST: Snipe the required number of enemy champions with abilities REWARD: Send a meteor at Sniped enemy champions, dealing Magic damage in an area around them（オーグメントのページ。サイトの全体 A #101・ピック率 13.52%・更新 Dec 12, 2026） |
| シルバー | 変力装置 | ADAPt | S-#4 / A+#23 / 10.84% | Convert all of your bonus attack damage into ability power at a rate of 1 ability power per 0.6 bonus attack damage. Additionally, increase your ability power by 15%.（オーグメントのページ。サイトの全体 A+ #48・ピック率 38.02%・更新 Dec 12, 2026） |
| シルバー | 魔法的思考 | Witchful Thinking | A#10 / A#34 / 8.51% | Grants 20 to 80 ability power.（オーグメントのページ。サイトの全体 A #81・ピック率 27.54%・更新 Dec 12, 2026） |
| シルバー | ホームガード | Homeguard | S#2 / S-#19 / 8.07% | Gain 100% bonus movement speed. This bonus is lost for 3 seconds after taking damage from champions.（オーグメントのページ。サイトの全体 S- #36・ピック率 25.38%・更新 Dec 12, 2026） |
| シルバー | ツインファイア | Twin Fire | A#9 / A+#32 / 7.69% | Damaging abilities launch 1 (+ 1 per 33.33% critical strike chance) firecracker missiles at the target that each deal 10 to 30 (+ 7% bonus AD) (+ 7% AP) magic damage (5 second cooldown). Additionally, gain 25% critical strike chance.（オーグメントのページ。サイトの全体 A #73・ピック率 31.27%・更新 Dec 12, 2026） |
| シルバー | ゾーニャ アップグレード | Upgrade Zhonya's | A-#14 / A#44 / 5.18% | Upgrades Seeker's Armguard, Wooglet's Witchcap, and Zhonya's Hourglass, empowering Stasis to allow you to move during its active effect and granting 50% bonus movement speed during Stasis. Additionally, the cooldown of Zhonya's Hourglass Stasis is reduced to 45 seconds.（オーグメントのページ。サイトの全体 A #97・ピック率 19.09%・更新 Dec 12, 2026） |
| シルバー | ヘクステック ソウル | Hextech Soul | B+#18 / B#72 / 5.08% | Grants the Hextech Dragon Soul, or a different Dragon Soul if you aleady have it.（オーグメントのページ。サイトの全体 B+ #155・ピック率 14.92%・更新 Dec 12, 2026） |

### arammayhem: コンボ欄
- 0件

### メイヘムの調整（wiki。12/13 02:2x の保存）
- 出典: [ARAM: Mayhem](https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem) の「List of mode overrides」と、Module:ChampionData の aram の値（`mayhem_overrides.py`）。
- メイヘムの調整＝ARAM の調整に、メイヘムの上乗せを重ねたもの。メイヘムの表の「changed to X from Y」の Y は ARAM の値（X がメイヘムでの値）。

| チャンプ | ARAM の調整（Module の aram） | メイヘムの表（原文） | wiki の Last changed（Module。チャンプ全体の最後の変更で、ARAM の値の変更の日ではない） |
|---|---|---|---|
| ゼラス（Xerath） | 与えるダメージ −7%、受けるダメージ +5% | 表に無し（ARAM の調整のまま） | V26.17 |
- wiki のページの編集者の注記（原文）: 「In the table below, assume the fork date of the in-game table to be 25.17, per the latest observations」。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとみられ、今の ARAM の値と同じとは限りません（第30波と同じ）。
- 同じページの「Health relic」の行（原文の要約）: 範囲の回復は、減った体力の22%（通常は16%）。マナの回復も、減ったマナの22%（通常は16%）（第30波と同じ）。

### wiki: ARAM の調整の元のデータ（Module:MapChanges/data/aram。12/13 02:2x の保存）
- Xerath の行は見つからず（このモジュールに、このチャンプのスキルごとの ARAM の調整の行が無い）。

### 26.24 の変更（wiki V26.24。`digest_w45.py`）
- ゼラス（Xerath）: 調整なし（Champions の節に名前が無い）
- ARAM: Mayhem のオーグメントの変更9個のうち、ゼラスのページに出ているもの: 無し

### Data Dragon 16.24.1: スキル説明とヒント（DD のまとめ）

#### ゼラス（Xerath・id Xerath・key 101）

- 称号: 超越魔神 / タグ: Mage, Support / 難易度: 8 / リソース: マナ
- P マナサージ（Mana Surge）: 一定時間ごとに、通常攻撃でダメージを与えると自身のマナを回復する。ユニットをキルするたびに、このクールダウンが短縮される。
- Q アルカノパルス（Arcanopulse）: CD 9/8/7/6/5 / 射程 750 / コスト 80/90/100/110/120 / 長射程のエネルギービームを発射し、命中したすべての敵ユニットに魔法ダメージを与える。
- W デストラクションアイ（Eye of Destruction）: CD 14/13/12/11/10 / 射程 1000 / コスト 80/90/100/110/120 / 神秘のエネルギーを空から撃ち落とし、範囲内の敵ユニットにスロウと魔法ダメージを与える。範囲内の中心にいる敵ユニットは、より大きなダメージとスロウを受ける。
- E ショックオーブ（Shocking Orb）: CD 13/12.5/12/11.5/11 / 射程 1050 / コスト 60/65/70/75/80 / 敵ユニットに魔法ダメージとスタンを与える。
- R アーケーンライト（Rite of the Arcane）: CD 130/115/100 / 射程 5000 / コスト 100 / 移動できなくなるかわりに、超長距離射程の攻撃を行えるようになる。
- allytips（味方向け）:
  - 「アルカノパルス」は隣接している敵よりも、向かってくる敵や逃げていく敵のほうが当てやすい。
  - 「アルカノパルス」を確実に命中させるには、先に「デストラクションアイ」で動きを鈍らせておくとよい。
  - 「ショックオーブ」で敵をスタンさせた状態なら、確実に「デストラクションアイ」の範囲中央で対象を捉えることができる。
- enemytips（敵向け）:
  - ゼラスは超射程のスキルを持つが、逆にゼラスの懐に入ることで優位を奪うことができる。
  - 「アーケーンライト」は強力だが、詠唱に時間がかかるという欠点がある。ゼラスが詠唱に入ったら、すばやく回避の準備をしよう。
  - 「ショックオーブ」を命中させるのを難しくするために「バンシー ヴェール」を持つのは有効な手段だ。

### Data Dragon 16.24.1: アイテムの説明（ゼラスの表と、あなたの最終ビルド、ほかのプレイヤーの最終ビルドに出たもの。SR の行）
- 出典: DD のまとめ（`_items.md`。HTML を除いた説明）。値が空になっている所は、DD の説明文に数値が入っていないものです。

- **ルーデン エコー**（Luden's Echo・6655・2750G）: 魔力100 マナ600 スキルヘイスト10 エコー ダメージスキルが6発のエコーを放ち、対象と周囲の敵に追加魔法ダメージを与える。残りのエコーはメインの対象に向かって放たれ、20%のダメージを与える。
- **シャドウフレイム**（Shadowflame・4645・3200G）: 魔力110 魔法防御貫通15 シンダーブルーム 体力が40%未満の敵に対する魔法ダメージおよび確定ダメージがクリティカルとなり、ダメージが20%増加する。
- **ラバドン デスキャップ**（Rabadon's Deathcap・3089・3500G）: 魔力130 マジカルオーパス 合計魔力を30%増加させる。
- **ホライゾン フォーカス**（Horizon Focus・4628・2700G）: 魔力75 スキルヘイスト25 ハイパーショット 射程600以上でチャンピオンにスキルダメージを与えると、そのチャンピオンを6秒間可視化する。 フォーカス 「ハイパーショット」を発動させると、対象から1400ユニット以内にいる他のすべての敵チャンピオンを3秒間可視化する。
- **ストームサージ**（Stormsurge・4646・2800G）: 魔力90 魔法防御貫通15 移動速度6% ストームレイダー チャンピオンに対して、2.5秒以内にその最大体力の25%にあたるダメージを与えると、対象に「スコール」を付与する。 スコール 2秒後、の魔法ダメージを与える。「スコール」が発動する前に対象が倒されると、周囲の敵にダメージを与える。
- **黒炎のトーチ**（Blackfire Torch・2503・2800G）: 魔力80 マナ600 スキルヘイスト20 悪意の炎 ダメージスキルが3秒間、の追加魔法ダメージを与える。 黒炎 「悪意の炎」の影響を受けた敵チャンピオン、エピックモンスター、大型モンスター1体ごとに、魔力が4%増加する。
- **ライアンドリーの仮面**（Liandry's Torment・6653・3000G）: 魔力60 体力300 苦悶 ダメージスキルが敵を燃やし、3秒間、最大体力の2%の魔法ダメージを毎秒与える。 重苦 敵チャンピオンと戦闘状態の間、与えるダメージが毎秒2%(最大6%)増加する。
- **ヴォイド スタッフ**（Void Staff・3135・3000G）: 魔力95 魔法防御貫通40%
- **ソーサラー シューズ**（Sorcerer's Shoes・3020・1100G）: 魔法防御貫通12 移動速度45
- **アイオニア ブーツ**（Ionian Boots of Lucidity・3158・900G）: スキルヘイスト10 移動速度45 アイオニアン・インサイト 10のサモナースペルヘイストを獲得する。
- **スイフトネス ブーツ**（Boots of Swiftness・3009・1000G）: 移動速度55 俊足 スロウ効果が25%低下する。
- **詰め替えポーション**（Refillable Potion・2031・150G）: 発動効果(チャージ2回) 体力を12秒間かけて100回復する。 ショップを訪れるとチャージが補充される。
- **ロスト チャプター**（Lost Chapter・3802・1200G）: 魔力40 マナ300 スキルヘイスト10 啓発 レベルアップすると最大マナの20%を3秒かけて回復する。
- **ヘクステック オルタネーター**（Hextech Alternator・3145・1100G）: 魔力45 レヴド チャンピオンにダメージを与えると追加魔法ダメージを与える。
- **サファイア クリスタル**（Sapphire Crystal・1027・300G）: マナ300
- **増魔の書**（Amplifying Tome・1052・400G）: 魔力20
- **輝きのモート**（Glowing Mote・2022・250G）: スキルヘイスト5
- **女神の涙**（Tear of the Goddess・3070・400G）: マナ240 マナフロー (8秒、最大4チャージ) スキルが命中すると最大マナが3(相手がチャンピオンの場合は2倍)増加する。最大360。 手助け 通常攻撃がミニオンに5の物理ダメージを追加で与える。
- **ガーディアン オーブ**（Guardian's Orb・3112・950G）: 魔力50 体力150 治癒: 5秒ごとに、マナを10回復する。マナを獲得できない場合は、代わりに体力を15回復する。
- **マリグナンス**（Malignance・3118・2700G）: 魔力90 マナ600 スキルヘイスト15 嘲り 20のアルティメットスキルヘイストを獲得する。 憎悪の霧 アルティメットスキルでチャンピオンにダメージを与えると、対象の足元の地面が燃え上がり、3秒間、毎秒の魔法ダメージを与えて、対象の魔法防御を低下させる。
- **ムダニ デカイ ロッド**（Needlessly Large Rod・1058・1200G）: 魔力65

**材料（Data Dragon 16.24.1 の item.json の `from`。コアに出た完成品）**

- ルーデン エコー（2,750G） ＝ ロスト チャプター ＋ ヘクステック オルタネーター
- シャドウフレイム（3,200G） ＝ ヘクステック オルタネーター ＋ ムダニ デカイ ロッド
- ラバドン デスキャップ（3,500G） ＝ ムダニ デカイ ロッド ＋ ムダニ デカイ ロッド
- ホライゾン フォーカス（2,700G） ＝ フィンディッシュの古書 ＋ フィンディッシュの古書 ＋ 増魔の書
- ストームサージ（2,800G） ＝ ヘクステック オルタネーター ＋ エーテル ウィスプ
- 黒炎のトーチ（2,800G） ＝ ロスト チャプター ＋ 運命の灰
- ライアンドリーの仮面（3,000G） ＝ 悲愴な仮面 ＋ 運命の灰

### wiki: ゼラス（エージェントの読み取り。`research\xerath_wiki.md` をそのまま入れた）
#### wiki: ゼラスのスキル（情報欄の「Last changed」は V26.17）
- **パッシブ**（Mana Surge・マナサージ）: 一定時間ごとに、次の通常攻撃でマナを回復します。間隔は 16秒です（STATIC COOLDOWN。吹き出し「Unaffected by ability haste」）。
  - 回復量は 30 – 225（レベルで変わる）、敵チャンピオンには2倍の 60 – 450 です（原文「restore 30 – 225 (based on level) mana, doubled to 60 – 450 (based on level) against enemy champions」）。
  - 値は、HTML の吹き出しに 20 個並んでいます（30;33;36;42;48;54;63;72;81;90;102;114;126;138;150;165;180;195;210;225）。18番目は 195 です。V4.2 の作り直しの記載「30 - 195 mana」と同じです。
  - チャンピオンへの2倍の値も 20 個並んでいます（60;66;72;84;96;108;126;144;162;180;204;228;252;276;300;330;360;390;420;450）。18番目は 390 です。
  - 敵を倒すたびに、間隔が 3.5秒 縮みます（原文「Mana Surge's cooldown is reduced by 3.5 seconds whenever Xerath kills an enemy.」）。
  - 回復で最大マナを超えるときは、発動しません。
  - 通常攻撃が防がれても（block）発動します。ブラインドで外れたときは発動しません。
  - 建造物への通常攻撃でも発動します。
  - 回避（dodge）との関係は、ページ自身が未確認としています（「PENDING FOR TEST:: Mana Surge's interactions with dodging effects.」）。
  - 味方に使える: いいえ（Affects: Self）。
- **Q**（Arcanopulse・アルカノパルス）: コストはマナ 80/90/100/110/120、クールダウンは 9/8/7/6/5秒、詠唱時間は none、幅は 145 です。
  - クールダウンは、効果の後から数えます（吹き出し「Starts post-effect」）。
  - 射程は 700 – 1450 で、溜めた時間で伸びます（吹き出し「Forwards edge range」）。
  - 溜めの射程の並び（吹き出し）: 0秒 700、0.25秒 807.14、0.5秒 914.29、0.75秒 1021.43、1秒 1128.57、1.25秒 1235.71、1.5秒 1342.86、1.75秒 1450 です。
  - 溜めは最大 3秒 です。射程が伸びるのは、最初の 1.5〜1.75秒 です（伸び始めが 0〜0.25秒 ずれるため）。
  - 溜めている間、自分が 0% – 40% スロウになります。並びは 0・10・15・20・25・30・35・40% です（0.25秒ごと）。
  - 溜めの間は動けます。通常攻撃・ほかのスキル・アイテムは使えません。サモナースペルは、フラッシュ・ゴースト・ヒール・バリア・クレンズ・イグナイトなどが使えます。テレポートとリコールは使えません。
  - 溜めが止められるか、溜めきって撃たないと、取り消しになり、コストの半分 40/45/50/55/60 が戻ります。
  - 2回目: 0.528秒 動けなくなった後、線のビームを撃ちます（0.528秒の吹き出し「0.5 seconds, but rounded up to the next game tick.」）。当たった敵すべてに、魔法ダメージ 70/110/150/190/230（＋魔力の90%）を与えます。
  - 撃つ前の 0.528秒の間は、動けず、フラッシュも使えません。この間に倒されると、撃てません。
  - 当たり判定の長方形は、ゼラスの中心から始まります（最短 0）。
  - 溜めは、倒されるか、チャネルを止める行動妨害で止まります（「Disruption: Interrupted」）。
  - 飛び道具を防ぐ効果には止められません（「Projectile: Not Blocked」）。スペルシールドには止められます。
  - 味方に使える: いいえ（Affects: Self, Enemies。Self は自分へのスロウ）。
- **W**（Eye of Destruction・デストラクションアイ）: コストはマナ 80/90/100/110/120、クールダウンは 14/13/12/11/10秒、詠唱は 0.25秒、射程は 1000 です。
  - 範囲は「275 • 125 • 250」です。吹き出しで、275 は範囲、125 は中心の範囲（Inner radius）、250 は見える範囲（Sight radius）です。
  - 0.528秒後に、目標地点に落ちます。少しの間、その周りが見えます。
  - 当たった敵に、魔法ダメージ 50/85/120/155/190（＋魔力の65%）を与え、25% スロウ 2.5秒 にします（2.5秒は1か所だけ）。
  - 中心の敵は、ダメージが 66.7% 増えます。83.35/141.695/200.04/258.385/316.73（＋魔力の108.355%）です。
  - 中心の敵のスロウは 60/65/70/75/80% で、時間とともに 25% まで弱まります。
  - 詠唱の始めに、目標地点の 100 以内に敵がいると、ゼラスの位置が敵に見えます（半径 400 で 4.5秒）。
  - 0.25秒の詠唱中に倒されると、落ちません。
  - スペルシールドに止められます。
  - 味方に使える: いいえ（Affects: Enemies）。
- **E**（Shocking Orb・ショックオーブ）: コストはマナ 60/65/70/75/80、クールダウンは 13/12.5/12/11.5/11秒、詠唱は 0.25秒、射程は 1125、幅は 120、速さは 1400 です。
  - 最初に当たった敵1体に、魔法ダメージ 70/100/130/160/190（＋魔力の45%）を与えます。
  - スタンは 0.75 – 2.25秒 で、球が飛んだ距離で長くなります。
  - 吹き出しの式は「0.75+(0.15 per 105 units). This is capped at 1050 units traveled.」です。1050 飛んだところで最大の 2.25秒 です。
  - 詠唱の終わりの位置から撃ちます。
  - スペルシールドと、飛び道具を防ぐ効果に止められます（「Projectile: Blocked」）。
  - 味方に使える: いいえ（Affects: Enemies）。
- **R**（Rite of the Arcane・アーケーンライト）: コストはマナ 100、クールダウンは 130/115/100秒、詠唱時間は none、射程は 5000、範囲（半径）は 200 です。
  - クールダウンは、効果の後から数えます（吹き出し「Starts post-effect」）。
  - 最大 10秒 チャネルします。0.5秒後から、何回か撃てます（Arcane Barrage）。撃てる数は 4/5/6 です。
  - 1発ずつ、0.627秒後に目標地点に落ち、範囲の敵に魔法ダメージ 170/220/270（＋魔力の45%）を与えます。少しの間、その周りが見えます。
  - 撃つ間隔（固定のクールダウン）も 0.627秒 です（吹き出し「0.6 seconds, but rounded up to the next game tick.」）。
  - 全部当てたときの合計は、680/1100/1620（＋魔力の 180/225/270%）です（スタックの上乗せを除く）。
  - 敵チャンピオンに1人でも当たると、Arcane Perfection のスタックが1つ付きます。1スタックごとに、次からの弾のダメージが 20/25/30（＋魔力の5%）増えます。最大は「3 / 4 / 5」です（下の照合）。
  - スタックを得た弾そのものには、上乗せは付きません。
  - 1発も撃たずに終わると、クールダウンの半分が戻ります。
  - チャネル中は動けません。最初の 1.25秒 は移動の指示を受け付けず、その後に動くとチャネルが終わります（原文「Disabled for the first 1.25 seconds, otherwise, interrupts.」）。
  - チャネル中に通常攻撃をすると、チャネルが終わります。ほかのスキルは使えません。
  - チャネル中に使えるサモナースペル: バリア・クラリティ・クレンズ・イグゾースト・ゴースト・ヒール・イグナイト・スマイトです。フラッシュは使えません。テレポートとリコールは、最初の 1.25秒 は使えず、その後に使うとチャネルが終わります。
  - チャネル中に使えるアイテム: シュレリアの戦歌・妖夢の霊剣・ランデュイン オーメンです。ヘクステック ロケットベルトは使えません。そのほかの発動効果は、チャネルを終わらせます。
  - チャネル中も、スレッシュの 嘆きの魂灯（Dark Passage）は使えます（原文「Xerath can use Dark Passage while channeling.」）。
  - チャネルは、倒されるか、チャネルを止める行動妨害で止まります（「Disruption: Interrupted」）。
  - R の射程の円は、味方にも敵にも見えます。円は 1秒 かけて、ゼラスの近くから最大射程まで広がります。
  - 1発目を撃った後、射程内に敵チャンピオンがいる間は、ゼラスの位置が見えます。近くに敵チャンピオンがいないときは、敵のユニットから 175/200/225 以内に落ちると、少しの間見えます。
  - チャネル中は、視野が広がります。撃つたびに、ゼラスは目標の方を向きます。
  - 1発ごとに、「スキル使用時」の効果（Spellblade など）に数えます。
  - 飛び道具を防ぐ効果には止められません（「Projectile: Not Blocked」）。スペルシールドには止められます。
  - 味方に使える: いいえ（Affects: Self, Enemies）。
- **基本ステータス**: 体力 575（＋106/Lv）、マナ 400（＋22）、体力自動回復 5.5（＋0.55）、マナ自動回復 6.85（＋0.8）（どちらも5秒あたり）、物理防御 22（＋4.7）、攻撃力 55（＋3）、魔法防御 30（＋1.3）、会心ダメージ 200%、移動速度 340、通常攻撃の射程 525、攻撃速度 0.658（AS ratio 0.625、振りかぶり 20%、Bonus AS「+1.36%」）、通常攻撃の弾の速さ 2000 です。
  - 当たり判定の半径（Gameplay radius）は 65、選択の半径は 120 です。
  - 情報欄の Range type は Ranged、Class は Artillery（旧分類 Mage・Support）、Adaptive type は Magic、ロールは Middle と Support です。
  - 情報欄の評価は、Damage 3、Toughness 1、Control 2、Mobility 1、Utility 1 です。Difficulty は「difficulty rating of 1」です（HTML の title）。
  - 値は、Module:ChampionData（`dl\wiki\championdata_raw.lua`）と一致しました（選択の高さは、情報欄 303、Module 302.7778）。
  - 変更履歴とも一致しました（V26.17 の体力 575、V12.10 の体力の成長 106・物理防御の成長 4.7・魔法防御の成長 1.3、V13.14 のマナ 400、V8.9 のマナの成長 22、V13.17 のマナ自動回復 6.85、V8.3 の体力自動回復 5.5、V11.1 の攻撃力 55・物理防御 22、V13.22 の攻撃速度 0.658・振りかぶり 20%、V4.2 の射程 525、V1.0.0.152 の移動速度 340、V14.9 の選択の半径 120）。
- **値段**: 675 BE / 585 RP（HTML のカテゴリ「675 BE champion」「585 RP champion」で、どちらが BE かを確かめました。Module の be・rp も同じです）
- **変更履歴**:
  - V26.20〜V26.24 の変更はありません。いちばん新しい見出しは V26.17 です（`digest\v2624_w45.md` の「ゼラス: 調整なし」と合います）。読めた範囲に変更なし。
  - それより前の大きな変更（1）V26.17（基本ステータス）「Base health reduced to 575 from 596.」、（Q）「Base damage reduced to 70 / 110 / 150 / 190 / 230 from 75 / 115 / 155 / 195 / 235.」
  - それより前の大きな変更（2）V25.07〜V25.08: V25.07 で W・E・R の基本ダメージが下がり、係数が上がりました（W「Base damage reduced to 50 / 85 / 120 / 155 / 190 from 60 / 95 / 130 / 165 / 200.」「AP ratio increased to 65% AP from 60% AP.」、E「Base damage reduced to 70 / 100 / 130 / 160 / 190 from 80 / 110 / 140 / 170 / 200.」、R「Base damage reduced to 170 / 220 / 270 from 180 / 230 / 280.」「AP ratio increased to 45% AP from 40% AP.」、Q「AP ratio increased to 90% AP from 85% AP.」）。V25.08 でパッシブ「Cooldown reduction per kill increased to 3.5 seconds from 2.5.」です。
  - それより前の大きな変更（3）V13.14: パッシブ「Cooldown increased to 16 seconds from 12.」「New Effect: Cooldown is now reduced by 2 seconds per unit killed.」、R「Number of recasts increased to 4 / 5 / 6 from 3 / 4 / 5.」と Arcane Perfection の追加（「stacking up to 4 / 5 / 6 times. Each stack increases Arcane Barrage's damage by 20 / 25 / 30 (+ 5% AP).」）。
- **味方に使える技の数**: 0 です。パッシブは Self、Q と R は Self, Enemies、W と E は Enemies です。
- **照合**（ページの中の2か所。本体ページの変更履歴は、Patch_history のページの「Current version」と同じ一覧なので、1つと数えました）:
  - 2か所で一致: パッシブの 16秒（欄・V13.14）、キルごとの 3.5秒（説明・V25.08）、チャンピオンには2倍（説明・V4.2）、建造物にも発動（注・V13.14）。
  - 2か所で一致: Q のコストと CD（欄・V4.2）、幅 145（欄・V6.9）、ダメージ（V26.17）と係数 90%（V25.07）、溜めの最大 3秒と半分の返却（説明・V4.2）、撃つ前の 0.528秒（説明・注・表の見出し）。
  - 2か所で一致: W のコスト（V13.17）、CD と射程 1000（V4.2）、詠唱 0.25秒（欄・注）、ダメージと係数・中心のダメージと係数（V25.07）、中心の +66.7%（説明・V10.6）、スロウ 25%（V7.15）、中心のスロウ 60〜80%（説明・V4.2）。
  - 2か所で一致: E のコスト（V4.2）、E のダメージ（V25.07）、スタン 0.75〜2.25秒（説明・V12.8）。
  - 2か所で一致: R のコスト・CD・半分の返却（V4.2）、射程 5000（欄・V9.15）、範囲 200（欄・V6.9）、撃てる数 4/5/6（説明・V13.14）、ダメージと係数（V25.07）、1スタックの 20/25/30（＋魔力の5%）（説明・V13.14）。
  - 1か所だけ: Q の自分へのスロウ 40%（V4.2 の作り直しの記載は「up to 50%」）、Q の最大射程 1450（V4.2 は「from 700 to 1400」）、W の範囲 275・125・250、W の 0.528秒・スロウの 2.5秒・中心のスロウが 25% まで弱まること、E の CD 13〜11・射程 1125・幅 120・速さ 1400・係数 45%（V4.2 の記載は CD 18/16/14/12/10・射程 1000 で、その後の変更の記載はない。DD の CD は同じ）、R の 10秒・0.627秒・0.5秒・見える距離 175/200/225、パッシブの「最大マナを超えるときは発動しない」。
  - 食い違い1（R の最大スタック）: 説明は「Maximum Stacks: 3 / 4 / 5」、V13.14 は「stacking up to 4 / 5 / 6 times」です。スタックを得た弾には上乗せが付かないので、上乗せが付くのは最大で撃てる数 −1 の 3/4/5 回とみられます（推測）。
  - 食い違い2（パッシブの回復量）: 本文は「30 – 225」「60 – 450」です。吹き出しの値は 20 個で、18番目が 195 と 390 です。19・20番目は 210・225 と 420・450 です。なぜ 20 個あるのかは、ページに書かれていません。
  - 食い違い3（Q の射程の式）: 吹き出しの式は「735 + 107.14 per 0.25 seconds (after an intial delay of 0 to 0.25). This is capped at 1450 range.」です。値の並びは 700 から始まります（700;807.14;…;1450）。式の始まりの 735 と、並びの 700 が違います。

#### wiki: モード別の違い（Map-Specific Differences）
| スキル | 違い（原文） |
|---|---|
| パッシブ | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena differences だけある。使わない） |
| Q | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena differences だけある。使わない） |
| W | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena differences だけある。使わない） |
| E | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena differences だけある。使わない） |
| R | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena differences だけある。使わない） |
| 全体（情報欄の Special statistics） | ARAM のタブ: 「Damage Dealt」「-7%」、「Damage Received」「+5%」 / Swiftplay のタブ: 空（値なし） |

- スキルごとのモードは、HTML の Map-Specific Differences の編集リンクで確かめました。リンクは6つで、全部 `Module:MapChanges/data/ar`（Arena）です（情報欄の Arena のタブ、パッシブ、Q、W、E、R）。ARAM（`data/aram`）と Swiftplay（`data/swift`）のリンクはありません。
- ARAM の調整の元のデータ（`dl\wiki\mapchanges_aram_raw.lua`）にも、ゼラスのキーはありません。
- 全体の補正（ARAM のタブ）: 与えるダメージ −7%、受けるダメージ +5% です。テキストの変換ではタブ名が落ちていたので、HTML の data-title で確かめました。
- この値は、Module:ChampionData の aram（dmg_dealt 0.93、dmg_taken 1.05）と、`digest\mayhem_overrides.md`（与えるダメージ −7%、受けるダメージ +5%。メイヘムの表に無し）と一致しました。メイヘムでも、この ARAM の調整のままです。
- ほかのタブ（Arena は全体の新しい効果、Nexus Blitz・One For All・Ultra Rapid Fire・Ultimate Spellbook には値あり）は、使わないので省略します。
- **ARAM: Mayhem** の記載: 読めた範囲に無し。3つのページの HTML に「Mayhem」「KIWI」の語は0件です。「ARAM」の語も、本体ページの情報欄のタブ名の1か所だけです。
- **読めた範囲**:
  - `wikitext\Xerath.txt`: 1〜1169行と 1600〜2205行を読みました。情報欄は 1〜212行、スキルは 214〜846行、スキンは 847〜1159行、ページ内の変更履歴は 1160〜1622行、Trivia と用語集は 1623〜2205行です。
  - ページ内の変更履歴（1160〜1622行）は、Patch_history のページの「Current version」（13〜472行）と、空行を除いた 229行が同じでした（スクリプトで比べました）。そのため、1170〜1599行は Patch_history のページで読みました。
  - `wikitext\Xerath_Patch_history.txt`: 1〜662行（全部）。「Current version」は 13〜472行、「Release version」（V3.12 以前）は 474〜551行、用語集と削除されたスキルは 553〜662行です。
  - `wikitext\Xerath_Strategy.txt`: 1〜260行（全部）。
  - HTML（`dl\wiki\Xerath.html`・`Xerath_Patch_history.html`・`Xerath_Strategy.html`）は、Grep とスクリプトで次を確かめました。情報欄のタブ名（data-title）、値段のカテゴリ、Difficulty の title、Map-Specific Differences の編集リンク、スキルの欄の吹き出し（Q の射程、W の範囲の意味、Q・R の CD の数え始め）、レベル・溜め・距離の値の並びと式、0.528秒と 0.627秒の吹き出し、Strategy の最終編集日・埋め込み動画・空の節。
  - 版: 本体 oldid=3960731、Patch_history oldid=4057455、Strategy oldid=3841281（各ページの「Retrieved from」）。
  - Strategy に出るアイテムとサモナースペルの有無は、プロジェクトの DD 16.24.1（`claude_works\data\static\ddragon\16.24.1` の item.json・summoner.json）と、`digest\names_en_ja.tsv` で見ました。

#### wiki: Strategy（最終編集 2024-12-16 01:06。アーカイブ）
- バナーの原文: 「Strategy is highly subjective and may become outdated without any notice. Because of this, the League of Legends Wiki has decided to retire strategy pages and would recommend using other platforms (such as YouTube) to find guides.」「This page continues to exist for archive purposes.」
- フッターの原文: 「This page was last edited on 16 December 2024, at 01:06.」
- 中身は、Gameplay（発売時の紹介記事）、Tips、Tricks（Ability Usage・Item Usage・Countering）です。Champion Spotlight は、埋め込みの動画（YouTube）です。ネットに出ないので、見ていません。Mastery Usage は空です。
- Gameplay の節は、V4.2 の作り直しより前のスキル（Locus of Power・Arcane Barrage・Mage Chains）で書かれています。Tricks の節は、今のスキル名で書かれています。
- **要約**（合う文だけ。メイヘムで使う集団戦と、遠くからの削りを先に。数値は、本体ページの今の値です）:
  - 砲台型で、射程が長いので、安全な距離から削れます（L124・L16b・L22a。Q は最大 1450、W 1000、E 1125、R 5000）。
  - 集団戦では、範囲のダメージが大きく、固まった敵に強いです（L154・L20a。Q・W・R は範囲、E は1体だけ）。
  - Q は、向かってくる相手や、離れていく相手に当てやすいです（L105）。
  - W のスロウで、Q を当てやすくします（L107・L128・L140a）。この W→Q の流れは、E→W→Q の流れよりダメージが小さいです（L140d。E のスタンがあると W の中心を当てやすく、中心はダメージ +66.7%）。
  - E でスタンさせたら、W の中心と Q を当てます（L109・L138a）。W と Q の間に E を挟むと、Q を避けられなくなります（L140b）。
  - Q は溜めても射程が伸びるだけで、ダメージは同じです。要る射程だけ溜めます（L134a〜L134c。溜めるほど自分のスロウが強くなり、最大 40%）。
  - 集団戦では、W と E を待たずに、Q を撃ち続けてよいです（L142d。Q の CD 9〜5秒 がいちばん短い）。
  - Q を溜めている間も、フラッシュは使えます（L184b）。
  - R は射程 5000 で、逃げる敵を安全な距離から狙えます（L162a）。R の射程の円は、敵にも見えます（L162b・L250a・L250b）。
  - R は着弾が遅れるので、動ける敵には避けられやすいです。味方の行動妨害の後に使うと、当たりやすくなります（L156a・L166。着弾は 0.627秒後）。
  - Q を当てるために使ったスロウやスタンは、R でとどめを刺すときにも役立ちます（L144）。
  - R の最初の1発は、円が広がりきる前に撃てます（L178a。0.5秒後から撃てて、円は 1秒で広がる）。
  - E は、近づく敵を止めて、身を守るのに使えます。遠くまで飛ぶほど、スタンが長くなります（L130a・L130b）。
  - 弱点: スキルはどれもスキルショットで、動けば避けられます（L148a・L222）。機動力が低く、Q と R でさらに動けなくなります（L150）。マナはパッシブ（通常攻撃）で戻すので、近づく必要があります（L132a・L152・L236）。強い飛び込みに弱いです（L232a。E は1体だけ）。
  - 相手から見ると: E に当たると、コンボが来ます（L244）。スキルの多くは範囲なので、集団戦では散らばります（L242）。ゼラスが遅くなったら（Q を溜めている）、横に避けます（L246a・L246b）。スタンやサイレンスなどの強い行動妨害は、R を止めます（L248b）。
- **Strategy の文の照合**:
  - 数えた対象: 本文の文 121文です。L は Xerath_Strategy.txt の行です。同じ行に文が2つ以上あるときは、前から a・b・c… と呼びます。
  - 数えないもの: 冒頭の引用（L2）、バナー（L5・L7）、見出し、署名（L12）、あいさつ（L14）、告知の2文（L16a・L22c）、コロンで終わる前置きの4文（L136・L164b・L170c・L180）、Recommended Items の表（L30〜L98）、空の節（Champion Spotlight は動画、Mastery Usage は空）。
  - 決め方: 「合う」は、今の本体ページ（スキルの説明・欄・注・情報欄）に根拠があるものです。強さ・相性・好みの文は「確かめられない」です。半分だけ合う文は、文の主な主張で分けました。アイテムとサモナースペルが主な話題の文は、今あるかだけを見ました（あれば「確かめられない」、無ければ「合わない」）。クールダウン短縮の考え方だけの文は「確かめられない」、クールダウン短縮（%）の値や上限が前提の文は「合わない」です。アイテムとスペルの文は、勧めとしては使いません。
  - 合う（44）:
    - 射程と砲台型: L16b、L22a（情報欄の Class は Artillery）、L124、L126b、L162a（R 5000）
    - 範囲のスキル: L20a、L20b（Q は 0.528秒後の線のビーム）、L154、L242（Q・W・R は Area damage、E は1体）、L250c
    - W のスロウと Q: L107、L128、L140a、L140d（W の中心は +66.7%）
    - E のスタンとコンボ: L109、L138a、L140b、L244（L109・L138a の注: W は詠唱 0.25秒＋0.528秒で落ちるので、最短のスタン 0.75秒 より長い（計算）。とても近い所で当てたスタンでは、中心が外れることがありそうです（推測））
    - Q の当て方と溜め: L105、L134a、L134b、L134c、L246a、L246b（溜めの間、自分が 0〜40% スロウ）、L184b（溜めの間もフラッシュは使える）
    - Q を撃ち続ける: L142d（Q の CD がいちばん短い）
    - R の使い方: L115b（着弾は 0.627秒後で、目標地点に円が出る）、L144、L156a、L166、L178a（今はランクに関係なく 0.5秒後から撃てる。ランク2の条件は今のページに無い）、L162b、L250a、L250b、L248b（チャネルは行動妨害で止まる。撃つ前に止まると CD の半分が戻る）
    - E で身を守る: L130a、L130b
    - 弱点: L132a、L148a（どのスキルも方向・地点の指定）、L150（Mobility 1。Q の自分へのスロウと 0.528秒、R の間は動けない）、L152、L236、L232a、L222
  - 確かめられない（65）:
    - 強さ・評価・助言の文: L113、L115a（「長い」の度合い。欄の CAST TIME は none）、L126a、L132b、L138b、L138d、L138e、L140c、L140f、L142a、L142b、L146、L148b、L156b、L164a、L168a、L168b、L170a、L170b、L172a、L172c、L174、L178b、L230a、L230b、L234a、L234b、L238
    - 好み: L22b
    - SR のレーン・地図・リコールの話: L138c、L140e、L142c、L158a、L158b、L176a、L176b、L240
    - 相性（ほかのチャンプのスキル）: L224、L226a、L226b、L226c、L232b、L232c
    - サモナースペルの文（スペルは今もある）: L182、L184a、L186、L188、L190、L192、L194a、L194b
    - アイテム・ビルドの文（名前の出るアイテムは今もある）: L117、L200、L206、L208b、L210、L212、L214、L216a、L216b、L216c、L216d、L220、L228（L117・L220 の根拠の一部「E はスペルシールドに止められる」は、E の欄と合います）
    - ページに書かれていない仕様: L246c（Q の予告の線は、ページに無い）
  - 合わない（12）＝**使わない文**:
    - L18a「The cornerstone of this is in his ability Locus of Power.」→ Locus of Power は今は無いです。V4.2 の作り直しより前の W です。
    - L18b「This makes Xerath immobile, but gives his spells massively increased range and defense penetration.」→ L18a と同じ理由です。
    - L18c「This really allows him to set up and barrage an area before becoming mobile again」→ L18a と同じ理由です。
    - L20c「Arcane Barrage, his ultimate, allows him to launch up to three massive explosions at a long range」→ 今の R は Rite of the Arcane で、撃てる数は 4/5/6 です（V13.14）。
    - L20d「Mage Chains is a reliable single-target spell that will allow Xerath to stun an enemy if he hits him with a subsequent spell.」→ Mage Chains は今は無いです。今の E は、最初に当たった敵を、飛んだ距離に応じて 0.75〜2.25秒 スタンさせます。
    - L160「Rite of the Arcane's immunity to displacement effects can be used defensively against Rocket Grab or Explosive Cask.」→ 今のページの R に、変位を無効にする記載はありません。R の表は「Interrupted by: Death, Channel-interrupting effects」で、用語の説明では Airborne がチャネルを止めます。
    - L172b「You have 10 seconds to fire 3 shots」→ 10秒は合います。撃てる数は、今は 4/5/6 です（V13.14）。
    - L202a「2 core items are Athene's Unholy Grail or Morellonomicon」→ Athene's Unholy Grail（日本語名見つからず）は、DD 16.24.1 にも名前の対応表にもありません。
    - L202b「If combined, you will reach the 40% CDR cap.」→ Athene's が無く、今の SR のアイテム（DD 16.24.1 の maps 11）に、クールダウン短縮（%）の説明はありません。
    - L204「Athene's Unholy Grail is the more defensive option」→ L202a と同じ理由です。
    - L208a「Rabadon's Deathcap should be bought right after hitting the CDR cap.」→ L202b と同じ理由です（ラバドン デスキャップは今もあります）。
    - L248a「Casting Rite of the Arcane makes Xerath immobile, and makes him immune to displacements.」→ 動けないのは合います。変位の無効は、L160 と同じ理由で合いません。
  - **数**: 合う 44・合わない 12・確かめられない 65（合計 121）。
- **Recommended Items の表**（文ではないので、数に入れません。勧めとしては使いません。有無は DD 16.24.1 で見ました）:
  - Summoner's Rift の表で、今もあるもの: ドラン リング（1056）、体力ポーション（2003）、フィンディッシュの古書（3108）、ムダニ デカイ ロッド（1058）、ソーサラー シューズ（3020）、モレロノミコン（3165）、ルーデン エコー（6655）、ラバドン デスキャップ（3089）、ゾーニャの砂時計（3157）、ヴォイド スタッフ（3135）、ロッド オブ エイジス（6657）、アークエンジェル スタッフ（3003）、ライアンドリーの仮面（6653。英語名「Liandry's Torment」）、コントロール ワード（2055）、ソーサリー エリクサー（2139）。
  - 名前が変わったもの: Boots of Speed は、SR では ブーツ（1001。英語名「Boots」）です。
  - 無いもの: Warding Totem（日本語名見つからず）。今のトリンケットは ステルス ワード（3340）です。
  - Howling Abyss の表（ARAM のマップ）: ガーディアン オーブ（3112）、ブーツ（1001）、体力ポーション、ソーサラー シューズ、モレロノミコン、ルーデン エコー、ライアンドリーの仮面、ヴォイド スタッフ、ラバドン デスキャップ、ゾーニャの砂時計、リーライ クリスタル セプター（3116）、バンシー ヴェール（3102）、ソーサリー エリクサーは、DD 16.24.1 で Howling Abyss（マップ 12）にあります。コラプト ポーション（2033）は、マップ 12 に無く、purchasable も false です。
  - Twisted Treeline の表: 使いません（今は無いマップ）。表の中の Hextech GLP-800（日本語名見つからず）は、DD 16.24.1 にありません。
  - Item Usage と Countering の文に出るアイテムで、今もあるもの: 悲愴な仮面（3147）、リーライ クリスタル セプター（3116）、メジャイ ソウルスティーラー（3041）、バンシー ヴェール（3102）、スイフトネス ブーツ（3009）、マーキュリー ブーツ（3111）。
  - サモナースペル（DD 16.24.1 の summoner.json）: イグナイト・フラッシュ・バリア・ヒール・クレンズは、modes に KIWI（メイヘム）があります。テレポートとイグゾーストの modes には、KIWI がありません（イグゾーストは ARAM にはある）。

#### wiki: DD との違い
- Q の射程: DD は 750 です。wiki は 700 – 1450（溜めた時間で伸びる）です。DD の 750 が何の値かは、DD からは分かりません。シートは wiki の値を使います。
- E の射程: DD は 1050 です。wiki の欄は 1125 です。wiki の吹き出しでは、スタンが最大になる飛んだ距離が 1050 です（「capped at 1050 units traveled」）。DD の値は、この距離と同じです（関係は推測）。シートは wiki の値を使います。
- E の説明: DD は「魔法ダメージとスタンを与える」だけです。wiki は、スタンが飛んだ距離で 0.75〜2.25秒 に伸びます。
- R の詠唱: DD の enemytips は「詠唱に時間がかかるという欠点がある」です。wiki の欄は「CAST TIME: none」で、0.5秒後から撃てて、着弾は 0.627秒後です。
- 難易度: DD は 8 です。wiki は「difficulty rating of 1」です。尺度が違うとみられます（推測）。
- 分類: DD のタグ「Mage, Support」は、wiki の旧分類（Legacy class）と同じです。wiki の今のクラスは Artillery です。
- 一致したもの: Q の CD 9/8/7/6/5・コスト 80/90/100/110/120、W の CD 14/13/12/11/10・射程 1000・コスト 80/90/100/110/120、E の CD 13/12.5/12/11.5/11・コスト 60/65/70/75/80、R の CD 130/115/100・射程 5000・コスト 100。
- 一致したもの（説明）: パッシブ（通常攻撃でマナ回復、キルで間隔が縮む）、W（中心はダメージとスロウが大きい）、R（移動できなくなるかわりに、超長距離の攻撃）。
- DD のヒントと Strategy が同じもの: allytips の3つは、Tips の L105・L107・L109 と同じ内容です。enemytips の3つは、L113・L115・L117 と同じ内容です。

#### 取得できなかった項目（wiki・ゼラス）
- スキルごとの ARAM の違い: 見つからず。どのスキルにも「ARAM differences」がありません（Arena differences だけ）。
- スキルごとの Swiftplay の違い: 見つからず（記載なし）。情報欄の Swiftplay のタブも空です。
- ARAM: Mayhem の記載: 見つからず。
- V26.20〜V26.24 の変更: 見つからず。いちばん新しい見出しは V26.17 です。
- ミニオンとモンスターへのダメージの増減: 見つからず。
- E の CD（13〜11秒）と射程（1125）になった変更の記載: 見つからず（V4.2 の記載は CD 18/16/14/12/10・射程 1000）。
- Q の最大射程が 1450 に、自分へのスロウが 40% になった変更の記載: 見つからず（V4.2 の記載は 1400 と 50%）。
- R の Arcane Perfection の最大スタック: 3/4/5（説明）と 4/5/6（V13.14）が食い違い、今の値は見つからず。
- パッシブの値が 20 個並ぶ理由: 見つからず。
- パッシブと回避（dodge）の関係: 見つからず（ページ自身が「PENDING FOR TEST」）。
- Q の予告の線が敵に見えるか: 見つからず。
- Strategy の Champion Spotlight: 埋め込みの動画で、見つからず（オフラインのため）。
- Strategy の Mastery Usage: 見つからず（空）。

### あなたの試合: ゼラス（`user_w45.py`）

- 入力
  - processed（12/12 19:08 の build_dataset。595試合）: SR は 12/12 18:21 開始の試合まで、メイヘムは 12/12 15:01 開始の試合まで。
  - processed に無い LCU の試合: 20試合（うちメイヘム 17試合。12/13 02:2x の fetch_lcu で入った試合を含む）。build_dataset.py の lcu_game_to_info() と process_game() で、メモリ上だけで同じ形に変換した（集計表には、まだ入っていない）。
  - あなたのメイヘム（リメイクを除く）: 158試合（12/13 02:00 開始の試合まで）。
- 勝率は Wilson の95%区間。10試合未満は（参考）。リメイク・Bot・練習・チュートリアルは勝率から除く。
- LCU の試合は、味方への回復・シールドと死亡時間が0、ポジションと challenges の列が空（CLAUDE.md）。ダメージ比率・被ダメ＋軽減の比率・KP は計算した値（dmg_share・tank_share・kp_calc）。
- **ほかのプレイヤーの節は、集計だけ**です（シートにも集計だけを書く。試合ごとの日時・相手の名前は書かない）。

#### ゼラスを使った試合（全キュー。リメイク等も表に残す）
- 0試合（全キュー）

#### メイヘムの同じ試合の同クラスとの比べ（あなたの試合）
- メイヘムで使った試合なし

#### メイヘムで、あなた以外のゼラス（あなたを除く両チーム。リメイクを除いた試合。集計だけ）
- （公開するメタメモでは、相手・味方にいたときのあなたのチームの勝敗と、3人未満の体の内訳・範囲・ビルド・オーグメントは載せていない。担当メモ 7章と同じ決まり。数え方は第34・35波と同じ）
- **人数と平均**: 14人。ダメージ比率の平均 **18.4%**、被ダメ＋軽減の比率の平均 8.2%（第34・35波と同じ定義）。
- 内訳: 味方 7人・相手 7人。
- ダメージ比率の範囲: 5.5%〜31.0%（中央値 19.5%）。
- そのゼラスたちの K/D/A の平均: 8.1 / 5.7 / 21.6、デス/10分の平均 3.33。
- 最終ビルドに入っていた人数（14人中。多い順の上位12。消耗品・靴も数えた）: ルーデン エコー 8人、ソーサラー シューズ 8人、ラバドン デスキャップ 7人、マリグナンス 7人、シャドウフレイム 6人、ホライゾン フォーカス 6人、ヴォイド スタッフ 4人、ムダニ デカイ ロッド 3人、詰め替えポーション 3人、ライアンドリーの仮面 3人、ストームサージ 2人、増魔の書 2人
- うち、心の鋼 0人・ワーモグ アーマー 0人。
- オーグメントを選んでいた人数（14人中。多い順の上位12。勝率は出さない）: ツインファイア 4人、ジュエル ガントレット 4人、エウレカ 3人、変力装置 3人、力の追求 2人、素早さの追求 2人、貪欲な束縛 2人、パンとジャム 2人、（GoH_PentakillAug_Generic） 2人、究極の目覚め 2人、インファーナルソウル 2人、魔法的思考 2人

#### ゼラスに倒されたデス（deaths の killer がゼラス）
- 全キュー 18回、うちメイヘム 12回（processed の deaths.csv と、タイムラインのある LCU の試合）。キュー別: メイヘム 12回、スイフト 3回、ドラフト 3回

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
| ゼラス（`xerath`） | 遠隔・スキル型 | B（#68・勝率 49.49%・ピック率 6.78%） | 第34波の表に無い | 比べられない（第34波の表に無い） | 未所持・今週の無料ローテでもない（12/13 02:28 の取得）。これまでのクライアントの記録（保存した所持一覧の版）で無料ローテだったのは 無し（どの版にもいない）。値段 675 BE / 585 RP（wiki） | DD 8 / wiki 1（1〜3） | 0試合 / 0試合 | 14人・18.4%（被ダメ＋軽減 8.2%） |

- **ゼラス**: ゼラスは **B（#68・勝率 49.49%・ピック率 6.78%）**です（arammayhem。データ日 12/11）。遠隔シート 3-1 にはありません（11/24 の時点で、所持でも無料ローテでもなかった）。DD の難易度が 8 なので、第34波 8-4 の決まり（3-1 に無い体に、難易度 8 以上・主クラスがアサシン・味方に使う技が2つ以上を当てる）で「**好みに合わない**」にあたり、扱いは「交換（好みに合わない）」です（12/13 のあなたの回答）。Tier の決まりだけなら、今の B は「取ってよい」にあたります。

- **ゼラス**: 第34波の表にありません（11/29 の時点でデッキにいなかった）。点は数えていません（このシートでも数え直さない）。

### 取得できなかった項目（第45波・ゼラス）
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
