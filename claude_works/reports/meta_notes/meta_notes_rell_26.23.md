# メタメモ（レルのメイヘム用シート。第45波）

作成日: 2026-12-13

| 項目 | 内容 |
|---|---|
| 目的 | 12/13 の依頼「ボリベア、ジグス、レル、ナサス、オレリアンソル、ユナラ、ジグス、エズリアル、ドレイブンのメイヘムのmd fileを作成してください。他にも遠距離である程度強いチャンピオンは含めてください」への調査です。12/13 のあなたの回答で、新しく10体のメイヘム用シートを1枚ずつ作りました（読み手はあなた。ボリベア・オレリオン・ソル・ドレイヴンは前のシートのまま）。このファイルはレルの分です（依頼の8体の1体） |
| シート | [レル（メイヘム用）](../mayhem/cheatsheet_rell_mayhem_26.23.md) |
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
| 2026-12-13 02:27:35 | https://arammayhem.com/build/rell/ | 200 511,473 |
| 2026-12-13 02:28:52 | https://wiki.leagueoflegends.com/en-us/Rell | 200 742,067 |
| 2026-12-13 02:28:55 | https://wiki.leagueoflegends.com/en-us/Rell/Patch_history | 200 457,071 |
| 2026-12-13 02:28:58 | https://wiki.leagueoflegends.com/en-us/Rell/Strategy | 404 |
| 2026-12-13 02:29:01 | https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem?action=raw | 200 68,358 |
| 2026-12-13 02:29:04 | https://wiki.leagueoflegends.com/en-us/Module:ChampionData/data?action=raw | 200 392,292 |
| 2026-12-13 02:29:06 | https://wiki.leagueoflegends.com/en-us/Module:MapChanges/data/aram?action=raw | 200 18,232 |
| 2026-12-13 02:29:09 | https://wiki.leagueoflegends.com/en-us/V26.24 | 200 318,666 |
| 2026-12-13 02:29:44 | https://arammayhem.com/augments/armored-impact/ | 200 101,007 |
| 2026-12-13 02:30:03 | https://arammayhem.com/augments/celestial-body/ | 200 108,593 |
| 2026-12-13 02:30:06 | https://arammayhem.com/augments/courage-of-the-colossus/ | 200 125,523 |
| 2026-12-13 02:30:11 | https://arammayhem.com/augments/cruelty/ | 200 134,697 |
| 2026-12-13 02:30:27 | https://arammayhem.com/augments/escape-plan/ | 200 108,377 |
| 2026-12-13 02:30:38 | https://arammayhem.com/augments/forged-by-the-master/ | 200 102,734 |
| 2026-12-13 02:30:41 | https://arammayhem.com/augments/fortified/ | 200 96,102 |
| 2026-12-13 02:30:49 | https://arammayhem.com/augments/goliath/ | 200 154,496 |
| 2026-12-13 02:30:55 | https://arammayhem.com/augments/heavy-hitter/ | 200 124,920 |
| 2026-12-13 02:31:03 | https://arammayhem.com/augments/void-immolation/ | 200 108,360 |
| 2026-12-13 02:31:27 | https://arammayhem.com/augments/mad-scientist/ | 200 135,081 |
| 2026-12-13 02:31:50 | https://arammayhem.com/augments/quest-steel-your-heart/ | 200 172,849 |
| 2026-12-13 02:31:56 | https://arammayhem.com/augments/ravenous-bind/ | 200 105,800 |
| 2026-12-13 02:32:15 | https://arammayhem.com/augments/slime-time/ | 200 96,049 |
| 2026-12-13 02:32:18 | https://arammayhem.com/augments/soul-eater/ | 200 137,223 |
| 2026-12-13 02:32:37 | https://arammayhem.com/augments/tank-engine/ | 200 173,187 |
| 2026-12-13 02:32:54 | https://arammayhem.com/augments/titans-resolve/ | 200 105,976 |
| 2026-12-13 02:33:07 | https://arammayhem.com/augments/upgrade-immolate/ | 200 109,184 |

- 読み取り（第44波の作業フォルダの写しを、このセッションの作業フォルダで直して使った）
  - arammayhem のティアリストとビルド: `aram_w45.py`（中身は `sites_parse.aram()`。ティアリストは見出しと173行が取れなければ止める）。
  - arammayhem のオーグメントの説明文: `aug_w45.py`（「← Back to Augments 名前 レア度 説明 Last updated」の並び。10体のページとコンボ欄に出た84個すべて）。
  - wiki: `wiki_text.py` で本文をテキストにし、エージェントが読んだ（指示書 `wiki_brief_w45.md`。WebFetch は使っていない）。
  - メイヘムの調整: `mayhem_overrides.py`。26.24 の変更: `digest_w45.py`（V26.24 のチャンプの節と ARAM: Mayhem の節）。
  - Data Dragon: 16.24.1 の DD のまとめ（`digest\dd\Rell.md`・`_items.md`。第44波の作業フォルダで作ったもの）。
  - あなたの試合: `user_w45.py`（user_w35.py の写し）。自己テストは2つ（12/2 の processed で第34・35波の値が出ること、今の processed で集計表 13-2 のユナラ・ナサスの行が出ること）。

## 結果（第45波）

### arammayhem: ティアリスト
- 見出し: 「Updated for Patch 26.24 · Data updated: 2026-12-11」・173体（S+ 7体・S 19体・A 26体・B 17体・C 104体）。
- レル（Rell）: Tier B・#56・勝率 53.93%・クラス Tank・順位の動き ▲1（ティアリストの行）。

### arammayhem: レル（26.24・データ日 2026-12-11。スクリプトで取得）
- **見出し**: B・#56（Rank Δ ▲1）・勝率 53.93%・ピック率 3.32%
- **オーグメント**（ページ上の評価・順位 / 全体の評価・順位 / 出現率）
  - プリズム: 大巨人 S#4 / S#12 / 13.30%、冷酷な一撃 B+#28 / B+#85 / 11.17%、巨人の勇気 A-#22 / A-#70 / 10.19%、巨人の誓い B+#29 / B#89 / 7.16%、イカシアの滅亡 S-#6 / S-#18 / 5.20%、狂気の化学者 S-#5 / S-#15 / 5.08%
  - ゴールド: タンクエンジン S-#5 / S#6 / 22.39%、アーマーインパクト A+#12 / S-#19 / 17.69%、クエスト: 覚悟を決めろ A+#10 / S-#14 / 15.07%、聖体 A#19 / A#42 / 11.00%、貪欲な束縛 A#21 / A#53 / 8.64%、ソウルイーター A#17 / A+#37 / 8.09%
  - シルバー: ヘビーヒッター S#2 / S-#20 / 12.24%、要塞化 A-#19 / A-#63 / 9.28%、猛火 アップグレード S-#5 / A+#28 / 7.84%、脱出プラン S+#1 / S-#17 / 5.01%、スライムタイム S-#6 / A+#29 / 4.37%、マスターに鍛えられて A+#8 / A+#31 / 2.70%
- **コンボ欄**（0件。説明は英語の原文）: 
- **スキル**（最大にする順。ピック率 / 勝率）: Q＞E＞W 34.85% / 54.03%、Q＞W＞E 25.84% / 54.07%、W＞Q＞E 12.74% / 54.29%
- **スタート**（ピック率 / 勝率）: クロース アーマー → チェイン ベスト 3.11% / 61.14%、ルビー クリスタル → ガーディアン ホーン 1.72% / 60.74%、クロース アーマー 0.49% / 64.71%、再生の珠 → ジャイアント ベルト → ルビー クリスタル → バミ シンダー 0.31% / 65.44%、チェイン ベスト 0.43% / 60.94%
- **靴**: マーキュリー ブーツ 34.76% / 53.25%、プレート スチールキャップ 14.33% / 55.03%、アイオニア ブーツ 1.11% / 55.19%
- **コア上位5**: 心の鋼 → ワーモグ アーマー → 終わりなき絶望（16.03% / 54.56%）、心の鋼 → 終わりなき絶望 → ワーモグ アーマー（12.92% / 56.95%）、心の鋼 → ワーモグ アーマー → ソーンメイル（4.83% / 49.49%）、心の鋼 → 終わりなき絶望 → ソーンメイル（4.70% / 52.40%）、心の鋼 → 冬の訪れ → 終わりなき絶望（3.36% / 52.74%）
- **完成品の上位5**: 心の鋼（94.51% / 53.85%）、ワーモグ アーマー（65.69% / 54.75%）、終わりなき絶望（65.51% / 54.34%）、ソーンメイル（36.87% / 50.13%）、変幻自在のジャック＝ショー（18.37% / 51.83%）
- **ページの履歴**（Stats history のスナップショット。日付はスナップショットの日。48件のうち 11/10 以降）

| スナップショット | パッチ | Tier・順位 | 勝率 | ピック率 |
|---|---|---|---|---|
| 2026-11-10 | 26.22 | B・#65 | 54.46% | 3.51% |
| 2026-11-12 | 26.22 | B・#67 | 54.52% | 3.49% |
| 2026-11-13 | 26.22 | B・#67 | 54.51% | 3.48% |
| 2026-11-14 | 26.22 | B・#66 | 54.48% | 3.46% |
| 2026-11-15 | 26.22 | B・#67 | 54.47% | 3.45% |
| 2026-11-16 | 26.22 | B・#67 | 54.45% | 3.43% |
| 2026-11-17 | 26.22 | B・#67 | 54.45% | 3.42% |
| 2026-11-18 | 26.22 | B・#67 | 54.43% | 3.41% |
| 2026-11-19 | 26.22 | B・#66 | 54.41% | 3.41% |
| 2026-11-20 | 26.22 | B・#54 | 54.22% | 3.41% |
| 2026-11-21 | 26.23 | B・#61 | 53.61% | 3.11% |
| 2026-11-23 | 26.23 | B・#61 | 53.50% | 3.02% |
| 2026-11-24 | 26.23 | B・#61 | 53.42% | 2.97% |
| 2026-11-25 | 26.23 | B・#62 | 53.47% | 2.98% |
| 2026-11-27 | 26.23 | B・#61 | 53.64% | 3.03% |
| 2026-11-28 | 26.23 | B・#60 | 53.69% | 3.05% |
| 2026-11-29 | 26.23 | B・#63 | 53.75% | 3.07% |
| 2026-11-30 | 26.23 | B・#63 | 53.79% | 3.08% |
| 2026-12-02 | 26.23 | B・#63 | 53.84% | 3.10% |
| 2026-12-03 | 26.23 | B・#64 | 53.87% | 3.12% |
| 2026-12-05 | 26.23 | B・#64 | 53.88% | 3.13% |
| 2026-12-06 | 26.23 | B・#64 | 53.89% | 3.14% |
| 2026-12-07 | 26.23 | B・#63 | 53.90% | 3.16% |
| 2026-12-10 | 26.23 | B・#63 | 53.90% | 3.17% |
| 2026-12-11 | 26.23 | B・#57 | 54.05% | 3.32% |
| 2026-12-12 | 26.24 | B・#56 | 53.93% | 3.32% |
- スナップショットの日付は、データ日の翌日とみられます（第30波と同じ見方。推測）。

### 11/29 の値（第34波のメタメモ）との比べ

| 体 | 11/29（Tier・順位・勝率・ピック率） | 12/11 | コアの1番目（11/29 → 12/11） | コア5行が同じ | 完成品5行が同じ | 靴3行が同じ |
|---|---|---|---|---|---|---|
| レル | 第34波の表に無い | B・#56・53.93%・3.32% | — | — | — | — |
- 「同じ」は、名前・ピック率・勝率が小数まで同じこと。コアと完成品の表が同じなら、サイトの表が更新されていない可能性があります（第44波のケイルと同じ見方）。

### arammayhem: オーグメントの効果（レルのページに出た18個）
- 出どころ: 今回取ったオーグメントのページ（12/13 02:3x。ページの「Last updated」は表示のまま）。英語の説明文のまま。
- オーグメントの勝率は載せない（Riot の開発者ポリシー）。

| レア度 | 日本語名 | 英語名 | ページ上の評価・順位 / 全体の評価・順位 / 出現率 | 説明文（出どころ） |
|---|---|---|---|---|
| プリズム | 大巨人 | Goliath | S#4 / S#12 / 13.3% | Grants 35% bonus health, 15% adaptive force, and 50% increased size.（オーグメントのページ。サイトの全体 S #17・ピック率 36.57%・更新 Dec 12, 2026） |
| プリズム | 冷酷な一撃 | Cruelty | B+#28 / B+#85 / 11.17% | Immobilizing or grounding an enemy champion summons a comet above them that lands at their current location after 1 second, dealing 50 to 150 (+ 40% AP) (+ 4% of your maximum health) magic damage to enemies within the area (6 second cooldown per target per cast instance).（オーグメントのページ。サイトの全体 B+ #154・ピック率 9.22%・更新 Dec 12, 2026） |
| プリズム | 巨人の勇気 | Courage of the Colossus | A-#22 / A-#70 / 10.19% | Immobilizing or grounding an enemy champion grants a shield for 3 seconds that absorbs 100 to 300 (+ 5% maximum health) damage (5 second cooldown per cast instance). Shields can stack between multiple triggers of this effect, though not refreshing the duration of previous shields.（オーグメントのページ。サイトの全体 A- #129・ピック率 9.49%・更新 Dec 12, 2026） |
| プリズム | 巨人の誓い | Titan's Resolve | B+#29 / B#89 / 7.16% | Gain stacks when taking or dealing damage. For every the required number of stacks, gain Adaptive Force, Armor, Magic Resist, Size, and Tenacity. Changed in patch 26.22 The Juggernauting stacks needed for each gain of Adaptive Force, Armor, Magic Resist, Size and Tenacity drop from 10 to 7. Official 26.22 notes（オーグメントのページ。サイトの全体 B #166・ピック率 20.85%・更新 Dec 12, 2026） |
| プリズム | イカシアの滅亡 | Icathia's Fall | S-#6 / S-#18 / 5.2% | Quest: Icathia's Fall - Immediately: Gain a Bami's Cinder and you can purchase 2 Immolate Items. Requirement: Possess Sunfire Aegis and Hollow Radiance. Reward: These Items combine into Void Immolation. Passive - Desolate: Killing an enemy deals magic damage around them.（オーグメントのページ。サイトの全体 S- #25・ピック率 9.22%・更新 Dec 12, 2026） |
| プリズム | 狂気の化学者 | Mad Scientist | S-#5 / S-#15 / 5.08% | Upon acquiring this augment and each time you respawn, gain either 30% adaptive force, 20% bonus health, and 40% increased size or 70 ability haste, 40% bonus movement speed, and 40% reduced size.（オーグメントのページ。サイトの全体 S #20・ピック率 37.46%・更新 Dec 12, 2026） |
| ゴールド | タンクエンジン | Tank Engine | S-#5 / S#6 / 22.39% | Scoring a champion takedown generates a stack, stacking infinitely. For each stack, increase your maximum health and size by 5%. Lose 65% of stacks on death.（オーグメントのページ。サイトの全体 S #7・ピック率 34.51%・更新 Dec 12, 2026） |
| ゴールド | アーマーインパクト | Armored Impact | A+#12 / S-#19 / 17.69% | Using an Ability causes your next Attack to deal additional damage based on your Armor.（オーグメントのページ。サイトの全体 S- #26・ピック率 18.62%・更新 Dec 12, 2026） |
| ゴールド | クエスト: 覚悟を決めろ | Quest: Steel Your Heart | A+#10 / S-#14 / 15.07% | Quest: Obtain Heartsteel and accumulate over 300 bonus health from Colossal Consumption. Reward: Upon completing your Quest, increase the bonus health gained from Heartsteel Colossal Consumption by 200%.（オーグメントのページ。サイトの全体 S #19・ピック率 25.16%・更新 Dec 12, 2026） |
| ゴールド | 聖体 | Celestial Body | A#19 / A#42 / 11.0% | Gain 1250 bonus health, but reduce your damage output by 10%.（オーグメントのページ。サイトの全体 A #75・ピック率 18.63%・更新 Dec 12, 2026） |
| ゴールド | 貪欲な束縛 | Ravenous Bind | A#21 / A#53 / 8.64% | Immobilizing or Grounding enemy champions with your chosen ability deals extra damage and heals you. Changed in patch 26.22 The base healing increases from 50–200 to 75–300, based on champion level. The bonus-health scaling increases from 10% to 12%. Official 26.22 notes（オーグメントのページ。サイトの全体 A #94・ピック率 17.14%・更新 Dec 12, 2026） |
| ゴールド | ソウルイーター | Soul Eater | A#17 / A+#37 / 8.09% | Immobilizing or grounding an enemy champion grants you 20 bonus health, stacking infinitely (5 second cooldown per cast instance). Changed in patch 26.22 The maximum health gained when immobilizing an enemy champion increases from 20 to 30 per stack. Official 26.22 notes（オーグメントのページ。サイトの全体 A+ #67・ピック率 7.76%・更新 Dec 12, 2026） |
| シルバー | ヘビーヒッター | Heavy Hitter | S#2 / S-#20 / 12.24% | Basic attacks deal bonus physical damage equal to 3.5% of your maximum health.（オーグメントのページ。サイトの全体 S- #27・ピック率 25.41%・更新 Dec 12, 2026） |
| シルバー | 要塞化 | Fortified | A-#19 / A-#63 / 9.28% | Gain 20 Armor, then increase your bonus Armor by 25%.（オーグメントのページ。サイトの全体 A- #111・ピック率 16.67%・更新 Dec 12, 2026） |
| シルバー | 猛火 アップグレード | Upgrade Immolate | S-#5 / A+#28 / 7.84% | Hollow Radiance and Sunfire Aegis grant 12 gold for each target affected by their Immolate. Also gain 250 gold.（オーグメントのページ。サイトの全体 S- #43・ピック率 12.90%・更新 Dec 12, 2026） |
| シルバー | 脱出プラン | Escape Plan | S+#1 / S-#17 / 5.01% | Upon dropping below 35% of your maximum health, gain a shield for 65% of your maximum health, 150% bonus movement speed, and reduced size (75 second cooldown). These effects all decay over 5.5 seconds.（オーグメントのページ。サイトの全体 S- #24・ピック率 31.24%・更新 Dec 12, 2026） |
| シルバー | スライムタイム | Slime Time | S-#6 / A+#29 / 4.37% | Every few seconds, Autocast a burst of slime from your body, dealing magic damage to nearby enemies. If you hit a champion, secrete a blob that heals you when walked over.（オーグメントのページ。サイトの全体 A+ #50・ピック率 9.52%・更新 Dec 12, 2026） |
| シルバー | マスターに鍛えられて | Forged By The Master | A+#8 / A+#31 / 2.7% | Increase your Item and Augment damage by the required number of.（オーグメントのページ。サイトの全体 A+ #55・ピック率 29.96%・更新 Dec 12, 2026） |

### arammayhem: コンボ欄
- 0件

### メイヘムの調整（wiki。12/13 02:2x の保存）
- 出典: [ARAM: Mayhem](https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem) の「List of mode overrides」と、Module:ChampionData の aram の値（`mayhem_overrides.py`）。
- メイヘムの調整＝ARAM の調整に、メイヘムの上乗せを重ねたもの。メイヘムの表の「changed to X from Y」の Y は ARAM の値（X がメイヘムでの値）。

| チャンプ | ARAM の調整（Module の aram） | メイヘムの表（原文） | wiki の Last changed（Module。チャンプ全体の最後の変更で、ARAM の値の変更の日ではない） |
|---|---|---|---|
| レル（Rell） | 与えるダメージ −5%、受けるダメージ ±0%、シールド量 −10% | 表に無し（ARAM の調整のまま） | V26.09 |
- wiki のページの編集者の注記（原文）: 「In the table below, assume the fork date of the in-game table to be 25.17, per the latest observations」。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとみられ、今の ARAM の値と同じとは限りません（第30波と同じ）。
- 同じページの「Health relic」の行（原文の要約）: 範囲の回復は、減った体力の22%（通常は16%）。マナの回復も、減ったマナの22%（通常は16%）（第30波と同じ）。

### wiki: ARAM の調整の元のデータ（Module:MapChanges/data/aram。12/13 02:2x の保存）
- Rell の行は見つからず（このモジュールに、このチャンプのスキルごとの ARAM の調整の行が無い）。

### 26.24 の変更（wiki V26.24。`digest_w45.py`）
- レル（Rell）: 調整なし（Champions の節に名前が無い）
| Titan's Resolve | 巨人の誓い・プリズム | Stacks per Level of Juggernautmaxxing: 7 ⇒ 8 | レル（プリズム。B+#29 / B#89 / 7.16%） |

### Data Dragon 16.24.1: スキル説明とヒント（DD のまとめ）

#### レル（Rell・id Rell・key 526）

- 称号: 鋼鉄の乙女 / タグ: Tank, Support / 難易度: 0 / リソース: マナ
- P 革新の鬨（Break the Mold）: 通常攻撃またはスキルを命中させると追加で魔法ダメージを与え、対象から物理防御と魔法防御を奪う。
- Q 破鋼撃（Shattering Strike）: CD 11/10.5/10/9.5/9 / 射程 600 / コスト 50 / 直線上のユニットに魔法ダメージを与え、対象のシールドを破壊してスタンさせる。
- W フェロマンシー: 装着（Ferromancy: Crash Down）: CD 10 / 射程 450 / コスト 40 / 騎馬形態: 「騎馬解除」をして、鎧をまとって突撃し、敵をノックアップさせて大量のシールドを獲得する。騎馬解除中は物理防御、魔法防御、攻撃速度、射程距離が増加するが、移動速度が低下する。 騎馬解除中: 鋼鉄の馬を形成して「騎馬形態」となり、瞬間的に移動速度が増加して、次に通常攻撃を行った敵をノックアップさせる。
- E 重槍突貫（Full Tilt）: CD 14/13/12/11/10 / 射程 1200 / コスト 40 / 自動効果: 非戦闘時の移動速度が増加する。 発動効果: 自身と味方1体の移動速度が徐々に増加する。敵またはお互いの方向に移動する場合、この増加量は2倍になる。次の通常攻撃で爆発を引き起こし、魔法ダメージを与える。
- R 磁気嵐流（Magnet Storm）: CD 120/100/80 / 射程 200 / コスト 100 / 猛烈な磁場を発生させ、周囲の敵を自身の方向に引き寄せる。その後も少しの間、継続的に周囲の敵を自身の方向に引き付け、効果時間をかけて魔法ダメージを与える。
- allytips（味方向け）:
  - （なし）
- enemytips（敵向け）:
  - （なし）

### Data Dragon 16.24.1: アイテムの説明（レルの表と、あなたの最終ビルド、ほかのプレイヤーの最終ビルドに出たもの。SR の行）
- 出典: DD のまとめ（`_items.md`。HTML を除いた説明）。値が空になっている所は、DD の説明文に数値が入っていないものです。

- **心の鋼**（Heartsteel・3084・3000G）: 体力900 基本体力自動回復100% 巨人の食欲 対象ごとに(0秒) 数秒間、敵チャンピオンの近くにいると、その対象に行う次の通常攻撃が70 + 最大体力の6%の追加物理ダメージを与え、自身は最大体力がそのダメージの10%増加する。 ゴライアス 最大体力1000ごとに、サイズが3%増加する(最大30%)。
- **ワーモグ アーマー**（Warmog's Armor・3083・3100G）: 体力1000 基本体力自動回復100% ワーモグの心臓 自身の増加体力が2000以上で、8秒間ダメージを受けずにいると、毎秒0の体力を回復する。 ワーモグの活力 自身のアイテム体力の12%にあたる追加体力を獲得する(0)。
- **終わりなき絶望**（Unending Despair・2502・2800G）: 体力400 物理防御 50 スキルヘイスト15 苦辛 チャンピオンとの戦闘中は、4秒ごとに周囲の敵チャンピオンに魔法ダメージを与え、与えたダメージの250%にあたる体力を回復する。
- **ソーンメイル**（Thornmail・3075・2450G）: 体力150 物理防御 75 棘 通常攻撃を受けると、攻撃者に魔法ダメージを与え、対象がチャンピオンだった場合は、3秒間40%の「負傷」を付与する。
- **冬の訪れ**（Winter's Approach・3119・2400G）: 体力550 マナ500 スキルヘイスト15 畏怖 0の体力を獲得する。 マナフロー (8秒、最大4チャージ) 通常攻撃とスキルが命中すると最大マナが3(チャンピオンに対しては2倍)増加する。 最大マナが360になると、「フィンブルウィンター」に変化する。
- **変幻自在のジャック＝ショー**（Jak'Sho, The Protean・6665・3200G）: 体力350 物理防御 45 魔法防御45 強靭なるヴォイドの子ら チャンピオンとの戦闘を開始してから5秒後に、戦闘終了まで物理防御と魔法防御が30%増加する。
- **マーキュリー ブーツ**（Mercury's Treads・3111・1250G）: 魔法防御20 移動速度45 行動妨害耐性30%
- **プレート スチールキャップ**（Plated Steelcaps・3047・1200G）: 物理防御 25 移動速度45 プレート 通常攻撃で受けるダメージを10%軽減する。
- **アイオニア ブーツ**（Ionian Boots of Lucidity・3158・900G）: スキルヘイスト10 移動速度45 アイオニアン・インサイト 10のサモナースペルヘイストを獲得する。
- **クロース アーマー**（Cloth Armor・1029・300G）: 物理防御 15
- **チェイン ベスト**（Chain Vest・1031・800G）: 物理防御 40
- **ルビー クリスタル**（Ruby Crystal・1028・400G）: 体力150
- **ガーディアン ホーン**（Guardian's Horn・2051・950G）: 体力150 治癒: 5秒ごとに20の体力を回復する。屈強: チャンピオンによる通常攻撃とスキルのダメージを15低減する(継続ダメージスキルに対しては効果が25%)。
- **再生の珠**（Rejuvenation Bead・1006・300G）: 基本体力自動回復100%
- **ジャイアント ベルト**（Giant's Belt・1011・900G）: 体力350
- **バミ シンダー**（Bami's Cinder・6660・900G）: 体力150 スキルヘイスト5 猛火 ダメージを受けるか与えると、3秒間、周囲の敵に毎秒魔法ダメージを与える。
- **ジーク コンバージェンス**（Zeke's Convergence・3050・2200G）: 体力300 物理防御 25 魔法防御25 スキルヘイスト10 氷炎のテンペスト アルティメットスキルを使用すると自身の周りに5秒間、嵐を発生させる。この嵐は敵チャンピオンに毎秒30の魔法ダメージを与え、対象に30%のスロウ効果を付与する。
- **ケイニック ルーケルン**（Kaenic Rookern・2504・2900G）: 体力400 魔法防御80 基本体力自動回復100% メイジベイン 15秒間魔法ダメージを受けずにいると、魔法ダメージを防ぐシールドを獲得する。
- **ヌルマジック マント**（Null-Magic Mantle・1033・400G）: 魔法防御20
- **キンドルジェム**（Kindlegem・3067・800G）: 体力200 スキルヘイスト10

**材料（Data Dragon 16.24.1 の item.json の `from`。コアに出た完成品）**

- 心の鋼（3,000G） ＝ ジャイアント ベルト ＋ クリスタル ブレーサー ＋ ジャイアント ベルト
- ワーモグ アーマー（3,100G） ＝ ジャイアント ベルト ＋ ジャイアント ベルト ＋ クリスタル ブレーサー
- 終わりなき絶望（2,800G） ＝ チェイン ベスト ＋ キンドルジェム ＋ ルビー クリスタル
- ソーンメイル（2,450G） ＝ ブランブル ベスト ＋ チェイン ベスト ＋ ルビー クリスタル
- 冬の訪れ（2,400G） ＝ 女神の涙 ＋ ジャイアント ベルト ＋ キンドルジェム

### wiki: レル（エージェントの読み取り。`research\rell_wiki.md` をそのまま入れた）
#### wiki: レルのスキル（情報欄の「Last changed」は V26.09）
- **パッシブ**（Break the Mold）: 日本語名は「革新の鬨」です（DD）。
  - 通常攻撃に、追加の魔法ダメージが乗ります（通常攻撃時効果）。値は、自分の物理防御の合計の 5% と、魔法防御の合計の 5% の和です。
    - 2か所で一致します（説明と、V14.23「New Effect: Now deals on-hit magic damage equal to 5% total armor and 5% total magic resistance.」）。
  - 通常攻撃（通常攻撃時効果）とスキルを、ミニオン以外の敵に当てると、スタックを1つ付けます。時間は 5 秒です。当てるたびに時間が延び、最大 5 スタックです。
    - 5 秒は2か所で一致します（説明と、V13.11「Duration increased to 5 seconds from 4.」）。
    - 最大 5 も2か所です（説明と、V13.11「New Effect: Resistance steal now stacks up to 5 times per target.」）。
    - V13.11 に「New Effect: Abilities now apply one stack per target.」とあります（スキルは、対象ごとに1スタック）。
  - 1スタックごとに、相手の物理防御と魔法防御を 3% 下げます。最大 15% です（説明と、V14.24「Resistances reduction per stack increased to 3% from 2%.」の2か所）。
  - 下げた分を、レルが増加物理防御・増加魔法防御として得ます。スタックの付いた敵すべての分を足します（説明）。
    - V13.11 に「New Effect: Gained resistances remain for the full duration even if a target dies.」とあります。
  - 1スタックの最低の低下量: 1.5〜3.18（レベルで変わる）です（説明）。
    - HTML のツールチップの式は「1.5 + (3-1.5)/17*(x-1)」で、値は Lv1〜Lv20 の 20 個です。Lv18 で 3、Lv20 で 3.18 です。
    - V14.24 の記録は「Minimum resistances reduction increased to 1.5 – 3 (based on level) from 1 – 2 (based on level).」です。Lv18 までの書き方との違いで、食い違いではありません（式からの読み方）。
  - スナップショット: 最初のスタックで、相手のその時の物理防御・魔法防御を記録します。以後のスタックは、記録した値で計算します。デバフが切れるまで続きます（Notes）。
    - Notes の例: 一時的に防御が増えた相手に最初のスタックを付けると、増えた値で記録されます。増加が切れたあと、相手は大きく防御を失います。
  - 建物には効きません（「The attacks do not affect structures.」）。
  - スペルシールドで防がれません（Counters: Not Blocked）。Parries は「Blocked」です。ダメージの分類は Proc damage（魔法）です。
  - 対象: 自分と敵（Targeting input: Passive、Affects: Self, Enemies）。
  - 味方に使える: いいえ（「Affects: Self, Enemies」）。
- **Q**（Shattering Strike）: 日本語名は「破鋼撃」です（DD）。
  - コストはマナ 50 です（情報欄と、V10.25 の追加時の記録「Mana Cost: 50.」の2か所）。
  - CD は 11/10.5/10/9.5/9 秒です（情報欄と、V13.11「Cooldown increased to 11 / 10.5 / 10 / 9.5 / 9 seconds from 9 / 8 / 7 / 6 / 5.」の2か所）。
  - 詠唱は 0.4 秒です（情報欄と、V13.12「Cast time reduced to 0.4 seconds from 0.5.」の2か所）。
  - 範囲は長方形です。前に 520、後ろに 220、幅 150 です（欄のツールチップ「Rectangle forward range」「Rectangle backward range」「Rectangle width」）。
    - 520 と 220 は2か所で一致します（V13.11「Forward range reduced to 520 units from 685.」「Backward range increased to 220 units from 150.」）。幅は1か所だけです。
  - 使うと、前に 100 突き出します（lunge。説明と V13.11 の2か所）。V13.11 には「Does not count as a movement spell.」とあります。
    - 詠唱中にイモビライズ・グラウンド・サイレンスを受けると、突き出しません。そのぶん届く距離が短くなります（Notes）。
    - 詠唱の終わりの位置から撃ちます（Notes）。
  - 当たった敵すべての、ダメージを防ぐシールドを壊します。そのあとで魔法ダメージを与え、スタンさせます（説明）。
    - モンスターのシールドは壊しません（説明の「excluding the shields of monsters」と、V14.4「Removed: No longer destroys shields against monsters.」の2か所）。
  - ダメージ: 60/100/140/180/220（+ 魔力の 60%）です。
    - 基本値は2か所で一致します（説明と、V13.12「Base damage reduced to 60 / 100 / 140 / 180 / 220 from 70 / 110 / 150 / 190 / 230.」）。
    - 60% も2か所です（説明と、V13.11 の June 2nd Hotfix「AP ratio increased to 60% AP from 50% AP.」）。
    - 2体目以降も減りません（V13.11「Removed: Damage is no longer reduced to 50% against targets beyond the first.」）。
  - スタン: 0.65 秒です（説明と、V14.23「Stun duration reduced to 0.65 seconds from 0.75.」の2か所）。
  - 詠唱のあと 0.35 秒、レルは行動できません（1か所だけ）。
  - QUEUE THRESHOLD は 0.25 です（先行入力を受け付ける時間。ツールチップ）。
  - スペルシールドで防がれます（Blocked）。飛び道具を防ぐ効果では防がれません（Projectile: Not Blocked）。ダメージの分類は範囲ダメージ（魔法）です。
  - E の強化が乗ります（下の E）。
  - 対象: 敵（Targeting input: Direction、Affects: Enemies）。
  - 味方に使える: いいえ（「Affects: Enemies」）。
    - V13.11 より前の Q には、E で結んだ味方を回復する効果がありました（「Removed: No longer heals herself or an ally tethered with Attract and Repel …」）。今はありません。
- **W**（Ferromancy: Crash Down / Ferromancy: Mount Up）: W には2つの形があります。
  - 日本語名は、Crash Down が「フェロマンシー: 装着」です（DD）。Mount Up は日本語名見つからず（DD に別の名前がありません）。
  - DD の説明は、騎乗を「騎馬形態」、下馬を「騎馬解除」と書いています。
  - **騎乗中（Mounted）の W = Crash Down**:
    - 自動の効果（Mounted Alacrity）: 騎乗中は、移動速度が +20/25/30/35/40 です（固定値。説明と、V14.23「New Effect - Mounted Alacrity: While Rell is mounted, she passively gains 20 / 25 / 30 / 35 / 40 bonus movement speed.」の2か所）。
      - W を覚えていない（ランク 0）ときも +15 です（Notes。1か所だけ）。
    - コストはマナ 40 です（情報欄と、V10.25 の追加時の記録「Mana Cost: 40.」の2か所）。
    - CD は 10 秒です（情報欄と、V14.23「Cooldown reduced to 10 seconds from 11.」の2か所）。
    - 詠唱は 0.625 秒です（1か所だけ）。詠唱の間に、目標の位置へ跳びます。
    - 跳ぶ距離: 100〜400 です（欄のツールチップ「Minimum and maximum initial dash distance」）。400 は、V13.11「Dash range reduced to 400 units from 500.」と一致します。
      - 範囲の外を指定すると、最大の距離に跳びます（「Target at maximum range (clamped)」）。
    - 着地すると、近くの敵に魔法ダメージを与え、0.8 秒スタンさせ、0.4 秒ノックアップします。
      - 0.8 秒は2か所で一致します（説明と、V14.23「New Effect: Now also stuns for 0.8 seconds at the start of the displacement.」）。
      - 0.4 秒も2か所です（説明と、V14.23「Knock up duration reduced to 0.4 seconds from 1.」）。
      - 着地の範囲の半径は 180 です（欄と、V13.11「Effect radius reduced to 180 units from 200.」の2か所）。
    - そのあと 0.5 秒で、さらに 320 前にすべります。地形は越えません。通り道の敵にも当たります（説明と、V13.11「Slide distance reduced to 320 units from 375.」の2か所）。
      - すべりの当たり判定の半径は 200 です（欄のツールチップ「Sliding dash collision radius」。1か所だけ）。
      - Notes: 試すと、すべる距離は 250〜350 でした（指定した距離しだい）。壁の手前では、短い距離を同じ時間でゆっくり進みます。
    - ダメージ: 60/90/120/150/180（+ 魔力の 60%）です。
      - 基本値は2か所で一致します（説明と、V13.12「Base damage reduced to 60 / 90 / 120 / 150 / 180 from 70 / 100 / 130 / 160 / 190.」）。
      - 60% も2か所です（説明と、V11.3「AP ratio increased to 60% AP from 40% AP.」）。
    - シールド: 20/40/60/80/100（+ 最大体力の 11%）です。壊れるか、Mount Up を使うまで残ります。
      - 基本値は2か所で一致します（説明と、V25.15「Base shield reduced to 20 / 40 / 60 / 80 / 100 from 25 / 50 / 75 / 100 / 125.」）。
      - 11% も2か所です（説明と、V25.16「Shield health ratio reduced to 11% maximum health from 13%.」）。
      - シールドは自分だけに付きます（「granting herself a shield」）。
      - ARAM の情報欄には「Shielding -10%」があります（下の基本ステータス）。この W のシールドにかかるかは、ページに書かれていません。かかると思われます（推測）。
    - 騎乗中だけ使えます。使うと下馬（Dismounted）になります。詠唱の始めから、下馬の扱いです。
    - 跳ぶ間に R を使えます（説明と、Notes の表）。
    - 跳ぶ間・詠唱中の表（Notes）:
      - 通常攻撃と移動はできません。Q は使えません。E と R は使えます。
      - アイテムの発動効果は使えます。ヘクステック ロケットベルトだけ使えません。消費アイテムは使えます。
      - サモナースペルは、バリア・クラリティ・クレンズ・イグゾースト・ゴースト・ヒール・イグナイト・スマイトが使えます。フラッシュ・テレポート・リコール・Hexflash（日本語名見つからず）は使えません。
      - 止められるのは、死亡だけです（「Interrupted by: Death」）。
    - スペルシールドで防がれます（Blocked）。グラウンド中は使えません（Grounded: Disabled）。ノックダウンで止まります（Knockdown: Interrupted）。ダメージの分類は範囲ダメージ（魔法）です。
    - 対象: 敵（Targeting input: Location、Affects: Enemies）。
    - 味方に使える: いいえ（「Affects: Enemies」。シールドは「granting herself a shield」）。
  - **下馬中（Dismounted）の W = Mount Up**:
    - 自動の効果: 下馬中は、物理防御 +15%・魔法防御 +15%・攻撃速度 +20%・通常攻撃の射程 +75 です。
      - 15% は2か所で一致します（説明と、V14.23「Bonus resistances increased to 15% from 12%.」）。
      - 20% も2か所です（説明と、V14.23「Bonus attack speed reduced to 20% from 30%.」）。
      - 75 も2か所です（説明と、V13.11「New Effect: Now passively grants her 15 / 20 / 25 / 30 / 35% bonus attack speed and 75 bonus attack range while dismounted.」）。
      - 下馬中の射程は 175 + 75 = 250 です（計算）。
      - 下馬中の移動速度の低下は、今はありません（V14.23「Removed: Rell's movement speed is no longer reduced by 10% while dismounted.」）。
    - コスト: 決められません（食い違い。3つを記録します）。
      - 今のスキルの欄には、COST の行がありません（欄は COOLDOWN と CAST TIME だけ）。
      - V10.25 の追加時の記録には、Mount Up の「Mana Cost: 40.」があります（Patch history のページ 727 行）。そのあとの記録に、コストを変えた・無くした項目はありません。
      - DD の W の欄はコスト 40 です。ただし DD の W は1つの欄で、Crash Down と Mount Up を分けていません。
    - CD は 10 秒です（情報欄と、V14.23「Cooldown reduced to 10 seconds from 11.」の2か所）。詠唱はありません。
    - 使うと騎乗に戻り、移動速度 +30% を得ます。2 秒で減っていきます（説明と、V13.11「New Effect: Active now grants 30% bonus movement speed decaying over 2 seconds.」の2か所）。
      - 食い違い: 同じスキルの概要の文は「gains bonus movement speed for a short time, increased while moving towards enemy champions」です。
      - 一方、V13.11 に「Removed: Active no longer grants 15% bonus movement speed for 3.5 seconds, increased to 25 / 30 / 35 / 40 / 45% while moving towards enemy champions.」とあります。詳しい文と V13.11 では、敵に向かうと増える効果はありません（両方を記録します）。
    - 3.5 秒以内の次の通常攻撃を強化します。詠唱 0.2 秒、射程 +100、攻撃速度 +40% で、相手の位置へ突進します。
      - 3.5 秒・0.2 秒・+100 は、V10.25 の追加時の記録とも同じです。攻撃速度 +40% は1か所だけです。
      - 騎乗に戻ったあとの強化攻撃の射程は、175 + 100 = 275 です（計算。騎乗に戻ると下馬中の +75 は無くなる、という読み方）。
    - 着くか、ぶつかると: 追加の魔法ダメージ 10/25/40/55/70（+ 魔力の 40%）を与え、0.6 秒スタンさせ、0.4 秒かけて自分の向こう側へ 150 投げます。地形は越えません。
      - 基本値は2か所で一致します（説明と、V10.25 の追加時の記録）。40% も2か所です（説明と、V11.3「AP ratio increased to 40% AP from 30% AP.」）。
      - 0.6 秒は2か所です（説明と、V14.23「Stun duration reduced to 0.6 seconds from 1.」）。150 と 0.4 秒は1か所だけです。
    - 通常攻撃のタイマーをリセットします。ヘイルブレードの数え方では、リセットに入りません（Notes と、V26.09 の Editor's Note「This change did not happen and the attack reset still does not count for Hail of Blades.」）。
    - 下馬中だけ使えます。リコールの完了か復活で、自動で騎乗に戻ります。そのとき Mount Up の CD もリセットされます。試合の開始と復活は、いつも騎乗です（Notes）。
    - 強化攻撃は、グラウンドとスネア（root）の間も使えます（Grounded: Not Disabled）。突進はノックダウンで止まりますが、攻撃の効果は入ります。
    - 移動妨害を受けない相手にも、スタンは入ります（「Displacement immunity will not resist the application of the stun.」）。
    - 強化攻撃の詠唱中に相手が対象にできなくなる・死ぬ・離れる・見えなくなると、取り消されます。強化は消費されません。
    - スペルシールドで防がれます（Blocked）。Parries も「Blocked」です。ダメージの分類はスキルのダメージ（魔法）です。
    - 対象: 敵（Targeting input: Auto、Affects: Enemies）。
    - 味方に使える: いいえ（「Affects: Enemies」）。
- **E**（Full Tilt）: 日本語名は「重槍突貫」です（DD）。
  - コストはマナ 40 です（情報欄と、V13.11「Cost: 40 mana.」の2か所）。
  - CD は 14/13/12/11/10 秒です（情報欄と、V14.23「Cooldown reduced to 14 / 13 / 12 / 11 / 10 seconds from 15 at all ranks.」の2か所）。詠唱はありません。
  - 射程は 1200 です（中心からの距離。情報欄と、V13.11「Range: 1200 units.」の2か所）。QUEUE THRESHOLD は 0.5 です。
  - **味方チャンプ1体と自分に使います**。3 秒、2人とも移動速度 +15% を得ます。強化した味方か、見えている敵チャンプのほうを向いていると、+30% に増えます。
    - 15% と 30% は2か所で一致します（説明と、V26.07「Bonus movement speed increased to 15% from 10%.」「Increased bonus movement speed increased to 30% from 25%.」）。
    - 3 秒も2か所です（説明と、V13.11 の新しい E の記録）。
    - 増える条件を調べる距離: 味方は 2200、敵チャンプは 1600 です（欄のツールチップ。どちらも「estimated」。1か所だけ）。
    - 食い違い（言葉）: 概要の文は「increased when moving towards the empowered ally or an enemy champion」、詳しい文は「while facing the empowered ally or a visible enemy champion」です。
  - 対象を選ばずに使うか、自分に使うと、範囲の中で一番近い味方チャンプが自動で対象になります（1か所だけ）。
    - 範囲に味方がいないときの動きは、書かれていません（見つからず）。
    - V14.14 に「Bug Fix: Can no longer be used on allies without having vision of them.」とあります（見えない味方には使えません）。
  - 5 秒以内の次の通常攻撃か Q で、対象の周りに爆発を起こします（説明と V13.11 の2か所）。爆発の半径は 300 です（欄のツールチップ「Explosion radius」と、V13.11 の新しい E の記録の2か所）。
    - 追加の魔法ダメージ: 対象の最大体力の 5/5.5/6/6.5/7%（+ 魔力 100 ごとに 3%）です（説明と、V14.23「Health ratio increased to 5 / 5.5 / 6 / 6.5 / 7% of target's maximum health from 3% at all ranks.」「New Effect: Health ratio now scales with 3% per 100 AP.」の2か所）。
    - モンスターと建物への上限: 150〜317.65（レベルで変わる）です。ツールチップの式は「150 + (300-150)/17*(x-1)」（Lv1〜Lv20）で、Lv18 で 300 です。V14.23 の記録は「150 – 300 (based on level)」です（Lv18 までの書き方の違い。式からの読み方）。
    - Q が複数の敵に当たったときは、Spawn ID が一番小さいユニットを中心に爆発します（Notes）。
  - **スタン: 今の E にはありません**。
    - V13.11 より前の E（Attract and Repel）は、味方とつないだ線の上と周りの敵をスタンさせました（Patch history のページの「Release version」の節）。V13.11 で Full Tilt に変わりました（「Full Tilt - New E」）。
    - 今のスタンは、Q（0.65 秒）、Crash Down（0.8 秒 + ノックアップ 0.4 秒）、Mount Up の強化攻撃（0.6 秒 + 投げ）です。
  - 自動の効果: 今の E の欄にはありません。V14.23 で、E の「Mounted Alacrity」は W に移りました（「Removed - Mounted Alacrity: Rell no longer passively gains 5 – 50 (based on level) bonus movement speed while Mounted, reduced by 50% while in combat.」「Effect name moved to Ferromancy: Crash Down.」）。
  - スペルシールドで防がれます（Blocked）。ダメージの分類は範囲ダメージ（魔法）です。
  - 対象: 自分・味方・敵（Targeting input: Unit • Auto、Affects: Self, Allies, Enemies）。味方が遠いときは、範囲に入るまで歩いてから使います（「If targeting an ally, walk in range of the target unit to cast」）。
  - **味方に使える: はい**（「Rell powers up herself and the target allied champion for 3 seconds, both gaining 15% bonus movement speed」、「Affects: Self, Allies, Enemies」）。
  - 味方に使えるスキルの数: 今の形では、E の1つだけです（パッシブ・Q・W の2つの形・R は「いいえ」）。V13.11 より前の E（味方と結ぶ Attract and Repel）と Q の味方の回復は、今はありません。
- **R**（Magnet Storm）: 日本語名は「磁気嵐流」です（DD）。
  - コストはマナ 100 です（情報欄と、V10.25 の追加時の記録「Mana Cost: 100.」の2か所）。
  - CD は 120/100/80 秒です（情報欄と、V10.25 の追加時の記録の2か所）。CD は発動時に始まります（ツールチップ「Starts on-cast」）。
  - 詠唱は 0.25 秒です（情報欄と、V10.25 の追加時の記録の2か所）。詠唱の終わりの位置から使います（Notes）。
  - 最初に、周りの敵を内側へ引き寄せます（Airborne）。引き寄せの半径は 450 です（中心からの距離。ツールチップ「Initial knockup radius」）。
    - 最初の引き寄せ（Airborne）そのものの時間は、書かれていません（見つからず）。下の「2 秒」は、そのあとの力場の時間です。
  - そのあと 2 秒、周りに力場を作ります。0.25 秒ごとに魔法ダメージを与え、敵をレルのほうへ引きずります（Kinematics）。
    - 2 秒は2か所で一致します（説明と、V10.25 の追加時の記録）。
    - 力場の半径は 375 です（ツールチップ「Continous kinetics effect radius, center to edge」）。
    - 内側の半径は 225 です。引き寄せで、少なくともこの半径まで寄せます。この半径の中の相手は、引きずりません（ツールチップ）。
    - 引きずる速さは毎秒 300 です（ツールチップ「Kinematic attraction speed, in units per second」）。
    - 半径と速さは、どれも欄の1か所だけです。
  - ダメージ: 1回 18.75/31.25/43.75（+ 魔力の 13.75%）、合計 150/250/350（+ 魔力の 110%）です。
    - 合計の基本値は2か所で一致します（説明と、V26.07「Base damage increased to 150 / 250 / 350 from 120 / 200 / 280.」）。
    - 110% も2か所です（説明と、V11.3「Total AP ratio increased to 110% AP from 70% AP.」）。
    - 1回の値の 8 回分が、合計と一致します（2 秒 ÷ 0.25 秒。計算）。
  - Kinematics は、相手の行動を止めません。ほかの移動も止めません（「does not disable their actions nor intercept other forms of movement」）。
  - 引きずらない相手: ダッシュ中、Airborne などで動かされている、取り付いている（Attached）、移動妨害を受けない、行動妨害を受けない状態（Notes）。
  - スペルシールドは、最初の引き寄せを防ぎます。引きずりは防ぎません（Notes）。
  - 効果の間は、もう一度使えません（Notes）。
  - Crash Down の跳ぶ間に使えます（上の W）。
  - ダメージの分類は、範囲の持続ダメージ（AOE DOT・魔法）です。
  - 対象: 敵（Targeting input: Auto、Affects: Enemies）。
  - 味方に使える: いいえ（「Affects: Enemies」）。
- **基本ステータス**: 体力 620（成長 +104）・マナ 320（+40）・体力自動回復 7.5（+0.85）・マナ自動回復 7（+0.7）・物理防御 30（+4）・魔法防御 28（+1.8）・攻撃力 55（+3）・移動速度 315・射程 175（近接）・攻撃速度 0.625（成長 +2%）です。
  - AS ratio は「N/A」です（基本の攻撃速度と同じ、という意味。V13.11 に「Attack speed ratio increased to 0.625 from 0.55.」）。攻撃の振りは 21%、クリティカルダメージは 200% です。当たり判定の半径は 65 です。
  - 2か所で一致: 体力（V25.S1.3）・体力の成長（V12.10）・マナとその成長（V14.23）・体力自動回復（V13.13）とその成長（V13.11 の June 2nd Hotfix）・マナ自動回復とその成長（V14.23）・物理防御（V14.23）とその成長（V25.S1.3）・魔法防御とその成長（V14.23）・移動速度（V14.23）・攻撃速度（V13.11）とその成長（V14.23）。
  - 食い違い: 攻撃の振りは、情報欄が 21%、V14.23 が「Attack windup reduced to 18.75% from 21%.」です（両方を記録します）。
  - 1か所だけ（情報欄）: 攻撃力 55（+3）・射程 175・半径 65。DD も攻撃力 55・射程 175 です（攻撃力の成長は、下の「DD との違い」）。
  - そのほか: クラスは Vanguard、旧クラスは Tank・Support です。射程の種類は Melee、リソースはマナ、ロールは Support です。適応の種類は Magic です（V13.12「Default adaptive force changed to ability power from attack damage.」）。
  - **難易度**: HTML の「This champion has a difficulty rating of 2.」です（テキストの変換で落ちています）。スタイルの欄は Damage 1・Toughness 3・Control 3・Mobility 2・Utility 2 です（テキスト）。
  - 情報欄の Special statistics（参考）: ARAM のタブは「Damage Dealt -5%」「Damage Received +0%」「Shielding -10%」です（与えるダメージ −5%、受けるダメージ ±0%、シールド量 −10%）。
    - メイヘムの表にレルは無く、ARAM の調整のままです（`digest\mayhem_overrides.md`）。数字は ARAM のタブと同じです。
    - Swiftplay と Arena のタブは空です。ほかのモード（Nexus Blitz・One For All・Ultra Rapid Fire・Ultimate Spellbook）は使いません。
- **値段**: 2400 BE / 880 RP（情報欄の「Store price: 2400 | 880」。どちらが BE か RP かは、HTML の分類名「2400 BE champion」「880 RP champion」で確かめました。1か所だけ）
- **変更履歴**: V26.20〜V26.24 は、読めた範囲に変更なし。
  - 根拠: Patch history の一番新しい項目は V26.09 です（情報欄の Last changed も V26.09）。`digest\v2624_w45.md` も「レル（Rell）: 調整なし」です（食い違いなし）。
  - V26.09 の Mount Up の不具合の直しは、Editor's Note で「This change did not happen and the attack reset still does not count for Hail of Blades.」とされています。
  - 今のスキルの形は、V13.11 の「Gameplay Update」（E が Full Tilt に変わった。Patch history のページの「Current version」の節の始まり）と、V14.23 の「Gameplay Update」からです。
  - それより前で、今のプレイに大きく関わる変更は次の3件です。
  1. V26.07: E「Bonus movement speed increased to 15% from 10%.」「Increased bonus movement speed increased to 30% from 25%.」、R「Base damage increased to 150 / 250 / 350 from 120 / 200 / 280.」
  2. V25.15・V25.16: Crash Down のシールド「Base shield reduced to 20 / 40 / 60 / 80 / 100 from 25 / 50 / 75 / 100 / 125.」「Shield health ratio reduced to 11% maximum health from 13%.」
  3. V14.23（Gameplay Update）: Crash Down に「New Effect: Now also stuns for 0.8 seconds at the start of the displacement.」が付き、ノックアップは 0.4 秒になりました。Mounted Alacrity が E から W に移りました。E のダメージは、基本値と魔力の係数がなくなり、最大体力の 5〜7%（+ 魔力 100 ごとに 3%）になりました。

#### wiki: モード別の違い（Map-Specific Differences）
| スキル | 違い（原文） |
|---|---|
| パッシブ | ARAM differences: 記載なし / Swiftplay differences: 記載なし |
| Q | ARAM differences: 記載なし / Swiftplay differences: 記載なし |
| W | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Crash Down・Mount Up とも） |
| E | ARAM differences: 記載なし / Swiftplay differences: 記載なし |
| R | ARAM differences: 記載なし / Swiftplay differences: 記載なし |

- HTML に Map-Specific Differences のタブがありません（「Map-Specific」「differences」の語も 0 件）。`dl\wiki\mapchanges_aram_raw.lua` にも、レルのキーがありません（「Rell」の語が 0 件）。
- ARAM の調整は、情報欄の Special statistics の ARAM のタブ（与えるダメージ −5%、受けるダメージ ±0%、シールド量 −10%）だけです。
- **ARAM: Mayhem** の記載: 読めた範囲に無し（2つのページのテキストと HTML に「Mayhem」の語がありません）。メイヘムの表にもレルは無く、ARAM の調整のままです（`digest\mayhem_overrides.md`）。
- **読めた範囲**: 2つのページのテキストを、全部読みました。
  - Rell.txt は 1〜1983 行です（版 oldid=3892735。HTML の最終編集は 2025-05-02 11:30）。
  - Rell_Patch_history.txt は 1〜1040 行です（版 oldid=4013570。最終編集は 2026-04-29 16:24）。
  - digest\dd\Rell.md（1〜12 行）も全部読みました。DD の info と基本ステータスは、ローカルの `claude_works\data\static\ddragon\16.24.1\ja_JP\champion.json` の Rell の項目だけを読みました。
  - HTML は Grep と画面への表示だけで、タブ（data-title）、Special statistics、値段の分類名、難易度、欄の値とツールチップ、レベルで変わる値の式、W の2つの Notes のタブ、「ARAM」「Swiftplay」「Mayhem」の語を確かめました。
- **タブの確かめ方**: HTML の data-title は、Special statistics の7つ（Swiftplay・ARAM・Arena・Nexus Blitz・One For All・Ultra Rapid Fire・Ultimate Spellbook）と、Notes・Hide、W の「Ferromancy: Crash Down Notes」「Ferromancy: Mount Up Notes」だけです。
  - 「ARAM」と「Swiftplay」の語は、Special statistics のタブの1か所ずつだけです。
  - W の Notes は、Crash Down のタブが「Targeting input: Location」と跳ぶ間の表、Mount Up のタブが「Targeting input: Auto」と強化攻撃の注です。

#### wiki: Strategy（ページなし）
- Strategy のページは無い（12/13 の取得で 404）。

#### wiki: DD との違い
- 難易度: DD は 0 です。ローカルの DD の info は attack 0・defense 0・magic 0・difficulty 0 で、全部 0 です。wiki（HTML）の難易度は 2 です。
- パッシブ: DD は「通常攻撃またはスキルを命中させると追加で魔法ダメージを与え、対象から物理防御と魔法防御を奪う」です（DD）。
  - wiki では、追加の魔法ダメージは通常攻撃だけです。スキルはスタックを付けるだけです。スタックはミニオンには付きません。
- Q: DD の射程は 600 です。wiki は長方形の前 520・後ろ 220（+ 前に 100 突き出す）です。
- W（Crash Down）: DD の射程は 450 です。wiki は跳ぶ距離 100〜400（+ すべり 320）です。
  - DD の説明は「騎馬解除中は物理防御、魔法防御、攻撃速度、射程距離が増加するが、移動速度が低下する」です（DD）。wiki では、下馬中の移動速度の低下は V14.23 で無くなりました。
  - DD の説明には、Crash Down のスタン（0.8 秒）がありません（「敵をノックアップさせて」だけ）。
  - DD の Mount Up の部分も「次に通常攻撃を行った敵をノックアップさせる」だけです。wiki のスタン 0.6 秒と、150 の投げがありません。
- E: DD の説明は「自動効果: 非戦闘時の移動速度が増加する。」を含みます（DD）。wiki では、この自動の効果は V14.23 で W（Mounted Alacrity）に移りました。今の E の欄にはありません。
  - DD は「次の通常攻撃で爆発」です。wiki は「次の通常攻撃か Q」です。
  - DD の「敵またはお互いの方向に移動する場合、この増加量は2倍になる」は、wiki の 15% → 30% と合います。
- R: DD の射程は 200 です。wiki は引き寄せの半径 450、力場の半径 375、内側の半径 225 です。
- 基本ステータス: DD の攻撃力の成長（attackdamageperlevel）は 0 です。wiki は +3 です。
  - DD 16.24.1 では、173 体すべての攻撃力の成長が 0 です。DD 全体の癖で、レルだけの違いではありません。シートは wiki の +3 を使います。
  - ほかの値（体力 620・+104、マナ 320・+40、物理防御 30・+4、魔法防御 28・+1.8、攻撃力 55、移動速度 315、射程 175、攻撃速度 0.625・+2、体力自動回復 7.5・+0.85、マナ自動回復 7・+0.7）は、wiki と同じです。
- 一致するもの: Q のコスト 50・CD 11〜9、W のコスト 40・CD 10、E のコスト 40・CD 14〜10・射程 1200、R のコスト 100・CD 120/100/80。タグ（Tank・Support）も、wiki の旧クラスと同じです。
- DD の allytips と enemytips は、どちらも「（なし）」です。

#### 取得できなかった項目（wiki・レル）
- Strategy のページ: 無い（12/13 の取得で 404）。
- ARAM と Swiftplay の違い（Map-Specific Differences）: 5つのスキルとも見つからず（記載なし）。
- ARAM: Mayhem の記載: 2つのページに無し。
- Mount Up の日本語名: 見つからず（DD の W の名前は、Crash Down の「フェロマンシー: 装着」だけ）。
- Mount Up のコスト: 決められません（今の欄に COST の行が無い。V10.25 の追加時の記録は「Mana Cost: 40.」で、そのあと変更の記録なし。DD の W の欄は 40 だが、2つの形を分けていない）。
- R の最初の引き寄せ（Airborne）の時間: 見つからず（書かれているのは、そのあとの力場の 2 秒だけ）。
- E を使ったとき、範囲に味方がいない場合の動き: 見つからず。
- ARAM の「Shielding -10%」が、W のシールドにかかるか: 見つからず（ページに書かれていません）。
- 1か所だけで照合できなかった値: Q の幅 150・詠唱のあと 0.35 秒の行動不能・QUEUE THRESHOLD 0.25、Crash Down の詠唱 0.625 秒・すべりの半径 200・ランク 0 の +15、Mount Up の強化攻撃の攻撃速度 +40%・投げ 150 と 0.4 秒、E の検知の距離 2200 と 1600・自動の対象、R の半径 450・375・225 と速さ 300、基本ステータスの攻撃力 55（+3）・射程 175・半径 65、値段、難易度。
- 食い違い（両方を記録）: 攻撃の振り（情報欄 21%、V14.23 は 18.75%）、Mount Up のコスト（今の欄に COST が無い、V10.25 の記録と DD の W は 40）、Mount Up の移動速度（概要の文は「increased while moving towards enemy champions」、詳しい文と V13.11 は「30% … decaying over 2 seconds」で、敵に向かう増加なし）、E の条件の言葉（概要は「moving towards」、詳しい文は「facing」）。
- 見かけの食い違い（式で説明できるもの）: パッシブの最低の低下量（説明 1.5〜3.18、V14.24 は 1.5〜3）、E の上限（説明 150〜317.65、V14.23 は 150〜300）。ツールチップの式は Lv1〜Lv20 の値で、Lv18 の値が V14.23・V14.24 の数と同じです。
- 日本語名見つからず（対応表に無い）: Ferromancy: Mount Up、Hexflash。
- 担当外のため読んでいないもの: V26.24 のパッチノート本体（`wikitext\V26.24.txt`）。V26.20〜V26.24 の判断は、Patch history のページと `digest\v2624_w45.md` によります。

### あなたの試合: レル（`user_w45.py`）

- 入力
  - processed（12/12 19:08 の build_dataset。595試合）: SR は 12/12 18:21 開始の試合まで、メイヘムは 12/12 15:01 開始の試合まで。
  - processed に無い LCU の試合: 20試合（うちメイヘム 17試合。12/13 02:2x の fetch_lcu で入った試合を含む）。build_dataset.py の lcu_game_to_info() と process_game() で、メモリ上だけで同じ形に変換した（集計表には、まだ入っていない）。
  - あなたのメイヘム（リメイクを除く）: 158試合（12/13 02:00 開始の試合まで）。
- 勝率は Wilson の95%区間。10試合未満は（参考）。リメイク・Bot・練習・チュートリアルは勝率から除く。
- LCU の試合は、味方への回復・シールドと死亡時間が0、ポジションと challenges の列が空（CLAUDE.md）。ダメージ比率・被ダメ＋軽減の比率・KP は計算した値（dmg_share・tank_share・kp_calc）。
- **ほかのプレイヤーの節は、集計だけ**です（シートにも集計だけを書く。試合ごとの日時・相手の名前は書かない）。

#### レルを使った試合（全キュー。リメイク等も表に残す）
- 0試合（全キュー）

#### メイヘムの同じ試合の同クラスとの比べ（あなたの試合）
- メイヘムで使った試合なし

#### メイヘムで、あなた以外のレル（あなたを除く両チーム。リメイクを除いた試合。集計だけ）
- （公開するメタメモでは、相手・味方にいたときのあなたのチームの勝敗と、3人未満の体の内訳・範囲・ビルド・オーグメントは載せていない。担当メモ 7章と同じ決まり。数え方は第34・35波と同じ）
- **人数と平均**: 7人。ダメージ比率の平均 **14.7%**、被ダメ＋軽減の比率の平均 35.0%（第34・35波と同じ定義）。
- 内訳: 味方 4人・相手 3人。
- ダメージ比率の範囲: 7.9%〜25.9%（中央値 14.1%）。
- そのレルたちの K/D/A の平均: 5.0 / 9.3 / 32.4、デス/10分の平均 5.80。
- 最終ビルドに入っていた人数（7人中。多い順の上位12。消耗品・靴も数えた）: 心の鋼 7人、マーキュリー ブーツ 5人、ソーンメイル 4人、ジーク コンバージェンス 3人、ルビー クリスタル 3人、終わりなき絶望 3人、ケイニック ルーケルン 3人、ヌルマジック マント 2人、プレート スチールキャップ 1人、チェイン ベスト 1人、キンドルジェム 1人、冬の訪れ 1人
- うち、心の鋼 7人・ワーモグ アーマー 0人。
- オーグメントを選んでいた人数（7人中。多い順の上位12。勝率は出さない）: 無法者の気概 2人、魔帝 2人、終わりなき殲滅 2人、貪欲な束縛 2人、ピンボール 1人、大巨人 1人、ドーンブリンガーの誓い 1人、究極再帰 1人、ゴールドレンド 1人、ブンブン！ 1人、孤独な武人 1人、迅速に安全に 1人

#### レルに倒されたデス（deaths の killer がレル）
- 全キュー 4回、うちメイヘム 0回（processed の deaths.csv と、タイムラインのある LCU の試合）。キュー別: ランク 2回、スイフト 2回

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
| レル（`rell`） | 近接・遠隔スキル持ち | B（#56・勝率 53.93%・ピック率 3.32%。▲1） | 第34波の表に無い | 11/29 は比べられない（第34波の表に無い）。11/18（メタメモ 第3波。26.22）と比べて、コア 同じ・完成品 同じ・靴とスタート 違う | 未所持・今週の無料ローテでもない（12/13 02:28 の取得）。これまでのクライアントの記録（保存した所持一覧の版）で無料ローテだったのは 11/21 の記録。値段 2400 BE / 880 RP（wiki） | DD 0 / wiki 2（1〜3） | 0試合 / 0試合 | 7人・14.7%（被ダメ＋軽減 35.0%） |

- **レル**: レルは **B（#56・勝率 53.93%・ピック率 3.32%。▲1）**です（arammayhem。データ日 12/11）。遠隔シート 3-1 にはありません（11/24 の時点で、所持でも無料ローテでもなかった）。今の B は、3-1 の段の決め方では「**取ってよい**」にあたります。届け方は近接・遠隔スキル持ちです。メイヘム攻略シート 5章（11/18）では「今週無料」の行で、型B（硬いのに削る）でした。難易度は DD 0（DD の info の値が全部0）、wiki の Module:ChampionData では 2 です。好みに合わないの決まり（難易度 8 以上・主クラスがアサシン・味方に使う技が2つ以上）には当たりません（主クラスはタンク。味方に使える技は E（Full Tilt）の1つだけ。wiki）。

- **レル**: 近接なので、第34波の表（遠隔だけ）にありません。0章の「あなたの物差し」は、ダメージ比率と同クラス差だけで書きます。

### 取得できなかった項目（第45波・レル）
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
