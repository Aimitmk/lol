# メタメモ（コーキのメイヘム用シート。第35波）

作成日: 2026-12-02

| 項目 | 内容 |
|---|---|
| 目的 | 12/2 の依頼「ブランドとスレッシュとオレリアン・ソルとジリアンとソナとビクターとルシアンとグレイブスとコーキとドレイヴンとヴェインとジンとカイ＝サとスウェインとのmd fileが欲しい」への調査です。12/2 のあなたの回答で、14体ともメイヘム用の1枚だけを作りました（読み手はあなた）。このファイルはコーキの分です |
| シート | [コーキ（メイヘム用）](../mayhem/cheatsheet_corki_mayhem_26.23.md) |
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
| 2026-12-02 13:10:55 | https://arammayhem.com/build/corki/ | 200 498,405 |
| 2026-12-02 13:12:20 | https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem?action=raw | 200 68,323 |
| 2026-12-02 13:12:23 | https://wiki.leagueoflegends.com/en-us/Module:ChampionData/data?action=raw | 200 392,299 |
| 2026-12-02 13:12:26 | https://wiki.leagueoflegends.com/en-us/Module:MapChanges/data/aram?action=raw | 200 18,232 |
| 2026-12-02 14:53:40 | https://arammayhem.com/tier-list/ | 200 255,514 |
| 2026-12-02 14:55:23 | https://wiki.leagueoflegends.com/en-us/Corki | 200 785,594 |
| 2026-12-02 14:55:26 | https://wiki.leagueoflegends.com/en-us/Corki/Patch_history | 200 459,096 |
| 2026-12-02 14:55:29 | https://wiki.leagueoflegends.com/en-us/Corki/Strategy | 200 105,505 |
| 2026-12-02 15:05:17 | https://arammayhem.com/augments/jeweled-bracelet/ | 200 97,403 |
| 2026-12-02 15:05:19 | https://arammayhem.com/augments/big-shot/ | 200 101,742 |
| 2026-12-02 15:05:22 | https://arammayhem.com/augments/escapade/ | 200 113,933 |
| 2026-12-02 15:05:41 | https://arammayhem.com/augments/vulnerability/ | 200 134,648 |
| 2026-12-02 15:06:37 | https://arammayhem.com/augments/final-form/ | 200 113,794 |
| 2026-12-02 15:06:39 | https://arammayhem.com/augments/cant-touch-this/ | 200 111,201 |

- 読み取り（第33・34波のスクリプトを、このセッションの作業フォルダに写して使った）
  - arammayhem のビルド: `aram_only.py`（中身は `sites_parse.aram()`）。オーグメント・コンボ欄・スキル・スタート・靴・コア・完成品。
  - arammayhem のオーグメントの説明文: `aug_w35.py`（新しく書いた。「← Back to Augments 名前 レア度 説明 Last updated」の並び）。
  - wiki: `wiki_text.py` で本文をテキストにし、1体に1つのエージェントが読んだ（指示書 `wiki_brief_w35.md`。WebFetch は使っていない）。
  - メイヘムの調整: `mayhem_overrides.py`（ARAM: Mayhem のページの List of mode overrides と、Module:ChampionData の aram の値）。
  - Data Dragon: 第24波の DD のまとめ（16.23.1。`digest\dd\Corki.md`・`_items.md`）。
  - あなたの試合: `user_w35.py`（user_w30.py を14体に広げた）。ほかのプレイヤーは、リメイクを除いたあなたのメイヘムの試合で数えた（第34波と同じ定義）。processed だけで第34波のシートの値（ほかのプレイヤーの人数・平均、スレッシュ・スウェインのあなたの値）が出ることを、自己テストで確かめた（`digest\user\_selftest.md`）。

## 結果（第35波）

### arammayhem: ティアリスト（データ日の確かめ）
- 12/2 14:53 の取り直し: 「Updated for Patch 26.23 · Data updated: 2026-11-29」。第34波の取得（13:03）の見出しも「Updated for Patch 26.23 · Data updated: 2026-11-29」で、同じでした。
- コーキ（Corki）: Tier S（順位の動きの表示なし）・勝率 52.29%・クラス Marksman（ティアリストのページ）

### arammayhem: コーキ（26.23・データ日 2026-11-29。スクリプトで取得）
- **見出し**: S・#17（Rank Δ 変化なし（表示なし））・勝率 52.29%・ピック率 8.53%
- **オーグメント**（ページ上の評価・順位 / 全体の評価・順位 / 出現率）
  - プリズム: 剣を構えよ S+#1 / S#5 / 14.80%、ジュエル ガントレット S-#4 / S#12 / 13.24%、ビッグショット A#14 / A#48 / 12.63%、ジャイアント スレイヤー A+#9 / S-#23 / 6.24%、最終形態 A#15 / A#51 / 4.31%、ヤケドするぜ B-#33 / B-#109 / 3.02%
  - ゴールド: ジュエル ブレスレット A+#13 / A+#28 / 22.51%、インフィニティ エッジ アップグレード A+#14 / A+#30 / 14.31%、搦め手 A+#16 / A+#39 / 13.75%、ソウルサイフォン A+#11 / S-#20 / 11.49%、ブーム＆ベース S#4 / S#4 / 8.21%、まだ、ここにいる S#5 / S#8 / 7.93%
  - シルバー: 無骨なる力 S+#1 / S#7 / 12.33%、コレクター アップグレード A#15 / A#45 / 8.73%、魔攻のいたずら A+#10 / A+#35 / 6.87%、ツインファイア A#13 / A#42 / 6.15%、タンクこそ至高 A+#8 / A+#32 / 6.07%、技巧 A+#9 / A+#33 / 5.63%
- **コンボ欄**（1件。説明は英語の原文）: Vulnerability（A・Strong）「W and E benefit from Vulnerability.」
- **スキル**（最大にする順。ピック率 / 勝率）: Q＞E＞W 37.78% / 50.42%、Q＞W＞E 24.23% / 50.10%、E＞Q＞W 15.17% / 50.82%
- **スタート**（ピック率 / 勝率）: ロング ソード → ガーディアン ブレード 5.04% / 57.52%、ロング ソード → コールフィールド ウォーハンマー 1.56% / 63.80%、ロング ソード → セレイテッド ダーク → ガーディアン ブレード 1.83% / 57.54%、ロング ソード → ピッケル → ガーディアン ブレード 1.22% / 60.52%、ロング ソード → ピッケル 7.02% / 54.64%
- **靴**: バーサーカー ブーツ 13.25% / 49.64%、マーキュリー ブーツ 7.21% / 49.99%、スイフトネス ブーツ 0.48% / 52.44%
- **コア上位5**: コレクター → インフィニティ エッジ → ドミニク リガード（17.69% / 53.09%）、コレクター → エッセンス リーバー → インフィニティ エッジ（4.80% / 51.20%）、コレクター → インフィニティ エッジ → モータル リマインダー（4.77% / 51.00%）、エッセンス リーバー → コレクター → インフィニティ エッジ（4.72% / 50.67%）、コレクター → トリニティ フォース → インフィニティ エッジ（3.14% / 50.90%）
- **完成品の上位5**: インフィニティ エッジ（84.18% / 51.60%）、コレクター（82.67% / 51.34%）、ドミニク リガード（47.18% / 51.85%）、ブラッドサースター（28.03% / 51.40%）、エッセンス リーバー（27.24% / 50.75%）
- **ページの履歴**（Stats history のスナップショット。日付はスナップショットの日。48件のうち 11/10 以降）

| スナップショット | パッチ | Tier・順位 | 勝率 | ピック率 |
|---|---|---|---|---|
| 2026-11-10 | 26.22 | A・#27 | 51.81% | 6.68% |
| 2026-11-12 | 26.22 | A・#27 | 51.78% | 6.81% |
| 2026-11-13 | 26.22 | A・#27 | 51.76% | 6.96% |
| 2026-11-14 | 26.22 | S・#26 | 51.73% | 7.09% |
| 2026-11-15 | 26.22 | S・#25 | 51.69% | 7.21% |
| 2026-11-16 | 26.22 | S・#24 | 51.64% | 7.34% |
| 2026-11-17 | 26.22 | S・#24 | 51.64% | 7.35% |
| 2026-11-18 | 26.22 | S・#24 | 51.64% | 7.34% |
| 2026-11-19 | 26.22 | S・#24 | 51.65% | 7.33% |
| 2026-11-20 | 26.22 | S・#26 | 52.27% | 7.19% |
| 2026-11-21 | 26.23 | S・#16 | 52.55% | 7.95% |
| 2026-11-23 | 26.23 | S・#16 | 52.59% | 8.12% |
| 2026-11-24 | 26.23 | S・#16 | 52.58% | 8.20% |
| 2026-11-25 | 26.23 | S・#16 | 52.48% | 8.27% |
| 2026-11-27 | 26.23 | S・#17 | 52.37% | 8.37% |
| 2026-11-28 | 26.23 | S・#17 | 52.34% | 8.42% |
| 2026-11-29 | 26.23 | S・#17 | 52.31% | 8.48% |
| 2026-11-30 | 26.23 | S・#17 | 52.29% | 8.53% |
- スナップショットの日付は、データ日の翌日とみられます（第30波と同じ見方。推測）。

### arammayhem: オーグメントの効果（コーキのページに出た18個）
- 出どころ: 第35波（今回取った説明文）、第34波（オーグメントの8ページ。12/2 13時台）、第30波（12ページ。11/30）、第3波（[メタメモ](meta_notes_26.23.md)の「### オーグメントの効果（arammayhem の説明文）」。全体の Tier・順位は 11/19 時点）。どれも英語の説明文のまま（第3波の表は、その表の書き方のまま）。
- オーグメントの勝率は載せない（Riot の開発者ポリシー）。

| レア度 | 日本語名 | 英語名 | ページ上の評価・順位 / 全体の評価・順位 / 出現率 | 説明文（出どころ） |
|---|---|---|---|---|
| プリズム | 剣を構えよ | Draw Your Sword | S+#1 / S#5 / 14.8% | 第3波の表（下） |
| プリズム | ジュエル ガントレット | Jeweled Gauntlet | S-#4 / S#12 / 13.24% | 第3波の表（下） |
| プリズム | ビッグショット | Big Shot | A#14 / A#48 / 12.63% | A large percent of your Attack Speed is converted to Critical Strike Damage.（第35波。サイトの全体 A #82・ピック率 27.43%・更新 Nov 30, 2026） |
| プリズム | ジャイアント スレイヤー | Giant Slayer | A+#9 / S-#23 / 6.24% | Become tiny, reducing your size by 75% and gaining 30% bonus movement speed. Additionally, deal 10;15;25;30 bonus damage against enemy champions with greater size than you.（第34波。更新 Nov 30, 2026） |
| プリズム | 最終形態 | Final Form | A#15 / A#51 / 4.31% | Casting your ultimate ability empowers you for 10 seconds, causing you to gain a shield for 50% of your maximum health, 20% omnivamp, and 30% bonus movement speed for the duration (20 second cooldown).（第35波。サイトの全体 A #85・ピック率 22.38%・更新 Nov 30, 2026） |
| プリズム | ヤケドするぜ | Can't Touch This | B-#33 / B-#109 / 3.02% | Casting your ultimate grants you invulnerability for 2 seconds (8 second cooldown).（第35波。サイトの全体 B- #192・ピック率 13.06%・更新 Nov 30, 2026） |
| ゴールド | ジュエル ブレスレット | Jeweled Bracelet | A+#13 / A+#28 / 22.51% | Your Ultimate Ability can now critically strike.（第35波。サイトの全体 A+ #46・ピック率 29.60%・更新 Nov 30, 2026） |
| ゴールド | インフィニティ エッジ アップグレード | Upgrade Infinity Edge | A+#14 / A+#30 / 14.31% | 第3波の表（下） |
| ゴールド | 搦め手 | Vulnerability | A+#16 / A+#39 / 13.75% | Damage dealt by items and damage over time effects can now critically strike for (145% + bonus critical damage) damage. Additionally, gain 25% critical strike chance.（第35波。サイトの全体 A+ #64・ピック率 26.00%・更新 Nov 30, 2026） |
| ゴールド | ソウルサイフォン | Soul Siphon | A+#11 / S-#20 / 11.49% | 第3波の表（下） |
| ゴールド | ブーム＆ベース | The Boom and the Bass | S#4 / S#4 / 8.21% | 第3波の表（下） |
| ゴールド | まだ、ここにいる | Still Here | S#5 / S#8 / 7.93% | 第3波の表（下） |
| シルバー | 無骨なる力 | Blunt Force | S+#1 / S#7 / 12.33% | Increases attack damage by 20%.（第34波。更新 Nov 30, 2026） |
| シルバー | コレクター アップグレード | Upgrade Collector | A#15 / A#45 / 8.73% | Upgrades The Collector, empowering Death to have its execution threshold increased by 0.5% each time you kill an enemy champion, capped at a threshold of 12.5% of the target's maximum health, and Taxes to generate a further 25 gold (total 50 gold) from kills. Additionally, gain 250 gold.（第34波。更新 Nov 30, 2026） |
| シルバー | 魔攻のいたずら | escAPADe | A+#10 / A+#35 / 6.87% | Convert all of your ability power into bonus attack damage at a rate of 1 bonus attack damage per 1.66 ability power. Additionally, increase your total attack damage by 15%.（第35波。サイトの全体 A+ #57・ピック率 21.30%・更新 Nov 30, 2026） |
| シルバー | ツインファイア | Twin Fire | A#13 / A#42 / 6.15% | 第3波の表（下） |
| シルバー | タンクこそ至高 | Tank It Or Leave It | A+#8 / A+#32 / 6.07% | 第3波の表（下） |
| シルバー | 技巧 | Deft | A+#9 / A+#33 / 5.63% | 第3波の表（下） |

**第3波の表から写した行**（行をそのまま。全体の Tier・順位は 11/19 時点）

| 日本語名 | 英語名 | レア度 | 全体 Tier・順位 | 効果（原文） | 変更 |
|---|---|---|---|---|---|
| 剣を構えよ | Draw Your Sword | プリズム | S+ #5 | Become melee, modifying your attack range to 200 units. Additionally, gain 30% bonus attack damage, 25% bonus attack speed, 30% bonus health, 25% bonus movement speed, and 20% life steal. These bonuses are increased by 0 to 30. This augment is only available for ranged champions. |  |
| ジュエル ガントレット | Jeweled Gauntlet | プリズム | S #14 | Your abilities can now critically strike for (145% + bonus critical damage ) damage. Additionally, gain 25% (+ 4.5% per 100 AP) critical strike chance. If both Jeweled Gauntlet and Vulnerability are equipped, only rolls the critical strike chance of the augment that has the higher critical damage (or either if equal). |  |
| インフィニティ エッジ アップグレード | Upgrade Infinity Edge | ゴールド | S- #40 | Upgrades Infinity Edge, empowering it to gain Sword of the Divine Excoriate. Additionally, gain 500 gold and 25% critical strike chance. Excoriate: Gain a random amount of bonus critical strike damage that scales up to 50% of your critical strike chance, with the value of this amount changing every 0.25 seconds. |  |
| ソウルサイフォン | Soul Siphon | ゴールド | S- #28 | Your critical strikes heal you for 12% of damage dealt. Additionally, gain 25% critical strike chance. |  |
| ブーム＆ベース | The Boom and the Bass | ゴールド | S+ #4 | After casting an Ability, your next Attack within 6 seconds is faster, deals magic damage On-Hit, and grants you Move Speed decaying over 2 seconds. | 26.23 弱体化 |
| まだ、ここにいる | Still Here | ゴールド | S+ #6 | Gain Attack Speed and Lifesteal based on your missing Health. Gain Attack Speed and Lifesteal based on your missing Health. Do not deliberately stay at low Health; burst damage can still kill you. |  |
| ツインファイア | Twin Fire | シルバー | A+ #64 | Damaging abilities launch 1 (+ 1 per 33.33% critical strike chance) firecracker missiles at the target that each deal 10 to 30 (+ 7% bonus AD) (+ 7% AP) magic damage (5 second cooldown). Additionally, gain 25% critical strike chance. |  |
| タンクこそ至高 | Tank It Or Leave It | シルバー | A+ #45 | Gain Critical Defend Chance equal to 100% critical strike chance, up to 50%. Additionally, gain 25% critical strike chance. Critical Defend Chance: Grants you a chance to reduce an instance of damage taken by 20%. |  |
| 技巧 | Deft | シルバー | A+ #47 | Grants 60% bonus attack speed. |  |

**同じ節の「wiki で補った数値」から写したもの**

| オーグメント | wiki の値 | arammayhem の説明文との違い |
|---|---|---|
| まだ、ここにいる | 減った体力に応じて、攻撃速度 0〜200%、ライフスティール 0〜35% | 説明文は数値なし |

### arammayhem: コンボ欄
- Vulnerability（A・Strong）: 「W and E benefit from Vulnerability.」

### メイヘムの調整（wiki。第34波の保存（12/2 13:12）を使い回した）
- 出典: [ARAM: Mayhem](https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem) の「List of mode overrides」と、Module:ChampionData の aram の値（`mayhem_overrides.py`）。
- メイヘムの調整＝ARAM の調整に、メイヘムの上乗せを重ねたもの。メイヘムの表の「changed to X from Y」の Y は ARAM の値（X がメイヘムでの値）。

| チャンプ | ARAM の調整（Module の aram） | メイヘムの表（原文） | wiki の Last changed（Module） |
|---|---|---|---|
| コーキ（Corki） | 受けるダメージ −10%、スキルヘイスト −20 | 全般: Special modifiers * Damage received changed to -5% from -10%. | V26.22 |
- wiki のページの編集者の注記（原文）: 「In the table below, assume the fork date of the in-game table to be 25.17, per the latest observations」。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとみられ、今の ARAM の値と同じとは限りません（第30波と同じ）。
- 同じページの「Health relic」の行（原文の要約）: 範囲の回復は、減った体力の22%（通常は16%）。マナの回復も、減ったマナの22%（通常は16%）（第30波と同じ）。

### wiki: ARAM の調整の元のデータ（Module:MapChanges/data/aram。第34波の保存）
- Corki の行は見つからず（このモジュールに、このチャンプのスキルごとの ARAM の調整の行が無い）。

### Data Dragon 16.23.1: スキル説明とヒント（第24波の DD のまとめ）

#### コーキ（Corki・id Corki・key 42）

- 称号: 豪気の爆撃手 / タグ: Marksman, Mage / 難易度: 6 / リソース: マナ
- P ヘクステック榴散弾（Hextech Munitions）: 通常攻撃ダメージの一定割合を追加確定ダメージとして与える。
- Q 閃光弾（Phosphorus Bomb）: CD 9/8.5/8/7.5/7 / 射程 825 / コスト 60/65/70/75/80 / 爆弾を発射し、範囲内の敵に魔法ダメージを与える。 範囲内の敵は一定時間可視状態になる。
- W ワルキューレ機行（Valkyrie）: CD 20/18/16/14/12 / 射程 600 / コスト 80/85/90/95/100 / 爆弾を落しながら短距離を飛行する。通過したエリアには一定時間火炎が残り、エリア内にいる敵にダメージを与える。
- E ガトリングガン（Gatling Gun）: CD 12 / 射程 600 / コスト 50/55/60/65/70 / ガトリングガンを高速連射し、前方の扇形範囲内にいる敵にダメージを与え、物理防御と魔法防御を低下させる。
- R 連発ミサイル（Missile Barrage）: CD 2 / 射程 1225 / コスト 35 / 指定方向にミサイルを発射する。ミサイルは敵ユニットに命中すると爆発し、範囲内の敵ユニットにダメージを与える。ミサイルのストックは最大に達するまで一定時間ごとにチャージされる。 3発ごとに「ドデカミサイル」が発射され、通常より大きいダメージを与える。
- allytips（味方向け）:
  - 「閃光弾」を使うと、近くの茂みに敵ユニットが潜んでいないか探ることができる。
  - 「ワルキューレ機行」はディフェンス手段としても有効。敵から素早く逃げたいときに活用しよう。
  - 「ガトリングガン」使用中は通常攻撃もできる。「ガトリングガン」を最大限に利用することが、コーキをマスターするコツだ。
- enemytips（敵向け）:
  - 「連発ミサイル」には要注意。ミニオンの後方に隠れていても、爆発の範囲内だとダメージを受けてしまう。
  - 「ワルキューレ機行」または「特注品のお届け！」使用後のコーキは無防備になる。戦闘の最初にそれらが発動されたら、コーキを狙うようにしよう。

### Data Dragon 16.23.1: アイテムの説明（コーキの表と、あなたの最終ビルド、ほかのプレイヤーの最終ビルドに出たもの。SR の行）
- 出典: 第24波の DD のまとめ（`_items.md`。HTML を除いた説明）。値が空になっている所は、DD の説明文に数値が入っていないものです。

- **コレクター**（The Collector・6676・3000G）: 攻撃力50 脅威10 クリティカル率25% 死 体力が5%未満のチャンピオンにとどめを刺す。 税金 チャンピオンをキルした際、25の追加ゴールドを獲得する。
- **インフィニティ エッジ**（Infinity Edge・3031・3500G）: 攻撃力75 クリティカル率25% クリティカルダメージ30%
- **ドミニク リガード**（Lord Dominik's Regards・3036・3300G）: 攻撃力35 物理防御貫通35% クリティカル率25% ジャイアント スレイヤー 対象チャンピオンの増加体力に応じて、最大15%の追加ダメージを与える。このダメージは増加体力が1500のときに最大になる。
- **エッセンス リーバー**（Essence Reaver・3508・3050G）: 攻撃力50 スキルヘイスト20 クリティカル率25% 追撃 スキル使用後、次の通常攻撃で追加物理ダメージを与え、マナ 通常攻撃時効果を回復する。
- **モータル リマインダー**（Mortal Reminder・3033・3000G）: 攻撃力35 物理防御貫通30% クリティカル率25% 重傷 敵チャンピオンに物理ダメージを与えると、3秒間40%の「負傷」を付与する。
- **トリニティ フォース**（Trinity Force・3078・3333G）: 攻撃力36 攻撃速度30% 体力333 スキルヘイスト15 追撃 スキル使用後、次の通常攻撃で追加物理ダメージ 通常攻撃時効果を与える。 加速 通常攻撃で2秒間、移動速度が20増加する。
- **ブラッドサースター**（Bloodthirster・3072・3400G）: 攻撃力80 ライフ スティール15% イコルシールド ライフスティールで得た余剰の体力がシールドに変換される。
- **バーサーカー ブーツ**（Berserker's Greaves・3006・1100G）: 攻撃速度30% 移動速度45
- **マーキュリー ブーツ**（Mercury's Treads・3111・1250G）: 魔法防御20 移動速度45 行動妨害耐性30%
- **スイフトネス ブーツ**（Boots of Swiftness・3009・1000G）: 移動速度55 俊足 スロウ効果が25%低下する。
- **ロング ソード**（Long Sword・1036・350G）: 攻撃力10
- **ガーディアン ブレード**（Guardian's Blade・3177・950G）: 攻撃力30 体力150 スキルヘイスト15
- **コールフィールド ウォーハンマー**（Caulfield's Warhammer・3133・1050G）: 攻撃力20 スキルヘイスト10
- **セレイテッド ダーク**（Serrated Dirk・3134・1000G）: 攻撃力20 脅威10
- **ピッケル**（Pickaxe・1037・875G）: 攻撃力25
- **アジリティ クローク**（Cloak of Agility・1018・600G）: クリティカル率15%
- **女神の涙**（Tear of the Goddess・3070・400G）: マナ240 マナフロー (8秒、最大4チャージ) スキルが命中すると最大マナが3(相手がチャンピオンの場合は2倍)増加する。最大360。 手助け 通常攻撃がミニオンに5の物理ダメージを追加で与える。
- **ラピッド ファイアキャノン**（Rapid Firecannon・3094・2650G）: 攻撃速度35% クリティカル率25% 移動速度4% 心眼 エネルギー充填状態の通常攻撃が40の追加魔法ダメージを与え、その射程距離が35%増加する。
- **B. F. ソード**（B. F. Sword・1038・1300G）: 攻撃力40
- **偵察兵のパチンコ**（Scout's Slingshot・3144・600G）: 攻撃速度20% ブルズアイ チャンピオンにダメージを与えると追加魔法ダメージを与える。 通常攻撃でこのクールダウンが1秒短縮される。
- **シーン**（Sheen・3057・900G）: スキルヘイスト10 追撃 スキル使用後、次の通常攻撃で追加物理ダメージ 通常攻撃時効果を与える。

**材料（Data Dragon 16.23.1 の item.json の `from`。コアに出た完成品）**

- コレクター（3,000G） ＝ ピッケル ＋ セレイテッド ダーク ＋ アジリティ クローク
- インフィニティ エッジ（3,500G） ＝ B. F. ソード ＋ ピッケル ＋ アジリティ クローク
- ドミニク リガード（3,300G） ＝ ラスト ウィスパー ＋ ヌーンクィヴァー
- エッセンス リーバー（3,050G） ＝ シーン ＋ コールフィールド ウォーハンマー ＋ アジリティ クローク
- モータル リマインダー（3,000G） ＝ エクスキューショナー コーリング ＋ ラスト ウィスパー ＋ アジリティ クローク
- トリニティ フォース（3,333G） ＝ シーン ＋ ファージ ＋ ハースバウンド アックス

### wiki: コーキ（エージェントの読み取り。`research\corki_wiki.md` をそのまま入れた）
#### wiki: コーキのスキル（情報欄の「Last changed」は V26.22）
- **パッシブ**（Hextech Munitions・DD: ヘクステック榴散弾）: ダメージの種類は確定（通常攻撃の本体は物理）。
  - 効果: 通常攻撃に、追加の確定ダメージが付きます。量は攻撃力の20%です（「Corki's basic attacks deal bonus true damage equal to 20% AD.」）。
  - クリティカル: 追加の確定ダメージにも、クリティカルの倍率がかかります（「This damage is affected by critical strike modifiers.」）。
  - 魔法ダメージになる割合: 今は0です。「80% 魔法・20% 物理」に変える仕組みは、V14.10 で削除されました（「Removed: Corki's basic attacks are no longer modified to deal 80% AD magic damage and 20% AD physical damage.」）。
  - アイテム: ルナーン ハリケーンの追加の矢と、Spellblade（日本語名見つからず。シーンなどの効果）にも、確定ダメージが付きます。量は軽減前ダメージの20%です。
  - ダメージの出かた: 確定ダメージが先、物理ダメージが後の2回です。征服者のスタックなどには、1回として数えます。2回ともライフスティールが効きます。通常攻撃時効果は、最初に1回だけです。
  - 倒したとき: 確定ダメージで倒れても、物理ダメージは入ります。通常攻撃時効果で倒れると、確定ダメージは飛ばされます（wiki は「(bug)」と表示）。
  - 防がれるもの: 通常攻撃を防ぐ効果で防がれます（Counters の欄で Parries が Blocked）。
  - 行動妨害・回復・シールド: なし。
  - パッケージ（The Package・日本語名見つからず）と特注品のお届け！（Special Delivery）: 今はありません。V14.10 で削除されました（「The Package - Removed Innate」）。ARAM での出かた（V9.13「ARAM first package spawn time reduced to 5:00 from 8:00.」「ARAM package cooldown reduced to 150 seconds from 240.」）も、昔の履歴です。
  - 照合: 20% は、説明文と V14.21 の履歴（「AD ratio increased to 20% AD from 15% AD.」）の2か所で一致します。
- **Q**（Phosphorus Bomb・DD: 閃光弾）: ダメージの種類は魔法。
  - 欄の値: コスト 60/65/70/75/80 マナ、CD 9/8.5/8/7.5/7 秒、詠唱 0.25 秒、射程 825、効果の半径（EFFECT RADIUS）275（中心から）、弾速 1100。
  - ダメージ: 60/105/150/195/240（+増加攻撃力の125%）（+魔力の100%）の魔法ダメージ。
  - 視界（飛んでいる間）: 弾のまわりの視界を取ります。半径は 500 です（欄の「275 • 500」の 500。ツールチップは「Missile sight radius」）。地形の向こうは見えません。茂みの中は、弾がその茂みを通ったときだけ見えます。
  - 視界（着弾後）: 着弾点の視界を6秒取ります。当たった敵チャンピオンを、6秒見えるようにします。通常の視界なので、ステルスは見えません。着弾点の視界の半径は、見つからず。
  - 最短の飛行時間: 0.227 秒。
  - 射程の外を指したとき: 射程に入るまで歩いてから撃ちます（「Walk in range of the target location to cast」）。
  - 防がれるもの: スペルシールドで防がれます。投射物なので、ヤスオの風殺の壁、ブラウムの不破の盾、サミーラのブレードワール、メルの反駁で止まります。
  - 行動妨害・回復・シールド: なし。
  - 照合: CD は、欄の値・Patch history ページのホバーの要約・V14.16 の履歴・DD の4か所で一致。ダメージは、説明文と V25.19 の履歴（基本値・増加攻撃力125%）・V14.12 の履歴（魔力100%）で一致。コストは、欄の値・V14.20 の履歴・DD で一致。射程 825 は、欄の値・DD・V3.14 の履歴で一致。効果の半径 275 と視界の半径 500 は、欄の値の1か所だけ。6秒は説明文の1か所だけです（古い履歴 V1.0.0.129 にも「6 seconds」）。
- **W**（Valkyrie・DD: ワルキューレ機行）: ダメージの種類は魔法。
  - 欄の値: コスト 80/85/90/95/100 マナ、CD 20/18/16/14/12 秒、詠唱なし、ダッシュの距離 300〜600（ツールチップ「Minimum and maximum dash distance」）、当たり判定の半径（COLLISION RADIUS）100、効果の半径（EFFECT RADIUS）200、ダッシュの速さ 650＋移動速度の100%（ツールチップ「Dash speed」）。
  - 炎の跡: 進んだ距離に応じて、炎の床が最大3つできます。1つの床は2.5秒続きます。距離と床の数の対応は、見つからず。
  - ダメージ: 床の中の敵に、0.5秒ごとに魔法ダメージを与えます。床を出ても、1秒は続きます。
    - 1回: 30/45/60/75/90（+増加攻撃力の40%）（+魔力の30%）。
    - 合計: 150/225/300/375/450（+増加攻撃力の200%）（+魔力の150%）。1回の値の5倍にあたります（計算）。
  - 床の重なり: いくつ重なっても、ダメージは1つ分です（V14.10「Removed: Enemies can no longer take damage from multiple zones.」）。今のページの詳しい仕様は「No additional information.」です。
  - E との組み合わせ: ダッシュ中に E を使えます（「Gatling Gun can be cast during the dash.」）。
  - 射程の外を指したとき: 最大の距離まで飛びます（「Target at maximum range (clamped)」）。
  - 使えない・止まる条件: スネアとグラウンドの間は使えません。移動妨害（ノックアップなど）とノックダウンで止まります。
  - 防がれないもの: スペルシールドでは防がれません。
  - 行動妨害・回復・シールド: なし（スロウもありません）。
  - パッケージを持つときの変化: 今はありません。V14.10 より前は、パッケージを拾うと45秒間、W が特注品のお届け！に変わりました（長く飛ぶ、敵を押しのける、炎の跡で90%スロウ）。今は使えません。
  - 照合: CD は、欄の値・ホバーの要約・V14.3 の履歴・DD の4か所で一致。1回の基本値は、説明文と V26.01 の履歴で一致。係数は、V14.21 の履歴（増加攻撃力40%）と V14.3 の履歴（毎秒の魔力60%）に合います（毎秒60%を、V14.10 からの0.5秒ごとに直すと30%。計算）。距離は、欄の値と V14.10（最短300）・V5.22（最大600）の履歴で一致。0.5秒ごとと1秒の残りは、説明文と V14.10 の履歴で一致。床の数（3）と時間（2.5秒）は、説明文の1か所だけ。当たり判定の半径 100、効果の半径 200、ダッシュの速さは、欄の値の1か所だけ。コストは、欄の値・V14.10 の履歴・DD で一致。
- **E**（Gatling Gun・DD: ガトリングガン）: ダメージの種類は物理。
  - 欄の値: コスト 50/55/60/65/70 マナ、CD 12 秒（ツールチップ「Starts on-cast」＝使った時から数えます）、詠唱なし、扇形の半径 690（端から）、角度 35°（ツールチップ「Pending for test」＝未確認）。
  - 効果: 向いている方向の扇形に、4秒間撃ち続けます。0.25秒ごとに物理ダメージを与えます。
    - 1回: 5/8.125/11.25/14.375/17.5（+増加攻撃力の15%）。
    - 合計: 80/130/180/230/280（+増加攻撃力の240%）。1回の値の16倍にあたります（計算）。
  - 物理防御・魔法防御の低下: 当たるたびに1スタックが付きます（2秒。当たると更新。最大4）。
    - 1スタック: 3/3.5/4/4.5/5（固定値。割合ではありません）。
    - 最大: 12/14/16/18/20。4回（1秒）当てると最大になります。
  - 向き: 使うとカーソルの方を向きます。E の間に敵へ攻撃の指示を出すと、すぐその方を向きます。地面への攻撃移動（Attack Move）では向きません（wiki は「(unexpected)」と表示）。
  - 横と後ろ: 敵の当たり判定の端で判定します。そのため、すぐ横や後ろの敵にも当たります。
  - 防がれないもの: スペルシールドで防がれません。風殺の壁などを通り抜けます。
  - 通常攻撃: E の間も通常攻撃できます（DD のヒントと Strategy。ページの「He will also instantly turn when issuing an Attack order on enemies while Gatling Gun is active.」とも合います）。
  - 行動妨害・回復・シールド: なし。
  - 照合: CD は、欄の値・ホバーの要約・V14.10 の履歴・DD の4か所で一致。ダメージは、説明文と V14.24 の履歴で一致。低下量は、説明文と V14.12 の履歴で一致。最大4スタックは、説明文と V14.10 の履歴で一致。4秒は説明文の1か所だけです（古い履歴 V1.0.0.127 にも4秒）。半径 690 と角度は、欄の値の1か所だけ。コストは、欄の値・V14.20 の履歴・DD で一致。
- **R**（Missile Barrage・DD: 連発ミサイル）: ダメージの種類は物理。
  - 欄の値: コスト 35 マナ＋弾1つ、CD 2 秒、詠唱 0.175 秒、充填 20 秒、射程 1300（通常）・1500（ドデカミサイル）、爆発の半径 150（通常）・300（ドデカミサイル）、幅 80、弾速 2000。
  - 通常とドデカミサイルの区別: HTML のツールチップ（「Standard missile range」「Big One missile range」「Standard explosion radius」「Big One explosion radius」）で確かめました。幅と弾速は両方に共通です（「Both standard and Big One missile width」「Missile speed for both standard and Big One missiles」）。
  - 弾の数: 最大4つです。覚えたときに2つもらえます。復活したときは最大まで戻ります。
  - ダメージ: 100/190/280（+増加攻撃力の90%）の物理ダメージ。最初に当たった敵で爆発し、まわりの敵にも当たります。範囲の中心は、ミサイルがぶつかった位置です。
  - ドデカミサイル（Big One）: 3発ごとに出ます。ダメージは +100% で、200/380/560（+増加攻撃力の180%）です。射程と爆発の範囲も大きくなります。死んでも、ドデカミサイルまでの数は残ります。
  - 自動効果: チャンピオンに通常攻撃（通常攻撃時効果）を当てると、残りの充填時間が2〜6秒縮みます。クリティカル率で決まります（0%で2秒、10%ごとに +0.4秒、100%で6秒。HTML の表の値）。
  - 撃つ位置: 詠唱を始めた位置から撃ちます。
  - 防がれるもの: スペルシールドで防がれます。投射物なので、風殺の壁などで止まります。
  - アイテム: マリグナンスで R が与えたダメージは、赤月の刃の自動効果に数えません。
  - 行動妨害・回復・シールド: なし。
  - 照合: 通常のダメージは、説明文と V26.22 の履歴で一致。ドデカミサイルの値は、説明文の1か所だけです（「100% increased damage」の2倍とは合います。V26.22 の履歴には書かれていません）。充填 20 秒は、欄の値・ホバーの要約・V14.10 の履歴で一致。CD 2 は、欄の値・DD・V3.13 の履歴で一致。最大4つと覚えたときの2つは、説明文と V14.10 の履歴で一致。2〜6秒は、説明文と V26.14 の履歴で一致。コスト 35 は、欄の値・V14.10 の履歴・DD で一致。射程と半径は、欄の値の1か所だけです（DD の射程 1225 とは違います）。通常の爆発の半径 150 は、履歴の最後の記載（V1.0.0.63「Area of effect reduced to 200 from 225.」、ドデカミサイルは 300）と食い違います。150 への変更は、履歴に見つかりません。
- **基本ステータス**: 体力 610（+100）、マナ 350（+40）、体力回復（5秒あたり）5.5（+0.55）、マナ回復（5秒あたり）7.4（+0.7）、物理防御 27（+4.5）、魔法防御 33（+1.1）、攻撃力 52（+2.5）、移動速度 325、通常攻撃の射程 550、攻撃速度 0.644（成長 +2.8%。AS ratio は「N/A」＝基本の攻撃速度と同じ）、前隙（Windup）27%、クリティカルダメージ 200%、通常攻撃の弾速 2000、当たり判定の半径 65、自動で狙う範囲 550。
  - 適応型（Adaptive type）: 物理（Physical）。
  - 情報欄の評価: Damage 3、Toughness 1、Control 1、Mobility 2、Utility 1。
  - 照合: 体力・マナ・マナ回復・物理防御・魔法防御・攻撃力・攻撃速度・移動速度・射程の基本値と成長は、情報欄と変更履歴（V26.16、V26.14、V25.06、V14.22、V14.12、V14.10、V12.22、V10.23、V1.0.0.152、V1.0.0.100）で一致。体力回復 5.5 は、情報欄と V8.3 の履歴で一致。体力回復の成長 0.55 は、情報欄の1か所だけ。
  - 前隙: 情報欄は 27% です。V14.10 の履歴は「Attack windup increased to 11.6% from 10%.」です。食い違うので、両方を記録します。同じ物差しかどうかは、見つからず。
- **値段**: 1575 BE / 790 RP（HTML のアイコンと分類名「Category:1575 BE champion」「Category:790 RP champion」で確かめました）。
- **変更履歴**:
  - V26.19〜V26.23: V26.22 の1件だけです。
    - R: 「Base damage increased to 100 / 190 / 280 from 90 / 170 / 250.」「Bonus AD ratio increased to 90% bonus AD from 85%.」。ドデカミサイルの変更は書かれていません。
  - それより前の大きな変更（3件）:
    - V14.10（Gameplay Update）: 作り直しに近い変更です。P を「80% 魔法・20% 物理」から「追加の確定ダメージ」に変えました（当時は15%）。パッケージと特注品のお届け！を削除しました。R を物理ダメージにして、充填 20 秒・最大4つ・通常攻撃で充填が縮む仕組み（「Basic attacks on-hit against champions refund 2 – 4 (based on critical strike chance) seconds of recharge time.」）を入れました。W に最短の距離 300 と0.5秒ごとのダメージを入れました。E を物理ダメージにして、CD を 16 → 12 秒にしました。
    - V14.21: P「AD ratio increased to 20% AD from 15% AD.」。
    - V26.14: R「On-hit cooldown reduction increased to 2 – 6 (based on critical strike chance) from 2 – 4.」。攻撃力の成長 2 → 2.5。
  - 参考（範囲の少し前）: V26.16 で魔法防御 30 → 33（成長 1.3 → 1.1）。V26.01 で W の1回の基本値 40/55/70/85/100 → 30/45/60/75/90。

#### wiki: モード別の違い（Map-Specific Differences）
| スキル | 違い（原文） |
|---|---|
| パッシブ | ARAM differences: 記載なし / Swiftplay differences: 記載なし |
| Q | ARAM differences: 記載なし / Swiftplay differences: 記載なし |
| W | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena differences だけあり: 「Total AP ratio changed to 180% AP.」「Cooldown changed to 16 / 15 / 14 / 13 / 12 seconds.」。Arena は使わない） |
| E | ARAM differences: 記載なし / Swiftplay differences: 記載なし |
| R | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena differences だけあり: 「Base damage changed to 100 / 200 / 300.」。Arena は使わない） |

- **情報欄の Special statistics**（チャンプ全体の補正。タブ名は HTML の data-title で確かめました）:
  - ARAM: 「Damage Dealt +0%」「Damage Received -10%」「Ability Haste -20」。
  - Swiftplay と Arena: タブはありますが、中身はありません。
  - ほかのモード（使わない）: Nexus Blitz「Damage Dealt +5%」「Damage Received +0%」。One For All・Ultra Rapid Fire・Ultimate Spellbook は、どれも ±0%。
  - 照合: ARAM の値は、別にまとめたメイヘムの調整（mayhem_overrides.md）の ARAM の列（受けるダメージ −10%、スキルヘイスト −20）と一致します。
- **ARAM: Mayhem** の記載: 読めた範囲に無し（3つのページの本文と HTML に「Mayhem」の語は0件）。
  - 参考: mayhem_overrides.md のメイヘムの表に「Damage received changed to -5% from -10%.」があります。
  - 与えるダメージ（±0%）とスキルヘイスト −20 は、メイヘムの表にありません。そのため ARAM のままです（同じファイルの説明「ARAM: Mayhem features all overrides from regular ARAM plus an additional layer of overrides」による）。
  - スキルヘイスト −20 での実際の CD は、計算していません。
- **読めた範囲**:
  - `Corki.txt` 1〜2755行（全部）、`Corki_Patch_history.txt` 1〜1402行（全部）、`Corki_Strategy.txt` 1〜142行（全部）。
  - HTML（Grep と抽出）: `Corki.html` のモードのタブ（Special statistics の7つ、Map-Specific Differences の2つ）、欄の値のツールチップ、値段のアイコン、R のクリティカル率の表、「(bug)」「(unexpected)」の印。`Corki_Strategy.html` の最終編集日と空の見出し。
  - ページの版: Corki?oldid=4047300、Corki/Patch_history?oldid=4092050、Corki/Strategy?oldid=3841167。HTML の保存は 2026-12-02 14:55。
  - 最終編集: チャンプのページは 2026年7月29日 13:12、Patch history は 2026年11月3日 21:22。チャンプのページの R のダメージは、V26.22 の値（100/190/280）で表示されています。

#### wiki: Strategy（最終編集 2024年12月16日 01:02。アーカイブ）
- アーカイブの表示: 冒頭に「the League of Legends Wiki has decided to retire strategy pages」「This page continues to exist for archive purposes.」とあります。
- 要約（「合う」文だけ。数値は使いません）:
  - Q で、近くの茂みに敵が隠れていないかを探れます。
  - W は、逃げるためにも使えます。
  - E を撃っている間も、通常攻撃を続けられます。
  - R の爆発には範囲があります。ミニオンの後ろに隠れた敵にも当たります（Strategy では、敵向けの注意として書かれています）。
  - W で戦いに飛び込んだ後のコーキは、無防備になります。敵はそこを狙ってきます（敵向けの注意）。
  - コーキは、割合で防御を下げる効果や、最大体力の割合のダメージを持ちません。
  - メイヘム（ARAM）向けの文: Howling Abyss（ARAM のマップ）のアイテム表があるだけです。集団戦や味方の守り方についての文は、ありません。
- アイテム表（アイコンだけの3つの表）: 文の数に入れません。勧めとしても使いません。今のアイテムの有無だけを、DD 16.23.1 の item.json で見ました。
  - Summoner's Rift と Twisted Treeline の表: メイヘムに関係しません。Warding Totem（日本語名見つからず）は、今の DD にその名前がありません（今のステルス ワードにあたる（推測））。ほかは今もあります。
  - Howling Abyss（ARAM のマップ）の表: ガーディアン ハンマー、ブーツ（表では Boots of Speed）、体力ポーション、トリニティ フォース、ソーサラー シューズ、インフィニティ エッジ、エッセンス リーバー、ラピッド ファイアキャノン、マルモティウスの胃袋、ブラッドサースター、マーキュリアル シミター、ラース エリクサーは、ARAM のマップ（12）で買える版があります。Oracle's Extract（日本語名見つからず）は、DD にありません。コラプト ポーションは DD にありますが、買えません（purchasable が false）。
  - 本文のアイテム: アダプティブ ヘルムは、DD に id 228004 だけがあり、SR・ARAM のマップでは買えません。ほかは今もあります。
- 空の見出し: Champion Spotlight は、動画の埋め込みだけです。Ability Usage と Rune Usage は、HTML でも中身が空です。
- **Strategy の文の照合**（1行に1文。「合わない」の行が、使わない文です）:

| # | 原文（要点） | 判定 | 理由 |
|---|---|---|---|
| 1 | 「Phosphorus Bomb can be used to reveal enemy units that might be hiding in a nearby patch of brush.」 | 合う | Q は飛んでいる間と着弾点の視界を取ります |
| 2 | 「Valkyrie can be used defensively as well, so try using it for a quick escape.」 | 合う | W は 300〜600 のダッシュです |
| 3 | 「Corki can continue to attack while using Gatling Gun.」 | 合う | E は詠唱なしで、E の間の攻撃の指示の仕様があります |
| 4 | 「Maximizing Gatling Gun is key to mastering Corki.」 | 確かめられない | 評価の文です |
| 5 | 「Watch out for Corki's Missile Barrage.」 | 合う | R は今も遠くまで届く範囲ダメージです |
| 6 | 「They deal splash damage, so you can get hit even when hiding behind minions.」 | 合う | 最初に当たった敵で爆発し、まわりにも当たります |
| 7a | 「Corki is vulnerable after he uses his Valkyrie … so try switching focus to him if he uses them to enter a fight.」（W の部分） | 合う | 今の移動スキルは W だけです |
| 7b | 同じ文の「… or Special Delivery」の部分 | 合わない | 特注品のお届け！は V14.10 で削除されました |
| 8 | 「Corki's ability to deal magic damage with his basic attacks, and his abilities doing magic damage and scaling with AD …」 | 合わない | 通常攻撃は物理＋確定です。E・R も物理です（V14.10） |
| 9 | 「Due to him dealing mainly magic damage, Sorcerer's Shoes is considered a core item for his build.」 | 合わない | 魔法が主ではありません。ソーサラー シューズは今もあります |
| 10 | 「Although he deals magic damage with his autos, he builds mostly like a caster ADC … Trinity Force …」 | 合わない | 通常攻撃は魔法ではありません。トリニティ フォースは今もあります |
| 11 | 「This does not mean that Corki never builds attack speed.」 | 確かめられない | ビルドの話です |
| 12 | 「… the combination of Statikk Shiv and Rapid Firecannon is quite common on him …」 | 確かめられない | 昔のビルドの流行です。スタティック シヴ・ラピッド ファイアキャノンは今もあります |
| 13 | 「When combined with Infinity Edge, he deals a lot of burst damage to a single target …」 | 確かめられない | ビルドの評価です。インフィニティ エッジは今もあります（P の確定ダメージにクリティカルの倍率がかかる点とは矛盾しません） |
| 14 | 「Trinity Force is a core item for him for the aforementioned reason.」 | 確かめられない | ビルドの評価です |
| 15 | 「It synergizes well with his tendency to cast a lot of spells, and he has decent base AD for a marksman.」 | 確かめられない | ほかのチャンプとの比較が要ります |
| 16 | 「Also, half of the Spellblade proc is converted to magic damage, thanks to his passive.」 | 合わない | 今は軽減前の20%の確定ダメージが付くだけです |
| 17 | 「Even in an AD focused build, Void Staff is a recommended purchase.」 | 合わない | 理由（ダメージの多くが魔法）が今は違います。ヴォイド スタッフは今もあります |
| 18 | 「The majority of his damage is magic, unlike other marksman.」 | 合わない | 魔法ダメージは Q・W だけです |
| 19 | 「Liandry's Torment is also an okay option due to his abilities being either spammable or being damage over time.」 | 確かめられない | ビルドの評価です。ライアンドリーの仮面は今もあります（W・E が継続ダメージなのは合います） |
| 20 | 「Don't be fooled by the fact that Corki builds AD.」 | 合わない | 「魔法が主」が前提です |
| 21 | 「His only source of physical damage comes from his basic attacks (20%) and his Gatling Gun (50%).」 | 合わない | 通常攻撃は全部が物理（＋確定）で、E・R も物理です |
| 22 | 「His damage is mostly magic, and he is more focused on burst than sustained damage.」 | 合わない | 魔法が主ではありません |
| 23 | 「… building items like Spirit Visage and Abyssal Mask is better than building items like Thornmail or Frozen Heart …」 | 合わない | 前提が違います。4つ（スピリット ビサージュ、アビサル マスク、ソーンメイル、フローズン ハート）は今もあります |
| 24 | 「Adaptive Helm is actually the best defensive item to build against Corki.」 | 合わない | 前提が違います。アダプティブ ヘルムは、DD で SR・ARAM のマップでは買えません |
| 25 | 「He is going to auto a lot and spam his abilities, both count as magic damage sources done in less than 4 seconds.」 | 合わない | 通常攻撃は魔法ではありません |
| 26 | 「As such, they are reduced by Adaptive Helm.」 | 合わない | 25 と同じ前提です。アイテムも買えません |
| 27 | 「Randuin's Omen is still a good option … although be wary that half of his crits are converted into magic damage.」 | 合わない | クリティカルは魔法になりません。ランデュイン オーメンは今もあります |
| 28 | 「Corki still deals a small amount of physical damage, so armor is not completely useless against him.」 | 合わない | 物理ダメージは少なくありません |
| 29 | 「The armor instead helps against other sources of physical damage from Corki's team …」 | 合わない | 前提（コーキに物理防御が効きにくい）が違います |
| 30 | 「When used in conjunction with Adaptive Helm, Corki's damage output drops dramaticly as both of the item's passives affect him.」 | 合わない | 前提が違います。アイテムも買えません |
| 31 | 「This also means that Maw of Malmortius and Abyssal Mask are good options against him, especially if he goes mid.」 | 合わない | 前提が違います。マルモティウスの胃袋・アビサル マスクは今もあります |
| 32 | 「As a bot lane ADC, he is mostly picked on full AD teams to make up for their lack of magic damage.」 | 合わない | 魔法ダメージ役という前提が違います |
| 33 | 「However, he tends to fall off late game compared to other ADCs.」 | 確かめられない | 比較の評価です |
| 34 | 「His autos are short ranged, forcing him to rely on his spells to deal damage at a safer range …」 | 確かめられない | 射程 550 はページと合います。短いかどうかは比較が要ります |
| 35 | 「… despite the fact that he deals magic damage instead of physical damage, he doesn't actually have the tools to combat tanks.」 | 合わない | 前提（魔法ダメージ）が違います |
| 36 | 「He tends to itemize for burst instead of sustained damage.」 | 確かめられない | ビルドの傾向です |
| 37 | 「In addition, he lacks things like percentage resistance reduction or damage based on a percentage of the enemies' health.」 | 合う | E の低下は固定値です。最大体力の割合のダメージもありません |
| 38 | 「… his sustained damage still tends to be inferior to dedicated hypercarry ADCs like Vayne, Twitch, or Kog'Maw.」 | 確かめられない | 比較の評価です（ヴェイン・トゥイッチ・コグ＝マウ） |

- 数: 合う 7、合わない 21、確かめられない 11（計39行。38文のうち1文を2行に分けました）。

#### wiki: DD との違い
- R の射程: DD は 1225。wiki は 1300（通常）・1500（ドデカミサイル）。
- E の射程: DD は 600。wiki は扇形の半径 690（端から）、角度 35°。
- W の射程: DD は 600。wiki は 300〜600（最短 300）。
- R のコスト: DD は 35。wiki は「35 mana + 1 Ammo」（弾を1つ使う）。DD の説明には、充填 20 秒の数字がありません。
- P: DD は「通常攻撃ダメージの一定割合を追加確定ダメージとして与える。」で、数字がありません。wiki は攻撃力の20%です。
- DD の敵向けヒント: 「「ワルキューレ機行」または「特注品のお届け！」使用後のコーキは無防備になる。」の特注品のお届け！は、wiki では V14.10 で削除されています。
- 同じ値: Q（CD 9/8.5/8/7.5/7、射程 825、コスト 60/65/70/75/80）、W（CD 20/18/16/14/12、コスト 80/85/90/95/100）、E（CD 12、コスト 50/55/60/65/70）、R（CD 2）。
- タグ: DD は「Marksman, Mage」。wiki の Class は Marksman で、Legacy class が「Marksman, Mage」です。

#### 取得できなかった項目（wiki・コーキ）
- スキルごとの ARAM・Swiftplay の違い: どのスキルにも記載なし（Arena だけ）。
- 「Mayhem」の語: 3つのページに無し。
- Q の着弾点の視界（6秒）の半径: 見つからず（500 は、飛んでいる弾の視界の半径です）。
- W の距離と床の数の対応: 見つからず（「depending on the distance traveled」だけ）。
- W の床が重なったときの扱い: 今のページは「No additional information.」です。V14.10 の履歴だけにあります。
- R の充填時間がスキルヘイストで縮むか: 見つからず（今のページに記載なし。古い履歴 V1.0.0.104 に「Recharge time is reduced by cooldown reduction effects.」があるだけ）。ARAM・メイヘムのスキルヘイスト −20 が充填に効くかも、分かりません。
- E の角度 35°: wiki が「Pending for test」（未確認）と表示しています。
- 前隙: 情報欄の 27% と、V14.10 の履歴の 11.6% が食い違います。
- R の通常の爆発の半径 150: 欄の値の1か所だけです。150 への変更は、履歴に見つかりません（最後の記載は V1.0.0.63 の 200）。
- 名前: The Package・Spellblade・Oracle's Extract の日本語名は、見つからず（対応表に無し）。
- Strategy: Champion Spotlight は動画だけです。Ability Usage・Rune Usage は空です。

### あなたの試合: コーキ（`user_w35.py`）

- 入力
  - processed（12/2 12:08 の build_dataset。468試合）: SR は 12/02 11:57 開始の試合まで、メイヘムは 12/02 00:47 開始の試合まで。
  - processed に無い LCU の試合: なし（12/2 の fetch_lcu は、LoL クライアントが起動していなかったので回していない）
  - あなたのメイヘム（リメイクを除く）: 124試合。
- 勝率は Wilson の95%区間。10試合未満は（参考）。リメイク・Bot・練習・チュートリアルは勝率から除く。
- LCU の試合は、味方への回復・シールドと死亡時間が0、ポジションと challenges の列が空（CLAUDE.md）。ダメージ比率・被ダメ＋軽減の比率・KP は計算した値（dmg_share・tank_share・kp_calc）。
- **ほかのプレイヤーの節は、集計だけ**です（シートにも集計だけを書く。試合ごとの日時・相手の名前は書かない）。

#### コーキを使った試合（全キュー。リメイク等も表に残す）
- 0試合（全キュー）

#### メイヘムの同じ試合の同クラスとの比べ（あなたの試合）
- メイヘムで使った試合なし

#### メイヘムで、あなた以外のコーキ（あなたを除く両チーム。リメイクを除いた試合。集計だけ）
- （公開するメタメモでは、相手・味方にいたときのあなたのチームの勝敗と、3人未満の体の内訳・範囲・ビルド・オーグメントは載せていない。シートの担当メモ 6章と同じ決まり。数え方は第34波と同じ）
- **人数と平均**: 3人。ダメージ比率の平均 **13.4%**、被ダメ＋軽減の比率の平均 15.2%（第34波と同じ定義）。
- 内訳: 味方 2人・相手 1人。
- ダメージ比率の範囲: 12.7%〜13.9%（中央値 13.4%）。
- そのコーキたちの K/D/A の平均: 3.0 / 8.3 / 9.0、デス/10分の平均 6.28。
- 最終ビルドに入っていた人数（3人中。多い順の上位12。消耗品・靴も数えた）: バーサーカー ブーツ 2人、ピッケル 2人、アジリティ クローク 2人、インフィニティ エッジ 2人、女神の涙 2人、セレイテッド ダーク 1人、ラピッド ファイアキャノン 1人、B. F. ソード 1人、エッセンス リーバー 1人、偵察兵のパチンコ 1人、ドミニク リガード 1人、シーン 1人
- うち、心の鋼 0人・ワーモグ アーマー 0人。
- オーグメントを選んでいた人数（3人中。多い順の上位12。勝率は出さない）: ロングシュート 1人、ブンブン！ 1人、アンパッサン 1人、ジュエル ブレスレット 1人、エーテル武器 1人、ダブルタイム 1人、変質: ゴールド 1人、まさにクリティカル 1人、タップダンサー 1人、闘争交響曲 1人、マジックミサイル 1人

#### コーキに倒されたデス（deaths の killer がコーキ）
- 全キュー 3回、うちメイヘム 1回（processed の deaths.csv と、タイムラインのある LCU の試合）。キュー別: スイフト 2回、メイヘム 1回

#### 所持
- 未所持（`champions_minimal` の ownership.owned = False。12/02 12:05 の取得）。この週の無料ローテにも入っていない（freeToPlay = False）

### 選択画面の扱いと第34波の点（共通の担当メモ `brief\ctx\_common_w35.md` の行）
- 選択画面の決まり（[遠隔シート](../common/cheatsheet_ranged_26.23.md) 3-1）・買う判断・ビルドの決まりは、引用だけで、変えていません。

| 体 | 届け方（遠隔シート） | arammayhem（データ日 11/29） | 遠隔シート 3-1（11/23） | 攻略シート 6章（11/18） | デッキと値段 | 第34波の点 | ほかのプレイヤー（あなたの試合） |
|---|---|---|---|---|---|---|---|
| コーキ（`corki`） | 遠隔・通常攻撃型 | #17 S・52.29%・ピック率 8.53%（Rank Δ 変化なし（表示なし）） | 3-1 に無い | 6章に無い（11/18 は未所持） | **未所持**（1575 BE / 790 RP）。今週と過去の無料ローテ（git の履歴で分かる3週分）にも無い → **デッキに入らない** | ケイトリン・アッシュの6つ（T）: **3/6**（満たす: T2・T4・T6。満たさない: T1 射程（基本 550。伸ばす技なし）、T3 遠くから当てるスキル（Q 閃光弾は射程 825）、T5 同じ型のビルド（2/5）） | **人数と平均**: 3人。ダメージ比率の平均 **13.4%**、被ダメ＋軽減の比率の平均 15.2%（第34波と同じ定義）。 |

- **コーキ**: 今は **S #17**。**未所持で、デッキに入らない**（1575 BE / 790 RP）。遠隔シート 5章で、メイヘムだけの購入候補の**4位**（11/25 の時点は #16 S）。買えば、Tier の決まりでは「取る」。

### 取得できなかった項目（第35波・コーキ）
- arammayhem: 試合数・地域・ランク帯（どのページにも書かれていない）。コアと完成品の表のパッチ（ページに書かれていない。第26〜31波では 26.22 の値のままとみていた）。靴とスタートの表のパッチ。
- オーグメントの効果のうち、上の表で「見つからず」の行。説明文が途中で切れているもの（「the required number of」など）は、サイトの表示のまま。
- wiki で読めなかった値は、上の wiki の節の「取得できなかった項目」にあります。

## 取得の不具合と直し方（第35波）
- arammayhem のオーグメントのページの URL は、名前のケバブ（例: jeweled-bracelet）とは限りませんでした（スタックサウルス・レックスは `stackosaurusrex`。ビルドのページのリンクで確かめて取り直した）。
- オーグメントのページの名前の前に「NEW」が付くもの（スライムタイム）で、名前とレア度が1つずれていました。`aug_w35.py` で「NEW」を外すように直しました（第30波の扱いと同じ）。
- `user_w35.py` の作りかけで、ほかのプレイヤーの勝敗の列名が重なる不具合と、デス/10分の列が participants に無い不具合を直しました（出力には影響なし。直した後に回した）。
- wiki の読み取りの一部（ジリアンなど）に、「ARAM の違いは、メイヘムでもそのまま効く」という書き方があります。これは、wiki の「メイヘムは ARAM の調整を引き継ぐ」という記述からの読みです。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとされるため、シートでは「メイヘムにもかかるかは確かではない」と書きました（上の wiki の節は、エージェントの読み取りのまま）。
- 12/2 15:4x に、利用の上限で、wiki の読み取りのエージェント5つ（スウェイン・ドレイヴン・ビクター・グレイブス・ヴェイン）と書き手2つが途中で止まりました。15:50 のリセットの後、止まったところから続けさせました。スウェイン・ドレイヴン・ビクターの読み取りは、止まる前にファイルを書き終えていて（5つの節がそろっていた）、そのまま使いました（最後の自己確認は済んでいない）。
