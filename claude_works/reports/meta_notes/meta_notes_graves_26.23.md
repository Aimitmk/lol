# メタメモ（グレイブスのメイヘム用シート。第35波）

作成日: 2026-12-02

| 項目 | 内容 |
|---|---|
| 目的 | 12/2 の依頼「ブランドとスレッシュとオレリアン・ソルとジリアンとソナとビクターとルシアンとグレイブスとコーキとドレイヴンとヴェインとジンとカイ＝サとスウェインとのmd fileが欲しい」への調査です。12/2 のあなたの回答で、14体ともメイヘム用の1枚だけを作りました（読み手はあなた）。このファイルはグレイブスの分です |
| シート | [グレイブス（メイヘム用）](../mayhem/cheatsheet_graves_mayhem_26.23.md) |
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
| 2026-12-02 13:11:53 | https://arammayhem.com/build/graves/ | 200 492,648 |
| 2026-12-02 13:12:20 | https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem?action=raw | 200 68,323 |
| 2026-12-02 13:12:23 | https://wiki.leagueoflegends.com/en-us/Module:ChampionData/data?action=raw | 200 392,299 |
| 2026-12-02 13:12:26 | https://wiki.leagueoflegends.com/en-us/Module:MapChanges/data/aram?action=raw | 200 18,232 |
| 2026-12-02 14:53:40 | https://arammayhem.com/tier-list/ | 200 255,514 |
| 2026-12-02 14:55:15 | https://wiki.leagueoflegends.com/en-us/Graves | 200 845,693 |
| 2026-12-02 14:55:18 | https://wiki.leagueoflegends.com/en-us/Graves/Patch_history | 200 449,185 |
| 2026-12-02 14:55:21 | https://wiki.leagueoflegends.com/en-us/Graves/Strategy | 200 172,472 |
| 2026-12-02 15:05:17 | https://arammayhem.com/augments/jeweled-bracelet/ | 200 97,403 |
| 2026-12-02 15:05:19 | https://arammayhem.com/augments/big-shot/ | 200 101,742 |
| 2026-12-02 15:05:22 | https://arammayhem.com/augments/escapade/ | 200 113,933 |

- 読み取り（第33・34波のスクリプトを、このセッションの作業フォルダに写して使った）
  - arammayhem のビルド: `aram_only.py`（中身は `sites_parse.aram()`）。オーグメント・コンボ欄・スキル・スタート・靴・コア・完成品。
  - arammayhem のオーグメントの説明文: `aug_w35.py`（新しく書いた。「← Back to Augments 名前 レア度 説明 Last updated」の並び）。
  - wiki: `wiki_text.py` で本文をテキストにし、1体に1つのエージェントが読んだ（指示書 `wiki_brief_w35.md`。WebFetch は使っていない）。
  - メイヘムの調整: `mayhem_overrides.py`（ARAM: Mayhem のページの List of mode overrides と、Module:ChampionData の aram の値）。
  - Data Dragon: 第24波の DD のまとめ（16.23.1。`digest\dd\Graves.md`・`_items.md`）。
  - あなたの試合: `user_w35.py`（user_w30.py を14体に広げた）。ほかのプレイヤーは、リメイクを除いたあなたのメイヘムの試合で数えた（第34波と同じ定義）。processed だけで第34波のシートの値（ほかのプレイヤーの人数・平均、スレッシュ・スウェインのあなたの値）が出ることを、自己テストで確かめた（`digest\user\_selftest.md`）。

## 結果（第35波）

### arammayhem: ティアリスト（データ日の確かめ）
- 12/2 14:53 の取り直し: 「Updated for Patch 26.23 · Data updated: 2026-11-29」。第34波の取得（13:03）の見出しも「Updated for Patch 26.23 · Data updated: 2026-11-29」で、同じでした。
- グレイブス（Graves）: Tier S・順位の動き▼2・勝率 51.69%・クラス Marksman（ティアリストのページ）

### arammayhem: グレイブス（26.23・データ日 2026-11-29。スクリプトで取得）
- **見出し**: S・#12（Rank Δ ▼2）・勝率 51.69%・ピック率 11.99%
- **オーグメント**（ページ上の評価・順位 / 全体の評価・順位 / 出現率）
  - プリズム: 剣を構えよ S+#1 / S#5 / 17.56%、ビッグショット A#16 / A#48 / 14.63%、ジュエル ガントレット S#4 / S#12 / 9.17%、ピエロ大学 A+#12 / A+#28 / 4.81%、ウルトラ ハイドラ S-#9 / S-#20 / 3.06%、初志貫徹 S#3 / S#10 / 2.72%
  - ゴールド: ジュエル ブレスレット A+#12 / A+#29 / 22.62%、インフィニティ エッジ アップグレード A+#13 / A+#31 / 19.07%、ソウルサイフォン A+#10 / S-#21 / 16.77%、歯の妖精 S-#8 / S-#13 / 10.82%、まだ、ここにいる S-#5 / S#8 / 10.26%、変質: プリズム S#3 / S+#3 / 9.44%
  - シルバー: 無骨なる力 S+#1 / S#7 / 14.21%、コレクター アップグレード A#14 / A#46 / 11.18%、ゴアドリンク S-#5 / A+#27 / 8.63%、タンクこそ至高 A+#8 / A+#33 / 8.33%、魔攻のいたずら A+#10 / A+#36 / 7.18%、脱出プラン S#2 / S-#16 / 3.74%
- **コンボ欄**（0件。説明は英語の原文）: 
- **スキル**（最大にする順。ピック率 / 勝率）: Q＞E＞W 39.54% / 53.23%、Q＞W＞E 25.18% / 52.76%、E＞Q＞W 12.68% / 52.79%
- **スタート**（ピック率 / 勝率）: ロング ソード → コールフィールド ウォーハンマー 6.11% / 54.00%、ロング ソード → ピッケル 9.03% / 52.46%、ロング ソード → ガーディアン ブレード 3.82% / 53.34%、セレイテッド ダーク 5.42% / 52.33%、ロング ソード → セレイテッド ダーク → ガーディアン ブレード 1.50% / 53.15%
- **靴**: マーキュリー ブーツ 15.66% / 49.75%、バーサーカー ブーツ 9.30% / 49.29%、スイフトネス ブーツ 0.49% / 54.73%
- **コア上位5**: ヒュブリス → コレクター → インフィニティ エッジ（19.20% / 54.48%）、コレクター → インフィニティ エッジ → ドミニク リガード（16.77% / 54.88%）、ヒュブリス → コレクター → ドミニク リガード（10.39% / 54.32%）、コレクター → ヒュブリス → インフィニティ エッジ（5.41% / 54.49%）、コレクター → ドミニク リガード → インフィニティ エッジ（4.97% / 54.66%）
- **完成品の上位5**: コレクター（91.29% / 53.47%）、インフィニティ エッジ（80.91% / 53.80%）、ドミニク リガード（59.94% / 54.74%）、ヒュブリス（54.05% / 54.13%）、ブラッドサースター（37.98% / 53.27%）
- **ページの履歴**（Stats history のスナップショット。日付はスナップショットの日。48件のうち 11/10 以降）

| スナップショット | パッチ | Tier・順位 | 勝率 | ピック率 |
|---|---|---|---|---|
| 2026-11-10 | 26.22 | S・#14 | 51.10% | 11.28% |
| 2026-11-12 | 26.22 | S・#14 | 51.13% | 11.29% |
| 2026-11-13 | 26.22 | S・#14 | 51.14% | 11.27% |
| 2026-11-14 | 26.22 | S・#14 | 51.14% | 11.26% |
| 2026-11-15 | 26.22 | S・#14 | 51.13% | 11.24% |
| 2026-11-16 | 26.22 | S・#13 | 51.14% | 11.21% |
| 2026-11-17 | 26.22 | S・#13 | 51.15% | 11.20% |
| 2026-11-18 | 26.22 | S・#13 | 51.15% | 11.20% |
| 2026-11-19 | 26.22 | S・#13 | 51.15% | 11.21% |
| 2026-11-20 | 26.22 | S・#15 | 51.16% | 11.15% |
| 2026-11-21 | 26.23 | S・#11 | 51.83% | 12.08% |
| 2026-11-23 | 26.23 | S・#9 | 51.97% | 12.33% |
| 2026-11-24 | 26.23 | S・#9 | 52.03% | 12.48% |
| 2026-11-25 | 26.23 | S・#9 | 51.98% | 12.43% |
| 2026-11-27 | 26.23 | S・#11 | 51.83% | 12.20% |
| 2026-11-28 | 26.23 | S・#11 | 51.77% | 12.13% |
| 2026-11-29 | 26.23 | S・#10 | 51.73% | 12.05% |
| 2026-11-30 | 26.23 | S・#12 | 51.69% | 11.99% |
- スナップショットの日付は、データ日の翌日とみられます（第30波と同じ見方。推測）。

### 前のシートとの比べ（作り直した体）
- 前のシート（2026-11-25 作成。第24波）の値: S #9・勝率 52.03%・ピック率 12.48%（データ日 11/23）
- コア（最多）: ヒュブリス → コレクター → インフィニティ エッジ（19.20% / 54.48%）
- 靴: マーキュリー ブーツ（16.21% / 50.18%）
- 今回のコア（最多）: ヒュブリス → コレクター → インフィニティ エッジ（19.20% / 54.48%）。
- コアと完成品の表は、第26〜31波でも 26.22 の値のままとみられていました（ガリオのページで確かめた）。今回のコアの1番目が前のシートと同じ値なら、表は変わっていません（下の表で照らす）。

### arammayhem: オーグメントの効果（グレイブスのページに出た18個）
- 出どころ: 第35波（今回取った説明文）、第34波（オーグメントの8ページ。12/2 13時台）、第30波（12ページ。11/30）、第3波（[メタメモ](meta_notes_26.23.md)の「### オーグメントの効果（arammayhem の説明文）」。全体の Tier・順位は 11/19 時点）。どれも英語の説明文のまま（第3波の表は、その表の書き方のまま）。
- オーグメントの勝率は載せない（Riot の開発者ポリシー）。

| レア度 | 日本語名 | 英語名 | ページ上の評価・順位 / 全体の評価・順位 / 出現率 | 説明文（出どころ） |
|---|---|---|---|---|
| プリズム | 剣を構えよ | Draw Your Sword | S+#1 / S#5 / 17.56% | 第3波の表（下） |
| プリズム | ビッグショット | Big Shot | A#16 / A#48 / 14.63% | A large percent of your Attack Speed is converted to Critical Strike Damage.（第35波。サイトの全体 A #82・ピック率 27.43%・更新 Nov 30, 2026） |
| プリズム | ジュエル ガントレット | Jeweled Gauntlet | S#4 / S#12 / 9.17% | 第3波の表（下） |
| プリズム | ピエロ大学 | Clown College | A+#12 / A+#28 / 4.81% | 第3波の表（下） |
| プリズム | ウルトラ ハイドラ | Ultra Hydra | S-#9 / S-#20 / 3.06% | 第3波の表（下） |
| プリズム | 初志貫徹 | Back To Basics | S#3 / S#10 / 2.72% | 第3波の表（下） |
| ゴールド | ジュエル ブレスレット | Jeweled Bracelet | A+#12 / A+#29 / 22.62% | Your Ultimate Ability can now critically strike.（第35波。サイトの全体 A+ #46・ピック率 29.60%・更新 Nov 30, 2026） |
| ゴールド | インフィニティ エッジ アップグレード | Upgrade Infinity Edge | A+#13 / A+#31 / 19.07% | 第3波の表（下） |
| ゴールド | ソウルサイフォン | Soul Siphon | A+#10 / S-#21 / 16.77% | 第3波の表（下） |
| ゴールド | 歯の妖精 | Tooth Fairy | S-#8 / S-#13 / 10.82% | Bursting enemies drops Teeth. Picking up Teeth grants you permanent Lethality and Magic Penetration.（第30波。更新 Nov 29, 2026） |
| ゴールド | まだ、ここにいる | Still Here | S-#5 / S#8 / 10.26% | 第3波の表（下） |
| ゴールド | 変質: プリズム | Transmute: Prismatic | S#3 / S+#3 / 9.44% | 第3波の表（下） |
| シルバー | 無骨なる力 | Blunt Force | S+#1 / S#7 / 14.21% | Increases attack damage by 20%.（第34波。更新 Nov 30, 2026） |
| シルバー | コレクター アップグレード | Upgrade Collector | A#14 / A#46 / 11.18% | Upgrades The Collector, empowering Death to have its execution threshold increased by 0.5% each time you kill an enemy champion, capped at a threshold of 12.5% of the target's maximum health, and Taxes to generate a further 25 gold (total 50 gold) from kills. Additionally, gain 250 gold.（第34波。更新 Nov 30, 2026） |
| シルバー | ゴアドリンク | Goredrink | S-#5 / A+#27 / 8.63% | 第3波の表（下） |
| シルバー | タンクこそ至高 | Tank It Or Leave It | A+#8 / A+#33 / 8.33% | 第3波の表（下） |
| シルバー | 魔攻のいたずら | escAPADe | A+#10 / A+#36 / 7.18% | Convert all of your ability power into bonus attack damage at a rate of 1 bonus attack damage per 1.66 ability power. Additionally, increase your total attack damage by 15%.（第35波。サイトの全体 A+ #57・ピック率 21.30%・更新 Nov 30, 2026） |
| シルバー | 脱出プラン | Escape Plan | S#2 / S-#16 / 3.74% | 第3波の表（下） |

**第3波の表から写した行**（行をそのまま。全体の Tier・順位は 11/19 時点）

| 日本語名 | 英語名 | レア度 | 全体 Tier・順位 | 効果（原文） | 変更 |
|---|---|---|---|---|---|
| 剣を構えよ | Draw Your Sword | プリズム | S+ #5 | Become melee, modifying your attack range to 200 units. Additionally, gain 30% bonus attack damage, 25% bonus attack speed, 30% bonus health, 25% bonus movement speed, and 20% life steal. These bonuses are increased by 0 to 30. This augment is only available for ranged champions. |  |
| ジュエル ガントレット | Jeweled Gauntlet | プリズム | S #14 | Your abilities can now critically strike for (145% + bonus critical damage ) damage. Additionally, gain 25% (+ 4.5% per 100 AP) critical strike chance. If both Jeweled Gauntlet and Vulnerability are equipped, only rolls the critical strike chance of the augment that has the higher critical damage (or either if equal). |  |
| ピエロ大学 | Clown College | プリズム | S- #32 | Gain Shaco Backstab, Deceive and Hallucinate explosion. Replace a summoner spell with Deceive. Passive - Backstab: Your basic attacks deal 20 to 35 (+ 50% bonus AD) (+ 35% AP) bonus physical damage on-hit when hitting an enemy from behind. Active - Deceive: Become invisible for up to 3 seconds and blink to the target location within 400 units after a 0.125-second delay. Your next basic attack while in stealth deals 100 (+ 150% bonus AD) (+ 55% AP) bonus physical damage, increased to 155 (+ 232.5% bonus AD) (+ 85.25% AP) bonus physical damage if Backstab was applied (45 second cooldown). Passive - Hallucinate Death: Upon your death, release an explosion in a 350 radius of your death location, dealing 25% of target's maximum health true damage to enemies within. Additionally, you deploy a Jack in the Box at the location of your death that instantly fears nearby enemies for 1 second. This box does not attack but lasts for 3 seconds. |  |
| ウルトラ ハイドラ | Ultra Hydra | プリズム | S- #29 | Quest: Ultra Hydra - Immediately: Gain a Tiamat when completing a Hydra Item. Requirement: Possess Ravenous Hydra, Profane Hydra, and Titanic Hydra. Reward: Gain Ultra Hydra. |  |
| 初志貫徹 | Back To Basics | プリズム | S #16 | Your champion abilities deal 35% increased damage and you gain 70 ability haste and 35% increased healing and shielding from all sources, but your ultimate ability is permanently sealed. |  |
| インフィニティ エッジ アップグレード | Upgrade Infinity Edge | ゴールド | S- #40 | Upgrades Infinity Edge, empowering it to gain Sword of the Divine Excoriate. Additionally, gain 500 gold and 25% critical strike chance. Excoriate: Gain a random amount of bonus critical strike damage that scales up to 50% of your critical strike chance, with the value of this amount changing every 0.25 seconds. |  |
| ソウルサイフォン | Soul Siphon | ゴールド | S- #28 | Your critical strikes heal you for 12% of damage dealt. Additionally, gain 25% critical strike chance. |  |
| まだ、ここにいる | Still Here | ゴールド | S+ #6 | Gain Attack Speed and Lifesteal based on your missing Health. Gain Attack Speed and Lifesteal based on your missing Health. Do not deliberately stay at low Health; burst damage can still kill you. |  |
| 変質: プリズム | Transmute: Prismatic | ゴールド | S+ #3 | Gain one random Prismatic augment, excluding the other two offerings in your current assortment. |  |
| ゴアドリンク | Goredrink | シルバー | S- #34 | Gain 15% omnivamp. |  |
| タンクこそ至高 | Tank It Or Leave It | シルバー | A+ #45 | Gain Critical Defend Chance equal to 100% critical strike chance, up to 50%. Additionally, gain 25% critical strike chance. Critical Defend Chance: Grants you a chance to reduce an instance of damage taken by 20%. |  |
| 脱出プラン | Escape Plan | シルバー | S #20 | Upon dropping below 35% of your maximum health, gain a shield for 65% of your maximum health, 150% bonus movement speed, and reduced size (75 second cooldown). These effects all decay over 5.5 seconds. |  |

**同じ節の「wiki で補った数値」から写したもの**

| オーグメント | wiki の値 | arammayhem の説明文との違い |
|---|---|---|
| まだ、ここにいる | 減った体力に応じて、攻撃速度 0〜200%、ライフスティール 0〜35% | 説明文は数値なし |
| 脱出プラン | V26.05 から、死亡してもクールダウンが戻らない | 説明文に記載なし |

### arammayhem: コンボ欄
- 0件

### メイヘムの調整（wiki。第34波の保存（12/2 13:12）を使い回した）
- 出典: [ARAM: Mayhem](https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem) の「List of mode overrides」と、Module:ChampionData の aram の値（`mayhem_overrides.py`）。
- メイヘムの調整＝ARAM の調整に、メイヘムの上乗せを重ねたもの。メイヘムの表の「changed to X from Y」の Y は ARAM の値（X がメイヘムでの値）。

| チャンプ | ARAM の調整（Module の aram） | メイヘムの表（原文） | wiki の Last changed（Module） |
|---|---|---|---|
| グレイブス（Graves） | なし | 表に無し（ARAM の調整のまま） | V26.17 |
- wiki のページの編集者の注記（原文）: 「In the table below, assume the fork date of the in-game table to be 25.17, per the latest observations」。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとみられ、今の ARAM の値と同じとは限りません（第30波と同じ）。
- 同じページの「Health relic」の行（原文の要約）: 範囲の回復は、減った体力の22%（通常は16%）。マナの回復も、減ったマナの22%（通常は16%）（第30波と同じ）。

### wiki: ARAM の調整の元のデータ（Module:MapChanges/data/aram。第34波の保存）
- Graves の行は見つからず（このモジュールに、このチャンプのスキルごとの ARAM の調整の行が無い）。

### Data Dragon 16.23.1: スキル説明とヒント（第24波の DD のまとめ）

#### グレイブス（Graves・id Graves・key 104）

- 称号: 無法者 / タグ: Marksman / 難易度: 3 / リソース: マナ
- P ニュー・デスティニー（New Destiny）: ショットガンには独特の特性がある。弾を撃ち尽くしたらリロードが必要となる。通常攻撃は弾丸を4発発射する。弾丸はユニットを貫通しない。チャンピオン以外のユニットは、複数の弾丸が命中するとノックバックする。
- Q エンドライン（End of the Line）: CD 13/11.25/9.5/7.75/6 / 射程 925 / コスト 80 / 爆薬の詰まった弾を発射する。弾は発射してから1秒後、あるいは地形に当たると爆発する。
- W スモークスクリーン（Smoke Screen）: CD 26/24/22/20/18 / 射程 950 / コスト 70/75/80/85/90 / 指定地点に発煙弾を発射し、煙幕を発生させて範囲内の敵の視界を低下させる。着弾時の爆発に巻き込まれた敵は魔法ダメージを受け、一時的に移動速度が低下する。
- E クイックドロー（Quickdraw）: CD 16/15/14/13/12 / 射程 425 / コスト 40 / グレイブスが前方にダッシュして物理防御と魔法防御が数秒間増加する。敵チャンピオンに向かってダッシュすると、代わりに「確固たる信念」を2スタック獲得する。敵ユニットに通常攻撃を行うと、このスキルのクールダウンが短縮され、防御力増加時間が更新される。
- R コラテラルダメージ（Collateral Damage）: CD 100/80/60 / 射程 1000 / コスト 100 / 強力な炸裂弾を発射して、最初に命中した敵チャンピオンに大ダメージを与える。弾は敵チャンピオンに命中するか、最大射程に達すると炸裂し、扇状の範囲内にいる敵にダメージを与える。
- allytips（味方向け）:
  - 「スモークスクリーン」は敵から逃げる時だけでなく、キルのお膳立てにも利用できる。
  - 「クイックドロー」で対象との距離を詰めてから至近距離で「散弾」をぶっ放せば、大ダメージを与えられる。
- enemytips（敵向け）:
  - グレイブスの攻撃は物理ダメージ中心のため、物理防御を強化するのが効果的。
  - 「スモークスクリーン」による視界低下は、効果範囲を出た瞬間に解消される。

### Data Dragon 16.23.1: アイテムの説明（グレイブスの表と、あなたの最終ビルド、ほかのプレイヤーの最終ビルドに出たもの。SR の行）
- 出典: 第24波の DD のまとめ（`_items.md`。HTML を除いた説明）。値が空になっている所は、DD の説明文に数値が入っていないものです。

- **ヒュブリス**（Hubris・6697・2800G）: 攻撃力55 脅威18 スキルヘイスト10 エミネンス 直前の3秒以内にダメージを与えていたチャンピオンが倒されると、90秒間攻撃力が0 + キルしたチャンピオンごとに0増加する。
- **コレクター**（The Collector・6676・3000G）: 攻撃力50 脅威10 クリティカル率25% 死 体力が5%未満のチャンピオンにとどめを刺す。 税金 チャンピオンをキルした際、25の追加ゴールドを獲得する。
- **インフィニティ エッジ**（Infinity Edge・3031・3500G）: 攻撃力75 クリティカル率25% クリティカルダメージ30%
- **ドミニク リガード**（Lord Dominik's Regards・3036・3300G）: 攻撃力35 物理防御貫通35% クリティカル率25% ジャイアント スレイヤー 対象チャンピオンの増加体力に応じて、最大15%の追加ダメージを与える。このダメージは増加体力が1500のときに最大になる。
- **ブラッドサースター**（Bloodthirster・3072・3400G）: 攻撃力80 ライフ スティール15% イコルシールド ライフスティールで得た余剰の体力がシールドに変換される。
- **マーキュリー ブーツ**（Mercury's Treads・3111・1250G）: 魔法防御20 移動速度45 行動妨害耐性30%
- **バーサーカー ブーツ**（Berserker's Greaves・3006・1100G）: 攻撃速度30% 移動速度45
- **スイフトネス ブーツ**（Boots of Swiftness・3009・1000G）: 移動速度55 俊足 スロウ効果が25%低下する。
- **ロング ソード**（Long Sword・1036・350G）: 攻撃力10
- **コールフィールド ウォーハンマー**（Caulfield's Warhammer・3133・1050G）: 攻撃力20 スキルヘイスト10
- **ピッケル**（Pickaxe・1037・875G）: 攻撃力25
- **ガーディアン ブレード**（Guardian's Blade・3177・950G）: 攻撃力30 体力150 スキルヘイスト15
- **セレイテッド ダーク**（Serrated Dirk・3134・1000G）: 攻撃力20 脅威10
- **赤月の刃**（Eclipse・6692・2900G）: 攻撃力60 スキルヘイスト15 沈まぬ月 2秒以内に2つの異なる通常攻撃またはスキルをチャンピオンに命中させると2秒間、シールドを獲得する。
- **ヌーンクィヴァー**（Noonquiver・6670・1300G）: 攻撃力15 クリティカル率20%
- **ラスト ウィスパー**（Last Whisper・3035・1450G）: 攻撃力20 物理防御貫通18%
- **ヴァンパイア セプター**（Vampiric Scepter・1053・900G）: 攻撃力15 ライフ スティール7%
- **エッセンス リーバー**（Essence Reaver・3508・3050G）: 攻撃力50 スキルヘイスト20 クリティカル率25% 追撃 スキル使用後、次の通常攻撃で追加物理ダメージを与え、マナ 通常攻撃時効果を回復する。

**材料（Data Dragon 16.23.1 の item.json の `from`。コアに出た完成品）**

- ヒュブリス（2,800G） ＝ セレイテッド ダーク ＋ コールフィールド ウォーハンマー
- コレクター（3,000G） ＝ ピッケル ＋ セレイテッド ダーク ＋ アジリティ クローク
- インフィニティ エッジ（3,500G） ＝ B. F. ソード ＋ ピッケル ＋ アジリティ クローク
- ドミニク リガード（3,300G） ＝ ラスト ウィスパー ＋ ヌーンクィヴァー

### wiki: グレイブス（エージェントの読み取り。`research\graves_wiki.md` をそのまま入れた）
#### wiki: グレイブスのスキル（情報欄の「Last changed」は V26.17）
- **パッシブ**（New Destiny／ニュー・デスティニー）:
  - 欄の値: 対象への射程（TARGET RANGE）は 425 です。通常攻撃の射程 425 と同じです（2か所）。
  - 弾の届く距離（RANGE）: 625（中心から）• 565（端から）です。HTML のツールチップは「Pellet reach」「Pellet collision reach, effective to-edge reach」です。弾は、通常攻撃の射程より遠くまで飛びます。
  - 弾の幅: 40（ツールチップ「Individual pellets missile width」）。
  - 広がりの角度: 24°（通常）• 30°（クリティカル）（ツールチップ「Basic attack spread」）。
  - 弾の速さ: 3800（弾）• 3000（見えない弾。一部の効果と、ワード・植物への攻撃に使う）• 3400（クリティカルのときの見えない弾）。意味は HTML のツールチップです。3800 は基本ステータスの「Missile speed」と同じです（2か所）。
  - 弾倉: 通常攻撃は弾を最大 2 発まで使い、撃ち切るとリロードします（「consume up to 2 shells before needing to reload」）。2か所（パッシブの要約と「Double Barrel」の文）。
  - リロードの時間: 撃ち切ったときは、2.08 秒で 2 発を込めます。1 発だけなら 1.3 秒です。1 発を残したまま 2.08 秒撃たないと、リロードを始めます（注の文。1か所だけ）。
  - リロードを縮めるもの: レベルと増加攻撃速度です。E で弾を込めるか、残った 1 発を撃つと、リロードは取り消されます。
  - リロード中の攻撃: 撃ち切った後のリロード中は、通常攻撃を出せません（「unable to declare basic attacks during the reload time if he has expended all shells」）。
  - 攻撃速度の境目: 増加攻撃速度が 150%〜200% のあいだは、リロードが逆に遅くなります（「Values of bonus attack speed between 150% and 200% have a negative effect on Graves' reload speed.」）。
  - 境目の数え方: レベルの成長で得た攻撃速度は、境目に数えません。例として、レベル 20 では成長分が 58.995% なので、境目は 208.995% と 258.995% です。
  - 最短のリロード: 速さ 0.651〜0.891（レベルで変わる）、時間にして 1.54〜1.12 秒です。150% の境目のときに最短です。正確な式は、wiki でも分かっていません（「Precise formula is unknown」）。
  - ステータス欄の表示: ゲーム内の「攻撃速度」の表示は、実は 2 発のリロードの速さ（1 秒あたりの回数）です。
  - ダメージ（4 発）: 最初の弾は、70%〜100.01%（レベルで変わる）AD の物理ダメージです。
  - 追加の弾: 同じ対象に当たる 2 発目からは、1 発ごとに「23.31%〜33.3%（レベルで変わる）AD の追加物理ダメージ」「ダメージの約 3 分の 1」です（wiki の表示の切り替え）。
  - 1 体に全部当たったとき: 139.93%〜199.92%（レベルで変わる）AD です。2か所（本文と V6.8 の「70-100% AD」「23-33% AD」）。70 + 3 × 23.31 ＝ 139.93 で、本文の中でも合います。
  - 建物へのダメージ: 弾は 25% 減です（本文と V5.22 の2か所）。建物にも、複数の弾が当たります。
  - クリティカル: 弾が 6 発になり、広がりが 25% 広くなります（24° → 30°。欄と本文の2か所。6 発は V6.8 とも合う）。
  - クリティカルの 1 発ごとの増加: 「(50% + Infinity Edge 15%) increased damage」「increased damage equal to 50% bonus critical damage」（表示の切り替え。Infinity Edge ＝ インフィニティ エッジ。原文ではアイコン）。
  - クリティカルで全部当たったとき: 「199.976% (+ Infinity Edge 19.998%) total damage」「279.84% – 399.79% (based on level) (+ Infinity Edge 27.98% – 39.98% (based on level)) AD total physical damage」（表示の切り替え）。2か所（本文と V26.01 January 9th Hotfix の「50%」「199.976%」）。
  - 当たり方: 弾は 1 発ずつ、通り道で最初に当たった敵ユニットで止まります。1 回の攻撃で、複数の敵に当たることがあります。
  - ライフスティール: 弾はすべて、ライフスティールが効きます（「Pellets apply life steal.」）。
  - 通常攻撃時効果（on-hit）: 敵ごとに、最初の弾だけが付けます。シーンなどの Spellblade は、最初に弾が当たった（一番近い）敵に付きます。
  - ノックバック: チャンピオン以外のユニットは、2 発以上当たるとノックバックします。地形は越えません。
  - 攻撃のリセット: E 以外の通常攻撃リセットは、グレイブスの攻撃タイマーに効きません。
  - 攻撃の溜め: とても短く、いつも 1 ゲームティックです。
  - 防がれ方: 弾は、回避（dodge）とブロック（block）で防がれます。投射物として防がれます（「Projectile: Blocked」）。スペルシールドには防がれません（「Spell shield: Not Blocked」）。
  - 盲目のとき: 弾は外れず、狙った対象から外れた方向へ、ランダムに飛びます（「in a random direction that is always away from the primary target」）。その方向にいる敵には当たります。
  - アイテムとの関係（wiki の注）: ラピッド ファイアキャノンで射程が 35% 伸びると（573.75）、弾の届く距離は 843.75 / 783.75、広がりは 17.7° / 22.2° になります。
  - アイテムとの関係（続き）: ブラック クリーバーは弾ごとに付き、1 回の攻撃で最大 4 スタック（クリティカルで上限の 5）です。ランデュイン オーメンは、弾ごとのクリティカルダメージを下げます。ワーデン メイルは、最初の弾のダメージを下げます。ルナーン ハリケーンの矢は、弾が当たった敵にも飛びます。
  - 追尾する弾になるとき: ワード・植物への攻撃と、Energized（ラピッド ファイアキャノンなど）で強化された攻撃は、散弾ではなく追尾する 1 発の弾になります。
- **Q**（End of the Line／エンドライン）:
  - 欄の値: コスト 80 マナ（欄と V11.17 の2か所）。CD 13 / 11.25 / 9.5 / 7.75 / 6 秒（欄と V14.17 の2か所）。詠唱 0.25 秒（1か所だけ）。
  - 射程: 800（弾の射程）• 900（爆発を含む、前への届く距離）。意味は HTML のツールチップ（「Initial shell missile range」「Total forward range including explosion」）です。1か所だけ。
  - 幅: 80（弾）• 500（爆発の長方形の幅）• 200（火薬の跡を戻る波の幅）。意味は HTML のツールチップです。1か所だけ。
  - 弾の速さ: 欄に無く、見つからず。
  - 行き（1 段目）: 撃った方向へ弾を飛ばし、通り道の敵すべてに 50 / 75 / 100 / 125 / 150（+ 増加攻撃力の 55%）の物理ダメージです。弾は火薬の跡を残します。2か所（本文と、V25.20 の基本値・V26.17 の係数）。
  - 爆発の時間: 2 秒後、または地形に当たってから 0.231 秒後に爆発します。2 秒は、本文と V5.22 の2か所です。
  - 0.231 秒の中身: HTML のツールチップは「0.2 seconds, but rounded up to the next game tick.」です。
  - 爆発（2 段目）: 弾の位置の横に広い範囲と、火薬の跡を逆向き（撃った位置の方へ）に戻る波に、80 / 125 / 170 / 215 / 260（+ 増加攻撃力の 45 / 60 / 75 / 90 / 105%）の物理ダメージです。2か所（本文と、V25.20 の基本値・V26.17 の係数）。
  - 合計: 130 / 200 / 270 / 340 / 410（+ 増加攻撃力の 100 / 115 / 130 / 145 / 160%）です。本文の値で、行きと爆発の和と合います。
  - 当たる回数: 敵は、1 回の通過で 1 回だけ当たります（「Enemies can only be hit once per pass.」）。
  - スペルシールド: 防ぐのは、ダメージ 1 回分だけです。
  - ヤスオの Wind Wall: 弾ごと消します。地面の跡も含めて、すべての効果が消えます。
  - ブラウムの Unbreakable: 地形あつかいです。弾が当たると、爆発の手順に入ります。
  - 詠唱: 詠唱の終わりの位置から撃ちます。
- **W**（Smoke Screen／スモークスクリーン）:
  - 欄の値: コスト 70 / 75 / 80 / 85 / 90 マナ（wiki では1か所だけ。DD も同じ）。CD 26 / 24 / 22 / 20 / 18 秒（欄と V5.22 の2か所）。
  - 詠唱: 欄は 0.25 秒です。V8.6 の「Wind-up duration reduced to 0.15 seconds from 0.25.」と食い違います。その後の変更の記録はありません。
  - 射程: 950 です（wiki では1か所だけ。DD も 950）。射程の外を指定すると、歩いて近づいてから撃ちます。
  - 着弾の範囲: 半径 200 です（HTML のツールチップ「Canister landing damage radius」。1か所だけ）。
  - 弾の速さ: 1500 です（ツールチップ「Starts traveling at the start of the cast time」。1か所だけ）。
  - 着弾のダメージ: 範囲の敵に 60 / 110 / 160 / 210 / 260（+ 魔力の 60%）の魔法ダメージです（1か所だけ）。
  - スロウ: 着弾のとき、50% を 0.5 秒です（本文と V8.1 の2か所）。煙の中にいる間ずっと遅くなるわけではありません（V5.22「Removed: Persistent slow. Now only slows on impact.」）。
  - 煙: 4 秒残ります（本文と V1.0.0.140b の2か所）。
  - 視界を狭める効果: 煙の中の敵に、0.25 秒ごとに Nearsight（外が見えない状態）を付けます。視界の半径は、煙の中心から 250 になります。250 は、HTML のツールチップで「Estimated」（推定）です。
  - ターゲット不可の敵: Nearsight が付きます。
  - スペルシールド: 着弾のダメージとスロウは防ぎます。残る煙は防ぎません。
  - クレンズと、行動妨害を受けない状態: その敵自身の視界の縮みは消えません（原文「Crowd control immunity and cleanses have no effect on the user's sight radius reduction despite the nearsight being resisted / removed. Loss of allied vision will still be affected.」）。HTML では、この注に「(unexpected)」（想定と違う挙動）の印があります。
  - 付け直し: Nearsight を防ぐか消すと、煙の中にいる間は付け直されません。出てから入り直すと、また付きます。
  - ミニオンなど: Nearsight は付きます。ただし、通常攻撃などは止まりません。
  - 詠唱: 詠唱の終わりの位置から撃ちます。
- **E**（Quickdraw／クイックドロー）:
  - 欄の値: コスト 40 マナ（欄と V4.5 の2か所）。CD 16 / 15 / 14 / 13 / 12 秒（欄と V9.24b の2か所）。詠唱なし。
  - ダッシュの距離: 275〜375 です（欄「TARGET RANGE: 275 - 375」。HTML のツールチップ「Minimum and maximum dash distance」。1か所だけ）。射程の外を指定すると、最大の距離までダッシュします。
  - 効果: 指定した位置へダッシュし、弾を 1 発込めます。
  - 確固たる信念（True Grit）: E 1 回で 1 スタック得ます。効果時間は 4 秒、最大 8 スタックです（本文と V5.22・V6.21 の2か所）。
  - 2 スタック: 敵チャンピオンの方へダッシュすると、2 スタック得ます（本文と V6.21 の2か所）。
  - 2 スタックの条件: ダッシュ中のどこかで、見えていてターゲットにできる敵チャンピオンが、前方 1300 以内にいることです。判定は前方 180° なので、敵と平行にダッシュしても 2 スタックです。分身にも反応します。
  - CD の短縮: 弾が敵に 1 発当たるごとに、今の CD が 0.5 秒縮みます（本文と V5.22 の2か所）。
  - 確固たる信念（1 スタックごと）: 増加物理防御 7 / 10 / 13 / 16 / 19 です。増加魔法防御はその 50% で、3.5 / 5 / 6.5 / 8 / 9.5 です（本文と V26.04 の2か所）。
  - 確固たる信念（最大）: 物理防御 56 / 80 / 104 / 128 / 152、魔法防御 28 / 40 / 52 / 64 / 76 です。1 スタックの 8 倍と合います。
  - 時間の更新: E を続けて使うか、ミニオン以外の敵にダメージを与えると更新されます（「Subsequent casts of Quickdraw and damage versus non-minions will refresh the duration of True Grit.」）。
  - 時間の更新（続き）: V7.2 の修正の文も「basic attacks and spells against non-minions」です。スキルのダメージでも更新されます。要約の文だけは「Attacks versus non-minion enemies will refresh the duration.」です。
  - 攻撃のリセット: 通常攻撃のタイマーをリセットします。
  - リロード中のダッシュ: ダッシュ中に、ほかのスキルを使えます。HTML では、この注に「(bug)」（意図しない挙動）の印があります。
  - 使えないとき: 拘束（Grounded）中は使えません。ノックダウンで、ダッシュが止まります。
  - アイテム: 変幻自在のジャック＝ショーの倍率は、確固たる信念の分に足し算で効きます（ふつうは掛け算）。
- **R**（Collateral Damage／コラテラルダメージ）:
  - 欄の値: コスト 100 マナ（wiki では1か所だけ。DD も同じ）。CD 100 / 80 / 60 秒（欄と V13.7 の2か所）。詠唱 0.25 秒（1か所だけ）。
  - 射程: 1100（弾の射程。ツールチップ「Shell missile range」）• 1690（円錐を含む最大の届く距離。ツールチップ「Maximum range including collateral cone, estimated」）。1690 は wiki でも推定です。どちらも1か所だけ。
  - 円錐: 大きさ 740（ツールチップ「Collateral end cone width, estimated」）、角度 60°（ツールチップ「Collateral cone angle, estimated」）。どちらも wiki でも推定で、1か所だけです。
  - 弾: 幅 200（ツールチップ「Shell missile width」）、速さ 2100（ツールチップ「Shell missile speed. The explosion is instantaneous」）。1か所だけ。
  - 反動: 撃つと、反対方向へ 400 下がります（ダッシュ）。本文と V5.22 の2か所。
  - 直撃: 通り道の敵に、275 / 425 / 575（+ 増加攻撃力の 150%）の物理ダメージです。2か所（本文と、V12.17 の基本値・V4.5 の 150%）。
  - 爆発: 敵チャンピオンに当たるか、最大射程に届くと、円錐の範囲で爆発します。ほかの敵に、200 / 320 / 440（+ 増加攻撃力の 120%）の物理ダメージです。基本値は本文と V4.15 の2か所、120% は1か所だけです。
  - 当たり方: チャンピオン以外は通り抜けて、ダメージを与えます（「including to non-champions struck before exploding」）。チャンピオンに当たると、止まって爆発します。
  - スペルシールド: 守られたチャンピオンに当たっても、そこで爆発します。
  - 円錐の位置: 弾がチャンピオンに当たった位置（または最大射程）が基準です。ダメージの範囲は、いつも基準から 150 後ろから始まります（「The cone damage is always located 150 units behind, based off its direction」）。
  - 行動妨害と反動: 拘束（Grounded）やスネア（Root）中でも撃てますが、下がりません（本文と V14.7 の2か所）。打ち上げ（Airborne）中も下がりません。ノックダウンで止まります。
  - 詠唱: 詠唱の終わりの位置から撃ちます。
- **基本ステータス**: 体力 625（成長 +106）、マナ 325（+40）、体力回復 8（+0.7）、マナ回復 8（+0.7）、物理防御 33（+4.6）、攻撃力 66（+4）、魔法防御 33（+1.1）、クリティカルダメージ 200%、移動速度 340、通常攻撃の射程 425、攻撃速度 0.475（係数 0.49、成長 +3%）、攻撃の溜め 0.5%（mod. 0.1）、弾の速さ 3800、当たり判定の半径 65。
  - 分類: クラスは Specialist（旧分類は Marksman）です。遠隔で、リソースはマナ、適応型は物理です。
  - 変更履歴との照合（2か所）: 体力 625・+106（V12.10）、物理防御 33（V7.22）・+4.6（V12.10）、魔法防御 33・+1.1（V26.16）、攻撃力 66（V26.07）・+4（V11.11）、移動速度 340（V5.22 の修正）、射程 425（V5.22）、マナ 325・マナ回復 8（V9.19）、体力回復 8（V7.20）、攻撃速度の成長 3%（V14.8 の修正）は合います。
  - 1か所だけ: マナの成長 +40、体力回復とマナ回復の成長 +0.7、攻撃速度の係数 0.49。
  - 食い違い: 攻撃速度 0.475 は、変更履歴の最後の値（V5.22「Base attack speed reduced to 0.481 from 0.625」）と違います。0.475 への変更は、記録に見つかりません。
  - モード別の特別なステータス（HTML のタブ名で確認）: ARAM は、与えるダメージ +0%・受けるダメージ +0% です。Swiftplay と Arena のタブは空です。
  - ほかのモード（使わない）: Nexus Blitz +0% / +0%、One For All −2% / +5%、Ultra Rapid Fire +0% / +0%、Ultimate Spellbook −5% / +0%。
- **値段**: 2400 BE / 880 RP（HTML のアイコンで BE と RP を確認）
- **変更履歴**:
  - V26.19〜V26.23: 読めた範囲に変更なし。変更履歴のページの「Current version」は V26.17 です。情報欄と、`digest\mayhem_overrides.md` の Module の Last changed も V26.17 です。
  - それより前の大きな変更 1（V26.17・Q の係数が下がった）: 「Initial AD ratio reduced to 55% bonus AD from 65%.」「Explosion AD ratio reduced to 45 / 60 / 75 / 90 / 105% bonus AD from 55 / 70 / 85 / 100 / 115% bonus AD.」
  - 大きな変更 2（V25.21・V26.04・E が魔法防御もくれる）: V25.21「True Grit stacks now also grant bonus magic resistance equal to 50% of the bonus armor gained.」。V26.04 で、物理防御が 4 / 7 / 10 / 13 / 16 → 7 / 10 / 13 / 16 / 19、魔法防御が 2 / 3.5 / 5 / 6.5 / 8 → 3.5 / 5 / 6.5 / 8 / 9.5 に上がりました。
  - 大きな変更 3（V26.01 January 9th Hotfix・P のクリティカル）: 「Bonus critical damage ratio per pellet increased to 50% from 35%.」「Base critical damage at 6 pellets increased to 199.976% from 179.979%.」
  - ステータス: V26.16 で魔法防御 30 → 33（成長 1.3 → 1.1）、V26.07 で攻撃力 68 → 66 です。
- **照合で食い違った値**（まとめ。どちらかに決めず、両方を書く）:
  - W の詠唱: 欄 0.25 秒 / V8.6「reduced to 0.15 seconds from 0.25」。
  - Q の地形での爆発: 本文 0.231 秒（ツールチップ「0.2 seconds, but rounded up to the next game tick.」）/ V6.3「0.25 second delay」。
  - 基本攻撃速度: 欄 0.475 / V5.22「0.481」。
  - 1 発を残したときのリロード開始: 注 2.08 秒 / V5.22「sits on one Shell for 4 seconds」。
  - E の時間の更新の書き方: 要約「Attacks versus non-minion enemies」/ 詳細「Subsequent casts of Quickdraw and damage versus non-minions」。
  - P のラピッド ファイアキャノンの注: 「increased by 35% to 843.75 / 783.75」。625 × 1.35 ＝ 843.75 は合います。565 × 1.35 ＝ 762.75 なので、783.75 にはなりません（783.75 は 843.75 − 60）。
  - P のクリティカルの広がり: 欄 30°（本文の「25% wider」＝ 24° × 1.25 と合う）/ V6.8「spread angle reduced to 15° from 18°」。その後の変更の記録はありません。

#### wiki: モード別の違い（Map-Specific Differences）
| スキル | 違い（原文） |
|---|---|
| パッシブ | ARAM differences: 記載なし / Swiftplay differences: 記載なし |
| Q | ARAM differences: 記載なし / Swiftplay differences: 記載なし |
| W | ARAM differences: 記載なし / Swiftplay differences: 記載なし |
| E | ARAM differences: 記載なし / Swiftplay differences: 記載なし |
| R | ARAM differences: 記載なし / Swiftplay differences: 記載なし |

- ページの確認: どのスキルにも「Map-Specific Differences」の節がありません。HTML でも「Map-Specific」「differences」は 0 件です。「ARAM」「Swiftplay」の語は、基本ステータスの「Special statistics」のタブ名（`dl\wiki\Graves.html` の 143・146 行）だけです。
- ARAM のタブ（Special statistics）: 「Damage Dealt +0%」「Damage Received +0%」。Swiftplay のタブは空です。
- メイヘムの調整（`digest\mayhem_overrides.md`。wiki の ARAM: Mayhem のページと Module:ChampionData から）: グレイブスは、ARAM の調整が「なし」です。メイヘムの表にもありません（ARAM の調整のまま）。チャンプのページの ARAM のタブ（+0% / +0%）と合います。
- One for All・Arena などほかのモード: 使わない（省略）。
- **ARAM: Mayhem** の記載: 読めた範囲に無し（チャンプのページ・変更履歴・Strategy の HTML とテキストの 6 つのファイルで、「Mayhem」は大文字・小文字とも 0 件）。
- **読めた範囲**:
  - `wikitext\Graves.txt`: 1〜2423 行（全部。最後は「Retrieved from "https://wiki.leagueoflegends.com/en-us/Graves?oldid=3892615"」）。
  - `wikitext\Graves_Patch_history.txt`: 1〜1140 行（全部。oldid=4057444）。
  - `wikitext\Graves_Strategy.txt`: 1〜247 行（全部。oldid=3841184）。
  - `dl\wiki\Graves.html`（Grep と抜き出し）: 「Special statistics」のタブ（143〜162 行）、値段のアイコン、スキルの欄のツールチップ、「(unexpected)」「(bug)」の印、最終編集「This page was last edited on 2 May 2025, at 11:24.」（情報欄の Last changed は V26.17）。
  - `dl\wiki\Graves_Patch_history.html`: 最終編集「27 August 2026, at 09:05」。`dl\wiki\Graves_Strategy.html`: 最終編集「16 December 2024, at 01:03」と、廃止の文。
  - `digest\dd\Graves.md`: 1〜14 行（全部）。`digest\mayhem_overrides.md`: 1〜25 行（全部）。
  - 名前の確認: `digest\names_en_ja.tsv` と、リポジトリの `claude_works\data\static\ddragon\16.23.1\`（en_US・ja_JP の item.json。読むだけ）。

#### wiki: Strategy（最終編集 2024年12月16日 01:03。アーカイブ）
- アーカイブです。冒頭に「the League of Legends Wiki has decided to retire strategy pages」「This page continues to exist for archive purposes.」とあります。HTML の最終編集は「This page was last edited on 16 December 2024, at 01:03.」です。
- 要約（数値は使わない。下の照合で「合う」の文だけから。［文○］は照合の番号）:
  - 集団戦では、R をできるだけ多くの敵に当てます［文30］。
  - R は、とどめに向いています［文20］。Q と R を素早く続けると、大きなバーストになります［文28］。
  - Q は、壁に当てるとすぐに爆発します。行きと爆発のダメージが、続けて入ります［文8・27］。
  - Q を置いてから R を撃ち、Q の戻りの爆発を当てる流れは、飛び込んでくる暗殺者や柔らかい敵に効きます［文22］。
  - Q は、ミニオンの列をまとめて削れます［文9］。
  - W は、逃げるときにも、キルを取りにいくときにも使えます［文1］。W は、敵の視界を奪う道具です［文12］。狭い通路をふさぐのにも使えます［文15］。
  - E で近づいて、至近距離で通常攻撃を撃つと、大きなダメージが出ます［文2］。
  - E は、通常攻撃の硬直を消して、攻撃のタイマーをリセットします。そのため、続けて素早く撃てます［文31・32］。E は使い道の多いスキルです［文16］。
  - 通常攻撃は、近いほど 1 体へのダメージが大きくなります。離れると弾が広がり、複数の敵に当たります［文23］。塔は、すぐ近くで撃つと一番削れます［文24］。
  - 打ち合いは、弾の数を目安にします。撃ち切ったら、リロードの間は下がります［文25・26］。
  - 相手にするとき（メイヘムでも同じです）:
    - ダメージはほとんど物理なので、物理防御が効きます［文4］。
    - 煙の範囲から出れば、視界の効果は消えます［文5］。
    - 散弾は、手前のユニット（チャンピオン・ミニオン・モンスター）や建物に当たって止まります。小競り合いで役に立ちます［文6・7］。
    - E で逃げられる前に、捕まえます［文49］。E と R を使った後は、逃げる手段がありません。行動妨害とバーストに弱くなります［文57］。
    - E の確固たる信念で、見た目より硬いです。思ったよりダメージが通りません［文58・59］。
    - 弾を撃ち切ってリロード中は、通常攻撃ができません。ただし、E で弾をすぐ込められます［文60・61］。
    - 壁の近くで戦わないことです。壁に当たった Q は、2 段目がすぐ来ます［文62・63］。
    - 至近距離の散弾は、とても痛いです［文64］。
- Recommended Items の表（数に入れない。勧めには使わない）: ハウリング・アビスの欄は、ガーディアン ハンマー・ブーツ（Boots of Speed）・体力ポーション／デス ダンス・バーサーカー ブーツ・ファントム ダンサー／インフィニティ エッジ・マルモティウスの胃袋・ドミニク リガード／マーキュリアル シミター・ナイト エッジ／Oracle's Extract・体力ポーション・ラース エリクサーです。Oracle's Extract だけ、DD 16.23.1 に名前がありません（日本語名見つからず）。ほかは DD 16.23.1 に名前があります。サモナーズリフトと Twisted Treeline の欄は使いません。
- **Strategy の文の照合**（合う／合わない（理由）／確かめられない。最後に3つの数）
  - 数え方: Tips・Tricks（Ability Usage・Item Usage）・Countering の文を、1 文ずつ数えました。冒頭の廃止の知らせと、Recommended Items の表は数えません。「Rune Usage」は見出しだけで、文がありません。
  - 判定のしかた: 1 文の中に今のスキルと合わない部分があれば「合わない」です。主な主張がページで確かめられないもの（ミニオンや他のチャンピオンとの比べ合い、壁の厚さ、ジャングル、レーン、チャンピオン選び、アイテムの性能）は「確かめられない」です。アイテムの文は、DD 16.23.1 に名前があるかだけを見ました。サモナーズリフトだけの文も3つのどれかに入れ、要約には入れません。
  - Tips（Playing As Graves）:
    1. 「Smoke Screen can be used both to escape and to set up a kill.」→ 合う（W は着弾でダメージとスロウ。煙の中の敵は外が見えない）
    2. 「Using Quickdraw to get into range and delivering a point blank Buckshot can do lots of damage.」→ 合う（E のダッシュ。至近距離ほど同じ敵に当たる弾が増える。「Buckshot」は旧名で、アイコンは New Destiny）
    3. 「Building Phantom Dancer + Death's Dance will make you deceptively resilient … given True Grit.」→ 確かめられない（アイテムの文。ファントム ダンサー・デス ダンスは DD 16.23.1 に名前がある）
  - Tips（Playing Against Graves）:
    4. 「Graves deals mostly physical damage so Armor is an effective counter.」→ 合う（P・Q・R は物理、W だけ魔法）
    5. 「Leaving the Smoke Screen's area of effect removes the harmful effect immediately.」→ 合う（Nearsight は煙の中の敵に付く。DD の敵向けのヒントも同じ）
    6. 「… they can be intercepted by structures and other units (champions, minions, and monsters).」→ 合う（弾は最初の敵ユニットに当たる。建物にも当たる）
    7. 「This can be very useful when skirmishing.」→ 合う（6 の続き）
  - Tricks（Ability Usage）:
    8. 「Always aim to hit End of the Line against walls …」→ 合う（地形に当たると 0.231 秒で爆発。ふだんは 2 秒）
    9. 「End of the Line is a very strong wave clear tool.」→ 合う（通り道の敵すべてと、爆発の範囲に当たる）
    10. 「Minions cannot dodge the second attack, and a few autoattacks followed by End of the Line will often destroy an entire wave.」→ 確かめられない（ミニオンの体力との比べ合いは、ページに無い）
    11. 「A waveclear combo … using Smoke Screen to finish them off …」→ 確かめられない（10 と同じ理由）
    12. 「Smoke Screen is a powerful denial tool.」→ 合う（煙の中の敵の視界を奪う）
    13. 「Enemies inside can completely not see out and are slowed.」→ 合わない（スロウは着弾のときだけ、0.5 秒。煙の中にいる間ずっと遅くなるのではない。V5.22「Removed: Persistent slow.」）
    14. 「… as they cannot return autoattacks if they are within the smoke.」→ 確かめられない（チャンピオンの通常攻撃が止まるとは書かれていない。ミニオンなどは攻撃できる、とだけある）
    15. 「Use Smoke Screen to deny choke points.」→ 合う（煙は 4 秒残る）
    16. 「Quickdraw has various uses.」→ 合う
    17. 「It can be used to dash over walls … or used as a gapcloser … or can be used to reposition End of the Line to hit a wall.」→ 確かめられない（E で壁を越えられるかは、ページに書かれていない。距離は 275〜375）
    18. 「A useful combo to steal Baron Nashor or Dragon … Quickdraw over the pit wall …」→ 確かめられない（サモナーズリフトの話。壁越えはページに無い）
    19. 「Collateral Damage's knockback will send you backwards over the same wall …」→ 確かめられない（反動の 400 は合う。壁を越えるかはページに無い）
    20. 「Collateral Damage is a powerful tool for finishing off enemies.」→ 合う（直撃 275 / 425 / 575（+ 増加攻撃力の 150%））
    21. 「… if he lands End of the Line and Collateral Damage he will outburst almost any other champion.」→ 確かめられない（ほかのチャンピオンとの比べ合いは、ページに無い）
    22. 「Dropping End of the Line, using Collateral Damage then having the return portion of End of the Line proc …」→ 合う（Q は火薬の跡を逆向きに戻る波で爆発する）
    23. 「Your autoattacks do more single target damage the closer you are …」→ 合う（同じ敵に当たる弾が多いほど増える。離れると広がる）
    24. 「Stand within melee range when attacking towers to deal maximum damage.」→ 合う（建物にも複数の弾が当たる）
    25. 「Use Graves' bullets as a guideline for trading.」→ 合う（弾は 2 発で、撃ち切るとリロード）
    26. 「Try to get one or two auto-attacks in, and then walk backwards as you reload.」→ 合う
    27. 「Use terrain to your advantage to quickly pop End of the Line.」→ 合う
    28. 「Quickly using End of the Line and Collateral Damage … will deal a surprising amount of burst.」→ 合う（Q と R は、どちらも大きな物理ダメージ）
    29. 「Collateral Damage has a small self-knockback which … can be used to get over thin walls to escape.」→ 確かめられない（反動の 400 は合う。壁を越えるかはページに無い）
    30. 「During teamfights, aim to use Collateral Damage to hit as many enemies as possible.」→ 合う（爆発は円錐の範囲）
    31. 「Quickdraw cancels Graves' autoattack lag and resets his autoattack timer.」→ 合う
    32. 「Use this to get 2 shots off extremely quickly.」→ 合う（E で弾を 1 発込める）
    33. 「When jungling, make sure to kite the camps …」→ 確かめられない（ジャングルの話。モンスターの動きはページに無い）
    34. 「You can save a lot of health this way.」→ 確かめられない（33 と同じ理由）
  - Tricks（Item Usage）。アイテムは DD 16.23.1 に名前があるかだけを見ました。勧めには使いません:
    35. 「Graves works best with items that grant a mixture of Attack Damage, Armor Penetration, Cooldown Reduction …」→ 確かめられない（アイテムの文）
    36. 「Youmuu's Ghostblade is recommended …」→ 確かめられない（妖夢の霊剣: 名前がある）
    37. 「In the jungle, Skirmisher's Sabre with the Warrior enchantment … Challenging Smite …」→ 合わない（Skirmisher's Sabre・Warrior・Challenging Smite は、DD 16.23.1 にも名前の対応表にも無い（日本語名見つからず））
    38. 「Death's Dance provides AD, CDR and two useful passives …」→ 確かめられない（デス ダンス: 名前がある）
    39. 「Phantom Dancer gives AS, Crit Chance and MS …」→ 確かめられない（ファントム ダンサー: 名前がある）
    40. 「Maw of Malmortius is a good defensive choice …」→ 確かめられない（マルモティウスの胃袋: 名前がある）
    41. 「Sterak's Gage is an alternative …」→ 確かめられない（ステラックの篭手: 名前がある）
    42. 「… Maw of Malmortius and Sterak's Gage are both classified as the unique passive, Lifeline …」→ 確かめられない（アイテムの仕様は、チャンプのページに無い）
    43. 「Duskblade of Draktharr provides a high amount of damage …」→ 確かめられない（ドラクサー ダスクブレード: 名前はある。id 6691 は inStore が false）
    44. 「As it doesn't give any survivability and has a high cost …」→ 確かめられない（アイテムの文）
    45. 「Berserker's Greaves are the best offensive boots …」→ 確かめられない（バーサーカー ブーツ: 名前がある）
    46. 「Mercury's Treads, Ninja Tabi and Boots of Swiftness should be bought accordingly …」→ 確かめられない（マーキュリー ブーツ・忍者足袋・スイフトネス ブーツ: 名前がある）
    47. 「Bear in mind that these options provide no damage …」→ 確かめられない（アイテムの文）
    48. 「For the most part, the resistances from Quickdraw should suffice for tanky stats.」→ 確かめられない（E が物理防御と魔法防御をくれるのは合う。「足りる」かはページに無い）
  - Countering:
    49. 「Lock Graves down before he can use Quickdraw to escape.」→ 合う（E は拘束（Grounded）中は使えない）
    50. 「Pick a hard engage champion to lock down Graves before a fight begins.」→ 確かめられない（チャンピオン選びの話）
    51. 「If he lives for a long time, he deals a lot of sustained damage.」→ 確かめられない
    52. 「Choose a reliable dueling champion … such as Poppy or Malphite.」→ 確かめられない（ポッピー・マルファイト。チャンピオン選びの話）
    53. 「Graves is a huge lane bully.」→ 確かめられない（サモナーズリフトのレーンの話）
    54. 「Melee bruisers will have a very tough time against him.」→ 確かめられない
    55. 「Do not underestimate his early game damage.」→ 確かめられない
    56. 「He often wins both short and extended trades if he is not stunned.」→ 確かめられない
    57. 「After he uses Quickdraw and Collateral Damage, Graves is very susceptible to crowd control and burst as he has no escapes.」→ 合う（移動するスキルは、E のダッシュと R の反動だけ）
    58. 「Graves is deceptively tanky with Quickdraw's True Grit …」→ 合う（確固たる信念は物理防御と魔法防御。アイテムの部分は勧めに使わない）
    59. 「He might take more damage than you expect.」→ 合う（58 の続き）
    60. 「If he is caught reloading with no shells, he cannot autoattack until he finishes …」→ 合う（「unable to declare basic attacks during the reload time if he has expended all shells」）
    61. 「Beware though for he can instantly reload a shell with Quickdraw.」→ 合う
    62. 「Stay away from walls when fighting him.」→ 合う（63 が理由）
    63. 「Walls heavily reduce the proc time of End of the Line's return damage …」→ 合う（0.231 秒と 2 秒）
    64. 「Graves's shotgun deals an insane amount of damage at close range.」→ 合う
    65. 「… he can deal as much damage as a melee at low levels with just his autoattacks.」→ 確かめられない（近接チャンピオンとの比べ合いは、ページに無い）
    66. 「He is a very strong splitpusher as his shotgun can quickly kill turrets …」→ 確かめられない（サモナーズリフトの話。弾は建物に 25% 減）
  - 使わない文（合わない）:
    - 文13「… are slowed.」: 今のスロウは着弾のときの 0.5 秒だけです。煙の中で遅くなり続けるのは、V5.22 より前の仕様です。
    - 文37「Skirmisher's Sabre … Warrior … Challenging Smite」: 今のアイテムとスペルに、この名前がありません。
  - 3つの数: 合う 31・合わない 2・確かめられない 33（計 66 文）

#### wiki: DD との違い
- Q の射程: DD は「射程 925」です（DD）。wiki は 800（弾の射程）• 900（爆発を含む届く距離）です。
- Q の爆発までの時間: DD は「弾は発射してから1秒後、あるいは地形に当たると爆発する」です（DD）。wiki は「After 2 seconds, or 0.231 seconds upon colliding with terrain」で、V5.22 の文も「After a 2 second delay」です。
- E の射程: DD は「射程 425」です（DD）。wiki は「TARGET RANGE: 275 - 375」（ダッシュの最短と最長。HTML のツールチップ）です。
- E の CD の短縮: DD は「敵ユニットに通常攻撃を行うと、このスキルのクールダウンが短縮され」です（DD）。wiki は「弾が敵に 1 発当たるごとに 0.5 秒」です（DD に数値は無い）。
- E の時間の更新: DD は「敵ユニットに通常攻撃を行うと…防御力増加時間が更新される」です（DD）。wiki は「E を続けて使う／ミニオン以外へのダメージ」で、ミニオンへの攻撃では更新されません。
- R の射程: DD は「射程 1000」です（DD）。wiki は 1100（弾の射程）• 1690（円錐を含む最大。推定）です。
- R の当たり方: DD は「最初に命中した敵チャンピオンに大ダメージを与える」です（DD）。wiki は「deals physical damage to enemies it passes through」で、通り道のミニオンなどにも当たります。
- R の反動: DD の説明には、後ろへ下がる反動がありません。wiki は「recoil 400 units in the opposite direction」です。
- 一致したもの: Q・W・E・R のクールダウンとコスト、W の射程 950、P の弾の数（4 発）とノックバック（チャンピオン以外に複数の弾）、E の 2 スタック（敵チャンピオンの方へダッシュ）、R の爆発の条件（チャンピオンに当たるか最大射程）。

#### 取得できなかった項目（wiki・グレイブス）
- 各スキルの Map-Specific Differences（ARAM・Swiftplay）: ページに節が無く、記載なしです。
- 「Mayhem」の語: 3つのページのどこにもありません。
- Q の弾の速さ: 欄に無く、見つからず。
- E のダッシュの速さと、R の反動の速さ・時間: 見つからず。
- W の Nearsight の 1 回あたりの効果時間: 見つからず（「every 0.25 seconds」で付け直す、とだけある）。
- 確固たる信念が切れるときの切れ方（まとめて消えるか、1 つずつか）: 見つからず。
- リロードの正確な式: wiki にも無い（「Precise formula is unknown」）。
- 正確な値: R の 1690・740・60° と、W の視界の半径 250 は、wiki でも「estimated」（推定）です。
- Strategy の「Rune Usage」: 見出しだけで、本文がありません。
- 日本語名見つからず（名前の対応表と DD 16.23.1 に無い）: Warding Totem・Skirmisher's Sabre・Hunter's Talisman・Oracle's Extract（以上 Strategy の表）、Warrior（エンチャント）・Challenging Smite（文37）。
- 他のチャンピオンのスキル名（ヤスオの Wind Wall、ブラウムの Unbreakable）: 名前の対応表にスキル名が無いので、英語のままです。

### あなたの試合: グレイブス（`user_w35.py`）

- 入力
  - processed（12/2 12:08 の build_dataset。468試合）: SR は 12/02 11:57 開始の試合まで、メイヘムは 12/02 00:47 開始の試合まで。
  - processed に無い LCU の試合: なし（12/2 の fetch_lcu は、LoL クライアントが起動していなかったので回していない）
  - あなたのメイヘム（リメイクを除く）: 124試合。
- 勝率は Wilson の95%区間。10試合未満は（参考）。リメイク・Bot・練習・チュートリアルは勝率から除く。
- LCU の試合は、味方への回復・シールドと死亡時間が0、ポジションと challenges の列が空（CLAUDE.md）。ダメージ比率・被ダメ＋軽減の比率・KP は計算した値（dmg_share・tank_share・kp_calc）。
- **ほかのプレイヤーの節は、集計だけ**です（シートにも集計だけを書く。試合ごとの日時・相手の名前は書かない）。

#### グレイブスを使った試合（全キュー。リメイク等も表に残す）
- 0試合（全キュー）

#### メイヘムの同じ試合の同クラスとの比べ（あなたの試合）
- メイヘムで使った試合なし

#### メイヘムで、あなた以外のグレイブス（あなたを除く両チーム。リメイクを除いた試合。集計だけ）
- （公開するメタメモでは、相手・味方にいたときのあなたのチームの勝敗と、3人未満の体の内訳・範囲・ビルド・オーグメントは載せていない。シートの担当メモ 6章と同じ決まり。数え方は第34波と同じ）
- **人数と平均**: 5人。ダメージ比率の平均 **24.7%**、被ダメ＋軽減の比率の平均 18.6%（第34波と同じ定義）。
- 内訳: 味方 2人・相手 3人。
- ダメージ比率の範囲: 13.9%〜42.8%（中央値 19.3%）。
- そのグレイブスたちの K/D/A の平均: 15.0 / 8.2 / 22.2、デス/10分の平均 5.23。
- 最終ビルドに入っていた人数（5人中。多い順の上位12。消耗品・靴も数えた）: インフィニティ エッジ 4人、コレクター 4人、ブラッドサースター 3人、バーサーカー ブーツ 3人、ヒュブリス 2人、赤月の刃 2人、ドミニク リガード 2人、マーキュリー ブーツ 1人、ヌーンクィヴァー 1人、ラスト ウィスパー 1人、ヴァンパイア セプター 1人、エッセンス リーバー 1人
- うち、心の鋼 0人・ワーモグ アーマー 0人。
- オーグメントを選んでいた人数（5人中。多い順の上位12。勝率は出さない）: ジュエル ブレスレット 3人、スコープ装着 2人、剣を構えよ 2人、縮小エンジン 1人、神秘の鉄拳 1人、タレントに触れないで 1人、巻き起こるインフェルノ 1人、素早さの追求 1人、狂信的 1人、ジュエル ガントレット 1人、浸食 1人、ブーム＆ベース 1人

#### グレイブスに倒されたデス（deaths の killer がグレイブス）
- 全キュー 6回、うちメイヘム 5回（processed の deaths.csv と、タイムラインのある LCU の試合）。キュー別: メイヘム 5回、スイフト 1回

#### 所持
- 未所持（`champions_minimal` の ownership.owned = False。12/02 12:05 の取得）。この週の無料ローテにも入っていない（freeToPlay = False）

### 選択画面の扱いと第34波の点（共通の担当メモ `brief\ctx\_common_w35.md` の行）
- 選択画面の決まり（[遠隔シート](../common/cheatsheet_ranged_26.23.md) 3-1）・買う判断・ビルドの決まりは、引用だけで、変えていません。

| 体 | 届け方（遠隔シート） | arammayhem（データ日 11/29） | 遠隔シート 3-1（11/23） | 攻略シート 6章（11/18） | デッキと値段 | 第34波の点 | ほかのプレイヤー（あなたの試合） |
|---|---|---|---|---|---|---|---|
| グレイブス（`graves`） | 遠隔・通常攻撃型 | #12 S・51.69%・ピック率 11.99%（Rank Δ ▼2） | 3-1 に無い | 6章に無い（11/18 は未所持） | **未所持**（2400 BE / 880 RP）。今週と過去の無料ローテ（git の履歴で分かる3週分）にも無い → **デッキに入らない** | ケイトリン・アッシュの6つ（T）: **3/6**（満たす: T2・T4・T6。満たさない: T1 射程（基本 425）、T3 遠くから当てるスキル（Q は射程 925）、T5 同じ型のビルド（2/5）） | **人数と平均**: 5人。ダメージ比率の平均 **24.7%**、被ダメ＋軽減の比率の平均 18.6%（第34波と同じ定義）。 |

- **グレイブス**: 今は **S #12**。**未所持で、デッキに入らない**（2400 BE / 880 RP）。遠隔シート 5章では、**メイヘムだけの購入候補の2位**（11/25 の時点は #9 S）。買えば、Tier の決まりでは「取る」。

### 取得できなかった項目（第35波・グレイブス）
- arammayhem: 試合数・地域・ランク帯（どのページにも書かれていない）。コアと完成品の表のパッチ（ページに書かれていない。第26〜31波では 26.22 の値のままとみていた）。靴とスタートの表のパッチ。
- オーグメントの効果のうち、上の表で「見つからず」の行。説明文が途中で切れているもの（「the required number of」など）は、サイトの表示のまま。
- wiki で読めなかった値は、上の wiki の節の「取得できなかった項目」にあります。

## 取得の不具合と直し方（第35波）
- arammayhem のオーグメントのページの URL は、名前のケバブ（例: jeweled-bracelet）とは限りませんでした（スタックサウルス・レックスは `stackosaurusrex`。ビルドのページのリンクで確かめて取り直した）。
- オーグメントのページの名前の前に「NEW」が付くもの（スライムタイム）で、名前とレア度が1つずれていました。`aug_w35.py` で「NEW」を外すように直しました（第30波の扱いと同じ）。
- `user_w35.py` の作りかけで、ほかのプレイヤーの勝敗の列名が重なる不具合と、デス/10分の列が participants に無い不具合を直しました（出力には影響なし。直した後に回した）。
- wiki の読み取りの一部（ジリアンなど）に、「ARAM の違いは、メイヘムでもそのまま効く」という書き方があります。これは、wiki の「メイヘムは ARAM の調整を引き継ぐ」という記述からの読みです。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとされるため、シートでは「メイヘムにもかかるかは確かではない」と書きました（上の wiki の節は、エージェントの読み取りのまま）。
- 12/2 15:4x に、利用の上限で、wiki の読み取りのエージェント5つ（スウェイン・ドレイヴン・ビクター・グレイブス・ヴェイン）と書き手2つが途中で止まりました。15:50 のリセットの後、止まったところから続けさせました。スウェイン・ドレイヴン・ビクターの読み取りは、止まる前にファイルを書き終えていて（5つの節がそろっていた）、そのまま使いました（最後の自己確認は済んでいない）。
