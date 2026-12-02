# メタメモ（ヴェインのメイヘム用シート。第35波）

作成日: 2026-12-02

| 項目 | 内容 |
|---|---|
| 目的 | 12/2 の依頼「ブランドとスレッシュとオレリアン・ソルとジリアンとソナとビクターとルシアンとグレイブスとコーキとドレイヴンとヴェインとジンとカイ＝サとスウェインとのmd fileが欲しい」への調査です。12/2 のあなたの回答で、14体ともメイヘム用の1枚だけを作りました（読み手はあなた）。このファイルはヴェインの分です |
| シート | [ヴェイン（メイヘム用）](../mayhem/cheatsheet_vayne_mayhem_26.23.md) |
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
| 2026-12-02 13:11:17 | https://arammayhem.com/build/vayne/ | 200 502,020 |
| 2026-12-02 13:12:20 | https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem?action=raw | 200 68,323 |
| 2026-12-02 13:12:23 | https://wiki.leagueoflegends.com/en-us/Module:ChampionData/data?action=raw | 200 392,299 |
| 2026-12-02 13:12:26 | https://wiki.leagueoflegends.com/en-us/Module:MapChanges/data/aram?action=raw | 200 18,232 |
| 2026-12-02 14:53:40 | https://arammayhem.com/tier-list/ | 200 255,514 |
| 2026-12-02 14:55:40 | https://wiki.leagueoflegends.com/en-us/Vayne | 200 844,276 |
| 2026-12-02 14:55:43 | https://wiki.leagueoflegends.com/en-us/Vayne/Patch_history | 200 331,825 |
| 2026-12-02 14:55:46 | https://wiki.leagueoflegends.com/en-us/Vayne/Strategy | 200 223,305 |
| 2026-12-02 15:05:33 | https://arammayhem.com/augments/siphon/ | 200 103,387 |
| 2026-12-02 15:06:45 | https://arammayhem.com/augments/tap-dancer/ | 200 129,257 |
| 2026-12-02 15:06:47 | https://arammayhem.com/augments/double-tap/ | 200 116,104 |
| 2026-12-02 15:06:50 | https://arammayhem.com/augments/bonk/ | 200 103,276 |
| 2026-12-02 15:06:53 | https://arammayhem.com/augments/flow-of-spirit/ | 200 97,236 |

- 読み取り（第33・34波のスクリプトを、このセッションの作業フォルダに写して使った）
  - arammayhem のビルド: `aram_only.py`（中身は `sites_parse.aram()`）。オーグメント・コンボ欄・スキル・スタート・靴・コア・完成品。
  - arammayhem のオーグメントの説明文: `aug_w35.py`（新しく書いた。「← Back to Augments 名前 レア度 説明 Last updated」の並び）。
  - wiki: `wiki_text.py` で本文をテキストにし、1体に1つのエージェントが読んだ（指示書 `wiki_brief_w35.md`。WebFetch は使っていない）。
  - メイヘムの調整: `mayhem_overrides.py`（ARAM: Mayhem のページの List of mode overrides と、Module:ChampionData の aram の値）。
  - Data Dragon: 第24波の DD のまとめ（16.23.1。`digest\dd\Vayne.md`・`_items.md`）。
  - あなたの試合: `user_w35.py`（user_w30.py を14体に広げた）。ほかのプレイヤーは、リメイクを除いたあなたのメイヘムの試合で数えた（第34波と同じ定義）。processed だけで第34波のシートの値（ほかのプレイヤーの人数・平均、スレッシュ・スウェインのあなたの値）が出ることを、自己テストで確かめた（`digest\user\_selftest.md`）。

## 結果（第35波）

### arammayhem: ティアリスト（データ日の確かめ）
- 12/2 14:53 の取り直し: 「Updated for Patch 26.23 · Data updated: 2026-11-29」。第34波の取得（13:03）の見出しも「Updated for Patch 26.23 · Data updated: 2026-11-29」で、同じでした。
- ヴェイン（Vayne）: Tier S（順位の動きの表示なし）・勝率 50.63%・クラス Marksman（ティアリストのページ）

### arammayhem: ヴェイン（26.23・データ日 2026-11-29。スクリプトで取得）
- **見出し**: S・#23（Rank Δ 変化なし（表示なし））・勝率 50.63%・ピック率 9.67%
- **オーグメント**（ページ上の評価・順位 / 全体の評価・順位 / 出現率）
  - プリズム: 二刀流 A+#9 / S-#22 / 17.68%、超改造スコープ装着 A-#18 / A-#51 / 8.25%、ジャイアント スレイヤー A+#8 / S-#21 / 5.80%、タップダンサー A-#21 / A-#60 / 5.05%、剣を構えよ S+#1 / S#5 / 4.12%、ダブルタップ B#29 / B#87 / 10.19%
  - ゴールド: ボカッ！ A-#21 / A-#54 / 17.74%、改造スコープ装着 A#15 / A+#35 / 14.96%、まだ、ここにいる S-#5 / S#8 / 13.68%、運命の武器 S+#1 / S+#1 / 11.83%、ブーム＆ベース S#4 / S#4 / 10.67%、変質: プリズム S#3 / S+#3 / 9.20%
  - シルバー: 技巧 A+#7 / A+#28 / 11.82%、スピリットフロー A+#10 / A+#36 / 9.57%、影走り S#2 / S-#19 / 9.24%、狂信的 S-#4 / A+#24 / 4.72%、サイフォン A-#16 / A-#58 / 3.86%、スコープ装着 A-#17 / A-#62 / 6.20%
- **コンボ欄**（1件。説明は英語の原文）: Ethereal Weapon（B・Tech）「Q+E stacks W passive. With Dusk and Dawn, a single Q procs the third hit.」
- **スキル**（最大にする順。ピック率 / 勝率）: Q＞E＞W 35.06% / 55.52%、Q＞W＞E 26.94% / 55.97%、W＞Q＞E 14.52% / 56.74%
- **スタート**（ピック率 / 勝率）: ダガー → ヴァンパイア セプター 7.52% / 53.59%
- **靴**: バーサーカー ブーツ 52.44% / 50.83%、マーキュリー ブーツ 5.67% / 50.98%、ロング ソード → ピッケル 3.48% / 52.53%、ロング ソード → ガーディアン ブレード 2.17% / 53.53%、ロング ソード → リカーブ ボウ 1.37% / 52.91%、ロング ソード → リカーブ ボウ 1.12% / 54.27%、スイフトネス ブーツ 0.82% / 53.22%
- **コア上位5**: ルインドキング ブレード → グインソー レイジブレード → テルミヌス（7.56% / 58.19%）、ルインドキング ブレード → グインソー レイジブレード → ウィッツ エンド（4.28% / 56.82%）、ルインドキング ブレード → グインソー レイジブレード → クラーケン スレイヤー（2.96% / 58.56%）、クラーケン スレイヤー → ルインドキング ブレード → グインソー レイジブレード（2.78% / 57.58%）、クラーケン スレイヤー → グインソー レイジブレード → ルインドキング ブレード（1.70% / 57.94%）
- **完成品の上位5**: ルインドキング ブレード（74.22% / 55.82%）、グインソー レイジブレード（53.73% / 56.41%）、クラーケン スレイヤー（33.78% / 55.91%）、テルミヌス（26.36% / 56.99%）、ウィッツ エンド（26.33% / 54.74%）
- **ページの履歴**（Stats history のスナップショット。日付はスナップショットの日。48件のうち 11/10 以降）

| スナップショット | パッチ | Tier・順位 | 勝率 | ピック率 |
|---|---|---|---|---|
| 2026-11-10 | 26.22 | S・#24 | 50.61% | 9.25% |
| 2026-11-12 | 26.22 | S・#24 | 50.63% | 9.29% |
| 2026-11-13 | 26.22 | S・#25 | 50.63% | 9.29% |
| 2026-11-14 | 26.22 | S・#25 | 50.64% | 9.28% |
| 2026-11-15 | 26.22 | S・#26 | 50.64% | 9.27% |
| 2026-11-16 | 26.22 | S・#26 | 50.63% | 9.27% |
| 2026-11-17 | 26.22 | S・#25 | 50.64% | 9.27% |
| 2026-11-18 | 26.22 | S・#25 | 50.67% | 9.29% |
| 2026-11-19 | 26.22 | S・#26 | 50.67% | 9.29% |
| 2026-11-20 | 26.22 | S・#24 | 50.68% | 9.38% |
| 2026-11-21 | 26.23 | S・#23 | 50.57% | 9.77% |
| 2026-11-23 | 26.23 | S・#22 | 50.50% | 9.84% |
| 2026-11-24 | 26.23 | S・#22 | 50.46% | 9.87% |
| 2026-11-25 | 26.23 | S・#22 | 50.49% | 9.84% |
| 2026-11-27 | 26.23 | S・#23 | 50.57% | 9.75% |
| 2026-11-28 | 26.23 | S・#23 | 50.59% | 9.72% |
| 2026-11-29 | 26.23 | S・#23 | 50.61% | 9.69% |
| 2026-11-30 | 26.23 | S・#23 | 50.63% | 9.67% |
- スナップショットの日付は、データ日の翌日とみられます（第30波と同じ見方。推測）。

### arammayhem: オーグメントの効果（ヴェインのページに出た18個）
- 出どころ: 第35波（今回取った説明文）、第34波（オーグメントの8ページ。12/2 13時台）、第30波（12ページ。11/30）、第3波（[メタメモ](meta_notes_26.23.md)の「### オーグメントの効果（arammayhem の説明文）」。全体の Tier・順位は 11/19 時点）。どれも英語の説明文のまま（第3波の表は、その表の書き方のまま）。
- オーグメントの勝率は載せない（Riot の開発者ポリシー）。

| レア度 | 日本語名 | 英語名 | ページ上の評価・順位 / 全体の評価・順位 / 出現率 | 説明文（出どころ） |
|---|---|---|---|---|
| プリズム | 二刀流 | Dual Wield | A+#9 / S-#22 / 17.68% | Your basic attacks launch a bolt at the target that fires after a 0.225-second delay on-attack, deals 40% of the triggering attack's pre-mitigation damage, and applies on-hit effects at 40% effectiveness. Additionally, increase your total attack speed by 20%.（第34波。更新 Nov 30, 2026） |
| プリズム | 超改造スコープ装着 | Scopiest Weapons | A-#18 / A-#51 / 8.25% | Gain 250/150 bonus attack range.（第34波。更新 Nov 30, 2026） |
| プリズム | ジャイアント スレイヤー | Giant Slayer | A+#8 / S-#21 / 5.8% | Become tiny, reducing your size by 75% and gaining 30% bonus movement speed. Additionally, deal 10;15;25;30 bonus damage against enemy champions with greater size than you.（第34波。更新 Nov 30, 2026） |
| プリズム | タップダンサー | Tap Dancer | A-#21 / A-#60 / 5.05% | Basic attacks on-hit against enemy champions and minions grant 10 bonus movement speed, lasting for 5 seconds, refreshing on subsequent triggers, and stacking infinitely. Additionally, gain bonus attack speed equal to 10% total movement speed.（第35波。サイトの全体 B+ #137・ピック率 11.33%・更新 Nov 30, 2026） |
| プリズム | 剣を構えよ | Draw Your Sword | S+#1 / S#5 / 4.12% | 第3波の表（下） |
| プリズム | ダブルタップ | Double Tap | B#29 / B#87 / 10.19% | Basic attacks that critically strike apply on-hit effects an additional time. Additionally, gain 25% critical strike chance.（第35波。サイトの全体 B- #185・ピック率 13.24%・更新 Nov 30, 2026） |
| ゴールド | ボカッ！ | BONK! | A-#21 / A-#54 / 17.74% | Attacks and Abilities empowered by your chosen ability deal additional damage to the target and nearby enemies.（第35波。サイトの全体 A- #117・ピック率 7.89%・更新 Nov 30, 2026） |
| ゴールド | 改造スコープ装着 | Scopier Weapons | A#15 / A+#35 / 14.96% | Gain 200/100 bonus attack range.（第34波。更新 Nov 30, 2026） |
| ゴールド | まだ、ここにいる | Still Here | S-#5 / S#8 / 13.68% | 第3波の表（下） |
| ゴールド | 運命の武器 | Weapon of Destiny | S+#1 / S+#1 / 11.83% | 第3波の表（下） |
| ゴールド | ブーム＆ベース | The Boom and the Bass | S#4 / S#4 / 10.67% | 第3波の表（下） |
| ゴールド | 変質: プリズム | Transmute: Prismatic | S#3 / S+#3 / 9.2% | 第3波の表（下） |
| シルバー | 技巧 | Deft | A+#7 / A+#28 / 11.82% | 第3波の表（下） |
| シルバー | スピリットフロー | Flow of Spirit | A+#10 / A+#36 / 9.57% | Using a specific ability grants you stacking Attack Speed.（第35波。サイトの全体 A #73・ピック率 14.64%・更新 Nov 30, 2026） |
| シルバー | 影走り | Shadow Runner | S#2 / S-#19 / 9.24% | 第3波の表（下） |
| シルバー | 狂信的 | Zealot | S-#4 / A+#24 / 4.72% | 第3波の表（下） |
| シルバー | サイフォン | Siphon | A-#16 / A-#58 / 3.86% | Damaging enemy champions with your chosen ability heals you.（第35波。サイトの全体 A- #130・ピック率 14.56%・更新 Nov 30, 2026） |
| シルバー | スコープ装着 | Scoped Weapons | A-#17 / A-#62 / 6.2% | Gain 75/50 bonus attack range.（第34波。更新 Nov 30, 2026） |

**第3波の表から写した行**（行をそのまま。全体の Tier・順位は 11/19 時点）

| 日本語名 | 英語名 | レア度 | 全体 Tier・順位 | 効果（原文） | 変更 |
|---|---|---|---|---|---|
| 剣を構えよ | Draw Your Sword | プリズム | S+ #5 | Become melee, modifying your attack range to 200 units. Additionally, gain 30% bonus attack damage, 25% bonus attack speed, 30% bonus health, 25% bonus movement speed, and 20% life steal. These bonuses are increased by 0 to 30. This augment is only available for ranged champions. |  |
| まだ、ここにいる | Still Here | ゴールド | S+ #6 | Gain Attack Speed and Lifesteal based on your missing Health. Gain Attack Speed and Lifesteal based on your missing Health. Do not deliberately stay at low Health; burst damage can still kill you. |  |
| 運命の武器 | Weapon of Destiny | ゴールド | S+ #1 | The first Legendary Item you buy gets stronger stats with every takedown. | 26.22 弱体化 |
| ブーム＆ベース | The Boom and the Bass | ゴールド | S+ #4 | After casting an Ability, your next Attack within 6 seconds is faster, deals magic damage On-Hit, and grants you Move Speed decaying over 2 seconds. | 26.23 弱体化 |
| 変質: プリズム | Transmute: Prismatic | ゴールド | S+ #3 | Gain one random Prismatic augment, excluding the other two offerings in your current assortment. |  |
| 技巧 | Deft | シルバー | A+ #47 | Grants 60% bonus attack speed. |  |
| 影走り | Shadow Runner | シルバー | S- #30 | After dashing, blinking, or exiting stealth, gain 300 bonus movement speed for 2 seconds. |  |
| 狂信的 | Zealot | シルバー | S- #38 | Gain 35% (+ 5% per 100 AP) bonus attack speed and 25% (+ 5% per 100 AP) critical strike chance. |  |

**同じ節の「wiki で補った数値」から写したもの**

| オーグメント | wiki の値 | arammayhem の説明文との違い |
|---|---|---|
| まだ、ここにいる | 減った体力に応じて、攻撃速度 0〜200%、ライフスティール 0〜35% | 説明文は数値なし |

### arammayhem: コンボ欄
- Ethereal Weapon（B・Tech）: 「Q+E stacks W passive. With Dusk and Dawn, a single Q procs the third hit.」
- コンボ欄にだけ出るオーグメント（エーテル武器。このチャンプのページの表に無いので、ページ上の評価と出現率は無い）の効果: 第3波の表の行: | エーテル武器 | Ethereal Weapon | ゴールド | S #19 | Your abilities apply on-hit effects (1 second cooldown per target). |  |

### メイヘムの調整（wiki。第34波の保存（12/2 13:12）を使い回した）
- 出典: [ARAM: Mayhem](https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem) の「List of mode overrides」と、Module:ChampionData の aram の値（`mayhem_overrides.py`）。
- メイヘムの調整＝ARAM の調整に、メイヘムの上乗せを重ねたもの。メイヘムの表の「changed to X from Y」の Y は ARAM の値（X がメイヘムでの値）。

| チャンプ | ARAM の調整（Module の aram） | メイヘムの表（原文） | wiki の Last changed（Module） |
|---|---|---|---|
| ヴェイン（Vayne） | 与えるダメージ ±0%、受けるダメージ −5% | 全般: Special modifiers * Damage dealt changed to 0% from +5%. * Damage received changed to 0% from -5%. | V26.20 |
- wiki のページの編集者の注記（原文）: 「In the table below, assume the fork date of the in-game table to be 25.17, per the latest observations」。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとみられ、今の ARAM の値と同じとは限りません（第30波と同じ）。
- 同じページの「Health relic」の行（原文の要約）: 範囲の回復は、減った体力の22%（通常は16%）。マナの回復も、減ったマナの22%（通常は16%）（第30波と同じ）。

### wiki: ARAM の調整の元のデータ（Module:MapChanges/data/aram。第34波の保存）
- Vayne の行は見つからず（このモジュールに、このチャンプのスキルごとの ARAM の調整の行が無い）。

### Data Dragon 16.23.1: スキル説明とヒント（第24波の DD のまとめ）

#### ヴェイン（Vayne・id Vayne・key 67）

- 称号: ナイトハンター / タグ: Marksman, Assassin / 難易度: 8 / リソース: マナ
- P ナイトハンター（Night Hunter）: 敵チャンピオンに向かって移動する時、移動速度が増加する。
- Q タンブル（Tumble）: CD 6/5/4/3/2 / 射程 300 / コスト 30 / 指定方向に前転して移動し、次の攻撃の準備をする。次の通常攻撃が追加ダメージを与える。
- W シルバーボルト（Silver Bolts）: CD 0 / 射程 750 / コスト 0 / 邪悪な存在が嫌う銀の矢を、クロスボウにつがえる。同じ対象に通常攻撃またはスキルを3回連続で命中させると、対象の最大体力に比例する追加確定ダメージが発生する。
- E パニッシュメント（Condemn）: CD 20/18/16/14/12 / 射程 550 / コスト 90 / 背中に担いだ特大クロスボウを構え、指定対象に巨大な矢を撃ち込む。矢を受けたユニットはノックバックされダメージを受ける。ノックバック中に対象が地形に衝突した場合は、追加のダメージが発生し、スタン状態になる。
- R ファイナルアワー（Final Hour）: CD 100/85/70 / 射程 （使わない: DD の値が 1） / コスト 80 / 敵を殲滅すべく特大クロスボウを構え、攻撃力が増加する。効果時間中は「タンブル」発動時にインビジブル状態になり、「タンブル」のクールダウンが短縮される。また、「ナイトハンター」の移動速度増加量が上昇する。
- allytips（味方向け）:
  - 「タンブル」は使い道の多い便利なスキルだ。ただし、壁をすり抜けることはできないので注意しよう。
  - 「パニッシュメント」で敵を壁にたたきつけると、スタンさせることができる。戦闘を有利に進めるため活用しよう。追ってくる敵をはじいて逃げるのにも使えるだろう。
  - 集団戦で真っ先に飛び出すと危険！ チームメイトが火蓋を切るのを待ってから参戦しよう。
- enemytips（敵向け）:
  - ヴェインは防御力が低い。チャンスを逃さずにダメージを与えて、自由に動けない状況をつくろう。
  - ヴェインに壁際に追い込まれると「パニッシュメント」で壁に叩きつけてスタンさせられてしまう。気をつけよう。

### Data Dragon 16.23.1: アイテムの説明（ヴェインの表と、あなたの最終ビルド、ほかのプレイヤーの最終ビルドに出たもの。SR の行）
- 出典: 第24波の DD のまとめ（`_items.md`。HTML を除いた説明）。値が空になっている所は、DD の説明文に数値が入っていないものです。

- **ルインドキング ブレード**（Blade of The Ruined King・3153・3200G）: 攻撃力40 攻撃速度25% ライフ スティール10% ミストエッジ 通常攻撃が敵の現在体力の一定割合にあたる追加物理ダメージ 通常攻撃時効果を与える。 引き裂く影 チャンピオンに3回通常攻撃を行うと、対象に1秒間、30%のスロウ効果を与える。
- **グインソー レイジブレード**（Guinsoo's Rageblade・3124・3000G）: 攻撃力30 魔力30 攻撃速度25% 激憤 通常攻撃が30の追加魔法ダメージ通常攻撃時効果を与える。 シージングストライク 通常攻撃を行うと4秒間、攻撃速度が8%増加する(最大4回スタック)。 スタックが最大の間は、通常攻撃3回ごとに通常攻撃時効果を2回適用する。
- **テルミヌス**（Terminus・3302・3000G）: 攻撃力30 攻撃速度35% シャドウ 通常攻撃が0の追加魔法ダメージ 通常攻撃時効果を与える。 ジャクスタポジション チャンピオンに対する通常攻撃時に、通常攻撃時効果を「ライト」と「ダーク」の間で切り替える。「ライト」の通常攻撃は物理防御と魔法防御を5秒間増加させる。「ダーク」の通常攻撃は、物理防御貫通と魔法防御貫通を5秒間10%増加させる。
- **ウィッツ エンド**（Wit's End・3091・2800G）: 攻撃速度50% 魔法防御45 行動妨害耐性20% フレイ 通常攻撃が追加魔法ダメージ 通常攻撃時効果を与える。
- **クラーケン スレイヤー**（Kraken Slayer・6672・3000G）: 攻撃力45 攻撃速度40% 移動速度4% 打倒 通常攻撃が3回ごとに追加物理ダメージ 通常攻撃時効果を与える。このダメージは減少体力に応じて増加する。
- **バーサーカー ブーツ**（Berserker's Greaves・3006・1100G）: 攻撃速度30% 移動速度45
- **マーキュリー ブーツ**（Mercury's Treads・3111・1250G）: 魔法防御20 移動速度45 行動妨害耐性30%
- **ロング ソード**（Long Sword・1036・350G）: 攻撃力10
- **ピッケル**（Pickaxe・1037・875G）: 攻撃力25
- **ガーディアン ブレード**（Guardian's Blade・3177・950G）: 攻撃力30 体力150 スキルヘイスト15
- **リカーブ ボウ**（Recurve Bow・1043・700G）: 攻撃速度15% 刺傷 通常攻撃が15の追加物理ダメージ通常攻撃時効果を与える。
- **スイフトネス ブーツ**（Boots of Swiftness・3009・1000G）: 移動速度55 俊足 スロウ効果が25%低下する。
- **ダガー**（Dagger・1042・250G）: 攻撃速度10%
- **ヴァンパイア セプター**（Vampiric Scepter・1053・900G）: 攻撃力15 ライフ スティール7%
- **スタティック シヴ**（Statikk Shiv・3087・3000G）: 攻撃力45 魔力45 攻撃速度30% 移動速度4% エレクトロスパーク エネルギー充填状態の通常攻撃で連鎖する電撃を放ち、周囲の対象に通常攻撃時効果を付与し、魔法ダメージを与える。 エレクトロショック 通常攻撃時にエネルギー充填のスタックが追加で増加する。
- **ナヴォリ フリッカーブレード**（Navori Flickerblade・6675・2650G）: 攻撃速度40% クリティカル率25% 移動速度4% 至上 通常攻撃でアルティメット以外のスキルの残りクールダウンが15%短縮する。
- **コレクター**（The Collector・6676・3000G）: 攻撃力50 脅威10 クリティカル率25% 死 体力が5%未満のチャンピオンにとどめを刺す。 税金 チャンピオンをキルした際、25の追加ゴールドを獲得する。
- **ルナーン ハリケーン**（Runaan's Hurricane・3085・2650G）: 攻撃速度40% クリティカル率25% 移動速度5% 連撃の風 炎の矢を放ち、対象の近くにいる敵2体を追加で攻撃する。 矢はそれぞれ、の物理ダメージと通常攻撃時効果を与える。
- **インフィニティ エッジ**（Infinity Edge・3031・3500G）: 攻撃力75 クリティカル率25% クリティカルダメージ30%
- **イモータル シールドボウ**（Immortal Shieldbow・6673・3000G）: 攻撃力55 クリティカル率25% ライフライン ダメージを受け、そのダメージにより体力が最大値の30%未満になる場合、3秒間シールドを得る。

**材料（Data Dragon 16.23.1 の item.json の `from`。コアに出た完成品）**

- ルインドキング ブレード（3,200G） ＝ ヴァンパイア セプター ＋ リカーブ ボウ ＋ ピッケル
- グインソー レイジブレード（3,000G） ＝ 増魔の書 ＋ リカーブ ボウ ＋ ピッケル
- テルミヌス（3,000G） ＝ ハースバウンド アックス ＋ リカーブ ボウ
- ウィッツ エンド（2,800G） ＝ リカーブ ボウ ＋ ネガトロン クローク ＋ リカーブ ボウ
- クラーケン スレイヤー（3,000G） ＝ レクトリクス ＋ ハースバウンド アックス ＋ リカーブ ボウ

### wiki: ヴェイン（エージェントの読み取り。`research\vayne_wiki.md` をそのまま入れた）
#### wiki: ヴェインのスキル（情報欄の「Last changed」は V26.20）
- **パッシブ**（Night Hunter・ナイトハンター）:
  - 欄の値: EFFECT RADIUS 2000（Centered range。吹き出しは「Enemy champion check」）。照準「Passive」、対象「Self」。
  - 移動速度: 近くの見えている敵チャンピオンの方を向いているとき、+30 です。原文「Vayne gains 30 bonus movement speed while facing a nearby visible enemy champion」。
  - R 中: +90 です（「increased to 90 while under the effects of Final Hour」）。R の説明では「tripled bonus movement speed」（30×3＝90）です。
  - 照合: +30 は、詳しい説明と変更履歴 V14.5「Bonus movement speed reduced to 30 from 45.」の2か所で一致します。+90 は、P の説明と R の説明（3倍）の2か所で一致します。
  - 続く時間: 敵チャンピオンが見えなくなってから2秒、増えたままです。原文「The bonus movement speed persists for 2 seconds after Vayne loses sight of an enemy champion.」（1か所だけ）。
  - 範囲 2000 も1か所だけです。
  - 向きの条件: 敵の方を向いているときだけです（「while facing」）。逃げる向きでは増えません。
- **Q**（Tumble・タンブル）:
  - 欄の値: コスト 30 マナ。CD 6/5/4/3/2 秒。詠唱なし（「none」）。距離 300（吹き出し「Dash distance」）。速さ 500 + 移動速度の100%（吹き出し「Dash speed」）。
  - 照合: コストは、欄と V26.20「Mana cost reduced to 30 at all ranks from 46 / 42 / 38 / 34 / 30.」の2か所と DD で一致します。CD は、欄と V14.5「Cooldown increased to 6 / 5 / 4 / 3 / 2 seconds」の2か所と DD で一致します。
  - 照合: 距離 300 はページ内1か所だけで、DD の射程 300 と一致します。速さは1か所だけです。
  - CD の始まり: 欄の CD の吹き出しは「Starts post-effect」（効果の後に始まる）です。V5.14 に「Cooldown start changed to when Vayne attacks from upon hitting a target.」とあります。
  - 動き: 指定した向きへ、決まった距離をダッシュします。地形は越えません。原文「dashes a fixed distance in the target direction, though not through terrain」。用語欄「Dash」も、地形を越えないダッシュの例に Tumble を挙げています。
  - 次の通常攻撃: 3秒以内の次の通常攻撃が強くなります。攻撃モーションは止められなくなり（Uncancellable windup）、追加の物理ダメージが乗ります。原文「empowers her next basic attack within 3 seconds to have an uncancellable windup and deal bonus physical damage」。
  - 照合: 3秒は、詳しい説明と V13.6「Duration reduced to 3 seconds from 7.」で一致します。止められないモーションは、V14.2 の「New Effect」と一致します。
  - 追加ダメージ: 75/85/95/105/115% AD（+50% AP）の物理ダメージです。照合: V13.6「AD ratio increased to 75 / 85 / 95 / 105 / 115% AD」、V13.10「Damage now scales with 50% AP.」と一致します。
  - 通常攻撃のリセット: Q は通常攻撃のタイマーを戻します（「Tumble resets Vayne's basic attack timer.」）。ただし、Q の動きが終わるまで攻撃できません（注）。
  - ダメージの種類: 通常攻撃の部分は、通常攻撃のダメージとスキルのダメージの両方です。追加ダメージは、スキルのダメージです（注）。V11.21 に「Now trigger spell effects when dealing damage.」とあります。
  - 回復: 追加ダメージにもライフスティールが乗ります（注「The bonus damage applies life steal.」）。キットに、ほかの回復とシールドはありません。
  - 仕様: いつも Quick cast で撃ちます（注）。照準は「Direction」、対象は「Self」です。
  - 仕様: Q のダッシュ中に R を使えます。ダッシュ中は透明になりません（注）。
  - 防がれ方: パリィで防がれます。Grounded（移動スキルを封じる効果）の間は使えません。ノックダウンで止まります（Counters 欄）。
  - Arena の違い（使いません）: 係数 50/60/70/80/90% AD。
- **W**（Silver Bolts・シルバーボルト）:
  - 欄の値: CD・コスト・射程の欄はありません（パッシブ。照準「Passive」、対象「Enemies」）。
  - スタックを付けるもの: 通常攻撃（on-hit）と E です。原文「Vayne's basic attacks on-hit and Condemn apply a stack of Silver Bolts」。要約の文も同じです（2か所）。
  - スタックの時間: 3.5秒です。付け直すと時間が戻ります（「for 3.5 seconds, refreshing on subsequent applications」。1か所だけ）。
  - スタックが消える条件: 別の敵を攻撃すると消えます（「expiring upon attacking a new enemy」。要約と詳しい説明の2か所）。
  - 3スタック目: 3つ目で全部を消費して、追加の確定ダメージを与えます。原文「The third stack consumes them all to deal bonus true damage, with a minimum threshold.」
  - 確定ダメージ: 対象の最大体力の 4/5.5/7/8.5/10% です。照合: V26.17「Health ratio reduced to 4 / 5.5 / 7 / 8.5 / 10% of target's maximum health」と一致します。
  - 最低値: 40/55/70/85/100 です。照合: V26.17「Minimum true damage reduced to 40 / 55 / 70 / 85 / 100」と一致します。
  - 係数: 攻撃力と魔力の係数はありません（最大体力の割合と最低値だけです）。
  - モンスター: 140/155/170/185/200 です（V25.17 と一致）。
  - 防がれ方: スペルシールドでは防がれません（「Spell shield: Not Blocked」。V1.0.0.120「Removed: Third stack being blocked by spell shields.」）。パリィでは防がれます。ダメージの種類は Proc・True です。
  - 仕様: 建物とワード（W が効かない相手）に攻撃を替えても、スタックは消えません（注）。
  - 仕様: ルナーン ハリケーン の追加の矢では、スタックは付きません（「Silver Bolts do not apply to additional targets with Runaan's Hurricane.」）。
  - 仕様: 相手がステイシス中でも、スタックを消費できます（「The stacks can be consumed even if the target is in stasis.」）。
  - 仕様（変更履歴）: 目くらまし中の攻撃では、スタックは付きません（V1.0.0.122「Bug Fix: Stacks still applying if Vayne is blinded.」）。E でスタックが付かない不具合は、November 17th Hotfix で直りました。
  - Q と E とスタック（arammayhem のコンボ欄の件）: Q そのものは、スタックを付けません。Q の後の強化された通常攻撃は通常攻撃なので、on-hit で1つ付きます（Q「empowers her next basic attack」と W「basic attacks on-hit」から）。E は1つ付けます。Q の強化攻撃と E で2つ、もう1回の通常攻撃で3つ目です。
  - コンボ欄の条件: `research\vayne_sites.md` では、この行はオーグメント エーテル武器（Ethereal Weapon）の行です。エーテル武器でスタックの付き方が変わるか、黄昏と暁 で「a single Q procs the third hit」になるかは、wiki に記載なし。
  - Arena の違い（使いません）: 最大体力の 4/4.5/5/5.5/6%。
- **E**（Condemn・パニッシュメント）:
  - 欄の値: コスト 90 マナ。CD 20/18/16/14/12 秒。詠唱 0.25秒。射程 550（TARGET RANGE。Edge range）。速さ 2200（吹き出し「Missile speed」）・2000（吹き出し「Knockback speed」）。
  - 照合: CD は、欄とページ下の E の吹き出し（「COOLDOWN: 20 / 18 / 16 / 14 / 12」）の2か所と DD で一致します。射程 550 は、欄と V3.10「Cast range being longer than intended (650 instead of the intended 550)」の2か所と DD で一致します。
  - 照合: コスト 90 と詠唱 0.25秒と速さは、ページ内1か所だけです。コストは DD と一致します。
  - ノックバック: 当たった敵を 475 押します。地形は越えません（「knocks them back 475 units, though not through terrain」。1か所だけ）。
  - 押す向き: ヴェインから見て向こう側です（注「The spell indicator for this ability also displays the direction for the knock back relative to Vayne's position.」）。向きは詠唱の終わりに決まります。詠唱中にフラッシュで角度を作れます（注）。
  - ダメージ: 50/85/120/155/190（+50% 増加攻撃力）の物理ダメージです。照合: 基本値は V7.22「Base damage increased to 50 / 85 / 120 / 155 / 190」と一致します。係数は1か所だけです。
  - 壁に当たったとき: 追加で 75/127.5/180/232.5/285（+75% 増加攻撃力）の物理ダメージと、スタン 1.5秒です。合計は 125/212.5/300/387.5/475（+125% 増加攻撃力）です。
  - 照合: 壁の追加ダメージは、V9.15「Collision damage increased to 150% from 100%.」（基本の1.5倍）と合います（計算: 50×1.5＝75、50%×1.5＝75%）。合計は足し算で一致します。スタン 1.5秒は1か所だけです。
  - スタンの注: スタンは壁にぶつかった時から始まります。原文「Condemn's stun duration starts when Vayne's target collides with a wall (they can be immobilized for up to 2 seconds depending on displacement duration based on distance traveled).」最大2秒は、押される時間とスタンを合わせた値です。
  - ダメージの時: E のダメージは、当たった瞬間に入ります（V9.15「Now deals Condemn's damage instantly, instead of after the knockback.」）。
  - 会心の表示: 壁の追加ダメージは、数字が会心の形で出ます。見た目だけです（吹き出し「Cosmetic critical strike」、V3.14「Damage text uses critical strike format when target collides with a wall.」）。
  - 作られた地形: プレイヤーが作った地形でもスタンします（注「Condemn can interact with player-generated terrain.」）。V4.16 の例は、アニビアの アイスウォール、アジールの 皇帝の分砂嶺、ジャーヴァンⅣの 決戦場、トランドルの 氷冷の柱 です。
  - 取り消し: 詠唱中に相手が対象にできなくなる・死ぬ・離れすぎる・見えなくなると、取り消されます。CD もコストもかかりません（注）。
  - 失敗: 詠唱中にヴェインがサプレッションを受けると、矢は出ません（注。wiki の印は「(unexpected)」）。
  - 解除: 相手がノックバックを解除（Cleanse）すると、押される動きも早く終わります（注）。
  - ミニオンの注意を引きます（「Minion Aggro: Drawn」。V8.2「Now draws nearby minion aggro when targeting an enemy champion.」）。
  - 防がれ方: スペルシールドと、投射物を止める効果で防がれます（Counters 欄）。
  - 照準: 「Unit」（対象を指定）です。射程の外なら、近づいてから撃ちます（「Walk in range of the target unit to cast」）。
  - W のスタック: E は W のスタックを1つ付けます（W の節）。
  - Map-Specific Differences の欄はありません。
- **R**（Final Hour・ファイナルアワー）:
  - 欄の値: コスト 80 マナ。CD 100/85/70 秒（吹き出し「Starts on-cast」。使った時から CD）。詠唱なし。照準「Auto」、対象「Self」。射程の欄はありません。
  - 照合: CD は、欄とページ下の R の吹き出しの2か所、V3.10「Cooldown increased to 100 / 85 / 70 seconds from 70.」、DD で一致します。コスト 80 はページ内1か所だけで、DD と一致します。
  - 効果時間: 8/10/12 秒です（1か所だけ）。
  - 増加攻撃力: 35/50/65 です。照合: V14.22「Attack damage increased to 35 / 50 / 65 from 25 / 40 / 55.」と一致します。
  - P の強化: R 中は、P の移動速度が3倍（+90）です（P の節）。
  - Q の強化（CD）: R 中は、Q の CD が 30/40/50% 短くなります。照合: V9.10「Tumble cooldown reduction reduced to 30 / 40 / 50% from 50% at all ranks.」と一致します。例: Q ランク5（2秒）と R ランク3（50%）で1秒です（計算）。
  - Q の強化（透明）: R 中に Q を使うと、1秒の透明（Invisibility）になります。照合: V1.0.0.132「Tumble stealth duration reduced to 1 second from 1.5.」と一致します。
  - 透明が切れる条件: 攻撃するか、スキルを使うと、すぐに切れます（「Attacking or casting abilities ends the stealth immediately.」）。通常攻撃は、モーションの始めで切れます（注「Using a basic attack breaks the stealth at the start of the attack windup.」）。
  - 透明の見え方: 透明になるとき、Q の見た目は敵にも見えます（注「Tumble's visual effects can be seen by enemies upon Vayne becoming invisible.」）。透明は True Sight で見えます（用語欄「Invisible units become visible only when affected by True Sight.」）。
  - 延長: ダメージを与えてから3秒以内に、その敵チャンピオンがテイクダウンされると、4秒延びます。延びるのは、もとの時間までです。原文「Scoring an enemy champion takedown within 3 seconds of damaging them will extend Final Hour's duration by 4 seconds, up to its original duration.」照合: V7.19 の「New Effect」と一致します。
  - 見た目: R 中は、モーションと通常攻撃の矢が少し変わります（注）。
  - 仕様: Q のダッシュ中にも使えます（Q の注）。
  - Arena の違い（使いません）: 増加攻撃力 10/20/30。
- **基本ステータス**:
  - 体力 580（+98）です。照合: V26.17「Base health increased to 580 from 550.」「Health growth reduced to 98 from 103.」と一致します。
  - 体力回復 5.5（+0.4）です。照合: V26.20 と一致します。
  - マナ 232（+35）です。照合: V12.22（232）、V3.03（35）と一致します。マナ回復は 7（+0.4）です。
  - 物理防御 23（+4.6）です。照合: V8.11（23）、V12.10（4.6）と一致します。
  - 魔法防御 33（+1.1）です。照合: V26.16「Base magic resistance increased to 33 from 30.」「Magic resistance growth reduced to 1.1 from 1.3.」と一致します。
  - 攻撃力 60（+2.35）です。照合: V8.11（60）、V12.22（2.35）と一致します。
  - 移動速度 330 です。照合: V1.0.0.152 と一致します。
  - 通常攻撃の射程 550 です。照合: V1.0.0.118b「Attack range reduced to 550 from 555.」と一致します。Acq. radius は 575 です。
  - 攻撃速度: 基本 0.658。増加攻撃速度の成長 +2.8%（V26.17「Attack speed growth reduced to 2.8% from 3.3%.」と一致）。攻撃モーション 17.544%。会心ダメージ 200%。通常攻撃の弾速 2000。当たり判定の半径（Gameplay radius）65。
  - AS ratio の食い違い: 情報欄は「N/A」（基本値 0.658 と同じ、の意味）です。Module:ChampionData（`championdata_raw.lua`）も as_ratio 0.658 です。V26.17 は「Attack speed ratio increased to 0.67 from 0.658.」です。V26.20 に AS ratio の変更はありません。どちらが今の値かは、確かめられません。
  - 情報欄: 発売 2011-05-10。クラス Marksman（旧分類 Marksman・Assassin）。タグ「Hypercarry」「Stealth」「Physical」。ロール Bottom。リソースはマナ。遠隔。適応型は Physical。Style は「Exclusively uses basic attacks.」です。Last changed は V26.20（Module の changes も V26.20）です。
  - 情報欄の目安: Damage 3、Toughness 1、Control 2、Mobility 2、Utility 1 です（「This champion has a difficulty rating of 2.」）。
  - モード別（情報欄の Special statistics。タブ名は HTML で確認）: ARAM は「Damage Dealt +0%」「Damage Received -5%」です。Swiftplay のタブは空です（次の節）。
- **値段**: 1575 BE / 790 RP（HTML のリンク先「Category:1575 BE champion」「Category:790 RP champion」。Module の be・rp も同じ）
- **変更履歴**:
  - V26.23・V26.22・V26.21: 読めた範囲に変更なし。
  - V26.20: 「Base health regeneration increased to 5.5 from 4.」「Health regeneration growth reduced to 0.4 from 0.5.」「Tumble: Mana cost reduced to 30 at all ranks from 46 / 42 / 38 / 34 / 30.」
  - V26.19: 読めた範囲に変更なし。
  - 注: パッチ履歴のページの最終編集は 2026-10-06 20:22 です（HTML のフッター）。
  - それより前の大きな変更1: V26.17。W の弱体化「Health ratio reduced to 4 / 5.5 / 7 / 8.5 / 10% of target's maximum health from 6 / 7 / 8 / 9 / 10%.」「Minimum true damage reduced to 40 / 55 / 70 / 85 / 100 from 50 / 65 / 80 / 95 / 110.」です。同じ版で、体力 550→580、体力の成長 103→98、AS ratio 0.658→0.67、攻撃速度の成長 3.3→2.8%、Q のコスト 30→46/42/38/34/30（V26.20 で 30 に戻りました）。
  - それより前の大きな変更2: V14.5。P「Bonus movement speed reduced to 30 from 45.」、Q「Cooldown increased to 6 / 5 / 4 / 3 / 2 seconds from 4 / 3.5 / 3 / 2.5 / 2.」です。
  - それより前の大きな変更3: V14.22。R「Attack damage increased to 35 / 50 / 65 from 25 / 40 / 55.」です。
  - 参考: V13.6 で、Q の強化の時間が 7→3秒、係数が 60〜80%→75〜115% AD になりました（Strategy の照合で使います）。

#### wiki: モード別の違い（Map-Specific Differences）
| スキル | 違い（原文） |
|---|---|
| パッシブ | ARAM differences: 記載なし / Swiftplay differences: 記載なし（P には Map-Specific Differences の欄がありません） |
| Q | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena の違いだけです。使いません） |
| W | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena の違いだけです。使いません） |
| E | ARAM differences: 記載なし / Swiftplay differences: 記載なし（E には Map-Specific Differences の欄がありません） |
| R | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena の違いだけです。使いません） |
| 基本ステータス（情報欄の Special statistics） | ARAM: 「Damage Dealt +0%」「Damage Received -5%」 / Swiftplay: タブはありますが、中身は空です（Arena・Nexus Blitz・One For All・Ultra Rapid Fire・Ultimate Spellbook のタブもあります。使いません） |

- 注: HTML の `data-title="Map-Specific Differences "` は3件（Q・W・R）です。中のタブは、どれも「Arena differences」だけです。`data-title="ARAM"` と `data-title="Swiftplay"` は、情報欄の Special statistics の2件だけです。
- 補足の照合: `championdata_raw.lua` のヴェインの aram は、dmg_dealt 1、dmg_taken 0.95 です。情報欄の ARAM（+0%・−5%）と一致します。swift の項目はありません（Swiftplay のタブが空なのと合います）。
- 補足の照合: `mapchanges_aram_raw.lua` に、ヴェインの行はありません（「vayne」で0件）。スキルの ARAM の違いが無いことと合います。
- メイヘムの表との関係: `digest\mayhem_overrides.md`（ARAM: Mayhem のページ）のヴェインは、「Damage dealt changed to 0% from +5%.」「Damage received changed to 0% from -5%.」です。メイヘムでは、与えるダメージと受けるダメージの調整が、どちらも 0% です。
- 食い違い: メイヘムの表の「from +5%」（ARAM の与えるダメージ）は、チャンプのページの ARAM のタブ（+0%）と Module（dmg_dealt 1）に合いません。受けるダメージの「from -5%」は合います。
- **ARAM: Mayhem** の記載: 読めた範囲に無し（3つのテキストと元の HTML 3つで、「Mayhem」「KIWI」は0件）。
- **読めた範囲**:
  - Vayne.txt: 1〜2470行（全部）。Patch history 節（1271〜1931行）は、Vayne_Patch_history.txt の16〜676行と同じ661行です（diff で確認）。照合では1か所と数えました。
  - Vayne_Patch_history.txt: 1〜787行（全部）。
  - Vayne_Strategy.txt: 1〜198行（全部）。
  - `digest\dd\Vayne.md`: 1〜15行（全部）。`digest\mayhem_overrides.md`: 1〜25行（全部）。
  - Vayne.html は、Grep と抜き出しで補いました。Special statistics のタブ名と中身（142〜163行）、Map-Specific Differences の3つのタブ（267〜273行・310〜316行・388〜394行）、スキルの欄の吹き出し（「Enemy champion check」「Starts post-effect」「Dash distance」「Dash speed」「Missile speed」「Knockback speed」「Cosmetic critical strike」「(unexpected)」「Starts on-cast」）、値段のカテゴリ、難易度と Style、最終編集日（2025-12-25 10:25）、「Mayhem」「KIWI」「ARAM」「Swiftplay」の検索です。
  - Vayne_Patch_history.html: 最終編集日と検索だけです。Vayne_Strategy.html: 最終編集日、廃止のバナー、本文の無い見出し、動画の埋め込み、検索です。
  - 照合のために読んだもの: `dl\wiki\championdata_raw.lua`（11202〜11288行。ヴェイン）、`dl\wiki\mapchanges_aram_raw.lua`（「vayne」の検索だけ）、`dl\wiki\aram_mayhem_raw.txt`（1094〜1100行。ヴェインの行）、`dl\_fetch_log.tsv`（ヴェインの行）、DD 16.23.1 の item.json（ROOT の `claude_works\data\static\ddragon\16.23.1\en_US\`）、`maps.json`・`queues.json`、`names_en_ja.tsv`、`digest\dd\` のほかのチャンプのスキル名（Brand・Chogath・JarvanIV・Anivia・Azir・Veigar・Trundle・Malphite・Nautilus・DrMundo・Teemo・Warwick・Malzahar・Ryze・LeeSin）。
  - `research\vayne_sites.md` は、コンボ欄の1行（7行目）だけを読みました（arammayhem のサイトは読んでいません）。

#### wiki: Strategy（最終編集 2024-12-16 01:06。アーカイブ）
- アーカイブです。冒頭に「the League of Legends Wiki has decided to retire strategy pages」「This page continues to exist for archive purposes.」とあります。
- 最終編集日は、元の HTML のフッター「This page was last edited on 16 December 2024, at 01:06.」で見つけました。
- 中身は、最終編集日より古いです。Q の「7 seconds」は、V5.22（6→7秒）から V13.6（7→3秒）までの値です。ドラクサー ダスクブレード の「Blackout」や Twisted Treeline の表もあります。
- 下の要約は、照合で「合う」とした文だけから作りました。数値は使いません。全104文のうち、合う 29、合わない 10、確かめられない 65 です（この節の最後）。
- Tips の6文（L58〜L68）は、DD の allytips・enemytips とほぼ同じ内容です。
- 立ち回り（ヴェイン側）:
  - 集団戦では、先に飛び込みません。味方が仕掛けるのを待ちます（L62）。
  - E は、敵を壁に当ててスタンさせ、確実に倒すのに使います（L60）。
  - E は、追ってくる敵を押し返して、逃げるのにも使えます（L60）。
  - E は、ヴェインから見て向こう側へ敵を押します。Q で敵の後ろに回ってから E を撃つと、敵を味方やタワーの方へ押せます（L87・L109）。
  - 逃げる敵に E を撃つと、かえって逃がすことがあります。押した先で、自分か味方が攻められる位置から撃ちます（L105）。
  - Q やフラッシュで位置を変えて、E の角度を作ります（L107）。
  - 壁の多い狭い場所ほど、E のスタンが決まりやすいです（L111・L189。元は SR のジャングルの話）。
  - 通常攻撃 → Q（の強化攻撃）→ E の順で、W の3回目を速く出せます（L79）。
  - このコンボはマナが重いので、使う場面を選びます（L79）。
  - いちばん大きいダメージは、W の3回目と Q の追加ダメージを、同じ1発に乗せたときです（L75）。
  - W の3回目は、通常攻撃を当てて溜めます。攻撃速度が大事です（L169）。
  - 狙いを替えると、W のスタックは消えます。集団戦で狙いを散らされると、3回目が減ります（L181）。
  - P の移動速度は、敵の方を向いているときだけです（L89）。
  - P で敵を追って、W の3回目を狙えます（L77）。
  - R で P の移動速度が増え、逃げる敵を捕まえやすくなります（L89・L91）。
  - Q はダッシュなので、スキルショットを避けられます。遅れて当たる範囲のスキル（チョ＝ガスの ラプチャー、ブランドの 烈火の柱）も避けられます（L85）。
  - Q は壁を越えられません（L58）。
  - 戦いの最中でも、R の後の Q で透明になり、敵を惑わせて逃げられます（L99）。
  - 透明になった後は、走っていた向きを変えるか、別の道を選びます（L99）。
  - ただし透明は短いので、逃げの手段としては弱いです（L101）。
  - E のダメージは会心になりません（L129）。
  - 相手のシールドは、W の割合の計算に入りません。シールドは、W の確定ダメージを吸います（L177）。
- 相手から見たヴェイン:
  - ヴェインは柔らかいです。圧をかけると、慎重に動かざるを得ません（L66）。
  - 壁際で、ヴェインに E を当てさせないようにします（L68）。
- 中身が無かった節: 「Champion Spotlight」は動画の埋め込みだけです（読んでいません）。「Runes Usage」は見出しだけです。Recommended Items の Twisted Treeline と Howling Abyss（ARAM のマップ）の表は、Starting の枠だけで、アイテムがありません。
- **Strategy の文の照合**（合う／合わない（理由）／確かめられない）
  - 決め方: 「合う」は、文の主な主張が、今のチャンプのページ（スキルの説明・欄・注・用語欄・情報欄・変更履歴）で裏付けられる文です。仕組みに沿った使い方の助言も「合う」です。「合わない」は、今の値・仕組みと食い違う文です（古い数値、直された不具合、今は無いアイテム）。強さと相性の評価、相手チャンプやアイテムの性能、ページに無い仕様が主な主張の文は「確かめられない」です。合う部分は理由に書きます。
  - アイテムの文: DD 16.23.1 の item.json で、アイテムがあるか（4桁の id の maps の 11＝SR・12＝ハウリング・アビス、purchasable）だけを見ます。今は無いアイテムが前提なら「合わない」、あるアイテムの性能の話は「確かめられない」です。勧めとしては使いません。
  - 数え方: 本文の1文ずつです（ピリオドで区切ります。L147・L149 の「1.」「2.」は番号なので区切りません）。数えないもの: 冒頭の引用（「Some things must remain buried.」）、廃止のバナー、見出し、Recommended Items の表（下に別に書きます）、References です。L の数字は Vayne_Strategy.txt の行です。全104文です。
  - **合う（29文）**:
    1. L58「Tumble has many uses, but it cannot pass over walls.」— Q「though not through terrain」と合います（DD の allytips も同じ）。
    2. L60「Condemn can be used to both pin targets to walls to ensure kills, or to escape a pursuer.」— ノックバック 475 と、壁でのスタン 1.5秒と合います。
    3. L62「Don't go in first on large teamfights.」— 情報欄の Toughness 1 と合います（DD の allytips も同じ）。
    4. L62「Wait for your team to initiate.」— 合う 3 と同じ根拠です。
    5. L66「Vayne is fragile - turn up the pressure on her and she will be forced to play cautiously.」— Toughness 1 と合います（DD の enemytips「ヴェインは防御力が低い」）。
    6. L68「Deny Vayne the opportunity to pin you against walls.」— E の壁でのスタンと合います。
    7. L75「For best burst damage try combining the third hit from Silver Bolts and the bonus damage from Tumble in the same attack.」— Q の後の強化攻撃も通常攻撃なので、on-hit で W のスタックが付きます。
    8. L77「Because of Vayne's Night Hunter, it is fairly easy to chase down champions for the third hit, ...」— P（敵に向かうとき +30）と合います。後半（ブーツを買う前のレーンの相手）は SR の話です。+30 は V14.5 で 45 から下がりました。
    9. L79「Try an autoattack > Q > E combo for a fast and relatively safe proc of Silver Bolts.」— 通常攻撃（1つ目）→ Q の強化攻撃（2つ目）→ E（3つ目）で、W の「basic attacks on-hit and Condemn」と合います。Q は通常攻撃のタイマーを戻します。
    10. L79「This combo is very mana heavy so be selective when using it.」— Q 30＋E 90＝120 マナで、1レベルのマナ 232 の約半分です（計算）。E のコストは、ヴェインのスキルでいちばん高いです。
    11. L85「Tumble can be used to dodge skillshot abilities.」— Q は決まった距離 300 のダッシュです。
    12. L85「Tumble is also effective at dodging delayed damage abilities like Rupture or Pillar of Flame.」— 合う 11 と同じ根拠です（チョ＝ガスの ラプチャー、ブランドの 烈火の柱。相手のスキルの値はこのページにありません）。
    13. L87「If you're fighting near an allied turret, try to Tumble behind the opponent and then Condemn them into your turret's range.」— E は、ヴェインから見た向きに押します（注）。
    14. L87「This can also be done to push an enemy towards your team.」— 合う 13 と同じです。
    15. L89「Don't forget that Night Hunter only works facing the enemy and with that combined with your ultimate makes it very hard for the enemy to escape you.」— P「while facing」と、R 中の3倍と合います。
    16. L91「Activating Final Hour to triple the bonus movement speed from Night Hunter is an effective way to catch escaping enemies.」— R「tripled bonus movement speed」と合います。
    17. L99「You can escape in the midst of a battle by using Final Hour and Tumble to stealth and confuse the enemy.」— R 中の Q で透明（1秒）と合います。
    18. L99「It is recommended to change direction than the one you were running in or to choose an alternate route.」— 透明になるときの Q の見た目は、敵に見えます（注）。
    19. L101「Final Hour in conjunction with Tumble only gives stealth for 1 second, which doesn't make for a very good escape.」— 1秒と合います（V1.0.0.132）。
    20. L105「Using Condemn on a retreating enemy may help them escape.」— E は、向こう側へ 475 押します。
    21. L105「Be sure to position Vayne where the knock back effect will let your team or yourself engage on the enemy.」— 合う 20 と同じです。
    22. L107「Tumble or Flash can help with positioning yourself for a successful Condemn.」— 注「Vayne may use Flash during the cast time to create a better angle.」と合います。
    23. L109「Condemn could also be used when Vayne loops to the back of the target and knocks them towards allies.」— 合う 13 と同じです。
    24. L111「Using Condemn in jungle fights can be much more effective than in lane fights due to the tight spaces making it easy to land the second effect and stunning an opponent.」— 壁に当たるとスタンする仕組みと合います（ジャングルは SR の話）。
    25. L129「Remember that critical hits don't proc on Condemn's damage.」— E は Ability damage です。壁の追加ダメージの会心の表示は、見た目だけです（吹き出し「Cosmetic critical strike」）。
    26. L169「Her Silver Bolts procs rely on her attack speed.」— スタックは、通常攻撃の on-hit（と E）で付きます。
    27. L177「Vayne's Silver Bolts do not account for shields when calculating the percent of maximum HP so abilities such as Granite Shield and Titan's Wrath are extremely strong against her.」— W は「of target's maximum health」です。確定ダメージはシールドで減ります（用語欄「Mitigated by: Damage shields」）。「extremely strong」（マルファイトの グラナイトシールド、ノーチラスの 大海の激憤）は確かめられません。
    28. L181「Battling her only in teamfights forces her to switch targets, resulting in fewer Silver Bolts procs.」— スタックは「expiring upon attacking a new enemy」と合います。
    29. L189「It's recommended not to fight Vayne in the jungle as there are more walls for her to stun with Condemn.」— 合う 24 と同じ根拠です。
  - **合わない（10文。使わない文）**:
    1. L93（2文目）「...Tumble doesn't go on cooldown until you actually attack an enemy which essentially adds 7 seconds of cooldown ...」— 「7 seconds」が古いです。今の強化の時間は3秒です（V13.6「Duration reduced to 3 seconds from 7.」）。前半の「P は逃げる向きでは増えない」と、CD が効果の後に始まる点（欄の吹き出し「Starts post-effect」、V5.14）は今も合います。
    2. L97「Tumble can cross impassable terrain such as the small ledge near dragon pit if you position correctly.」— 今の Q は「though not through terrain」です。V6.20 に「Bug Fix: Vayne being able to go through some walls.」があります。ドラゴンの穴は SR の地形です。
    3. L125「Since all of Vayne's damage is physical, it is a good idea to buy armor penetration items like Lord Dominik's Regards or Mortal Reminder ...」— 前提が今のページと合いません。W の3回目は確定ダメージ（True）です。アイテム（ドミニク リガード 3036、モータル リマインダー 3033）は今もあります。
    4. L137「Building Stinger first grants her added CDR for Tumble and attack speed to more easily farm and proc Silver Bolts.」— スティンガー は、DD 16.23.1 の4桁の id にありません（SR とハウリング・アビスの通常の店にありません）。
    5. L145「Duskblade of Draktharr has great synergy with Vayne since Final Hour's stealth duration is long enough to trigger the item's Nightstalker passive.」— ドラクサー ダスクブレード は、今は買えません（DD 16.23.1: 6691 は「purchasable: false」で、マップ 11・12 にありません）。
    6. L147「1. Since Vayne is a ranged champion, the NIGHTSTALKER passive will deal reduced damage and won't proc it's slow.」— 合わない 5 と同じです。
    7. L147「However, the lethality Duskblade of Draktharr provides will still help Vayne deal additional damage even to tanks.」— 合わない 5 と同じです。
    8. L149「2. Tumble can not be utilized as an atuo-attack reset since it interrupts her stealth duration too early to gain the extra damage.」— ダスクブレードの追加ダメージが前提です（合わない 5 と同じ）。
    9. L151「It's better to buy Duskblade of Draktharr late-game when the opposing team will have more Control Ward across the map.」— 合わない 5 と同じです。
    10. L151「Vayne can disable these wards thanks to the Blackout passive.」— ダスクブレードの古い効果です（合わない 5 と同じ）。
  - **確かめられない（65文）**:
    1. L81「Remember that the full combo is not necessarily required to harass effectively.」— レーンでの削りの評価です。
    2. L81「Zoning with a tick of Silver Bolts may be more effective than getting all three ticks.」— 評価です（スタックが 3.5秒で切れる点は合います）。
    3. L83「This may be a useful tactic to use in lane due to Vayne's low health pool and poor defenses.」— SR のレーンの話です。体力が低いかは、比べる相手がページにありません（体力は V26.17 で 580 に上がりました）。
    4. L93（1文目）「Do not overestimate Vayne's mobility.」— 評価です（情報欄の Mobility は 2）。
    5. L95「Tumble cannot cross most wall terrain (though it can cross Cataclysm, Crystallize, Event Horizon or Pillar of Ice).」— 前半は合います。かっこの中（ジャーヴァンⅣの 決戦場、アニビアの アイスウォール、ベイガーの イベントホライズン、トランドルの 氷冷の柱 を越えられる）は、ページにありません。
    6. L101「Because she is squishy, it is highly recommended to opt for more defensive summoner spells, such as Heal, Cleanse, or Barrier.」— サモナースペル（ヒール・クレンズ・バリア）の勧めは、ページにありません（柔らかさは Toughness 1 と合います）。
    7. L101「Flash is very desirable.」— 評価です（E の詠唱中にフラッシュで角度を作れる、という注はあります）。
    8. L101「These summoner spells can also assist in chases.」— ページにありません。
    9. L103「Condemn will stun the target if it hits a wall, turret, inhibitor or Nexus, as well as work with Cataclysm, Crystallize, and other player-created terrain.」— 作られた地形は合います（注、V4.16）。タワー・インヒビター・ネクサスでスタンするかは、ページにありません。
    10. L117「Blade of the Ruined King is considered to be a core item in every Vayne build ...」— アイテムの評価です。ルインドキング ブレード は今もあります（3153。マップ 11・12）。
    11. L117「Once Vayne has this item, she can 1v1 almost every champion, no matter how tanky that champion is.」— 評価です。
    12. L119「In addition, Vayne can easily compensate the lack of raw AD of this item, due to Final Hour's temporary AD boost.」— R の増加攻撃力は合います。アイテムの性能は、ページにありません。
    13. L121「Berserker's Greaves is an especially good choice as the attack speed is beneficial for proc-ing Silver Bolts.」— バーサーカー ブーツ は今もあります（3006）。攻撃速度でスタックが早く溜まる点は、合う 26 と同じく合います。
    14. L123「Purchasing Mercury's Treads as an alternative is a good idea when facing teams with a wide range of crowd control abilities.」— マーキュリー ブーツ は今もあります（3111）。
    15. L125「The synergy with Silver Bolts makes it great for taking out tanks.」— アイテムとの相性の評価です。
    16. L127「Youmuu's Ghostblade is a viable option for even more mobility ...」— 妖夢の霊剣 は今もあります（3142）。
    17. L127「It is less of a DPS item, and more of a burst item ...」— アイテムの性能です。
    18. L129「Infinity Edge provides a substantial boost to Vayne's damage output from auto attacks.」— インフィニティ エッジ は今もあります（3031）。
    19. L129「Unlike other ADCs, however, it is recommended to not rush this item, as Blade of the Ruined King is a better rush.」— 買う順の評価です。
    20. L131「The Bloodthirster provides much needed lifesteal to aid her survivability and scales with her Tumble and Condemn.」— ブラッドサースター は今もあります（3072。英語名は今は「Bloodthirster」）。Q（AD の係数とライフスティール）と E（増加攻撃力の係数）の部分は合います。
    21. L131「It can be used to complement Blade of the Ruined King as a lifesteal item, giving Vayne insane amounts of dueling potential.」— 評価です。
    22. L131「However, it is not recommended to replace Blade of the Ruined King ...」— 評価です。
    23. L131「While as a complement, Vayne has to sacrifice one of the items on her core build, which may hurt her overall damage.」— 評価です。
    24. L133「Death's Dance presents a better alternative due to its damage delay passive and the cooldown reduction.」— デス ダンス は今もあります（6333）。アイテムの性能は、ページにありません。
    25. L135「Phantom Dancer's attack speed and critical strike chance synergize well with Silver Bolts ...」— ファントム ダンサー は今もあります（3046）。
    26. L135「It also provides Vayne with a lot of dueling power because of its damage reduction, ...」— アイテムの性能です。
    27. L137「Building Sheen or Trinity Force can add some significant burst to Tumble.」— シーン（3057）と トリニティ フォース（3078）は今もあります。
    28. L137「Starting with Phage provides much needed survivability ...」— ファージ は今もあります（3044）。
    29. L139「Do take note when building Sheen that Vayne has one of the lowest base AD in the game, ...」— 基本の攻撃力は 60 です。ほかのチャンプとの比較は、ページにありません。
    30. L141「Due to Silver Bolts, one can build Vayne fairly tanky with just a Blade of the Ruined King as her damage item.」— W のダメージに攻撃力の係数が無い点（最大体力の割合と最低値だけ）は合います。装備の勧めは確かめられません。
    31. L141「By using items like Frozen Mallet, Randuin's Omen, and Banshee's Veil, Vayne becomes surprisingly tanky while still dealing a lot of damage.」— ランデュイン オーメン（3143）と バンシー ヴェール（3102）は今もあります。フローズン マレット は、4桁の id（4014）が「purchasable: false」です。ただし、3つ並べた例の1つで、文の前提ではありません（合わない 4 のスティンガーは、文の前提です）。
    32. L141「This build is not recommended most of time because ...」— 評価です。
    33. L141「Also, Vayne does significantly less damage with a tanky build - ...」— 評価です。
    34. L143「Essence Reaver works well as a situational item ...」— エッセンス リーバー は今もあります（3508）。
    35. L155「Choosing someone such as Miss Fortune or Caitlyn who have strong early games can easily deny Vayne from farming ...」— 相性と SR のレーンの話です（ミス・フォーチュン、ケイトリン）。
    36. L155「Avoid pushing the lane as Vayne's Tumble makes her an exceptional farmer under turret, and has strong chasing potential.」— SR のレーンの評価です。
    37. L157「Vayne's entire kit is focused on dueling and chasing, ...」— 評価です。
    38. L159「Once Vayne obtains Final Hour at level 6, her dueling potential increases exponentially ...」— 評価です（R を取れるレベルは、このページにありません）。
    39. L159「The Attack Damage and movement speed boosts are huge given how early in the game it is and stealth detection is much harder to afford earlier on.」— R の攻撃力と P の3倍は合います。「huge」は評価です。
    40. L159「Respect her presence at level 6 ...」— 評価です。
    41. L161「Vayne is one of the most powerful duelists in the game ...」— 評価です（タグに「Hypercarry」はあります）。
    42. L161「It is critical to keep her early and mid game crippled.」— 評価です。
    43. L163「Marksmen are usually easy prey to one-burst-wonder assassins, especially Zed and LeBlanc.」— ほかのチャンプの話です（ゼド、ルブラン）。
    44. L163「Vayne is by far not in this category, ...」— 評価です（R の透明、E のノックバックとスタン、Q のライフスティールの部分は合います）。
    45. L165「Lee Sin's kit provides extreme stealth detection and Cripple shuts down Vayne's mobility.」— 相手の性能です（リー・シンの 縛脚）。
    46. L165「With the correct build, Lee Sin can usually one-shot Vayne late game.」— 評価です。
    47. L167「Silver Bolts is not that hard to counteract contrary to popular belief.」— 評価です。
    48. L169「Champions with attack speed slows such as Malphite and Nunu can mitigate ...」— 相手の性能です（マルファイト、ヌヌ＆ウィルンプ）。
    49. L171「Malphite tends to stack armor to synergize with his Brutal Strikes and his Unstoppable Force has a cast and AoE range that outrange Tumble and Condemn.」— 相手の性能です（Brutal Strikes（日本語名見つからず）、アンストッパブル・フォース）。Q 300・E 550 は合います。
    50. L171「Vayne's relatively high movement speed from Night Hunter and Final Hour also become her undoing thanks to Seismic Shard's movement speed steal.」— 相手の性能です（サイズミックシャード）。
    51. L173「Frozen Heart is extremely detrimental to Vayne because ...」— フローズン ハート は今もあります（3110）。アイテムの性能です。魔法ダメージが無い点は合います（Q・E・通常攻撃は物理、W は確定）。
    52. L173「This item is arguably a better option in dealing with Vayne, as it does not provide HP, thus making Silver Bolts less effective.」— W が最大体力の割合である点は合います。アイテムの性能は確かめられません。
    53. L175「Randuin's Omen is especially useful against Vayne as one proc of slow will cripple her true damage and mobility.」— ランデュイン オーメン は今もあります（3143）。今の効果は、ページにありません。
    54. L175「Because Vayne relies on her mobility in order to survive in team fights due to her short range, ...」— 射程は 550 です。短いかは、比べる相手がページにありません。
    55. L175「As such, even building an early Warden's Mail will have noticeable effects against her.」— ワーデン メイル は今もあります（3082）。
    56. L175「Come mid-late game, Randuin's crit reduction will reduce Vayne's damage output even further as critical strikes are an important part of her damage.」— アイテムの性能と評価です。
    57. L179「The same case goes for lifesteal and high health regeneration; ...」— 評価です。
    58. L183「Teemo can completely shutdown Vayne's true damage output with the help of Blinding Dart, especially by surprising her with Guerrilla Warfare.」— 相手の性能です（ティーモの 目つぶしダーツ・やぶからヨードル）。目くらまし中はスタックが付かない点（V1.0.0.122）は合います。
    59. L183「This is even more useful if Vayne's Condemn is recently used due to its fairly long cooldown.」— 確かめられない 58 の続きです。E の CD（20〜12秒）が Q（6〜2秒）より長い点は合います。
    60. L185「Mages with targeted burst damage/crowd controls such as LeBlanc or Ryze can easily dispatch Vayne ...」— 相性の文です（ルブラン、ライズ）。
    61. L185「Targeted abilities that apply targeted hard crowd control such as Warwick's Infinite Duress and Malzahar's Nether Grasp ...」— 相手の性能です（ワーウィックの 絶狼牙連撃、マルザハールの ネザーグラスプ）。
    62. L187「Ryze is especially effective because Frozen Heart is a core item in his build and his Rune Prison shuts down Vayne's mobility and Tumble, ...」— 相手の性能です（ライズの ルーンプリズン）。R 中の透明は Q の発動で得る点は合います。
    63. L191「Taking a Control Ward with you is useful against Final Hour as her stealth will be useless, ...」— 透明が True Sight で見える点（用語欄）は合います。コントロール ワード は今もあります（2055）が、マップ 11 だけで、マップ 12 では買えません（DD）。
    64. L191「Oracle Lens also helps detect Vayne albeit to a lesser extent.」— オラクル レンズ は今もあります（3364。マップ 11 だけ）。
    65. L193「Vayne can be a very powerful top laner against tanks, ...」— SR のロールの話です（情報欄のロールは Bottom。Module の external_positions に Top があります）。
  - **3つの数**: 合う 29・合わない 10・確かめられない 65（計104文）。
- **Recommended Items の表**（文ではないので、3つの数に入れません。DD 16.23.1 の item.json の4桁の id で、有無だけを見ました。勧めとしては使いません）:
  - Summoner's Rift の表（20種類。体力ポーションは2回出ます）: 今もあるのは18種類です。ドラン ブレード（1055）、体力ポーション（2003）、ジール（3086）、ブーツ（1001）、ルインドキング ブレード（3153）、バーサーカー ブーツ（3006）、ファントム ダンサー（3046）、ラピッド ファイアキャノン（3094）、ドミニク リガード（3036）、モータル リマインダー（3033）、マーキュリアル シミター（3139）、デス ダンス（6333）、インフィニティ エッジ（3031）、エッセンス リーバー（3508）、詰め替えポーション（2031）、コントロール ワード（2055）、ラース エリクサー（2140）、ファーサイト オルタレーション（3363）です。
  - マップ 12（ハウリング・アビス。queues.json でメイヘムのマップ）で買えないもの: コントロール ワード（マップ 11 だけ）です。ほかの17種類は、マップ 12 でも買えます。
  - 名前の違い: 「Boots of Speed」は、4桁の id では「Boots」（ブーツ、1001）です。
  - 無いもの1: Warding Totem（日本語名見つからず）。DD 16.23.1 に、この名前はありません。今のトリンケットは ステルス ワード（3340）です。
  - 無いもの2: ビルジウォーター カトラス（Bilgewater Cutlass）。4桁の id にありません。3144 は、今は 偵察兵のパチンコ です。
  - 77 で始まる id: ビルジウォーター カトラス（773144）・スティンガー（773101）・フローズン マレット（773022）は、77 で始まる別の id の版が、DD の maps でマップ 12 と 453 に付いています。説明は古い形です（例: スティンガー の「Cooldown Reduction」）。どのモード用かは、確かめられません。（あなた）のメイヘムの試合の最終装備（participants.csv の item_ids_final）に、77 で始まる id は0件です。
  - Twisted Treeline の表と Howling Abyss の表: Starting の枠だけで、アイテムがありません。

#### wiki: DD との違い
- **W の射程**: DD は 750 です。wiki の W（パッシブ）に、射程の欄はありません。DD の CD 0・コスト 0 も、wiki には欄がありません。
- **W のスタックを付けるもの**: DD は「同じ対象に通常攻撃またはスキルを3回連続で命中させると」です。wiki は「basic attacks on-hit and Condemn」で、スキルは E だけです。シートは wiki を使います。
- **R の射程**: DD は 1 です（digest の注は「使わない」）。wiki には射程の欄がありません（照準「Auto」、対象「Self」）。
- **難易度**: DD は 8 です。wiki は「difficulty rating of 2」（HTML）で、Module も difficulty 2 です。尺度が違うとみられます（推測）。
- **P の条件**: DD は「敵チャンピオンに向かって移動する時」です。wiki は「while facing a nearby visible enemy champion」（範囲 2000、見えている相手）です。矛盾はしません。
- **一致したもの**: Q（CD 6/5/4/3/2・射程 300・コスト 30）、E（CD 20/18/16/14/12・射程 550・コスト 90）、R（CD 100/85/70・コスト 80）は、wiki と一致します。
- **DD に無い値**: P の +30・+90、Q の3秒と止められないモーション、W の 3.5秒・割合・最低値、E の 475・1.5秒、R の効果時間・増加攻撃力・延長は、DD の説明にありません。

#### 取得できなかった項目（wiki・ヴェイン）
- ARAM と Swiftplay のスキルの違い: どのスキルにも記載なし（Map-Specific Differences は、Q・W・R の Arena だけです）。
- ARAM: Mayhem の記載: 無し。
- AS ratio: 情報欄と Module は 0.658、V26.17 は 0.67 で、食い違います。今の値は確かめられません。
- メイヘムの表の「Damage dealt changed to 0% from +5%」の「+5%」: チャンプのページの ARAM（+0%）と Module（dmg_dealt 1）に合いません。
- ページ内1か所だけの値: P の範囲 2000 と続く時間 2秒、Q の距離 300 と速さ、W のスタックの時間 3.5秒、E のノックバック 475・スタン 1.5秒・コスト 90・詠唱 0.25秒・速さ 2200/2000、E の係数 +50% 増加攻撃力、R の効果時間 8/10/12秒・コスト 80。
- Q の CD が「効果の後」に始まる正確な時点（強化攻撃を使った時か、3秒が切れた時か）: 見つからず（V5.14 は「when Vayne attacks」）。
- E で動けない時間「up to 2 seconds」の内訳（押される時間の秒数）: 見つからず。
- E がタワー・インヒビター・ネクサスに当たったときにスタンするか: 見つからず（Strategy の L103 にだけあります）。
- arammayhem のコンボ欄（エーテル武器の「Q+E stacks W passive.」と「With Dusk and Dawn, a single Q procs the third hit.」）の仕様: wiki に記載なし。
- Strategy の Champion Spotlight（動画）: 読めません。Runes Usage: 中身なし。

### あなたの試合: ヴェイン（`user_w35.py`）

- 入力
  - processed（12/2 12:08 の build_dataset。468試合）: SR は 12/02 11:57 開始の試合まで、メイヘムは 12/02 00:47 開始の試合まで。
  - processed に無い LCU の試合: なし（12/2 の fetch_lcu は、LoL クライアントが起動していなかったので回していない）
  - あなたのメイヘム（リメイクを除く）: 124試合。
- 勝率は Wilson の95%区間。10試合未満は（参考）。リメイク・Bot・練習・チュートリアルは勝率から除く。
- LCU の試合は、味方への回復・シールドと死亡時間が0、ポジションと challenges の列が空（CLAUDE.md）。ダメージ比率・被ダメ＋軽減の比率・KP は計算した値（dmg_share・tank_share・kp_calc）。
- **ほかのプレイヤーの節は、集計だけ**です（シートにも集計だけを書く。試合ごとの日時・相手の名前は書かない）。

#### ヴェインを使った試合（全キュー。リメイク等も表に残す）
- 0試合（全キュー）

#### メイヘムの同じ試合の同クラスとの比べ（あなたの試合）
- メイヘムで使った試合なし

#### メイヘムで、あなた以外のヴェイン（あなたを除く両チーム。リメイクを除いた試合。集計だけ）
- （公開するメタメモでは、相手・味方にいたときのあなたのチームの勝敗と、3人未満の体の内訳・範囲・ビルド・オーグメントは載せていない。シートの担当メモ 6章と同じ決まり。数え方は第34波と同じ）
- **人数と平均**: 6人。ダメージ比率の平均 **20.7%**、被ダメ＋軽減の比率の平均 16.1%（第34波と同じ定義）。
- 内訳: 味方 1人・相手 5人。
- ダメージ比率の範囲: 9.6%〜27.1%（中央値 22.3%）。
- そのヴェインたちの K/D/A の平均: 11.7 / 8.7 / 18.2、デス/10分の平均 4.59。
- 最終ビルドに入っていた人数（6人中。多い順の上位12。消耗品・靴も数えた）: ルインドキング ブレード 6人、バーサーカー ブーツ 5人、テルミヌス 3人、グインソー レイジブレード 3人、スタティック シヴ 2人、ナヴォリ フリッカーブレード 1人、コレクター 1人、ルナーン ハリケーン 1人、インフィニティ エッジ 1人、イモータル シールドボウ 1人、ウィッツ エンド 1人、リカーブ ボウ 1人
- うち、心の鋼 0人・ワーモグ アーマー 0人。
- オーグメントを選んでいた人数（6人中。多い順の上位12。勝率は出さない）: ボカッ！ 2人、タップダンサー 2人、パンとバター 1人、ビッグショット 1人、ステータス上のステータス！ 1人、ゴールドレンド 1人、ダブルタップ 1人、スコープ装着 1人、変質: ゴールド 1人、技巧 1人、ヘクステック ソウル 1人、闘争交響曲 1人

#### ヴェインに倒されたデス（deaths の killer がヴェイン）
- 全キュー 22回、うちメイヘム 3回（processed の deaths.csv と、タイムラインのある LCU の試合）。キュー別: ドラフト 11回、スイフト 6回、メイヘム 3回、Bot 2回

#### 所持
- 未所持（`champions_minimal` の ownership.owned = False。12/02 12:05 の取得）。この週の無料ローテにも入っていない（freeToPlay = False）

### 選択画面の扱いと第34波の点（共通の担当メモ `brief\ctx\_common_w35.md` の行）
- 選択画面の決まり（[遠隔シート](../common/cheatsheet_ranged_26.23.md) 3-1）・買う判断・ビルドの決まりは、引用だけで、変えていません。

| 体 | 届け方（遠隔シート） | arammayhem（データ日 11/29） | 遠隔シート 3-1（11/23） | 攻略シート 6章（11/18） | デッキと値段 | 第34波の点 | ほかのプレイヤー（あなたの試合） |
|---|---|---|---|---|---|---|---|
| ヴェイン（`vayne`） | 遠隔・通常攻撃型 | #23 S・50.63%・ピック率 9.67%（Rank Δ 変化なし（表示なし）） | 3-1 に無い | 6章に無い（11/18 は未所持） | **未所持**（1575 BE / 790 RP）。今週と過去の無料ローテ（git の履歴で分かる3週分）にも無い → **デッキに入らない** | ケイトリン・アッシュの6つ（T）: **2/6**（満たす: T2・T6。満たさない: T1 射程（基本 550。伸ばす技なし）、T3 遠くから当てるスキル（射程 1000 以上の技なし）、T4 操作が簡単（DD 8）、T5 同じ型のビルド（0/5）） | **人数と平均**: 6人。ダメージ比率の平均 **20.7%**、被ダメ＋軽減の比率の平均 16.1%（第34波と同じ定義）。 |

- **ヴェイン**: 今は **S #23**。**未所持で、デッキに入らない**（1575 BE / 790 RP）。難易度は DD 8（ドレイヴンと同じ書き方）。

### 取得できなかった項目（第35波・ヴェイン）
- arammayhem: 試合数・地域・ランク帯（どのページにも書かれていない）。コアと完成品の表のパッチ（ページに書かれていない。第26〜31波では 26.22 の値のままとみていた）。靴とスタートの表のパッチ。
- オーグメントの効果のうち、上の表で「見つからず」の行。説明文が途中で切れているもの（「the required number of」など）は、サイトの表示のまま。
- wiki で読めなかった値は、上の wiki の節の「取得できなかった項目」にあります。

## 取得の不具合と直し方（第35波）
- arammayhem のオーグメントのページの URL は、名前のケバブ（例: jeweled-bracelet）とは限りませんでした（スタックサウルス・レックスは `stackosaurusrex`。ビルドのページのリンクで確かめて取り直した）。
- オーグメントのページの名前の前に「NEW」が付くもの（スライムタイム）で、名前とレア度が1つずれていました。`aug_w35.py` で「NEW」を外すように直しました（第30波の扱いと同じ）。
- `user_w35.py` の作りかけで、ほかのプレイヤーの勝敗の列名が重なる不具合と、デス/10分の列が participants に無い不具合を直しました（出力には影響なし。直した後に回した）。
- wiki の読み取りの一部（ジリアンなど）に、「ARAM の違いは、メイヘムでもそのまま効く」という書き方があります。これは、wiki の「メイヘムは ARAM の調整を引き継ぐ」という記述からの読みです。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとされるため、シートでは「メイヘムにもかかるかは確かではない」と書きました（上の wiki の節は、エージェントの読み取りのまま）。
- 12/2 15:4x に、利用の上限で、wiki の読み取りのエージェント5つ（スウェイン・ドレイヴン・ビクター・グレイブス・ヴェイン）と書き手2つが途中で止まりました。15:50 のリセットの後、止まったところから続けさせました。スウェイン・ドレイヴン・ビクターの読み取りは、止まる前にファイルを書き終えていて（5つの節がそろっていた）、そのまま使いました（最後の自己確認は済んでいない）。
