# メタメモ（ルシアンのメイヘム用シート。第35波）

作成日: 2026-12-02

| 項目 | 内容 |
|---|---|
| 目的 | 12/2 の依頼「ブランドとスレッシュとオレリアン・ソルとジリアンとソナとビクターとルシアンとグレイブスとコーキとドレイヴンとヴェインとジンとカイ＝サとスウェインとのmd fileが欲しい」への調査です。12/2 のあなたの回答で、14体ともメイヘム用の1枚だけを作りました（読み手はあなた）。このファイルはルシアンの分です |
| シート | [ルシアン（メイヘム用）](../mayhem/cheatsheet_lucian_mayhem_26.23.md) |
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
| 2026-12-02 13:11:45 | https://arammayhem.com/build/lucian/ | 200 523,409 |
| 2026-12-02 13:12:20 | https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem?action=raw | 200 68,323 |
| 2026-12-02 13:12:23 | https://wiki.leagueoflegends.com/en-us/Module:ChampionData/data?action=raw | 200 392,299 |
| 2026-12-02 13:12:26 | https://wiki.leagueoflegends.com/en-us/Module:MapChanges/data/aram?action=raw | 200 18,232 |
| 2026-12-02 14:53:40 | https://arammayhem.com/tier-list/ | 200 255,514 |
| 2026-12-02 14:55:07 | https://wiki.leagueoflegends.com/en-us/Lucian | 200 842,760 |
| 2026-12-02 14:55:09 | https://wiki.leagueoflegends.com/en-us/Lucian/Patch_history | 200 359,587 |
| 2026-12-02 14:55:12 | https://wiki.leagueoflegends.com/en-us/Lucian/Strategy | 200 125,023 |
| 2026-12-02 15:05:17 | https://arammayhem.com/augments/jeweled-bracelet/ | 200 97,403 |
| 2026-12-02 15:05:19 | https://arammayhem.com/augments/big-shot/ | 200 101,742 |
| 2026-12-02 15:05:22 | https://arammayhem.com/augments/escapade/ | 200 113,933 |
| 2026-12-02 15:05:41 | https://arammayhem.com/augments/vulnerability/ | 200 134,648 |

- 読み取り（第33・34波のスクリプトを、このセッションの作業フォルダに写して使った）
  - arammayhem のビルド: `aram_only.py`（中身は `sites_parse.aram()`）。オーグメント・コンボ欄・スキル・スタート・靴・コア・完成品。
  - arammayhem のオーグメントの説明文: `aug_w35.py`（新しく書いた。「← Back to Augments 名前 レア度 説明 Last updated」の並び）。
  - wiki: `wiki_text.py` で本文をテキストにし、1体に1つのエージェントが読んだ（指示書 `wiki_brief_w35.md`。WebFetch は使っていない）。
  - メイヘムの調整: `mayhem_overrides.py`（ARAM: Mayhem のページの List of mode overrides と、Module:ChampionData の aram の値）。
  - Data Dragon: 第24波の DD のまとめ（16.23.1。`digest\dd\Lucian.md`・`_items.md`）。
  - あなたの試合: `user_w35.py`（user_w30.py を14体に広げた）。ほかのプレイヤーは、リメイクを除いたあなたのメイヘムの試合で数えた（第34波と同じ定義）。processed だけで第34波のシートの値（ほかのプレイヤーの人数・平均、スレッシュ・スウェインのあなたの値）が出ることを、自己テストで確かめた（`digest\user\_selftest.md`）。

## 結果（第35波）

### arammayhem: ティアリスト（データ日の確かめ）
- 12/2 14:53 の取り直し: 「Updated for Patch 26.23 · Data updated: 2026-11-29」。第34波の取得（13:03）の見出しも「Updated for Patch 26.23 · Data updated: 2026-11-29」で、同じでした。
- ルシアン（Lucian）: Tier S（順位の動きの表示なし）・勝率 52.20%・クラス Marksman（ティアリストのページ）

### arammayhem: ルシアン（26.23・データ日 2026-11-29。スクリプトで取得）
- **見出し**: S・#8（Rank Δ 変化なし（表示なし））・勝率 52.20%・ピック率 14.79%
- **オーグメント**（ページ上の評価・順位 / 全体の評価・順位 / 出現率）
  - プリズム: ビッグショット A#15 / A#51 / 14.45%、ジュエル ガントレット S#4 / S#12 / 13.81%、剣を構えよ S+#1 / S#5 / 6.97%、ジャイアント スレイヤー A+#9 / S-#24 / 5.16%、究極進化 B-#37 / B-#114 / 4.19%、変質: 混沌 A+#12 / A+#38 / 2.83%
  - ゴールド: ジュエル ブレスレット A+#13 / A+#30 / 25.66%、搦め手 A+#16 / A+#41 / 22.55%、インフィニティ エッジ アップグレード A+#14 / A+#32 / 14.47%、ソウルサイフォン A+#11 / S-#21 / 9.41%、歯の妖精 S-#8 / S#13 / 7.54%、変質: プリズム S#3 / S+#3 / 7.15%
  - シルバー: 無骨なる力 S+#1 / S#7 / 10.30%、コレクター アップグレード A#16 / A#48 / 8.58%、ゴアドリンク S-#6 / A+#28 / 5.22%、魔攻のいたずら A+#11 / A+#37 / 5.17%、タンクこそ至高 A+#9 / A+#34 / 5.08%、影走り S#3 / S-#22 / 3.82%
- **コンボ欄**（1件。説明は英語の原文）: Vulnerability（S・Strong）「Ult benefits from Vulnerability. Insane damage.」
- **スキル**（最大にする順。ピック率 / 勝率）: Q＞E＞W 39.53% / 50.49%、Q＞W＞E 25.12% / 50.09%、E＞Q＞W 12.65% / 50.02%
- **スタート**（ピック率 / 勝率）: ロング ソード → ガーディアン ブレード 4.24% / 56.29%、ロング ソード → ピッケル 11.55% / 54.95%、ロング ソード → ピッケル → ガーディアン ブレード 1.06% / 59.48%、セレイテッド ダーク 7.38% / 54.19%、ロング ソード → コールフィールド ウォーハンマー 1.04% / 57.92%
- **靴**: バーサーカー ブーツ 21.33% / 49.86%、アイオニア ブーツ 4.27% / 51.90%、スイフトネス ブーツ 0.56% / 56.00%
- **コア上位5**: コレクター → インフィニティ エッジ → ドミニク リガード（14.34% / 53.40%）、コレクター → ナヴォリ フリッカーブレード → インフィニティ エッジ（6.54% / 49.70%）、コレクター → インフィニティ エッジ → ナヴォリ フリッカーブレード（4.45% / 51.39%）、コレクター → エッセンス リーバー → インフィニティ エッジ（3.94% / 51.46%）、コレクター → アクシオム アーク → インフィニティ エッジ（3.58% / 57.32%）
- **完成品の上位5**: コレクター（84.20% / 51.12%）、インフィニティ エッジ（80.59% / 51.81%）、ドミニク リガード（47.90% / 52.46%）、ナヴォリ フリッカーブレード（34.27% / 48.92%）、エッセンス リーバー（30.00% / 49.78%）
- **ページの履歴**（Stats history のスナップショット。日付はスナップショットの日。48件のうち 11/10 以降）

| スナップショット | パッチ | Tier・順位 | 勝率 | ピック率 |
|---|---|---|---|---|
| 2026-11-10 | 26.22 | S・#8 | 52.10% | 13.48% |
| 2026-11-12 | 26.22 | S・#8 | 52.10% | 13.54% |
| 2026-11-13 | 26.22 | S・#8 | 52.09% | 13.61% |
| 2026-11-14 | 26.22 | S・#8 | 52.08% | 13.65% |
| 2026-11-15 | 26.22 | S+・#7 | 52.07% | 13.70% |
| 2026-11-16 | 26.22 | S+・#7 | 52.04% | 13.73% |
| 2026-11-17 | 26.22 | S+・#7 | 52.05% | 13.72% |
| 2026-11-18 | 26.22 | S+・#7 | 52.07% | 13.72% |
| 2026-11-19 | 26.22 | S+・#7 | 52.07% | 13.71% |
| 2026-11-20 | 26.22 | S・#8 | 52.25% | 13.55% |
| 2026-11-21 | 26.23 | S・#8 | 52.02% | 15.23% |
| 2026-11-23 | 26.23 | S・#8 | 51.96% | 15.63% |
| 2026-11-24 | 26.23 | S・#8 | 51.94% | 15.83% |
| 2026-11-25 | 26.23 | S・#8 | 51.97% | 15.68% |
| 2026-11-27 | 26.23 | S・#8 | 52.09% | 15.22% |
| 2026-11-28 | 26.23 | S・#8 | 52.13% | 15.06% |
| 2026-11-29 | 26.23 | S・#8 | 52.16% | 14.91% |
| 2026-11-30 | 26.23 | S・#8 | 52.20% | 14.79% |
- スナップショットの日付は、データ日の翌日とみられます（第30波と同じ見方。推測）。

### 前のシートとの比べ（作り直した体）
- 前のシート（2026-11-25 作成。第24波）の値: S #8・勝率 51.94%・ピック率 15.83%（データ日 11/23）
- コア（最多）: コレクター → インフィニティ エッジ → ドミニク リガード（14.34% / 53.40%）
- 靴: バーサーカー ブーツ（23.35% / 49.55%）。スタート: ロング ソード → ピッケル（11.36% / 54.67%）
- 今回のコア（最多）: コレクター → インフィニティ エッジ → ドミニク リガード（14.34% / 53.40%）。
- コアと完成品の表は、第26〜31波でも 26.22 の値のままとみられていました（ガリオのページで確かめた）。今回のコアの1番目が前のシートと同じ値なら、表は変わっていません（下の表で照らす）。

### arammayhem: オーグメントの効果（ルシアンのページに出た18個）
- 出どころ: 第35波（今回取った説明文）、第34波（オーグメントの8ページ。12/2 13時台）、第30波（12ページ。11/30）、第3波（[メタメモ](meta_notes_26.23.md)の「### オーグメントの効果（arammayhem の説明文）」。全体の Tier・順位は 11/19 時点）。どれも英語の説明文のまま（第3波の表は、その表の書き方のまま）。
- オーグメントの勝率は載せない（Riot の開発者ポリシー）。

| レア度 | 日本語名 | 英語名 | ページ上の評価・順位 / 全体の評価・順位 / 出現率 | 説明文（出どころ） |
|---|---|---|---|---|
| プリズム | ビッグショット | Big Shot | A#15 / A#51 / 14.45% | A large percent of your Attack Speed is converted to Critical Strike Damage.（第35波。サイトの全体 A #82・ピック率 27.43%・更新 Nov 30, 2026） |
| プリズム | ジュエル ガントレット | Jeweled Gauntlet | S#4 / S#12 / 13.81% | 第3波の表（下） |
| プリズム | 剣を構えよ | Draw Your Sword | S+#1 / S#5 / 6.97% | 第3波の表（下） |
| プリズム | ジャイアント スレイヤー | Giant Slayer | A+#9 / S-#24 / 5.16% | Become tiny, reducing your size by 75% and gaining 30% bonus movement speed. Additionally, deal 10;15;25;30 bonus damage against enemy champions with greater size than you.（第34波。更新 Nov 30, 2026） |
| プリズム | 究極進化 | Ultimate Revolution | B-#37 / B-#114 / 4.19% | 第3波の表（下） |
| プリズム | 変質: 混沌 | Transmute: Chaos | A+#12 / A+#38 / 2.83% | 第3波の表（下） |
| ゴールド | ジュエル ブレスレット | Jeweled Bracelet | A+#13 / A+#30 / 25.66% | Your Ultimate Ability can now critically strike.（第35波。サイトの全体 A+ #46・ピック率 29.60%・更新 Nov 30, 2026） |
| ゴールド | 搦め手 | Vulnerability | A+#16 / A+#41 / 22.55% | Damage dealt by items and damage over time effects can now critically strike for (145% + bonus critical damage) damage. Additionally, gain 25% critical strike chance.（第35波。サイトの全体 A+ #64・ピック率 26.00%・更新 Nov 30, 2026） |
| ゴールド | インフィニティ エッジ アップグレード | Upgrade Infinity Edge | A+#14 / A+#32 / 14.47% | 第3波の表（下） |
| ゴールド | ソウルサイフォン | Soul Siphon | A+#11 / S-#21 / 9.41% | 第3波の表（下） |
| ゴールド | 歯の妖精 | Tooth Fairy | S-#8 / S#13 / 7.54% | Bursting enemies drops Teeth. Picking up Teeth grants you permanent Lethality and Magic Penetration.（第30波。更新 Nov 29, 2026） |
| ゴールド | 変質: プリズム | Transmute: Prismatic | S#3 / S+#3 / 7.15% | 第3波の表（下） |
| シルバー | 無骨なる力 | Blunt Force | S+#1 / S#7 / 10.3% | Increases attack damage by 20%.（第34波。更新 Nov 30, 2026） |
| シルバー | コレクター アップグレード | Upgrade Collector | A#16 / A#48 / 8.58% | Upgrades The Collector, empowering Death to have its execution threshold increased by 0.5% each time you kill an enemy champion, capped at a threshold of 12.5% of the target's maximum health, and Taxes to generate a further 25 gold (total 50 gold) from kills. Additionally, gain 250 gold.（第34波。更新 Nov 30, 2026） |
| シルバー | ゴアドリンク | Goredrink | S-#6 / A+#28 / 5.22% | 第3波の表（下） |
| シルバー | 魔攻のいたずら | escAPADe | A+#11 / A+#37 / 5.17% | Convert all of your ability power into bonus attack damage at a rate of 1 bonus attack damage per 1.66 ability power. Additionally, increase your total attack damage by 15%.（第35波。サイトの全体 A+ #57・ピック率 21.30%・更新 Nov 30, 2026） |
| シルバー | タンクこそ至高 | Tank It Or Leave It | A+#9 / A+#34 / 5.08% | 第3波の表（下） |
| シルバー | 影走り | Shadow Runner | S#3 / S-#22 / 3.82% | 第3波の表（下） |

**第3波の表から写した行**（行をそのまま。全体の Tier・順位は 11/19 時点）

| 日本語名 | 英語名 | レア度 | 全体 Tier・順位 | 効果（原文） | 変更 |
|---|---|---|---|---|---|
| ジュエル ガントレット | Jeweled Gauntlet | プリズム | S #14 | Your abilities can now critically strike for (145% + bonus critical damage ) damage. Additionally, gain 25% (+ 4.5% per 100 AP) critical strike chance. If both Jeweled Gauntlet and Vulnerability are equipped, only rolls the critical strike chance of the augment that has the higher critical damage (or either if equal). |  |
| 剣を構えよ | Draw Your Sword | プリズム | S+ #5 | Become melee, modifying your attack range to 200 units. Additionally, gain 30% bonus attack damage, 25% bonus attack speed, 30% bonus health, 25% bonus movement speed, and 20% life steal. These bonuses are increased by 0 to 30. This augment is only available for ranged champions. |  |
| 究極進化 | Ultimate Revolution | プリズム | B- #170 | Casting your ultimate ability resets its cooldown immediately after its effect starts or has elapsed (75 second cooldown, reset upon death). |  |
| 変質: 混沌 | Transmute: Chaos | プリズム | A+ #54 | Gain two completely random augments, excluding the other two offerings in your current assortment. |  |
| インフィニティ エッジ アップグレード | Upgrade Infinity Edge | ゴールド | S- #40 | Upgrades Infinity Edge, empowering it to gain Sword of the Divine Excoriate. Additionally, gain 500 gold and 25% critical strike chance. Excoriate: Gain a random amount of bonus critical strike damage that scales up to 50% of your critical strike chance, with the value of this amount changing every 0.25 seconds. |  |
| ソウルサイフォン | Soul Siphon | ゴールド | S- #28 | Your critical strikes heal you for 12% of damage dealt. Additionally, gain 25% critical strike chance. |  |
| 変質: プリズム | Transmute: Prismatic | ゴールド | S+ #3 | Gain one random Prismatic augment, excluding the other two offerings in your current assortment. |  |
| ゴアドリンク | Goredrink | シルバー | S- #34 | Gain 15% omnivamp. |  |
| タンクこそ至高 | Tank It Or Leave It | シルバー | A+ #45 | Gain Critical Defend Chance equal to 100% critical strike chance, up to 50%. Additionally, gain 25% critical strike chance. Critical Defend Chance: Grants you a chance to reduce an instance of damage taken by 20%. |  |
| 影走り | Shadow Runner | シルバー | S- #30 | After dashing, blinking, or exiting stealth, gain 300 bonus movement speed for 2 seconds. |  |

### arammayhem: コンボ欄
- Vulnerability（S・Strong）: 「Ult benefits from Vulnerability. Insane damage.」

### メイヘムの調整（wiki。第34波の保存（12/2 13:12）を使い回した）
- 出典: [ARAM: Mayhem](https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem) の「List of mode overrides」と、Module:ChampionData の aram の値（`mayhem_overrides.py`）。
- メイヘムの調整＝ARAM の調整に、メイヘムの上乗せを重ねたもの。メイヘムの表の「changed to X from Y」の Y は ARAM の値（X がメイヘムでの値）。

| チャンプ | ARAM の調整（Module の aram） | メイヘムの表（原文） | wiki の Last changed（Module） |
|---|---|---|---|
| ルシアン（Lucian） | 与えるダメージ +5%、受けるダメージ −5%、行動妨害耐性 +20%、スキルヘイスト +10 | 全般: Special modifiers * Damage dealt changed to 0% from +5%. | V26.20 |
- wiki のページの編集者の注記（原文）: 「In the table below, assume the fork date of the in-game table to be 25.17, per the latest observations」。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとみられ、今の ARAM の値と同じとは限りません（第30波と同じ）。
- 同じページの「Health relic」の行（原文の要約）: 範囲の回復は、減った体力の22%（通常は16%）。マナの回復も、減ったマナの22%（通常は16%）（第30波と同じ）。

### wiki: ARAM の調整の元のデータ（Module:MapChanges/data/aram。第34波の保存）
- Lucian の行は見つからず（このモジュールに、このチャンプのスキルごとの ARAM の調整の行が無い）。

### Data Dragon 16.23.1: スキル説明とヒント（第24波の DD のまとめ）

#### ルシアン（Lucian・id Lucian・key 236）

- 称号: 不浄殲滅者 / タグ: Marksman, Assassin / 難易度: 6 / リソース: マナ
- P 二挺拳銃（Lightslinger）: スキルを使用するたびに、次の通常攻撃が2連射になる。味方から体力回復効果またはシールドを付与されるか、自身の周囲で敵チャンピオンが移動不能効果を受けると、次の2回の通常攻撃が追加魔法ダメージを与える。
- Q ピアシングライト（Piercing Light）: CD 9/8/7/6/5 / 射程 500 / コスト 48/56/64/72/80 / 指定した敵ユニットへ光線を発射する。光線はその軌道上にいるすべての敵ユニットにダメージを与える。
- W アーデントブレイズ（Ardent Blaze）: CD 14/13/12/11/10 / 射程 900 / コスト 60 / 指定方向に星形に爆発するエネルギーを発射する。命中した敵ユニットには印が付与され、一時的に可視状態になる。印が付いた敵を攻撃するとルシアンの移動速度が増加する。
- E スライド（Relentless Pursuit）: CD 16/15.5/15/14.5/14 / 射程 445 / コスト 32/24/16/8/0 / 短距離を素早く移動する。「二挺拳銃」の通常攻撃が敵に命中するたびに、このスキルのクールダウンが短縮される。
- R 二挺掃射（The Culling）: CD 110/100/90 / 射程 1400 / コスト 100 / 二挺拳銃を構えて弾丸を高速で連射する。
- allytips（味方向け）:
  - 「スライド」と「ピアシングライト」を組み合わせて、最大限の瞬間ダメージを狙おう。
  - 「アーデントブレイズ」は星形に爆発する。角の部分が敵チャンピオンに命中するように、狙いを定めて発動しよう。
  - 「二挺掃射」は、発動してしまうと射撃方向を変更できない。タイミングをしっかり見極めて使おう。
  - ルシアンは、攻撃速度より攻撃力を上げるほうが好ましい。固有スキルの「二挺拳銃」を生かして有利に戦おう。
- enemytips（敵向け）:
  - ルシアンは瞬間攻撃力が高いものの継続的な攻撃力は低い。
  - 「二挺掃射」は一定方向にしか攻撃できない。弾に当たらない方向へ逃げよう。
  - 「ピアシングライト」は対象を貫通して遠距離まで攻撃することが可能だが、貫通させる対象が範囲内にいなければ発動できない。どの方向へ発射されるか予測をつけてうまく避けよう。

### Data Dragon 16.23.1: アイテムの説明（ルシアンの表と、あなたの最終ビルド、ほかのプレイヤーの最終ビルドに出たもの。SR の行）
- 出典: 第24波の DD のまとめ（`_items.md`。HTML を除いた説明）。値が空になっている所は、DD の説明文に数値が入っていないものです。

- **コレクター**（The Collector・6676・3000G）: 攻撃力50 脅威10 クリティカル率25% 死 体力が5%未満のチャンピオンにとどめを刺す。 税金 チャンピオンをキルした際、25の追加ゴールドを獲得する。
- **インフィニティ エッジ**（Infinity Edge・3031・3500G）: 攻撃力75 クリティカル率25% クリティカルダメージ30%
- **ドミニク リガード**（Lord Dominik's Regards・3036・3300G）: 攻撃力35 物理防御貫通35% クリティカル率25% ジャイアント スレイヤー 対象チャンピオンの増加体力に応じて、最大15%の追加ダメージを与える。このダメージは増加体力が1500のときに最大になる。
- **ナヴォリ フリッカーブレード**（Navori Flickerblade・6675・2650G）: 攻撃速度40% クリティカル率25% 移動速度4% 至上 通常攻撃でアルティメット以外のスキルの残りクールダウンが15%短縮する。
- **エッセンス リーバー**（Essence Reaver・3508・3050G）: 攻撃力50 スキルヘイスト20 クリティカル率25% 追撃 スキル使用後、次の通常攻撃で追加物理ダメージを与え、マナ 通常攻撃時効果を回復する。
- **アクシオム アーク**（Axiom Arc・6696・2750G）: 攻撃力55 脅威18 スキルヘイスト20 流転 ダメージを与えてから3秒以内にそのチャンピオンが倒されると、アルティメットスキルの合計クールダウンが一部解消される。
- **バーサーカー ブーツ**（Berserker's Greaves・3006・1100G）: 攻撃速度30% 移動速度45
- **アイオニア ブーツ**（Ionian Boots of Lucidity・3158・900G）: スキルヘイスト10 移動速度45 アイオニアン・インサイト 10のサモナースペルヘイストを獲得する。
- **スイフトネス ブーツ**（Boots of Swiftness・3009・1000G）: 移動速度55 俊足 スロウ効果が25%低下する。
- **ロング ソード**（Long Sword・1036・350G）: 攻撃力10
- **ガーディアン ブレード**（Guardian's Blade・3177・950G）: 攻撃力30 体力150 スキルヘイスト15
- **ピッケル**（Pickaxe・1037・875G）: 攻撃力25
- **セレイテッド ダーク**（Serrated Dirk・3134・1000G）: 攻撃力20 脅威10
- **コールフィールド ウォーハンマー**（Caulfield's Warhammer・3133・1050G）: 攻撃力20 スキルヘイスト10
- **ヴァンパイア セプター**（Vampiric Scepter・1053・900G）: 攻撃力15 ライフ スティール7%
- **ブラッドサースター**（Bloodthirster・3072・3400G）: 攻撃力80 ライフ スティール15% イコルシールド ライフスティールで得た余剰の体力がシールドに変換される。
- **ラスト ウィスパー**（Last Whisper・3035・1450G）: 攻撃力20 物理防御貫通18%
- **ラピッド ファイアキャノン**（Rapid Firecannon・3094・2650G）: 攻撃速度35% クリティカル率25% 移動速度4% 心眼 エネルギー充填状態の通常攻撃が40の追加魔法ダメージを与え、その射程距離が35%増加する。

**材料（Data Dragon 16.23.1 の item.json の `from`。コアに出た完成品）**

- コレクター（3,000G） ＝ ピッケル ＋ セレイテッド ダーク ＋ アジリティ クローク
- インフィニティ エッジ（3,500G） ＝ B. F. ソード ＋ ピッケル ＋ アジリティ クローク
- ドミニク リガード（3,300G） ＝ ラスト ウィスパー ＋ ヌーンクィヴァー
- ナヴォリ フリッカーブレード（2,650G） ＝ ダガー ＋ ジール ＋ ダガー
- エッセンス リーバー（3,050G） ＝ シーン ＋ コールフィールド ウォーハンマー ＋ アジリティ クローク
- アクシオム アーク（2,750G） ＝ ブルータライザー ＋ コールフィールド ウォーハンマー

### wiki: ルシアン（エージェントの読み取り。`research\lucian_wiki.md` をそのまま入れた）
#### wiki: ルシアンのスキル（情報欄の「Last changed」は V26.20）
- **パッシブ**（Lightslinger・二挺拳銃）:
  - 2回撃ち: スキルを使った後、3.5秒以内の次の通常攻撃で、0.25秒後にもう1発撃ちます（原文「within 3.5 seconds fires an additional shot on-attack after 0.25 seconds」）。
  - 2発目のダメージ: 攻撃力の 50% / 55% / 60% の物理ダメージです。レベル 1・7・13 で切り替わります（HTML の切り替えの値「1;7;13」と「50;55;60」）。
  - ミニオンへの2発目: 攻撃力の 100% です。
  - 2発目の対象: 同じ対象を撃ちます。撃てないときは、通常攻撃の射程より 50 先までの別の対象を、自動で撃ちます。
  - 最初の対象が倒れたとき: 2発目は、敵チャンピオン（見えていなくても）と、体力の低い敵ミニオンを優先します。
  - 2発目に乗るもの: ライフスティールと命中時効果が乗ります。攻撃時効果も発動します。クリティカルの補正も乗ります。
  - 2発目のクリティカルは、別に判定します（原文「The second attack separately rolls a critical strike.」）。
  - 別の1回に数える効果: 電撃、ムラマナの「Shock」、赤月の刃の「Ever Rising Moon」です（原文「counts as a separate hit」）。
  - サンダード スカイの「Lightshield Strike」は、2発目では発動しません。
  - 2発目を撃つ間も、自由に動けます（原文「Lucian can perform actions freely while firing Lightslinger's second attack.」）。
  - 消費: 最初の通常攻撃で発動し、消費されます。2発目の対象が見つからなくても同じです。
  - Vigilance（日本語名見つからず）の条件: 味方から回復かシールドを受けたときに付きます。1000 ユニット以内の敵チャンピオンが移動不能になったときも付きます。
  - 条件の書き方の違い: 短い説明は「Whenever Lucian is healed or shielded」です。くわしい説明は「healed or shielded by an ally」で、味方からのものに限っています。
  - Vigilance の効果: 6秒以内の次の2発が、命中時に 5（＋攻撃力の 15%）の追加魔法ダメージを与えます。
  - Vigilance のため: 最大4発までためられます（原文「He can store up to 4 empowered shots at a time.」）。
  - Vigilance の強化弾は、建物にも乗ります（原文「The empowered shots will apply against structures.」）。
  - W の印の敵に味方チャンピオンがダメージを与えたときも、Vigilance が付きます（W の項）。
  - 移動不能（Immobilize）に入る行動妨害（用語の説明の原文）: 「Airborne」「Forced Action (Berserk, Charm, Flee, Taunt)」「Root」「Sleep」「Stasis」「Stun (Suspension)」「Suppression」。スロウは入りません（原文「Impaired movement is a similar term that, in addition to the above, also refers to units that are slowed.」）。
  - 照合: 2発目の 50/55/60% は変更履歴 V8.3、ミニオンの 100% は V5.16、Vigilance の 5（＋15%）は V26.19、1000 ユニットは V13.12、4発は V11.17 と一致しました。
  - 1か所だけ: 0.25秒、射程より 50 先、Vigilance の 6秒。
  - 食い違い: 3.5秒は、説明文の1か所だけです。変更履歴で最後に時間を変えた記録は、V4.21「Buff duration reduced to 3 seconds from 6.」です。その後に 3.5秒にした記録は、読めた範囲にありません。両方を記録します（シートは 3.5秒）。
- **Q**（Piercing Light・ピアシングライト）:
  - 欄の値: コスト 48/56/64/72/80 マナ、クールダウン 9/8/7/6/5秒、詠唱時間 0.4〜0.25秒（レベルで短くなる）。
  - 対象を選ぶ射程: 500 です（端からの距離）。射程の外の敵を選ぶと、射程まで歩いてから撃ちます。
  - 光線: 長さ 1000、幅 120 です（端からの距離）。対象の方向へ、一直線に撃ちます。
  - ダメージ: 物理 90/130/170/210/250（＋増加攻撃力の 100%）です。光線の上の敵すべてに当たります。
  - 詠唱時間（レベル 1〜18。HTML の切り替えの値）: 0.4, 0.39, 0.38, 0.37, 0.36, 0.36, 0.35, 0.34, 0.33, 0.32, 0.31, 0.3, 0.29, 0.29, 0.28, 0.27, 0.26, 0.25秒。
  - 狙い: 動く対象の先を読んで撃ちます。詠唱中には、向きを直しません。詠唱中に大きく動かれると、外れます。
  - 詠唱中の入力: W か R を先に入力できます。E は使えません（原文「Relentless Pursuit is locked out.」）。
  - 最初の対象が詠唱中に死ぬと、詠唱が早く終わります。すぐに攻撃・移動や、W・R に移れます。
  - スペルシールドで防がれます。投射物を防ぐ効果では止まりません（Counters の欄「Projectile」「Not Blocked」）。
  - 照合: コスト（V12.4）、ダメージ（V26.19）、係数 100%（V26.01）、長さ 1000（V10.13「Effect radius increased to 1000 units from 900.」）、詠唱時間（V7.5）、対象の射程 500（V4.12）は、変更履歴と一致しました。
  - クールダウンは、本体ページでは欄の1か所だけです。Patch_history ページの下のツールチップ「COOLDOWN: 9 / 8 / 7 / 6 / 5」と、DD とも一致しました。
  - 食い違い: 幅 120 は、欄の1か所だけです。変更履歴 V3.12 は「Laser hit box width reduced to 100 units from 120.」です。その後に幅を変えた記録は、読めた範囲にありません。両方を記録します（シートは 120）。
- **W**（Ardent Blaze・アーデントブレイズ）:
  - 欄の値: コスト 60 マナ、クールダウン 14/13/12/11/10秒、詠唱時間 0.25秒。
  - 射程: 900 です（中心からの距離）。幅は 110、弾の速さは 1600 です。
  - 当たり方: 指定方向に弾を撃ちます。敵に当たるか最大射程に届くと、十字に爆発します（原文「explodes in a cross pattern」）。
  - ダメージ: 魔法 75/110/145/180/215（＋魔力の 90%）です。
  - 視界: 爆発した場所の視界を、1秒得ます。
  - 印: 当たった敵に、6秒の印を付けます。スペルシールドでは、印は防げません。
  - 加速: ルシアンか味方チャンピオンが印の敵にダメージを与えると、ルシアンの移動速度が 60/65/70/75/80 上がります。時間は 1秒です。
  - 味方チャンピオンが加速を発動させると、ルシアンに Vigilance が付きます。
  - 加速が出ないとき: 印の敵への攻撃が、回避・ブロックされたときです。ルシアンがブラインド中に外したときも出ません。
  - 継続ダメージでは、1回だけ発動します（原文「DoTs will proc Ardent Blaze only once.」）。
  - 撃つ位置: 詠唱の終わりに、ルシアンがいる場所から撃ちます。
  - 照合: クールダウンは、欄と下のツールチップの2か所で一致しました。ダメージ（V9.4）、コスト 60（V11.17）、加速の量と 1秒（V5.16）、射程 900（V6.11）、詠唱時間 0.25秒（V7.5）は、変更履歴と一致しました。
  - 1か所だけ: 魔力の 90%、印の 6秒、視界の 1秒、幅 110、速さ 1600。
- **E**（Relentless Pursuit・スライド）:
  - 欄の値: コスト 32/24/16/8/0 マナ、クールダウン 16/15.5/15/14.5/14秒、詠唱時間なし。
  - ダッシュの距離: 200〜425 です（欄「TARGET RANGE: 200 - 425」）。遠くを指すと、最大の距離で止まります（原文「Target at maximum range (clamped)」）。
  - ダッシュの速さ: 1350 です。ルシアンの移動速度では、速くなりません。
  - 自動効果: パッシブの弾が当たるたびに、今のクールダウンが 1秒縮みます。敵チャンピオンなら 2秒です。
    - 原文「Relentless Pursuit's current cooldown is reduced by 1 second for each Lightslinger shot hit, doubled to 2 seconds against enemy champions.」
  - ルナーン ハリケーンやグインソー レイジブレードによる追加の命中は、短縮に数えません。
  - パッシブの攻撃の直後に E を使っても、弾が当たった時点で縮みます（原文「will reduce Relentless Pursuit's cooldown when the projectiles hit the target」）。
  - 通常攻撃のタイマーをリセットします。
  - ダッシュ中に、ほかのスキルを使えます。W の詠唱中と、R のチャネリング中にも、E を使えます。
  - 壁: 壁を越えられます。ただし、指した場所が壁の中だと、壁の向こうまでは延びません（エコーの E フェイズダイブとは違う、とあります）。
  - 行動妨害（Counters の欄）: Grounded で使えなくなります。Knockdown で中断されます。
  - リコールの詠唱中にも使えます。
  - 照合: クールダウンは、欄と下のツールチップの2か所で一致しました。クールダウンとコストは V26.08、1秒・2秒の短縮は V4.12（「Cooldown is reduced by 1 second (2 against enemy champions) per Lightslinger hit.」）と一致しました。
  - 1か所だけ: 距離 200〜425、速さ 1350。
- **R**（The Culling・二挺掃射）:
  - 欄の値: コスト 100 マナ、クールダウン 110/100/90秒、詠唱時間なし。
  - 射程: 1200（中心からの距離）、または 1140＋ずれ（端からの距離）です。幅は 220＋ずれ、弾の速さは 2800 です。
  - 時間: 最大 3秒チャネリングして、指定方向に弾を連射します。
  - 弾の数: 22発です。クリティカル率で 0〜22発増えます。インフィニティ エッジを持つと、さらに 0〜6発増えます（原文「up to 22 (+ 0 – 22 (+ 0 – 6) (based on critical strike chance)) shots」）。
  - クリティカル率ごとの増え方（HTML の切り替えの値。0〜100% を 10% ごと）: 0, 2, 4, 6, 8, 11, 13, 15, 17, 19, 22発。
  - インフィニティ エッジの分（同じく 0〜100% を 10% ごと）: 0, 0, 1, 1, 2, 3, 3, 4, 5, 5, 6発（式の原文「(0 to 22.222) * 0.3」）。
  - 1発のダメージ: 物理 15/30/45（＋攻撃力の 25%）（＋魔力の 15%）です。最初に当たった敵1体にだけ当たります。
  - ミニオンへの1発: 30/60/90（＋攻撃力の 50%）（＋魔力の 30%）です（2倍）。
  - 撃つ間隔: 弾の数が多いほど、速く撃ちます（原文「The fire rate increases with the number of shots.」）。
  - 移動: チャネリング中も動けます。ユニットをすり抜けます（Ghosted）。向きは、撃つ方向のままです。
  - 再発動: 0.75秒たつと、再発動で止められます。時間が終わると、自動で再発動します。
  - チャネリング中（表）: 通常攻撃はできません。Q と W は使えません。E は使えます。移動できます。
  - チャネリング中のアイテムと消耗品: アイテムの発動効果と消耗品は使えます。ゾーニャの砂時計を使うと、中断されます。
  - チャネリング中のサモナースペル: バリア・クラリティ・クレンズ・イグゾースト・ゴースト・ヒール・イグナイト・スマイト・フラッシュ・テレポートは使えます。リコールと Hexflash（ルーン「ヘクステックフラッシュネイター」の効果）は使えません。
  - 中断: 死亡と、チャネリングを中断する効果で止まります。
  - スレッシュの W 嘆きの魂灯（Dark Passage）と、味方のタム・ケンチの R 丸呑み（Devour）は、中断せずに使えます。
  - スペルシールドが防ぐのは、1発だけです。
  - ダメージは、弾が当たった時点で計算します。
  - 弾の出る位置: ルシアンの前 35、左右 35 から交互に出ます（最初は右の銃）。
  - W の印の敵に当たると、W の加速が出ます（変更履歴 V13.18「Now properly triggers Ardent Blaze's bonus movement speed again.」）。
  - 変更履歴 V9.14（バグ修正）「Can no longer be interrupted by CC effects while under the effects of Edge of Night, Banshee's Veil, or Morgana's Black Shield.」: ナイト エッジ・バンシー ヴェール・モルガナの E ブラックシールドの効果中は、行動妨害で中断されません。
  - 照合: クールダウンは、欄と下のツールチップの2か所で一致しました。1発の基本値と魔力 15%（V11.17）、攻撃力 25%（V8.6）、ミニオン 2倍（V8.13「Minion damage reduced to 200% from 400%.」）、射程 1200（V6.4）、22発とクリティカル率での増え方（V11.17・V26.01）は、変更履歴と一致しました。
  - 1か所だけ: 3秒、0.75秒、幅 220＋ずれ、弾の速さ 2800。
- **基本ステータス**: 体力 641（＋100/Lv）、マナ 320（＋43）、体力自動回復 3.75（＋0.65）（5秒あたり）、マナ自動回復 7（＋0.8）（5秒あたり）、物理防御 28（＋4.2）、魔法防御 33（＋1.1）、攻撃力 60（＋2.9）、攻撃速度 0.638（追加攻撃速度 ＋2.5%/Lv）、移動速度 335、通常攻撃の射程 500（遠隔）です。
  - そのほか: クリティカルダメージ 200%、攻撃の溜め（Windup%）15%、AS ratio「N/A」（基本の攻撃速度と同じ、という意味）、通常攻撃の弾の速さ 2800、当たり判定の半径（Gameplay radius）65、自動で狙う範囲（Acq. radius）800。
  - リソースはマナです。クラスは Marksman、タグは Mobile・Burst・Physical です。
  - 照合: 攻撃力の成長 2.9（V26.20）、魔法防御 33 と成長 1.1（V26.16）、攻撃速度の成長 2.5%（V26.01）、マナ 320・成長 43・マナ自動回復 7・成長 0.8（V13.1b）、攻撃力 60（V12.12）、体力 641・成長 100・物理防御の成長 4.2（V12.10）、物理防御 28・体力自動回復 3.75（V8.11）、射程 500・移動速度 335（V4.12）は、変更履歴と一致しました。
  - 1か所だけ: 体力自動回復の成長 0.65、攻撃速度 0.638。どちらも DD の champion.json と一致しました（攻撃力の成長だけ違う。「DD との違い」）。
- **値段**: 675 BE / 585 RP です（情報欄「Store price: 675 | 585」。どちらが BE かは、HTML のカテゴリ名「675 BE champion」「585 RP champion」で確かめました）。
- **変更履歴**:
  - V26.20（ステータス）「Attack damage growth increased to 2.9 from 2.5.」
  - V26.19（パッシブ）「Vigilance base damage reduced to 5 from 15.」「Vigilance AD ratio per tick reduced to 15% AD from 20% AD.」
  - V26.19（Q）「Base damage increased to 90 / 130 / 170 / 210 / 250 from 80 / 115 / 150 / 185 / 220.」
  - V26.21〜V26.23: 読めた範囲に変更なし。いちばん新しい見出しは V26.20 です（本体ページと Patch_history ページで同じ）。
  - それより前で、今のプレイに大きく関わる変更:
    - V26.08（E）「Cooldown reduced to 16 / 15.5 / 15 / 14.5 / 14 seconds from 18 / 17 / 16 / 15 / 14.」「Mana cost reduced to 32 / 24 / 16 / 8 / 0 from 40 / 30 / 20 / 10 / 0.」
    - V26.01（Q）「Bonus AD ratio changed to 100% bonus AD at all ranks from 60 / 75 / 90 / 105 / 120%.」（R）「Now increases number of shots by 0% – 100% (based on critical strike chance) of the base number of shots (for a total of 22 – 44 (based on critical strike chance)) instead of by 25% of critical strike chance (for a total of 22 – 47 (based on critical strike chance)).」「New Effect: Number of shots is now additionally increased by 0% – 100% (based on critical strike chance) bonus critical damage.」
    - V13.12（パッシブ）「Removed: No longer gains Vigilance when granted a non-shield buff by an ally.」「New Effect: Now also gains Vigilance when an enemy champion within 1000 units is immobilized.」
  - 2026年のほかの項目: V26.16（ステータス）「Base magic resistance increased to 33 from 30.」「Magic resistance growth reduced to 1.1 from 1.3.」。V26.11 は、バグ修正（「Fixed a bug where his unique high attack animations were failing to play.」）だけです。V26.01 には、攻撃速度の成長（3.3% → 2.5%）と攻撃力の成長（2.9 → 2.5）の変更もあります。攻撃力の成長は、V26.20 で 2.9 に戻りました。

#### wiki: モード別の違い（Map-Specific Differences）
| スキル | 違い（原文） |
|---|---|
| パッシブ | ARAM differences: 記載なし / Swiftplay differences: 記載なし |
| Q | ARAM differences: 記載なし / Swiftplay differences: 記載なし |
| W | ARAM differences: 記載なし / Swiftplay differences: 記載なし |
| E | ARAM differences: 記載なし / Swiftplay differences: 記載なし |
| R | ARAM differences: 記載なし / Swiftplay differences: 記載なし |

- どのスキルにも、モード別の違いが書かれていません。HTML のモードのタブ（`data-title` が ARAM・Swiftplay・Arena・Nexus Blitz・One For All・Ultra Rapid Fire・Ultimate Spellbook の7つ）は、どれも1回ずつで、すべて情報欄の「Special statistics」の中です。HTML に「Map-Specific」「differences」の語はありません。
- 情報欄の ARAM のタブ（Special statistics）の原文: 「Damage Dealt +5%」「Damage Received -5%」「Ability Haste +10」「Tenacity & Slow Resist +20%」。
  - ARAM では、与えるダメージ +5%、受けるダメージ −5%、スキルヘイスト +10、行動妨害耐性とスロウ耐性 +20% です。
- 情報欄の Swiftplay のタブ: 中身が空です（補正の記載なし）。
- ほかのモードのタブは使いません（Arena は空。Nexus Blitz・One For All・Ultimate Spellbook は与ダメージ・被ダメージとも ±0%。Ultra Rapid Fire は与ダメージ −5%・被ダメージ +5%）。
- **ARAM: Mayhem** の記載: 読めた範囲に無し。本体・Patch_history・Strategy の3つの HTML のどれにも、「Mayhem」の語がありません。
  - 参考（このページの記載ではありません）: 別にまとめたメイヘムの調整（`SP\digest\mayhem_overrides.md`。ARAM: Mayhem のページの「List of mode overrides」から）に、ルシアンの行「全般: Special modifiers * Damage dealt changed to 0% from +5%.」があります。
  - 同じファイルが引く ARAM: Mayhem のページの原文は「ARAM: Mayhem features all overrides from regular ARAM plus an additional layer of overrides for specific champions, items, and runes.」です。メイヘムの表で変わるのは、与えるダメージ（+5% → 0%）だけです。受けるダメージ −5%・スキルヘイスト +10・行動妨害耐性とスロウ耐性 +20% には、メイヘムの表で変更の記載がありません。
- **読めた範囲**:
  - 本体ページ（`wikitext\Lucian.txt`）: 1〜2551行（全部）。スキルは 218〜699行、スキンは 701〜1251行、変更履歴は 1253〜2024行です。2026行より後は、Trivia・用語の説明・参考文献です。
  - Patch_history（`wikitext\Lucian_Patch_history.txt`）: 1〜891行（全部）。項目は本体ページの変更履歴と同じで、V26.20〜V3.10a です。
  - Strategy（`wikitext\Lucian_Strategy.txt`）: 1〜225行（全部）。
  - HTML（`dl\wiki\Lucian.html`・`Lucian_Patch_history.html`・`Lucian_Strategy.html`。ファイルの時刻は 2026-12-02 14:55）: モードのタブ、値段、タグ、レベルとクリティカル率で変わる値、R のチャネリングの表、「Mayhem」の有無、最終編集日を確かめました。
  - 本体ページのフッターは「This page was last edited on 12 June 2025, at 16:50.」です。Patch_history は「6 October 2026, at 20:21」です。

#### wiki: Strategy（最終編集 2024-12-16 01:04。アーカイブ）
- バナーの原文: 「Strategy is highly subjective and may become outdated without any notice. Because of this, the League of Legends Wiki has decided to retire strategy pages and would recommend using other platforms (such as YouTube) to find guides.」「This page continues to exist for archive purposes.」
- フッターの原文（HTML）: 「This page was last edited on 16 December 2024, at 01:04.」
- 数値と推奨アイテムは古いので、使いません。今の性能と合う文だけを要約します。メイヘム（ARAM）に関わるものを先に書きます。
- メイヘムに関わる要約:
  - R は、ミニオンの群れを早く片付けるのに使えます（今の R は、ミニオンへのダメージが2倍）。1発が当たるのは最初の敵1体だけです。前にミニオンがいると、後ろのチャンピオンには当たりません（推測）。
  - 逃げるときに、細い通路を渡ってくる敵へ R を撃つと、追い払えます。今の R は、撃ちながら動けます（Trivia に「allows firing backwards while moving」とあります）。
  - R は、W の印の敵に撃ちます。弾が当たると W の加速が出るので、敵の動きに付いていきやすくなります。
  - R の途中で別の方向から捕まったら、R を止めて反撃します（0.75秒たつと、再発動で止められる）。
  - R もスキルなので、使うとパッシブの2回撃ちが付きます。R の後いつまで残るかは、ページに書かれていません。
  - R は、向きを変えられません。敵の R は、横へ動いて弾の向きから外れます。
  - W の印は、集団戦の後始末（逃げる敵を追う）の始めに向きます。味方が印の敵にダメージを与えても、ルシアンが加速します。
  - Q は、対象を選ぶ射程（500）より遠く（1000）まで届きます。ミニオンを撃って、後ろの敵を削れます。敵の Q では、撃たれるミニオンの後ろに立たないようにします。
  - Q で削り、E で位置を変えて、さらに攻めるか、下がります。
  - 瞬間のダメージが強く、長い戦いは得意ではありません（DD の enemytips にも同じ内容）。
  - 2回撃ちで、ライフスティールと命中時効果が2回乗ります。
- そのほかの要約:
  - スキルの合間に、必ず通常攻撃を挟むのが基本です。パッシブの弾が当たると、E のクールダウンが縮みます。
  - 縮む秒数を増やすために E を先に使うことに、こだわりすぎないようにします。
  - 攻撃速度より、攻撃力を上げます（DD の allytips と同じ向き。今の R の弾数は、攻撃速度ではなくクリティカル率で増えます）。
  - 敵としては、E のダッシュを使わせてから、スキルを当てて仕掛けます。
  - W の印で、相手に張り付けます（レオナと組む話の中の文）。
- 推奨アイテムの表（Recommended Items）: サモナーズリフト・Twisted Treeline・Howling Abyss の3つです。文ではないので、照合の数に入れません。勧めとしても使いません。
  - Howling Abyss（ARAM）の表のアイテムが今あるか（DD 16.23.1 の item.json で、purchasable が true、かつハウリングアビス（map 12。`claude_works/data/static/maps.json` の「Howling Abyss」「ARAM map」）が true なら「有り」）:
    - 開始: B. F. ソード（有り）、体力ポーション ×2（有り）
    - 必須（Essential）: インフィニティ エッジ（有り）、スタティック シヴ（有り）、バーサーカー ブーツ（有り）
    - 攻撃（Offensive）: エッセンス リーバー（有り）、ドミニク リガード（有り）、ラピッド ファイアキャノン（有り）
    - 防御（Defensive）: トリニティ フォース（有り）、デス ダンス（有り）、ブラック クリーバー（有り。表の英語名は The Black Cleaver です。今の通常版（ID 3071）の英語名は Black Cleaver です）
    - 状況（Situational）: ルーデン エコー（有り）、ラバドン デスキャップ（有り）、リッチ ベイン（有り）
    - 消耗品: コラプト ポーション（無し。DD で purchasable が false、map 12 も false）、ラース エリクサー（有り）
  - サモナーズリフトと Twisted Treeline の表は、メイヘムに関係しないので、確かめていません。ただし、Bilgewater Cutlass と Warding Totem は、今の通常のアイテム（DD）に同じ英語名がありません（Bilgewater Cutlass は、ID 773144 の別版だけ）。
- **Strategy の文の照合**:
  - 数え方: 本文の1文を、1つと数えます。箇条の語だけの行（Sorcery）も1つです。推奨アイテムの表と、「Works well with」「Struggles against」の見出しは数えません。
  - 分け方: 今のスキルの説明（本体ページ）で裏付けられる文は「合う」です。今の説明や DD と食い違う文と、前提の仕組みやアイテムが今は無い文は「合わない」です。主観、ほかのチャンプとの比べ、ページに書かれていない仕様の文は「確かめられない」です。
  - アイテム・ルーンの名前を挙げる文は、今あるかだけを見ます（DD 16.23.1 の item.json・runesReforged.json）。今あれば「合う（有無だけ）」です。ルシアンの仕様についての主張を含む文は、その主張も照らします。どれも、勧めとしては使いません。
  - Champion Spotlight:
    1. （14行目）「Learn to unleash a barrage of bullets…」: 確かめられない（動画の紹介で、照らす主張がありません）。
    2. （16行目）「…Lucian shines when blasting enemies with Piercing Light and quickly repositioning himself with Relentless Pursuit…」: 合う（Q は直線の物理ダメージ、E はダッシュ。タグに Mobile）。
    3. （16行目）「By tagging enemies with Ardent Blaze and activating The Culling, Lucian gains the speed boost…」: 合う（印の敵へのダメージで加速。R でも出る（V13.18））。
    4. （16行目）「…Lightslinger enables double on-hit procs of life steal, red buff and more…」: 合う（2発目に、ライフスティールと命中時効果が乗る）。
    5. （18行目）「…with sample masteries, tactics and more…」: 確かめられない（1 と同じく、動画の紹介です。中の「masteries」は、手元の DD のファイルにはありません）。
  - Tips:
    6. （106行目）「Marking with Ardent Blaze is a great start to sticking to a clean-up fight.」: 合う（印の敵へのダメージで加速）。
    7. （110行目）「Lucian has strong burst instead of sustained damage…」: 合う（タグに Burst。DD の enemytips「瞬間攻撃力が高いものの継続的な攻撃力は低い」）。
    8. （112行目）「Lucian cannot change the aim of The Culling.」: 合う（R は指定方向に撃つ。DD の allytips「発動してしまうと射撃方向を変更できない」）。
    9. （112行目）「Take advantage of this by sideswiping past his angle.」: 合う（8 と同じ。DD の enemytips「弾に当たらない方向へ逃げよう」）。
    10. （114行目）「Piercing Light's shot is farther than its range…」: 合う（対象の射程 500、光線の長さ 1000）。
  - Playstyle:
    11. （119行目）「…a habit of firing between every ability.」: 合う（どのスキルの後も2回撃ち）。
    12. （119行目）「…Lightslinger that ties into the cooldown of Relentless Pursuit.」: 合う（パッシブの弾で E が縮む）。
    13. （119行目）「…faster than most marksmen.」: 確かめられない（ほかの射手との比べ）。
  - Ability Usage:
    14. （126行目）「Don't try to burst down towers with this…」: 確かめられない（2発目が建物に当たるかは、ページに書かれていません。Vigilance の強化弾は建物に乗る、とだけあります）。
    15. （130行目）「The shot extends farther than its targeting range…」: 合う（10 と同じ）。
    16. （134行目）「…the bonus movement speed that even allies can provide for you.」: 合う（味方のダメージでも加速）。
    17. （136行目）「The cross-section is somewhat reliable, but may need practice…」: 合う（十字の爆発は今もある。「練習が要る」は主観）。
    18. （140行目）「Don't get carried away with trying to use this ability first in order to get the most seconds off.」: 合う（「今の」クールダウンが縮む仕様。原文「current cooldown」）。
    19. （140行目）「A dash goes a long way when it's needed.」: 確かめられない（主観の助言）。
    20. （144行目）「Remember that this ability sets off Lightslinger.」: 合う（パッシブは「After casting an ability」。R の後いつまで残るかは、書かれていません）。
    21. （144行目）「If the enemy catches you at another angle, it's better to stop to retaliate.」: 合う（0.75秒たつと、再発動で止められる）。
    22. （146行目）「Firing at a target affected by the Ardent Blaze mark…」: 合う（R でも W の加速が出る。V13.18）。
    23. （148行目）「Try to aim in a straight line rather than diagonally…」: 確かめられない（ページに記載なし）。
    24. （150行目）「…scare off enemies attempting to cross a choke-point during an escape.」: 合う（撃ちながら動ける。Trivia「allows firing backwards while moving」）。
    25. （152行目）「…quickly clear minion waves when your turret is being sieged…」: 合う（ミニオンに2倍）。後半の「allow it to target enemy champions」は、意味がはっきりしません。
  - Runes:
    26. （157行目）「Lucian is a marksman that depends on basic attacks despite needing to fire abilities.」: 合う（クラスは Marksman。スキルの後の通常攻撃で2回撃ち）。
    27. （157行目）「…without the burst of an assassin, a tree with dueling power…」: 確かめられない（主観。栄華は今もある）。
    28. （159行目）「Lucian can easily trigger Press the Attack with the help of a Lightslinger attack.」: 確かめられない（プレスアタックは今もある。2発目がプレスアタックの回数に入るかは、ページに書かれていません。別の1回に数える、とあるのは電撃・ムラマナ・赤月の刃です）。
    29. （161行目）「Conqueror is a viable option…」: 合う（有無だけ。征服者は今もある）。
    30. （161行目）「It's more of an all-in power spike compared to Lucian's sticky combos…」: 確かめられない（主観の比べ）。
    31. （163行目）「Legend: Alacrity … scales down the timing of Lightslinger…」: 確かめられない（レジェンド: 迅速は今もある。2発目は「after 0.25 seconds」で、攻撃速度で縮むかは書かれていません）。
    32. （165行目）「You could also decide to go Legend: Bloodline…」: 合う（有無だけ。レジェンド: 血脈は今もある）。
    33. （167行目）「Domination as a source of damage is really good…」: 合う（有無だけ。覇道は今もある）。
    34. （167行目）「Despite having decent burst, Lucian isn't really equipped to attain such a goal.」: 確かめられない（主観）。
    35. （167行目）「If your allies are coordinated for this…」: 確かめられない（主観）。
    36. （169行目）「Lucian can electocute much easier than Press the Attack…」: 確かめられない（電撃は今もある。2発目を電撃の別の1回に数えることは、ページにあります。プレスアタックとの比べと「better scaling」は、書かれていません）。
    37. （169行目）「If you're playing aggressively, this keystone is the best fit.」: 合う（有無だけ。電撃）。
    38. （171行目）「Sorcery」: 合う（有無だけ。魔道は今もある）。
    39. （173行目）「Transcendence isn't normally needed if max cooldown reduction is covered…」: 合わない（下の「使わない文」）。
  - Items:
    40. （178行目）「Lightslinger practically cover's Lucian's rate of fire, which eliminates the need for attack speed.」: 合う（DD の allytips「攻撃速度より攻撃力を上げるほうが好ましい」）。
    41. （178行目）「…he works best with stats like Cooldown Reduction and Attack Damage.」: 合わない（下の「使わない文」）。
    42. （180行目）「Given how dangerously Lucian fights, a sustain item would be needed…」: 確かめられない（主観）。
    43. （180行目）「Blade of the Ruined King doesn't have much in raw stats…」: 合う（有無だけ。ルインドキング ブレードは今もある）。
    44. （180行目）「However, the percent health damage would put enough damage to hurt tanks…」: 合う（有無だけ。43 と同じアイテム）。
    45. （182行目）「The Black Cleaver is an ideal item for Lucian's need of damage, cdr…」: 合わない（下の「使わない文」）。
    46. （182行目）「Cleaving is very useful if the enemy actually has armor items…」: 合う（有無だけ。ブラック クリーバーは今もある。物理防御を下げる効果の名前は、今は「Carve」（本体ページの用語の説明と DD））。
    47. （184行目）「Essence Reaver is a lovely item…」: 合う（有無だけ。エッセンス リーバーは今もある）。
    48. （184行目）「If you intend to use Essence Flare, don't try to use The Culling as an execute.」: 合わない（下の「使わない文」）。
    49. （186行目）「Attack Speed items aren't a must-have unless you plan to get Infinity Edge or Stormrazor.」: 合う（有無だけ。インフィニティ エッジとストームレイザーは、DD で今も買える）。
    50. （188行目）「Statikk Shiv … it's very easy to charge up with Lightslinger.」: 確かめられない（スタティック シヴは今もある。2発目が Energized のスタックをためるかは、ページに書かれていません）。
    51. （190行目）「Phantom Dancer is bought for one reason: Divers.」: 合う（有無だけ。ファントム ダンサーは今もある）。
  - Synergies & Counterpicks:
    52. （195行目）「Most of outplaying Lucian in lane centers around baiting out his dash…」: 合う（ダッシュは E だけ。クールダウン 16〜14秒）。
    53. （197行目）「Due of his limited attack range, a longer ranged, better scaling marksman…」: 確かめられない（射程 500 は確か。ほかの射手との比べは、ページにありません）。
    54. （199行目）「A dueling marksman would be able to output more DPS against Lucian.」: 確かめられない（比べ）。
    55. （209行目）「Ardent Blaze's mark allows Lucian to stick to their target as much as Leona does.」: 合う（印で加速。レオナとの比べは主観）。
    56. （209行目）「She's a front-line powerhouse…」: 確かめられない（レオナの話）。
    57. （215行目）「…Vayne's sustained damage adds up in more ways compared to Lucian's burst.」: 確かめられない（ヴェインとの比べ）。
    58. （215行目）「She is also a fantastic dueler…」: 確かめられない（ヴェインの話）。
  - **使わない文**（合わない。理由つき）:
    - 39: 前提の「max cooldown reduction」（クールダウン短縮の上限）が、今の仕組みにありません。今の本体ページでは、クールダウンはスキルヘイストで短くなります（用語の説明「This cooldown time is usually reduced by ability haste.」）。至高（ルーン）は今もあります。
    - 41: 「Cooldown Reduction」というステータスは、今の説明にありません（39 と同じ理由）。攻撃力を上げる向きは、DD の allytips と同じです。
    - 45: 「cdr」が、今の仕組みにありません（39 と同じ理由）。今のブラック クリーバーの説明（DD）は「20 Ability Haste」です。
    - 48: 今のエッセンス リーバーの説明（DD）に、「Essence Flare」がありません（今の効果は「Spellblade」）。
  - **3つの数**: 合う 34（うち、アイテム・ルーンの有無だけを見た文 11）、合わない 4、確かめられない 20（全 58 文）。

#### wiki: DD との違い
- E の射程: DD は 445 です（DD）。wiki は 200〜425（欄「TARGET RANGE: 200 - 425」）です。シートは wiki の値を使います。
- R の射程: DD は 1400 です（DD）。wiki は 1200（中心からの距離）・1140＋ずれ（端からの距離）です。変更履歴 V6.4 に「Range reduced to 1200 from 1400.」があります。DD の値は、V6.4 より前の値と同じです。
- Q の射程: DD の 500 は、wiki の対象を選ぶ射程（TARGET RANGE 500）と同じです。光線の長さ 1000 は、DD の欄にありません。
- 攻撃力の成長: DD の champion.json（`claude_works/data/static/ddragon/16.23.1/en_US/champion.json`。digest の DD のメモではありません）は、`attackdamageperlevel` が 0 です。wiki は 2.9 です（V26.20 で 2.5 → 2.9）。ほかの基本ステータス（体力・マナ・自動回復・物理防御・魔法防御・攻撃力・攻撃速度とそれぞれの成長、移動速度、射程）は一致しました。
- W の爆発の形: DD は「星形に爆発する」です（DD）。wiki は「explodes in a cross pattern」（十字）です。
- W の加速の条件: DD は「印が付いた敵を攻撃すると」です（DD）。wiki は「when he or allied champions damage a marked target」で、味方チャンピオンのダメージでも加速します。DD の説明には、味方による加速と、味方で Vigilance が付くことがありません。
- W の視界: DD は「一時的に可視状態になる」です（DD）。wiki は「granting sight of the area for 1 second」（爆発した場所の視界を 1秒）です。
- パッシブ（Vigilance）: DD は「自身の周囲で敵チャンピオンが移動不能効果を受けると」です（DD）。wiki は「within 1000 units」です。DD は「次の2回の通常攻撃」、wiki は「his next two shots」（最大4発までためられる）です。
- クールダウンとコスト: Q・W・E・R とも、DD と wiki で一致しました。W の射程 900 も一致しました。
- DD の allytips・enemytips と食い違う wiki の記載: 見つからず。

#### 取得できなかった項目（wiki・ルシアン）
- スキルごとの ARAM の違い: 見つからず（どのスキルにも記載なし。HTML のモードのタブは、情報欄の中だけ）。
- スキルごとの Swiftplay の違いと、Swiftplay の補正: 見つからず（情報欄の Swiftplay のタブは空）。
- ARAM: Mayhem の記載: 見つからず（3つの HTML に「Mayhem」の語が無い）。
- パッシブの「3.5秒」にした変更履歴: 見つからず（時間の最後の記録は V4.21 の 3秒）。
- Q の幅「120」にした変更履歴: 見つからず（幅の最後の記録は V3.12 の 100）。
- R の後、パッシブの2回撃ちがいつまで残るか: 見つからず（ページに記載なし）。
- パッシブの2発目が、建物に当たるか・プレスアタックの回数に入るか・スタティック シヴの Energized をためるか: 見つからず（ページに記載なし）。

### あなたの試合: ルシアン（`user_w35.py`）

- 入力
  - processed（12/2 12:08 の build_dataset。468試合）: SR は 12/02 11:57 開始の試合まで、メイヘムは 12/02 00:47 開始の試合まで。
  - processed に無い LCU の試合: なし（12/2 の fetch_lcu は、LoL クライアントが起動していなかったので回していない）
  - あなたのメイヘム（リメイクを除く）: 124試合。
- 勝率は Wilson の95%区間。10試合未満は（参考）。リメイク・Bot・練習・チュートリアルは勝率から除く。
- LCU の試合は、味方への回復・シールドと死亡時間が0、ポジションと challenges の列が空（CLAUDE.md）。ダメージ比率・被ダメ＋軽減の比率・KP は計算した値（dmg_share・tank_share・kp_calc）。
- **ほかのプレイヤーの節は、集計だけ**です（シートにも集計だけを書く。試合ごとの日時・相手の名前は書かない）。

#### ルシアンを使った試合（全キュー。リメイク等も表に残す）
- 0試合（全キュー）

#### メイヘムの同じ試合の同クラスとの比べ（あなたの試合）
- メイヘムで使った試合なし

#### メイヘムで、あなた以外のルシアン（あなたを除く両チーム。リメイクを除いた試合。集計だけ）
- （公開するメタメモでは、相手・味方にいたときのあなたのチームの勝敗と、3人未満の体の内訳・範囲・ビルド・オーグメントは載せていない。シートの担当メモ 6章と同じ決まり。数え方は第34波と同じ）
- **人数と平均**: 8人。ダメージ比率の平均 **23.8%**、被ダメ＋軽減の比率の平均 15.0%（第34波と同じ定義）。
- 内訳: 味方 4人・相手 4人。
- ダメージ比率の範囲: 12.7%〜34.9%（中央値 20.2%）。
- そのルシアンたちの K/D/A の平均: 10.4 / 12.2 / 15.2、デス/10分の平均 8.02。
- 最終ビルドに入っていた人数（8人中。多い順の上位12。消耗品・靴も数えた）: インフィニティ エッジ 6人、エッセンス リーバー 6人、ドミニク リガード 5人、ナヴォリ フリッカーブレード 4人、バーサーカー ブーツ 3人、コレクター 3人、ヴァンパイア セプター 2人、ロング ソード 2人、アイオニア ブーツ 2人、ブラッドサースター 2人、ラスト ウィスパー 2人、ラピッド ファイアキャノン 1人
- うち、心の鋼 0人・ワーモグ アーマー 0人。
- オーグメントを選んでいた人数（8人中。多い順の上位12。勝率は出さない）: ジュエル ガントレット 3人、エーテル武器 2人、神秘の鉄拳 2人、究極再帰 2人、超改造スコープ装着 2人、ジュエル ブレスレット 2人、技巧 1人、スコープ装着 1人、まさにクリティカル 1人、無法者の気概 1人、浸食 1人、改造スコープ装着 1人

#### ルシアンに倒されたデス（deaths の killer がルシアン）
- 全キュー 9回、うちメイヘム 3回（processed の deaths.csv と、タイムラインのある LCU の試合）。キュー別: スイフト 6回、メイヘム 3回

#### 所持
- 未所持（`champions_minimal` の ownership.owned = False。12/02 12:05 の取得）。この週の無料ローテにも入っていない（freeToPlay = False）

### 選択画面の扱いと第34波の点（共通の担当メモ `brief\ctx\_common_w35.md` の行）
- 選択画面の決まり（[遠隔シート](../common/cheatsheet_ranged_26.23.md) 3-1）・買う判断・ビルドの決まりは、引用だけで、変えていません。

| 体 | 届け方（遠隔シート） | arammayhem（データ日 11/29） | 遠隔シート 3-1（11/23） | 攻略シート 6章（11/18） | デッキと値段 | 第34波の点 | ほかのプレイヤー（あなたの試合） |
|---|---|---|---|---|---|---|---|
| ルシアン（`lucian`） | 遠隔・通常攻撃型 | #8 S・52.20%・ピック率 14.79%（Rank Δ 変化なし（表示なし）） | 「**取る**／遠隔・通常攻撃型／ルシアン（無料ローテ）／#8 S・51.94%／6」 | 6章に無い（11/18 は未所持） | 無料ローテ（11/24 に見た週。12/2 12:05 の取得では今週の無料ローテに入っていない）。未所持（675 BE / 585 RP） | ケイトリン・アッシュの6つ（T）: **3/6**（満たす: T2・T4・T6。満たさない: T1 射程（基本 500。伸ばす技なし）、T3 遠くから当てるスキル（射程 1000 以上の技なし）、T5 同じ型のビルド（1/5）） | **人数と平均**: 8人。ダメージ比率の平均 **23.8%**、被ダメ＋軽減の比率の平均 15.0%（第34波と同じ定義）。 |

- **ルシアン**: 今は **S #8**。3-1 では「**取る**」（遠隔・通常攻撃型。3-1 の時点も #8 S）。デッキには、無料ローテ（11/24 に見た週）で入っている。遠隔シート 5章では、**メイヘムだけの購入候補の1位**（675 BE / 585 RP）。

### 取得できなかった項目（第35波・ルシアン）
- arammayhem: 試合数・地域・ランク帯（どのページにも書かれていない）。コアと完成品の表のパッチ（ページに書かれていない。第26〜31波では 26.22 の値のままとみていた）。靴とスタートの表のパッチ。
- オーグメントの効果のうち、上の表で「見つからず」の行。説明文が途中で切れているもの（「the required number of」など）は、サイトの表示のまま。
- wiki で読めなかった値は、上の wiki の節の「取得できなかった項目」にあります。

## 取得の不具合と直し方（第35波）
- arammayhem のオーグメントのページの URL は、名前のケバブ（例: jeweled-bracelet）とは限りませんでした（スタックサウルス・レックスは `stackosaurusrex`。ビルドのページのリンクで確かめて取り直した）。
- オーグメントのページの名前の前に「NEW」が付くもの（スライムタイム）で、名前とレア度が1つずれていました。`aug_w35.py` で「NEW」を外すように直しました（第30波の扱いと同じ）。
- `user_w35.py` の作りかけで、ほかのプレイヤーの勝敗の列名が重なる不具合と、デス/10分の列が participants に無い不具合を直しました（出力には影響なし。直した後に回した）。
- wiki の読み取りの一部（ジリアンなど）に、「ARAM の違いは、メイヘムでもそのまま効く」という書き方があります。これは、wiki の「メイヘムは ARAM の調整を引き継ぐ」という記述からの読みです。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとされるため、シートでは「メイヘムにもかかるかは確かではない」と書きました（上の wiki の節は、エージェントの読み取りのまま）。
- 12/2 15:4x に、利用の上限で、wiki の読み取りのエージェント5つ（スウェイン・ドレイヴン・ビクター・グレイブス・ヴェイン）と書き手2つが途中で止まりました。15:50 のリセットの後、止まったところから続けさせました。スウェイン・ドレイヴン・ビクターの読み取りは、止まる前にファイルを書き終えていて（5つの節がそろっていた）、そのまま使いました（最後の自己確認は済んでいない）。
