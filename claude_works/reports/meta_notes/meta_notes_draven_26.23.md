# メタメモ（ドレイヴンのメイヘム用シート。第35波）

作成日: 2026-12-02

| 項目 | 内容 |
|---|---|
| 目的 | 12/2 の依頼「ブランドとスレッシュとオレリアン・ソルとジリアンとソナとビクターとルシアンとグレイブスとコーキとドレイヴンとヴェインとジンとカイ＝サとスウェインとのmd fileが欲しい」への調査です。12/2 のあなたの回答で、14体ともメイヘム用の1枚だけを作りました（読み手はあなた）。このファイルはドレイヴンの分です |
| シート | [ドレイヴン（メイヘム用）](../mayhem/cheatsheet_draven_mayhem_26.23.md) |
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
| 2026-12-02 13:10:59 | https://arammayhem.com/build/draven/ | 200 507,650 |
| 2026-12-02 13:12:20 | https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem?action=raw | 200 68,323 |
| 2026-12-02 13:12:23 | https://wiki.leagueoflegends.com/en-us/Module:ChampionData/data?action=raw | 200 392,299 |
| 2026-12-02 13:12:26 | https://wiki.leagueoflegends.com/en-us/Module:MapChanges/data/aram?action=raw | 200 18,232 |
| 2026-12-02 14:53:40 | https://arammayhem.com/tier-list/ | 200 255,514 |
| 2026-12-02 14:55:31 | https://wiki.leagueoflegends.com/en-us/Draven | 200 828,085 |
| 2026-12-02 14:55:34 | https://wiki.leagueoflegends.com/en-us/Draven/Patch_history | 200 376,705 |
| 2026-12-02 14:55:37 | https://wiki.leagueoflegends.com/en-us/Draven/Strategy | 200 145,749 |
| 2026-12-02 15:05:17 | https://arammayhem.com/augments/jeweled-bracelet/ | 200 97,403 |
| 2026-12-02 15:05:19 | https://arammayhem.com/augments/big-shot/ | 200 101,742 |
| 2026-12-02 15:05:44 | https://arammayhem.com/augments/bouncing-bees/ | 200 99,168 |
| 2026-12-02 15:06:42 | https://arammayhem.com/augments/spin-to-win/ | 200 115,591 |

- 読み取り（第33・34波のスクリプトを、このセッションの作業フォルダに写して使った）
  - arammayhem のビルド: `aram_only.py`（中身は `sites_parse.aram()`）。オーグメント・コンボ欄・スキル・スタート・靴・コア・完成品。
  - arammayhem のオーグメントの説明文: `aug_w35.py`（新しく書いた。「← Back to Augments 名前 レア度 説明 Last updated」の並び）。
  - wiki: `wiki_text.py` で本文をテキストにし、1体に1つのエージェントが読んだ（指示書 `wiki_brief_w35.md`。WebFetch は使っていない）。
  - メイヘムの調整: `mayhem_overrides.py`（ARAM: Mayhem のページの List of mode overrides と、Module:ChampionData の aram の値）。
  - Data Dragon: 第24波の DD のまとめ（16.23.1。`digest\dd\Draven.md`・`_items.md`）。
  - あなたの試合: `user_w35.py`（user_w30.py を14体に広げた）。ほかのプレイヤーは、リメイクを除いたあなたのメイヘムの試合で数えた（第34波と同じ定義）。processed だけで第34波のシートの値（ほかのプレイヤーの人数・平均、スレッシュ・スウェインのあなたの値）が出ることを、自己テストで確かめた（`digest\user\_selftest.md`）。

## 結果（第35波）

### arammayhem: ティアリスト（データ日の確かめ）
- 12/2 14:53 の取り直し: 「Updated for Patch 26.23 · Data updated: 2026-11-29」。第34波の取得（13:03）の見出しも「Updated for Patch 26.23 · Data updated: 2026-11-29」で、同じでした。
- ドレイヴン（Draven）: Tier S（順位の動きの表示なし）・勝率 51.59%・クラス Marksman（ティアリストのページ）

### arammayhem: ドレイヴン（26.23・データ日 2026-11-29。スクリプトで取得）
- **見出し**: S・#21（Rank Δ 変化なし（表示なし））・勝率 51.59%・ピック率 9.04%
- **オーグメント**（ページ上の評価・順位 / 全体の評価・順位 / 出現率）
  - プリズム: ビッグショット A+#12 / A#39 / 19.02%、ジュエル ガントレット S#3 / S#10 / 11.80%、剣を構えよ S+#1 / S#5 / 8.93%、ジャイアント スレイヤー A+#8 / S-#19 / 6.49%、跳ねる蜂 S-#5 / S-#14 / 5.58%、二刀流 A+#9 / S-#20 / 3.90%
  - ゴールド: ジュエル ブレスレット A+#11 / A+#23 / 28.12%、インフィニティ エッジ アップグレード A+#12 / A+#25 / 18.96%、ソウルサイフォン A+#9 / S-#17 / 12.79%、運命の武器 S+#1 / S+#1 / 11.99%、歯の妖精 S-#7 / S#11 / 10.78%、変質: プリズム S#3 / S+#3 / 9.29%
  - シルバー: 勝利への回転 A+#9 / A#36 / 14.95%、無骨なる力 S#1 / S#6 / 12.82%、コレクター アップグレード A+#10 / A#37 / 9.86%、ゴアドリンク S#3 / S-#22 / 6.11%、タンクこそ至高 S-#6 / A+#27 / 5.54%、狂信的 S-#4 / A+#24 / 3.46%
- **コンボ欄**（0件。説明は英語の原文）: 
- **スキル**（最大にする順。ピック率 / 勝率）: Q＞E＞W 36.57% / 48.21%、Q＞W＞E 29.61% / 48.79%、E＞Q＞W 11.95% / 47.98%
- **スタート**（ピック率 / 勝率）: ロング ソード → ガーディアン ブレード 3.42% / 54.43%、ロング ソード → セレイテッド ダーク 6.77% / 53.02%、ロング ソード → ピッケル 9.55% / 52.90%、アジリティ クローク → ロング ソード → ピッケル → セレイテッド ダーク 1.68% / 54.24%、ロング ソード → ピッケル → ガーディアン ブレード 0.92% / 56.57%
- **靴**: バーサーカー ブーツ 24.06% / 49.55%、マーキュリー ブーツ 3.79% / 50.43%、スイフトネス ブーツ 0.78% / 50.53%
- **コア上位5**: ヒュブリス → コレクター → インフィニティ エッジ（18.08% / 50.13%）、コレクター → インフィニティ エッジ → ドミニク リガード（13.69% / 50.10%）、ヒュブリス → コレクター → ドミニク リガード（6.39% / 48.87%）、コレクター → ヒュブリス → インフィニティ エッジ（4.35% / 49.87%）、コレクター → インフィニティ エッジ → ブラッドサースター（4.06% / 49.04%）
- **完成品の上位5**: コレクター（90.31% / 48.23%）、インフィニティ エッジ（82.10% / 49.02%）、ドミニク リガード（55.20% / 50.27%）、ヒュブリス（50.96% / 49.06%）、ブラッドサースター（41.81% / 49.73%）
- **ページの履歴**（Stats history のスナップショット。日付はスナップショットの日。48件のうち 11/10 以降）

| スナップショット | パッチ | Tier・順位 | 勝率 | ピック率 |
|---|---|---|---|---|
| 2026-11-10 | 26.22 | A・#36 | 50.75% | 7.01% |
| 2026-11-12 | 26.22 | A・#31 | 50.86% | 7.09% |
| 2026-11-13 | 26.22 | A・#30 | 50.88% | 7.11% |
| 2026-11-14 | 26.22 | A・#30 | 50.91% | 7.13% |
| 2026-11-15 | 26.22 | A・#28 | 50.95% | 7.17% |
| 2026-11-16 | 26.22 | A・#31 | 50.97% | 7.21% |
| 2026-11-17 | 26.22 | A・#29 | 51.00% | 7.26% |
| 2026-11-18 | 26.22 | A・#30 | 51.02% | 7.31% |
| 2026-11-19 | 26.22 | A・#30 | 51.05% | 7.36% |
| 2026-11-20 | 26.22 | S・#25 | 51.28% | 7.95% |
| 2026-11-21 | 26.23 | S・#22 | 51.59% | 8.47% |
| 2026-11-23 | 26.23 | S・#21 | 51.65% | 8.65% |
| 2026-11-24 | 26.23 | S・#21 | 51.68% | 8.92% |
| 2026-11-25 | 26.23 | S・#21 | 51.66% | 9.01% |
| 2026-11-27 | 26.23 | S・#21 | 51.61% | 9.03% |
| 2026-11-28 | 26.23 | S・#21 | 51.60% | 9.03% |
| 2026-11-29 | 26.23 | S・#21 | 51.59% | 9.03% |
| 2026-11-30 | 26.23 | S・#21 | 51.59% | 9.04% |
- スナップショットの日付は、データ日の翌日とみられます（第30波と同じ見方。推測）。

### arammayhem: オーグメントの効果（ドレイヴンのページに出た18個）
- 出どころ: 第35波（今回取った説明文）、第34波（オーグメントの8ページ。12/2 13時台）、第30波（12ページ。11/30）、第3波（[メタメモ](meta_notes_26.23.md)の「### オーグメントの効果（arammayhem の説明文）」。全体の Tier・順位は 11/19 時点）。どれも英語の説明文のまま（第3波の表は、その表の書き方のまま）。
- オーグメントの勝率は載せない（Riot の開発者ポリシー）。

| レア度 | 日本語名 | 英語名 | ページ上の評価・順位 / 全体の評価・順位 / 出現率 | 説明文（出どころ） |
|---|---|---|---|---|
| プリズム | ビッグショット | Big Shot | A+#12 / A#39 / 19.02% | A large percent of your Attack Speed is converted to Critical Strike Damage.（第35波。サイトの全体 A #82・ピック率 27.43%・更新 Nov 30, 2026） |
| プリズム | ジュエル ガントレット | Jeweled Gauntlet | S#3 / S#10 / 11.8% | 第3波の表（下） |
| プリズム | 剣を構えよ | Draw Your Sword | S+#1 / S#5 / 8.93% | 第3波の表（下） |
| プリズム | ジャイアント スレイヤー | Giant Slayer | A+#8 / S-#19 / 6.49% | Become tiny, reducing your size by 75% and gaining 30% bonus movement speed. Additionally, deal 10;15;25;30 bonus damage against enemy champions with greater size than you.（第34波。更新 Nov 30, 2026） |
| プリズム | 跳ねる蜂 | Bouncing Bees | S-#5 / S-#14 / 5.58% | After using an ability, your next Attack bounces to nearby enemies, prioritizing enemy champions. Complete the quest by bouncing your Attacks to enemy champions to gain additional bounces and Attack Damage.（第35波。サイトの全体 S- #26・ピック率 12.32%・更新 Nov 30, 2026） |
| プリズム | 二刀流 | Dual Wield | A+#9 / S-#20 / 3.9% | Your basic attacks launch a bolt at the target that fires after a 0.225-second delay on-attack, deals 40% of the triggering attack's pre-mitigation damage, and applies on-hit effects at 40% effectiveness. Additionally, increase your total attack speed by 20%.（第34波。更新 Nov 30, 2026） |
| ゴールド | ジュエル ブレスレット | Jeweled Bracelet | A+#11 / A+#23 / 28.12% | Your Ultimate Ability can now critically strike.（第35波。サイトの全体 A+ #46・ピック率 29.60%・更新 Nov 30, 2026） |
| ゴールド | インフィニティ エッジ アップグレード | Upgrade Infinity Edge | A+#12 / A+#25 / 18.96% | 第3波の表（下） |
| ゴールド | ソウルサイフォン | Soul Siphon | A+#9 / S-#17 / 12.79% | 第3波の表（下） |
| ゴールド | 運命の武器 | Weapon of Destiny | S+#1 / S+#1 / 11.99% | 第3波の表（下） |
| ゴールド | 歯の妖精 | Tooth Fairy | S-#7 / S#11 / 10.78% | Bursting enemies drops Teeth. Picking up Teeth grants you permanent Lethality and Magic Penetration.（第30波。更新 Nov 29, 2026） |
| ゴールド | 変質: プリズム | Transmute: Prismatic | S#3 / S+#3 / 9.29% | 第3波の表（下） |
| シルバー | 勝利への回転 | Spin To Win | A+#9 / A#36 / 14.95% | Your spinning abilities deal 30% increased damage and benefit from 30 ability haste.（第35波。サイトの全体 A #76・ピック率 15.69%・更新 Nov 30, 2026） |
| シルバー | 無骨なる力 | Blunt Force | S#1 / S#6 / 12.82% | Increases attack damage by 20%.（第34波。更新 Nov 30, 2026） |
| シルバー | コレクター アップグレード | Upgrade Collector | A+#10 / A#37 / 9.86% | Upgrades The Collector, empowering Death to have its execution threshold increased by 0.5% each time you kill an enemy champion, capped at a threshold of 12.5% of the target's maximum health, and Taxes to generate a further 25 gold (total 50 gold) from kills. Additionally, gain 250 gold.（第34波。更新 Nov 30, 2026） |
| シルバー | ゴアドリンク | Goredrink | S#3 / S-#22 / 6.11% | 第3波の表（下） |
| シルバー | タンクこそ至高 | Tank It Or Leave It | S-#6 / A+#27 / 5.54% | 第3波の表（下） |
| シルバー | 狂信的 | Zealot | S-#4 / A+#24 / 3.46% | 第3波の表（下） |

**第3波の表から写した行**（行をそのまま。全体の Tier・順位は 11/19 時点）

| 日本語名 | 英語名 | レア度 | 全体 Tier・順位 | 効果（原文） | 変更 |
|---|---|---|---|---|---|
| ジュエル ガントレット | Jeweled Gauntlet | プリズム | S #14 | Your abilities can now critically strike for (145% + bonus critical damage ) damage. Additionally, gain 25% (+ 4.5% per 100 AP) critical strike chance. If both Jeweled Gauntlet and Vulnerability are equipped, only rolls the critical strike chance of the augment that has the higher critical damage (or either if equal). |  |
| 剣を構えよ | Draw Your Sword | プリズム | S+ #5 | Become melee, modifying your attack range to 200 units. Additionally, gain 30% bonus attack damage, 25% bonus attack speed, 30% bonus health, 25% bonus movement speed, and 20% life steal. These bonuses are increased by 0 to 30. This augment is only available for ranged champions. |  |
| インフィニティ エッジ アップグレード | Upgrade Infinity Edge | ゴールド | S- #40 | Upgrades Infinity Edge, empowering it to gain Sword of the Divine Excoriate. Additionally, gain 500 gold and 25% critical strike chance. Excoriate: Gain a random amount of bonus critical strike damage that scales up to 50% of your critical strike chance, with the value of this amount changing every 0.25 seconds. |  |
| ソウルサイフォン | Soul Siphon | ゴールド | S- #28 | Your critical strikes heal you for 12% of damage dealt. Additionally, gain 25% critical strike chance. |  |
| 運命の武器 | Weapon of Destiny | ゴールド | S+ #1 | The first Legendary Item you buy gets stronger stats with every takedown. | 26.22 弱体化 |
| 変質: プリズム | Transmute: Prismatic | ゴールド | S+ #3 | Gain one random Prismatic augment, excluding the other two offerings in your current assortment. |  |
| ゴアドリンク | Goredrink | シルバー | S- #34 | Gain 15% omnivamp. |  |
| タンクこそ至高 | Tank It Or Leave It | シルバー | A+ #45 | Gain Critical Defend Chance equal to 100% critical strike chance, up to 50%. Additionally, gain 25% critical strike chance. Critical Defend Chance: Grants you a chance to reduce an instance of damage taken by 20%. |  |
| 狂信的 | Zealot | シルバー | S- #38 | Gain 35% (+ 5% per 100 AP) bonus attack speed and 25% (+ 5% per 100 AP) critical strike chance. |  |

### arammayhem: コンボ欄
- 0件

### メイヘムの調整（wiki。第34波の保存（12/2 13:12）を使い回した）
- 出典: [ARAM: Mayhem](https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem) の「List of mode overrides」と、Module:ChampionData の aram の値（`mayhem_overrides.py`）。
- メイヘムの調整＝ARAM の調整に、メイヘムの上乗せを重ねたもの。メイヘムの表の「changed to X from Y」の Y は ARAM の値（X がメイヘムでの値）。

| チャンプ | ARAM の調整（Module の aram） | メイヘムの表（原文） | wiki の Last changed（Module） |
|---|---|---|---|
| ドレイヴン（Draven） | 与えるダメージ +5%、受けるダメージ −5% | 表に無し（ARAM の調整のまま） | V26.19 |
- wiki のページの編集者の注記（原文）: 「In the table below, assume the fork date of the in-game table to be 25.17, per the latest observations」。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとみられ、今の ARAM の値と同じとは限りません（第30波と同じ）。
- 同じページの「Health relic」の行（原文の要約）: 範囲の回復は、減った体力の22%（通常は16%）。マナの回復も、減ったマナの22%（通常は16%）（第30波と同じ）。

### wiki: ARAM の調整の元のデータ（Module:MapChanges/data/aram。第34波の保存）
```
["Draven I"] = [=[
    * Base gold per kill changed to {{g|40}}.
    * Stacks lost on death changed to 30%.
    ]=],
```

### Data Dragon 16.23.1: スキル説明とヒント（第24波の DD のまとめ）

#### ドレイヴン（Draven・id Draven・key 119）

- 称号: 栄光ある処刑人 / タグ: Marksman / 難易度: 8 / リソース: マナ
- P リーグ・オブ・ドレイヴン（League of Draven）: ドレイヴンが「回転斬斧」をキャッチするか、ミニオンおよび中立モンスター、タワーを破壊すると「名声」がたまる。敵チャンピオンを倒すとドレイヴンがスポットライトと喝采を浴び、「名声」の量に応じてゴールドを獲得する。
- Q 回転斬斧（Spinning Axe）: CD 12/11/10/9/8 / 射程 300 / コスト 45 / 次の通常攻撃に追加物理ダメージが付与される。対象に命中した斧は空中に跳ね返り、キャッチすると次の攻撃にも「回転斬斧」の効果がつく。 「回転斬斧」は2回までスタックする。
- W 血の疼き（Blood Rush）: CD 12 / 射程 1000 / コスト 40/35/30/25/20 / 移動速度と攻撃速度が増加する。増加移動速度は、時間の経過とともに急速に減少する。 「回転斬斧」をキャッチすると「血の疼き」のクールダウンがリセットされる。
- E 薙ぎ払い（Stand Aside）: CD 16/15/14/13/12 / 射程 1050 / コスト 70 / 斧を投げ、命中した敵に物理ダメージを与えて横に弾き飛ばし、スロウ効果を付与する。
- R 死の車輪（Whirling Death）: CD 100/90/80 / 射程 20000 / コスト 100 / 巨大な斧を2丁投げ、命中した全ユニットに物理ダメージを与える。敵チャンピオンに命中すると斧は自身のもとへ戻ってくる。斧が飛んでいる間に再度このスキルを発動すれば、途中で呼び戻すことも可能。ユニットに命中するごとに与えるダメージが減少するが、進行方向が変わると減少はリセットされる。敵の体力が「名声」のスタック数を下回る場合はとどめを刺す。
- allytips（味方向け）:
  - 「回転斬斧」は、投げたあとで移動しなければドレイヴンの現在地のすぐ近くに落ちる。ドレイヴンの上に直接落ちることもあれば、左右どちらかに着地する場合もある。
  - 「回転斬斧」を投げたあとで移動した場合は、斧はドレイヴンが移動している方向へ飛んでいく。この法則を利用して、斧を飛ばす方向をコントロールしよう。
- enemytips（敵向け）:
  - 「回転斬斧」の着地地点を狙ってスキルを使用すれば、ドレイヴンに命中する可能性が高い。
  - ドレイヴンの強さは投げた斧をキャッチできるかで大きく変わる。斧をキャッチさせないように妨害しよう。

### Data Dragon 16.23.1: アイテムの説明（ドレイヴンの表と、あなたの最終ビルド、ほかのプレイヤーの最終ビルドに出たもの。SR の行）
- 出典: 第24波の DD のまとめ（`_items.md`。HTML を除いた説明）。値が空になっている所は、DD の説明文に数値が入っていないものです。

- **ヒュブリス**（Hubris・6697・2800G）: 攻撃力55 脅威18 スキルヘイスト10 エミネンス 直前の3秒以内にダメージを与えていたチャンピオンが倒されると、90秒間攻撃力が0 + キルしたチャンピオンごとに0増加する。
- **コレクター**（The Collector・6676・3000G）: 攻撃力50 脅威10 クリティカル率25% 死 体力が5%未満のチャンピオンにとどめを刺す。 税金 チャンピオンをキルした際、25の追加ゴールドを獲得する。
- **インフィニティ エッジ**（Infinity Edge・3031・3500G）: 攻撃力75 クリティカル率25% クリティカルダメージ30%
- **ドミニク リガード**（Lord Dominik's Regards・3036・3300G）: 攻撃力35 物理防御貫通35% クリティカル率25% ジャイアント スレイヤー 対象チャンピオンの増加体力に応じて、最大15%の追加ダメージを与える。このダメージは増加体力が1500のときに最大になる。
- **ブラッドサースター**（Bloodthirster・3072・3400G）: 攻撃力80 ライフ スティール15% イコルシールド ライフスティールで得た余剰の体力がシールドに変換される。
- **バーサーカー ブーツ**（Berserker's Greaves・3006・1100G）: 攻撃速度30% 移動速度45
- **マーキュリー ブーツ**（Mercury's Treads・3111・1250G）: 魔法防御20 移動速度45 行動妨害耐性30%
- **スイフトネス ブーツ**（Boots of Swiftness・3009・1000G）: 移動速度55 俊足 スロウ効果が25%低下する。
- **ロング ソード**（Long Sword・1036・350G）: 攻撃力10
- **ガーディアン ブレード**（Guardian's Blade・3177・950G）: 攻撃力30 体力150 スキルヘイスト15
- **セレイテッド ダーク**（Serrated Dirk・3134・1000G）: 攻撃力20 脅威10
- **ピッケル**（Pickaxe・1037・875G）: 攻撃力25
- **アジリティ クローク**（Cloak of Agility・1018・600G）: クリティカル率15%

**材料（Data Dragon 16.23.1 の item.json の `from`。コアに出た完成品）**

- ヒュブリス（2,800G） ＝ セレイテッド ダーク ＋ コールフィールド ウォーハンマー
- コレクター（3,000G） ＝ ピッケル ＋ セレイテッド ダーク ＋ アジリティ クローク
- インフィニティ エッジ（3,500G） ＝ B. F. ソード ＋ ピッケル ＋ アジリティ クローク
- ドミニク リガード（3,300G） ＝ ラスト ウィスパー ＋ ヌーンクィヴァー
- ブラッドサースター（3,400G） ＝ B. F. ソード ＋ ピッケル ＋ ヴァンパイア セプター

### wiki: ドレイヴン（エージェントの読み取り。`research\draven_wiki.md` をそのまま入れた）
#### wiki: ドレイヴンのスキル（情報欄の「Last changed」は V26.19）
- **パッシブ**（League of Draven・リーグ・オブ・ドレイヴン）:
  - スタックの溜まり方: 斧（Q）を取る、チャンピオン以外を倒す、タワーを壊す。どれでも、名声（Adoration）が1スタック増えます。
    - 原文「When Draven catches a Spinning Axe, kills a non-champion, or destroys a turret, he gains a stack of Adoration.」
  - キルのゴールド: 敵チャンピオンを倒すと、名声を全部使います。ゴールドは 25 + (2 × スタック数) です。
  - 死んだとき: 名声の 50% を失います（ARAM は 30%。下の表）。
  - 斧で倒す必要はありません。原文「None of the parts of League of Draven require actually using a Spinning Axe for a kill to get Adoration stacks, as well as to cash Adoration stacks.」
  - パイクの R（水底の急襲）の処刑にアシストしたときも、ゴールドを得ます（出典は Reav3 の確認）。
  - Strike（日本語名見つからず）: ミニオンを続けて倒すと付く仕組みは、V25.06 で削除されました。
    - 今は、味方がワールド アトラス・ルーニック コンパスの Shared Riches（日本語名見つからず）でミニオンを処刑し、そのゴールドを受けたときだけ付きます。
    - HTML では、この文に「(bug)」の印があります（テキストでは落ちていた）。
    - 最大10秒続きます。斧を取り損ねるか、近くのミニオンが自分以外で倒れると消えます。6スタックで、名声が2スタック増えます。
  - チャット: 150スタックと、その後 100スタックごとに、全員に通知が出ます。150スタック以上を使ったとき、300 ゴールドを超えたとき、スタックが減ったときも出ます。
  - R の処刑の線は、名声のスタック数です（R の項）。
  - 照合: 1スタック（V13.14「instead of the standard 1」）、基本 25（V14.11）、1スタックあたり 2（V14.10 の修正「Gold per stack reduced to 2 from 2.5.」）、50%（V14.11「Stacks lost upon death reduced to 50% from 75%.」）は、変更履歴と合います。
  - 1か所だけ: ARAM の基本ゴールド 40 と、死んだときの 30%（Map-Specific Differences の欄だけ）。
- **Q**（Spinning Axe・回転斬斧）:
  - 欄の値: コスト 45 マナ、クールダウン 12/11/10/9/8秒、詠唱時間なし。射程の欄はありません（Targeting input は Auto）。
  - 効果: 5.8秒以内の次の通常攻撃が、追加の物理ダメージを与えます。
  - 追加物理ダメージ: 40/45/50/55/60（+ 増加攻撃力の 75/85/95/105/115%）です。
  - 通常攻撃と合わせて、1回の通常攻撃ダメージ（basic damage）になります。原文「Spinning Axe attacks deal their total increased damage in a single instance of basic damage.」
  - 跳ね返り: 当たった斧は、約1.4秒後に落ちます。注記では 1.35〜1.40秒です。攻撃速度・移動速度・レベルでは変わりません。
  - 落ちる位置: 斧が当たった瞬間の、ドレイヴンの移動速度と向きで決まります。動いていれば、進む先に落ちます。止まっていれば、今いる場所（真上か左右）に落ちます。
    - 原文「If Draven is actually moving, it will bounce directly into his path. Otherwise, it will bounce back towards his current location, either landing directly onto him or to his sides.」
  - 落ちる場所の印: 両チームに見えます。ドレイヴンには、より目立つ印が出ます。
  - 取ると: また次の通常攻撃が強化されます。手に持てるのは2本までです。空中で回す本数に、上限はありません。
  - 使い直すと: 強化の時間が更新されます。持てるなら、1本増えます。
  - 通常攻撃のウィンドアップ中に斧を取ると、その攻撃が強化されます。
  - 建物: 強化した攻撃は、建物には出ません。建物を叩くと、強化の時間は更新されます。
  - 防がれ方: 風殺の壁（ヤスオ）とブレードワール（サミーラ）に当たると、斧は消えます。不破の盾（ブラウム）では、跳ね返りは止まりません。パリィでも跳ね返ります。
  - ルナーン ハリケーンの追加の矢（Wind's Fury（日本語名見つからず））には、斧の効果が乗りません。
  - ザーヘンの戦威修養の復活中や直後に当てると、うまく跳ね返らないことがあります。
  - 照合: 基本値 40〜60（V14.10 の修正）、係数 75〜115%（V12.10 の修正）は、変更履歴と合います。約1.4秒と 1.35〜1.40秒は、説明文と注記の2か所で合います。2本まで（概要文と説明文）も合います。
  - 1か所だけ: コスト 45、クールダウン（欄だけ。変更履歴に行なし。DD とは同じ）、5.8秒。
  - 食い違い: Q の注記は「Draven used to be able to catch (steal) an enemy Draven's axes.」（昔は、敵のドレイヴンの斧を取れた）です。一方、パッシブの Arena の違いと V13.14 は、敵の斧を取ったときのスタック（Arena は 50、V13.14 で 10）を書いています。両方を記録します。
- **W**（Blood Rush・血の疼き）:
  - 欄の値: コスト 40/35/30/25/20 マナ、クールダウン 12秒、詠唱時間なし。
  - 攻撃速度: +20/25/30/35/40% を 3秒です。
  - 移動速度: +50/55/60/65/70% です。1.5秒の間に減っていきます。
  - ゴースト: 1.5秒です。ユニットとぶつかりません。
  - 斧（Q）を取ると、W のクールダウンが戻ります。
  - 効果中に使い直すと、効果時間が更新されます。
  - 照合: コスト（V7.1）、攻撃速度（V26.01 で 30〜50% から下がった）、移動速度（V10.6）は、変更履歴と合います。
  - 1か所だけ: クールダウン 12秒（欄だけ。DD とは同じ）、攻撃速度の 3秒、移動速度とゴーストの 1.5秒。
- **E**（Stand Aside・薙ぎ払い）:
  - 欄の値: コスト 70 マナ、クールダウン 16/15/14/13/12秒、詠唱時間 0.25秒。
  - 射程 1100（中心からの距離）、幅 260（端からの距離）、弾の速さ 1400 です。
  - 物理ダメージ: 75/110/145/180/215（+ 増加攻撃力の 50%）です。
  - 行動妨害: 当たった敵を、横へ弾き飛ばします（打ち上げ（Airborne））。地形は越えません。原文「knocking them aside, though not through terrain」
  - スロウ: 20/25/30/35/40% を 2秒です。
  - 打ち上げの性質（ページの用語の説明）: 詠唱（チャネリング）とためるスキルを止めます。ダッシュを上書きします。時間は行動妨害耐性で短くなりません。
  - 防がれ方: スペルシールドで防がれます。飛び道具を止める効果でも止まります（Counters の欄「Spell shield: Blocked」「Projectile: Blocked」）。
  - 投げる位置: 詠唱時間の終わりに、ドレイヴンがいる場所から投げます。
  - 照合: クールダウン（V26.13 で 18/17/16/15/14 から短縮）、基本ダメージ（V7.22）は、変更履歴と合います。
  - 1か所だけ: コスト 70、詠唱時間、射程、幅、速さ、係数 50%、スロウの値と 2秒。
- **R**（Whirling Death・死の車輪）:
  - 欄の値: コスト 100 マナ、クールダウン 100/90/80秒、詠唱時間 0.5秒。
  - 射程は全体（Global）、幅 320（端からの距離）、弾の速さ 2000 です。
  - 物理ダメージ（1回の通過）: 200/300/400（+ 増加攻撃力の 110/130/150%）です。
  - 行きと帰りの合計: 400/600/800（+ 増加攻撃力の 220/260/300%）です。
  - 減衰: 当たった敵の数で、100% から 50% まで下がります。向きが変わると、元に戻ります。
    - 最低（1回の通過）: 100/150/200（+ 55/65/75%）。合計の最低は 200/300/400（+ 110/130/150%）です。
  - 戻る仕組み: 1秒たつと、再発動できます。敵チャンピオンかマップの端に当たると、自動で再発動します。
    - 再発動すると、斧はゆっくり止まってから、ドレイヴンへ戻ります。戻りも同じダメージです。
    - 1回の通過で、同じ敵には1回だけ当たります。
  - 処刑: 体力が名声のスタック数以下になった敵チャンピオンを、処刑します。
    - 原文「Enemy champions that are damaged to or while below a health threshold equal to the number of Adoration stacks are executed.」
  - 変更履歴 V13.8 に「Now properly executes enemy champions hit via the initial area check around the cast location.」（詠唱した場所のまわりの、最初の判定）があります。その範囲は見つかりません。
  - 視界: 斧のまわりの視界を、短い間得ます。
  - スペルシールドは、ダメージを1回分だけ防ぎます。処刑もスペルシールドで防がれます（V12.17）。飛び道具を止める効果でも止まります（Counters の欄「Projectile: Blocked」）。
  - 飛んでいる斧は、ドレイヴンと味方のミニマップに出ます。
  - ドレイヴンが死んでも、斧は戻ります（V13.23）。
  - 投げる位置: 詠唱時間の終わりに、ドレイヴンがいる場所から投げます。
  - 照合: コスト 100（V6.17）、基本ダメージ（V25.19 で 175/275/375 から）、係数（V10.2）、減衰の下限 50%（V26.13 で 40% から）、処刑（V11.18）は、変更履歴と合います。
  - 1か所だけ: 詠唱時間、幅、速さ、合計と最低の値、1秒の再発動、視界。
  - 食い違い: クールダウンは、欄（とツールチップ）と DD で 100/90/80秒です。変更履歴で最後の行は、V6.17「Cooldown changed to 120 / 100 / 80 seconds from 110 / 100 / 90.」です。100/90/80 にした行は、読めた範囲にありません。両方を記録します（シートは 100/90/80）。
- **基本ステータス**: 体力 675（+104）、マナ 361（+39）、体力自動回復 3.75（+0.7）（5秒あたり）、マナ自動回復 8.05（+0.65）（5秒あたり）、物理防御 29（+4.5）、魔法防御 33（+1.1）、攻撃力 64（+3.4）、攻撃速度 0.679（追加攻撃速度 +2.7%/Lv。攻撃速度の比率は「N/A」で、基本と同じ）、移動速度 330、通常攻撃の射程 550（遠隔）です。
  - そのほか: クリティカルのダメージ 200%、ウィンドアップ 15.614%、通常攻撃の弾の速さ 1600、当たり判定の半径 65、選択の半径 111、経路の半径 35、選択の高さ 192、自動で狙う範囲 600 です。
  - 照合: 攻撃力 64（V26.19）、攻撃力の成長 3.4（V26.03）、魔法防御 33 と成長 1.1（V26.16）、体力 675 と成長 104・物理防御の成長 4.5（V12.10）、物理防御 29・体力自動回復 3.75（V8.11）、マナ 361・マナ自動回復 8.05（V12.22）、マナの成長 39・弾の速さ 1600・ウィンドアップ 15.6%（V5.22）、移動速度 330（V1.0.0.152）は、変更履歴と合います。
  - 1か所だけ: 通常攻撃の射程 550、体力自動回復とマナ自動回復の成長、攻撃速度 0.679 と成長 2.7%（情報欄だけ）。どれも DD の champion.json と同じ値です。
  - 情報欄の ARAM のタブ: 与えるダメージ +5%、受けるダメージ −5% です（下の「モード別の違い」）。
- **値段**: 2400 BE / 880 RP です（情報欄「Store price: 2400 | 880」。どちらが BE かは、HTML のカテゴリ名「2400 BE champion」「880 RP champion」で確かめました）。
- **変更履歴**:
  - V26.19〜V26.23: V26.19 だけです。「Base attack damage increased to 64 from 62.」
  - V26.20〜V26.23: 読めた範囲に変更なし。
  - それより前で、今のプレイに大きく関わる変更:
    - V26.13: E「Cooldown reduced to 16 / 15 / 14 / 13 / 12 seconds from 18 / 17 / 16 / 15 / 14.」、R「Damage modifier changed to 100% – 50% (based on enemies hit) from 100% – 40% (based on enemies hit).」
    - V26.01: W「Bonus attack speed reduced to 20 / 25 / 30 / 35 / 40% from 30 / 35 / 40 / 45 / 50%.」（V25.19 で上げた分を戻した）。攻撃力の成長も 3.6 → 3 に下がり、V26.03 で 3.4 に上がりました。
    - V25.19: R「Base damage increased to 200 / 300 / 400 from 175 / 275 / 375.」

#### wiki: モード別の違い（Map-Specific Differences）
| スキル | 違い（原文） |
|---|---|
| パッシブ | ARAM differences: 「Base gold per kill changed to 40.」「Stacks lost on death changed to 30%.」 / Swiftplay differences: 「Bonus gold earned is ignored by the Swiftplay-specific bounty comeback system.」 / Arena differences: 使わない |
| Q | ARAM differences: 記載なし / Swiftplay differences: 記載なし / One for All differences・Arena differences: 使わない |
| W | ARAM differences: 記載なし / Swiftplay differences: 記載なし |
| E | ARAM differences: 記載なし / Swiftplay differences: 記載なし |
| R | ARAM differences: 記載なし / Swiftplay differences: 記載なし |

- パッシブの ARAM の違いの意味: キルの基本ゴールドが 25 → 40 になります。死んだときに失う名声が 50% → 30% になります。R の処刑の線も名声の数なので、ARAM では死んだときの下がり方が小さくなります。
- タブの確認: HTML の `data-title` で確かめました。パッシブの欄は Swiftplay・ARAM・Arena の3つ、Q の欄は One for All・Arena の2つです。W・E・R には、Map-Specific Differences の欄がありません。
- 情報欄の ARAM のタブ（Special statistics）の原文: 「Damage Dealt +5%」「Damage Received -5%」。ARAM では、与えるダメージ +5%、受けるダメージ −5% です。
  - 別にまとめたメイヘムの調整（`SP\digest\mayhem_overrides.md`）の ARAM の調整（与えるダメージ +5%、受けるダメージ −5%）と同じです。
  - ドレイヴンは、メイヘムの表にありません。メイヘムでも ARAM の調整のまま、というのが wiki の記載です（ゲームの中では確かめていません）。
- 情報欄のほかのタブ: Swiftplay と Arena は空です。ほかのモード（Nexus Blitz・One For All・Ultra Rapid Fire・Ultimate Spellbook）は使いません。
- **ARAM: Mayhem** の記載: 読めた範囲に無し。本体・Patch_history・Strategy の3つの HTML のどれにも、「Mayhem」の語がありません。
- **読めた範囲**:
  - 本体ページ（`wikitext\Draven.txt`）: 1〜2275行（全部）。スキルは 210〜653行、スキンは 655〜1209行、変更履歴は 1210〜1769行です。1771行より後は、Trivia・用語の説明・参考文献です。
  - Patch_history（`wikitext\Draven_Patch_history.txt`）: 1〜765行（全部）。項目は本体ページの変更履歴と同じで、V26.19〜V1.0.0.140b です。
  - Strategy（`wikitext\Draven_Strategy.txt`）: 1〜244行（全部）。
  - HTML（`dl\wiki\Draven.html`・`Draven_Patch_history.html`・`Draven_Strategy.html`。ファイルの時刻は 2026-12-02 14:55）: モードのタブ、値段、スキルの節の値、「Mayhem」の有無、最終編集日、Strategy の相性の表の列を、Grep で確かめました。
  - 本体ページのフッターは「This page was last edited on 13 August 2026, at 17:28.」です（oldid=4051724）。Patch_history は「22 September 2026, at 18:44」です（oldid=4064807）。
  - DD のメモ（`SP\digest\dd\Draven.md`）1〜14行と、`SP\digest\mayhem_overrides.md` 1〜25行も、全部読みました。
  - 照合の数え方: 説明文と変更履歴の行が合ったものを「照合」としました。スキルの欄の下のツールチップ（本体ページの 1939行目、Patch_history のページの 579〜645行目）は、同じデータの写しなので、2か所目に数えていません。

#### wiki: Strategy（最終編集 2025-06-24 02:41。アーカイブ）
- バナーの原文: 「Strategy is highly subjective and may become outdated without any notice. Because of this, the League of Legends Wiki has decided to retire strategy pages and would recommend using other platforms (such as YouTube) to find guides.」「This page continues to exist for archive purposes.」
- フッターの原文（HTML）: 「This page was last edited on 24 June 2025, at 02:41.」（oldid=3917392）
- 「Champion Spotlight」の節は、テキストに中身がありません。
- 数値と推奨アイテム・ルーンは、使いません。「合う」と「確かめられない」の文から要約します。メイヘム（ARAM）に関わるものを先に書きます。
- メイヘムに関わる要約:
  - 斧（Q）を落とさないことが、一番大事です。落とすと、ドレイヴンはうまく戦えません（合う）。
  - 戦いが数秒以内に始まらないなら、Q を使いません。強化は 5.8秒で切れます（合う）。
  - 慣れると、2本以上の斧を回せます。全部取れば、ほぼ毎回の通常攻撃が強化されます（合う）。
  - 取りに行く場所が危ないなら、その斧は取りません（確かめられない）。
  - 近すぎる相手に斧を回すと、落ちる場所を操りにくい、とあります（確かめられない）。
  - W の間は、ユニットとぶつかりません。ミニオンにふさがれずに、斧を取れます（合う）。
  - 斧を取る直前に W を使うと、W のクールダウンが戻ります。すぐ使い直せるので、加速が長く続きます（合う）。
  - W はマナを多く使います。使いすぎると、マナが早く尽きます（合う。ランク1は 40 マナ）。
  - E は、相手の大事な動き（詠唱やダッシュ）を止めるために取っておきます（合う。打ち上げは詠唱を止め、ダッシュを上書きする）。
  - E を相手に真っすぐ向けても、狙った向きに弾けるとは限らない、とあります（確かめられない）。
  - R をよけられそうなら、当たる直前に呼び戻します。相手の上で減衰が元に戻ります（合う）。
  - 守りは、ほぼありません（合う）。狙われやすいので、味方は集団戦で守る準備をします（確かめられない）。
  - 味方の助けなしに仕掛けません（確かめられない）。
  - ハードな行動妨害から逃げる手段がありません。それでも、斧のために戦いの近くにいる必要があります（合う）。
  - 敵は、斧の落ちる場所を狙って、位置の悪いところで捕まえに来ます（合う）。
  - 味方として: ドレイヴンはキルでゴールドを得ます。最後の一撃を奪いすぎないようにします（合う）。仕掛ける前に、斧を持っているかを見ます（合う）。
  - 敵として: 斧の落ちる場所にスキルを撃ちます。取っても取らなくても痛手です（合う）。斧を落とさせると、強さが大きく下がります（合う）。早く倒すと、成長が止まります（合う。死ぬと名声を失う）。
- そのほかの要約:
  - 力の中心は、斧を回すことです（合う）。習得は難しい、とあります（確かめられない）。
  - 攻撃力・ライフスティール・攻撃速度が、Q のダメージに乗ります（合う。強化攻撃は通常攻撃ダメージ）。攻撃速度は W でも得られます（合う）。
  - 相性の表（列は HTML で確認。理由の文は、ほとんど確かめられない）: 一緒だとよい味方は、ブリッツクランク・ナミ・ブラウム・モルガナです。苦手は、アリスター・ヴァルス・ザイラ・タム・ケンチです（タム・ケンチの理由の2文は、今のキットと合わない）。
- 推奨アイテムの表（Recommended Items）: サモナーズリフト・Twisted Treeline・Howling Abyss の3つです。文ではないので、照合の数に入れません。勧めとしても使いません。今あるかは、DD 16.23.1 の item.json で見ました。
  - Howling Abyss の表: 全部、DD に同じ名前があります。purchasable が true で、map 12（ハウリング・アビス。`claude_works/data/static/maps.json` の「ARAM map」）も true です。
    - 開始: B. F. ソード、体力ポーション ×2
    - 必須（Essential）: ストームレイザー、バーサーカー ブーツ、スタティック シヴ
    - 攻撃（Offensive）: インフィニティ エッジ、ブラッドサースター（表の英語名は The Bloodthirster。今の通常版（ID 3072）の英語名は Bloodthirster）、ドミニク リガード
    - 防御（Defensive）: マーキュリアル シミター、デス ダンス、ラピッド ファイアキャノン
    - 消耗品: 体力ポーション、ラース エリクサー
  - サモナーズリフトの表: Warding Totem（日本語名見つからず）だけ、DD に同じ英語名がありません（今のステルス ワードにあたる（推測））。ほかは同じ名前があります（Boots of Speed は対応表でブーツ、The Bloodthirster はブラッドサースター）。ガーディアン エンジェルとコントロール ワードは、DD で map 12 が false です。
  - Twisted Treeline の表: このマップは、今の DD にありません（item.json の maps に「10」の欄が無い。maps.json の注記は「Last TT map」）。表のアイテム自体は、DD に同じ名前があります（マルモティウスの胃袋を含む）。
- **Strategy の文の照合**:
  - 数え方: 本文の1文を、1つと数えます。推奨アイテムの表と、「Works well with」「Struggles against」の見出しは数えません。
  - 分け方: 今のスキルの説明（本体ページ）で裏付けられる文は「合う」です。今の説明や DD と食い違う文と、前提のスキルやマップが今は無い文は「合わない」です。主観、ほかのチャンプの話、ページに書かれていない仕組みは「確かめられない」です。
  - アイテム・ルーンの名前を挙げる文は、今あるかだけを見ます（DD 16.23.1 の item.json・names_en_ja.tsv）。今あって、文が勧めだけなら「合う（有無だけ）」です。アイテムの効果を言う文は、ページで確かめられないので「確かめられない」です（有無も書きます）。ドレイヴンの仕組みについての主張を含む文は、その主張で判定します。
  - Tips（自分で使うとき）:
    1. （90行目）「Despite Draven's power, teamwork is essential in securing his kills.」: 確かめられない（考え方）。
    2. （90行目）「Never engage without the support of the team.」: 確かめられない（考え方）。
    3. （92行目）「It is very important not to lose axes, or else Draven cannot fight very well.」: 合う（斧を取ると次の強化が付き、W のクールダウンも戻る）。
    4. （94行目）「Avoid tunnel vision when juggling with Spinning Axe…」: 確かめられない（考え方）。
    5. （96行目）「Make sure to use wards…」: 確かめられない（SR の話。DD では、ステルス ワードとコントロール ワードの map 12 が false）。
  - Tips（敵として）:
    6. （100行目）「Launch skillshots toward the landing position of Draven's axes…」: 合う（落ちる場所の印は、両チームに見える。DD の enemytips も同じ）。
    7. （102行目）「Disrupt Draven with the goal of making him drop his axes.」: 合う（DD の enemytips も同じ）。
    8. （102行目）「If you do, his power drops dramatically.」: 合う（落とすと、強化の追加ダメージと W のリセットが続かない）。
    9. （104行目）「Avoid early game skirmishes while Draven has two axes, that damage output will win any trade.」: 合う（2本まで持てる。「どの打ち合いにも勝つ」は確かめられない）。
    10. （106行目）「Draven's snowball potential is very dependent on whether he succeeds in securing his lead.」: 確かめられない（評価）。
    11. （106行目）「Coordinating with your team to kill him early will cripple his effectiveness and power growth.」: 合う（死ぬと名声を失う。SR は 50%、ARAM は 30%）。
    12. （108行目）「Farming safely is a good tactic … your jungler's invasion.」: 確かめられない（SR の話。ジャングラー）。
  - Tips（味方として）:
    13. （112行目）「Draven needs early kills to capitalize on his passive.」: 合う（ゴールドは敵チャンピオンを倒したときに出る）。
    14. （112行目）「Due to his high damage, he is perfectly capable of eliminating his low-health targets during a skirmish.」: 確かめられない（評価）。
    15. （112行目）「Too much support at the last second could take the kills.」: 合う（ゴールドはドレイヴンが倒したときだけ。例外は、パイクの R の処刑へのアシスト）。
    16. （114行目）「Before engaging for Draven, check if he has a Spinning Axe…」: 合う（ダメージの中心は Q の強化攻撃）。
    17. （116行目）「Draven has practically nothing in terms of defense.」: 合う（スキルにシールド・回復・逃げが無い。情報欄の Toughness は 1）。
    18. （116行目）「Since he's a high-value target, be ready to protect him in a fight.」: 確かめられない（考え方）。
  - Playstyle:
    19. （121行目）「Draven is a hyper-aggressive marksman with a brawler-esque fighting style that excels in smaller fights.」: 確かめられない（評価）。
    20. （121行目）「His power is centered around juggling his Spinning Axes, which allows him to achieve one of the highest DPS amounts in the game.」: 合う（斧を回して強化を続ける仕組みは、今もある。「最高クラスの DPS」は確かめられない）。
    21. （121行目）「This potential is gated by a very steep learning curve…」: 確かめられない（評価）。
    22. （123行目）「Playing Draven is going to require practicing mechanical finesse with Spinning Axe…」: 確かめられない（評価）。
    23. （123行目）「The result is a very deliberate control of his DPS along with excellent footwork.」: 確かめられない（評価）。
  - Ability Usage（Q）:
    24. （130行目）「…try to kite the enemy while they are attacking minions so you can catch the axes without retaliation.」: 確かめられない（SR のレーンの話）。
    25. （132行目）「It is very important to maintain Spinning Axe since it's the majority of Draven's damage.」: 合う（追加ダメージは 40〜60 ＋増加攻撃力の 75〜115% で、斧を取るたびに続く）。
    26. （132行目）「But don't activate it if you don't expect combat within the next few seconds.」: 合う（強化は 5.8秒で切れる。コスト 45 マナ）。
    27. （134行目）「If the spot to catch an axe can be compromised, it's not worth catching.」: 確かめられない（判断の話）。
    28. （136行目）「…fight with more than one Spinning Axe.」: 合う（手に2本まで。空中で回す数に上限なし）。
    29. （136行目）「This practically causes every basic attack to be empowered as long as Draven juggles every axe.」: 合う（取るたびに、次の強化が付く）。
    30. （138行目）「Try not to juggle Spinning Axe at very close targets…」: 確かめられない（落ちる位置は、ドレイヴンの動きで決まる、とだけ書かれている）。
  - Ability Usage（W）:
    31. （142行目）「Blood Rush takes a hefty amount of mana at early game…」: 合う（コストはランク1の 40 が一番高い。基本マナ 361）。
    32. （144行目）「Remember that the speed boost from Blood Rush ignores unit collision.」: 合う（ゴースト 1.5秒）。
    33. （144行目）「This can be helpful to eliminate creep block, especially when catching axes.」: 合う（32 と同じ）。
    34. （146行目）「To gain a longer speed boost, use Blood Rush right before catching a Spinning Axe.」: 合う（取ると W のクールダウンが戻る。使い直すと、効果時間が更新される）。
    35. （146行目）「This refreshes the ability to be used again immediately.」: 合う（34 と同じ）。
  - Ability Usage（E）:
    36. （150行目）「Never use Stand Aside directly towards an enemy with the intent to knock them aside…」: 確かめられない（弾く向きの決まりが、ページに無い）。
    37. （152行目）「Save this ability for disrupting any essential attacks, such as channels or dashes.」: 合う（打ち上げは詠唱を止め、ダッシュを上書きする。ページの用語の説明）。
    38. （152行目）「Inspect your enemy and plan accordingly.」: 確かめられない（考え方）。
  - Ability Usage（R）:
    39. （156行目）「…recast Whirling Death right before it hits a champion so it would reset its damage right on top of them.」: 合う（再発動で向きが変わると減衰が戻り、帰りも同じダメージ。再発動は1秒後から）。
  - Runes:
    40. （161行目）「Precision synergizes with the marksman playstyle of a sustained combatant.」: 合う（有無だけ。栄華は今もある）。
    41. （161行目）「It provides attack speed that essentially benefits Draven's early DPS by improving axe control.」: 確かめられない（ルーンの効果の話）。
    42. （163行目）「Conqueror is suitable for Draven's heavy engage…」: 合う（有無だけ。征服者は今もある）。
    43. （165行目）「Presence of Mind abates Draven's mana starvation through his victories…」: 合う（有無だけ。冷静沈着は今もある）。
    44. （167行目）「Domination has powerful tools should Draven obtain a lead on his competition.」: 合う（有無だけ。覇道は今もある）。
    45. （169行目）「Dark Harvest slowly closes in on the enemy's life…」: 合う（有無だけ。魂の収穫は今もある）。
  - Items:
    46. （174行目）「Draven mainly benefits from items that grant Attack Damage, Life Steal, and Attack Speed, all of which directly apply to the damage of Spinning Axe.」: 合う（Q の係数は増加攻撃力。強化攻撃は通常攻撃ダメージで、ライフスティールと命中時効果が乗る（ページの用語の説明））。
    47. （174行目）「He especially aligns towards attack damage items since he already has a reliable attack speed benefit.」: 合う（W の攻撃速度 +20〜40%。斧を取るとクールダウンが戻る）。
    48. （176行目）「Since Draven is more confrontational than most marksmen, Life steal is going to be the first investment.」: 合う（有無だけ。この段落のアイコンのブラッドサースターは今もある）。
    49. （176行目）「The Bloodthirster is a solid choice because practically all the damage Draven deals comes from basic attacks empowered by Spinning Axe, which fully benefits from on-hit effects.」: 合う（強化攻撃は、1回の通常攻撃ダメージ。アイテムの勧めとしては使わない）。
    50. （176行目）「Compared to Death's Dance, it provides greater sustain in extended fights, but less reliable deterrent to burst damage.」: 確かめられない（アイテムの効果の比べ。デス ダンスは今もある）。
    51. （176行目）「That's not to say the effects aren't worth switching when the fights get hard to keep up with.」: 確かめられない（考え方）。
    52. （178行目）「There are only a few Attack Speed items that fall within a confrontational playstyle:」: 確かめられない（アイテムの評価）。
    53. （180行目）「Statikk Shiv, albeit an attack speed item, provides bonus damage when starting a fight.」: 確かめられない（アイテムの効果。スタティック シヴは今もある）。
    54. （180行目）「…this item practically doubles as a damage item.」: 確かめられない（評価）。
    55. （180行目）「Statikk Shiv can also critically strike, unlike Rapid Firecannon.」: 確かめられない（アイテムの効果。スタティック シヴとラピッド ファイアキャノンは今もある）。
    56. （182行目）「Phantom Dancer's damage reduction is very helpful for Draven's high-risk engagements during a teamfight.」: 確かめられない（アイテムの効果。ファントム ダンサーは今もある）。
    57. （182行目）「Draven enters a fight in much riskier positions than most marksmen because he is constantly moving while attacking.」: 合う（斧を取るために動き続ける。落ちる位置は動きで決まる）。
    58. （182行目）「If there are Divers that you must deal with, this item helps a lot.」: 確かめられない（評価）。
  - Synergies and Counterpicks:
    59. （187行目）「Draven lacks any escapes from hard crowd control, yet has to remain close to the fight to keep Spinning Axe.」: 合う（スキルに逃げ・解除が無い。W は加速とゴーストだけ）。
    60. （187行目）「Draven struggles against champions that can punish his extension, and abuse his axe landings…」: 合う（落ちる場所の印は、両チームに見える）。
    61. （197行目）「Draven has a lot of attack power, but lacks anything else that can help him set up his kills.」: 確かめられない（評価。E の弾き飛ばしとスロウはある）。
    62. （197行目）「…Rocket Grab lets Blitzcrank bring the kills to him.」: 確かめられない（ブリッツクランクの話。ロケットグラブは DD にある）。
    63. （197行目）「With the enemy placed on Draven's terms, he can start dishing out the hurt to earn that sweet cash.」: 合う（キルでゴールドを得る）。
    64. （203行目）「Alistar always looks to disrupt the enemy with his engage…」: 確かめられない（アリスターの話）。
    65. （203行目）「Once he knocks him off an axe, there aren't many options left in his kit to retaliate other than to keep fighting.」: 合う（逃げ・解除のスキルが無い）。
    66. （203行目）「With the amount of crowd control Alistar can dish out afterwards…」: 確かめられない（アリスターの話）。
    67. （209行目）「Nami provides everything an aggressive team needs…」: 確かめられない（ナミの話。潮の流れ・潮使いの祝福・さざなみの後押しは DD にある）。
    68. （209行目）「Even her disruptive Aqua Prison and Tidal Wave are just enough for Draven to turn the fight around.」: 確かめられない（ナミの話）。
    69. （215行目）「Draven's reach isn't as vast as Varus' artillery power from Piercing Arrow…」: 確かめられない（ヴァルスの射程は、このページに無い）。
    70. （215行目）「…all it take is a toss of Chain of Corruption to finish him off.」: 確かめられない（ヴァルスの話）。
    71. （221行目）「Smart opponents will learn not to mess with Draven when Braum plays the wingman with his Concussive Blows.」: 確かめられない（ブラウムの話）。
    72. （221行目）「With the cover of an Unbreakable shield providing higher resistances, Draven's lane becomes a hard nut to crack.」: 確かめられない（ブラウムの話）。
    73. （227行目）「If there's one thing Zyra's good at, it's oppression by a whole garden of plants.」: 確かめられない（ザイラの話）。
    74. （227行目）「Draven can either stomp out the Rampant Growth and risk her damage…」: 確かめられない（ザイラの話）。
    75. （227行目）「…she's got even more tricks in her arsenal to pin him down and toss him like a salad.」: 確かめられない（ザイラの話）。
    76. （233行目）「…Morgana has to bide her time in landing Dark Binding just right…」: 確かめられない（モルガナの話）。
    77. （233行目）「Black Shield is perfect in deterring magic damage spells like Pyromania and Rocket Grab…」: 確かめられない（モルガナの話。ブラックシールドは DD にある）。
    78. （233行目）「…everyone will become subject to the domain of Soul Shackles' wide snare.」: 確かめられない（モルガナの話）。
    79. （239行目）「Tahm can simply Devour his allies … from the range of Tongue Lash and spitting minions.」: 合わない（下の「使わない文」）。
    80. （239行目）「If Draven does end up behind, then the bandwagon of Abyssal Voyage becomes a global threat he just can't beat.」: 合わない（下の「使わない文」）。
  - **使わない文**（合わない。理由つき）:
    - 79: 今のタム・ケンチ（DD）に、ミニオンを吐き出す効果がありません。丸呑み（Devour）は今は R で、味方にはシールドを付与します（DD「味方にはシールドを付与する」）。味方を丸呑みしてキルを逃させる、という前半は DD と矛盾しません。
    - 80: Abyssal Voyage（日本語名見つからず）は、今の DD にありません。今の W は川潜り（Abyssal Dive）で、射程は 1000/1050/1100/1150/1200 です（DD）。マップ全体から来る脅威、という前提が合いません。
  - **3つの数**: 合う 36（うち、アイテム・ルーンの有無だけを見た文 6）、合わない 2、確かめられない 42（全 80文）。

#### wiki: DD との違い
- E の射程: DD は 1050 です（DD）。wiki は 1100（欄「TARGET RANGE: 1100」。中心からの距離）です。シートは wiki の値を使います。
- R の射程: DD は 20000 です（DD）。wiki は「Global」（全体）です。どちらもマップ全体に届く、という意味で同じです。DD の怪しい値の一覧（`SP\digest\dd\_flags.md`）に、ドレイヴンの行はありません。
- Q の射程 300 と W の射程 1000: DD の欄にだけあります（DD）。wiki の Q・W の欄に射程はありません（どちらも自分にかけるスキル。Targeting input は Auto）。
- クールダウンとコスト: Q・W・E・R とも、DD と wiki で同じです。
- 説明の量: DD の説明に、数字はありません。死んだときに名声を失うこと（50%）、ゴールドの式、Q の 5.8秒と約1.4秒、W の 3秒・1.5秒・ゴースト、E の 2秒、R の1秒後の再発動と視界は、DD に書かれていません。食い違う記述はありません。
- DD の allytips・enemytips（斧の落ちる位置、落ちる場所を狙う、取らせない）は、wiki の注記と合います。
- 基本ステータス: DD の champion.json（`claude_works/data/static/ddragon/16.23.1/ja_JP/champion.json`。digest の DD のメモではありません）は、攻撃力の成長のほかは、wiki と同じです。攻撃力の成長は、DD が 0、wiki が 3.4 です。DD は 173体すべてで 0 なので、ドレイヴンだけの違いではありません（DD 側の欠け（推測））。

#### 取得できなかった項目（wiki・ドレイヴン）
- E の弾き飛ばしの距離と時間、弾く向きの決まり: 見つからず（説明文は「knocking them aside, though not through terrain」だけ。HTML にも数値なし）。
- 斧（Q）を取れる範囲（半径）: 見つからず。
- Q の追加ダメージが、クリティカルで増えるか: 見つからず（変更履歴に、クリティカルの不具合の修正（V13.11・V8.21）があるだけ）。
- W の移動速度の減り方: 見つからず（「decaying」とだけある）。
- R の視界の半径と時間、戻るときの速さ、詠唱した場所のまわりの最初の判定の範囲: 見つからず（「briefly grant sight」「slowly coming to a stop before homing back」「initial area check around the cast location」だけ）。
- R のクールダウンを 100/90/80 にした変更履歴: 見つからず（最後の行は V6.17 の 120/100/80）。
- ARAM での1スタックあたりのゴールド: 見つからず（ARAM の違いは、基本ゴールド 40 と、死んだときの 30% だけ）。
- Q・W・E・R の ARAM の違い: 見つからず（記載なし）。
- ARAM: Mayhem の記載: 見つからず（3つの HTML に「Mayhem」の語が無い）。
- Strategy の「Champion Spotlight」の中身: 見つからず（テキストに無い）。

### あなたの試合: ドレイヴン（`user_w35.py`）

- 入力
  - processed（12/2 12:08 の build_dataset。468試合）: SR は 12/02 11:57 開始の試合まで、メイヘムは 12/02 00:47 開始の試合まで。
  - processed に無い LCU の試合: なし（12/2 の fetch_lcu は、LoL クライアントが起動していなかったので回していない）
  - あなたのメイヘム（リメイクを除く）: 124試合。
- 勝率は Wilson の95%区間。10試合未満は（参考）。リメイク・Bot・練習・チュートリアルは勝率から除く。
- LCU の試合は、味方への回復・シールドと死亡時間が0、ポジションと challenges の列が空（CLAUDE.md）。ダメージ比率・被ダメ＋軽減の比率・KP は計算した値（dmg_share・tank_share・kp_calc）。
- **ほかのプレイヤーの節は、集計だけ**です（シートにも集計だけを書く。試合ごとの日時・相手の名前は書かない）。

#### ドレイヴンを使った試合（全キュー。リメイク等も表に残す）
- 0試合（全キュー）

#### メイヘムの同じ試合の同クラスとの比べ（あなたの試合）
- メイヘムで使った試合なし

#### メイヘムで、あなた以外のドレイヴン（あなたを除く両チーム。リメイクを除いた試合。集計だけ）
- （公開するメタメモでは、相手・味方にいたときのあなたのチームの勝敗と、3人未満の体の内訳・範囲・ビルド・オーグメントは載せていない。シートの担当メモ 6章と同じ決まり。数え方は第34波と同じ）
- **人数と平均**: 2人。ダメージ比率の平均 **26.8%**、被ダメ＋軽減の比率の平均 12.2%（第34波と同じ定義）。

#### ドレイヴンに倒されたデス（deaths の killer がドレイヴン）
- 全キュー 3回、うちメイヘム 3回（processed の deaths.csv と、タイムラインのある LCU の試合）。キュー別: メイヘム 3回

#### 所持
- 未所持（`champions_minimal` の ownership.owned = False。12/02 12:05 の取得）。この週の無料ローテにも入っていない（freeToPlay = False）

### 選択画面の扱いと第34波の点（共通の担当メモ `brief\ctx\_common_w35.md` の行）
- 選択画面の決まり（[遠隔シート](../common/cheatsheet_ranged_26.23.md) 3-1）・買う判断・ビルドの決まりは、引用だけで、変えていません。

| 体 | 届け方（遠隔シート） | arammayhem（データ日 11/29） | 遠隔シート 3-1（11/23） | 攻略シート 6章（11/18） | デッキと値段 | 第34波の点 | ほかのプレイヤー（あなたの試合） |
|---|---|---|---|---|---|---|---|
| ドレイヴン（`draven`） | 遠隔・通常攻撃型 | #21 S・51.59%・ピック率 9.04%（Rank Δ 変化なし（表示なし）） | 3-1 に無い | 6章に無い（11/18 は未所持） | **未所持**（2400 BE / 880 RP）。今週と過去の無料ローテ（git の履歴で分かる3週分）にも無い → **デッキに入らない** | ケイトリン・アッシュの6つ（T）: **2/6**（満たす: T2・T6。満たさない: T1 射程（基本 550。伸ばす技なし）、T3 遠くから当てるスキル（E 薙ぎ払いは射程 1050 だが CD 12秒）、T4 操作が簡単（DD 8）、T5 同じ型のビルド（1/5）） | **人数と平均**: 2人。ダメージ比率の平均 **26.8%**、被ダメ＋軽減の比率の平均 12.2%（第34波と同じ定義）。 |

- **ドレイヴン**: 今は **S #21**。**未所持で、デッキに入らない**（2400 BE / 880 RP）。難易度は DD 8: 遠隔シートのふるい（8 未満）を通らない。攻略シート 6章では、同じ難易度 8 のヨネが「交換（操作が難しい（難易度8））」。一方、3-1 では難易度 8 のスウェインが「取ってよい」の段にある（事実だけを書き、どちらに当てるかは決めない）。

### 取得できなかった項目（第35波・ドレイヴン）
- arammayhem: 試合数・地域・ランク帯（どのページにも書かれていない）。コアと完成品の表のパッチ（ページに書かれていない。第26〜31波では 26.22 の値のままとみていた）。靴とスタートの表のパッチ。
- オーグメントの効果のうち、上の表で「見つからず」の行。説明文が途中で切れているもの（「the required number of」など）は、サイトの表示のまま。
- wiki で読めなかった値は、上の wiki の節の「取得できなかった項目」にあります。

## 取得の不具合と直し方（第35波）
- arammayhem のオーグメントのページの URL は、名前のケバブ（例: jeweled-bracelet）とは限りませんでした（スタックサウルス・レックスは `stackosaurusrex`。ビルドのページのリンクで確かめて取り直した）。
- オーグメントのページの名前の前に「NEW」が付くもの（スライムタイム）で、名前とレア度が1つずれていました。`aug_w35.py` で「NEW」を外すように直しました（第30波の扱いと同じ）。
- `user_w35.py` の作りかけで、ほかのプレイヤーの勝敗の列名が重なる不具合と、デス/10分の列が participants に無い不具合を直しました（出力には影響なし。直した後に回した）。
- wiki の読み取りの一部（ジリアンなど）に、「ARAM の違いは、メイヘムでもそのまま効く」という書き方があります。これは、wiki の「メイヘムは ARAM の調整を引き継ぐ」という記述からの読みです。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとされるため、シートでは「メイヘムにもかかるかは確かではない」と書きました（上の wiki の節は、エージェントの読み取りのまま）。
- 12/2 15:4x に、利用の上限で、wiki の読み取りのエージェント5つ（スウェイン・ドレイヴン・ビクター・グレイブス・ヴェイン）と書き手2つが途中で止まりました。15:50 のリセットの後、止まったところから続けさせました。スウェイン・ドレイヴン・ビクターの読み取りは、止まる前にファイルを書き終えていて（5つの節がそろっていた）、そのまま使いました（最後の自己確認は済んでいない）。
