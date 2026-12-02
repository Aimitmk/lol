# メタメモ（スウェインのメイヘム用シート。第35波）

作成日: 2026-12-02

| 項目 | 内容 |
|---|---|
| 目的 | 12/2 の依頼「ブランドとスレッシュとオレリアン・ソルとジリアンとソナとビクターとルシアンとグレイブスとコーキとドレイヴンとヴェインとジンとカイ＝サとスウェインとのmd fileが欲しい」への調査です。12/2 のあなたの回答で、14体ともメイヘム用の1枚だけを作りました（読み手はあなた）。このファイルはスウェインの分です |
| シート | [スウェイン（メイヘム用）](../mayhem/cheatsheet_swain_mayhem_26.23.md) |
| 同じ波のほかの体 | [目次](../common/cheatsheet_champions_26.23.md)の「メイヘム用だけ」の表と「12/2 追記（第35波）」 |
| 取得 | 12/2 14:53 に arammayhem のティアリストを取り直し、データ日が第34波の取得（13:03）と同じ 11/29 であることを確かめた。そのため、ビルドのページは第34波の保存（12/2 13:10〜13:53）を使い回した。14:54〜14:57 に wiki（チャンプのページ・変更履歴・Strategy）、15時台に arammayhem のオーグメントのページ（説明文の無かった40個）。メイヘムの調整の元データ（ARAM: Mayhem・Module:ChampionData・Module:MapChanges）は、第34波の保存（12/2 13:12）を使い回した |
| あなたの試合 | processed（12/2 12:08 の build_dataset。468試合）。fetch_lcu は回していない（12/2 14:5x、LoL クライアントが起動していなかった） |
| 送ったもの | 外部サイトに送ったのは、チャンピオン名・パッチ・オーグメント名だけです（Riot ID などは送っていない） |
| 取らなかったもの | op.gg と lolalytics（メイヘム用だけのため。カーサス・サイオンのメイヘム用と同じ） |

---

## 取り方（第35波）
- 保存: 第23波の `fetch23.py`（1ページごとに 2.5秒以上あける。保存済みは飛ばす）。下の表は、このチャンプに関わる行だけ（第34波の保存も含む）。

| 日時 | URL | 結果（HTTP・バイト） |
|---|---|---|
| 2026-12-02 13:03:59 | https://arammayhem.com/tier-list/ | 200 255,514 |
| 2026-12-02 13:12:20 | https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem?action=raw | 200 68,323 |
| 2026-12-02 13:12:23 | https://wiki.leagueoflegends.com/en-us/Module:ChampionData/data?action=raw | 200 392,299 |
| 2026-12-02 13:12:26 | https://wiki.leagueoflegends.com/en-us/Module:MapChanges/data/aram?action=raw | 200 18,232 |
| 2026-12-02 13:53:00 | https://arammayhem.com/build/swain/ | 200 520,704 |
| 2026-12-02 14:53:40 | https://arammayhem.com/tier-list/ | 200 255,514 |
| 2026-12-02 14:56:05 | https://wiki.leagueoflegends.com/en-us/Swain | 200 823,929 |
| 2026-12-02 14:56:08 | https://wiki.leagueoflegends.com/en-us/Swain/Patch_history | 200 558,542 |
| 2026-12-02 14:56:11 | https://wiki.leagueoflegends.com/en-us/Swain/Strategy | 200 140,505 |
| 2026-12-02 15:05:25 | https://arammayhem.com/augments/phenomenal-evil/ | 200 135,533 |
| 2026-12-02 15:05:30 | https://arammayhem.com/augments/ravenous-bind/ | 200 104,219 |
| 2026-12-02 15:07:01 | https://arammayhem.com/augments/circle-of-death/ | 200 140,973 |
| 2026-12-02 15:07:04 | https://arammayhem.com/augments/slime-time/ | 200 94,097 |

- 読み取り（第33・34波のスクリプトを、このセッションの作業フォルダに写して使った）
  - arammayhem のビルド: `aram_only.py`（中身は `sites_parse.aram()`）。オーグメント・コンボ欄・スキル・スタート・靴・コア・完成品。
  - arammayhem のオーグメントの説明文: `aug_w35.py`（新しく書いた。「← Back to Augments 名前 レア度 説明 Last updated」の並び）。
  - wiki: `wiki_text.py` で本文をテキストにし、1体に1つのエージェントが読んだ（指示書 `wiki_brief_w35.md`。WebFetch は使っていない）。
  - メイヘムの調整: `mayhem_overrides.py`（ARAM: Mayhem のページの List of mode overrides と、Module:ChampionData の aram の値）。
  - Data Dragon: 第24波の DD のまとめ（16.23.1。`digest\dd\Swain.md`・`_items.md`）。
  - あなたの試合: `user_w35.py`（user_w30.py を14体に広げた）。ほかのプレイヤーは、リメイクを除いたあなたのメイヘムの試合で数えた（第34波と同じ定義）。processed だけで第34波のシートの値（ほかのプレイヤーの人数・平均、スレッシュ・スウェインのあなたの値）が出ることを、自己テストで確かめた（`digest\user\_selftest.md`）。

## 結果（第35波）

### arammayhem: ティアリスト（データ日の確かめ）
- 12/2 14:53 の取り直し: 「Updated for Patch 26.23 · Data updated: 2026-11-29」。第34波の取得（13:03）の見出しも「Updated for Patch 26.23 · Data updated: 2026-11-29」で、同じでした。
- スウェイン（Swain）: Tier A（順位の動きの表示なし）・勝率 49.33%・クラス Mage（ティアリストのページ）

### arammayhem: スウェイン（26.23・データ日 2026-11-29。スクリプトで取得）
- **見出し**: A・#47（Rank Δ 変化なし（表示なし））・勝率 49.33%・ピック率 9.39%
- **オーグメント**（ページ上の評価・順位 / 全体の評価・順位 / 出現率）
  - プリズム: 死者の集い A#15 / A+#43 / 12.52%、大巨人 S-#5 / S#13 / 10.77%、獄炎路 A+#12 / A+#31 / 7.87%、巨人の誓い A-#24 / B+#90 / 7.14%、狂気の化学者 S-#6 / S-#15 / 3.59%、無限再帰 S+#1 / S#5 / 3.49%
  - ゴールド: タンクエンジン S#5 / S#6 / 18.69%、クエスト: 覚悟を決めろ S-#11 / S-#17 / 10.95%、貪欲な束縛 A#24 / A-#65 / 9.75%、聖体 A#19 / A#48 / 6.83%、変質: プリズム S#3 / S+#3 / 6.53%、偉大なる悪 A+#14 / S-#28 / 5.95%
  - シルバー: リッチブレイン A+#13 / A#46 / 7.62%、ヘビーヒッター S#2 / S-#21 / 5.21%、叩きまくれ A-#21 / A#63 / 3.83%、スライムタイム S-#8 / A+#34 / 3.62%、脱出プラン S+#1 / S-#19 / 3.62%、猛火 アップグレード S-#7 / A+#33 / 3.39%
- **コンボ欄**（2件。説明は英語の原文）: Slap Around（S・Strong）「E root stacks one layer, then the pull stacks another.」、Cruelty（A・Strong）「Same idea — triggers Cruelty twice.」
- **スキル**（最大にする順。ピック率 / 勝率）: Q＞E＞W 38.59% / 47.69%、Q＞W＞E 27.19% / 47.63%、E＞Q＞W 12.50% / 47.34%
- **スタート**（ピック率 / 勝率）: ロスト チャプター 3.02% / 50.17%、ジャイアント ベルト → 女神の涙 3.44% / 49.22%、詰め替えポーション → ロスト チャプター 1.31% / 49.59%、増魔の書 → ガーディアン オーブ 0.59% / 53.22%、ジャイアント ベルト → ルビー クリスタル 34.02% / 48.55%
- **靴**: マーキュリー ブーツ 28.72% / 47.48%、スイフトネス ブーツ 0.60% / 51.15%、アイオニア ブーツ 0.57% / 51.69%
- **コア上位5**: 心の鋼 → 終わりなき絶望 → スピリット ビサージュ（8.80% / 47.99%）、心の鋼 → スピリット ビサージュ → 終わりなき絶望（3.35% / 48.09%）、心の鋼 → ロッド オブ エイジス → リフトメーカー（3.17% / 47.65%）、心の鋼 → ワーモグ アーマー → 終わりなき絶望（3.12% / 47.82%）、心の鋼 → 終わりなき絶望 → ワーモグ アーマー（2.96% / 49.94%）
- **完成品の上位5**: 心の鋼（74.95% / 49.10%）、スピリット ビサージュ（50.04% / 46.87%）、終わりなき絶望（44.13% / 48.41%）、リフトメーカー（40.20% / 49.51%）、リーライ クリスタル セプター（35.45% / 47.77%）
- **ページの履歴**（Stats history のスナップショット。日付はスナップショットの日。48件のうち 11/10 以降）

| スナップショット | パッチ | Tier・順位 | 勝率 | ピック率 |
|---|---|---|---|---|
| 2026-11-10 | 26.22 | A・#35 | 49.94% | 8.41% |
| 2026-11-12 | 26.22 | A・#36 | 49.94% | 8.40% |
| 2026-11-13 | 26.22 | A・#35 | 49.95% | 8.38% |
| 2026-11-14 | 26.22 | A・#35 | 49.94% | 8.37% |
| 2026-11-15 | 26.22 | A・#35 | 49.93% | 8.34% |
| 2026-11-16 | 26.22 | A・#34 | 49.94% | 8.32% |
| 2026-11-17 | 26.22 | A・#36 | 49.92% | 8.32% |
| 2026-11-18 | 26.22 | A・#36 | 49.90% | 8.32% |
| 2026-11-19 | 26.22 | A・#36 | 49.89% | 8.32% |
| 2026-11-20 | 26.22 | A・#43 | 49.63% | 8.39% |
| 2026-11-21 | 26.23 | A・#48 | 49.26% | 9.17% |
| 2026-11-23 | 26.23 | B・#54 | 49.20% | 9.27% |
| 2026-11-24 | 26.23 | B・#55 | 49.15% | 9.34% |
| 2026-11-25 | 26.23 | B・#55 | 49.18% | 9.36% |
| 2026-11-27 | 26.23 | A・#49 | 49.27% | 9.38% |
| 2026-11-28 | 26.23 | A・#49 | 49.28% | 9.39% |
| 2026-11-29 | 26.23 | A・#47 | 49.31% | 9.39% |
| 2026-11-30 | 26.23 | A・#47 | 49.33% | 9.39% |
- スナップショットの日付は、データ日の翌日とみられます（第30波と同じ見方。推測）。

### arammayhem: オーグメントの効果（スウェインのページに出た18個）
- 出どころ: 第35波（今回取った説明文）、第34波（オーグメントの8ページ。12/2 13時台）、第30波（12ページ。11/30）、第3波（[メタメモ](meta_notes_26.23.md)の「### オーグメントの効果（arammayhem の説明文）」。全体の Tier・順位は 11/19 時点）。どれも英語の説明文のまま（第3波の表は、その表の書き方のまま）。
- オーグメントの勝率は載せない（Riot の開発者ポリシー）。

| レア度 | 日本語名 | 英語名 | ページ上の評価・順位 / 全体の評価・順位 / 出現率 | 説明文（出どころ） |
|---|---|---|---|---|
| プリズム | 死者の集い | Circle of Death | A#15 / A+#43 / 12.52% | Healing and health regeneration you do causes you to deal 70% of that value in magic damage to the nearest enemy champion within 1000 units.（第35波。サイトの全体 A+ #67・ピック率 9.32%・更新 Nov 30, 2026） |
| プリズム | 大巨人 | Goliath | S-#5 / S#13 / 10.77% | 第3波の表（下） |
| プリズム | 獄炎路 | Infernal Conduit | A+#12 / A+#31 / 7.87% | 第3波の表（下） |
| プリズム | 巨人の誓い | Titan's Resolve | A-#24 / B+#90 / 7.14% | 第3波の表（下） |
| プリズム | 狂気の化学者 | Mad Scientist | S-#6 / S-#15 / 3.59% | 第3波の表（下） |
| プリズム | 無限再帰 | Infinite Recursion | S+#1 / S#5 / 3.49% | 第3波の表（下） |
| ゴールド | タンクエンジン | Tank Engine | S#5 / S#6 / 18.69% | 第3波の表（下） |
| ゴールド | クエスト: 覚悟を決めろ | Quest: Steel Your Heart | S-#11 / S-#17 / 10.95% | 第3波の表（下） |
| ゴールド | 貪欲な束縛 | Ravenous Bind | A#24 / A-#65 / 9.75% | Immobilizing or Grounding enemy champions with your chosen ability deals extra damage and heals you. Changed in patch 26.22 The base healing increases from 50–200 to 75–300, based on champion level. The bonus-health scaling increases from 10% to 12%. Official 26.22 notes（第35波。サイトの全体 A #99・ピック率 16.60%・更新 Nov 30, 2026） |
| ゴールド | 聖体 | Celestial Body | A#19 / A#48 / 6.83% | 第3波の表（下） |
| ゴールド | 変質: プリズム | Transmute: Prismatic | S#3 / S+#3 / 6.53% | 第3波の表（下） |
| ゴールド | 偉大なる悪 | Phenomenal Evil | A+#14 / S-#28 / 5.95% | Gain Phenomenal Evil Power. Phenomenal Evil Power: Generate a permanent stack of Phenomenal Evil each time you damage an enemy champion with ability damage. This effect cannot trigger more than once every second globally and once every 3 seconds from the same cast instance. For each stack, gain 1 ability power. If this is your second augment, start with 40 Phenomenal Evil stacks, granting you 40 ability power.（第35波。サイトの全体 S- #39・ピック率 26.63%・更新 Nov 30, 2026） |
| シルバー | リッチブレイン | Lich Brain | A+#13 / A#46 / 7.62% | 第3波の表（下） |
| シルバー | ヘビーヒッター | Heavy Hitter | S#2 / S-#21 / 5.21% | 第3波の表（下） |
| シルバー | 叩きまくれ | Slap Around | A-#21 / A#63 / 3.83% | 第3波の表（下） |
| シルバー | スライムタイム | Slime Time | S-#8 / A+#34 / 3.62% | Every few seconds, Autocast a burst of slime from your body, dealing magic damage to nearby enemies. If you hit a champion, secrete a blob that heals you when walked over.（第35波。サイトの全体 A+ #49・ピック率 10.35%・更新 Nov 30, 2026） |
| シルバー | 脱出プラン | Escape Plan | S+#1 / S-#19 / 3.62% | 第3波の表（下） |
| シルバー | 猛火 アップグレード | Upgrade Immolate | S-#7 / A+#33 / 3.39% | 第3波の表（下） |

**第3波の表から写した行**（行をそのまま。全体の Tier・順位は 11/19 時点）

| 日本語名 | 英語名 | レア度 | 全体 Tier・順位 | 効果（原文） | 変更 |
|---|---|---|---|---|---|
| 大巨人 | Goliath | プリズム | S #17 | Grants 35% bonus health, 15% adaptive force, and 50% increased size. |  |
| 獄炎路 | Infernal Conduit | プリズム | A+ #43 | Your Abilities apply an infinitely stacking Burn, dealing 2 to 20 (+ 2.8% bonus AD) (+ 1.2% AP) magic damage per second for 3 seconds. All your Burn effects lower your basic Ability Cooldowns by 0.08 seconds when they damage enemy champions. |  |
| 巨人の誓い | Titan's Resolve | プリズム | B+ #136 | Gain stacks when taking or dealing damage. For every the required number of stacks, gain Adaptive Force, Armor, Magic Resist, Size, and Tenacity. Changed in patch 26.22 The Juggernauting stacks needed for each gain of Adaptive Force, Armor, Magic Resist, Size and Tenacity drop from 10 to 7. | 26.22 強化 |
| 狂気の化学者 | Mad Scientist | プリズム | S #18 | Upon acquiring this augment and each time you respawn, gain either 30% adaptive force, 20% bonus health, and 40% increased size or 70 ability haste, 40% bonus movement speed, and 40% reduced size. |  |
| 無限再帰 | Infinite Recursion | プリズム | S #7 | Gain 60 ability haste, increased by 3 each time you score a champion takedown. |  |
| タンクエンジン | Tank Engine | ゴールド | S #12 | Scoring a champion takedown generates a stack, stacking infinitely. For each stack, increase your maximum health and size by 5%. Lose 65% of stacks on death. |  |
| 覚悟を決めろ | Quest: Steel Your Heart | ゴールド | S- #23 | Quest: Obtain Heartsteel and accumulate over 300 bonus health from Colossal Consumption. Reward: Upon completing your Quest, increase the bonus health gained from Heartsteel Colossal Consumption by 200%. |  |
| 聖体 | Celestial Body | ゴールド | A+ #65 | Gain 1250 bonus health, but reduce your damage output by 10%. |  |
| 変質: プリズム | Transmute: Prismatic | ゴールド | S+ #3 | Gain one random Prismatic augment, excluding the other two offerings in your current assortment. |  |
| リッチブレイン | Lich Brain | シルバー | A+ #60 | Gain Ability Power based on your Bonus Health. |  |
| ヘビーヒッター | Heavy Hitter | シルバー | S- #24 | Basic attacks deal bonus physical damage equal to 3.5% of your maximum health. |  |
| 叩きまくれ | Slap Around | シルバー | A- #102 | Immobilizing or grounding an enemy champion grants you 10 adaptive force, stacking infinitely (5 second cooldown per cast instance). Lose 50% of stacks on death. |  |
| 脱出プラン | Escape Plan | シルバー | S #20 | Upon dropping below 35% of your maximum health, gain a shield for 65% of your maximum health, 150% bonus movement speed, and reduced size (75 second cooldown). These effects all decay over 5.5 seconds. |  |
| 猛火 アップグレード | Upgrade Immolate | シルバー | S- #42 | Hollow Radiance and Sunfire Aegis grant 12 gold for each target affected by their Immolate. Also gain 250 gold. |  |

**同じ節の「wiki で補った数値」から写したもの**

| オーグメント | wiki の値 | arammayhem の説明文との違い |
|---|---|---|
| リッチブレイン | 魔力 30（＋増加体力の4%） | 説明文は数値なし |
| 巨人の誓い | 7スタックごとに、攻撃力15〜45か魔力25〜75、物理・魔法防御5〜10、サイズ10%、行動妨害耐性8%（上限は記載なし） | 説明文は数値なし |
| 聖体 | 体力 +1500、与ダメージ −10%（V26.05 で 1250 から増加） | **説明文は +1250**。食い違い |
| 猛火 アップグレード | 対象1体につき 12G（V26.05 で 10 から増加）＋250G | 同じ |
| 脱出プラン | V26.05 から、死亡してもクールダウンが戻らない | 説明文に記載なし |

### arammayhem: コンボ欄
- Slap Around（S・Strong）: 「E root stacks one layer, then the pull stacks another.」
- Cruelty（A・Strong）: 「Same idea — triggers Cruelty twice.」
- コンボ欄にだけ出るオーグメント（冷酷な一撃。このチャンプのページの表に無いので、ページ上の評価と出現率は無い）の効果: 第3波の表の行: | 冷酷な一撃 | Cruelty | プリズム | B+ #144 | Immobilizing or grounding an enemy champion summons a comet above them that lands at their current location after 1 second, dealing 50 to 150 (+ 40% AP) (+ 4% of your maximum health) magic damage to enemies within the area (6 second cooldown per target per cast instance). |  |

### メイヘムの調整（wiki。第34波の保存（12/2 13:12）を使い回した）
- 出典: [ARAM: Mayhem](https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem) の「List of mode overrides」と、Module:ChampionData の aram の値（`mayhem_overrides.py`）。
- メイヘムの調整＝ARAM の調整に、メイヘムの上乗せを重ねたもの。メイヘムの表の「changed to X from Y」の Y は ARAM の値（X がメイヘムでの値）。

| チャンプ | ARAM の調整（Module の aram） | メイヘムの表（原文） | wiki の Last changed（Module） |
|---|---|---|---|
| スウェイン（Swain） | 与えるダメージ −5%、受けるダメージ +15%、回復量 −20% | 全般: Special modifiers * Damage dealt changed to 0% from -5%. * Damage received changed to 0% from +15%. * Healing done changed to 0% from -20%.<br>スキル: I（Swain） * Heal health ratio changed to [3 to 6|key=%|color=health]. | V26.20 |
- wiki のページの編集者の注記（原文）: 「In the table below, assume the fork date of the in-game table to be 25.17, per the latest observations」。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとみられ、今の ARAM の値と同じとは限りません（第30波と同じ）。
- 同じページの「Health relic」の行（原文の要約）: 範囲の回復は、減った体力の22%（通常は16%）。マナの回復も、減ったマナの22%（通常は16%）（第30波と同じ）。

### wiki: ARAM の調整の元のデータ（Module:MapChanges/data/aram。第34波の保存）
- Swain の行は見つからず（このモジュールに、このチャンプのスキルごとの ARAM の調整の行が無い）。

### Data Dragon 16.23.1: スキル説明とヒント（第24波の DD のまとめ）

#### スウェイン（Swain・id Swain・key 50）

- 称号: ノクサス帝国元帥 / タグ: Mage, Support / 難易度: 8 / リソース: マナ
- P 恐襲の魔鴉（Ravenous Flock）: 鴉たちが「魂のかけら」を回収し、スウェインの体力を回復して、最大体力を恒久的に上昇させる。
- Q 死の手（Death's Hand）: CD 7/6/5/4/3 / 射程 750 / コスト 40/45/50/55/60 / この世ならざる力の稲妻を複数放ち、敵を貫通する。当たった稲妻の数に応じて与えるダメージが増加する。
- W 帝国の眼（Vision of Empire）: CD 20/19/18/17/16 / 射程 5500/6000/6500/7000/7500 / コスト 60/65/70/75/80 / 指定地点に悪魔の眼を開いて視界を得て、敵ユニットにダメージとスロウ効果を与える。その後の爆発が当たった敵チャンピオンは可視状態になり、「魂のかけら」を獲得する。
- E 束縛の爪（Nevermove）: CD 12/11.5/11/10.5/10 / 射程 850 / コスト 50/55/60/65/70 / 悪魔のエネルギー波を前方に発射する。その後エネルギー波を呼び戻し、命中した敵にスネア効果を与える。スネア効果を与えたすべてのチャンピオンは、任意で引き寄せることができる。「魔帝戴冠」を発動中は、このスキルのクールダウンが短縮される。
- R 魔帝戴冠（Demonic Ascension）: CD 120 / 射程 650 / コスト 100 / 悪魔に変身して周囲の敵チャンピオン、ミニオン、また中立モンスターから体力を吸収する。その後、「悪魔の紅炎」が発動可能になり、周囲の敵ユニットに魂の炎の爆発を浴びせて、スロウ効果を与える。この形態は敵チャンピオンから体力を吸収している間は無限に持続する。
- allytips（味方向け）:
  - 「束縛の爪」でうまく敵をスネア状態にできない場合は意表を突いた爆発で攻撃できるように、敵がミニオンの近くにいたら狙ってみよう。
  - レーン戦では「死の手」の貫通効果を利用して安全な場所から敵にダメージを与えよう。
  - 「帝国の眼」は単独で当てるのが難しいので、敵が小競り合いして気をそらしているときや、行動妨害状態のときに狙うと当てやすくなるだろう。
  - 「魔帝戴冠」使用中のスウェインは倒されにくいが、敵に逃げられやすい。スロウ効果を与えられるアイテムビルドにして、相手が移動速度を高めても距離を詰められるようにしておこう。
- enemytips（敵向け）:
  - 移動不能状態になるとスウェインの固有スキルが猛威を振るうので、移動不能効果を持つ敵が近くにいるときは十分に注意しよう。
  - スウェインのスキルに対抗するには移動速度を上げるのが効果的だ。「死の手」は距離を取ればダメージが下がり、「帝国の眼」は爆発までに時間があり、「束縛の爪」も戻ってくるときでなければ大ダメージは与えられない。
  - 「重傷」効果を持つアイテムを購入すれば「魔帝戴冠」使用中のスウェインでも倒しやすくなる。

### Data Dragon 16.23.1: アイテムの説明（スウェインの表と、あなたの最終ビルド、ほかのプレイヤーの最終ビルドに出たもの。SR の行）
- 出典: 第24波の DD のまとめ（`_items.md`。HTML を除いた説明）。値が空になっている所は、DD の説明文に数値が入っていないものです。

- **心の鋼**（Heartsteel・3084・3000G）: 体力900 基本体力自動回復100% 巨人の食欲 対象ごとに(0秒) 数秒間、敵チャンピオンの近くにいると、その対象に行う次の通常攻撃が70 + 最大体力の6%の追加物理ダメージを与え、自身は最大体力がそのダメージの10%増加する。 ゴライアス 最大体力1000ごとに、サイズが3%増加する(最大30%)。
- **終わりなき絶望**（Unending Despair・2502・2800G）: 体力400 物理防御 50 スキルヘイスト15 苦辛 チャンピオンとの戦闘中は、4秒ごとに周囲の敵チャンピオンに魔法ダメージを与え、与えたダメージの250%にあたる体力を回復する。
- **スピリット ビサージュ**（Spirit Visage・3065・2700G）: 体力400 魔法防御50 スキルヘイスト10 基本体力自動回復100% 無限の胆力 自身が受けるすべての回復効果とシールド耐久値が25%増加する。
- **ロッド オブ エイジス**（Rod of Ages・6657・2600G）: 魔力45 体力350 マナ500 時空の超越者 このアイテムの付与ステータスは、60秒ごとに体力が10、マナが30、魔力が3ずつ増加する。この効果は10回までスタックする。最大スタックになると、チャンピオンレベルが1増加する。 久遠 チャンピオンからダメージを受けると、ダメージの10%をマナとして回復する。 スキルを発動すると消費したマナの25%分の体力を回復する。
- **リフトメーカー**（Riftmaker・4633・3100G）: 魔力70 体力350 スキルヘイスト15 ヴォイドの邪念 敵チャンピオンとの戦闘中、自身の与えるダメージが毎秒2%増加する(最大8%)。効果が最大になっている間はオムニヴァンプが増加する。 ヴォイドの浸食 増加体力の2%にあたる魔力を獲得する。
- **ワーモグ アーマー**（Warmog's Armor・3083・3100G）: 体力1000 基本体力自動回復100% ワーモグの心臓 自身の増加体力が2000以上で、8秒間ダメージを受けずにいると、毎秒0の体力を回復する。 ワーモグの活力 自身のアイテム体力の12%にあたる追加体力を獲得する(0)。
- **リーライ クリスタル セプター**（Rylai's Crystal Scepter・3116・2600G）: 魔力65 体力400 ライムフロスト 攻撃スキルが、敵に1秒間30%のスロウ効果を与える。
- **マーキュリー ブーツ**（Mercury's Treads・3111・1250G）: 魔法防御20 移動速度45 行動妨害耐性30%
- **スイフトネス ブーツ**（Boots of Swiftness・3009・1000G）: 移動速度55 俊足 スロウ効果が25%低下する。
- **アイオニア ブーツ**（Ionian Boots of Lucidity・3158・900G）: スキルヘイスト10 移動速度45 アイオニアン・インサイト 10のサモナースペルヘイストを獲得する。
- **ロスト チャプター**（Lost Chapter・3802・1200G）: 魔力40 マナ300 スキルヘイスト10 啓発 レベルアップすると最大マナの20%を3秒かけて回復する。
- **ジャイアント ベルト**（Giant's Belt・1011・900G）: 体力350
- **女神の涙**（Tear of the Goddess・3070・400G）: マナ240 マナフロー (8秒、最大4チャージ) スキルが命中すると最大マナが3(相手がチャンピオンの場合は2倍)増加する。最大360。 手助け 通常攻撃がミニオンに5の物理ダメージを追加で与える。
- **詰め替えポーション**（Refillable Potion・2031・150G）: 発動効果(チャージ2回) 体力を12秒間かけて100回復する。 ショップを訪れるとチャージが補充される。
- **増魔の書**（Amplifying Tome・1052・400G）: 魔力20
- **ガーディアン オーブ**（Guardian's Orb・3112・950G）: 魔力50 体力150 治癒: 5秒ごとに、マナを10回復する。マナを獲得できない場合は、代わりに体力を15回復する。
- **ルビー クリスタル**（Ruby Crystal・1028・400G）: 体力150
- **ライアンドリーの仮面**（Liandry's Torment・6653・3000G）: 魔力60 体力300 苦悶 ダメージスキルが敵を燃やし、3秒間、最大体力の2%の魔法ダメージを毎秒与える。 重苦 敵チャンピオンと戦闘状態の間、与えるダメージが毎秒2%(最大6%)増加する。
- **マリグナンス**（Malignance・3118・2700G）: 魔力90 マナ600 スキルヘイスト15 嘲り 20のアルティメットスキルヘイストを獲得する。 憎悪の霧 アルティメットスキルでチャンピオンにダメージを与えると、対象の足元の地面が燃え上がり、3秒間、毎秒の魔法ダメージを与えて、対象の魔法防御を低下させる。
- **ソーサラー シューズ**（Sorcerer's Shoes・3020・1100G）: 魔法防御貫通12 移動速度45
- **ブラスティング ワンド**（Blasting Wand・1026・850G）: 魔力45

**材料（Data Dragon 16.23.1 の item.json の `from`。コアに出た完成品）**

- 心の鋼（3,000G） ＝ ジャイアント ベルト ＋ クリスタル ブレーサー ＋ ジャイアント ベルト
- 終わりなき絶望（2,800G） ＝ チェイン ベスト ＋ キンドルジェム ＋ ルビー クリスタル
- スピリット ビサージュ（2,700G） ＝ スペクター カウル ＋ キンドルジェム
- ロッド オブ エイジス（2,600G） ＝ ブラスティング ワンド ＋ 久遠のカタリスト
- リフトメーカー（3,100G） ＝ 悲愴な仮面 ＋ フィンディッシュの古書
- ワーモグ アーマー（3,100G） ＝ ジャイアント ベルト ＋ ジャイアント ベルト ＋ クリスタル ブレーサー

### wiki: スウェイン（エージェントの読み取り。`research\swain_wiki.md` をそのまま入れた）
#### wiki: スウェインのスキル（情報欄の「Last changed」は V26.20）
- **パッシブ**（Ravenous Flock・恐襲の魔鴉）:
  - 欄の値: EFFECT RADIUS「1100 • 250」（250 には視界のアイコン）、SPEED 1200 です（1か所だけ）。
  - 欄の値の意味: 1100 と 1200 が何の値かは、書かれていません。カラスが魂のかけらを集める範囲と、カラスの速さだと考えられます（推測）。
  - かけらの残り時間: 敵チャンピオンが死ぬと、魂のかけらが 16秒残ります（原文「Enemy champions that die will leave behind a Soul Fragment for 16 seconds.」）。16秒は1か所だけです（短い説明文は「for some time」）。
  - 拾えるまで: 落ちたかけらは、1秒たってから拾えます（注記「Dropped Soul Fragments can be collected after a 1-second delay.」。1か所だけ）。
  - 集め方は3つです（原文「Swain's ravens will collect nearby dropped Soul Fragments, as well as rip the Soul Fragments out of champions hit by Vision of Empire or Nevermove's recast.」）。
    - 近くに落ちたかけらを、カラスが集めます。
    - 帝国の眼（W）が当たった敵チャンピオンから、1つ抜き取ります。
    - 束縛の爪（E）の再発動で引き寄せた敵チャンピオンから、1人1つずつ抜き取ります。スネアだけでは取れません（E の原文「pulls the rooted champions over 290 units and collects a Soul Fragment from each of them」）。
  - W を敵チャンピオンに当てると、近くに落ちているかけらも集めます（W の注記「Hitting an enemy champion with Vision of Empire collects nearby Soul Fragments.」）。
  - カラスは、かけらを持ってスウェインへ飛びます。飛ぶ間、周りの視界を出します（原文「while also granting sight of its surroundings during the travel.」）。
  - カラスが敵に見えるのは、敵がスウェインの視界を持っているときだけです（注記）。
  - 最大体力: かけら1つにつき、増加体力が 15 増えます。ずっと残ります（原文「For each stack, Swain gains 15 bonus health permanently.」）。照合: V25.S1.3「Bonus health per Soul Fragment increased to 15 from 12.」と一致します。
  - 上限: 書かれていません。Trivia に「In Swain's case, Ravenous Flock infinitely stacks his health.」とあります。
  - 回復: かけらを受け取るたびに、最大体力の 6% を回復します（原文「Upon claiming a fragment, he will heal for 6% of his maximum health.」）。照合: V25.24「Heal increased to 6% maximum health at all levels from 3% – 6% (based on level).」と一致します。
  - **メイヘムでの回復**（wiki の ARAM: Mayhem の表。`digest\mayhem_overrides.md`）: 原文「I（Swain） * Heal health ratio changed to [3 to 6|key=%|color=health].」です。
    - メイヘムでは 3〜6% になります。チャンプのページの値は一律 6% で、ARAM differences の記載はありません（ARAM には、別に回復 −20% の補正があります）。
    - 何に応じて 3〜6% になるかは、表の文字列に書かれていません。V25.24 より前の SR の値「3% – 6% (based on level)」と同じ形なので、レベルに応じて増えると考えられます（推測）。
    - チャンプのページには、この変更の記載がありません（「Mayhem」の語は0件）。
  - 説明文は2通りあります（短い文と詳しい文）。数値は詳しい文から写しました。短い文の「Swain gains bonus health」には、数字がありません（HTML でも空欄）。
  - 分類: 対象は Self と Enemies です。飛び道具を防ぐ効果には防がれません（「Projectile Not Blocked」）。
- **Q**（Death's Hand・死の手）:
  - 欄の値: コスト 40/45/50/55/60 マナ。CD 7/6/5/4/3 秒。詠唱 0.25 秒。EFFECT RADIUS 725。ANGLE 32°。
  - 照合（CD）: 欄、パッチ履歴ページの吹き出し（「COOLDOWN: 7 / 6 / 5 / 4 / 3」）、V12.8「Cooldown reduced to 7 / 6 / 5 / 4 / 3 seconds」、DD で一致します。
  - 照合（コスト）: 欄、V14.21「Mana cost reduced to 40 / 45 / 50 / 55 / 60」、DD で一致します。
  - 射程: 欄の 725 は、V9.15「Target range increased to 725 from 625.」と一致します。DD の射程は 750 で、違います（下の「DD との違い」）。
  - 角度 32°: 欄の1か所だけです。V10.15「Angle between bolts reduced to 8 from 10.」から、5本の間の4つ × 8° = 32° で一致します（計算）。
  - 撃ち方: 指定方向の扇形に、5本の稲妻を 0.264秒かけて撃ちます（原文「Swain unleashes five bolts of eldritch power over 0.264 seconds in a cone in the target direction」）。パッチ履歴ページの吹き出しにも同じ文があります。
  - ダメージ（1本目）: 60/90/120/150/180（+魔力の 45%）の魔法ダメージです。照合: V14.22「Base damage increased to 60 / 90 / 120 / 150 / 180」、V14.21「AP ratio increased to 45% AP from 40% AP.」と一致します。
  - 2本目から: 同じ敵に当たる稲妻は、1本ごとに 15/22.5/30/37.5/45（+魔力の 11.25%）を足します。基本の 25% です（原文「Subsequent bolts against an enemy deal 25% bonus damage.」）。照合: V14.22「Bonus base damage per bolt increased to 15 / 22.5 / 30 / 37.5 / 45」、V14.21「Bonus AP ratio per bolt increased to 11.25% AP」と一致します。
  - 最大（5本すべて）: 120/180/240/300/360（+魔力の 90%）です。照合: V14.22「Maximum base damage increased to 120 / 180 / 240 / 300 / 360」、V14.21「Maximum AP ratio increased to 90% AP」と一致します。60 + 15×4 = 120、45% + 11.25%×4 = 90% でも一致します（計算）。
  - 合計の分け方: 当たった本数で合計が決まり、その合計を本数で等分します（注記「The total damage to a single target will be split evenly among each bolt that hits, meaning that hitting with more bolts will deal less damage per hit (but more overall damage).」）。
  - 貫通: 今の説明文には「pierce」の語がありません。V10.15「New Effect: Bolts can now pierce through champions.」と DD（「敵を貫通する」）にあります。
  - 仕様: 近くに敵チャンピオンがいると、詠唱中にスウェインの位置が見えます（「Swain reveals himself during the cast if there is an enemy champion nearby.」）。
  - 仕様: 詠唱中にスウェインが死んでも、撃たれてダメージが出ます。撃つ位置は、詠唱の終わりの位置です。
  - 防がれ方: スペルシールドは、すべての稲妻を防ぎます（「Spell shield will block all bolts.」）。飛び道具を防ぐ効果には、防がれません（「Projectile Not Blocked」）。
  - 分類: Area damage（範囲ダメージ）、魔法です。
- **W**（Vision of Empire・帝国の眼）:
  - 欄の値: コスト 60/65/70/75/80 マナ。CD 20/19/18/17/16 秒。詠唱 0.25 秒。TARGET RANGE 5500/6000/6500/7000/7500。EFFECT RADIUS 325（中心から測る）。
  - 照合（CD）: 欄、吹き出し2か所、V26.20「Cooldown reduced to 20 / 19 / 18 / 17 / 16 seconds from 22 / 21 / 20 / 19 / 18.」、DD で一致します。
  - 照合（射程）: 欄、V10.15「Range increased to 5500 / 6000 / 6500 / 7000 / 7500 units from 3500 at all ranks.」、Trivia「at 7500 units」、DD で一致します。
  - 照合（範囲とコスト）: 範囲 325 は、欄と V8.5「Effect radius increased to 325 from 265.」で一致します。コストは、欄、V12.8「Mana cost reduced to 60 / 65 / 70 / 75 / 80」、DD で一致します。
  - 射程の長さ: 通常スキルで、いちばん長い射程です（Trivia「Swain's Vision of Empire is the longest ranged basic ability in League of Legends, at 7500 units.」）。
  - 射程の外を指定すると、射程に入るまで歩いてから使います（「Walk in range of the target location to cast」）。
  - 遅れ: 指定地点に眼を出し、1.5秒後に爆発します（原文「grants sight of the area for 2 seconds and explodes after 1.5 seconds」）。
    - 1.5秒は1か所だけです。V8.3（作り直し）の文は「reveals it for 2 seconds before exploding」で、今と違います。遅れを変えた項目は見つかりませんでした。
  - 視界: その場所の視界を 2秒出します（V8.3 の文の 2秒とも一致）。
  - ダメージ: 70/115/160/205/250（+魔力の 60%）の魔法ダメージです。照合: V26.20「Base damage increased to 70 / 115 / 160 / 205 / 250 from 70 / 105 / 140 / 175 / 210.」、V14.21「AP ratio increased to 60% AP from 55% AP.」と一致します。
  - ミニオンへのダメージ: 半分の 35/57.5/80/102.5/125（+魔力の 30%）です（原文「halved against minions」）。ちょうど半分で一致します（計算）。
  - スロウ: 50%、1.5秒です（原文「slowing them by 50% for 1.5 seconds.」）。照合: V26.04「Slow reduced to 50% at all ranks from 50 / 55 / 60 / 65 / 70%.」、V14.21「Slow duration reduced to 1.5 seconds from 2.5.」と一致します。
  - 当たった敵チャンピオン: 6秒間見えるようになり（Standard sight）、魂のかけらを1つ抜かれます（原文「Enemy champions hit are also revealed for 6 seconds and have a Soul Fragment collected from them.」）。照合: V14.21「Reveal duration changed to 6 seconds at all ranks」と一致します。
  - 仕様: スペルシールドで守られた敵からは、かけらを取れません。見えるようにはなります。
  - 仕様: 分身（Clone）に当てても、かけらを得ます。
  - 仕様: スウェインが死んでいる間に当たっても、かけらは得られません。
  - 仕様: W は霧の中でも、敵に見えて聞こえます（「Vision of Empire is visible and audible to enemies through the fog of war.」）。
  - 仕様: アイコンをピンすると、範囲内の見えている敵がチャットに出ます（V12.8）。
  - 分類: Area damage、魔法です。スペルシールドは「See Notes」（上のかけらの注記）です。
- **E**（Nevermove・束縛の爪）:
  - 欄の値: コスト 50/55/60/65/70 マナ。CD 12/11.5/11/10.5/10 秒。詠唱 0.25 秒。TARGET RANGE 850。EFFECT RADIUS「100 • Global」。WIDTH 180（端から測る）。SPEED「1125 – 1800 (based on seconds in flight) • 2000 – 2800 (based on seconds in flight)」。
  - 照合（CD）: 欄、吹き出し2か所、V14.22「Cooldown reduced to 12 / 11.5 / 11 / 10.5 / 10 from 14 / 13 / 12 / 11 / 10.」、DD で一致します。
  - 照合（コスト）: 欄、V25.23「Mana cost reduced to 50 / 55 / 60 / 65 / 70 from 60 / 65 / 70 / 75 / 80.」、DD で一致します。
  - 射程: 850 はページ内1か所だけです。DD と一致します。
  - 範囲: 100 は、V8.5「Radius increased to 100 from 70.」と一致します。100 が何の半径か（爆発の範囲かどうか）と、「Global」が何の値かは、書かれていません。
  - 幅: 180 は、V14.21「Incoming missile width increased to 180 from 170.」と一致します（戻りの波の幅）。
  - 往復の速さ: 行きは 1125〜1800、戻りは 2000〜2800 です。V14.21「Outgoing missile speed changed to 1125 – 1800」「Incoming missile speed increased to 2000 – 2800」で、どちらがどちらか分かります。
  - 最大射程までの時間: 行きは 0.585秒、戻りは 0.4秒です（V14.21「Time to reach maximum range increased to 0.585 seconds from 0.562.」「Time to reach maximum range reduced to 0.4 seconds from 0.6.」。パッチ履歴の1か所だけ）。
  - 行きの波: ダメージがありません。最大射程まで飛ぶと、スウェインへ戻り始めます（原文「At maximum range, the wave homes back to Swain and detonates upon the first enemy hit」）。V14.21 で、行きのダメージが削除されました（「Removed: Outgoing missile no longer deals 35 / 70 / 105 / 140 / 175 (+ 25% AP) magic damage.」）。
  - 戻りの波: 最初に当たった敵で爆発します。近くの敵に魔法ダメージを与え、スネアにします（原文「dealing magic damage to nearby enemies and rooting them」）。
  - ダメージ: 90/130/170/210/250（+魔力の 70%）の魔法ダメージです。照合: V25.23「Base damage increased to 90 / 130 / 170 / 210 / 250 from 80 / 120 / 160 / 200 / 240.」、V25.S1.3「AP ratio increased to 70% AP from 60% AP.」と一致します。
  - スネア: 1.5秒です。その間、敵は見えるようになります（原文「rooting them for 1.5 seconds, during which they are revealed.」）。照合: V8.3（作り直し）の「rooting them for 1.5 seconds」と同じです。
  - 再発動（引き寄せ）: スネアされた敵チャンピオンがいる間だけ使えます（「Nevermove can be recast while champions hit are rooted.」）。スネアされた敵チャンピオン全員を 290 ユニット引き寄せ、1人1つずつ魂のかけらを取ります（原文「Swain pulls the rooted champions over 290 units and collects a Soul Fragment from each of them」）。
    - 290 は、E の説明の1か所だけです（V12.8 で削除された旧パッシブの引き寄せも 290 でした）。
    - 再発動すると、スウェイン自身が 5秒見えるようになります（1か所だけ）。
    - 引き寄せでスウェインを通り過ぎる分は、跳ね返して後ろへ押します（「they rebound off of him instead, knocking them back the excess distance.」）。
  - 2つの行動妨害: 爆発でスネア（Root）、再発動で引き寄せ（Airborne）を、別々にかけます。ページの用語欄では、どちらも移動不能の効果です（「Root is an immobilizing effect.」「Airborne is an immobilizing effect.」）。
    - arammayhem のコンボ欄「E root stacks one layer, then the pull stacks another.」の、行動妨害が2回別々にかかる点は、この説明と合います。
    - オーグメントが2回と数えるかは、wiki に書かれていません（確かめられない）。
  - 引き寄せの仕様: 引き寄せの最初に、詠唱（Channel）を止めます。動いている残りの間は、スタンの状態を保ちません（「The pull will interrupt channels at the very beginning, but does not keep the target stunned for the rest of the movement.」）。引き寄せの間に、詠唱を始めることはできます。
  - 再発動が使えなくなる条件: スネアがかからない、外される、対象がブリンクかダッシュをした場合です（「If the root is not applied to, removed or its targets blink or dash, the recast becomes unavailable.」）。
  - スネアは、浄化（Cleanse）で外れます（用語欄「Removed by Cleanses.」）。
  - スペルシールド: 1回目の爆発か、再発動の引き寄せの、どちらか一方を防ぎます。引き寄せが防がれると、その敵からかけらは取れません。
  - 飛び道具を防ぐ効果に、防がれます（「Projectile Blocked」）。
  - 再発動は、ほかのスキルの詠唱中にも使えます（注記。V12.9 も同じ）。
  - 撃つ位置は、詠唱の始まりの位置です。
  - 停止（Stasis）中の敵は、引き寄せられません（V12.15 の修正）。
  - R 中のクールダウンの短縮: 今のページの E と R の説明にありません。V14.21 で削除されました（「Removed: No longer reduces Nevermove's cooldown by 20% while in Demonic Ascension.」）。DD の説明には、まだあります（下の「DD との違い」）。
- **R**（Demonic Ascension・魔帝戴冠）:
  - 欄の値: コスト 100 マナ。CD 120 秒。詠唱 0.5 秒。EFFECT RADIUS 650。
  - 照合（CD）: 欄、吹き出し2か所、V14.21「Cooldown increased to 120 seconds at all ranks from 100 / 80 / 60.」、DD で一致します。
  - 照合（コスト）: 欄、V9.14「New Effect: Now has a mana cost of 100.」、DD で一致します。
  - 範囲 650 と詠唱 0.5秒は、ページ内1か所だけです（650 は DD の射程と一致）。
  - CD は、発動したときから数えます（V14.21「New Effect: Cooldown now starts on-cast instead of post-effect.」）。
  - 詠唱中も動けます（「Swain can move during Demonic Ascension's cast time.」）。
  - 変身中: ゴースト化（ユニットをすり抜ける）します。近くの敵から 0.5秒ごとに体力を吸います。1体ごとに、魔法ダメージと回復が出ます（原文「drains the lifeforce of nearby enemies, both dealing magic damage and healing himself every 0.5 seconds per target affected.」）。
  - 吸う敵は、見えていなくてもかまいません（「The targets do not have to be visible to be hit by this ability.」）。同時に吸う数の上限は、書かれていません（V9.14「Now drains all targets within the radius, including stealthed units.」）。
  - ダメージ（0.5秒ごと・1体あたり）: 7.5/12.5/17.5（+魔力の 2%）です。1秒あたりでは 15/25/35（+魔力の 4%）です（計算）。
    - 照合: V14.21「Base damage per second reduced to 15 / 25 / 35」、V26.04「Damage AP ratio per tick reduced to 2% AP from 2.5% AP.」と一致します。
  - 回復（0.5秒ごと・1体あたり）: 7.5/15/22.5（+魔力の 2.5%）（+増加体力の 0.75%）です。1秒あたりでは 15/30/45（+魔力の 5%）（+増加体力の 1.5%）です（計算）。
    - 照合: V14.21「Base heal per second increased to 15 / 30 / 45」「Heal AP ratio per second reduced to 5% AP」、V14.22「Heal health ratio per second increased to 1.5% bonus health」と一致します。
  - ミニオンとモンスターからの回復: 90% 減ります（原文「The heal is reduced by 90% against minions and monsters.」）。0.5秒ごとに 0.75/1.5/2.25（+魔力の 0.25%）（+増加体力の 0.075%）です。
    - 照合: V14.21「Non-champion base heal per second increased to 1.5 / 3 / 4.5」、V14.22「Non-champion heal health ratio per second increased to 0.15% bonus health」の半分で一致します（計算）。
  - 魂のかけらで増えた体力は「増加体力」なので、R の回復も増やすと考えられます（推測）。
  - 時間の決まり方: 時間の秒数はありません。ゲージ（Demonic Energy。日本語名見つからず）で決まります。
    - 発動時に 50 たまります。0.5秒ごとに 5 減り、5秒たつと 7.5 ずつ減ります。0 になると終わります（原文「generating 50 Demonic Energy. Demonic Ascension is maintained with Demonic Energy, which decays by 5 every 0.5 seconds, increased to 7.5 after 5 seconds have elapsed.」）。
    - 敵チャンピオンを1体以上吸っている間、0.5秒ごとに 10 たまります。チャンピオンのテイクダウンで、上限の 50 まで戻ります（原文「Swain generates 10 Demonic Energy every 0.5 seconds while draining from at least one enemy champion, and fully restores it to the maximum of 50 upon scoring a champion takedown.」）。
    - 照合: V12.8 の同じ文（50、5、7.5、10、上限 50）と一致します。テイクダウンでの全回復は、V12.10「Champion takedowns now fully restore Demonic Energy.」と一致します。
    - 計算: チャンピオンを吸わなければ、0.5秒ごとに 5 減るので、約5秒で終わります（計算）。
    - 計算: チャンピオンを吸っている間は、0.5秒ごとに +5（5秒後は +2.5）なので、ゲージは減りません（計算）。DD の「敵チャンピオンから体力を吸収している間は無限に持続する」と合います。
    - 計算: 5秒より後に吸うのをやめると、満タンの 50 から約3.3秒で終わります（計算）。
    - ゲージは、体力バーの下に出ます（注記）。
  - **悪魔の紅炎**（Demonflare）:
    - 欄の値: 詠唱 0.25 秒。STATIC COOLDOWN 8。EFFECT RADIUS 675（中心から測る）。WIDTH 60。SPEED 3000。
    - 使える時: 変身から 2秒後に使えます。最大100回です（原文「After 2 seconds, Swain gains the ability to cast Demonflare, up to 100 times」）。
    - 照合: 2秒は、V12.8「Recast timer increased to 2 seconds from 0.5 seconds.」と一致します。100回と 8秒は、V14.21「Can now be recast up to 100 times.」「Now has a cooldown of 8 seconds between recasts, unaffected by ability haste.」、吹き出し「STATIC CD: 8」で一致します。
    - 8秒は固定です。スキルヘイストで短くなりません。
    - 撃っても、変身は終わりません（V12.8「New Effect: Casting Demonflare no longer ends Demonic Ascension's effects early.」）。
    - 自動: 変身が切れるとき、紅炎がクールダウン中でなければ、自動で撃ちます（原文「does so automatically when Demonic Ascension expires if Demonflare is not on cooldown at the time of expiration.」）。スウェインが死んで切れたときは、撃ちません。
    - 切れる直前に撃つと、2回出ることがあります（注記「Demonflare will fire twice if cast moments before the end of Demonic Ascension.」）。
    - ダメージ: 150/250/350（+魔力の 40%）の魔法ダメージです。照合: V14.21「Base damage increased to 150 / 250 / 350」、V26.04「AP ratio reduced to 40% AP from 50% AP.」と一致します。
    - スロウ: 50% で、1.5秒かけて弱まります（原文「slows them by 50%, decaying over 1.5 seconds.」）。照合: V26.04「Slow reduced to 50% from 75%.」、V12.8「decaying over 1.5 seconds」と一致します。
    - 詠唱中も動けます。撃つ位置は、詠唱の終わりの位置です。
    - スキルの発動として数えます（Spellblade など、発動時の効果が出ます）。
    - チャンピオンを通り抜けて広がります。ヤスオの Wind Wall とブラウムの Unbreakable は、当たった部分だけを防ぎます。
    - 範囲: 紅炎は 675 で、吸収の 650 より少し広いです（どちらも1か所だけ）。
  - 分類（HTML のタブ「Demonic Ascension Notes」「Demonflare Notes」で確認）:
    - 吸収: 「AOE DOT damage」です。スペルシールドにも、飛び道具を防ぐ効果にも防がれません。
    - 紅炎: 「Area damage」です。スペルシールドにも、飛び道具を防ぐ効果にも防がれます。
- **基本ステータス**: 体力 595（+99/Lv）、体力自動回復 3（+0.5）（5秒あたり）、マナ 400（+29）、マナ自動回復 10（+0.8）（5秒あたり）、物理防御 23（+4.7）、魔法防御 34（+1.55）、攻撃力 58（+2.7）、攻撃速度 0.625（攻撃速度比率「N/A」、追加攻撃速度 +2.11%/Lv）、攻撃の前隙 14%、移動速度 330、通常攻撃の射程 525（遠隔）です。
  - 会心ダメージ 200%、通常攻撃の弾速 1800 です。Gameplay radius 65、Selection radius 100、Pathing radius 35、Selection height 149、Acquisition radius 525 です。
  - 照合: 次の値は、パッチ履歴と一致します。
    - 体力 595（+99）: V12.10。
    - 物理防御 23・魔法防御 34: V26.20。物理防御の成長 4.7: V14.24。魔法防御の成長 1.55: V14.22。
    - マナ 400、体力自動回復 3（+0.5）、マナ自動回復 10: V14.21。マナの成長 29: V12.22。
    - 移動速度 330: V12.8（4月27日の修正）。射程 525: V9.14。攻撃力 58（+2.7）: V8.3。弾速 1800: V6.9。
  - 1か所だけの値: 攻撃速度 0.625、前隙 14%、追加攻撃速度 2.11%、マナ自動回復の成長 0.8、半径の値。
  - 情報欄: 発売 2010-10-05。クラス Battlemage（旧分類 Mage・Support）。タグ「Battlecaster」「Self Healing」「Magic」。ロール Middle・Support。リソースはマナ。遠隔。適応型は Magic です。
  - 情報欄の目安: Damage 2、Toughness 2、Control 2、Mobility 1、Utility 1 です。
- **値段**: 1575 BE / 790 RP（情報欄「Store price: 1575 | 790」。HTML のカテゴリ「Category:1575 BE champion」「Category:790 RP champion」で、どちらが BE か確認）
- **変更履歴**:
  - V26.19〜V26.23 では、V26.20 だけに変更があります。V26.19・V26.21・V26.22・V26.23 は、読めた範囲に変更なし（見出しがありません）。いちばん新しい見出しは V26.20 です。
  - V26.20（基本ステータス）: 「Base magic resistance increased to 34 from 31.」「Base armor reduced to 23 from 25.」
  - V26.20（W）: 「Base damage increased to 70 / 115 / 160 / 205 / 250 from 70 / 105 / 140 / 175 / 210.」「Cooldown reduced to 20 / 19 / 18 / 17 / 16 seconds from 22 / 21 / 20 / 19 / 18.」
  - それより前の大きな変更（3件）:
    1. V26.04: W「Slow reduced to 50% at all ranks from 50 / 55 / 60 / 65 / 70%.」、R「Damage AP ratio per tick reduced to 2% AP from 2.5% AP.」、紅炎「AP ratio reduced to 40% AP from 50% AP.」「Slow reduced to 50% from 75%.」
    2. V25.24: パッシブ「Heal increased to 6% maximum health at all levels from 3% – 6% (based on level).」。メイヘムの表の値（3〜6%）は、V25.24 より前の SR の値と同じ形です（上のパッシブの欄）。
    3. V14.21「Mid-Scope Update」: E の行きのダメージを削除し、戻りの爆発を強くしました。R の CD を全ランク 120秒にし、R 中の E の CD 短縮を削除しました。紅炎は、8秒ごとに最大100回撃てるようになりました。R の回復に、増加体力の係数が付きました。
  - 参考: 今の E の再発動と R のゲージは、V12.8「Gameplay Update」からです。同じ版で、旧パッシブの引き寄せ（Ravenous）が削除されました（Strategy の照合で使います）。

#### wiki: モード別の違い（Map-Specific Differences）
| スキル | 違い（原文） |
|---|---|
| パッシブ | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena differences「New Effect: Gains 5 Soul Fragment stacks per round.」「Health per Soul Fragment changed to 12.」だけがあります。使いません） |
| Q | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Q には Map-Specific Differences の欄がありません） |
| W | ARAM differences: 記載なし / Swiftplay differences: 記載なし（W には Map-Specific Differences の欄がありません） |
| E | ARAM differences: 記載なし / Swiftplay differences: 記載なし（E には Map-Specific Differences の欄がありません） |
| R | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena differences だけがあります。使いません） |

- 本体ページの Map-Specific Differences は2か所だけです（パッシブと R）。どちらも Arena differences です（HTML の見出し「Arena differences」と Arena のアイコンで確認）。
- 情報欄の「Special statistics」（モード別の補正）: タブ名は、HTML の data-title で確かめました。
  - ARAM のタブ: 与えるダメージ −5%、受けるダメージ +15%、回復 −20% です（原文「Damage Dealt」「-5%」、「Damage Received」「+15%」、「Healing」「-20%」）。`digest\mayhem_overrides.md` の ARAM の調整（Module の aram）と一致します。
  - Swiftplay のタブ: 空です（行がありません）。
  - ほかのタブ: Arena（空）、Nexus Blitz（−5% / +5%）、One For All・Ultra Rapid Fire・Ultimate Spellbook（どれも ±0%）です。使いません。
- メイヘムでの上乗せ（`digest\mayhem_overrides.md`。wiki の ARAM: Mayhem の表）:
  - 全般: 「Damage dealt changed to 0% from -5%.」「Damage received changed to 0% from +15%.」「Healing done changed to 0% from -20%.」。メイヘムでは、ARAM の3つの補正がすべて ±0% になります。
  - パッシブ: 「Heal health ratio changed to [3 to 6|key=%|color=health].」。チャンプのページの一律 6% が、メイヘムでは 3〜6% になります（上のパッシブの欄）。
  - Q・W・E・R の変更は、表にありません。
- **ARAM: Mayhem** の記載: 読めた範囲に無し。3つのテキストと元の HTML（Swain.html・Swain_Patch_history.html・Swain_Strategy.html）で、「Mayhem」「KIWI」は0件です。「ARAM」は、チャンプのページの HTML に1件（Special statistics のタブ）だけです。
- **読めた範囲**:
  - Swain.txt は1〜2424行（全部）、Swain_Patch_history.txt は1〜1444行（全部）、Swain_Strategy.txt は1〜202行（全部）を読みました。
  - 元の HTML は、Grep と抜き出しで補いました。Special statistics のタブ名、Map-Specific Differences のモード、R と紅炎の注記のタブ、値段の BE/RP、最終編集日、「Mayhem」「ARAM」「Swiftplay」の検索です。
  - 本体ページのフッターは「This page was last edited on 19 August 2026, at 16:47.」です。それでも値は V26.20 の変更を反映しています。値を別のデータから読み込むためだと考えられます（推測）。Patch_history のフッターは「last edited on 6 October 2026, at 20:23.」です。
  - テキストに「「 A 」「 B 」」の2つ並びの値は、ありません（0件）。

#### wiki: Strategy（最終編集 2024-12-16 01:05。アーカイブ）
- アーカイブです。冒頭に「the League of Legends Wiki has decided to retire strategy pages」「This page continues to exist for archive purposes.」とあります。
- 最終編集日はテキストに無く、元の HTML のフッター「This page was last edited on 16 December 2024, at 01:05.」で見つけました。
- 中身には、最終編集日より古い部分があります。V12.8 で削除された旧パッシブの引き寄せと、V9.14 で削除された Q のマナ回復を前提にした文があります。
- 下の要約は、照合で「合う」とした文だけから作りました。数値は使いません。ルーンとアイテムの文は、合う場合も勧めとしては使いません。全49文のうち、合う 12、合わない 17、確かめられない 20 です（下の照合）。
- 集団戦と ARAM を直接書いた文は、Phase Rush の文（「away from a poor teamfight」。合わない）しかありません。Howling Abyss は、推奨アイテムの表の見出しだけです。
- 自分が使うとき（合う文から。メイヘムに関わる順）:
  - 帝国の眼（W）は、遅れがあって目立つので、1人で当てるのは難しいです（L109 の1文目）。
  - 1人で W を当てるなら、先に束縛の爪（E）を当てるのがよい、とあります（L109 の2文目。タイミングは下の「今の仕様で補うこと」）。
  - W は、ほかのスキル（とくに E）と組み合わせて、相手のフラッシュを使わせられます（L94 の2文目）。
  - W は視界にも使えます。見えない敵の位置を確かめられます（L94 の2文目）。
  - 魔帝戴冠（R）の吸収のダメージと回復を、できるだけ長く受けます（L92 の2文目）。
  - 死の手（Q）は、敵チャンピオンにも大きなダメージを与えます（L107 の2文目）。
  - E は、魂のかけらを取る大事な手段です（L90 の1文目）。今は、スネアの後の再発動（引き寄せ）で取ります。
- 相手側から見たスウェイン（合う文から）:
  - スウェインのダメージは、ほぼ魔法です。魔法防御が効きます（L189）。
  - 近い間合いでは、Q の稲妻が何本も当たり、思ったより大きなダメージになります（L191）。
  - 重傷で、魂のかけらと R の回復を弱められます（L195）。
  - E のスネアは浄化で外れます。外れると、引き寄せ（再発動）ができなくなります（L197 のクイックシルバー サッシュの文。仕組みはチャンプのページで確認）。
- 今の仕様で補うこと（チャンプのページから。Strategy の文ではありません）:
  - 紅炎は、今は R を終わらせません。8秒ごとに最大100回撃てます。切れるときに自動で撃つのは、クールダウン中でないときだけです。
  - E のスネアは、当たってから 1.5秒です。W の爆発は、撃ってから 1.5秒後です（遅れが詠唱 0.25秒の後から始まるなら 1.75秒後）。このため、スネアが付いてから撃った W の爆発は、スネアが切れるのと同時か、その後になります（計算）。
  - それでも W が当たるかは、確かめられません。遅れの起点と、再発動の引き寄せの時間が、ページに書かれていないためです。
- 中身が無かった節: 「Champion Spotlight」は見出しだけです（動画は読んでいません）。「References」も見出しだけです。
- 推奨アイテムの表（マップ別。文ではないので、照合の数に入れません）: Summoner's Rift、Twisted Treeline、Howling Abyss の3つです。勧めとしては使いません。今のアイテムが DD 16.23.1（`claude_works\data\static\ddragon\16.23.1\` の item.json）にあるかだけを見ました。
  - Howling Abyss の表: ガーディアン オーブ、体力ポーション、ロッド オブ エイジス、ソーサラー シューズ、リーライ クリスタル セプター、ライアンドリーの仮面、ラバドン デスキャップ、ゾーニャの砂時計、スピリット ビサージュ、アビサル マスク、ソーサリー エリクサーは、DD にあります。スペルシーフ エッジは DD にありますが、購入できない印です。Oracle's Extract（日本語名見つからず）は DD にありません。
  - Summoner's Rift の表で DD に無いもの: Warding Totem（日本語名見つからず）、Hextech GLP-800（日本語名見つからず）。ほかは DD にあります。
  - Twisted Treeline の表で DD に無いもの: Hextech GLP-800。ほかは DD にあります。Twisted Treeline は、削除されたマップです。
  - Item Usage の名前だけの一覧（L171〜L185）: ロッド オブ エイジス、ライアンドリーの仮面、悲愴な仮面、リーライ クリスタル セプター、ゾーニャの砂時計、モレロノミコン、スピリット ビサージュ、アビサル マスク、ヴォイド スタッフです。すべて DD にあります。
- **Strategy の文の照合**（今の性能と合う／合わない（理由）／確かめられない）
  - 決め方: スキルの説明が、今のチャンプのページの行で裏付けられれば「合う」です。今のページと食い違う、または無くなった仕組みが前提なら「合わない」です。評価、レーンの話、相手の動き、他チャンプ、アイテムの価値など、ページで確かめられない文は「確かめられない」です。
  - ルーンの文: 今の DD 16.23.1 の runesReforged.json にあるかを見ました。無いルーンや、DD の説明と食い違う文は「合わない」です。
  - 数え方: Tips と Tricks（Ability Usage・Runes Usage・Item Usage・Countering）の本文を、1文ずつ数えました。冒頭の引用、アーカイブの札、推奨アイテムの表、アイテム名だけの行は除きます。L の数字は、テキストの行です。全49文です。
  - 件数: 合う 12、合わない 17、確かめられない 20。
  - **合わない（17文。要約に使いません）**:
    - L92（1文目）「You do not have to cast Demonflare as soon as you are able to.」: 今は、紅炎を撃っても変身は終わらず（V12.8）、8秒ごとに最大100回撃てます（V14.21）。ページには、撃つのを待つ理由がありません。紅炎で変身が終わる（V12.8 より前）か、1回しか撃てない（V12.8〜V14.21）ころの文だと考えられます（推測）。
    - L107（1文目）「Use Death's Hand liberally to kill minions and waveclear, refunding some mana in the process.」: Q のマナ回復は、V9.14 で削除されました（「Removed: No longer restores 3% maximum mana upon killing a unit.」）。今の Q の説明に、マナ回復はありません。
    - L109（3文目）「Aim carefully if you are planning to also use Ravenous Flock's pull effect.」: 旧パッシブの引き寄せ（Ravenous）は、V12.8 で削除されました。今の引き寄せは、E の再発動です。
    - L117（3文）「Phase Rush rewards Swain with strong bursts of movement speed when using his abilities together.」「This can help you retreat after a trade in-lane, or away from a poor teamfight.」「When engaging a fight instead, the movement speed helps you get closer for Death's Hand shotgunning and Demonic Ascension/Demonflare.」: Phase Rush（日本語名見つからず）は、今の DD のルーンにありません。Q を近くで撃つと多く当たる点だけは、今の Q と合います。
    - L121（2文）「Death's Hand's mana restore and low cooldown makes it ideal for readying Kleptomancy procs.」「The increased gold gain and various consumables are useful throughout the game, and is particularly strong in the isolated top lane.」: Kleptomancy（日本語名見つからず）は、今の DD にありません。Q のマナ回復も、V9.14 で削除されました。
    - L135（2文目）「The adaptive damage boost is small but welcome, and can be improved with Approach Velocity or allied bonuses.」: 今の追い風（DD）は「All movement bonuses are 7% more effective on you and gain 1% Move Speed.」です。アダプティブのダメージがありません。
    - L145（2文）「Perfect Timing's Replica Stopwatch is highly useful in mid-game fights.」「Helping build into a Zhonya's Hourglass and reducing its cooldown is also very welcome.」: Perfect Timing と Replica Stopwatch（どちらも日本語名見つからず）は、今の DD にありません。
    - L149「Biscuit Delivery is a great boost in laning sustain, and props up your manapool to boot.」: 今のビスケットデリバリー（DD）は、体力の回復と最大体力 +30 だけです。マナの記載がありません。
    - L151「Minion Dematerializer can improve Swain's waveclear.」: ミニオン吸収装置は、今の DD のルーンにありません（対応表では、アイテムの行だけです）。
    - L155「Time Warp Tonic has good synergy with Biscuits and Kleptomancy consumables.」: Kleptomancy は、今の DD にありません。ビスケットのマナもありません（L149）。
    - L163「Chrysalis provides a useful health boost in lane, and transitions into adaptive damage from the mid-game onwards.」: Chrysalis（日本語名見つからず）は、今の DD にありません。
    - L193（2文）「Ravenous Flock's pull can target any immobilised champions, not just champions hit by Nevermove.」「Be especially careful against all enemy crowd control, or risk getting pulled out of position and jumped on.」: 旧パッシブの引き寄せは、V12.8 で削除されました。今の引き寄せは E の再発動で、E でスネアした敵チャンピオンだけです（「Nevermove can be recast while champions hit are rooted.」）。
  - **合う（12文）**:
    - L90（1文目）「One of the key ways for Swain to get guaranteed Soul Fragments from his passive is landing his Nevermove at max range.」: E でかけらを取れる点と、最大射程から戻る波で当てる点が、今の説明と合います。今は、再発動の引き寄せで取ります。スペルシールドで防がれる、スネアが外れる・ダッシュされると再発動できない、ともあるので、「必ず」とは言えません。
    - L92（2文目）「Try to benefit from Demonic Ascension's damage and healing over time as much as possible.」: R は 0.5秒ごとにダメージと回復を出します。チャンピオンを吸う間は、ゲージが減りません（計算）。
    - L94（2文目）「You can use it in concert with your other abilities (most notably your Nevermove) to force an opponent's Flash, ...」: W の 2秒の視界、当たった敵の 6秒の可視化、5500〜7500 の射程、E のスネア 1.5秒と合います。W でリコールを止められるかは、このページに書かれていません。
    - L107（2文目）「This can also be used for damaging an enemy champion significantly.」: Q は、1体に最大 120〜360（+魔力の 90%）です。
    - L109（1文目）「Vision of Empire's delay and obvious effect makes it hard to land without assistance.」: 1.5秒後の爆発と、霧の中でも見えて聞こえる仕様と合います。
    - L109（2文目）「By yourself, landing Nevermove first is ideal.」: E は、スネア（1.5秒）と再発動の引き寄せで、相手の動きを止めます。ただし、スネアの後に撃った W の爆発は、スネアが切れるのと同時か後です（計算）。スネアだけで当たるとは言えません（上の「今の仕様で補うこと」）。
    - L137「Gathering Storm provides a lot of adaptive damage as the game goes on.」: 強まる嵐（DD）は、10分ごとに AP か AD（アダプティブ）を得ます。ルーンなので、勧めとしては使いません。
    - L153「Approach Velocity procs off both Vision of Empire and Nevermove, and makes Swain much harder to escape.」: 疾駆（DD）は「Bonus MS towards nearby enemy champions that are movement impaired, increased for enemy champions that you impair.」です。W のスロウと E のスネアは、今もあります。ルーンなので、勧めとしては使いません。
    - L189「Swain mostly deals magic damage; investing in magic resistance will mitigate his damage.」: Q・W・E・R・紅炎は、すべて魔法ダメージです。適応型も Magic です。
    - L191「Be wary about approaching Swain in melee/close range, as multiple Death's Hand bolt hits can deal surprisingly high damage.」: Q は扇形に5本で、2本目から 25% を足します。DD の敵向けヒント（「「死の手」は距離を取ればダメージが下がり」）も、同じ向きです。
    - L195「Applying Grievous Wounds can neuter Swain's Soul Fragment and Demonic Ascension healing.」: パッシブの回復（最大体力の 6%）と R の回復があります。DD の敵向けヒントも、重傷を勧めています。
    - L197「Quicksilver Sash can save you from a well-placed Nevermove.」: スネアは浄化で外れ（用語欄）、外れると再発動ができなくなります（E の注記）。クイックシルバー サッシュは DD にあります。
  - **確かめられない（20文）**:
    - L90（2文目）「This guarantees that Swain's target is given no chance to dodge the incoming root.」: 避けられるかどうかは、ページに書かれていません。
    - L94（1文目）「Learn as many ways that you can use Vision of Empire.」: 一般的な勧めです。
    - L98（1文目）「If you are playing a melee champion with no means of ranged CSing, you are most likely to lose most trades ...」: レーンの話と、相手の動きです。
    - L98（2文目）「Keep track of his Summoner's and his ward patterns to give your Jungler the best chance to gank him.」: 相手側の立ち回りです。
    - L100（1文目）「Be sure to keep a tab on Swain's items.」: アイテムです。
    - L100（2文目）「If you notice him building Rylai's you will need to respect him especially after he completes it.」: アイテム（リーライ クリスタル セプター。DD にあります）です。
    - L100（3文目）「You will not be able to escape his grip once he grabs you unless you blow some big CDs.」: 評価です。スネアは移動スキルを封じ、浄化で外れます（用語欄）。
    - L125（1文目）「Summon Aery boosts Swain's laning phase, which can be lackluster due to Death's Hand's longer cooldown at earlier levels.」: レーンの評価です。エアリー召喚は DD にあります。Q の CD が低いランクほど長い点（7秒→3秒）は、今の値と合います。
    - L125（2文目）「His ranged basic attacks make Aery easy to proc for constant harass.」: ルーンの評価です。通常攻撃が遠隔（射程 525）なのは合います。
    - L131「An important rune path for Swain that boosts his damage and provides some relevant perks.」: ルーンの木（魔道）の評価です。
    - L133「Manaflow Band is easy to stack with Swain, and keeps his mana topped up for most situations in the mid-game onwards.」: 評価です。マナフローバンドは DD にあり、説明（最大マナ +25、250 まで。その後は減ったマナを回復）と食い違いはありません。
    - L135（1文目）「Celerity helps Swain's positioning.」: 評価です（追い風は DD にあります）。
    - L139「Scorch can shore up Swain's laning phase.」: レーンの評価です（追火は DD にあります）。
    - L143「Provides sustain, movement speed boosts and utility.」: ルーンの木（天啓）の評価です。
    - L147（1文目）「Magical Footwear, once obtained, helps Swain keep up with foes.」: 評価です（魔法の靴は DD にあります）。
    - L147（2文目）「However, not being able to buy normal Boots of Speed can sometimes hinder you during laning.」: レーンの評価です。12分まで靴を買えない点は、DD の説明と合います。
    - L159「Generally taken as a secondary path in harder matchups, granting Swain better durability.」: ルーンの木（不滅）の評価です。
    - L161「Bone Plating is a very strong rune for resisting enemy trades in lane.」: レーンの評価です（ボーンアーマーは DD にあります）。
    - L165「Second Wind is effective against consistent ranged harass such as Gnar and Teemo.」: 他チャンプ（ナー、ティーモ）の話です（息継ぎは DD にあります）。
    - L169「As a Battlemage at his best in melee/short range of the enemy, Swain prefers items that grant damage through ability power, cooldown reduction and mana, ...」: アイテムの好みです。クラスが Battlemage なのは、情報欄と合います。

#### wiki: DD との違い
- **Q の射程**: wiki は EFFECT RADIUS 725 です（V9.15「Target range increased to 725 from 625.」）。DD は射程 750 です。シートは wiki の値を使います。
- **E の R 中のクールダウン短縮**: DD の E の説明は「「魔帝戴冠」を発動中は、このスキルのクールダウンが短縮される。」です。wiki では、V14.21 で削除されています（「Removed: No longer reduces Nevermove's cooldown by 20% while in Demonic Ascension.」）。今のページの E と R の説明にも、短縮の記載はありません。
- **DD の敵向けヒント（移動不能と固有スキル）**: 「移動不能状態になるとスウェインの固有スキルが猛威を振るうので、移動不能効果を持つ敵が近くにいるときは十分に注意しよう。」です。移動不能の敵を引き寄せる旧パッシブ（Ravenous）は、V12.8 で削除されました。今のパッシブ（恐襲の魔鴉）の説明に、移動不能の条件はありません。
- **DD の敵向けヒント（E の行き）**: 「「束縛の爪」も戻ってくるときでなければ大ダメージは与えられない。」です。wiki では、行きの波のダメージは V14.21 で削除されました。ダメージは戻りの爆発だけです。
- 一致したもの:
  - CD: Q（7/6/5/4/3）、W（20/19/18/17/16）、E（12/11.5/11/10.5/10）、R（120）。
  - 射程: W（5500〜7500）、E（850）、R（650。wiki は EFFECT RADIUS）。
  - コスト: Q・W・E・R のすべて。
- DD の R の「この形態は敵チャンピオンから体力を吸収している間は無限に持続する」は、wiki のゲージの仕組みと合います（計算。上の R の欄）。

#### 取得できなかった項目（wiki・スウェイン）
- メイヘムのパッシブの回復「3 to 6」% が、何に応じて変わるか: 見つからず。表の文字列に無く、チャンプのページにも記載がありません。
- パッシブの欄の「1100」と「SPEED 1200」の意味: 説明なし。
- E の EFFECT RADIUS「100 • Global」の意味: 説明なし。100 が爆発の半径かどうかも、書かれていません。
- E の引き寄せ（Airborne）の時間: 見つからず。距離の 290 ユニットだけです。
- R の時間の秒数: 見つからず。ゲージの仕組みだけです（秒は計算）。
- R の吸収で、同時に吸える数の上限: 見つからず。V9.14「all targets within the radius」だけです。
- W の遅れ 1.5秒を変えた版: 見つからず。V8.3 の文は「2 seconds before exploding」です。
- Swiftplay の違い: 無し。情報欄の Swiftplay のタブは空で、Swiftplay differences の欄もありません。
- スキルごとの ARAM differences: 無し。ARAM は、情報欄の補正だけです。
- ARAM: Mayhem の記載: チャンプのページに無し（`digest\mayhem_overrides.md` にだけあります）。
- ページ内1か所だけで、ほかと照合できなかった値:
  - パッシブ: かけらの残り時間 16秒、拾えるまでの 1秒、欄の 1100・250・1200。
  - Q: 詠唱 0.25秒、角度 32°（計算では一致）。
  - W: 遅れ 1.5秒、詠唱 0.25秒。
  - E: 射程 850（DD とは一致）、引き寄せ 290、再発動での自身の可視化 5秒、詠唱 0.25秒、最大射程までの時間（V14.21 の1か所）。
  - R: 詠唱 0.5秒、範囲 650（DD とは一致）。
  - 紅炎: 範囲 675、幅 60、速さ 3000、詠唱 0.25秒。
  - 基本ステータス: 攻撃速度 0.625、前隙 14%、追加攻撃速度 2.11%、マナ自動回復の成長 0.8。
- 照合で食い違った値: ページの中では、ありません。R の値は、0.5秒ごとの値を2倍すると、パッチ履歴の1秒あたりの値と一致します。wiki と DD の違いは、上の節にあります。

### あなたの試合: スウェイン（`user_w35.py`）

- 入力
  - processed（12/2 12:08 の build_dataset。468試合）: SR は 12/02 11:57 開始の試合まで、メイヘムは 12/02 00:47 開始の試合まで。
  - processed に無い LCU の試合: なし（12/2 の fetch_lcu は、LoL クライアントが起動していなかったので回していない）
  - あなたのメイヘム（リメイクを除く）: 124試合。
- 勝率は Wilson の95%区間。10試合未満は（参考）。リメイク・Bot・練習・チュートリアルは勝率から除く。
- LCU の試合は、味方への回復・シールドと死亡時間が0、ポジションと challenges の列が空（CLAUDE.md）。ダメージ比率・被ダメ＋軽減の比率・KP は計算した値（dmg_share・tank_share・kp_calc）。
- **ほかのプレイヤーの節は、集計だけ**です（シートにも集計だけを書く。試合ごとの日時・相手の名前は書かない）。

#### スウェインを使った試合（全キュー。リメイク等も表に残す）

| 開始 | キュー | 取得元 | 勝敗 | K/D/A | ダメージ比率 | 被ダメ＋軽減の比率 | KP（計算） | デス/10分 | 試合時間 | オーグメント | 最終ビルド | 勝率から |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11/15 15:51 | メイヘム | processed | 負け | 3/8/28 | 8.0% | 29.0% | 53% | 3.42 | 23.4分 | 巨人の誓い / 覚悟を決めろ / ゴアドリンク / 聖体 / 成長期 | ライアンドリーの仮面 / ロッド オブ エイジス / スピリット ビサージュ / 心の鋼 / マーキュリー ブーツ / リーライ クリスタル セプター | 入れる |

- 心の鋼（最終ビルド）: あり、ワーモグ アーマー: なし、聖体（オーグメント）: あり
- 味方のキル 59・相手のキル 65（チームのキルの差）

- **キュー別（勝率に入れる試合）**: メイヘム 0-1 0% [0–79]（参考）
- 11/15 15:51 の試合のダメージ比率は、あなたのメイヘム 124試合（リメイクを除く）の中で 75位。

#### メイヘムの同じ試合の同クラスとの比べ（あなたの試合）
- クラスは Data Dragon のタグの1つ目（Mage = メイジ）。

| 開始 | あなた（ダメ比 / 被ダメ比 / デス/10分 / KDA） | 同クラスの他プレイヤー（人数・チャンプ） | 他の平均（ダメ比 / 被ダメ比 / デス/10分 / KDA） | ダメ比の差 |
|---|---|---|---|---|
| 11/15 15:51 | 8.0% / 29.0% / 3.42 / 3.88 | 1人（フィドルスティックス） | 31.6% / 22.8% / 5.98 / 3.64 | −23.6ポイント |
- 参考（11/15 15:51）: 同じ試合の他プレイヤー全員（9人）の平均のダメージ比率 21.3%、被ダメ＋軽減の比率 19.0%。
- **試合ごとの差の平均**: −23.6ポイント（同クラスがいた 1試合 / 1試合。遠隔シート 1-2 と同じ定義）

#### メイヘムで、あなた以外のスウェイン（あなたを除く両チーム。リメイクを除いた試合。集計だけ）
- （公開するメタメモでは、相手・味方にいたときのあなたのチームの勝敗と、3人未満の体の内訳・範囲・ビルド・オーグメントは載せていない。シートの担当メモ 6章と同じ決まり。数え方は第34波と同じ）
- **人数と平均**: 8人。ダメージ比率の平均 **21.2%**、被ダメ＋軽減の比率の平均 31.4%（第34波と同じ定義）。
- 内訳: 味方 5人・相手 3人。
- ダメージ比率の範囲: 12.4%〜29.3%（中央値 20.6%）。
- そのスウェインたちの K/D/A の平均: 7.9 / 6.9 / 28.2、デス/10分の平均 3.93。
- 最終ビルドに入っていた人数（8人中。多い順の上位12。消耗品・靴も数えた）: リーライ クリスタル セプター 6人、ロッド オブ エイジス 5人、スピリット ビサージュ 5人、マーキュリー ブーツ 4人、心の鋼 3人、リフトメーカー 3人、ジャイアント ベルト 2人、マリグナンス 2人、終わりなき絶望 2人、ソーサラー シューズ 2人、ブラスティング ワンド 2人、ロスト チャプター 2人
- うち、心の鋼 3人・ワーモグ アーマー 0人。
- オーグメントを選んでいた人数（8人中。多い順の上位12。勝率は出さない）: パンとバター 3人、精神の体現 2人、ゴアドリンク 2人、死者の集い 2人、巨人の誓い 1人、浸食 1人、巨人の勇気 1人、ソウルイーター 1人、巻き起こるインフェルノ 1人、結氷 1人、ヘビーヒッター 1人、究極進化 1人

#### スウェインに倒されたデス（deaths の killer がスウェイン）
- 全キュー 11回、うちメイヘム 2回（processed の deaths.csv と、タイムラインのある LCU の試合）。キュー別: Bot 8回、メイヘム 2回、スイフト 1回

#### 所持
- 所持（`champions_minimal` の ownership.owned。12/02 12:05 の取得）。購入日時 2026-10-12 00:28

### 選択画面の扱いと第34波の点（共通の担当メモ `brief\ctx\_common_w35.md` の行）
- 選択画面の決まり（[遠隔シート](../common/cheatsheet_ranged_26.23.md) 3-1）・買う判断・ビルドの決まりは、引用だけで、変えていません。

| 体 | 届け方（遠隔シート） | arammayhem（データ日 11/29） | 遠隔シート 3-1（11/23） | 攻略シート 6章（11/18） | デッキと値段 | 第34波の点 | ほかのプレイヤー（あなたの試合） |
|---|---|---|---|---|---|---|---|
| スウェイン（`swain`） | 近接・遠隔スキル持ち（例外。遠隔シートの名前の例外） | #47 A・49.33%・ピック率 9.39%（Rank Δ 変化なし（表示なし）） | 「取ってよい／近接・遠隔スキル持ち（例外）／スウェイン／#55 B・49.15%／8」（表の上の注: スウェインは、近接・遠隔スキル持ちと同じ扱い） | 「36（A・49.89%）／スウェイン／B／取ってよい／…／心の鋼 → 終わりなき絶望 → スピリット ビサージュ」（型B＝硬いのに削る（心の鋼型）） | 所持（値段 1575 BE / 790 RP） | TF・アーリ型の6つ（B）: **3/6**（満たさない: M3 遠くから当てるスキル（W は CD 16秒。Q 750・E 850）、M4 操作が簡単（DD 8）、M5 同じ型のビルド（0/5））／ケイトリン・アッシュの6つ（A）: 1/6（満たさない: T1・T3・T4・T5・T6） | **人数と平均**: 8人。ダメージ比率の平均 **21.2%**、被ダメ＋軽減の比率の平均 31.4%（第34波と同じ定義）。 |

- **スウェイン**: 今は **A #47**（3-1 の時点は #55 B）。3-1 では「**取ってよい**」（近接・遠隔スキル持ちの例外）。難易度は DD 8 だが、3-1 では「取ってよい」の段にある（そのまま引用）。攻略シート 6章（11/18）でも「取ってよい」で、型は **B（硬いのに削る＝心の鋼型）**。

### 取得できなかった項目（第35波・スウェイン）
- arammayhem: 試合数・地域・ランク帯（どのページにも書かれていない）。コアと完成品の表のパッチ（ページに書かれていない。第26〜31波では 26.22 の値のままとみていた）。靴とスタートの表のパッチ。
- オーグメントの効果のうち、上の表で「見つからず」の行。説明文が途中で切れているもの（「the required number of」など）は、サイトの表示のまま。
- wiki で読めなかった値は、上の wiki の節の「取得できなかった項目」にあります。

## 取得の不具合と直し方（第35波）
- arammayhem のオーグメントのページの URL は、名前のケバブ（例: jeweled-bracelet）とは限りませんでした（スタックサウルス・レックスは `stackosaurusrex`。ビルドのページのリンクで確かめて取り直した）。
- オーグメントのページの名前の前に「NEW」が付くもの（スライムタイム）で、名前とレア度が1つずれていました。`aug_w35.py` で「NEW」を外すように直しました（第30波の扱いと同じ）。
- `user_w35.py` の作りかけで、ほかのプレイヤーの勝敗の列名が重なる不具合と、デス/10分の列が participants に無い不具合を直しました（出力には影響なし。直した後に回した）。
- wiki の読み取りの一部（ジリアンなど）に、「ARAM の違いは、メイヘムでもそのまま効く」という書き方があります。これは、wiki の「メイヘムは ARAM の調整を引き継ぐ」という記述からの読みです。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとされるため、シートでは「メイヘムにもかかるかは確かではない」と書きました（上の wiki の節は、エージェントの読み取りのまま）。
- 12/2 15:4x に、利用の上限で、wiki の読み取りのエージェント5つ（スウェイン・ドレイヴン・ビクター・グレイブス・ヴェイン）と書き手2つが途中で止まりました。15:50 のリセットの後、止まったところから続けさせました。スウェイン・ドレイヴン・ビクターの読み取りは、止まる前にファイルを書き終えていて（5つの節がそろっていた）、そのまま使いました（最後の自己確認は済んでいない）。
