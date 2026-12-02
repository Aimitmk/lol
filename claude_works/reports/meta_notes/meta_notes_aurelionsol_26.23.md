# メタメモ（オレリオン・ソルのメイヘム用シート。第35波）

作成日: 2026-12-02

| 項目 | 内容 |
|---|---|
| 目的 | 12/2 の依頼「ブランドとスレッシュとオレリアン・ソルとジリアンとソナとビクターとルシアンとグレイブスとコーキとドレイヴンとヴェインとジンとカイ＝サとスウェインとのmd fileが欲しい」への調査です。12/2 のあなたの回答で、14体ともメイヘム用の1枚だけを作りました（読み手はあなた）。このファイルはオレリオン・ソルの分です |
| シート | [オレリオン・ソル（メイヘム用）](../mayhem/cheatsheet_aurelionsol_mayhem_26.23.md) |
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
| 2026-12-02 13:52:06 | https://arammayhem.com/build/aurelionsol/ | 200 489,605 |
| 2026-12-02 14:53:40 | https://arammayhem.com/tier-list/ | 200 255,514 |
| 2026-12-02 14:54:36 | https://wiki.leagueoflegends.com/en-us/Aurelion_Sol | 200 840,245 |
| 2026-12-02 14:54:38 | https://wiki.leagueoflegends.com/en-us/Aurelion_Sol/Patch_history | 200 624,256 |
| 2026-12-02 14:54:41 | https://wiki.leagueoflegends.com/en-us/Aurelion_Sol/Strategy | 200 91,138 |
| 2026-12-02 15:05:25 | https://arammayhem.com/augments/phenomenal-evil/ | 200 135,533 |
| 2026-12-02 15:05:27 | https://arammayhem.com/augments/erosion/ | 200 111,849 |
| 2026-12-02 15:05:33 | https://arammayhem.com/augments/siphon/ | 200 103,387 |
| 2026-12-02 15:05:55 | https://arammayhem.com/augments/bread-and-cheese/ | 200 114,047 |
| 2026-12-02 15:05:58 | https://arammayhem.com/augments/dont-change-the-channel/ | 200 104,870 |
| 2026-12-02 15:06:00 | https://arammayhem.com/augments/stackosaurus-rex/ | 404 |
| 2026-12-02 15:07:35 | https://arammayhem.com/augments/stackosaurusrex/ | 200 112,388 |

- 読み取り（第33・34波のスクリプトを、このセッションの作業フォルダに写して使った）
  - arammayhem のビルド: `aram_only.py`（中身は `sites_parse.aram()`）。オーグメント・コンボ欄・スキル・スタート・靴・コア・完成品。
  - arammayhem のオーグメントの説明文: `aug_w35.py`（新しく書いた。「← Back to Augments 名前 レア度 説明 Last updated」の並び）。
  - wiki: `wiki_text.py` で本文をテキストにし、1体に1つのエージェントが読んだ（指示書 `wiki_brief_w35.md`。WebFetch は使っていない）。
  - メイヘムの調整: `mayhem_overrides.py`（ARAM: Mayhem のページの List of mode overrides と、Module:ChampionData の aram の値）。
  - Data Dragon: 第24波の DD のまとめ（16.23.1。`digest\dd\AurelionSol.md`・`_items.md`）。
  - あなたの試合: `user_w35.py`（user_w30.py を14体に広げた）。ほかのプレイヤーは、リメイクを除いたあなたのメイヘムの試合で数えた（第34波と同じ定義）。processed だけで第34波のシートの値（ほかのプレイヤーの人数・平均、スレッシュ・スウェインのあなたの値）が出ることを、自己テストで確かめた（`digest\user\_selftest.md`）。

## 結果（第35波）

### arammayhem: ティアリスト（データ日の確かめ）
- 12/2 14:53 の取り直し: 「Updated for Patch 26.23 · Data updated: 2026-11-29」。第34波の取得（13:03）の見出しも「Updated for Patch 26.23 · Data updated: 2026-11-29」で、同じでした。
- オレリオン・ソル（Aurelion Sol）: Tier S（順位の動きの表示なし）・勝率 50.17%・クラス Mage（ティアリストのページ）

### arammayhem: オレリオン・ソル（26.23・データ日 2026-11-29。スクリプトで取得）
- **見出し**: S・#24（Rank Δ 変化なし（表示なし））・勝率 50.17%・ピック率 11.82%
- **オーグメント**（ページ上の評価・順位 / 全体の評価・順位 / 出現率）
  - プリズム: 獄炎路 A+#9 / A+#23 / 15.53%、エウレカ S-#4 / S#9 / 12.62%、ジュエル ガントレット S#3 / S#8 / 9.04%、無限再帰 S+#1 / S#4 / 7.89%、狂気の化学者 S-#5 / S-#12 / 5.10%、クエスト: ウーグレット ウィッチキャップ A+#8 / S-#18 / 5.08%
  - ゴールド: 大魔導師のジュースボックス A+#9 / S-#14 / 21.69%、運命の武器 S+#1 / S+#1 / 12.87%、パンとチーズ B+#25 / B+#67 / 12.49%、変質: プリズム S#3 / S+#3 / 12.35%、ブンブン！ S#2 / S+#2 / 12.09%、偉大なる悪 A+#11 / A+#21 / 12.06%
  - シルバー: チャンネルはそのまま B+#18 / A-#56 / 18.22%、結氷 B+#17 / A-#54 / 16.50%、スタックサウルス・レックス S-#4 / A+#24 / 10.02%、サイフォン B#19 / B+#59 / 8.44%、ゴアドリンク S-#3 / A+#22 / 4.30%、浸食 A#11 / A#38 / 3.21%
- **コンボ欄**（0件。説明は英語の原文）: 
- **スキル**（最大にする順。ピック率 / 勝率）: Q＞E＞W 39.36% / 52.03%、Q＞W＞E 25.35% / 51.81%、E＞Q＞W 13.22% / 51.54%
- **スタート**（ピック率 / 勝率）: ロスト チャプター 8.50% / 53.07%、詰め替えポーション → ロスト チャプター 4.40% / 52.96%、ジャイアント ベルト → 女神の涙 1.92% / 53.27%、運命の灰 → 女神の涙 1.60% / 53.37%、ブラスティング ワンド → 増魔の書 0.82% / 54.03%
- **靴**: ソーサラー シューズ 18.80% / 50.03%、アイオニア ブーツ 2.33% / 49.63%、マーキュリー ブーツ 1.91% / 50.08%
- **コア上位5**: ロッド オブ エイジス → リーライ クリスタル セプター → ライアンドリーの仮面（11.67% / 51.43%）、黒炎のトーチ → リーライ クリスタル セプター → ライアンドリーの仮面（7.55% / 54.85%）、黒炎のトーチ → ライアンドリーの仮面 → リーライ クリスタル セプター（5.37% / 55.24%）、リーライ クリスタル セプター → ライアンドリーの仮面 → アークエンジェル スタッフ（4.35% / 53.51%）、ロッド オブ エイジス → リーライ クリスタル セプター → アークエンジェル スタッフ（3.52% / 49.12%）
- **完成品の上位5**: リーライ クリスタル セプター（88.71% / 51.90%）、ライアンドリーの仮面（74.72% / 52.95%）、ロッド オブ エイジス（40.33% / 50.08%）、黒炎のトーチ（39.70% / 53.48%）、シャドウフレイム（36.81% / 52.10%）
- **ページの履歴**（Stats history のスナップショット。日付はスナップショットの日。48件のうち 11/10 以降）

| スナップショット | パッチ | Tier・順位 | 勝率 | ピック率 |
|---|---|---|---|---|
| 2026-11-10 | 26.22 | S・#16 | 50.56% | 11.55% |
| 2026-11-12 | 26.22 | S・#16 | 50.59% | 11.59% |
| 2026-11-13 | 26.22 | S・#16 | 50.59% | 11.57% |
| 2026-11-14 | 26.22 | S・#16 | 50.61% | 11.55% |
| 2026-11-15 | 26.22 | S・#16 | 50.61% | 11.53% |
| 2026-11-16 | 26.22 | S・#16 | 50.60% | 11.49% |
| 2026-11-17 | 26.22 | S・#16 | 50.59% | 11.50% |
| 2026-11-18 | 26.22 | S・#16 | 50.58% | 11.53% |
| 2026-11-19 | 26.22 | S・#17 | 50.58% | 11.54% |
| 2026-11-20 | 26.22 | S・#17 | 50.81% | 11.62% |
| 2026-11-21 | 26.23 | A・#27 | 49.63% | 12.52% |
| 2026-11-23 | 26.23 | A・#32 | 49.36% | 12.69% |
| 2026-11-24 | 26.23 | A・#36 | 49.27% | 12.78% |
| 2026-11-25 | 26.23 | A・#31 | 49.41% | 12.69% |
| 2026-11-27 | 26.23 | S・#26 | 49.81% | 12.45% |
| 2026-11-28 | 26.23 | S・#25 | 49.95% | 12.24% |
| 2026-11-29 | 26.23 | S・#24 | 50.07% | 12.01% |
| 2026-11-30 | 26.23 | S・#24 | 50.17% | 11.82% |
- スナップショットの日付は、データ日の翌日とみられます（第30波と同じ見方。推測）。

### arammayhem: オーグメントの効果（オレリオン・ソルのページに出た18個）
- 出どころ: 第35波（今回取った説明文）、第34波（オーグメントの8ページ。12/2 13時台）、第30波（12ページ。11/30）、第3波（[メタメモ](meta_notes_26.23.md)の「### オーグメントの効果（arammayhem の説明文）」。全体の Tier・順位は 11/19 時点）。どれも英語の説明文のまま（第3波の表は、その表の書き方のまま）。
- オーグメントの勝率は載せない（Riot の開発者ポリシー）。

| レア度 | 日本語名 | 英語名 | ページ上の評価・順位 / 全体の評価・順位 / 出現率 | 説明文（出どころ） |
|---|---|---|---|---|
| プリズム | 獄炎路 | Infernal Conduit | A+#9 / A+#23 / 15.53% | 第3波の表（下） |
| プリズム | エウレカ | Eureka | S-#4 / S#9 / 12.62% | 第3波の表（下） |
| プリズム | ジュエル ガントレット | Jeweled Gauntlet | S#3 / S#8 / 9.04% | 第3波の表（下） |
| プリズム | 無限再帰 | Infinite Recursion | S+#1 / S#4 / 7.89% | 第3波の表（下） |
| プリズム | 狂気の化学者 | Mad Scientist | S-#5 / S-#12 / 5.1% | 第3波の表（下） |
| プリズム | クエスト: ウーグレット ウィッチキャップ | Quest: Wooglet's Witchcap | A+#8 / S-#18 / 5.08% | 第3波の表（下） |
| ゴールド | 大魔導師のジュースボックス | Warlock Juicebox | A+#9 / S-#14 / 21.69% | 第3波の表（下） |
| ゴールド | 運命の武器 | Weapon of Destiny | S+#1 / S+#1 / 12.87% | 第3波の表（下） |
| ゴールド | パンとチーズ | Bread and Cheese | B+#25 / B+#67 / 12.49% | Your champion's third basic ability (E) gains 100 ability haste.（第35波。サイトの全体 B+ #148・ピック率 18.65%・更新 Nov 30, 2026） |
| ゴールド | 変質: プリズム | Transmute: Prismatic | S#3 / S+#3 / 12.35% | 第3波の表（下） |
| ゴールド | ブンブン！ | BEES!!! | S#2 / S+#2 / 12.09% | 第3波の表（下） |
| ゴールド | 偉大なる悪 | Phenomenal Evil | A+#11 / A+#21 / 12.06% | Gain Phenomenal Evil Power. Phenomenal Evil Power: Generate a permanent stack of Phenomenal Evil each time you damage an enemy champion with ability damage. This effect cannot trigger more than once every second globally and once every 3 seconds from the same cast instance. For each stack, gain 1 ability power. If this is your second augment, start with 40 Phenomenal Evil stacks, granting you 40 ability power.（第35波。サイトの全体 S- #39・ピック率 26.63%・更新 Nov 30, 2026） |
| シルバー | チャンネルはそのまま | Don't Change the Channel | B+#18 / A-#56 / 18.22% | Gain a Shield for every second you spend Channeling.（第35波。サイトの全体 A- #124・ピック率 5.52%・更新 Nov 30, 2026） |
| シルバー | 結氷 | Ice Cold | B+#17 / A-#54 / 16.5% | Your slowing effects reduce the movement speed of targets by an additional 100.（第30波。更新 Nov 29, 2026） |
| シルバー | スタックサウルス・レックス | Stackosaurus Rex | S-#4 / A+#24 / 10.02% | When you gain permanent Stacks of an Ability, gain bonus Stacks on top!（第35波。サイトの全体 S- #43・ピック率 6.33%・更新 Nov 30, 2026） |
| シルバー | サイフォン | Siphon | B#19 / B+#59 / 8.44% | Damaging enemy champions with your chosen ability heals you.（第35波。サイトの全体 A- #130・ピック率 14.56%・更新 Nov 30, 2026） |
| シルバー | ゴアドリンク | Goredrink | S-#3 / A+#22 / 4.3% | 第3波の表（下） |
| シルバー | 浸食 | Erosion | A#11 / A#38 / 3.21% | Each instance of damage dealt to an enemy reduces their armor and magic resistance by 1.5% for 4 seconds, stacking up to 20 times for a total of 30% resistances reduction.（第35波。サイトの全体 A #83・ピック率 18.83%・更新 Nov 30, 2026） |

**第3波の表から写した行**（行をそのまま。全体の Tier・順位は 11/19 時点）

| 日本語名 | 英語名 | レア度 | 全体 Tier・順位 | 効果（原文） | 変更 |
|---|---|---|---|---|---|
| 獄炎路 | Infernal Conduit | プリズム | A+ #43 | Your Abilities apply an infinitely stacking Burn, dealing 2 to 20 (+ 2.8% bonus AD) (+ 1.2% AP) magic damage per second for 3 seconds. All your Burn effects lower your basic Ability Cooldowns by 0.08 seconds when they damage enemy champions. |  |
| エウレカ | Eureka | プリズム | S #15 | Gain ability haste equal to 30% AP. |  |
| ジュエル ガントレット | Jeweled Gauntlet | プリズム | S #14 | Your abilities can now critically strike for (145% + bonus critical damage ) damage. Additionally, gain 25% (+ 4.5% per 100 AP) critical strike chance. If both Jeweled Gauntlet and Vulnerability are equipped, only rolls the critical strike chance of the augment that has the higher critical damage (or either if equal). |  |
| 無限再帰 | Infinite Recursion | プリズム | S #7 | Gain 60 ability haste, increased by 3 each time you score a champion takedown. |  |
| 狂気の化学者 | Mad Scientist | プリズム | S #18 | Upon acquiring this augment and each time you respawn, gain either 30% adaptive force, 20% bonus health, and 40% increased size or 70 ability haste, 40% bonus movement speed, and 40% reduced size. |  |
| ウーグレット ウィッチキャップ | Quest: Wooglet's Witchcap | プリズム | S- #39 | Gain a Needlessly Large Rod. Quest: Obtain Rabadon's Deathcap and Zhonya's Hourglass. Reward: Upon completing your Quest, convert the items you obtained for the quest into Wooglet's Witchcap. |  |
| 大魔導師のジュースボックス | Warlock Juicebox | ゴールド | S #21 | Gain the required number of Omnivamp. |  |
| 運命の武器 | Weapon of Destiny | ゴールド | S+ #1 | The first Legendary Item you buy gets stronger stats with every takedown. | 26.22 弱体化 |
| 変質: プリズム | Transmute: Prismatic | ゴールド | S+ #3 | Gain one random Prismatic augment, excluding the other two offerings in your current assortment. |  |
| ブンブン！ | BEES!!! | ゴールド | S+ #2 | Your abilities occasionally fling an exploding beehive at your enemies that deals damage, slows, and applies On-Hit effects. | 26.22 弱体化 |
| ゴアドリンク | Goredrink | シルバー | S- #34 | Gain 15% omnivamp. |  |

**同じ節の「wiki で補った数値」から写したもの**

| オーグメント | wiki の値 | arammayhem の説明文との違い |
|---|---|---|
| 大魔導師のジュースボックス | オムニヴァンプ 10%（＋魔力100ごとに3%） | 説明文は数値なし |

### arammayhem: コンボ欄
- 0件

### メイヘムの調整（wiki。第34波の保存（12/2 13:12）を使い回した）
- 出典: [ARAM: Mayhem](https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem) の「List of mode overrides」と、Module:ChampionData の aram の値（`mayhem_overrides.py`）。
- メイヘムの調整＝ARAM の調整に、メイヘムの上乗せを重ねたもの。メイヘムの表の「changed to X from Y」の Y は ARAM の値（X がメイヘムでの値）。

| チャンプ | ARAM の調整（Module の aram） | メイヘムの表（原文） | wiki の Last changed（Module） |
|---|---|---|---|
| オレリオン・ソル（Aurelion Sol） | なし | 表に無し（ARAM の調整のまま） | V26.22 |
- wiki のページの編集者の注記（原文）: 「In the table below, assume the fork date of the in-game table to be 25.17, per the latest observations」。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとみられ、今の ARAM の値と同じとは限りません（第30波と同じ）。
- 同じページの「Health relic」の行（原文の要約）: 範囲の回復は、減った体力の22%（通常は16%）。マナの回復も、減ったマナの22%（通常は16%）（第30波と同じ）。

### wiki: ARAM の調整の元のデータ（Module:MapChanges/data/aram。第34波の保存）
```
["Aurelion Sol E"] = [=[
    * Cooldown changed to 14 seconds.
    ]=],
```

### Data Dragon 16.23.1: スキル説明とヒント（第24波の DD のまとめ）

#### オレリオン・ソル（Aurelion Sol・id AurelionSol・key 136）

- 称号: 星を創りし者 / タグ: Mage / 難易度: 7 / リソース: マナ
- P 宇宙の創造者（Cosmic Creator）: 攻撃スキルを敵に命中させると、「星屑」のスタックを獲得できる。このスタックは各スキルを恒久的に強化する。
- Q 星炎の息吹（Breath of Light）: CD 3 / 射程 750 / コスト 30/35/40/45/50 / 数秒間詠唱して炎を吹き出し、最初に命中した敵にダメージを与え、その周囲の敵にはそれよりも少ないダメージを与える。敵に直接炎を吹きかけている間は、毎秒追加ダメージを与える。このダメージは獲得した「星屑」の数に応じて増加する。このスキルの対象がチャンピオンだった場合、「星屑」を獲得できる。
- W 天空への飛翔（Astral Flight）: CD 22/20/18/16/14 / 射程 1500 / コスト 50/55/60/65/70 / 飛翔して、指定方向に地形を超えて移動する。飛翔している間も、他のスキルを発動できる。また、飛翔中は「星炎の呼吸」のクールダウンおよび最大詠唱時間がなくなり、与えるダメージが増加する。 自身がダメージを与えた敵チャンピオンがその直後に倒されるたびに、このスキルの残りクールダウンが短縮される。 獲得した「星屑」の数に応じて、このスキルの最大射程が増加する。
- E 特異点（Singularity）: CD 12 / 射程 750 / コスト 90 / ブラックホールを召喚して敵にダメージを与え、ゆっくりとその中心に向かって引き寄せる。敵がブラックホールの範囲内で倒されるたびに、「星屑」を獲得する。また、敵チャンピオンを範囲内に捕らえている間も、毎秒「星屑」を獲得できる。ブラックホールの中心部は、体力が最大体力の一定割合を下回っている敵に、とどめを刺すことができる。「星屑」の数に応じて「特異点」の効果範囲が増加し、とどめを刺せる体力割合の基準値が上昇する。
- R 星の邂逅/崩れ落つ天穹（Falling Star / The Skies Descend）: CD 120/110/100 / 射程 1250 / コスト 100 / 星の邂逅: 地上に星を降らせ、その衝撃で敵に魔法ダメージを与えて、スタンさせる。また、命中した敵チャンピオン1体ごとに「星屑」を獲得する。「星屑」を一定数獲得すると、次に使用する「星の邂逅」が「崩れ落つ天穹」に変化する。 崩れ落つ天穹: 天空から巨大な星を引き寄せる。この星は落下時の効果範囲とダメージが増加しており、敵をスタンではなくノックアップさせる。また、落下時の効果範囲の端から衝撃波が広がり、命中した敵にダメージとスロウ効果を与える。獲得した「星屑」の数に応じて、「星の邂逅」と「崩れ落つ天穹」は落下時の効果範囲が増加する。
- allytips（味方向け）:
  - （なし）
- enemytips（敵向け）:
  - （なし）

### Data Dragon 16.23.1: アイテムの説明（オレリオン・ソルの表と、あなたの最終ビルド、ほかのプレイヤーの最終ビルドに出たもの。SR の行）
- 出典: 第24波の DD のまとめ（`_items.md`。HTML を除いた説明）。値が空になっている所は、DD の説明文に数値が入っていないものです。

- **ロッド オブ エイジス**（Rod of Ages・6657・2600G）: 魔力45 体力350 マナ500 時空の超越者 このアイテムの付与ステータスは、60秒ごとに体力が10、マナが30、魔力が3ずつ増加する。この効果は10回までスタックする。最大スタックになると、チャンピオンレベルが1増加する。 久遠 チャンピオンからダメージを受けると、ダメージの10%をマナとして回復する。 スキルを発動すると消費したマナの25%分の体力を回復する。
- **リーライ クリスタル セプター**（Rylai's Crystal Scepter・3116・2600G）: 魔力65 体力400 ライムフロスト 攻撃スキルが、敵に1秒間30%のスロウ効果を与える。
- **ライアンドリーの仮面**（Liandry's Torment・6653・3000G）: 魔力60 体力300 苦悶 ダメージスキルが敵を燃やし、3秒間、最大体力の2%の魔法ダメージを毎秒与える。 重苦 敵チャンピオンと戦闘状態の間、与えるダメージが毎秒2%(最大6%)増加する。
- **黒炎のトーチ**（Blackfire Torch・2503・2800G）: 魔力80 マナ600 スキルヘイスト20 悪意の炎 ダメージスキルが3秒間、の追加魔法ダメージを与える。 黒炎 「悪意の炎」の影響を受けた敵チャンピオン、エピックモンスター、大型モンスター1体ごとに、魔力が4%増加する。
- **アークエンジェル スタッフ**（Archangel's Staff・3003・2900G）: 魔力70 マナ600 スキルヘイスト25 畏怖 増加マナの1%にあたる魔力を獲得する。 マナフロー (8秒、最大5チャージ) スキルが命中すると最大マナが5(相手がチャンピオンの場合は2倍)増加する。 最大マナが360になると、「セラフ エンブレイス」に変化する。
- **シャドウフレイム**（Shadowflame・4645・3200G）: 魔力110 魔法防御貫通15 シンダーブルーム 体力が40%未満の敵に対する魔法ダメージおよび確定ダメージがクリティカルとなり、ダメージが20%増加する。
- **ソーサラー シューズ**（Sorcerer's Shoes・3020・1100G）: 魔法防御貫通12 移動速度45
- **アイオニア ブーツ**（Ionian Boots of Lucidity・3158・900G）: スキルヘイスト10 移動速度45 アイオニアン・インサイト 10のサモナースペルヘイストを獲得する。
- **マーキュリー ブーツ**（Mercury's Treads・3111・1250G）: 魔法防御20 移動速度45 行動妨害耐性30%
- **ロスト チャプター**（Lost Chapter・3802・1200G）: 魔力40 マナ300 スキルヘイスト10 啓発 レベルアップすると最大マナの20%を3秒かけて回復する。
- **詰め替えポーション**（Refillable Potion・2031・150G）: 発動効果(チャージ2回) 体力を12秒間かけて100回復する。 ショップを訪れるとチャージが補充される。
- **ジャイアント ベルト**（Giant's Belt・1011・900G）: 体力350
- **女神の涙**（Tear of the Goddess・3070・400G）: マナ240 マナフロー (8秒、最大4チャージ) スキルが命中すると最大マナが3(相手がチャンピオンの場合は2倍)増加する。最大360。 手助け 通常攻撃がミニオンに5の物理ダメージを追加で与える。
- **運命の灰**（Fated Ashes・2508・900G）: 魔力30 発火 ダメージスキルが3秒間かけて15の追加魔法ダメージを与える。 モンスターには追加で45の魔法ダメージを与える。
- **ブラスティング ワンド**（Blasting Wand・1026・850G）: 魔力45
- **増魔の書**（Amplifying Tome・1052・400G）: 魔力20
- **ラバドン デスキャップ**（Rabadon's Deathcap・3089・3500G）: 魔力130 マジカルオーパス 合計魔力を30%増加させる。
- **ヴォイド スタッフ**（Void Staff・3135・3000G）: 魔力95 魔法防御貫通40%
- **セラフ エンブレイス**: 見つからず（`_items.md` の SR の行に無い）
- **ブラッドレターの呪い**（Bloodletter's Curse・8010・2900G）: 魔力65 体力400 スキルヘイスト15 邪悪な腐敗 スキルや固有スキルでチャンピオンに魔法ダメージを与えると、6秒間、対象の魔法防御を7.5%低下させる(4回スタック可能)。
- **悲愴な仮面**（Haunting Guise・3147・1300G）: 魔力30 体力200 狂気 敵チャンピオンと戦闘状態の間、毎秒2%の追加ダメージを与える(最大6%)。

**材料（Data Dragon 16.23.1 の item.json の `from`。コアに出た完成品）**

- ロッド オブ エイジス（2,600G） ＝ ブラスティング ワンド ＋ 久遠のカタリスト
- リーライ クリスタル セプター（2,600G） ＝ ブラスティング ワンド ＋ ジャイアント ベルト ＋ 増魔の書
- ライアンドリーの仮面（3,000G） ＝ 悲愴な仮面 ＋ 運命の灰
- 黒炎のトーチ（2,800G） ＝ ロスト チャプター ＋ 運命の灰
- アークエンジェル スタッフ（2,900G） ＝ 女神の涙 ＋ ロスト チャプター ＋ フィンディッシュの古書

### wiki: オレリオン・ソル（エージェントの読み取り。`research\aurelionsol_wiki.md` をそのまま入れた）
#### wiki: オレリオン・ソルのスキル（情報欄の「Last changed」は V26.22）
- 出典: LoL wiki（英語版）の `Aurelion_Sol`・`Aurelion_Sol/Patch_history`・`Aurelion_Sol/Strategy` です。2026-12-02 14:54 にスクリプトで保存した HTML と、その本文のテキストを読みました（ネットには出ていません）。
- 版: Aurelion_Sol は oldid=3952788、Patch_history は oldid=4092047、Strategy は oldid=3841157 です。
- 「Last changed」の照合: 情報欄の V26.22 は、Module:ChampionData の `changes = "V26.22"`（`SP\dl\wiki\championdata_raw.lua`）と一致します。変更履歴のいちばん新しい見出し（V26.22）とも一致します。
- 名前: Stardust は、DD の日本語で「星屑」です。以下も「星屑」と書きます。
- 回復・シールド: どのスキルにもありません（読めた範囲）。

- **パッシブ**（Cosmic Creator・宇宙の創造者）: スキルで星屑（Stardust）を溜めて、各スキルを強くします。
  - 仕組み: ダメージを与えるスキルを敵に当てると、星屑が溜まります。星屑は消えません。原文「Aurelion Sol's damaging abilities against enemies generate him permanent stacks of Stardust, which gradually augments his abilities」
  - 強くなるもの1: Q のバーストに、対象の最大体力に応じた追加の魔法ダメージが付きます。
  - 強くなるもの2: W の距離が伸びます。
  - 強くなるもの3: E の外側と内側の半径が広がります。処刑できる体力の割合も上がります。
  - 強くなるもの4: R（星の邂逅・崩れ落つ天穹）の落下の範囲が広がります。
  - 照合: この4つは、パッシブの短い説明と詳しい説明の2か所で一致します。
  - 溜まり方（Q）: 同じ主対象を1秒焼くたびのバーストで、主対象がチャンピオンなら 2 です。原文「additionally generates 2 Stardust if they are a champion」。照合: V14.3 の修正（February 7th Hotfix）「Stardust stack per champion burst reduced to 2 from 3.」と一致します。
  - 溜まり方（E の中にいた時間）: E が終わった後に、敵チャンピオンが中にいた1秒ごとに 1 です。原文「After Singularity ends, it generates 1 Stardust for each full second that enemy champions were inside it」
  - 溜まり方（E の中で倒れた敵）: チャンピオンとエピックモンスターが 2、大型ミニオンと大型モンスターが 2、小型ミニオンと小型モンスターが 1 です。照合: V14.3「Stardust stacks per champion and epic monster takedown reduced to 2 from 5.」「Stardust stacks per large minion and monster takedown reduced to 2 from 3.」と一致します。
  - 溜まり方（R）: 星の邂逅が当たった敵チャンピオン1体ごとに 5 です。原文「This generates 5 Stardust for each enemy champion hit.」。照合: V13.3 の説明「Falling Star grants 5 Stardust for each enemy champion hit.」と一致します。
  - 記載が無いもの: W と崩れ落つ天穹の節には、星屑が溜まるという文がありません。
  - 伸び方（Q）: バーストに「(+ (3.1% Stardust)% of target's maximum health)」が付きます。星屑1つで、最大体力の 0.031% です。照合: V13.3「Bursts deal bonus magic damage equal to (0.031% Stardust stacks) of the target's maximum health.」と一致します。モンスターには、この部分が 300 までです。
  - 伸び方（W）: 距離は「1500 (+ 7.5 × Stardust)」です。星屑1つで +7.5 です。照合: V13.3「Range is increased by 7.5 units per Stardust.」と一致します。
  - 伸び方（E の範囲）: 外側は「√(275² + 16.93² × Stardust)」、内側は「√(137.5² + 8.46² × Stardust)」です。275 と 137.5 の吹き出しは「Radius at 0 Stardust」です。照合: V13.3 の説明の欄と同じ式です。
  - 伸び方（E の処刑）: 「5% (+ 2.6% per 100 Stardust)」です。星屑100で +2.6% です。照合: V13.3「execution threshold increased by 2.6% Stardust stacks」と一致します。
  - 伸び方（R）: 星の邂逅は「√(275² + 16.93² × Stardust)」です。崩れ落つ天穹の落下は「√(388.91² + 21.85² × Stardust)」です。崩れ落つ天穹の衝撃波（5000）は伸びません（「The shockwave's radius is fixed.」）。
  - 式の読み方: 根号の中が、星屑1つごとに同じ分だけ増えます。そのため、星屑1つごとに、同じ分だけ面積が増えます。半径の伸びは、星屑が多いほど小さくなります（計算）。
  - E の内側と外側の比: 注に「Singularity's relative size and ratio stays the same when affected by Cosmic Creator's size modifier.」とあります。式でも、内側は外側の半分です（137.5 ÷ 275 ＝ 0.5、8.46 ÷ 16.93 ≒ 0.5。計算）。
  - 例（wiki の式からの計算。半径は四捨五入）:
    - 星屑 0: Q +0%、W 1500、E 外側 275・内側 137.5・処刑 5%、星の邂逅 275、崩れ落つ天穹 388.91（3つとも欄の表示どおり）。
    - 星屑 100: Q +3.1%、W 2250、E 外側 323・内側 161・処刑 7.6%、星の邂逅 323、崩れ落つ天穹 446。
    - 星屑 200: Q +6.2%、W 3000、E 外側 365・内側 182・処刑 10.2%、星の邂逅 365、崩れ落つ天穹 497。
    - 星屑 300: Q +9.3%、W 3750、E 外側 402・内側 201・処刑 12.8%、星の邂逅 402、崩れ落つ天穹 543。
  - 欄: 照準は「Passive」、対象は「Self」です。
  - モード別: ARAM の違いは記載なしです（下の表）。

- **Q**（Breath of Light・星炎の息吹）: 方向を指定して、炎のビームを吐き続けます。
  - 欄の値: コスト「30 / 35 / 40 / 45 / 50 Mana (+ 7.5 / 8.75 / 10 / 11.25 / 12.5 Mana per 0.25 seconds)」。CD 3。詠唱「none」。射程「750 – 920 (based on level)」。QUEUE THRESHOLD 0.25。Turn rate「180°/s」。
  - コストの吹き出し（HTML）: 「Cost for mana per 0.25 seconds starts being paid after 1.25 seconds into the channel.」。0.25秒ごとのマナは、吐き始めて1.25秒後から払います。
  - コストの照合: 欄と V26.17「Initial mana cost reduced to 30 / 35 / 40 / 45 / 50 from 35 / 40 / 45 / 50 / 55.」「Mana cost per 0.25 seconds reduced to 7.5 / 8.75 / 10 / 11.25 / 12.5 from 8.75 / 10 / 11.25 / 12.5 / 13.75.」で一致します。1.25秒は V14.14「Initial delay for mana cost per interval increased to 1.25 seconds from 0.5.」と一致します。
  - 合計のマナ（注。1か所だけ）: 最大の時間まで吐くと「90 / 105 / 120 / 135 / 7937.5」です。
  - 合計のマナの計算: ランク1〜4は、最初のコスト ＋ 0.25秒ごとのコスト × 8 と合います（計算）。ランク5は、同じ数え方だと 7987.5 で、表示と 50 違います（計算。どちらが正しいかは確かめられない）。
  - CD: 3秒です。吹き出しは「Starts post-effect」（吐き終わってから始まる）です。照合: 欄、ページ下の吹き出し「COOLDOWN: 3」、DD の CD 3 で一致します。
  - 射程: レベル1で 750 です。1レベルごとに +10 で、レベル18で 920 です（HTML の表「750;760;…;920」）。DD は 750 です。
  - 吐ける時間（ランク1〜4）: 最大 3.25秒です。原文「Aurelion Sol charges for up to 3.25 seconds to exhale a beam of starfire」。照合: V13.3 の説明も 3.25秒です。
  - 吐ける時間（ランク5）: 160秒です。原文「At rank 5, Breath of Light's channel duration is increased to 160 seconds.」。照合: V13.5「New Effect: Channel duration at maximum rank now lasts 160 seconds.」と一致します。
  - 食い違い（ランク5）: 短い説明は「At max rank, Breath of Light's channel duration may last indefinitely.」（いつまでも）です。詳しい説明は 160秒です。両方を記録します。
  - 押し続けると: このスキルは、常にクイックキャストです（「This ability always employs Quick cast.」）。V13.4 に「Bug Fix: Channel is now properly cancelled when the ability key was released from input.」とあります。キーを押している間だけ吐き続け、離すと止まる、と読めます（推測。今のページに直接の文はありません）。
  - 再使用: 時間内にもう一度使うと、早めに止まります（「Recast: Aurelion Sol ends Breath of Light early.」）。時間が切れると、自動で止まります。
  - すぐ止めたとき: 最初の0.25秒以内に止めると、1秒の「lockout」（使えない時間）になります。CD にはなりません。原文「If the channel is cancelled within the first 0.25 seconds, Breath of Light is placed on a 1-second lockout but does not go on cooldown.」
  - すぐ止めたときの照合: V13.4 の文は「Now is placed on a 1-second cooldown」です。「cooldown」と「lockout」で、言い方が違います（両方を記録）。
  - 向き: 吐きながら、ビームの向きを変えられます。回る速さは 180°/s です（1か所だけ）。
  - 当たり方: ビームは、最初に当たった敵で止まります。その敵（主対象）を焼いて、見えるようにします（Standard sight）。
  - 当たり方の続き: 主対象と周りの敵に、0.125秒ごとに魔法ダメージを与えます。周りの敵（2番目以降）へのダメージは 50% です。照合: V13.3 の説明も「every 0.125 seconds」「50%」です。
  - ダメージ（0.125秒ごと）: 5.625 / 7.5 / 9.375 / 11.25 / 13.125 (+ 6.875% AP)。周りの敵は 2.8125 / 3.75 / 4.6875 / 5.625 / 6.5625 (+ 3.4375% AP)。
  - ダメージ（1秒あたり）: 45 / 60 / 75 / 90 / 105 (+ 55% AP)。周りの敵は 22.5 / 30 / 37.5 / 45 / 52.5 (+ 27.5% AP)。
  - ダメージの照合: 0.125秒ごと × 8 が、1秒あたりと一致します（計算）。1秒あたりは V13.21「Base damage per second increased to 45 / 60 / 75 / 90 / 105 from 15 / 25 / 35 / 45 / 55.」「AP ratio per second reduced to 55% AP from 60% AP.」と一致します。
  - 最大の合計（吹き出し「Ranks 1-4」。ランク1〜4だけ）: 146.25 / 195 / 243.75 / 292.5 (+ 178.75% AP)。周りの敵は 73.125 / 97.5 / 121.875 / 146.25 (+ 89.375% AP)。
  - 最大の合計の照合: 1秒あたり × 3.25秒 と一致します（計算）。バーストの分は入っていません（計算）。
  - バースト: 同じ主対象を1秒焼くたびに、追加の魔法ダメージ 60 / 70 / 80 / 90 / 100 (+ 30% AP) (+ (3.1% Stardust)% of target's maximum health) を与えます。
  - バーストの続き: 主対象がチャンピオンなら、星屑 2 です。モンスターへの最大体力の部分は、300 までです。照合: 300 は、V13.3 の説明「The damage based on the target's health ratio is capped at 300 against monsters.」と一致します。
  - バーストの照合: 60〜100 は V25.22「Burst base damage increased to 60 / 70 / 80 / 90 / 100 from 55 / 65 / 75 / 85 / 95.」と一致します。30% AP は V14.4「Burst AP ratio reduced to 30% AP from 35% AP.」と一致します。
  - バーストのタイマー: 主対象に付き、0.2秒ごとに進みます（1か所だけ）。2つの表示は「「 5 completed intervals, 」「 1 full second, 」」です。5回（＝1秒）で、バーストが出ます。新しい主対象にも付きます。
  - タイマーが戻るとき: 焼かれなくなってから1秒以内に当たらないと、0に戻ります。原文「It falls off and resets to zero if a target is not hit within 1 second of no longer being afflicted by the burn.」
  - バーストの見た目: 吹き出しは「Cosmetic critical strike」です（会心のような表示で、見た目だけ）。
  - 吐いている間（表）: 通常攻撃・スキル・移動で止まります（「Attacking | Interrupts」「Abilities | Interrupts」「Movement | Interrupts」）。W の飛行中は別です（W の項）。
  - 吐いている間のアイテム: シュレリアの戦歌・妖夢の霊剣・ランデュイン オーメンは使えます。ヘクステック ロケットベルトは使えません。ほかのアイテムの発動効果は、Q を止めます。消耗品は使えます。
  - 吐いている間のスペル: バリア・クラリティ・クレンズ・イグゾースト・ゴースト・ヒール・イグナイト・スマイトは使えます。テレポートは使えません。フラッシュ・リコール・Hexflash（日本語名見つからず。ルーンのヘクステックフラッシュネイターの効果）は、Q を止めます。マーク（雪玉）は、表にありません。
  - 止める行動妨害（吹き出し）: 「Airborne • Disrupt • Forced Action (Berserk, Charm, Fear, Flee, Taunt) • Silence and Polymorph • Sleep • Stasis • Stun and Suspension • Suppression」。死亡でも止まります。
  - スペルシールド: バーストだけを防ぎます（「Spell shield will only block the burst damage.」）。
  - ダメージの分類: バーストは persistent damage、ビームは persistent area damage です。照合: V26.12「Undocumented: Damage dealt by the burst is now tagged as persistent damage.」と一致します。
  - 投射物: 「Not Blocked」です。
  - ミニオン: チャンピオンへのバーストで、近くの敵ミニオンに狙われます（「Breath of Light's bursts against an enemy champion will aggro nearby enemy minions.」）。
  - モード別: ARAM の違いは記載なしです（下の表）。

- **W**（Astral Flight・天空への飛翔）: 指定の方向へ飛びます。飛行中は Q が強くなります。
  - 欄の値: コスト 50 / 55 / 60 / 65 / 70 マナ。CD 22 / 20 / 18 / 16 / 14。詠唱「0.4 • None」。射程「1500 (+ 7.5 × Stardust)」。速さ「340 + 100% movement speed • 170 + 50% movement speed」。QUEUE THRESHOLD「0.35 • 0.35」。
  - 欄の吹き出し（HTML）: 0.4 は「Initial cast (0.375, rounded to the next game tick)」、None は「Recast」です。速さの前は「Dash speed」、後は「Dash speed while channeling Breath of Light」です。
  - CD の照合: 欄、ページ下の吹き出し「COOLDOWN: 22 / 20 / 18 / 16 / 14」、V26.17「Cooldown reduced to 22 / 20 / 18 / 16 / 14 seconds from 22 / 20.5 / 19 / 17.5 / 16.」、DD で一致します。吹き出しは「Starts post-effect」です。
  - コストの照合: 欄、V14.3「Mana cost reduced to 50 / 55 / 60 / 65 / 70 from 80 / 85 / 90 / 95 / 100.」、DD で一致します。
  - 距離の照合: 1500 は、V14.15「Base range reduced to 1500 units at all ranks from 1500 / 1600 / 1700 / 1800 / 1900.」と DD の 1500 で一致します。星屑の分は、パッシブの項です。
  - 速さの照合: 340 は V25.22「Base speed increased to 340 from 335.」と一致します。Q 中の半分は、説明文「Astral Flight's dash speed is reduced by 50% during its channel」と一致します。
  - 効果: 指定の方向へ飛びます（ダッシュ）。地形を越えます（DD「指定方向に地形を超えて移動する」）。Q の CD をリセットします（「resets Breath of Light's cooldown」）。
  - 飛行中の視界: 地形にさえぎられない視界（unobstructed vision）を持ちます。
  - 飛行中の Q: CD なし、最大の時間なし、バースト以外の固定値のダメージが増えます。原文「Breath of Light has no cooldown and maximum channel duration and its non-burst flat damage is increased」
  - 飛行中の Q の倍率: W のランクで 108 / 109 / 110 / 111 / 112% です（「Breath of Light Flat Damage Modifier」）。照合: V14.3 の修正「Breath of Light bonus damage reduced to 8 / 9 / 10 / 11 / 12% from 18 / 20 / 22 / 24 / 26%.」と一致します。
  - 「flat damage」の意味: AP の係数を除いた、基本の値の部分とみられます（推測）。
  - 飛行中のスキル: どのスキルも使えます。E か R を使うと、Q はいったん止まり、そのあと自動で使われます。W が終わったときも同じです。原文「Breath of Light's channel will be interrupted if Astral Flight ends or Singularity or Falling Star / The Skies Descend is cast during the flight, but the ability will automatically be cast afterwards.」
  - 「the ability」が Q である照合: V13.3 の修正（February 8th Hotfix）の Q の項に「Bug Fix: Now properly casts automatically after being cancelled from Astral Flight ending or Singularity being cast during the flight.」とあります（Patch_history 408行目）。
  - 飛行中の E・R の射程: 射程の外を指しても、最大の射程で出ます（E・R の欄「Target at maximum range (clamped) if cast within 200 units beyond it or during Astral Flight.」）。
  - 再使用: 飛び始めて0.5秒後から、もう一度使うと止まれます。着くと、自動で止まります。照合: V13.3 の説明と同じです。
  - CD の戻り方: チャンピオンにダメージを与えてから3秒以内にテイクダウン（キルかアシスト）を取ると、今の CD が「全体の CD の 90%」減ります。原文「Scoring a champion takedown within 3 seconds of damaging them reduces Astral Flight's current cooldown by 90% of its total cooldown.」
  - CD の戻り方の照合: V13.3 の説明と同じ文です。短い説明は「refunds a large portion」です。
  - 飛行中のテイクダウン: 飛行が終わってから、CD が減ります（「If a takedown is scored while Astral Flight is active, the cooldown will be reduced after it ends.」）。
  - 落とされる条件: 飛行中に移動不能の行動妨害（immobilizing）を受けると、落とされます（knockdown）。吹き出し「This mobility ability is a dash and will be interrupted by displacement or knockdown effects.」
  - 飛べない条件: 詠唱の間に移動不能か釘付け（grounded）になると、飛びません。吹き出し「This ability is disabled while the user is rooted or grounded.」
  - 試合の始め: 最初の15秒は使えません（「Astral Flight cannot be used in the first 15 seconds of the game.」。1か所だけ）。
  - 飛行中（表）: 通常攻撃と移動で止まります。スキルは使えます（「Allowed」）。
  - 飛行中のアイテム: ほかのアイテムの発動効果は使えます。ゾーニャの砂時計とヘクステック ロケットベルトで止まります。消耗品は使えます。
  - 飛行中のスペル: バリア・クラリティ・クレンズ・イグゾースト・ゴースト・ヒール・イグナイト・スマイト・Hexflash（日本語名見つからず）は使えます。テレポートとリコールは使えません。フラッシュで止まります。マーク（雪玉）は、表にありません。死亡でも止まります。
  - モード別: ARAM の違いは記載なしです（下の表）。

- **E**（Singularity・特異点）: 指定の地点にブラックホールを出し、中の敵を削りながら中心へ引き寄せます。
  - 欄の値: コスト 90 マナ。CD 12。詠唱 0.2。射程「750 – 920 (based on level)」。範囲（EFFECT RADIUS）「√(275² + 16.93² × Stardust)」。内側（INNER RADIUS）「√(137.5² + 8.46² × Stardust)」。QUEUE THRESHOLD 0.35。
  - ARAM・メイヘムの CD: 14秒です（通常より +2秒）。原文（ARAM differences）「Cooldown changed to 14 seconds.」
  - ARAM の CD の照合: `SP\dl\wiki\mapchanges_aram_raw.lua`（Module:MapChanges/data/aram）の「["Aurelion Sol E"]」の行「* Cooldown changed to 14 seconds.」と一致します。メイヘムの表に行が無いので、メイヘムも 14秒です（`mayhem_overrides.md` の説明による）。
  - 通常の CD の照合: 欄、ページ下の吹き出し「COOLDOWN: 12」、V13.6「Cooldown increased to 12 seconds at all ranks from 12 / 11.5 / 11 / 10.5 / 10.」、DD で一致します。吹き出しは「Starts post-effect」です。
  - コストの照合: 欄、V14.15「Mana cost increased to 90 from 80.」、DD で一致します。
  - 食い違い（詠唱）: 欄は 0.2 です。V13.3 の説明の欄は「Cast Time: 0.25 seconds」です。その後の変更は、変更履歴に見つかりません。両方を記録します。
  - 射程: レベル1で 750、1レベルごとに +10、レベル18で 920 です（HTML の表）。この表は、19個目から 1150 まで続きます（「displayMaxColumn=18」）。DD は 750 です。
  - 出方: 詠唱の始めから0.5秒後に、ブラックホールが出ます（吹き出し「From start of cast time」）。5秒続きます。その場所の視界を出します。照合: V13.3 の説明も 0.5秒と5秒です。
  - ダメージ（0.25秒ごと）: 2.5 / 4 / 5.5 / 7 / 8.5 (+ 3 / 3.25 / 3.5 / 3.75 / 4% AP)。
  - ダメージ（合計）: 50 / 80 / 110 / 140 / 170 (+ 60 / 65 / 70 / 75 / 80% AP)。
  - ダメージの照合: 合計は V26.22「Total base damage increased to 50 / 80 / 110 / 140 / 170 from 50 / 75 / 100 / 125 / 150.」「Total AP ratio increased to 60 / 65 / 70 / 75 / 80% AP from 60% AP at all ranks.」と一致します。0.25秒ごと × 20 が、合計と一致します（計算）。
  - 引き寄せ: 中の敵は、中心に着くまで引き寄せられます（kinematics）。ミニオンとモンスターは、移動速度が 0 に固定されます。
  - 引き寄せの性質（用語の説明）: 行動を止める効果ではありません（「It does not disable any of the unit's actions.」）。ふつうの移動以外の移動（ダッシュなど）をしている相手には、効きません。
  - 引き寄せを防ぐもの（用語の説明）: 行動妨害の無効と、移動させる効果の無効です。範囲から出ると外れます。
  - 縁の差: ダメージは相手の端（edge）で当たります。引き寄せは、相手の中心で判定します。そのため、ダメージだけ受けて引き寄せられない縁があります（「This makes a slight fringe where targets may be damaged without displacing them.」）。
  - 処刑: 中心にいる敵は、最大体力の「5% (+ 2.6% per 100 Stardust)」を下回ると処刑されます。エピックモンスターは除きます。照合: V13.3 の説明も同じです。
  - 内側の半径の意味: V13.3 の説明の欄の吹き出し（HTML）では、内側の式が「Kill radius」（処刑の範囲）と「Center no-pull radius」（引き寄せない中心）です。外側の式は「Damage radius」と「Kinematic pull radius」です。今の欄の吹き出しは「Radius at 0 Stardust」だけです。
  - 星屑: 上のパッシブの項です。
  - クローン: チャンピオンとして数えます。範囲内で倒すと、星屑も溜まります。
  - スペルシールド: ダメージを1回だけ防ぎます。
  - ミニオン: チャンピオンを処刑すると、近くの敵ミニオンに狙われます。
  - 射程の外: 射程より200以内の外を指すと、最大の射程で出ます。W の飛行中も同じです。それより遠いと、歩いて近づきます。
  - ダメージの分類: persistent area damage（「AOE DOT damage」）です。

- **R**（Falling Star・星の邂逅 / The Skies Descend・崩れ落つ天穹）: 遅れて落ちる星で、範囲の敵を止めます。星屑 75 ごとに、強い崩れ落つ天穹に変わります。
  - 星の邂逅の欄: コスト 100 マナ。CD 120 / 110 / 100。詠唱「none」。射程 1250。範囲「√(275² + 16.93² × Stardust)」（吹き出し「Radius at 0 Stardust」）。QUEUE THRESHOLD 0.35。
  - 星の邂逅の欄の照合: CD は、ページ下の吹き出し「COOLDOWN: 120 / 110 / 100」と DD で一致します。射程 1250 とコスト 100 は、DD と V13.3 の説明で一致します。
  - 星の邂逅の効果: 1.25秒後に星が落ちます。魔法ダメージ 150 / 250 / 350 (+ 75% AP) を与えます。当たった敵を、1秒スタンさせます。
  - 星の邂逅の照合: 75% AP は V14.14「AP ratio increased to 75% AP from 65% AP.」と一致します。スタン1秒は V13.6「Stun duration reduced to 1 second from 1.25.」と一致します。1.25秒は V13.3 の説明と一致します。
  - 星屑: 当たった敵チャンピオン1体ごとに 5 です。
  - 変わる条件: 原文「Once Falling Star has been learned, gathering 75 Stardust causes the next cast of Falling Star to transform into The Skies Descend, empowering the impact with new effects.」
  - 変わる条件（注）: 原文「Aurelion Sol will transform Falling Star into The Skies Descend each time he gathers 75 Stardust from the last time he used the empowered cast, or once he has gathered that amount after learning the ability.」
  - 変わる条件の読み方: R を覚えてから星屑 75 で変わります。そのあとは、崩れ落つ天穹を使ってから星屑 75 ごとに変わります。
  - 残りの表示: HUD の R の上のバーで分かります（「Stardust required for transformation is denoted by a progress bar over Falling Star in the HUD.」）。
  - 変わったときの合図: 効果音「Transformation alert.」が鳴ります（吹き出し「This sound effect plays when Falling Star has been upgraded to The Skies Descend.」）。V13.4 に「New Effect: Gaining the ability now communicates it in the game chat to both teams.」とあります（両チームのチャットに出ます）。
  - 崩れ落つ天穹の欄: 範囲（EFFECT RADIUS）5000。内側（INNER RADIUS）「√(388.91² + 21.85² × Stardust)」。QUEUE THRESHOLD 0.35。
  - 崩れ落つ天穹の欄の吹き出し（HTML）: 5000 は「Shockwave radius, pending for test」（衝撃波の半径で、まだ確かめていない値）です。388.91 は「Radius at 0 Stardust」です。V13.3 の説明の吹き出しでは、この式が「Impact Radius」（落下の範囲）です。
  - 崩れ落つ天穹のコスト・CD・射程: 今の欄にはありません。V13.3 の説明では、コスト 100、CD 120 / 110 / 100、射程 1250 です。
  - 崩れ落つ天穹の効果: 2秒後に、大きな星が落ちます。ダメージが 25% 増えて、魔法ダメージ 187.5 / 312.5 / 437.5 (+ 93.75% AP) です。範囲が広く、当たった敵を1秒ノックアップさせます。
  - 崩れ落つ天穹の照合: 93.75% AP は V14.14「Star AP ratio increased to 93.75% AP from 81.25% AP.」と一致します。150 × 1.25 ＝ 187.5、75% × 1.25 ＝ 93.75% で一致します（計算）。ノックアップ1秒は V13.6「Knock up duration reduced to 1 second from 1.25.」と一致します。2秒は V13.3 の説明と一致します。
  - 衝撃波: 落ちた所から、3秒かけて広がります。敵チャンピオンとエピックモンスターに、魔法ダメージ 135 / 225 / 315 (+ 67.5% AP) を与えます。
  - 衝撃波の続き: 当たった敵すべてに、50% のスロウを1秒与えます。1.5秒、見えるようにします。
  - 衝撃波の照合: 135〜315 と 67.5% AP は V14.14「Shockwave base damage reduced to 135 / 225 / 315 from 150 / 250 / 350.」「Shockwave AP ratio increased to 67.5% AP from 65% AP.」と一致します。50% は V13.3 の修正（February 10th Hotfix）「Slow reduced to 50% from 75%.」と一致します。3秒・スロウ1秒・視界1.5秒は、V13.3 の説明（「over 3 seconds」「for 1 second」「revealing them for 1.5 seconds」）と一致します。
  - 星に当たった敵: 衝撃波を受けません（「Enemies hit by the star are immune to the shockwave.」）。
  - 衝撃波の注: ミニマップで、全員に半径と通り道が見えます（「The shockwave radius and path are globally visible on the minimap.」）。半径は固定です。衝撃波は止められません（「The shockwave is not blocked.」）。
  - 行動妨害と耐性（用語の説明）: スタンは、行動妨害耐性（Tenacity）で短くなります。ノックアップ（Airborne）は、行動妨害耐性で短くなりません。スロウは、時間が行動妨害耐性で短くなり、強さがスロウ耐性で減ります。
  - 防がれ方: 星の邂逅と崩れ落つ天穹は、スペルシールドで防がれます（「Blocked」）。投射物としては止められません（「Not Blocked」）。吹き出し「This projectile-like effect will bypass Yasuo's Wind Wall, Braum's Unbreakable, Samira's Blade Whirl, and Mel's Rebuttal.」（ヤスオ・ブラウム・サミーラ・メルのスキル名は、日本語名見つからず）。
  - ミニオン（星の邂逅）: 「Drawn」です。吹き出し「Striking an enemy champion with this ability will cause enemy minions to target you.」
  - 射程の外: 200以内の外と、W の飛行中は、最大の射程で出ます。
  - ダメージの見た目: 吹き出しは「Cosmetic critical strike」です。
  - モード別: 星の邂逅・崩れ落つ天穹とも、Map-Specific Differences の欄がありません。

- **基本ステータス**: 体力 600（＋90/Lv）、マナ 530（＋40）、体力自動回復 5.5（＋0.55）（5秒あたり）、マナ自動回復 8（＋0.75）（5秒あたり）、物理防御 22（＋4）、魔法防御 30（＋1.3）、攻撃力 58（＋3.2）、攻撃速度 0.625（追加攻撃速度 ＋1.5%/Lv）、移動速度 340、通常攻撃の射程 550（遠隔）です。
  - ほかの値: 会心のダメージ 200%、振りかぶり 20%、AS ratio「N/A」（基本の攻撃速度と同じ）、弾速 4000、当たり判定の半径（Gameplay radius）80 です。
  - 照合: 上の値は、会心のダメージと振りかぶりを除いて、ChampionData（`championdata_raw.lua` の 864〜889行目）と一致します。体力 600 は V14.21、体力の成長 90 と物理防御の成長 4 は V13.8、移動速度 340 は V25.22、攻撃力 58 は V14.14 とも一致します。
  - 1か所だけ（情報欄）: 会心のダメージ 200% と振りかぶり 20% です。ChampionData の行には無く、`attack_delay_offset` だけがあります。
  - 情報欄: クラスは Battlemage（旧クラス Mage）、リソースはマナ、遠隔、適応型は魔法です。ロールは Middle、タグは Hypercarry・AoE・Magic です。発売日は 2016-03-24 です。
  - ARAM の補正（情報欄の Special statistics）: ARAM のタブは「Damage Dealt +0%」「Damage Received +0%」です。Swiftplay のタブは空です。ほかのモードのタブ（One For All・Ultra Rapid Fire・Ultimate Spellbook・Nexus Blitz・Arena）は使いません。
  - 補正の照合: ChampionData に `aram` の項目はありません（`ofa`・`urf`・`usb` だけ）。`mayhem_overrides.md` の「なし」と合います。
- **値段**: 2400 BE / 880 RP（情報欄「Store price: 2400 | 880」。HTML のカテゴリ「2400 BE champion」「880 RP champion」と、ChampionData の `be = 2400`・`rp = 880` で照合しました）
- **変更履歴**:
  - V26.19〜V26.23: V26.22 の E だけです。「Total base damage increased to 50 / 80 / 110 / 140 / 170 from 50 / 75 / 100 / 125 / 150.」「Total AP ratio increased to 60 / 65 / 70 / 75 / 80% AP from 60% AP at all ranks.」
  - V26.23 の見出し: ありません。Patch_history の最終編集は 2026-11-03 21:22 です。
  - V13.3（Comprehensive Gameplay Update）: スキルの作り直しです。今のパッシブ・Q・W・E・R と星屑の仕組みは、ここで入りました。前のスキル（Center of the Universe・Starsurge・Celestial Expansion・Voice of Light・Comet of Legend。日本語名見つからず）は、「Removed content」に移っています。
  - V26.17: Q の最初のマナが 30 / 35 / 40 / 45 / 50 に、0.25秒ごとのマナが 7.5 / 8.75 / 10 / 11.25 / 12.5 に下がりました。W の CD が 22 / 20 / 18 / 16 / 14 に下がりました。
  - V25.22: 移動速度と W の速さが 340 に上がりました（「Movement speed increased to 340 from 335.」）。Q のバーストの基本が 60 / 70 / 80 / 90 / 100 に上がりました。
  - ページ内の変更履歴: 本体ページにも、V26.22〜V13.3 の変更履歴があります。Patch_history の同じ範囲と一致します。

#### wiki: モード別の違い（Map-Specific Differences）
| スキル | 違い（原文） |
|---|---|
| パッシブ | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena differences「New Effect: Gains 30 Stardust stacks per round.」だけある。使わない） |
| Q | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena differences だけある。使わない） |
| W | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena differences だけある。使わない） |
| E | ARAM differences: 「Cooldown changed to 14 seconds.」 / Swiftplay differences: 記載なし（Arena differences もあるが、使わない） |
| R | ARAM differences: 記載なし / Swiftplay differences: 記載なし（星の邂逅・崩れ落つ天穹とも、Map-Specific Differences の欄がありません） |

- タブの確認: HTML の data-title で確かめました。Map-Specific Differences の欄は4つ（パッシブ・Q・W・E）です。「ARAM differences」の見出しは、E だけです。「Swiftplay」の語は、情報欄の Special statistics のタブ名（中身は空）だけです。
- E の ARAM の違い: 通常の CD 12秒が、14秒になります（+2秒）。`mapchanges_aram_raw.lua` の「Aurelion Sol E」の行と一致します。
- ARAM のステータスの補正: 情報欄の ARAM のタブは「Damage Dealt +0%」「Damage Received +0%」です。`mayhem_overrides.md` は「なし」です。両方を記録します。
- **ARAM: Mayhem** の記載: 読めた範囲に無し。本体ページ・Patch_history・Strategy の HTML とテキストに、「Mayhem」の語がありません。`SP\dl\wiki\aram_mayhem_raw.txt`（ARAM: Mayhem のページ）にも、「Aurelion」の語はありません。
  - メイヘムでの扱い: `mayhem_overrides.md` の原文「ARAM: Mayhem features all overrides from regular ARAM plus an additional layer of overrides for specific champions, items, and runes.」と、メイヘムの表に行が無いことによります。メイヘムは、ARAM の調整のままです（E の CD 14秒。ステータスの補正なし）。
- **読めた範囲**:
  - 本体ページ（テキスト `SP\wikitext\Aurelion_Sol.txt`）: 1〜2,268行目を、全部読みました（1回ずつ）。スキルは 216〜881行目、基本ステータスは 27〜161行目、情報欄は 163〜214行目です。882〜1,151行目はスキン、1,152〜1,675行目はページ内の変更履歴（V26.22〜V13.3）、1,677〜2,268行目は Trivia・用語の説明・参考文献です。
  - 本体ページ（HTML `SP\dl\wiki\Aurelion_Sol.html`）: Grep と短いスクリプトで確かめました。タブ名（data-title）、Special statistics の7つのタブ、Map-Specific Differences の4つの欄、値段のカテゴリ、吹き出し（title）、レベルごとの射程の表です。吹き出しの文は、テキストの変換で落ちていました。
  - Patch_history（テキスト）: 1〜1,368行目を、全部読みました。変更の項目は 13〜819行目（V26.22〜V6.6）です。820行目より後は、用語の説明と、削除されたスキルの説明です。
  - Strategy（テキスト）: 1〜124行目を、全部読みました。HTML で、最終編集日・空の見出し・動画の埋め込みを確かめました。
  - 照合に使ったもの: `SP\dl\wiki\championdata_raw.lua` の 857〜934行目（Aurelion Sol の項目）、`SP\dl\wiki\mapchanges_aram_raw.lua` の 24〜26行目、`SP\dl\wiki\aram_mayhem_raw.txt`（Grep。「Aurelion」は0件）、`SP\digest\mayhem_overrides.md`、DD（`SP\digest\dd\AurelionSol.md`）です。
  - アイテムとマップの有無: リポジトリの Data Dragon 16.23.1（公式の 26.23。`claude_works/data/static/ddragon/16.23.1/`）と `maps.json` で見ました。
  - 本体ページの最終編集: フッターは「This page was last edited on 10 September 2025, at 01:55.」です。それでも、スキルの値は V26.22 の変更（E のダメージ）と合っています。

#### wiki: Strategy（最終編集 2024-12-16 01:02。アーカイブ）
- バナーの原文: 「Strategy is highly subjective and may become outdated without any notice.」「the League of Legends Wiki has decided to retire strategy pages」「This page continues to exist for archive purposes.」
- フッターの原文（HTML）: 「This page was last edited on 16 December 2024, at 01:02.」
- 要約: このページの文は、すべて V13.3 の作り直しより前のスキルの話です。今のスキルと合う文が無いので、要約に入れる文はありません。
  - 根拠: 文に出てくるスキル（Comet of Legend・Starsurge・Voice of Light・Celestial Expansion・周りを回る星（Center of the Universe）。どれも日本語名見つからず）は、Patch_history の「Removed content」（1,284〜1,348行目）にあります。今のスキルは、V13.3（412行目「V13.3 - Comprehensive Gameplay Update」）で入りました。
- Champion Spotlight: YouTube の動画の埋め込みだけです。文字が無いので、確かめられません（数には入れない）。
- 「Rune Usage」「Item Usage」: 見出しだけで、中身がありません。
- 冒頭の引用「Some things must remain buried.」: 台詞なので、立ち回りの文としては数えません。
- 推奨アイテムの表: 3つ（Summoner's Rift・Twisted Treeline・Howling Abyss）で、各5行（Starting・Essential・Offensive・Defensive・Consumables）です。勧めとしては使いません。
  - Howling Abyss（ARAM のマップ）の表で、今もあるもの（DD 16.23.1。maps.json の mapId 12 = Howling Abyss で true）: 久遠のカタリスト、ブーツ、スイフトネス ブーツ、リーライ クリスタル セプター、ルーデン エコー、ヴォイド スタッフ、ラバドン デスキャップ、ライアンドリーの仮面、ゾーニャの砂時計、バンシー ヴェール、体力ポーション、ソーサリー エリクサー。
  - Howling Abyss の表で、DD に同じ名前が無いもの: Hextech GLP-800（日本語名見つからず。3つの表すべてにある）、Oracle's Extract（日本語名見つからず）。
  - ほかの2つの表だけにあるもの: コラプト ポーション（DD にあるが、purchasable は false）、Warding Totem（DD に同じ名前が無い。日本語名見つからず）、コントロール ワード、ドラン リング、ウーグレット ウィッチキャップ（DD の id 228002。マップ 12 と 30 だけ）、アビサル マスク、モレロノミコン。
- **Strategy の文の照合**（数え方: 英語の文1つを1件とします。14文で、箇条は11です。）
  1. 「You can use Comet of Legend's flight to grow Starsurge to massive proportions.」→ 合わない。Comet of Legend と Starsurge は、V13.3 で無くなりました（Removed content）。
  2. 「Save Voice of Light to use as a defense against melee opponents if you need to - otherwise, use its slow to start a fight at long range.」→ 合わない。Voice of Light は、V13.3 で無くなりました。
  3. 「Comet of Legend allows you to move quickly around the map; use it to put pressure on other lanes.」→ 合わない。Comet of Legend は無くなりました。今の W の距離は「1500 (+ 7.5 × Stardust)」です。
  4. 「Try to get inside his orbit, since his stars can't hurt you up close.」→ 合わない。周りを回る星（Center of the Universe）は、V13.3 で無くなりました。
  5. 「His stars disappear while stunned or silenced, giving you an easy opportunity to fight him.」→ 合わない。周りを回る星がありません（4 と同じ）。
  6. 「He gains speed while chasing in a straight line, but taking damage makes him lose that momentum.」→ 合わない。この加速は V9.17 で削除されました（「Removed Passive: Moving in the same direction for more than 1.75 seconds no longer grants Aurelion Sol increasing bonus movement speed …」）。Comet of Legend も、V13.3 で無くなりました。
  7. 「His Starsurge ability can grow to cover a huge area - don't stay in the same place too long!」→ 合わない。Starsurge は無くなりました。
  8. 「If someone jumps on you, try to use Voice of Light to knock back the target into Celestial Expansion.」→ 合わない。Voice of Light と Celestial Expansion は無くなりました。
  9. 「They will also be slowed if you purchased Rylai's Crystal Scepter beforehand.」→ 合わない。8 の続きです。リーライ クリスタル セプターは今もあります（DD 16.23.1。マップ 12 で true）。勧めとしては使いません。
  10. 「Starsurge gets bigger the longer it travels, so use this to your advantage and create a large stun area when possible.」→ 合わない。Starsurge は無くなりました。
  11. 「Contrary to popular belief, Starsurge doesn't have a minimum recast delay, but rather a minimum distance Aurelion Sol has to be away from the core in order to recast the ability within a short time.」→ 合わない。Starsurge は無くなりました。
  12. 「Thus, Flash can be used in tandem to immediately reactivate Starsurge.」→ 合わない。Starsurge は無くなりました。
  13. 「Celestial Expansion coupled with Rylai's Crystal Scepter can turn you into easy pickings for Aurelion Sol.」→ 合わない。Celestial Expansion は無くなりました。リーライ クリスタル セプターは今もあります。
  14. 「If so, try to burst him down as soon as possible.」→ 合わない。「If so」が、13 の旧スキルの話を受けています。
  - 数: 合う 0 / 合わない 14 / 確かめられない 0。

#### wiki: DD との違い
- Q の射程: DD は 750 です。wiki は「750 – 920 (based on level)」です（レベル1で 750、レベル18で 920）。
- E の射程: DD は 750 です。wiki は「750 – 920 (based on level)」です。
- W の射程: DD は 1500 です。wiki は「1500 (+ 7.5 × Stardust)」で、星屑で伸びます。
- Q のコスト: DD は「30/35/40/45/50」だけです。wiki は、これに「+ 7.5 / 8.75 / 10 / 11.25 / 12.5 Mana per 0.25 seconds」（1.25秒目から）が加わります。
- E の CD: DD は 12 です（通常と同じ）。ARAM・メイヘムでは 14秒です。DD には、モード別の値がありません。
- E の星屑のもらい方: DD は「敵チャンピオンを範囲内に捕らえている間も、毎秒「星屑」を獲得できる」です。wiki は「After Singularity ends, it generates 1 Stardust for each full second …」で、E が終わった後にもらいます。もらう時が違います。
- 飛行中の Q のダメージ: DD は「与えるダメージが増加する」です。wiki は「non-burst flat damage」（バースト以外の固定値の部分）だけが増えます。
- W の CD の戻り方: DD は「自身がダメージを与えた敵チャンピオンがその直後に倒されるたびに、このスキルの残りクールダウンが短縮される」です。wiki は「3秒以内」「全体の CD の 90%」と具体的です。食い違いではありません。
- Q の吐ける時間: DD は「数秒間詠唱して」です。wiki は 3.25秒（ランク1〜4）と 160秒（ランク5）です。
- DD の名前の揺れ: DD の W の説明は、Q を「星炎の呼吸」と書いています。Q の名前は「星炎の息吹」です（DD の中の揺れ）。
- 難易度: DD は 7 です。wiki の ChampionData は `difficulty = 2` です。尺度が違うとみられます（推測）。
- 一致したもの: Q の CD 3。W の CD 22/20/18/16/14、コスト 50/55/60/65/70。E のコスト 90、CD 12（通常）。R の CD 120/110/100、射程 1250、コスト 100。
- DD の allytips・enemytips: どちらも「なし」です。

#### 取得できなかった項目（wiki・オレリオン・ソル）
- Swiftplay の違い: 見つからず。どのスキルにも、Swiftplay の欄がありません。情報欄の Swiftplay のタブは空です。
- ARAM: Mayhem の記載: 見つからず。3つのページとも、「Mayhem」の語がありません。
- 崩れ落つ天穹で星屑が溜まるか: 見つからず。崩れ落つ天穹の節に、記載がありません。
- 崩れ落つ天穹のコスト・CD・射程（今の欄）: 見つからず。欄にありません（V13.3 の説明の値だけです）。
- 衝撃波の半径 5000: wiki 自身が「pending for test」（まだ確かめていない値）と書いています。
- Q を吐いている間と W の飛行中に、マーク（雪玉）が使えるか: 見つからず。2つの表にありません。
- Q のキーを押し続ける・離すについての、今のページの文: 見つからず。V13.4 の修正の文だけです。
- Q のランク5の最大の合計ダメージ: 載っていません（吹き出し「Ranks 1-4」）。
- 1か所だけの値: Q の Turn rate 180°/s、Q の合計のマナ（90 / 105 / 120 / 135 / 7937.5）、Q のタイマーの 0.2秒、W の最初の15秒の制限、会心のダメージ 200% と振りかぶり 20%（情報欄）。
- 食い違い（両方を記録したもの）: Q のランク5の時間（「may last indefinitely」と「160 seconds」）、E の詠唱（0.2 と V13.3 の 0.25）、Q をすぐ止めたときの言い方（「lockout」と V13.4 の「cooldown」）、Q のランク5の合計のマナ（表示 7937.5、計算では 7987.5）。
- Strategy の「Rune Usage」「Item Usage」: 見出しだけです。Champion Spotlight は、動画だけです。

### あなたの試合: オレリオン・ソル（`user_w35.py`）

- 入力
  - processed（12/2 12:08 の build_dataset。468試合）: SR は 12/02 11:57 開始の試合まで、メイヘムは 12/02 00:47 開始の試合まで。
  - processed に無い LCU の試合: なし（12/2 の fetch_lcu は、LoL クライアントが起動していなかったので回していない）
  - あなたのメイヘム（リメイクを除く）: 124試合。
- 勝率は Wilson の95%区間。10試合未満は（参考）。リメイク・Bot・練習・チュートリアルは勝率から除く。
- LCU の試合は、味方への回復・シールドと死亡時間が0、ポジションと challenges の列が空（CLAUDE.md）。ダメージ比率・被ダメ＋軽減の比率・KP は計算した値（dmg_share・tank_share・kp_calc）。
- **ほかのプレイヤーの節は、集計だけ**です（シートにも集計だけを書く。試合ごとの日時・相手の名前は書かない）。

#### オレリオン・ソルを使った試合（全キュー。リメイク等も表に残す）
- 0試合（全キュー）

#### メイヘムの同じ試合の同クラスとの比べ（あなたの試合）
- メイヘムで使った試合なし

#### メイヘムで、あなた以外のオレリオン・ソル（あなたを除く両チーム。リメイクを除いた試合。集計だけ）
- （公開するメタメモでは、相手・味方にいたときのあなたのチームの勝敗と、3人未満の体の内訳・範囲・ビルド・オーグメントは載せていない。シートの担当メモ 6章と同じ決まり。数え方は第34波と同じ）
- **人数と平均**: 10人。ダメージ比率の平均 **24.7%**、被ダメ＋軽減の比率の平均 16.7%（第34波と同じ定義）。
- 内訳: 味方 5人・相手 5人。
- ダメージ比率の範囲: 3.1%〜40.7%（中央値 24.3%）。
- そのオレリオン・ソルたちの K/D/A の平均: 12.5 / 11.9 / 23.2、デス/10分の平均 6.01。
- 最終ビルドに入っていた人数（10人中。多い順の上位12。消耗品・靴も数えた）: リーライ クリスタル セプター 9人、ライアンドリーの仮面 9人、ソーサラー シューズ 8人、黒炎のトーチ 7人、シャドウフレイム 5人、ラバドン デスキャップ 5人、ヴォイド スタッフ 2人、セラフ エンブレイス 2人、ロッド オブ エイジス 2人、ブラッドレターの呪い 2人、詰め替えポーション 1人、悲愴な仮面 1人
- うち、心の鋼 0人・ワーモグ アーマー 0人。
- オーグメントを選んでいた人数（10人中。多い順の上位12。勝率は出さない）: 敵まっしぐら 4人、サイフォン 3人、再帰 3人、偉大なる悪 3人、灼熱の夜明け 2人、（GoH_PentakillAug_Generic） 2人、ヘビー 2人、チャンネルはそのまま 2人、聖なる介入 2人、ブンブン！ 2人、力の追求 1人、貫通力 1人

#### オレリオン・ソルに倒されたデス（deaths の killer がオレリオン・ソル）
- 全キュー 6回、うちメイヘム 3回（processed の deaths.csv と、タイムラインのある LCU の試合）。キュー別: メイヘム 3回、ドラフト 2回、スイフト 1回

#### 所持
- 未所持（`champions_minimal` の ownership.owned = False。12/02 12:05 の取得）。この週の無料ローテにも入っていない（freeToPlay = False）

### 選択画面の扱いと第34波の点（共通の担当メモ `brief\ctx\_common_w35.md` の行）
- 選択画面の決まり（[遠隔シート](../common/cheatsheet_ranged_26.23.md) 3-1）・買う判断・ビルドの決まりは、引用だけで、変えていません。

| 体 | 届け方（遠隔シート） | arammayhem（データ日 11/29） | 遠隔シート 3-1（11/23） | 攻略シート 6章（11/18） | デッキと値段 | 第34波の点 | ほかのプレイヤー（あなたの試合） |
|---|---|---|---|---|---|---|---|
| オレリオン・ソル（`aurelionsol`） | 遠隔・スキル型 | #24 S・50.17%・ピック率 11.82%（Rank Δ 変化なし（表示なし）） | 3-1 に無い | 6章に無い（11/18 は未所持） | 無料ローテ（11/21 に見た週。12/2 12:05 の取得では今週の無料ローテに入っていない）。未所持（2400 BE / 880 RP） | TF・アーリ型の6つ（B）: **2/6**（満たさない: M1 射程（ダメージの技は Q・E の 750）、M3 遠くから当てるスキル（900 以上のダメージの技なし）、M4 操作が簡単（DD 7）、M5 同じ型のビルド（0/5））／ケイトリン・アッシュの6つ（A）: 1/6（満たさない: T1・T3・T4・T5・T6） | **人数と平均**: 10人。ダメージ比率の平均 **24.7%**、被ダメ＋軽減の比率の平均 16.7%（第34波と同じ定義）。 |

- **オレリオン・ソル**: 今は **S #24**。**3-1 に無い。Tier の決まりでは「取る」**（S）。難易度は DD 7 で、遠隔シートのふるい（8 未満）は通る。デッキには、無料ローテ（11/21 に見た週）で入っている。

### 取得できなかった項目（第35波・オレリオン・ソル）
- arammayhem: 試合数・地域・ランク帯（どのページにも書かれていない）。コアと完成品の表のパッチ（ページに書かれていない。第26〜31波では 26.22 の値のままとみていた）。靴とスタートの表のパッチ。
- オーグメントの効果のうち、上の表で「見つからず」の行。説明文が途中で切れているもの（「the required number of」など）は、サイトの表示のまま。
- wiki で読めなかった値は、上の wiki の節の「取得できなかった項目」にあります。

## 取得の不具合と直し方（第35波）
- arammayhem のオーグメントのページの URL は、名前のケバブ（例: jeweled-bracelet）とは限りませんでした（スタックサウルス・レックスは `stackosaurusrex`。ビルドのページのリンクで確かめて取り直した）。
- オーグメントのページの名前の前に「NEW」が付くもの（スライムタイム）で、名前とレア度が1つずれていました。`aug_w35.py` で「NEW」を外すように直しました（第30波の扱いと同じ）。
- `user_w35.py` の作りかけで、ほかのプレイヤーの勝敗の列名が重なる不具合と、デス/10分の列が participants に無い不具合を直しました（出力には影響なし。直した後に回した）。
- wiki の読み取りの一部（ジリアンなど）に、「ARAM の違いは、メイヘムでもそのまま効く」という書き方があります。これは、wiki の「メイヘムは ARAM の調整を引き継ぐ」という記述からの読みです。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとされるため、シートでは「メイヘムにもかかるかは確かではない」と書きました（上の wiki の節は、エージェントの読み取りのまま）。
- 12/2 15:4x に、利用の上限で、wiki の読み取りのエージェント5つ（スウェイン・ドレイヴン・ビクター・グレイブス・ヴェイン）と書き手2つが途中で止まりました。15:50 のリセットの後、止まったところから続けさせました。スウェイン・ドレイヴン・ビクターの読み取りは、止まる前にファイルを書き終えていて（5つの節がそろっていた）、そのまま使いました（最後の自己確認は済んでいない）。
