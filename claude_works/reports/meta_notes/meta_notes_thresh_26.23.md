# メタメモ（スレッシュのメイヘム用シート。第35波）

作成日: 2026-12-02

| 項目 | 内容 |
|---|---|
| 目的 | 12/2 の依頼「ブランドとスレッシュとオレリアン・ソルとジリアンとソナとビクターとルシアンとグレイブスとコーキとドレイヴンとヴェインとジンとカイ＝サとスウェインとのmd fileが欲しい」への調査です。12/2 のあなたの回答で、14体ともメイヘム用の1枚だけを作りました（読み手はあなた）。このファイルはスレッシュの分です |
| シート | [スレッシュ（メイヘム用）](../mayhem/cheatsheet_thresh_mayhem_26.23.md) |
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
| 2026-12-02 13:53:11 | https://arammayhem.com/build/thresh/ | 200 495,495 |
| 2026-12-02 14:53:40 | https://arammayhem.com/tier-list/ | 200 255,514 |
| 2026-12-02 14:54:27 | https://wiki.leagueoflegends.com/en-us/Thresh | 200 947,299 |
| 2026-12-02 14:54:30 | https://wiki.leagueoflegends.com/en-us/Thresh/Patch_history | 200 353,881 |
| 2026-12-02 14:54:33 | https://wiki.leagueoflegends.com/en-us/Thresh/Strategy | 200 198,385 |
| 2026-12-02 15:05:30 | https://arammayhem.com/augments/ravenous-bind/ | 200 104,219 |
| 2026-12-02 15:05:52 | https://arammayhem.com/augments/lonely-warrior/ | 200 96,847 |

- 読み取り（第33・34波のスクリプトを、このセッションの作業フォルダに写して使った）
  - arammayhem のビルド: `aram_only.py`（中身は `sites_parse.aram()`）。オーグメント・コンボ欄・スキル・スタート・靴・コア・完成品。
  - arammayhem のオーグメントの説明文: `aug_w35.py`（新しく書いた。「← Back to Augments 名前 レア度 説明 Last updated」の並び）。
  - wiki: `wiki_text.py` で本文をテキストにし、1体に1つのエージェントが読んだ（指示書 `wiki_brief_w35.md`。WebFetch は使っていない）。
  - メイヘムの調整: `mayhem_overrides.py`（ARAM: Mayhem のページの List of mode overrides と、Module:ChampionData の aram の値）。
  - Data Dragon: 第24波の DD のまとめ（16.23.1。`digest\dd\Thresh.md`・`_items.md`）。
  - あなたの試合: `user_w35.py`（user_w30.py を14体に広げた）。ほかのプレイヤーは、リメイクを除いたあなたのメイヘムの試合で数えた（第34波と同じ定義）。processed だけで第34波のシートの値（ほかのプレイヤーの人数・平均、スレッシュ・スウェインのあなたの値）が出ることを、自己テストで確かめた（`digest\user\_selftest.md`）。

## 結果（第35波）

### arammayhem: ティアリスト（データ日の確かめ）
- 12/2 14:53 の取り直し: 「Updated for Patch 26.23 · Data updated: 2026-11-29」。第34波の取得（13:03）の見出しも「Updated for Patch 26.23 · Data updated: 2026-11-29」で、同じでした。
- スレッシュ（Thresh）: Tier A・順位の動き▲1・勝率 51.05%・クラス Support（ティアリストのページ）

### arammayhem: スレッシュ（26.23・データ日 2026-11-29。スクリプトで取得）
- **見出し**: A・#27（Rank Δ ▲1）・勝率 51.05%・ピック率 7.25%
- **オーグメント**（ページ上の評価・順位 / 全体の評価・順位 / 出現率）
  - プリズム: 大巨人 S-#6 / S#15 / 12.77%、巨人の勇気 A-#25 / A-#84 / 9.32%、巨人の誓い B+#28 / B+#91 / 6.69%、超特大の雪玉！ A#19 / A#59 / 6.11%、狂気の化学者 S-#7 / S-#16 / 5.64%、冷酷な一撃 B+#32 / B+#99 / 5.30%
  - ゴールド: アーマーインパクト S-#11 / S-#19 / 19.29%、タンクエンジン S#5 / S#7 / 18.25%、ステッドファスター A#22 / A#62 / 13.36%、クエスト: 覚悟を決めろ S-#9 / S-#17 / 12.26%、聖体 A#20 / A#51 / 9.45%、貪欲な束縛 A#24 / A#67 / 6.89%
  - シルバー: ヘビーヒッター S#3 / S-#23 / 10.83%、要塞化 A-#24 / A-#70 / 9.67%、ミスティックガード B+#32 / B+#105 / 6.52%、叩きまくれ A-#22 / A#66 / 6.05%、猛火 アップグレード S-#6 / A+#33 / 5.31%、孤独な武人 A-#25 / A-#74 / 4.99%
- **コンボ欄**（1件。説明は英語の原文）: Cruelty（C・Trap）「Q pulls enemies out of Cruelty's area. Bad synergy.」
- **スキル**（最大にする順。ピック率 / 勝率）: Q＞E＞W 39.11% / 46.24%、Q＞W＞E 25.61% / 45.90%、E＞Q＞W 12.96% / 46.04%
- **スタート**（ピック率 / 勝率）: クロース アーマー → チェイン ベスト 2.99% / 62.97%、ガーディアン ホーン → 女神の涙 1.72% / 56.67%、クロース アーマー 0.50% / 62.90%、ジャイアント ベルト → 女神の涙 6.57% / 52.62%、チェイン ベスト 0.39% / 59.91%
- **靴**: マーキュリー ブーツ 35.53% / 50.58%、プレート スチールキャップ 12.72% / 52.09%、アイオニア ブーツ 4.59% / 52.24%
- **コア上位5**: 心の鋼 → ワーモグ アーマー → 終わりなき絶望（11.14% / 46.39%）、心の鋼 → 冬の訪れ → ワーモグ アーマー（6.67% / 46.06%）、心の鋼 → 終わりなき絶望 → ワーモグ アーマー（6.08% / 48.10%）、心の鋼 → ワーモグ アーマー → ソーンメイル（4.35% / 43.76%）、心の鋼 → 冬の訪れ → 終わりなき絶望（4.33% / 45.42%）
- **完成品の上位5**: 心の鋼（86.47% / 45.67%）、ワーモグ アーマー（60.67% / 47.19%）、終わりなき絶望（48.36% / 45.82%）、フィンブルウィンター（33.75% / 46.96%）、ソーンメイル（32.15% / 43.13%）
- **ページの履歴**（Stats history のスナップショット。日付はスナップショットの日。48件のうち 11/10 以降）

| スナップショット | パッチ | Tier・順位 | 勝率 | ピック率 |
|---|---|---|---|---|
| 2026-11-10 | 26.22 | A・#30 | 51.22% | 6.83% |
| 2026-11-12 | 26.22 | A・#30 | 51.21% | 6.87% |
| 2026-11-13 | 26.22 | A・#31 | 51.24% | 6.86% |
| 2026-11-14 | 26.22 | A・#31 | 51.21% | 6.90% |
| 2026-11-15 | 26.22 | A・#29 | 51.19% | 6.96% |
| 2026-11-16 | 26.22 | A・#30 | 51.19% | 6.99% |
| 2026-11-17 | 26.22 | A・#32 | 51.16% | 7.03% |
| 2026-11-18 | 26.22 | A・#32 | 51.13% | 7.07% |
| 2026-11-19 | 26.22 | A・#32 | 51.13% | 7.10% |
| 2026-11-20 | 26.22 | A・#27 | 51.36% | 7.39% |
| 2026-11-21 | 26.23 | A・#32 | 50.64% | 7.12% |
| 2026-11-23 | 26.23 | A・#33 | 50.53% | 7.03% |
| 2026-11-24 | 26.23 | A・#34 | 50.50% | 6.99% |
| 2026-11-25 | 26.23 | A・#33 | 50.61% | 7.00% |
| 2026-11-27 | 26.23 | A・#28 | 50.83% | 7.11% |
| 2026-11-28 | 26.23 | A・#28 | 50.91% | 7.15% |
| 2026-11-29 | 26.23 | A・#28 | 50.98% | 7.20% |
| 2026-11-30 | 26.23 | A・#27 | 51.05% | 7.25% |
- スナップショットの日付は、データ日の翌日とみられます（第30波と同じ見方。推測）。

### arammayhem: オーグメントの効果（スレッシュのページに出た18個）
- 出どころ: 第35波（今回取った説明文）、第34波（オーグメントの8ページ。12/2 13時台）、第30波（12ページ。11/30）、第3波（[メタメモ](meta_notes_26.23.md)の「### オーグメントの効果（arammayhem の説明文）」。全体の Tier・順位は 11/19 時点）。どれも英語の説明文のまま（第3波の表は、その表の書き方のまま）。
- オーグメントの勝率は載せない（Riot の開発者ポリシー）。

| レア度 | 日本語名 | 英語名 | ページ上の評価・順位 / 全体の評価・順位 / 出現率 | 説明文（出どころ） |
|---|---|---|---|---|
| プリズム | 大巨人 | Goliath | S-#6 / S#15 / 12.77% | 第3波の表（下） |
| プリズム | 巨人の勇気 | Courage of the Colossus | A-#25 / A-#84 / 9.32% | 第3波の表（下） |
| プリズム | 巨人の誓い | Titan's Resolve | B+#28 / B+#91 / 6.69% | 第3波の表（下） |
| プリズム | 超特大の雪玉！ | Biggest Snowball Ever | A#19 / A#59 / 6.11% | 第3波の表（下） |
| プリズム | 狂気の化学者 | Mad Scientist | S-#7 / S-#16 / 5.64% | 第3波の表（下） |
| プリズム | 冷酷な一撃 | Cruelty | B+#32 / B+#99 / 5.3% | 第3波の表（下） |
| ゴールド | アーマーインパクト | Armored Impact | S-#11 / S-#19 / 19.29% | 第3波の表（下） |
| ゴールド | タンクエンジン | Tank Engine | S#5 / S#7 / 18.25% | 第3波の表（下） |
| ゴールド | ステッドファスター | Steadfaster Presence | A#22 / A#62 / 13.36% | Gain bonus Armor, Magic Resist, and Tenacity. This bonus increases when you're below 40% maximum Health.（第30波。更新 Nov 29, 2026） |
| ゴールド | クエスト: 覚悟を決めろ | Quest: Steel Your Heart | S-#9 / S-#17 / 12.26% | 第3波の表（下） |
| ゴールド | 聖体 | Celestial Body | A#20 / A#51 / 9.45% | 第3波の表（下） |
| ゴールド | 貪欲な束縛 | Ravenous Bind | A#24 / A#67 / 6.89% | Immobilizing or Grounding enemy champions with your chosen ability deals extra damage and heals you. Changed in patch 26.22 The base healing increases from 50–200 to 75–300, based on champion level. The bonus-health scaling increases from 10% to 12%. Official 26.22 notes（第35波。サイトの全体 A #99・ピック率 16.60%・更新 Nov 30, 2026） |
| シルバー | ヘビーヒッター | Heavy Hitter | S#3 / S-#23 / 10.83% | 第3波の表（下） |
| シルバー | 要塞化 | Fortified | A-#24 / A-#70 / 9.67% | Gain 20 Armor, then increase your bonus Armor by 25%.（第30波。更新 Nov 29, 2026） |
| シルバー | ミスティックガード | Mystic Guard | B+#32 / B+#105 / 6.52% | Gain 20 Magic Resist, then increase your bonus Magic Resist by 25%.（第30波。更新 Nov 29, 2026） |
| シルバー | 叩きまくれ | Slap Around | A-#22 / A#66 / 6.05% | 第3波の表（下） |
| シルバー | 猛火 アップグレード | Upgrade Immolate | S-#6 / A+#33 / 5.31% | 第3波の表（下） |
| シルバー | 孤独な武人 | Lonely Warrior | A-#25 / A-#74 / 4.99% | Gain Armor, Magic Resistance, and Attack Speed for every enemy Champion around you.（第35波。サイトの全体 A- #110・ピック率 17.17%・更新 Nov 30, 2026） |

**第3波の表から写した行**（行をそのまま。全体の Tier・順位は 11/19 時点）

| 日本語名 | 英語名 | レア度 | 全体 Tier・順位 | 効果（原文） | 変更 |
|---|---|---|---|---|---|
| 大巨人 | Goliath | プリズム | S #17 | Grants 35% bonus health, 15% adaptive force, and 50% increased size. |  |
| 巨人の勇気 | Courage of the Colossus | プリズム | B+ #124 | Immobilizing or grounding an enemy champion grants a shield for 3 seconds that absorbs 100 to 300 (+ 5% maximum health) damage (5 second cooldown per cast instance). Shields can stack between multiple triggers of this effect, though not refreshing the duration of previous shields. |  |
| 巨人の誓い | Titan's Resolve | プリズム | B+ #136 | Gain stacks when taking or dealing damage. For every the required number of stacks, gain Adaptive Force, Armor, Magic Resist, Size, and Tenacity. Changed in patch 26.22 The Juggernauting stacks needed for each gain of Adaptive Force, Armor, Magic Resist, Size and Tenacity drop from 10 to 7. | 26.22 強化 |
| 超特大の雪玉！ | Biggest Snowball Ever | プリズム | A #78 | Upgrades your Mark into a massive snowball, empowering it with an increased size radius and the ability to pass through non-champions. The snowball additionally explodes upon impact of the target hit to deal 200 to 350 (+ 100% bonus AD) (+ 60% AP) magic damage to all nearby enemies, knock them up for 0.75 seconds, and slow them by 20% for 2 seconds. Additionally, your Mark cooldown is reduced equivalent to 100 ability haste. If Mark is not equipped, the summoner spell in the slot not occupied by Flash is replaced with Mark. Non-champions hit are stunned for 1.25 seconds. |  |
| 狂気の化学者 | Mad Scientist | プリズム | S #18 | Upon acquiring this augment and each time you respawn, gain either 30% adaptive force, 20% bonus health, and 40% increased size or 70 ability haste, 40% bonus movement speed, and 40% reduced size. |  |
| 冷酷な一撃 | Cruelty | プリズム | B+ #144 | Immobilizing or grounding an enemy champion summons a comet above them that lands at their current location after 1 second, dealing 50 to 150 (+ 40% AP) (+ 4% of your maximum health) magic damage to enemies within the area (6 second cooldown per target per cast instance). |  |
| アーマーインパクト | Armored Impact | ゴールド | S- #26 | Using an Ability causes your next Attack to deal additional damage based on your Armor. | 26.22 弱体化 |
| タンクエンジン | Tank Engine | ゴールド | S #12 | Scoring a champion takedown generates a stack, stacking infinitely. For each stack, increase your maximum health and size by 5%. Lose 65% of stacks on death. |  |
| 覚悟を決めろ | Quest: Steel Your Heart | ゴールド | S- #23 | Quest: Obtain Heartsteel and accumulate over 300 bonus health from Colossal Consumption. Reward: Upon completing your Quest, increase the bonus health gained from Heartsteel Colossal Consumption by 200%. |  |
| 聖体 | Celestial Body | ゴールド | A+ #65 | Gain 1250 bonus health, but reduce your damage output by 10%. |  |
| ヘビーヒッター | Heavy Hitter | シルバー | S- #24 | Basic attacks deal bonus physical damage equal to 3.5% of your maximum health. |  |
| 叩きまくれ | Slap Around | シルバー | A- #102 | Immobilizing or grounding an enemy champion grants you 10 adaptive force, stacking infinitely (5 second cooldown per cast instance). Lose 50% of stacks on death. |  |
| 猛火 アップグレード | Upgrade Immolate | シルバー | S- #42 | Hollow Radiance and Sunfire Aegis grant 12 gold for each target affected by their Immolate. Also gain 250 gold. |  |

**同じ節の「wiki で補った数値」から写したもの**

| オーグメント | wiki の値 | arammayhem の説明文との違い |
|---|---|---|
| 巨人の誓い | 7スタックごとに、攻撃力15〜45か魔力25〜75、物理・魔法防御5〜10、サイズ10%、行動妨害耐性8%（上限は記載なし） | 説明文は数値なし |
| 聖体 | 体力 +1500、与ダメージ −10%（V26.05 で 1250 から増加） | **説明文は +1250**。食い違い |
| 巨人の勇気 | シールド 150〜450（＋最大体力の4%）（V26.05 で増加） | **説明文は 100〜300（＋5%）**。食い違い |
| 猛火 アップグレード | 対象1体につき 12G（V26.05 で 10 から増加）＋250G | 同じ |

### arammayhem: コンボ欄
- Cruelty（C・Trap）: 「Q pulls enemies out of Cruelty's area. Bad synergy.」

### メイヘムの調整（wiki。第34波の保存（12/2 13:12）を使い回した）
- 出典: [ARAM: Mayhem](https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem) の「List of mode overrides」と、Module:ChampionData の aram の値（`mayhem_overrides.py`）。
- メイヘムの調整＝ARAM の調整に、メイヘムの上乗せを重ねたもの。メイヘムの表の「changed to X from Y」の Y は ARAM の値（X がメイヘムでの値）。

| チャンプ | ARAM の調整（Module の aram） | メイヘムの表（原文） | wiki の Last changed（Module） |
|---|---|---|---|
| スレッシュ（Thresh） | 受けるダメージ +5% | 全般: Special modifiers * Damage received changed to 0% from +5%.<br>スキル: I（Thresh） * Stacks per soul increased to 3 from 2. W（Thresh） * Cooldown changed to 19 to 15 seconds. | V26.22 |
- wiki のページの編集者の注記（原文）: 「In the table below, assume the fork date of the in-game table to be 25.17, per the latest observations」。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとみられ、今の ARAM の値と同じとは限りません（第30波と同じ）。
- 同じページの「Health relic」の行（原文の要約）: 範囲の回復は、減った体力の22%（通常は16%）。マナの回復も、減ったマナの22%（通常は16%）（第30波と同じ）。

### wiki: ARAM の調整の元のデータ（Module:MapChanges/data/aram。第34波の保存）
```
["Thresh I"] = [=[
    * Stacks per soul changed to 2.
    ]=],
```

### Data Dragon 16.23.1: スキル説明とヒント（第24波の DD のまとめ）

#### スレッシュ（Thresh・id Thresh・key 412）

- 称号: 縛鎖の看守 / タグ: Support, Tank / 難易度: 7 / リソース: マナ
- P 魂の束縛（Damnation）: 近くで倒れた敵の魂を集め、物理防御と魔力を永続的に獲得する。
- Q 死の宣告（Death Sentence）: CD 19/16.5/14/11.5/9 / 射程 1075 / コスト 70 / 敵に鎖を投げ、命中した対象をそばに引き寄せる。もう一度発動すると、つないだ鎖をたぐって対象まで移動する。
- W 嘆きの魂灯（Dark Passage）: CD 21/20/19/18/17 / 射程 950 / コスト 50/55/60/65/70 / ランタンを投げて、その周囲にいる味方チャンピオンにシールドを付与する。ランタンをクリックした味方チャンピオンは、スレッシュの元に素早く移動できる。
- E 絶望の鎖（Flay）: CD 13/12.25/11.5/10.75/10 / 射程 500 / コスト 60/65/70/75/80 / 前回の通常攻撃から経過した時間に応じて次の通常攻撃が強化される。発動すると鎖を投げ、範囲内の敵ユニットを鎖が投げられた方向へ弾き飛ばす。
- R 魂の牢獄（The Box）: CD 120/100/80 / 射程 450 / コスト 100 / 牢獄の壁を出現させる。壁を壊した者にダメージを与えスロウ効果を付与する。
- allytips（味方向け）:
  - スレッシュのランタンを使用する際は、コミュニケーションが鍵。どんな場面で使うつもりか、チームメイトに伝えておこう。
  - 「死の宣告」と「絶望の鎖」は組み合わせて使うと効果的。状況に応じて使う順番を考えよう。
  - 自分で倒したユニット以外の魂も回収できる。多くの敵が倒れそうな位置に待機すれば、魂を効率よく回収できる。
- enemytips（敵向け）:
  - 「死の宣告」は発動に若干時間がかかる。予備動作が始まったら、すかさず回避アクションを取ろう。
  - 「魂の牢獄」の壁を意図的に壊して、重要な味方を無傷で通過させる戦術も有効。
  - スレッシュは魂を集めなければ防御力とダメージが上がらない。魂を回収しにきたところを狙って攻撃しよう。

### Data Dragon 16.23.1: アイテムの説明（スレッシュの表と、あなたの最終ビルド、ほかのプレイヤーの最終ビルドに出たもの。SR の行）
- 出典: 第24波の DD のまとめ（`_items.md`。HTML を除いた説明）。値が空になっている所は、DD の説明文に数値が入っていないものです。

- **心の鋼**（Heartsteel・3084・3000G）: 体力900 基本体力自動回復100% 巨人の食欲 対象ごとに(0秒) 数秒間、敵チャンピオンの近くにいると、その対象に行う次の通常攻撃が70 + 最大体力の6%の追加物理ダメージを与え、自身は最大体力がそのダメージの10%増加する。 ゴライアス 最大体力1000ごとに、サイズが3%増加する(最大30%)。
- **ワーモグ アーマー**（Warmog's Armor・3083・3100G）: 体力1000 基本体力自動回復100% ワーモグの心臓 自身の増加体力が2000以上で、8秒間ダメージを受けずにいると、毎秒0の体力を回復する。 ワーモグの活力 自身のアイテム体力の12%にあたる追加体力を獲得する(0)。
- **終わりなき絶望**（Unending Despair・2502・2800G）: 体力400 物理防御 50 スキルヘイスト15 苦辛 チャンピオンとの戦闘中は、4秒ごとに周囲の敵チャンピオンに魔法ダメージを与え、与えたダメージの250%にあたる体力を回復する。
- **冬の訪れ**（Winter's Approach・3119・2400G）: 体力550 マナ500 スキルヘイスト15 畏怖 0の体力を獲得する。 マナフロー (8秒、最大4チャージ) 通常攻撃とスキルが命中すると最大マナが3(チャンピオンに対しては2倍)増加する。 最大マナが360になると、「フィンブルウィンター」に変化する。
- **ソーンメイル**（Thornmail・3075・2450G）: 体力150 物理防御 75 棘 通常攻撃を受けると、攻撃者に魔法ダメージを与え、対象がチャンピオンだった場合は、3秒間40%の「負傷」を付与する。
- **フィンブルウィンター**: 見つからず（`_items.md` の SR の行に無い）
- **マーキュリー ブーツ**（Mercury's Treads・3111・1250G）: 魔法防御20 移動速度45 行動妨害耐性30%
- **プレート スチールキャップ**（Plated Steelcaps・3047・1200G）: 物理防御 25 移動速度45 プレート 通常攻撃で受けるダメージを10%軽減する。
- **アイオニア ブーツ**（Ionian Boots of Lucidity・3158・900G）: スキルヘイスト10 移動速度45 アイオニアン・インサイト 10のサモナースペルヘイストを獲得する。
- **クロース アーマー**（Cloth Armor・1029・300G）: 物理防御 15
- **チェイン ベスト**（Chain Vest・1031・800G）: 物理防御 40
- **ガーディアン ホーン**（Guardian's Horn・2051・950G）: 体力150 治癒: 5秒ごとに20の体力を回復する。屈強: チャンピオンによる通常攻撃とスキルのダメージを15低減する(継続ダメージスキルに対しては効果が25%)。
- **女神の涙**（Tear of the Goddess・3070・400G）: マナ240 マナフロー (8秒、最大4チャージ) スキルが命中すると最大マナが3(相手がチャンピオンの場合は2倍)増加する。最大360。 手助け 通常攻撃がミニオンに5の物理ダメージを追加で与える。
- **ジャイアント ベルト**（Giant's Belt・1011・900G）: 体力350
- **詰め替えポーション**（Refillable Potion・2031・150G）: 発動効果(チャージ2回) 体力を12秒間かけて100回復する。 ショップを訪れるとチャージが補充される。
- **ケイニック ルーケルン**（Kaenic Rookern・2504・2900G）: 体力400 魔法防御80 基本体力自動回復100% メイジベイン 15秒間魔法ダメージを受けずにいると、魔法ダメージを防ぐシールドを獲得する。
- **キンドルジェム**（Kindlegem・3067・800G）: 体力200 スキルヘイスト10
- **タイタン ハイドラ**（Titanic Hydra・3748・3300G）: 攻撃力40 体力600 なぎ払い 通常攻撃時に通常攻撃時効果で対象の背後にいる敵に物理ダメージを与える。 巨大な三日月 次の「なぎ払い」が強化されて追加物理ダメージ 通常攻撃時効果を与え、対象の背後にいる敵に追加物理ダメージを与える。
- **覇王のブラッドメイル**（Overlord's Bloodmail・2501・3300G）: 攻撃力40 体力550 暴君 増加体力の2.5%を攻撃力として獲得する。 報復 減少体力の割合に応じて、攻撃力が最大10%まで増加する。
- **ホロウ レディアンス**（Hollow Radiance・6664・2800G）: 体力400 魔法防御40 スキルヘイスト10 基本体力自動回復100% 猛火 ダメージを受けるか与えると、3秒間、周囲の敵に毎秒魔法ダメージを与える。 荒涼 敵をキルすると、その周囲に魔法ダメージを与える。
- **体力ポーション**（Health Potion・2003・50G）: 使用 体力を15秒間かけて120回復する。

**材料（Data Dragon 16.23.1 の item.json の `from`。コアに出た完成品）**

- 心の鋼（3,000G） ＝ ジャイアント ベルト ＋ クリスタル ブレーサー ＋ ジャイアント ベルト
- ワーモグ アーマー（3,100G） ＝ ジャイアント ベルト ＋ ジャイアント ベルト ＋ クリスタル ブレーサー
- 終わりなき絶望（2,800G） ＝ チェイン ベスト ＋ キンドルジェム ＋ ルビー クリスタル
- 冬の訪れ（2,400G） ＝ 女神の涙 ＋ ジャイアント ベルト ＋ キンドルジェム
- ソーンメイル（2,450G） ＝ ブランブル ベスト ＋ チェイン ベスト ＋ ルビー クリスタル

### wiki: スレッシュ（エージェントの読み取り。`research\thresh_wiki.md` をそのまま入れた）
#### wiki: スレッシュのスキル（情報欄の「Last changed」は V26.22）
- 出典: LoL wiki（英語版）の `Thresh`・`Thresh/Patch_history`・`Thresh/Strategy` です。2026-12-02 14:54:27〜14:54:33 にスクリプトで保存した HTML を、本文だけのテキストにしたもの（14:56 作成）を読みました。
- 版: Thresh が oldid=4069892、Patch history が oldid=4092064、Strategy が oldid=3841262 です。
- ページの最終編集（HTML の「This page was last edited on …」）: Thresh は 2026-09-29 11:21、Patch history は 2026-11-03 21:23 です。
- 照合に使ったもの: DD は `SP\digest\dd\Thresh.md` です。メイヘムの値だけ、`SP\digest\mayhem_overrides.md` から引きました（ページの外の値なので、その印を付けます）。アイテム・ルーンの有無だけ、リポジトリの Data Dragon 16.23.1（item.json・runesReforged.json）で見ました。
- 「Last changed」の照合: 情報欄の V26.22 は、変更履歴のいちばん新しい行（V26.22）と一致します。`mayhem_overrides.md` の「wiki の Last changed（Module）」の V26.22 とも一致します。
- 名前の注: スキルの日本語名は DD のものです。Q の再発動「Deathly Leap」と、ほかのチャンピオンのスキル名（Leap Strike・Shunpo・Safeguard・Void Shift・Wind Wall・Zenith Blade など）は、対応表に無いので英語のままです（日本語名見つからず）。
- HTML で足したもの: テキストの変換で、欄の値の吹き出し（「Estimated」＝推定の値 など）と、注の「(unexpected)」「(bug)」の印が落ちていました。HTML で確かめて足しました。

- **パッシブ**（Damnation）:
  - 日本語名: 魂の束縛（DD）。
  - 欄の値: 効果範囲（EFFECT RADIUS）1900 です。何の範囲かは書かれていません（吹き出しも無し）。1か所だけ。
  - 物理防御の成長: レベルが上がっても、物理防御は増えません。原文「Thresh's armor does not increase through growth (per level).」
  - 成長の照合: 基本ステータスの「AR 33+0」と一致します。
  - 魂を落とす相手: 近くで死んだ敵チャンピオン・大型ミニオン・大型モンスターです。魂は8秒残ります。原文「Enemy champions, large minions and large monsters that die near Thresh drop a Soul for 8 seconds.」
  - 8秒の照合: 説明文と V4.4「Soul duration reduced to 8 seconds from 14.」で一致します。
  - エピックモンスター: 魂を2つ落とします。照合: 説明文と V6.13「New Effect: Epic monsters drop 2 souls.」で一致します。
  - 小さいミニオン・モンスター: 魂を落とす確率は、説明文では 33.3% です。注では「starts at 33%」です（両方を記録）。
  - 確率の調整: SR では、落ちた数に合わせて確率が上下します。原文「The probability for souls dropping from small minions and monsters on Summoner's Rift starts at 33% but adjusts dynamically to match the expected quota of souls dropped (lowers if above, rises if below, remains if even).」集めた数は、調整に数えません。
  - ARAM での確率: 注は「on Summoner's Rift」と書くだけです。ARAM での扱いは記載なし。
  - ヌヌ＆ウィルンプ: 原文「Nunu & Willump drop a soul each.」（2人が1つずつ落とす）。
  - 集め方: スレッシュの近くか、置いたランタン（W）の近くの魂を、自動で集めます。原文「Thresh automatically collects Souls near him or a placed Dark Passage.」
  - 集める範囲: 「near」の数値は、見つからず。
  - 魂の視界: 魂は、小さい範囲の視界を出します。味方には見えます。敵には、敵のチームがスレッシュを見ているときだけ見えます。
  - スタックの効果: 1スタックごとに、魔力 +1 と 増加物理防御 +1 です。原文「For each stack, Thresh gains 1 ability power and 1 bonus armor.」
  - スタックの効果の照合: V12.9「Bonus armor per soul increased to 1 from 0.75.」「Ability power per soul increased to 1 from 0.75.」と一致します。
  - 魔法防御: 魂では増えません。魂で増えるのは、物理防御と魔力です（ページも DD も同じ）。魔法防御は、レベルで増えます（30＋1.55）。
  - 魂1つあたりのスタック（ARAM）: 2です。原文（ARAM differences）「Stacks per soul changed to 2.」
  - ARAM の照合: V6.12（Howling Abyss）「Each collected soul counts as 2 from 1.」と一致します。
  - 魂1つあたりのスタック（SR）: 値を直接書いた文は、見つからず。1とみられます（推測）。
  - 魂1つあたりのスタック（メイヘム）: ページに記載なし。ページの外（`mayhem_overrides.md` のメイヘムの表）は「Stacks per soul increased to 3 from 2.」です。
  - 魂1つで増える魔力と物理防御（計算）: ARAM は魔力 +2・物理防御 +2 です。メイヘムは、ページの外の3を使うと、魔力 +3・物理防御 +3 です。
  - W・E への効き方: W のシールドと E の追加ダメージは「per Soul collected」（集めた魂1つごと）と書かれています。ARAM・メイヘムで、これが1スタックごとか、魂1つごとかは、書かれていません（見つからず）。
  - 手がかり: V6.12 の文は「counts as 2」（2つ分に数える）です。魂の数そのものが2倍に数えられ、W・E にも効く読みになります（推測）。
  - ほかのモード（使わない）: Nexus Blitz は2、Ultra Rapid Fire は3、Arena は1ラウンドごとに 11.25 スタックです。
  - 上限: ありません。原文（Trivia）「In Thresh's case, Damnation infinitely stacks his ability power and armor, Dark Passage's shield strength, and Flay's passive bonus damage.」
  - 照準: 「Passive」。対象: 「Self」。

- **Q**（Death Sentence）:
  - 日本語名: 死の宣告（DD）。再発動は「Deathly Leap」です（日本語名見つからず）。
  - 欄の値: コスト 70 マナ。CD 19/16.5/14/11.5/9 秒（吹き出し「Starts on-cast」＝使った時点から）。詠唱 0.5（吹き出し「Initial cast」）・None（「Recast」＝再発動は詠唱なし）。
  - 欄の値（続き）: 射程 1100（Centered range）・1040（Edge range）。範囲 Global（吹き出し「For the stun and pulling」）・3000（「For being able to cast Deathly Leap; estimated」）。幅 140（Edge range）。速さ 1900（「Missile speed」）・1400（「Dash speed, estimated」）。
  - CD の照合: 欄、パッチ履歴ページの吹き出し「COOLDOWN: 19 / 16.5 / 14 / 11.5 / 9」、V13.4「Cooldown reduced to 19 / 16.5 / 14 / 11.5 / 9 seconds from 19 / 17 / 15 / 13 / 11.」、DD で一致します。
  - コストの照合: 欄、V9.4「Mana cost increased to 70 from 60.」、DD の 70 で一致します。
  - 射程: 1か所だけ（欄）。DD は 1075 です（下の「DD との違い」）。
  - 1か所だけ（欄）の値: 幅 140、速さ 1900・1400、詠唱 0.5。
  - 飛んでいる間: スレッシュは動けず、攻撃もできません。原文「becoming unable to move or attack while it is in flight.」
  - 当たったとき: 最初に当たった敵に、魔法ダメージを与えます。1.5秒のスタンと、真の視界（True sight）を付けます。0.4秒の打ち上げ（airborne）も付けます。原文「The scythe catches the first enemy hit to deal magic damage, stun and reveal them for 1.5 seconds, and render them airborne for 0.4 seconds, as well as reduce Death Sentence's current cooldown by 2 seconds.」
  - 0.4秒: HTML の吹き出しは「Estimated」（推定の値）です。
  - ダメージ: 100/150/200/250/300 (+90% AP) の魔法ダメージです。照合: 説明文と V13.4「Base damage increased to 100 / 150 / 200 / 250 / 300 from 100 / 145 / 190 / 235 / 280.」「AP ratio increased to 90% AP from 80% AP.」で一致します。
  - スタン 1.5秒: 1か所だけ（説明文）。行動妨害耐性（Tenacity）で短くなります（注）。
  - CD の短縮: 当てると、今の CD が2秒短くなります。照合: 説明文と V13.7「Cooldown refund reduced to 2 seconds from 3.」で一致します。
  - Shackled（印）: 当てた相手に1.5秒付きます。その間、スレッシュは通常攻撃ができません。スレッシュ自身も、1秒間 20% のスロウを受けます。原文「Thresh will also mark the target Shackled for 1.5 seconds, during which he is unable to declare basic attacks, and is slowed by 20% for 1 second.」
  - 印の照合: 1.5秒は、説明文と注「the mark will always persist for 1.5 seconds」で一致します。自分へのスロウ（20%・1秒）は1か所だけ。
  - 引き寄せ: スタンの間に、鎖を2回たぐります。0.1秒後と、その0.6秒後です。たぐるたびに、相手を少し引き寄せます。原文「While the target is stunned, Thresh tugs his hook towards him twice, once after a 0.1-second delay and again 0.6 seconds after that. With each tug, the target is pulled a short distance towards Thresh.」
  - 引き寄せの時間の照合: 注「The first tug occurs after the 0.1-second delay, while the second tug occurs after 0.7 seconds of the target being stunned (or 0.6 seconds from the end of the initial delay).」と一致します。HTML の吹き出しは、0.1秒が「Estimated」、0.6秒が「Estimated, starting from the end of the initial delay」です。
  - 引き寄せの距離: 「a short distance」だけです。数値は見つからず。
  - 引き寄せの性質: 打ち上げではない移動（non-airborne displacement）です。スタンが付かないと、たぐりません。近すぎると、引き寄せません。Deathly Leap を使うと、たぐるのをやめます。
  - 無効の相手への引き寄せ: 移動妨害無効・行動妨害無効でも、たぐりの移動は止まりません。原文「These displacements will not be resisted by displacement immunity or crowd control immunity.」
  - その印: wiki はこの文に「(unexpected)」（吹き出し「This does not match expectations.」）と付けています（HTML で確認）。
  - 最初の打ち上げ: 1回目のたぐりの移動が妨げられると、消えます。
  - 再発動の条件: 敵に当てて0.5秒たつと使えます。ミニオン・モンスターなら、すぐ使えます。印（Shackled）がある間だけです。原文「After 0.5 seconds of hitting an enemy, or instantly after hitting a minion or monster, Thresh can recast the ability while the target is Shackled.」1か所だけ。
  - 再発動（Deathly Leap）: たぐるのをやめて、印の付いた敵へダッシュします。着くと、また攻撃できます。原文「Thresh stops tugging his hook and dashes to the Shackled enemy, becoming able to attack again upon arrival.」
  - ダッシュ中のスキル: W と E を使えます。原文「He can cast Dark Passage and Flay during the dash.」
  - ダッシュの追い方: 相手が動くと追います。相手が遠すぎるか、2000 より遠くへ動くと、相手の前の位置へダッシュします。2000 の吹き出しは「Estimated」です。
  - 再発動の最大距離: 約3000 です。照合: 欄の 3000（推定）と、注「Deathly Leap has a maximum cast range of ~3000 units.」で一致します。
  - 3000 より離れたとき: 再発動はできますが、ダッシュは起きません。wiki はこの文に「(bug)」（吹き出し「This is not intended.」）と付けています（HTML で確認）。
  - 再発動できないとき: 釘付け（grounded）と スネア（rooted）の間です。相手がターゲット不可でも、再発動できます。
  - 効かない相手: 移動妨害無効・行動妨害無効の敵には、スタンが付きません。ただし、印は付き、再発動もできます（マルザハール の Void Shift は例外）。
  - スペルシールド: Q の効果をすべて防ぎます。印と CD の短縮も防ぎます。
  - クレンズ: 浄化（cleansing）の効果で、印が消えます。原文「the mark will always persist for 1.5 seconds, unless the target uses a cleansing effect, in which case the mark is removed.」
  - スレッシュが死んだとき: スタンは続きます。たぐりは起きません。
  - 視界: 真の視界は、終わってから0.05秒残ります。
  - 撃つ位置: 詠唱の終わりにいる場所から撃ちます。
  - 向き: 詠唱が終わるまで、狙う方向を向きません。原文「This prevents the enemy from knowing where exactly Thresh is aiming at before the cast animation is complete.」
  - on-cast の効果: 詠唱の始めと終わりに1回ずつ発動します（例: Spellblade（日本語名見つからず））。Deathly Leap で3回目もありえます。
  - 詠唱中にできること: 攻撃・スキル・移動はできません。アイテムは シュレリアの戦歌・妖夢の霊剣・ランデュイン オーメン だけ使えます。
  - 詠唱中のサモナースペル: バリア・クラリティ・クレンズ・イグゾースト・ゴースト・ヒール・イグナイト・スマイト は使えます。フラッシュ・テレポート・リコール・Hexflash（日本語名見つからず）は使えません。
  - 防がれ方: スペルシールドで防がれます。投射物として止められます（吹き出し「This ability will be intercepted by Yasuo's Wind Wall, Braum's Unbreakable, Samira's Blade Whirl, and Mel's Rebuttal.」）。
  - 防がれ方（続き）: 釘付けとの関係は「See Notes」です。ダッシュは、移動妨害とノックダウンで止まります（Knockdown「Interrupted」）。
  - ダメージの種類: 「Ability damage」の魔法です。照準は「Direction」と「Auto」です。

- **W**（Dark Passage）:
  - 日本語名: 嘆きの魂灯（DD）。
  - 欄の値: コスト 50/55/60/65/70 マナ。CD 21/20/19/18/17 秒。詠唱 none。射程（TARGET RANGE）950（Centered range）。
  - 欄の値（続き）: 範囲 350（吹き出し「Shield granting radius」）・150（「Lantern pickup radius, radius and range behavior pending for test」）。つながる範囲（TETHER RADIUS）1500（Centered range）。
  - CD の照合: 欄、ページの吹き出し「COOLDOWN: 21 / 20 / 19 / 18 / 17」、V13.4「Cooldown reduced to 21 / 20 / 19 / 18 / 17 seconds from 22 / 20.5 / 19 / 17.5 / 16.」、DD で一致します。
  - メイヘムの CD（ページの外）: `mayhem_overrides.md` のメイヘムの表は「Cooldown changed to 19 to 15 seconds.」です。チャンプのページには、この値はありません。
  - 「19 to 15」の意味: ランク1の19秒からランク5の15秒まで（19/18/17/16/15）とみられます（推測）。
  - コスト・射程: 欄と DD で一致します。ページの中では1か所だけ。
  - 1か所だけ（欄）の値: 範囲 350・150、つながる範囲 1500。
  - ランタン: 目標の地点へ、0.5秒かけて投げます。スレッシュが近くにいる間、6秒残ります。周りの視界を出します。
  - 戻るとき: スレッシュが離れすぎると、ランタンはすぐスレッシュへ戻ります。原文「Thresh throws his lantern to the target location over 0.5 seconds, lasting for 6 seconds while he remains nearby and granting sight of its surroundings. If Thresh moves too far away from the lantern, it returns back to him immediately.」
  - 0.5秒・6秒: 1か所だけ。
  - シールドの相手: スレッシュと、最初にランタンに近づいた味方チャンピオン1人です。原文「Thresh and the first allied champion to come near the lantern are granted a shield for 4 seconds.」
  - 1人だけの照合: V4.13「Shield changed to only affect first ally to come near the lantern as well as Thresh.」と一致します。
  - シールドの時間: 4秒です。1か所だけ。
  - シールドの量: 50/70/90/110/130 (+2 per Soul collected) です。
  - 量の照合（基本値）: 説明文と V13.4「Base shield reduced to 50 / 70 / 90 / 110 / 130 from 50 / 75 / 100 / 125 / 150.」で一致します。
  - 量の照合（魂ごと）: 2は、説明文と V13.18「Shield strength per soul increased to 2 from 1.5.」で一致します。
  - AP の係数: ありません。V6.13「Removed: AP ratio.」で消えました。
  - 味方の移動: 近くの味方がランタンを選ぶと、スレッシュへダッシュし、シールドも得ます。原文「An ally can select the lantern while in proximity of it, dashing to Thresh and gaining the shield.」
  - 選べないとき: 味方が行動不能（immobilized）・釘付け（grounded）・沈黙（silenced）の間です。
  - ダッシュの追い方: スレッシュが動くと、味方は追います。スレッシュが遠すぎるか、2200 より遠くへ動くと、前の位置へダッシュします。2200 の吹き出しは「Estimated」です。
  - Deathly Leap 中: スレッシュが Deathly Leap で離れても、ランタンは消えません。
  - ランタンはユニット: 味方のテレポート、ジャックス の Leap Strike、カタリナ の Shunpo、リー・シン の Safeguard の対象にできます。
  - 敵から: ランタンはターゲットできません。ランタンは、ミニオンやチャンピオンの通り道をふさぎます。
  - 表示: ランタンの残り時間と、つながる範囲は、地面に円で出ます。
  - スレッシュのシールド: つながる範囲の外へ出ると、スレッシュはシールドを得ます。原文「Thresh will gain Dark Passage's shield from moving out of leash range of the lantern.」
  - 戻った後: シールドを持つスレッシュに最初に触れた味方も、シールドを得ます（ほかの味方がまだシールドを持っていない場合）。
  - ガーディアン（ルーン）: W で発動するように、特別に作られています。原文「Dark Passage is special cased to trigger Guardian.」
  - 魂: 置いたランタンの近くの魂も集めます（パッシブの文）。
  - Tips & Tricks: 味方はランタンを選ぶ必要があります。そのため、敵がランタンの上にターゲットできるユニットを置くと、邪魔できます（例: Warding Totem（日本語名見つからず））。
  - 防がれ方: 投射物として止められます（吹き出しは Q と同じ）。照準は「Location」です。射程の外を指すと、届くまで歩いてから使います。
  - Map-Specific Differences: W には、この欄がありません。

- **E**（Flay）:
  - 日本語名: 絶望の鎖（DD）。
  - 欄の値: コスト 60/65/70/75/80 マナ。CD 13/12.25/11.5/10.75/10 秒。詠唱 0.3889（吹き出し「Effects start immediately」）。
  - 欄の値（続き）: 射程 −550（「Origin behind」）・525（「End range in front」）（Centered range）。範囲 270（「Radius around Thresh, estimated」）。幅 220（「Missile width」。Edge range）。速さ 2000（「Missile speed」）。
  - CD の照合: 欄、ページの吹き出し「COOLDOWN: 13 / 12.25 / 11.5 / 10.75 / 10」、V11.15「Cooldown increased to 13 / 12.25 / 11.5 / 10.75 / 10 seconds from 11 / 10.5 / 10 / 9.5 / 9.」、DD で一致します。
  - コスト: 欄と DD で一致します。ページの中では1か所だけ。
  - 射程: 1か所だけ（欄）。DD は 500 です。
  - 1か所だけ（欄）の値: 範囲 270、幅 220、速さ 2000。
  - 自動効果: 通常攻撃が、追加の魔法ダメージを与えます。敵に通常攻撃しない時間で、AD の係数が10秒かけて上がります。原文「Thresh's basic attacks are empowered to deal bonus magic damage, with the AD ratio increasing over 10 seconds without basic attacking enemies.」
  - 最低: 1.7 per Soul collected (+0% AD)。
  - 最大: 1.7 per Soul collected (+90/120/150/180/210% AD)。
  - 自動効果の照合: V25.S1.3「Minimum damage per soul increased to 1.7 from 1.5.」「Maximum damage per soul increased to 1.7 from 1.5.」「Maximum AD ratio increased to 90 / 120 / 150 / 180 / 210% AD from 80 / 110 / 140 / 170 / 200% AD.」と一致します。
  - 10秒: 1か所だけ。
  - 不具合の修正: V26.15 の修正（July 29th Hotfix）「Undocumented / Bug Fix: Maximum damage no longer unintentionally reached after ~0.5 seconds.」です。約0.5秒で最大になる不具合が直りました。
  - 溜まり方の形（一定の速さか）: 見つからず。
  - 溜まりの表示: バフのアイコンの色が、0–50%・50–75%・75–100%・100% で変わります。100% で鎌が緑に光り、音が鳴ります。
  - 会心: 強化した攻撃は、ふつうに会心になります。追加ダメージは会心になりません。原文「The enhanced attack applies other on-hit effects and can critically strike as normal (the bonus damage cannot).」
  - ルナーン ハリケーン: ボルトが当たった敵それぞれに、自動効果が付きます。2体目以降は最低ダメージです。原文「Runaan's Hurricane's Wind's Fury will apply Flay's passive to each enemy hit, with the secondary targets taking minimum damage (charge resets upon hitting the primary target).」
  - 回避とブロック: 回避されると、消費されず、溜まりも残ります。ブロックされると、消費され、溜まりも戻ります。
  - 建物・ワード: 強化した攻撃は発動しません。
  - 盲目との関係: 「PENDING FOR TEST」です（見つからず）。
  - 発動: 地面を鎖で払います。スレッシュの後ろから、狙った方向へ払います。広い線と、自分の周りの円です。原文「Thresh sweeps his chain across the ground in a broad line and a radius around him, starting behind him and towards the target direction.」
  - 当たった敵: 魔法ダメージを受け、狙った方向へ200 動かされます（打ち上げ）。その後、1秒スロウになります。原文「Enemies hit are dealt magic damage and knocked 200 units in the target direction, and then are slowed for 1 second.」
  - 押す・引く: ページに「引く」「押す」の語はありません。動く向きは「狙った方向」です。
  - 押す・引くの読み: 自分の後ろを狙うと、前にいる敵は自分の側へ動きます（推測）。前を狙うと、敵は前へ押し出されます（推測）。
  - ダメージ: 65/110/155/200/245 (+60% AP)。照合: 説明文と V26.17「Active base damage reduced to 65 / 110 / 155 / 200 / 245 from 75 / 120 / 165 / 210 / 255.」「AP ratio reduced to 60% AP from 70% AP.」で一致します。
  - スロウ: 20/25/30/35/40% です。1か所だけ。
  - スロウの時間: 1秒です。照合: 説明文と V4.13「Bug Fix: Slow duration display error in tooltip (1.5 seconds instead of the intended 1)」で一致します。
  - 動かす距離 200: 1か所だけ。
  - 詠唱: 効果は、詠唱の始めから出ます。詠唱が終われば、ほかのスキルは使えます。鎖が払い終わるまで、攻撃・移動・移動スキル（フラッシュなど）はできません。
  - 打ち上げ: 打ち上げの状態は、動かす移動が終わると消えます。
  - 防がれ方: スペルシールドで防がれます。パリィは「Missing」（記載が欠けている）です。
  - 投射物: 止められません（吹き出し「This projectile-like effect will bypass Yasuo's Wind Wall, Braum's Unbreakable, Samira's Blade Whirl, and Mel's Rebuttal.」）。
  - ダメージの種類: 発動は範囲ダメージ（area damage）です。強化した攻撃は proc ダメージです。照準は「Direction」です。

- **R**（The Box）:
  - 日本語名: 魂の牢獄（DD）。
  - 欄の値: コスト 100 マナ。CD 120/100/80 秒。詠唱 0.45。幅 30（Edge range）。壁1枚の長さ（Wall Side length）470（Edge range）。射程の欄はありません。
  - CD の照合: 欄、パッチ履歴ページの吹き出し「COOLDOWN: 120 / 100 / 80」、V14.4「Cooldown reduced to 120 / 100 / 80 seconds from 140 / 120 / 100.」、DD で一致します。
  - コスト: 欄と DD で一致します。ページの中では1か所だけ。
  - 詠唱の食い違い: 欄は 0.45 です。変更履歴の詠唱の変更は、V4.1「Cast time increased to 0.75 seconds from 0.5.」が最後です。その後の変更は、見つからず（両方を記録）。
  - 壁: 自分の周りに、五角形の壁（5枚）を出します。それぞれ5秒残ります。
  - 1枚目: 敵チャンピオンが触れると壊れます。魔法ダメージと、99% のスロウを2秒与えます。
  - 2枚目以降: ダメージはありません。スロウは1秒だけです。原文「After the first wall breaks, the rest will deal no damage and slow for only 1 second.」
  - 5秒・99%・2秒・1秒: 1か所だけ（詳しい説明文）。要約の文は「a few seconds」「a short time」「briefly」だけです。
  - ダメージ: 200/350/500 (+100% AP)。照合: 説明文と V26.22「Base damage reduced to 200 / 350 / 500 from 250 / 400 / 550.」で一致します。AP 係数 100% は1か所だけ。
  - 2枚目以降のダメージの読み: 今の説明文は「最初の壁が壊れた後」です。V4.13 の文は「Removed: Walls beyond the first damaging the same target.」（同じ相手に）です。
  - 読みの続き: 全体で1枚か、相手ごとに1枚かは、ページの文では決まりません。下の注（複数の敵が別々の壁に当たるとき）は、全体で1枚の読みに合います（推測）。
  - 続けて壊すこと: 壁を壊した敵は、1秒は次の壁を壊せません。原文「Enemies that break a wall cannot do so again for 1 second.」
  - 中断: 死んでも、復活しても止まりません。詠唱を始めれば、必ず出ます。
  - 出す位置: 詠唱の始めにいる場所です。
  - 向き: 出したときのスレッシュの向きに合わせます。角の1つが正面に来ます。原文「The Box always faces the same direction Thresh is facing on cast, placing a corner directly in front of him.」
  - 表示の注意: 詠唱の表示は、実際と逆です。原文「The cast indicator displays the opposite of the true behavior.」
  - 照準の経緯: 方向を指す形から、向いている方向へ自動で出す形に変わりました（「Unknown Patch」の「Undocumented」）。
  - 複数の敵: 出したときに複数のチャンピオンが別々の壁に当たると、ダメージと長いスロウは1枚だけです。スレッシュの右前の壁から、時計回りに選びます。
  - 形: 角は、スレッシュから400 の所です。壁1枚の長さは 470.228 です（欄は 470）。中心から壁まで、いちばん近い所で 323.607 です（幅は除く）。角と角の間は72°です。
  - 長さの照合: 欄の 470 と注の 470.228 で一致します（端数の切り捨て）。
  - 壁の見え方: 壁が見えていなくても、壊れたことはスレッシュに分かります。
  - 防がれ方: スペルシールドで防がれます。範囲ダメージ（area damage）の魔法です。照準は「Auto」です。

- **基本ステータス**:
  - 体力 620（+120）。マナ 274（+44）。体力回復 7（+0.55）。マナ回復 6（+0.8）。
  - 物理防御 33（+0）。攻撃力 54（+2.2）。魔法防御 30（+1.55）。会心ダメージ 200%。移動速度 330。
  - 通常攻撃の射程: 450 です。弾は「Non-projectile」（投射物ではない）です。
  - 攻撃速度: 基本 0.625。AS ratio「N/A」（基本と同じ）。成長 +3.5%（欄の「Bonus AS」）。振りかぶり 23.958%（mod. 0.25）。
  - 当たり判定など: Gameplay radius 65、Selection radius 125、Pathing radius 36、Selection height 150、Acquisition radius 475。
  - Lv18 の値（計算。HTML にある wiki の成長の式）: 体力 2660、物理防御 33（魂の分を除く）、魔法防御 56.35、攻撃力 91.4。
  - 照合1: 攻撃力 54 は V26.22「Base attack damage reduced to 54 from 56.」と一致します。体力 620 は V25.S1.3、成長 120 は V12.18 と一致します。
  - 照合2: 物理防御 33 と魔法防御の成長 1.55 は V14.8 と一致します。移動速度 330 は V11.18 と一致します。射程 450 は V4.2「Attack range reduced to 450 from 475.」と一致します。体力回復 7 は V8.3 と一致します。
  - 食い違い（攻撃速度の成長）: 欄は +3.5% です。変更履歴の最後は V3.13「Attack speed per level increased to 3% from 1%.」です。その後の変更は、見つからず（両方を記録）。
  - 情報欄: 役割 Support。クラス Catcher。旧クラス Support・Tank。リソース マナ。遠隔（Ranged）。適応型（Adaptive type）は物理（Physical）。発売 2013-01-23。
  - モード別の補正: 下の「モード別の違い」に書きます（ARAM は受けるダメージ +5%）。

- **値段**: 1575 BE / 790 RP（テキストはアイコンが落ちて「1575 | 790」です。HTML のカテゴリ名「1575 BE champion」「790 RP champion」で確認しました）。

- **変更履歴**:
  - V26.19〜V26.23: 変更は V26.22 だけです。V26.19・V26.20・V26.21・V26.23 の行はありません。
  - V26.22: 基本ステータス「Base attack damage reduced to 54 from 56.」、R（The Box）「Base damage reduced to 200 / 350 / 500 from 250 / 400 / 550.」
  - それより前の大きな変更1: V26.17 の E「Active base damage reduced to 65 / 110 / 155 / 200 / 245 from 75 / 120 / 165 / 210 / 255.」「AP ratio reduced to 60% AP from 70% AP.」
  - それより前の大きな変更2: V26.15 の修正（July 29th Hotfix）の E「Undocumented / Bug Fix: Maximum damage no longer unintentionally reached after ~0.5 seconds.」です。自動効果が約0.5秒で最大になっていた不具合です。
  - それより前の大きな変更3: V6.12 の Howling Abyss（ARAM のマップ）のパッシブ「Each collected soul counts as 2 from 1.」です。
  - 照合の注: チャンプのページの変更履歴の節と、Patch history のページは、同じ内容です（同じ元の表示なので、別の出典としては数えません）。

#### wiki: モード別の違い（Map-Specific Differences）
| スキル | 違い（原文） |
|---|---|
| パッシブ | ARAM differences: 「Stacks per soul changed to 2.」 / Swiftplay differences: 記載なし（ほかに Nexus Blitz「Stacks per soul changed to 2.」、Ultra Rapid Fire「Stacks per soul changed to 3.」、Arena「New Effect: Gains 11.25 Soul stacks per round.」。使わない） |
| Q | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena の違いだけ。使わない） |
| W | ARAM differences: 記載なし / Swiftplay differences: 記載なし（W には Map-Specific Differences の欄がありません） |
| E | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena の違いだけ。使わない） |
| R | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena の違いだけ。使わない） |

- 確かめ方: HTML の「Map-Specific Differences」は4つ（パッシブ・Q・E・R）です。「… differences」の見出しは7つです（パッシブに4つ、Q・E・R に Arena が1つずつ）。テキストと一致します。
- 情報欄の Special statistics（モード別の補正。HTML の data-title でタブ名を確認）:
  - Swiftplay: 空です（補正なし）。
  - ARAM: 与えるダメージ +0%、受けるダメージ +5%。`mayhem_overrides.md` の「ARAM の調整: 受けるダメージ +5%」と一致します。
  - ほか（使わない）: Arena（体力 620 (+130)）、Nexus Blitz（+0%・+0%・スキルヘイスト +20）、One For All（+0%・+0%・移動速度 +5%）、Ultra Rapid Fire（+0%・−13%・シールド +20%）、Ultimate Spellbook（+0%・+0%・移動速度 +20%）。
- **ARAM: Mayhem** の記載: 読めた範囲に無し。3つのページとも、HTML に「Mayhem」は0件です。
  - 参考（ページの外。`SP\digest\mayhem_overrides.md` のメイヘムの表の原文）: 全般「Damage received changed to 0% from +5%.」、パッシブ「Stacks per soul increased to 3 from 2.」、W「Cooldown changed to 19 to 15 seconds.」。
- **読めた範囲**: `Thresh.txt` 1〜2776行（全部）、`Thresh_Patch_history.txt` 1〜857行（全部）、`Thresh_Strategy.txt` 1〜246行（全部）。
  - HTML（`SP\dl\wiki\Thresh*.html`）: タブ名、Map-Specific Differences、欄の吹き出し、防がれ方の吹き出し、値段、最終編集日、版の番号を、Grep と抽出で確かめました。

#### wiki: Strategy（最終編集 2024-12-16 01:06。アーカイブ）
- ページの状態: 廃止のバナーがあるアーカイブです。原文「the League of Legends Wiki has decided to retire strategy pages」「This page continues to exist for archive purposes.」
- 最終編集: 「16 December 2024, at 01:06」です（HTML）。
- 中身: Champion Spotlight（動画。テキストに中身なし）、推奨アイテム（SR・Twisted Treeline・Howling Abyss）、Tips、Tricks（スキル・ルーン・アイテム・対策）です。
- 要約（メイヘムに関わる文を先にしました。下の照合で「合う」だった文だけです。数値は使いません。かっこの数字は、照合の番号です）:
  - ランタン（W）は、味方を守る道具です。シールドを付け、選んだ味方をスレッシュの所へ運びます（21・8）。
  - ランタンの使い方は、先に味方へ伝えておきます（1）。
  - ダッシュを持つ近接の味方と組むと、敵に飛び込んだ味方が、ランタンで戻れます（22）。
  - Q と E は、どちらの順でもつなげられます（2）。
  - Q で捕まえた敵は、E で味方の方へ押せます（26）。
  - Q は、敵を引き寄せるか、自分が飛び込むかを選べます（19）。
  - 近づいて自分の方へ E を使うと、Q が当てやすくなります（20）。
  - E は、向ける方向で、追う技にも逃げる技にもなります（25）。
  - E は、敵のダッシュを止められます（27）。
  - R の中で壁に触れない敵は、E で壁へ押し込めます（29）。
  - E の自動効果は、通常攻撃をしない間に溜まります。溜めてから殴ると、削りになります（28）。
  - 攻撃速度を上げると、自動効果が溜まりきらず、効果が薄くなります（46）。
  - 自動効果の追加ダメージは魔法です（16）。会心にはなりません（50）。
  - 魂は、自分で倒さなくても集まります。敵が倒れる所の近くに立ちます（3）。
  - 離れた魂は、ランタンを投げて集めます（12）。ただし、W は CD が長いので、使いすぎないようにします（14）。
  - スレッシュの強さは、集めた魂の数で大きく変わります（54）。
  - スレッシュは、魔力と攻撃力の両方で強くなります（37）。
  - 敵から見ると、魂を拾いに来たところが狙い目です（6）。
  - 敵から見ると、ランタンが CD の間は、守りが薄くなります（60）。
  - 敵から見ると、Q を避ければ、スレッシュは近づけず、コンボも出せません（63）。
  - 敵から見ると、ミニオンの陰に隠れても、スレッシュはミニオンに当てて飛んで来ることがあります（64）。
  - 敵から見ると、R の壁を1人がわざと壊すと、ほかの味方が抜けられます（5）。
  - 敵から見ると、Q のスタンはクレンズで消せます。消すと印が消え、再発動のダッシュもできません（68）。
  - 敵から見ると、ランタンの上にワードなどを置けば、味方がランタンを選べなくなります（67）。
  - 敵から見ると、ランタンで味方が急に来ます。スレッシュの後ろの視界を取ります（66）。
  - SR だけの文（レーンの相手、ジャングルのガンク、バロン・ドラゴンの巣の偵察）は、照合はしましたが、要約に入れていません（13・19 の一部・23・24）。

- **Strategy の文の照合**（チャンプのページの今のスキルと照らしました。「L」の数字は `Thresh_Strategy.txt` の行です。推奨アイテムの表は文ではないので数に入れず、下でアイテムの有無だけを書きます。アイテムの文は、今あるかだけを見ました。勧めとしては使いません）:
  - Tips（使う側）
    1. L90 ランタンの使い方を味方に伝える → 合う（味方がランタンを選べる仕様は今もある）。
    2. L92 Q と E は、どちらの順でもつながる → 合う（Q の再発動のダッシュ中に E を使える）。
    3. L94 自分で倒さなくても魂を集められる。倒れる所の近くに立つ → 合う（近くで死んだ敵が魂を落とし、自動で集める）。
  - Tips（敵の側）
    4. L98 Q は詠唱が長い。始まりを見て避ける → 合う（詠唱 0.5秒。詠唱が終わるまで狙う方向を向かない）。
    5. L100 R の壁をわざと壊すと、弱い味方が無傷で抜けられる → 合う（2枚目以降はダメージなし。壊れた壁の所は通れる）。
    6. L102 魂は守りとダメージの元。拾いに来たところを狙う → 合う（魔力・物理防御・W・E が魂で伸びる）。
  - Tricks（スキル）
    7. L109 の1文目: 強さは Q・E・R の行動妨害と範囲 → 合う。
    8. L109 の2文目: W は逃げ道にも、味方を呼ぶ道具にもなる → 合う。
    9. L109 の3文目: パッシブで強くなり続ける → 合う（Trivia: 上限なし）。
    10. L109 の4文目: 強い引き離しを持つ相手に弱い → 確かめられない（相手との相性は、ページに無い）。
    11. L111 序盤は弱いので慎重に → 確かめられない（強さの評価は、ページに無い）。
    12. L113 W を魂に投げると、近づかずに集められる → 合う（置いたランタンの近くの魂も集める）。
    13. L115 序盤に攻撃的な相手のレーン（ルル・エズリアル・モルガナ・ブラウム）で役立つ → 確かめられない（SR のレーンの相性）。
    14. L117 W は CD が長く、マナも減るので、使いすぎない → 合う（W の CD は Q・W・E でいちばん長い。コスト 50〜70）。
    15. L119 自動効果が強いので、攻撃力を積む価値がある → 確かめられない（評価の文）。
    16. L121 自動効果は AD で伸びるが、魔法ダメージ。魔法防御貫通が効く → 合う（「bonus magic damage」に AD 係数）。
    17. L123 ランク5・攻撃速度なしで AD の約24%、Lv18 で約20.5 → 合わない（下の「使わない文」）。
    18. L125 溜めないと追加ダメージが無い → 合わない（下の「使わない文」）。
    19. L127 Q は仕掛けに強い。敵を引くか、自分が飛ぶか。モンスターにも当たる → 合う（ミニオン・モンスターに当てると、すぐ再発動できる）。
    20. L129 近づいて自分の方へ E を使うと、Q が当てやすい → 合う（E は狙った方向へ動かす）。
    21. L131 W で味方を救える。シールドと、選べば逃げられる → 合う。
    22. L133 ダッシュを持つ近接の味方（シン・ジャオ、ジャックス）と組む → 合う（飛び込んだ味方は、ランタンでスレッシュへ戻れる。ジャックス の Leap Strike はランタンも対象にできる）。
    23. L135 味方のガンクの通り道にランタンを置く → 合う（SR の文）。
    24. L137 W でバロン・ドラゴンの巣を偵察 → 合う（ランタンは周りの視界を出す。SR の文）。
    25. L139 E は方向しだいで、逃げにも追いにもなる → 合う。
    26. L141 Q で捕まえたら、すぐ E で味方や塔の方へ押す → 合う。
    27. L143 E はダッシュを止められる（例: レオナ の Zenith Blade） → 合う（用語の説明「The accompanying displacement overrides all other previous displacements, including dashes」）。
    28. L145 自動効果を溜めてから殴ると、削りになる → 合う。
    29. L147 R の中の敵を、E で壁へ押す → 合う（壁は敵チャンピオンが触れると壊れ、ダメージとスロウ）。
    30. L149 Q の直後に同じ方向へ E を使うと、Q が速くなる → 確かめられない（この組み合わせの説明は、ページに無い）。
  - Tricks（ルーン）
    31. L155 アフターショック は Q でも E でも発動する → 確かめられない（ルーンは今もある。発動条件はページに無い）。
    32. L157 ガーディアン。W で味方に付けられる → 合う（「Dark Passage is special cased to trigger Guardian.」）。
    33. L163 ボーンアーマー。生命の泉 は攻撃のスキル全部で付く → 確かめられない（2つとも今もある。効果はページに無い）。
    34. L165 Chrysalis（日本語名見つからず）・息継ぎ・心身調整 → 合わない（下の「使わない文」）。
    35. L167 生気付与・気迫 → 確かめられない（2つとも今もある。効果はページに無い）。
    36. L171〜L175 天啓の並び（ヘクステックフラッシュネイター か Perfect Timing（日本語名見つからず）、ビスケットデリバリー、宇宙の英知 か タイムワープトニック） → 合わない（下の「使わない文」）。
  - Tricks（アイテム）
    37. L179 魔力と攻撃力の両方で伸び、行動妨害も多い → 合う（Q・E・R に AP 係数、E の自動効果に AD 係数）。
    38. L181 サポートの始めのアイテムは多い → 確かめられない（アイテムの文）。
    39. L183 Ancient Coin（日本語名見つからず）・超越のタリスマン → 合わない（下の「使わない文」）。
    40. L185 Targon's Brace（日本語名見つからず） → 合わない（下の「使わない文」）。
    41. L187 Targon's Brace の処刑と、E で最後の一撃を取りやすいこと → 合わない（下の「使わない文」）。
    42. L189 AP 係数は低い。アビサル マスク の魔法防御貫通 → 合わない（下の「使わない文」）。
    43. L191 ラバドン デスキャップ（か ウーグレット ウィッチキャップ）が、魂の魔力を増やす → 確かめられない（アイテムは今もある。効果はページに無い。魂で魔力が増えるのは合う）。
    44. L193 ライアンドリーの仮面 と E・R の相性 → 確かめられない（アイテムは今もある。効果はページに無い）。
    45. L195 自動効果は、ダメージの伸びしろが大きい → 確かめられない（評価の文）。
    46. L197 攻撃力と攻撃速度を両方積むと、溜まりきらない → 合う（攻撃しない時間で溜まる）。
    47. L199 魂100以上で ナッシャー トゥース・ウィッツ エンド・ルナーン ハリケーン なら DPS が出る → 確かめられない（アイテムは今もある。ルナーン ハリケーン で自動効果が複数に付くのは、ページと合う）。
    48. L201 ナッシャー トゥース は、魂の魔力でも伸びる → 確かめられない（アイテムの効果はページに無い）。
    49. L203 インフィニティ エッジ で一撃 450% AD → 合わない（下の「使わない文」）。
    50. L205 追加ダメージは魔法で、会心にならない → 合う（注「the bonus damage cannot」）。
    51. L207 の1文目: 仕掛け役に向く（近づく技、行動妨害、ランタン） → 合う。
    52. L207 の2文目: フローズン ハート・アビサル マスク・ソラリのロケット を積む → 確かめられない（3つとも今もある。効果はページに無い）。
    53. L209 ソラリのロケット が最良。W はもうチーム全体には付かない → 確かめられない（W が味方1人だけなのは合う。アイテムの効果はページに無い）。
    54. L211 強さは魂の数しだい → 合う。
    55. L213 魂100未満は、物理防御が多くの相手より低い → 合わない（下の「使わない文」）。
    56. L215 魂100〜200。魂115でマオカイを超える → 合わない（下の「使わない文」）。
    57. L217 魂200超えで物理防御162・魔力150 → 合わない（下の「使わない文」）。
    58. L219 ソーンメイル は、魂の物理防御で伸びる → 確かめられない（魂の物理防御が「増加物理防御」なのは合う。ソーンメイル の効果はページに無い）。
  - Tricks（対策）
    59. L223 魂を拾わせない。自分のミニオンの所に魂が出る → 合う（ミニオンも魂を落とす）。
    60. L225 スレッシュは W で魂を集める。W の CD 中に攻める → 合う。
    61. L227 死んでいる間は、魂を集められない → 合う（魂は8秒で消え、集めるにはスレッシュかランタンの近くが要る）。
    62. L229 攻撃力は高いが、近い距離だけ → 確かめられない（評価の文。Q の射程は 1100 と長い）。
    63. L231 Q を避けると、近づけず、コンボが出ない → 合う（近づく手段は Q の再発動）。
    64. L233 ミニオンの陰に隠れても、ミニオンに当てて自分が飛んで来る → 合う（Q は最初に当たった敵で止まり、ミニオンならすぐ再発動できる）。
    65. L235 序盤は打たれ弱く、CD も長いので、戦いを仕掛ける → 確かめられない（強さの評価はページに無い。ランク1の CD が長いのは合う）。
    66. L237 W で味方が急に来る。スレッシュの後ろの視界を取る → 合う。
    67. L239 ワードやペット、自分の体でランタンをふさぐ → 合う（ワードなどの「ターゲットできるユニット」の半分は、ページの Tips & Tricks と同じ。自分の体でふさぐ半分は、ページに書かれていない）。
    68. L241 の1文目: クレンズで Q のスタンを消し、鎖を切って Deathly Leap を防ぐ → 合う（注「unless the target uses a cleansing effect, in which case the mark is removed」）。
    69. L241 の2文目: 鎖を付けられた味方に ミカエルのるつぼ。自分にも使える → 確かめられない（アイテムの効果はページに無い。アイテムの有無は下）。

- **使わない文**（合わない 12。理由つき）:
  - 17（L123）: 数値の前提が、今と合いません。今の Lv18 の攻撃力は 91.4 です（計算）。その 24% は約 21.9 で、文の「約20.5」になりません。文にも「Pending Testing」とあります。
  - 18（L125）: 今は溜めなくても、魂1つにつき 1.7 の最低ダメージがあります（「Minimum Bonus Magic Damage: 1.7 per Soul collected」）。前半の「続けて殴っても得をしない」は合います。
  - 34（L165）: Chrysalis が、今のルーン（DD 16.23.1）にありません。
  - 36（L171〜L175）: Perfect Timing が、今のルーン（DD 16.23.1）にありません。
  - 39（L183）: Ancient Coin は、DD 16.23.1 にありません。超越のタリスマン は、Arena の ID（443064）だけです。
  - 40（L185）・41（L187）: Targon's Brace が、DD 16.23.1 にありません。
  - 42（L189）: 前提が古いです。Q の AP 係数は、V13.3 で 50% → 80%、V13.4 で 90% に上がりました。E は V13.3 の修正と V13.4 で 40% → 70% に上がりました（今は 60%）。R は 100% AP です。
  - 49（L203）: 前提が古いです。最大の AD 係数は、今は 210% です（V25.S1.3 で 200% から）。
  - 49 の続き: DD 16.23.1 の インフィニティ エッジ は2つあります（3031 は会心ダメージ +30%、773031 は会心が 250%）。どちらでも、合計は 450% になりません（計算: 230% + 210% = 440%、250% + 210% = 460%）。
  - 55（L213）・56（L215）・57（L217）: 魂の値が古いです。文の「魂200で物理防御162・魔力150」は、魂1つ 0.75（V3.10〜V12.9）と、基本の物理防御 12（V3.10〜V4.5）の頃の値です（計算: 12 + 0.75 × 200 = 162、0.75 × 200 = 150）。
  - 55〜57 の続き: 今は1スタックで、魔力 +1・物理防御 +1 です。基本の物理防御は 33 です。

- **推奨アイテムの表**（文ではないので、数に入れません。DD 16.23.1 の item.json の英語名で探し、今あるかだけを見ました。勧めとしては使いません）:
  - Summoner's Rift の表: 今あるもの — 体力ポーション、ブーツ、ソラリのロケット、ジーク コンバージェンス、フローズン ハート、騎士の誓い、コントロール ワード、アイアン エリクサー。
  - Summoner's Rift の表（続き）: DD に無いもの — Targon's Brace、Remnant of the Aspect、Righteous Glory（3つとも日本語名見つからず）。Warding Totem は、この英語名では DD にありません（日本語名見つからず）。
  - Summoner's Rift の表（続き）: レリック シールド（3858）は DD にありますが、買えない印です。モビリティ ブーツ（773117）と ミカエルのるつぼ（773222）は、マップ12の印の ID だけです（SR などで買えるのは ミカエルの祝福（3222））。
  - Twisted Treeline の表（今のプレイに使わないマップ）: DD に無いもの — Timeworn Relic Shield、Timeworn Face of the Mountain、Righteous Glory（日本語名見つからず）。
  - Twisted Treeline の表（続き）: 忍者足袋（773047）とサンファイア ケープ（773068）は、マップ12の印の ID だけです。イージスの盾 は、3105（買えるがマップの印なし）と 773105（マップ12）です。ほかの ドラン シールド・アイスボーン ガントレット・ジーク コンバージェンス・騎士の誓い・ソラリのロケット・フローズン ハート・体力ポーション・アイアン エリクサー は今もあります。
  - Howling Abyss の表: マップ12の印があるもの — ガーディアン ホーン、ブーツ、体力ポーション、ソラリのロケット、マーキュリー ブーツ、騎士の誓い、ジーク コンバージェンス、デッド マン プレート、アイスボーン ガントレット、フローズン ハート、アビサル マスク、アイアン エリクサー。
  - Howling Abyss の表（続き）: ガーゴイル ストーンプレート は、マップ12の印がありません（3193・223193 は買えない印、443193 は Arena、663193 はマップ11）。
- **3つの数**: 合う 37・合わない 12・確かめられない 20（計 69）。

#### wiki: DD との違い
- Q の射程: DD は 1075 です。wiki の欄は 1100（Centered range）・1040（Edge range）です。
- E の射程: DD は 500 です。wiki の欄は −550（後ろの起点）・525（前の終点）です。自分の周りの半径 270（推定）もあります。
- R の射程: DD は 450 です。wiki に射程の欄はありません。角までが 400、壁1枚が 470（注は 470.228）、中心から壁まで最短 323.607 です。
- W の説明: DD は「その周囲にいる味方チャンピオンにシールドを付与する」です。wiki は、スレッシュと、最初に近づいた味方チャンピオン1人だけです（「Thresh and the first allied champion to come near the lantern」）。
- R の説明: DD は「壁を壊した者にダメージを与えスロウ効果を付与する」だけです。wiki では、ダメージは1枚目だけです。2枚目以降はダメージなしで、スロウは1秒です（DD に書かれていない点）。
- 一致したもの: Q・W・E・R の CD とコストは、DD と wiki で同じです。W の射程 950 も同じです。パッシブの「物理防御と魔力」も同じです（DD に数値は無し）。

#### 取得できなかった項目（wiki・スレッシュ）
- メイヘム（ARAM: Mayhem）の記載: 3つのページに無し。メイヘムの値は、`mayhem_overrides.md` にあるだけです。
- W の Map-Specific Differences: 欄そのものがありません。ARAM の W の違いは記載なし。
- Q の引き寄せの距離: 「a short distance」だけです。
- パッシブの効果範囲 1900 が何の範囲か: 書かれていません。
- 魂を集める範囲（スレッシュ・ランタンの「近く」）の数値: 見つからず。
- ARAM での、小さいミニオン・モンスターの魂の確率: 注は SR の調整だけです。
- SR の「魂1つあたりのスタック」の値: 直接の文は見つからず（1とみられます。推測）。
- ARAM・メイヘムで、W のシールドと E の追加ダメージの「per Soul collected」が、1スタックごとか魂1つごとか: 見つからず。
- E の自動効果の溜まり方（一定の速さか）: 見つからず。
- E と盲目の関係: 「PENDING FOR TEST」です。
- E のパリィ: 「Missing」（記載が欠けている）です。
- R の2枚目以降のダメージが、全体で1枚か、相手ごとか: ページの文だけでは決まりません。
- R の詠唱が 0.45 になった時期: 変更履歴は V4.1 の 0.75 が最後です。
- 攻撃速度の成長が +3.5% になった時期: 変更履歴は V3.13 の 3% が最後です。
- Deathly Leap などの日本語名: 対応表にありません。
- Strategy の Champion Spotlight: 動画で、テキストに中身がありません。

### あなたの試合: スレッシュ（`user_w35.py`）

- 入力
  - processed（12/2 12:08 の build_dataset。468試合）: SR は 12/02 11:57 開始の試合まで、メイヘムは 12/02 00:47 開始の試合まで。
  - processed に無い LCU の試合: なし（12/2 の fetch_lcu は、LoL クライアントが起動していなかったので回していない）
  - あなたのメイヘム（リメイクを除く）: 124試合。
- 勝率は Wilson の95%区間。10試合未満は（参考）。リメイク・Bot・練習・チュートリアルは勝率から除く。
- LCU の試合は、味方への回復・シールドと死亡時間が0、ポジションと challenges の列が空（CLAUDE.md）。ダメージ比率・被ダメ＋軽減の比率・KP は計算した値（dmg_share・tank_share・kp_calc）。
- **ほかのプレイヤーの節は、集計だけ**です（シートにも集計だけを書く。試合ごとの日時・相手の名前は書かない）。

#### スレッシュを使った試合（全キュー。リメイク等も表に残す）

| 開始 | キュー | 取得元 | 勝敗 | K/D/A | ダメージ比率 | 被ダメ＋軽減の比率 | KP（計算） | デス/10分 | 試合時間 | オーグメント | 最終ビルド | 勝率から |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11/07 22:26 | メイヘム | processed | 負け | 4/10/11 | 5.0% | 20.5% | 33% | 5.82 | 17.2分 | （GoH_PentakillAug_Generic） / ヘビー / エコー キャスト / 巨人の誓い / 聖なる介入 / 魔樹液 | 心の鋼 / 女神の涙 / 詰め替えポーション / マーキュリー ブーツ / 終わりなき絶望 / ケイニック ルーケルン | 入れる |

- 心の鋼（最終ビルド）: あり、ワーモグ アーマー: なし、聖体（オーグメント）: なし
- 味方のキル 46・相手のキル 59（チームのキルの差）

- **キュー別（勝率に入れる試合）**: メイヘム 0-1 0% [0–79]（参考）
- 11/07 22:26 の試合のダメージ比率は、あなたのメイヘム 124試合（リメイクを除く）の中で 109位。

#### メイヘムの同じ試合の同クラスとの比べ（あなたの試合）
- クラスは Data Dragon のタグの1つ目（Support = サポート）。

| 開始 | あなた（ダメ比 / 被ダメ比 / デス/10分 / KDA） | 同クラスの他プレイヤー（人数・チャンプ） | 他の平均（ダメ比 / 被ダメ比 / デス/10分 / KDA） | ダメ比の差 |
|---|---|---|---|---|
| 11/07 22:26 | 5.0% / 20.5% / 5.82 / 1.50 | 1人（セラフィーン） | 23.5% / 12.7% / 6.40 / 2.82 | −18.4ポイント |
- 参考（11/07 22:26）: 同じ試合の他プレイヤー全員（9人）の平均のダメージ比率 21.7%、被ダメ＋軽減の比率 19.9%。
- **試合ごとの差の平均**: −18.4ポイント（同クラスがいた 1試合 / 1試合。遠隔シート 1-2 と同じ定義）

#### メイヘムで、あなた以外のスレッシュ（あなたを除く両チーム。リメイクを除いた試合。集計だけ）
- （公開するメタメモでは、相手・味方にいたときのあなたのチームの勝敗と、3人未満の体の内訳・範囲・ビルド・オーグメントは載せていない。シートの担当メモ 6章と同じ決まり。数え方は第34波と同じ）
- **人数と平均**: 5人。ダメージ比率の平均 **15.3%**、被ダメ＋軽減の比率の平均 25.2%（第34波と同じ定義）。
- 内訳: 味方 0人・相手 5人。
- ダメージ比率の範囲: 6.9%〜21.3%（中央値 16.6%）。
- そのスレッシュたちの K/D/A の平均: 7.2 / 7.2 / 25.8、デス/10分の平均 4.27。
- 最終ビルドに入っていた人数（5人中。多い順の上位12。消耗品・靴も数えた）: 心の鋼 5人、ワーモグ アーマー 3人、プレート スチールキャップ 3人、終わりなき絶望 2人、キンドルジェム 1人、ジャイアント ベルト 1人、タイタン ハイドラ 1人、覇王のブラッドメイル 1人、アイオニア ブーツ 1人、ホロウ レディアンス 1人、冬の訪れ 1人、体力ポーション 1人
- うち、心の鋼 5人・ワーモグ アーマー 3人。
- オーグメントを選んでいた人数（5人中。多い順の上位12。勝率は出さない）: ヘビーヒッター 2人、ピエロ大学 1人、タンクエンジン 1人、変質: プリズム 1人、究極再帰 1人、冷酷な一撃 1人、叩きまくれ 1人、貪欲な束縛 1人、救済の足音 1人、巨人の勇気 1人、ブラス ブラスト 1人、成長期 1人

#### スレッシュに倒されたデス（deaths の killer がスレッシュ）
- 全キュー 5回、うちメイヘム 4回（processed の deaths.csv と、タイムラインのある LCU の試合）。キュー別: メイヘム 4回、スイフト 1回

#### 所持
- 未所持（`champions_minimal` の ownership.owned = False。12/02 12:05 の取得）。この週の無料ローテにも入っていない（freeToPlay = False）

### 選択画面の扱いと第34波の点（共通の担当メモ `brief\ctx\_common_w35.md` の行）
- 選択画面の決まり（[遠隔シート](../common/cheatsheet_ranged_26.23.md) 3-1）・買う判断・ビルドの決まりは、引用だけで、変えていません。

| 体 | 届け方（遠隔シート） | arammayhem（データ日 11/29） | 遠隔シート 3-1（11/23） | 攻略シート 6章（11/18） | デッキと値段 | 第34波の点 | ほかのプレイヤー（あなたの試合） |
|---|---|---|---|---|---|---|---|
| スレッシュ（`thresh`） | 遠隔・スキル型 | #27 A・51.05%・ピック率 7.25%（Rank Δ ▲1） | 「**取ってよい**／遠隔・スキル型／スレッシュ（無料ローテ）／#34 A・50.50%／7」 | 6章に無い（11/18 は未所持） | 無料ローテ（11/24 に見た週。12/2 12:05 の取得では今週の無料ローテに入っていない）。未所持（1575 BE / 790 RP） | TF・アーリ型の6つ（B）: **3/6**（満たさない: M4 操作が簡単（DD 7）、M5 同じ型のビルド（0/5）、M6 同じオーグメント（なし））／ケイトリン・アッシュの6つ（A）: 2/6（満たさない: T1・T4・T5・T6） | **人数と平均**: 5人。ダメージ比率の平均 **15.3%**、被ダメ＋軽減の比率の平均 25.2%（第34波と同じ定義）。 |

- **スレッシュ**: 今は **A #27**。3-1 では「**取ってよい**」（遠隔・スキル型。3-1 の時点は #34 A）。今も A なので、段は同じ。デッキには、無料ローテ（11/24 に見た週）で入っている。

### 取得できなかった項目（第35波・スレッシュ）
- arammayhem: 試合数・地域・ランク帯（どのページにも書かれていない）。コアと完成品の表のパッチ（ページに書かれていない。第26〜31波では 26.22 の値のままとみていた）。靴とスタートの表のパッチ。
- オーグメントの効果のうち、上の表で「見つからず」の行。説明文が途中で切れているもの（「the required number of」など）は、サイトの表示のまま。
- wiki で読めなかった値は、上の wiki の節の「取得できなかった項目」にあります。

## 取得の不具合と直し方（第35波）
- arammayhem のオーグメントのページの URL は、名前のケバブ（例: jeweled-bracelet）とは限りませんでした（スタックサウルス・レックスは `stackosaurusrex`。ビルドのページのリンクで確かめて取り直した）。
- オーグメントのページの名前の前に「NEW」が付くもの（スライムタイム）で、名前とレア度が1つずれていました。`aug_w35.py` で「NEW」を外すように直しました（第30波の扱いと同じ）。
- `user_w35.py` の作りかけで、ほかのプレイヤーの勝敗の列名が重なる不具合と、デス/10分の列が participants に無い不具合を直しました（出力には影響なし。直した後に回した）。
- wiki の読み取りの一部（ジリアンなど）に、「ARAM の違いは、メイヘムでもそのまま効く」という書き方があります。これは、wiki の「メイヘムは ARAM の調整を引き継ぐ」という記述からの読みです。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとされるため、シートでは「メイヘムにもかかるかは確かではない」と書きました（上の wiki の節は、エージェントの読み取りのまま）。
- 12/2 15:4x に、利用の上限で、wiki の読み取りのエージェント5つ（スウェイン・ドレイヴン・ビクター・グレイブス・ヴェイン）と書き手2つが途中で止まりました。15:50 のリセットの後、止まったところから続けさせました。スウェイン・ドレイヴン・ビクターの読み取りは、止まる前にファイルを書き終えていて（5つの節がそろっていた）、そのまま使いました（最後の自己確認は済んでいない）。
