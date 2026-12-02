# メタメモ（ジンのメイヘム用シート。第35波）

作成日: 2026-12-02

| 項目 | 内容 |
|---|---|
| 目的 | 12/2 の依頼「ブランドとスレッシュとオレリアン・ソルとジリアンとソナとビクターとルシアンとグレイブスとコーキとドレイヴンとヴェインとジンとカイ＝サとスウェインとのmd fileが欲しい」への調査です。12/2 のあなたの回答で、14体ともメイヘム用の1枚だけを作りました（読み手はあなた）。このファイルはジンの分です |
| シート | [ジン（メイヘム用）](../mayhem/cheatsheet_jhin_mayhem_26.23.md) |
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
| 2026-12-02 13:11:04 | https://arammayhem.com/build/jhin/ | 200 486,101 |
| 2026-12-02 13:12:20 | https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem?action=raw | 200 68,323 |
| 2026-12-02 13:12:23 | https://wiki.leagueoflegends.com/en-us/Module:ChampionData/data?action=raw | 200 392,299 |
| 2026-12-02 13:12:26 | https://wiki.leagueoflegends.com/en-us/Module:MapChanges/data/aram?action=raw | 200 18,232 |
| 2026-12-02 14:53:40 | https://arammayhem.com/tier-list/ | 200 255,514 |
| 2026-12-02 14:55:48 | https://wiki.leagueoflegends.com/en-us/Jhin | 200 838,570 |
| 2026-12-02 14:55:51 | https://wiki.leagueoflegends.com/en-us/Jhin/Patch_history | 200 347,738 |
| 2026-12-02 14:55:54 | https://wiki.leagueoflegends.com/en-us/Jhin/Strategy | 200 224,790 |
| 2026-12-02 15:05:17 | https://arammayhem.com/augments/jeweled-bracelet/ | 200 97,403 |
| 2026-12-02 15:05:22 | https://arammayhem.com/augments/escapade/ | 200 113,933 |
| 2026-12-02 15:05:44 | https://arammayhem.com/augments/bouncing-bees/ | 200 99,168 |
| 2026-12-02 15:06:56 | https://arammayhem.com/augments/tripleshot/ | 200 103,878 |

- 読み取り（第33・34波のスクリプトを、このセッションの作業フォルダに写して使った）
  - arammayhem のビルド: `aram_only.py`（中身は `sites_parse.aram()`）。オーグメント・コンボ欄・スキル・スタート・靴・コア・完成品。
  - arammayhem のオーグメントの説明文: `aug_w35.py`（新しく書いた。「← Back to Augments 名前 レア度 説明 Last updated」の並び）。
  - wiki: `wiki_text.py` で本文をテキストにし、1体に1つのエージェントが読んだ（指示書 `wiki_brief_w35.md`。WebFetch は使っていない）。
  - メイヘムの調整: `mayhem_overrides.py`（ARAM: Mayhem のページの List of mode overrides と、Module:ChampionData の aram の値）。
  - Data Dragon: 第24波の DD のまとめ（16.23.1。`digest\dd\Jhin.md`・`_items.md`）。
  - あなたの試合: `user_w35.py`（user_w30.py を14体に広げた）。ほかのプレイヤーは、リメイクを除いたあなたのメイヘムの試合で数えた（第34波と同じ定義）。processed だけで第34波のシートの値（ほかのプレイヤーの人数・平均、スレッシュ・スウェインのあなたの値）が出ることを、自己テストで確かめた（`digest\user\_selftest.md`）。

## 結果（第35波）

### arammayhem: ティアリスト（データ日の確かめ）
- 12/2 14:53 の取り直し: 「Updated for Patch 26.23 · Data updated: 2026-11-29」。第34波の取得（13:03）の見出しも「Updated for Patch 26.23 · Data updated: 2026-11-29」で、同じでした。
- ジン（Jhin）: Tier A・順位の動き▼1・勝率 48.99%・クラス Marksman（ティアリストのページ）

### arammayhem: ジン（26.23・データ日 2026-11-29。スクリプトで取得）
- **見出し**: A・#38（Rank Δ ▼1）・勝率 48.99%・ピック率 13.30%
- **オーグメント**（ページ上の評価・順位 / 全体の評価・順位 / 出現率）
  - プリズム: ジャイアント スレイヤー A+#8 / S-#20 / 9.07%、ジュエル ガントレット S-#4 / S-#12 / 8.39%、剣を構えよ S+#1 / S#5 / 6.04%、トリプルショット B#27 / B#86 / 5.52%、跳ねる蜂 S-#6 / S-#16 / 4.59%、狂気の化学者 S-#5 / S-#14 / 3.07%
  - ゴールド: インフィニティ エッジ アップグレード A+#12 / A+#25 / 20.48%、ジュエル ブレスレット A+#11 / A+#23 / 18.70%、ソウルサイフォン A+#9 / S-#18 / 13.16%、変質: プリズム S#3 / S+#3 / 9.53%、運命の武器 S+#1 / S+#1 / 9.28%、ブーム＆ベース S#4 / S#4 / 8.98%
  - シルバー: 無骨なる力 S#1 / S#7 / 14.99%、コレクター アップグレード A#10 / A#37 / 11.11%、魔攻のいたずら A+#7 / A+#29 / 6.95%、ホームガード S#3 / S-#21 / 6.23%、タンクこそ至高 S-#6 / A+#27 / 5.44%、狂信的 S-#4 / A+#24 / 5.27%
- **コンボ欄**（0件。説明は英語の原文）: 
- **スキル**（最大にする順。ピック率 / 勝率）: Q＞E＞W 36.60% / 47.92%、Q＞W＞E 29.25% / 48.35%、E＞Q＞W 12.00% / 47.67%
- **スタート**（ピック率 / 勝率）: ロング ソード → ガーディアン ブレード 3.35% / 52.56%、ロング ソード → ピッケル 10.34% / 50.27%、ロング ソード → コールフィールド ウォーハンマー 2.88% / 51.07%
- **靴**: スイフトネス ブーツ 40.66% / 48.13%、バーサーカー ブーツ 10.47% / 48.67%、セレイテッド ダーク 9.17% / 49.43%、ロング ソード → セレイテッド ダーク 4.85% / 49.79%、アイオニア ブーツ 0.61% / 48.90%
- **コア上位5**: コレクター → インフィニティ エッジ → ドミニク リガード（17.25% / 48.74%）、ヒュブリス → コレクター → インフィニティ エッジ（9.79% / 49.35%）、コレクター → インフィニティ エッジ → ラピッド ファイアキャノン（9.59% / 48.03%）、コレクター → ラピッド ファイアキャノン → インフィニティ エッジ（6.61% / 46.83%）、コレクター → インフィニティ エッジ → モータル リマインダー（4.19% / 46.00%）
- **完成品の上位5**: コレクター（90.05% / 47.88%）、インフィニティ エッジ（84.03% / 48.13%）、ドミニク リガード（53.25% / 48.57%）、ラピッド ファイアキャノン（49.93% / 47.17%）、ヒュブリス（35.89% / 48.76%）
- **ページの履歴**（Stats history のスナップショット。日付はスナップショットの日。48件のうち 11/10 以降）

| スナップショット | パッチ | Tier・順位 | 勝率 | ピック率 |
|---|---|---|---|---|
| 2026-11-10 | 26.22 | A・#38 | 48.82% | 12.63% |
| 2026-11-12 | 26.22 | A・#37 | 48.82% | 12.65% |
| 2026-11-13 | 26.22 | A・#38 | 48.83% | 12.63% |
| 2026-11-14 | 26.22 | A・#38 | 48.84% | 12.62% |
| 2026-11-15 | 26.22 | A・#37 | 48.83% | 12.60% |
| 2026-11-16 | 26.22 | A・#37 | 48.83% | 12.59% |
| 2026-11-17 | 26.22 | A・#38 | 48.82% | 12.61% |
| 2026-11-18 | 26.22 | A・#39 | 48.81% | 12.63% |
| 2026-11-19 | 26.22 | A・#39 | 48.82% | 12.65% |
| 2026-11-20 | 26.22 | A・#35 | 49.06% | 12.75% |
| 2026-11-21 | 26.23 | A・#41 | 48.90% | 13.86% |
| 2026-11-23 | 26.23 | A・#45 | 48.86% | 14.12% |
| 2026-11-24 | 26.23 | A・#44 | 48.82% | 14.27% |
| 2026-11-25 | 26.23 | A・#44 | 48.84% | 14.17% |
| 2026-11-27 | 26.23 | A・#40 | 48.91% | 13.85% |
| 2026-11-28 | 26.23 | A・#37 | 48.94% | 13.67% |
| 2026-11-29 | 26.23 | A・#37 | 48.97% | 13.47% |
| 2026-11-30 | 26.23 | A・#38 | 48.99% | 13.30% |
- スナップショットの日付は、データ日の翌日とみられます（第30波と同じ見方。推測）。

### arammayhem: オーグメントの効果（ジンのページに出た18個）
- 出どころ: 第35波（今回取った説明文）、第34波（オーグメントの8ページ。12/2 13時台）、第30波（12ページ。11/30）、第3波（[メタメモ](meta_notes_26.23.md)の「### オーグメントの効果（arammayhem の説明文）」。全体の Tier・順位は 11/19 時点）。どれも英語の説明文のまま（第3波の表は、その表の書き方のまま）。
- オーグメントの勝率は載せない（Riot の開発者ポリシー）。

| レア度 | 日本語名 | 英語名 | ページ上の評価・順位 / 全体の評価・順位 / 出現率 | 説明文（出どころ） |
|---|---|---|---|---|
| プリズム | ジャイアント スレイヤー | Giant Slayer | A+#8 / S-#20 / 9.07% | Become tiny, reducing your size by 75% and gaining 30% bonus movement speed. Additionally, deal 10;15;25;30 bonus damage against enemy champions with greater size than you.（第34波。更新 Nov 30, 2026） |
| プリズム | ジュエル ガントレット | Jeweled Gauntlet | S-#4 / S-#12 / 8.39% | 第3波の表（下） |
| プリズム | 剣を構えよ | Draw Your Sword | S+#1 / S#5 / 6.04% | 第3波の表（下） |
| プリズム | トリプルショット | Tripleshot | B#27 / B#86 / 5.52% | Your chosen ability targets 2 additional enemies in front of you.（第35波。サイトの全体 B #174・ピック率 5.20%・更新 Nov 30, 2026） |
| プリズム | 跳ねる蜂 | Bouncing Bees | S-#6 / S-#16 / 4.59% | After using an ability, your next Attack bounces to nearby enemies, prioritizing enemy champions. Complete the quest by bouncing your Attacks to enemy champions to gain additional bounces and Attack Damage.（第35波。サイトの全体 S- #26・ピック率 12.32%・更新 Nov 30, 2026） |
| プリズム | 狂気の化学者 | Mad Scientist | S-#5 / S-#14 / 3.07% | 第3波の表（下） |
| ゴールド | インフィニティ エッジ アップグレード | Upgrade Infinity Edge | A+#12 / A+#25 / 20.48% | 第3波の表（下） |
| ゴールド | ジュエル ブレスレット | Jeweled Bracelet | A+#11 / A+#23 / 18.7% | Your Ultimate Ability can now critically strike.（第35波。サイトの全体 A+ #46・ピック率 29.60%・更新 Nov 30, 2026） |
| ゴールド | ソウルサイフォン | Soul Siphon | A+#9 / S-#18 / 13.16% | 第3波の表（下） |
| ゴールド | 変質: プリズム | Transmute: Prismatic | S#3 / S+#3 / 9.53% | 第3波の表（下） |
| ゴールド | 運命の武器 | Weapon of Destiny | S+#1 / S+#1 / 9.28% | 第3波の表（下） |
| ゴールド | ブーム＆ベース | The Boom and the Bass | S#4 / S#4 / 8.98% | 第3波の表（下） |
| シルバー | 無骨なる力 | Blunt Force | S#1 / S#7 / 14.99% | Increases attack damage by 20%.（第34波。更新 Nov 30, 2026） |
| シルバー | コレクター アップグレード | Upgrade Collector | A#10 / A#37 / 11.11% | Upgrades The Collector, empowering Death to have its execution threshold increased by 0.5% each time you kill an enemy champion, capped at a threshold of 12.5% of the target's maximum health, and Taxes to generate a further 25 gold (total 50 gold) from kills. Additionally, gain 250 gold.（第34波。更新 Nov 30, 2026） |
| シルバー | 魔攻のいたずら | escAPADe | A+#7 / A+#29 / 6.95% | Convert all of your ability power into bonus attack damage at a rate of 1 bonus attack damage per 1.66 ability power. Additionally, increase your total attack damage by 15%.（第35波。サイトの全体 A+ #57・ピック率 21.30%・更新 Nov 30, 2026） |
| シルバー | ホームガード | Homeguard | S#3 / S-#21 / 6.23% | 第3波の表（下） |
| シルバー | タンクこそ至高 | Tank It Or Leave It | S-#6 / A+#27 / 5.44% | 第3波の表（下） |
| シルバー | 狂信的 | Zealot | S-#4 / A+#24 / 5.27% | 第3波の表（下） |

**第3波の表から写した行**（行をそのまま。全体の Tier・順位は 11/19 時点）

| 日本語名 | 英語名 | レア度 | 全体 Tier・順位 | 効果（原文） | 変更 |
|---|---|---|---|---|---|
| ジュエル ガントレット | Jeweled Gauntlet | プリズム | S #14 | Your abilities can now critically strike for (145% + bonus critical damage ) damage. Additionally, gain 25% (+ 4.5% per 100 AP) critical strike chance. If both Jeweled Gauntlet and Vulnerability are equipped, only rolls the critical strike chance of the augment that has the higher critical damage (or either if equal). |  |
| 剣を構えよ | Draw Your Sword | プリズム | S+ #5 | Become melee, modifying your attack range to 200 units. Additionally, gain 30% bonus attack damage, 25% bonus attack speed, 30% bonus health, 25% bonus movement speed, and 20% life steal. These bonuses are increased by 0 to 30. This augment is only available for ranged champions. |  |
| 狂気の化学者 | Mad Scientist | プリズム | S #18 | Upon acquiring this augment and each time you respawn, gain either 30% adaptive force, 20% bonus health, and 40% increased size or 70 ability haste, 40% bonus movement speed, and 40% reduced size. |  |
| インフィニティ エッジ アップグレード | Upgrade Infinity Edge | ゴールド | S- #40 | Upgrades Infinity Edge, empowering it to gain Sword of the Divine Excoriate. Additionally, gain 500 gold and 25% critical strike chance. Excoriate: Gain a random amount of bonus critical strike damage that scales up to 50% of your critical strike chance, with the value of this amount changing every 0.25 seconds. |  |
| ソウルサイフォン | Soul Siphon | ゴールド | S- #28 | Your critical strikes heal you for 12% of damage dealt. Additionally, gain 25% critical strike chance. |  |
| 変質: プリズム | Transmute: Prismatic | ゴールド | S+ #3 | Gain one random Prismatic augment, excluding the other two offerings in your current assortment. |  |
| 運命の武器 | Weapon of Destiny | ゴールド | S+ #1 | The first Legendary Item you buy gets stronger stats with every takedown. | 26.22 弱体化 |
| ブーム＆ベース | The Boom and the Bass | ゴールド | S+ #4 | After casting an Ability, your next Attack within 6 seconds is faster, deals magic damage On-Hit, and grants you Move Speed decaying over 2 seconds. | 26.23 弱体化 |
| ホームガード | Homeguard | シルバー | S- #37 | Gain 100% bonus movement speed. This bonus is lost for 3 seconds after taking damage from champions. |  |
| タンクこそ至高 | Tank It Or Leave It | シルバー | A+ #45 | Gain Critical Defend Chance equal to 100% critical strike chance, up to 50%. Additionally, gain 25% critical strike chance. Critical Defend Chance: Grants you a chance to reduce an instance of damage taken by 20%. |  |
| 狂信的 | Zealot | シルバー | S- #38 | Gain 35% (+ 5% per 100 AP) bonus attack speed and 25% (+ 5% per 100 AP) critical strike chance. |  |

### arammayhem: コンボ欄
- 0件

### メイヘムの調整（wiki。第34波の保存（12/2 13:12）を使い回した）
- 出典: [ARAM: Mayhem](https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem) の「List of mode overrides」と、Module:ChampionData の aram の値（`mayhem_overrides.py`）。
- メイヘムの調整＝ARAM の調整に、メイヘムの上乗せを重ねたもの。メイヘムの表の「changed to X from Y」の Y は ARAM の値（X がメイヘムでの値）。

| チャンプ | ARAM の調整（Module の aram） | メイヘムの表（原文） | wiki の Last changed（Module） |
|---|---|---|---|
| ジン（Jhin） | 与えるダメージ −5%、受けるダメージ +5% | 全般: Special modifiers * Damage received changed to 0% from +5%. | V26.16 |
- wiki のページの編集者の注記（原文）: 「In the table below, assume the fork date of the in-game table to be 25.17, per the latest observations」。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとみられ、今の ARAM の値と同じとは限りません（第30波と同じ）。
- 同じページの「Health relic」の行（原文の要約）: 範囲の回復は、減った体力の22%（通常は16%）。マナの回復も、減ったマナの22%（通常は16%）（第30波と同じ）。

### wiki: ARAM の調整の元のデータ（Module:MapChanges/data/aram。第34波の保存）
- Jhin の行は見つからず（このモジュールに、このチャンプのスキルごとの ARAM の調整の行が無い）。

### Data Dragon 16.23.1: スキル説明とヒント（第24波の DD のまとめ）

#### ジン（Jhin・id Jhin・key 202）

- 称号: 孤高の芸術家 / タグ: Marksman, Mage / 難易度: 6 / リソース: マナ
- P この銃の名は｢囁き｣（Whisper）: ジンの「囁き」は極めて精密に作られた銃である。弾倉は4発、一定の速度でしか発射できないが、最後の弾丸に黒魔術による特殊な効果が生まれ、クリティカル及び減少体力に応じた追加ダメージが発生する。また、クリティカルが発生すると自身の移動速度が増加する。
- Q ｢爆ぜ狂う果実｣（Dancing Grenade）: CD 7/6.5/6/5.5/5 / 射程 550 / コスト 40/45/50/55/60 / 指定した敵ユニットに特殊なグレネードを放り投げる。グレネードは最大4体まで敵ユニットの上を跳ねながらダメージを与え、ユニットを倒すたびに与えるダメージが増加する。
- W ｢死者への狂奏曲｣（Deadly Flourish）: CD 12 / 射程 3000 / コスト 50/55/60/65/70 / 持っている杖から長射程の弾丸を1発発射する。この弾はミニオンおよびモンスターを貫通するが、敵チャンピオンは貫通しない。命中した対象がその前に味方チャンピオン、「女神の足跡」、またはジンからのダメージを受けていた場合、スネア効果を付与する。
- E ｢女神の抱擁｣（Captive Audience）: CD 2 / 射程 750 / コスト 30 / 指定地点に、敵ユニットが上を通過すると花開く「女神の足跡」を設置する。「女神の足跡」は発動すると範囲内の敵ユニットをスロウ状態にし、その後爆発して魔法ダメージを与える。 「死とは、かくも美しい…」 - ジンが敵チャンピオンをキルすると、そのユニットの上で「女神の足跡」が発動し爆発する。
- R ｢終演 -フィナーレ-｣（Curtain Call）: CD 120/105/90 / 射程 （使わない: DD の値が 25000） / コスト 100 / 詠唱とともに「囁き」と手に持った杖を合体させ、長銃へと変形させる。発射される4発の特殊な弾丸は非常に長い射程距離を持ち、ミニオンおよび中立モンスターを貫通して発射する事ができるが、敵チャンピオンを貫通しない。命中した敵に減少体力に応じたダメージを与え、スロウ効果を付与する。最高の技術で大胆かつ繊細に作り上げられた4発目は、より大きな威力を秘めており確実にクリティカルが発生する。
- allytips（味方向け）:
  - ｢死者への狂奏曲｣は超長距離射程を持つ。まずはスネア状態にできる敵を探そう。
  - アルティメットスキルの威力は減少した体力に比例するので、なるべく体力の少ない敵に使用しよう。
  - スキルはリロード中にも使えるので、通常攻撃と上手く組み合わせよう。
- enemytips（敵向け）:
  - ｢死者への狂奏曲｣は、直前の4秒以内にジンの通常攻撃、「女神の足跡」、あるいは味方チャンピオンによるダメージが入っていた場合に当たった敵チャンピオンにスネア効果を付与する。
  - 「女神の足跡」は設置後ステルス状態になるので注意。
  - ジンの通常攻撃は強力だが、4発撃った後にリロードが発生する。攻撃するならこのタイミングを狙おう。

### Data Dragon 16.23.1: アイテムの説明（ジンの表と、あなたの最終ビルド、ほかのプレイヤーの最終ビルドに出たもの。SR の行）
- 出典: 第24波の DD のまとめ（`_items.md`。HTML を除いた説明）。値が空になっている所は、DD の説明文に数値が入っていないものです。

- **コレクター**（The Collector・6676・3000G）: 攻撃力50 脅威10 クリティカル率25% 死 体力が5%未満のチャンピオンにとどめを刺す。 税金 チャンピオンをキルした際、25の追加ゴールドを獲得する。
- **インフィニティ エッジ**（Infinity Edge・3031・3500G）: 攻撃力75 クリティカル率25% クリティカルダメージ30%
- **ドミニク リガード**（Lord Dominik's Regards・3036・3300G）: 攻撃力35 物理防御貫通35% クリティカル率25% ジャイアント スレイヤー 対象チャンピオンの増加体力に応じて、最大15%の追加ダメージを与える。このダメージは増加体力が1500のときに最大になる。
- **ヒュブリス**（Hubris・6697・2800G）: 攻撃力55 脅威18 スキルヘイスト10 エミネンス 直前の3秒以内にダメージを与えていたチャンピオンが倒されると、90秒間攻撃力が0 + キルしたチャンピオンごとに0増加する。
- **ラピッド ファイアキャノン**（Rapid Firecannon・3094・2650G）: 攻撃速度35% クリティカル率25% 移動速度4% 心眼 エネルギー充填状態の通常攻撃が40の追加魔法ダメージを与え、その射程距離が35%増加する。
- **モータル リマインダー**（Mortal Reminder・3033・3000G）: 攻撃力35 物理防御貫通30% クリティカル率25% 重傷 敵チャンピオンに物理ダメージを与えると、3秒間40%の「負傷」を付与する。
- **スイフトネス ブーツ**（Boots of Swiftness・3009・1000G）: 移動速度55 俊足 スロウ効果が25%低下する。
- **バーサーカー ブーツ**（Berserker's Greaves・3006・1100G）: 攻撃速度30% 移動速度45
- **セレイテッド ダーク**（Serrated Dirk・3134・1000G）: 攻撃力20 脅威10
- **ロング ソード**（Long Sword・1036・350G）: 攻撃力10
- **アイオニア ブーツ**（Ionian Boots of Lucidity・3158・900G）: スキルヘイスト10 移動速度45 アイオニアン・インサイト 10のサモナースペルヘイストを獲得する。
- **ガーディアン ブレード**（Guardian's Blade・3177・950G）: 攻撃力30 体力150 スキルヘイスト15
- **ピッケル**（Pickaxe・1037・875G）: 攻撃力25
- **コールフィールド ウォーハンマー**（Caulfield's Warhammer・3133・1050G）: 攻撃力20 スキルヘイスト10
- **ブラッドサースター**（Bloodthirster・3072・3400G）: 攻撃力80 ライフ スティール15% イコルシールド ライフスティールで得た余剰の体力がシールドに変換される。
- **ナイト エッジ**（Edge of Night・3814・3000G）: 攻撃力50 脅威15 体力250 打消し 次に敵から受けるスキルをブロックするスペルシールドを獲得する。
- **アジリティ クローク**（Cloak of Agility・1018・600G）: クリティカル率15%
- **アクシオム アーク**（Axiom Arc・6696・2750G）: 攻撃力55 脅威18 スキルヘイスト20 流転 ダメージを与えてから3秒以内にそのチャンピオンが倒されると、アルティメットスキルの合計クールダウンが一部解消される。

**材料（Data Dragon 16.23.1 の item.json の `from`。コアに出た完成品）**

- コレクター（3,000G） ＝ ピッケル ＋ セレイテッド ダーク ＋ アジリティ クローク
- インフィニティ エッジ（3,500G） ＝ B. F. ソード ＋ ピッケル ＋ アジリティ クローク
- ドミニク リガード（3,300G） ＝ ラスト ウィスパー ＋ ヌーンクィヴァー
- ヒュブリス（2,800G） ＝ セレイテッド ダーク ＋ コールフィールド ウォーハンマー
- ラピッド ファイアキャノン（2,650G） ＝ ジール ＋ 偵察兵のパチンコ
- モータル リマインダー（3,000G） ＝ エクスキューショナー コーリング ＋ ラスト ウィスパー ＋ アジリティ クローク

### wiki: ジン（エージェントの読み取り。`research\jhin_wiki.md` をそのまま入れた）
#### wiki: ジンのスキル（情報欄の「Last changed」は V26.16）
- 出典: LoL wiki（英語版）の `Jhin`・`Jhin/Patch_history`・`Jhin/Strategy` です。2026-12-02 14:55:48〜14:55:54 にスクリプトで保存しました（3つとも 200）。
- 版: Jhin は oldid=4091135（最終編集 2026年10月28日 15:23）です。Patch history は oldid=4052599（最終編集 2026年8月19日 14:28）です。Strategy は oldid=3841194 です。
- 照合に使ったもの: 同じ日に保存した `championdata_raw.lua`（Module:ChampionData。13:12:23 保存）の Jhin の行（4109〜4184行）です。`mapchanges_aram_raw.lua`（Module:MapChanges/data/aram）は、ジンの行が0件でした。DD は `SP\digest\dd\Jhin.md` です。アイテム・ルーン・マップの有無だけ、リポジトリの Data Dragon 16.23.1 と maps.json で見ました。
- 「Last changed」の照合: 情報欄の V26.16 は、ChampionData の `changes = "V26.16"` と、変更履歴のいちばん新しい行（V26.16）と一致します。
- 名前の注: スキルの中の効果名（Death in 4 Acts・Every Moment Matters・Caught Out）は、対応表に無いので英語のままです（日本語名見つからず）。DD は、罠を「女神の足跡」（Lotus Trap）、キルで出る罠を「死とは、かくも美しい…」（Beauty in Death）と書きます。
- 名前の注の続き: ほかのチャンピオンのスキル名（Realm of Death・Wind Wall・Unbreakable・Blade Whirl・Rebuttal・Force Pulse）と、効果名（Hypershot・Spellblade）は英語のままです（日本語名見つからず）。

- **パッシブ**（Whisper）:
  - 日本語名: この銃の名は｢囁き｣（DD）。
  - 効果は2つです。(1) Death in 4 Acts: 4発撃つと弾が切れ、リロードします。4発目は必ず会心（クリティカル）で、減った体力に応じた追加ダメージがあります。(2) Every Moment Matters: 会心率と増加攻撃速度に応じて、攻撃力が増えます。会心のときに、移動速度が上がります。
  - 弾数: 4発です。照合: 説明文「consume ammunition within 4 rounds」、要約「up to 4 times」、DD「弾倉は4発」で一致します。
  - リロード: 弾を撃ち切った直後に、2.5秒かけてリロードします（1か所だけ）。原文「He will reload over 2.5 seconds immediately after expending all rounds」。
  - 残りの弾のリロード: 戦闘から10秒離れ、行動妨害を受けていないと、弾が残っていてもリロードします（1か所だけ）。原文「or withholding leftover rounds after 10 seconds of being out of combat and not being affected by crowd control.」
  - その中断: こちらのリロードは、通常攻撃かスキルで中断されます。原文「The latter reload can be interrupted by declaring an attack or casting an ability.」
  - リロード中: 通常攻撃を出せません（「Jhin is unable to declare basic attacks during the reload time.」）。スキルを止める文はありません。DD のヒント「スキルはリロード中にも使える」と合います。
  - 4発目: 振りかぶりを止められません（uncancellable windup）。必ず会心になります。建物にも会心です。照合: 説明文、V14.2「Fourth shot now has an uncancellable windup against all targets」、V6.4「Death In 4 Acts' final shot's critical strike applies against structures.」で一致します。
  - 4発目の追加ダメージ: 相手の減った体力の 15%/20%/25% の物理ダメージです。説明文の1か所だけです。
  - 追加ダメージのレベル（HTML の吹き出し）: レベル1から 15%、レベル6から 20%、レベル11から 25% です（「data-top-values 1;6;11」）。
  - 追加ダメージの上限: モンスターには800までです（1か所だけ）。V25.14「Now properly notes the damage cap against monsters.」は、上限の書き方を直した行です（数は書いていません）。
  - 追加ダメージの仕様: ライフスティールが効きます（「The missing health damage benefits from life steal.」）。建物には付きません（「does not affect structures」）。
  - 追加ダメージの種類: 「Proc damage」の物理です。パリィで防がれます（吹き出し「This ability will be blocked by effects that mitigate basic attacks.」）。
  - 会心のダメージ（通常攻撃）: 2つの表示です。1つ目「(150% + 22.5%) AD physical damage.」（インフィニティ エッジ を持つと +22.5%）。2つ目「75% of the critical damage champions usually have.」（ふつうのチャンピオンの75%）。
  - 会心のダメージの照合: 情報欄「Crit. DMG 200% ( × 0.75)」、ChampionData の `crit_mod = 0.75`、V26.01「Total critical damage penalty increased to 25% from 14%.」「Base critical strike damage reduced to 150% from 150.5%.」で一致します。
  - 会心のダメージの計算: 200% × 0.75 = 150% です。30% × 0.75 = 22.5% です（計算）。30% は、R の4発目の「(200% + 30%)」と同じ インフィニティ エッジ の値です（DD 16.23.1 の インフィニティ エッジ も「30% Critical Strike Damage」）。
  - 会心の弾速: 会心は少し速い弾です（3000。ふだんは2600）。4発目も3000です（注「The 3000 missile speed for critical strikes also applies to Whisper's 4th shot」）。
  - 攻撃速度: 下がりません。上がるのはレベルの成長だけです（「Jhin's attack speed cannot be reduced, and can only be increased through growth.」）。照合: 要約「Jhin's attack speed cannot increase except by leveling up」、情報欄の「AS ratio 0」、ChampionData の `as_ratio = 0` で一致します。
  - 攻撃力（Every Moment Matters）: 攻撃力（AD）の 4%〜44%（レベルに応じて）を、増加攻撃力として得ます。会心率と増加攻撃速度で、さらに増えます。
  - 攻撃力の係数（2つの表示）: 1つ目「(+ 0.35% per 1% critical strike chance) (+ 0.3% per 1% bonus attack speed)」（1%あたり）。2つ目「(+ 35% critical strike chance) (+ 30% bonus attack speed)」。2つ目は、会心率100%・増加攻撃速度100%のときの分とみられます（推測）。0.35 × 100 = 35、0.3 × 100 = 30 で、数は合います（計算）。
  - レベルごとの値（HTML の表。レベル1〜18。単位 %）: 4 / 5 / 6 / 7 / 8 / 9 / 10 / 11 / 12 / 14 / 16 / 20 / 24 / 28 / 32 / 36 / 40 / 44。式は「4% at + 1% per level up to 9, then + 2% up to 11, then + 4%, capped at level 18」です。
  - 攻撃力の照合: 4%〜44% は、説明文、HTML の表、V8.5「Passive attack damage increased to 4% – 44% (based on level)」で一致します。0.35% と 0.3% は、説明文と V25.06「increased to 0.35% per 1% critical strike chance」「increased to 0.3% per 1% bonus attack speed」で一致します。
  - 攻撃速度なしの最大: 79% です（18レベルの 44% + 会心率100%の 35%）。原文「The maximum modifier without attack speed is 79%.」「35% from critical strike chance on account of the 100% cap.」
  - 攻撃速度の上限を超えた分: 増加攻撃速度は、上限（3）を超えた分も攻撃力になります（「even in excess of an amount that would usually reach the attacks per second cap (3)」）。
  - 攻撃力を下げる効果: 倍率の前にかかります。そのため、ジンには表示より強く効きます（「Attack damage reductions apply before the multiplier」）。
  - 攻撃速度を下げる効果（Cripple）: パッシブの増加攻撃力に効きません。攻撃速度は固定なので、そちらにも効きません。原文「Sources of cripple will not affect Jhin's bonus attack damage from his passive and will ignore his attack speed as it is fixed.」
  - 食い違い（Cripple）: V6.4 は「New Effect: All bonus attack speed is affected by attack speed slows affecting Every Moment Matters' bonus attack damage.」（攻撃速度を下げる効果が、増加攻撃力に効く）です。今の注（効かない）と食い違います。V6.4 を戻す行は、変更履歴に見つからず（両方を記録）。シートは今の注を使います。
  - 例外: モルデカイザー の Realm of Death は、ジンの増加攻撃力を減らします。wiki はこの文に「(unexpected)」（吹き出し「This does not match expectations.」）と付けています。テキストの変換で落ちていたので、HTML で確認しました。
  - 移動速度: 敵への会心で、14%（+ 増加攻撃速度1%につき 0.44%）の移動速度を2秒得ます。照合: 14% は V14.8「Base bonus movement speed increased to 14% from 10%.」と、0.44% は V25.23「Bonus movement speed per bonus attack speed increased to 0.44% from 0.4%.」と一致します。2秒は1か所だけです。
  - 移動速度の仕様（V8.22 の修正）: 増える量は、攻撃が当たったときではなく、撃ったときの攻撃速度で決まります。会心が続くと、会心ごとに計算し直します。
  - W との関係: W でマークのあるチャンピオンに当てると、この移動速度を得ます（W の説明）。
  - 照準: 「Passive」です。対象は「Self, Enemies」です。

- **Q**（Dancing Grenade）:
  - 日本語名: ｢爆ぜ狂う果実｣（DD）。
  - 欄の値: コスト 40/45/50/55/60 マナ。CD 7/6.5/6/5.5/5 秒。詠唱 0.25。射程（TARGET RANGE）550（Edge range）。範囲（EFFECT RADIUS）450（Centered range）。速さ「1800 • 600」。
  - 欄の吹き出し（HTML）: 450 は「Bounce range」（跳ねる範囲）です。1800 は「Initial missile speed」（最初の弾速）です。600 は「Bounce missile speed」（跳ねるときの弾速）です。
  - CD の照合: 欄、パッチ履歴ページの吹き出し「COOLDOWN: 7 / 6.5 / 6 / 5.5 / 5」、DD で一致します。
  - コストの照合: 欄、V6.7「Mana cost increased to 40 / 45 / 50 / 55 / 60」、DD で一致します。
  - 射程の照合: 550 は、欄と DD の射程 550 で一致します。
  - 1か所だけ（欄）の値: 詠唱 0.25、範囲 450、速さ 1800・600。
  - 跳ね方: 対象の敵に投げます。近くの敵へ、さらに最大3回跳ねます（合計4体）。まだ当たっていない、いちばん近い敵を優先します。原文「can bounce to up to three additional nearby enemies, prioritizing the closest enemy that has not been hit.」照合: DD「最大4体まで敵ユニットの上を跳ねながら」と一致します。
  - ダメージ: 44/69/94/119/144 (+44/51.5/59/66.5/74% AD) (+60% AP) の物理ダメージです。照合: V14.8「Minimum base damage reduced to 44 / 69 / 94 / 119 / 144」「Minimum AD ratio increased to 44 / 51.5 / 59 / 66.5 / 74% AD」と一致します。AP の係数は1か所だけです。
  - 倒したときの増加: 当たった敵が、次に跳ねる前に倒れると（原因は問わない）、ダメージが35%増えます。原文「The grenade's damage is increased by 35% whenever an enemy hit by the grenade is killed by any means before it strikes its next target.」
  - 増加1回の量: 15.4/24.15/32.9/41.65/50.4 (+15.4/18.025/20.65/23.275/25.9% AD) (+21% AP) です。基礎の35%と一致します（計算）。
  - 最後の跳ねの最大: 90.2/141.45/192.7/243.95/295.2 (+90.2/105.575/120.95/136.325/151.7% AD) (+123% AP) です。基礎 + 増加3回（2.05倍）と一致します（計算）。今のページの表示は、足し算で重なる計算です。
  - 食い違い（増え方）: V6.7 の最大値「123.01 / 184.52 / 246.03 / 307.54 / 369.05」は、基礎の 1.35³ 倍（約2.46倍）です（かけ算で重なる計算）。V10.25 の最大の係数「71.75 / 87.125 / 102.5 / 117.875 / 133.25% AD」は、最小の係数の 2.05倍です（足し算の計算）。
  - 食い違いの続き: かけ算から足し算に変わった行は、変更履歴に見つからず（両方を記録）。シートは今のページの表示（足し算）を使います。
  - 経緯（V10.2 の修正）: ジン自身が、直前に跳ねた相手を倒したときも増えます。原文「Undocumented: The grenade's damage is now properly increased if Jhin kills the target the grenade last bounced off.」（February 2nd Hotfix）。
  - スペルシールド: 跳ね返りは止まりません（「Spell shield will not prevent the canister from bouncing.」）。
  - 取り消し: 詠唱中に、対象が対象にできなくなる・死ぬ・遠くに離れる・見えなくなると、Q は取り消されます。CD もコストもかかりません。
  - ミニオンの反応: 敵チャンピオンに当てると、敵ミニオンに狙われます（「Minion Aggro: Drawn」。V8.2「Now draws nearby minion aggro when targeting an enemy champion.」）。
  - 防がれ方: スペルシールドは「See Notes」（上の注）です。投射物として止められます（吹き出し「This ability will be intercepted by Yasuo's Wind Wall, Braum's Unbreakable, Samira's Blade Whirl, and Mel's Rebuttal.」）。
  - ダメージの種類と照準: 「Area damage」の物理です。照準は「Unit」（対象を指定）です。

- **W**（Deadly Flourish）:
  - 日本語名: ｢死者への狂奏曲｣（DD）。DD は、足止めを「スネア」と書きます（wiki は Root）。
  - 欄の値: コスト 50/55/60/65/70 マナ。CD 12 秒。詠唱 0.75。射程「2520 • -20」（Edge range）。幅 80（Edge range）。
  - 欄の吹き出し（HTML）: 2520 は「Estimated」（推定の値）です。−20 は「Backwards range」（後ろ方向の射程）です。
  - CD の照合: 欄、パッチ履歴ページの吹き出し「COOLDOWN: 12」、V9.14「Cooldown reduced to 12 seconds from 14.」、DD で一致します。
  - コストの照合: 欄、V13.1b「Mana cost reduced to 50 / 55 / 60 / 65 / 70」、DD で一致します。
  - 射程の食い違い: wiki は 2520（推定）です。DD は 3000 です（両方を記録）。wiki の中では、欄の1か所だけです。
  - 1か所だけ（欄）の値: 詠唱 0.75、幅 80。
  - マーク（自動効果）: 罠を咲かせた敵チャンピオンと、ジンか味方チャンピオンからダメージを受けた敵チャンピオンに、4秒のマーク（Caught Out）が付きます。原文「Enemy champions that trigger a Lotus Trap to bloom or are damaged by Jhin or allied champions are marked for 4 seconds.」
  - マークの照合: 4秒は、説明文、Strategy の Tips、DD の敵向けのヒント「直前の4秒以内」で一致します。「ジンのダメージなら何でも」は、V8.5「Any of Jhin's damage now marks enemy champions with Caught Out」と一致します。
  - マークが出る条件: W でスネアにできるときだけ出ます。W の CD が4秒より長いときと、W のランクが0のときは出ません。原文「The Caught Out mark only appears if Deadly Flourish can potentially root the target, and will not if the ability's cooldown is longer than 4 seconds or isn't ranked up.」
  - 発動: 指定した方向に撃ちます。直線上の敵すべてに物理ダメージを与えます。敵チャンピオンに当たると止まります。ミニオンへのダメージは25%少なくなります。照合: DD「ミニオンおよびモンスターを貫通するが、敵チャンピオンは貫通しない」と合います。
  - ダメージ: 70/105/140/175/210 (+50% AD) の物理ダメージです。照合: V25.23「Base damage increased to 70 / 105 / 140 / 175 / 210」、V6.17「AD ratio reduced to 50% AD from 70% AD.」で一致します。
  - ミニオンへのダメージ: 52.5/78.75/105/131.25/157.5 (+37.5% AD) です（75%。計算で一致）。モンスターには100%です（V12.8「Damage against monsters increased to 100% from 75%.」）。
  - スネア（Root）: マークのあるチャンピオンに当たると、1.25/1.5/1.75/2/2.25 秒のスネアです。照合: 説明文と V12.8「Root duration increased to 1.25 / 1.5 / 1.75 / 2 / 2.25 seconds」で一致します。
  - スネアのときの移動速度: マークのあるチャンピオンに当てると、パッシブ（Every Moment Matters）の移動速度を得ます。
  - 撃つ位置: 詠唱の始めにいた場所から撃ちます（「This ability will cast from wherever the caster is at the start of the cast time.」）。フラッシュ などを使うと、向きは保たれません。
  - 弾の扱い: 実際には飛ぶ弾ではありません。ただし、見た目が弾なので、投射物を止める効果で止められます。原文「special-cased to be intercepted by valid counters because it looks like a blockable missile, even though it functionally is not a missile.」照合: V25.13 か V25.12 の「Now has projectile interactions under all circumstances.」と合います。
  - ダメージの種類: 当たったチャンピオンには「spell damage」（単体のスキル）、ほかの敵には「Area damage」（範囲）です。
  - 不具合1: ホライゾン フォーカス の Hypershot が発動しません。wiki は「(bug)」（吹き出し「This is not intended.」）と付けています。テキストの変換で落ちていたので、HTML で確認しました。
  - 不具合2: チャンピオン以外に化けた ニーコ には効きません（同じく「(bug)」）。
  - 防がれ方: スペルシールドで防がれます。投射物として止められます（Q と同じ吹き出し）。照準は「Direction」（方向）です。

- **E**（Captive Audience）:
  - 日本語名: ｢女神の抱擁｣（DD）。罠は「女神の足跡」（DD）です。
  - 欄の値: コスト「30 Mana + 1 Charge」（マナ30と1チャージ）。CD 2 秒。詠唱 0.25。チャージの回復（RECHARGE）24/21.5/19/16.5/14 秒。射程（TARGET RANGE）750。当たり判定（COLLISION RADIUS）160（Edge range）。範囲（EFFECT RADIUS）「260 • 260」。
  - 欄の吹き出し（HTML）: 160 は「Trigger radius」（踏む判定の半径）です。1つ目の 260 は「On-trigger reveal and explosion radius」（発動時に見える範囲と爆発の半径）です。2つ目の 260 は「Trap sight radius」（罠の視界の半径）です。
  - CD の照合: 2秒（使った後の待ち時間）は、欄と DD の CD 2 で一致します（wiki の中では1か所だけ）。
  - チャージの回復の照合: 欄、同じページの下の吹き出し（Jhin.txt 2511行）「RECHARGE: 24 / 21.5 / 19 / 16.5 / 14」、V12.8「Recharge timer reduced to 24 / 21.5 / 19 / 16.5 / 14 seconds」で一致します。
  - コストの照合: マナ30は、欄、V13.1b「Mana cost reduced to 30 at all ranks」、DD で一致します。
  - 射程の照合: 750 は、欄と DD の射程 750 で一致します。
  - 1か所だけ（欄）の値: 詠唱 0.25、当たり判定 160、範囲 260・260。
  - 最大チャージ: 2です。照合: 説明文「up to a maximum of 2」、要約「holding up to two」、Strategy「can only hold 2 traps at once」で一致します。
  - 設置: 着地してから1秒でステルスになります。最大180秒残ります。罠の周りの視界を出します。照合: 1秒は、説明文とペットの節「after 1 second」で一致します。180秒は、説明文と V9.8「Trap duration increased to 180 seconds from 120.」で一致します。
  - 発動: 敵が触れると咲きます。そのとき範囲にいた敵を、4秒見えるようにします。照合: 説明文とペットの節「revealing all enemies on top of it for 4 seconds」で一致します。
  - スロウ: 咲いた罠は、2秒の間、範囲の敵を35%遅くします。その後に爆発します。照合: 説明文とペットの節「winding down over 2 seconds, during which it slows all enemies within by 35%」で一致します。
  - ダメージ: 20/80/140/200/260 (+120% AD) (+100% AP) の魔法ダメージです。照合: 説明文とペットの節（Bloom）で一致します。
  - 減るとき: ミニオンと、1秒以内に別の罠に当たったチャンピオン・モンスターには65%です。13/52/91/130/169 (+78% AD) (+65% AP) です（計算で一致）。
  - 減るときの表示（ペットの節。2つの表示）: 1つ目「65% damage」。2つ目「13 / 52 / 91 / 130 / 169 (+ 78% AD) (+ 65% AP) magic damage」。
  - モンスター: 100%です（V12.8「Damage against monsters increased to 100% from 65%.」）。
  - キルで出る罠（Beauty in Death）: 敵チャンピオンを倒すと、その場所に咲いた罠が出ます。チャージは使いません（「Beauty in Death does not consume Lotus Trap charges.」）。分身を倒しても出ません。
  - マークとの関係: 罠を咲かせた敵チャンピオンには、W のマークが付きます（W の説明）。見えるようにする効果の名前も「Caught Out」で、R と共通です（注）。
  - 罠の体力（ペットの節）: 体力3です。チャンピオンの通常攻撃は、1回で1ダメージです（「1 from ranged and melee champion basic attacks」）。種類は「Ward」です。倒すと 10 ゴールド、経験値0です。欄の「Attack range」は 260 です。
  - 罠の見つかり方: 罠を見つける効果には、いつでも見つかります（「remaining vulnerable to trap-revealing effects at all times」）。
  - 投射物を止める効果: ヤスオ の Wind Wall か ブラウム の Unbreakable に当たると、罠が止まります（「The Lotus Trap will stop upon encountering a Wind Wall or Unbreakable.」）。
  - 防がれ方: スペルシールドで防がれます。投射物の扱いは「See Notes」（上の注）です。ダメージの種類は「Area damage」の魔法です。照準は「Location」（地点）です。

- **R**（Curtain Call）:
  - 日本語名: ｢終演 -フィナーレ-｣（DD）。
  - 欄の値: コスト 100 マナ。CD 120/105/90 秒。詠唱「1 • 0.25」。射程 3500（Centered range）。幅 160（Edge range）。角度 60°。速さ 5000。
  - 欄の吹き出し（HTML）: CD は「Starts post-effect」（効果が終わってから CD が始まる）です。詠唱の 1 は「Active」（発動）、0.25 は「Recast」（撃つたび）です。3500 は「Missile range」です。160 は「Missile width」です。60° は「Estimated」（推定の値）です。
  - CD の照合: 欄、パッチ履歴ページの吹き出し「COOLDOWN: 120 / 105 / 90」、DD で一致します。
  - コストの照合: 欄と DD で一致します。
  - 射程: 3500 は欄の1か所だけです。DD は 25000 です（使いません）。
  - 1か所だけ（欄）の値: 詠唱 1・0.25、幅 160、角度 60°、速さ 5000。
  - 発動: 最大10秒、構えます（チャネリング）。その間に4回撃てます（1か所だけ）。原文「Jhin channels for up to 10 seconds, transforming his weapon into a cannon and gaining the ability to recast Curtain Call 4 times within the duration.」
  - 撃つ: 詠唱に入って0.2秒後に撃ちます。弾の通り道の視界を0.5秒出します。1回ごとに1秒の固定の CD があります（吹き出し「Unaffected by ability haste」＝スキルヘイストが効かない）。
  - 当たる相手: 敵チャンピオンに当たると止まります。そのチャンピオンを、0.5秒の間80%遅くします。2秒見えるようにします。
  - スロウの照合: 80% と2秒（見える時間）は1か所だけです。0.5秒は、説明文と V7.4「Slow duration reduced to 0.5 seconds from 0.75.」で一致します。
  - ダメージ: 1発 64/128/192 (+25% AD) 〜 256/512/768 (+100% AD) の物理ダメージです。相手の減った体力に応じて 0%〜300% 増えます。
  - ダメージの照合: V14.20「Minimum base damage reduced to 64 / 128 / 192」「Maximum base damage reduced to 256 / 512 / 768」と、V11.16「Minimum AD ratio increased to 25% AD」「Maximum AD ratio increased to 100% AD」で一致します。最大 = 最小 × 4 です（計算）。
  - 増え方（HTML の吹き出し）: 減った体力1%につき3%です。減った体力 0/10/20/30/40/50/60/70/80/90/100% で、増加は 0/30/60/90/120/150/180/210/240/270/300% です。照合: 0%〜300% は、説明文と V9.8「Damage multiplier increased to 0% – 300%」で一致します。
  - 4発目: 会心で「(200% + 30%)」のダメージです（30% は インフィニティ エッジ のアイコン付き）。最小 128/256/384 (+50% AD)、最大 512/1024/1536 (+200% AD) です。1〜3発目の2倍と一致します（計算）。V10.23「Fourth shot critical strike damage unchanged at 200%.」とも合います。
  - 4発目と通常攻撃の比べ: R の4発目は 200% です。通常攻撃の会心（150%）より高い値です。
  - 範囲の見え方: 最初に使うと、全体に音楽が流れます。範囲は、いつも両チームに見えます。原文「Curtain Call plays music globally when first activated and its range is always visible.」「The opening sound effect and area of range are audible and visible to both teams.」照合: V6.17「Clarity: Enemies now have an indicator for the max range of Curtain Call.」と合います。
  - 撃てる方向: 構えたときの前方に固定です（「Curtain Call's shooting range is fixed in front of Jhin.」）。撃つたびに、その方向を向きます。構えている間は、視界が広くなります。
  - 撃つ位置: 詠唱の終わりにいる場所から撃ちます。
  - スキルの使用として数える: 1回撃つごとに、スキルを使ったと数えます。原文「Each cast counts as an ability activation for the purposes of on-cast effects such as Spellblade and triggering Force Pulse's passive.」（カサディン の Force Pulse）。
  - ランク: 構えている間に R のランクを上げると、最後の CD が変わります。
  - 中断（構えている間）: 通常攻撃・スキル・移動で中断します。消耗品は使えます。死亡と、構えを止める行動妨害でも中断します。
  - 構えている間のアイテム: シュレリアの戦歌・妖夢の霊剣・ランデュイン オーメン は使えます。ヘクステック ロケットベルト は使えません。ほかの発動アイテムは、使うと中断します。
  - 構えている間のサモナースペル: バリア・クラリティ・クレンズ・イグゾースト・ゴースト・ヒール・イグナイト・スマイト は使えます。フラッシュ と、ヘクステックフラッシュネイター の Hexflash（日本語名見つからず）は使えません。テレポート・リコール は中断します。
  - 中断（詠唱中）: 通常攻撃・スキル・移動はできません。アイテムは上の3つだけ使えます。消耗品は使えます。サモナースペルは上の8つが使えます。フラッシュ・テレポート・リコール・Hexflash は使えません。死亡で中断します（蘇生で守られているときを除く）。
  - 構えを止める行動妨害（HTML の吹き出し）: Airborne（打ち上げ）、Disrupt、強制行動（Berserk・Charm・Fear・Flee・Taunt）、Silence・Polymorph、Sleep、Stasis、Stun・Suspension、Suppression です。原文「This ability has a channeled effect that will be interrupted by crowd control types that inhibit the casting of abilities and spells」。
  - 構えを止める行動妨害の注: 吹き出しの続きは「movement channels will also be interrupted by crowd control types that inhibit movement itself, which includes Ground and Root.」です。R は、動くと中断する構えです（中断の表の「Movement: Interrupts」）。動きながらの構えではありません。
  - ダメージの種類: チャンピオンには「spell damage」（単体のスキル）、ほかの敵には「Area damage」です。
  - 防がれ方: スペルシールドで防がれます。投射物として止められます（Q と同じ吹き出し）。照準は「Direction」（方向）です。

- **基本ステータス**:
  - 照合のもと: 情報欄の値と、ChampionData（Jhin の行）です。下の値は、特に書かない限り、両方で一致します。
  - 体力: 655（成長 +107）。照合: V12.10「Base health increased to 655 from 585.」「Health growth increased to 107 from 93.」。
  - マナ: 300（+50）。変更履歴に、この値の行は見つからず。
  - 体力回復（5秒あたり）: 3.75（+0.55）。照合: V8.11「Base health regeneration reduced to 3.75 from 6.」、V6.4「Health regen growth increased to 0.55 from 0.5」。
  - マナ回復（5秒あたり）: 6（+0.8）。変更履歴に、この値の行は見つからず。
  - 物理防御: 24（+4.7）。照合: V8.11「Base armor reduced to 24 from 29.」、V12.10「Armor growth increased to 4.7 from 3.5.」。
  - 魔法防御: 33（+1.1）。照合: V26.16「Base magic resistance increased to 33 from 30.」「Magic resistance growth reduced to 1.1 from 1.3.」。
  - 攻撃力: 61（+4.4）。照合: V25.23「Base attack damage increased to 61 from 59.」、V14.20「Attack damage growth reduced to 4.4 from 4.7.」。
  - 移動速度: 330。照合: V6.4「Movement speed increased to 330 from 325.」。
  - 通常攻撃の射程: 550（遠隔）。照合: 情報欄、通常攻撃の欄「ATTACK RANGE: 550」、ChampionData の `range = 550`。
  - 捕捉範囲（Acq. radius）: 800。照合: 情報欄、通常攻撃の欄、ChampionData。
  - 攻撃速度: 0.625（成長 +3%）。照合: 情報欄と ChampionData の `as_base = 0.625`・`as_lvl = 3`。
  - 攻撃モーション（Windup%）: 15.625% です。ChampionData の `attack_cast_time = 0.25`・`attack_total_time = 1.6` から、0.25 ÷ 1.6 = 0.15625 で合います（計算）。
  - AS ratio: 0 です。照合: 情報欄と ChampionData の `as_ratio = 0`。増加攻撃速度で攻撃速度が上がらないこと（パッシブ）と合います。
  - Bonus AS: 0% です（情報欄だけ）。
  - 弾速: 2600（会心は3000）。照合: 情報欄、通常攻撃の欄「SPEED: 2600 • 3000」（吹き出し「Standard missile speed」「Critical strike missile speed」）、ChampionData の `missile_speed = 2600`。
  - 通常攻撃の防がれ方: パリィで防がれます。投射物として止められます（吹き出しは Q と同じ4つ）。
  - 会心のダメージ: 「200% ( × 0.75)」です（パッシブの欄を参照）。
  - 当たり判定: Gameplay radius 65 です（情報欄だけ）。Selection radius 120、Pathing radius 35、Selection height 155 です。
  - 18レベルの値（計算）: 体力 2474、マナ 1150、物理防御 103.9、魔法防御 51.7、攻撃力 135.8（パッシブの分を除く）、体力回復 13.1、マナ回復 19.6 です。
  - 18レベルの値の式: 「基礎 + 成長 × 17」を使いました（18レベルのときの値）。この式は、ジンのページにはありません。攻撃速度は、AS ratio 0 のときの成長の扱いがページから分からないので、計算していません。
  - 情報欄: 発売 2016-02-01（V6.2）。クラス Marksman・Catcher（旧分類 Marksman・Mage）。ロール Bottom。タグ「Long Range」「Burst」「Physical」。遠隔。リソースはマナ。適応型は Physical。
  - 情報欄の目安: Damage 3、Toughness 1、Control 2、Mobility 1、Utility 1 です。難易度は「difficulty rating of 2」です（HTML。ChampionData も `difficulty = 2`）。Style は「20」です（HTML の title。ChampionData も 20）。
  - HTML のカテゴリ: 「Execution champion」「Haste champion」「Root champion」「Slow champion」「Champions with critical strike ratios」「Champions with modified base critical strike damage」「Champions with map-specific balancing」などがあります。
  - モード別（情報欄の Special statistics。タブ名は HTML で確認）: Swiftplay のタブは空です。ARAM は「Damage Dealt -5%」「Damage Received +5%」です。下の表に書きます。

- **値段**: 1234 BE / 880 RP（情報欄「Store price: 1234 | 880」、HTML のカテゴリ「1234 BE champion」「880 RP champion」、ChampionData の `be = 1234`・`rp = 880` で一致。Trivia にも「Jhin's Blue Essence cost is 1234.」）

- **変更履歴**:
  - V26.19〜V26.23: 読めた範囲に変更なし。いちばん新しい行は V26.16 です。
  - その根拠の注: 12/2 13:12 に保存した ChampionData も `changes = "V26.16"` です。ただし、ページの最終編集は Patch history が 2026年8月19日、Jhin が 2026年10月28日です。そのあとのパッチの変更が、まだ載っていない可能性はあります（推測）。
  - V26.16: 基本ステータスだけです。原文「Base magic resistance increased to 33 from 30.」「Magic resistance growth reduced to 1.1 from 1.3.」。18レベルの魔法防御は 52.1 → 51.7 です（計算）。
  - それより前の大きな変更1（会心。V26.01）: 会心ダメージの減少が 14% → 25% になりました（「Total critical damage penalty increased to 25% from 14%.」）。基本の会心ダメージは 150.5% → 150% です（「Base critical strike damage reduced to 150% from 150.5%.」）。
  - それより前の大きな変更2（V25.23）: 基礎攻撃力 59 → 61 です。パッシブの移動速度の係数は、増加攻撃速度1%あたり 0.4% → 0.44% です。W の基礎ダメージは 60/95/130/165/200 → 70/105/140/175/210 です。
  - それより前の大きな変更3（V14.20）: R の最小の基礎ダメージが 64/154/244 → 64/128/192、最大が 256/616/976 → 256/512/768 に下がりました。攻撃力の成長は 4.7 → 4.4 です。
  - 参考（V25.06）: パッシブの攻撃力の係数が上がりました（会心率1%あたり 0.3% → 0.35%、増加攻撃速度1%あたり 0.25% → 0.3%）。
  - 参考（V25.13 か V25.12）: W が、どんなときも投射物として止められるようになりました（以前は ヤスオ の Wind Wall だけが特別に止めていた）。

#### wiki: モード別の違い（Map-Specific Differences）
| スキル | 違い（原文） |
|---|---|
| パッシブ | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena の違いだけです。使いません） |
| Q | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena の違いだけです。使いません） |
| W | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena の違いだけです。使いません） |
| E | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena の違いだけです。使いません） |
| R | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena の違いだけです。使いません） |
| 基本ステータス（情報欄の Special statistics） | ARAM: 「Damage Dealt -5%」「Damage Received +5%」 / Swiftplay: 記載なし（タブが空）（Arena のタブも空です。Nexus Blitz・One For All・Ultimate Spellbook は ±0% です。Ultra Rapid Fire は「Damage Dealt +1%」「Damage Received +0%」です。使いません） |

- タブの確認: HTML の Map-Specific Differences の節は5つ（パッシブ・Q・W・E・R）です。見出しは、5つとも「Arena differences」だけです。HTML の `data-title="ARAM"` と `data-title="Swiftplay"` は、情報欄の Special statistics のタブの1つずつだけです。
- テキストの注: テキストでは、Special statistics の値が5組（−5%/+5%、+0%/+0%、+0%/+0%、+1%/+0%、+0%/+0%）だけ並びます。タブは7つ（Swiftplay・ARAM・Arena・Nexus Blitz・One For All・Ultra Rapid Fire・Ultimate Spellbook）です。Swiftplay と Arena のタブが空なので、数が合いません。どの値がどのタブかは、HTML で確かめました。
- 補足の照合: ChampionData の `aram`（`dmg_dealt = 0.95`、`dmg_taken = 1.05`）と `urf`（`dmg_dealt = 1.01`、`dmg_taken = 1`）は、情報欄の ARAM と Ultra Rapid Fire のタブと一致します。
- 補足の照合の続き: Module:MapChanges/data/aram（`mapchanges_aram_raw.lua`）に、ジンの行はありません（0件）。スキルの ARAM の違いが無いことと合います。
- メイヘムの上乗せ: ジンのページには書かれていません。`SP\digest\mayhem_overrides.md`（ARAM: Mayhem のページの表）では「Damage received changed to 0% from +5%.」です。与えるダメージ（−5%）は、メイヘムの表に行がありません（ARAM の値のまま）。
- 注: Arena の違いの全文（使いません）: パッシブ「Critical strike bonus movement speed per 1% bonus attack speed changed to 0.6%.」。Q「Base damage changed to 65 / 110 / 155 / 200 / 245.」「AD ratio changed to 70 / 80 / 90 / 100 / 110% AD.」。W「Base damage changed to 70 / 115 / 160 / 205 / 250.」「Root duration changed to 1.75 / 2.125 / 2.5 / 2.875 / 3.25 seconds.」。E「Slow strength changed to 50%.」。R「Base damage changed to 144 / 294 / 444.」「AD ratio changed to 44% AD.」「Cooldown changed to 45 / 30 / 15 seconds.」。

- **ARAM: Mayhem** の記載: 読めた範囲に無し（Jhin.txt・Jhin_Patch_history.txt・Jhin_Strategy.txt と、元の HTML 3つで「Mayhem」「KIWI」は0件）。
- 参考（ジンのページの外）: ARAM: Mayhem のページ（`aram_mayhem_raw.txt` 220〜221行）の Headliner「Maestro」は、ロゴのファイル名が「Maestro Jhin Headliner mayhem logo.png」です。効果は「Augment selection screens now contain four offerings of augments, rather than three.」です。ジンのスキルとは関係がありません。
- **読めた範囲**:
  - テキスト: Jhin.txt は1〜2568行（全部）です。Jhin_Patch_history.txt は1〜721行（全部）です。Jhin_Strategy.txt は1〜268行（全部）です。
  - Jhin.html: Grep と抜き出しで補いました。Special statistics のタブ、Map-Specific Differences の5つの節、欄の吹き出し（通常攻撃・Q・W・E・R）、レベルと減った体力の表（パッシブ・R）、「(bug)」「(unexpected)」「Estimated」の印、R の中断の表、値段のカテゴリ、難易度と Style、「Mayhem」「KIWI」「Swiftplay」「ARAM」の検索です。
  - Jhin_Patch_history.html と Jhin_Strategy.html: 「Mayhem」「KIWI」「Swiftplay」「ARAM」の検索、最終編集日、Strategy の Synergies の表の左右、Champion Spotlight の中身（YouTube の動画だけ）を見ました。
  - 照合のために、`championdata_raw.lua` の4109〜4184行（Jhin）を読みました。`mapchanges_aram_raw.lua` と `aram_mayhem_raw.txt` は、「Jhin」の検索だけです（後者は該当の2か所の前後も読みました）。

#### wiki: Strategy（最終編集 2024年12月16日 01:03。アーカイブ）
- アーカイブ: はい。バナー「the League of Legends Wiki has decided to retire strategy pages」と、「This page continues to exist for archive purposes.」があります。
- 最終編集: HTML の「This page was last edited on 16 December 2024, at 01:03.」です。版は oldid=3841194 です。
- 中身: Champion Spotlight（YouTube の動画だけ）、Recommended Items（SR・Twisted Treeline・Howling Abyss の表）、Tips、Playstyle（Laning・Skirmishing・Teamfights）、Ability Usage、Runes、Items、Synergies & Counterpicks です。
- 要約（メイヘムに関わる「合う」の文を先に書きます。数値は使いません。SR のレーン・ジャングルの文は要約に入れません。かっこの数字は下の照合の番号です）:
  - W は射程がとても長いです。戦いに近づくときは、スネアにできる（マークのある）敵を先に探します（1・2）。
  - 味方の行動妨害やダメージの後に W を撃つと、遠くから確実にスネアにできます（23）。
  - 集団戦では、後ろに立ちます。罠で柔らかい味方を守ります。マークのある敵に W を狙います（58）。
  - Q で、集まった敵を削ります（50）。敵が逃げ始めたら、R で残りを仕留めます（59）。
  - R は、戦いの始めに先に撃つこともできます（60）。R のスロウで、敵の前衛の前進を遅らせ、逃げる敵を止めます（64）。
  - R の弾は、最初に当たったチャンピオンで止まります。そのため、敵は硬い味方の後ろに隠れるか、逃げることになります（65）。
  - R の後も、W でマークのある敵をスネアにして、味方の追撃を助けます（66）。
  - R の範囲は遠くまで届きますが、角度が決まっています。近すぎると狙われます。遠すぎると、R の後に役に立ちません。戦いが動くと、範囲から外れます（54・55）。
  - うまい位置なら、R で遠くから削り、最後は近くで仕留めます（56）。
  - R は、体力が満タンの敵には弱いです。弱った敵、逃げる敵を狙います（3・4）。
  - R は、減った体力が多いほど強くなります。倒しきれる「ちょうどよい体力」で撃ちます。最大の体力が多い相手ほど、その体力は低くなります（101・102・103）。
  - R の最大（300%）は体力0のときだけです。ほぼ死んでいる相手に撃つのは、むだになりやすいです（105）。
  - R の4発目は、ほかの弾の2倍以上です（34）。R とパッシブの4発目は、どちらも体力が少ない相手に強い「execute」です（31・32・35）。
  - R は、行動妨害で止められる危険が無いときに使います（96）。スネア・スロウ・ブラインドでは止まりません（97）。
  - 罠は、逃げるためと、行動妨害のつなぎのために、1つ残しておきます（84）。2つまでしか持てないので、2つ目はすぐ置きます（86・87）。
  - 罠 → W の流れ: 敵を罠のほうへ追い込みます。敵が罠を踏むと、マークとスロウが付きます。すぐ W を当てると、罠の範囲の中でスネアにできます（12・44・45）。
  - Q は、まだ当たっていない、いちばん近い敵へ跳ねます。体力の少ない敵やチャンピオンを優先しません。同じ敵に2回は跳ねません（75・76）。
  - Q の最初の対象と、跳ねる数を選ぶと、強くなった跳ね返りをチャンピオンに当てられます（77・78）。
  - Q の跳ねる時間は、距離で決まります。その間に通常攻撃で1体倒すと、次の跳ね返りが強くなります（80・81）。
  - W はほぼ一瞬で届きます。狙うときは、詠唱の時間だけを考えます（82）。
  - リロード中も、スキルは使えます。弾が無い時間を、スキルで埋めます（5・6）。4発目は、しばらく持っておけます（109）。
  - ジンには、硬い前衛と、味方の行動妨害が必要です（68）。長い射程と罠で、偵察と狙撃ができます（69）。
  - パッシブのため、攻撃速度は攻撃力になります（118）。会心率も、攻撃力と会心のダメージを伸ばします（121）。
  - 敵から見ると: 4発目の後のリロードが、近づく時間です（10・11・18）。最後の弾が近いときは、下がります（19）。
  - 敵から見るとの続き: Q の跳ね返りがあるので、仲間の近くに立たないようにします（20・21）。硬い味方を前に立てると、W と R の弾を止め、罠も踏めます（25）。R の弾は、体力の割合が高い味方が受けます（33）。ブラウム の Unbreakable は、ジンのダメージの多くを止めます（29）。
- **Strategy の文の照合**:
  - 数えた対象: 本文の文160です。見出し、バナー、冒頭の引用句、Synergies の見出し（チャンプ名と称号）、Recommended Items の表、出典は数えていません。番号の後ろは Jhin_Strategy.txt の行です。
  - 文の区切り: ピリオド・感嘆符・疑問符で分けました。引用符の中で終わる「This is known as an "execute."」（L122）だけ、手で分けました。
  - 照合の決め方: 「合う」は、今のページ（スキルの説明・注・欄・情報欄）に根拠があるものだけです。強さ・相性・好みの評価の文は「確かめられない」です。
  - 照合の決め方の続き: アイテムとルーンの文は、今もあるか（DD 16.23.1 の SR（11）・ARAM（12）の行）だけを見ます。勧めとしては使いません。SR のレーン・ジャングル・オブジェクトの文も、仕組みが合えば「合う」にします（メイヘムの要約には使いません）。
  - 半分だけ合う文: 文の主な主張で分けました。要約には、根拠のある部分だけを使いました。
  - 合う 1（L94）: W は射程がとても長い。→ 欄の 2520（推定）、DD 3000。
  - 合う 2（L94）: スネアにできる敵を先に探す。→ マークのある敵チャンピオンだけをスネアにします。
  - 合う 3（L96）: R は満タンの敵に弱い。→ 減った体力 0% で増加 0%（最大の4分の1）。
  - 合う 4（L96）: 弱って逃げる敵を狙う。→ 3 と同じ根拠です。射程 3500。
  - 合う 5（L98）: リロード中もスキルを使える。→ リロード中に止まるのは通常攻撃だけです（「unable to declare basic attacks」）。DD のヒントも同じです。
  - 合う 6（L98）: その時間をスキルで埋める。→ 5 と同じ根拠です。
  - 合う 8（L104）: 見えない罠を置く。→ 1秒でステルス、180秒残る。
  - 合う 9（L104）: 足元に注意。→ 8 と同じ根拠です。
  - 合う 10（L106）: 4発目の後に弾が切れる。→ 4発、リロード 2.5秒。
  - 合う 11（L106）: その間に飛び込む。→ リロード中は通常攻撃が出せません。
  - 合う 12（L108）: 罠の中で W に当たると、爆発の中でスネアになる。→ 罠を咲かせるとマーク。スロウ2秒の後に爆発。
  - 合う 17（L112）: パッシブに気を配る。→ 弾の数とリロード、4発目の会心。
  - 合う 18（L112）: リロード中に近づく。その後、遅い攻撃が3発要る。→ リロード中は攻撃なし。4発目が会心。攻撃速度は上がりません。
  - 合う 19（L112）: 最後の弾が近いと、急に大きなダメージが来る。→ 4発目の会心と、減った体力の追加ダメージ。
  - 合う 20（L114）: 仲間の近くに立たない。→ Q は 450 の範囲で近くの敵へ跳ねます。
  - 合う 21（L114）: 弱った仲間が倒れて跳ねてくると強い。→ 倒すと +35%。
  - 合う 22（L116）: W は細いスキルショット。→ 幅 80、詠唱 0.75秒。「簡単に避けられる」の程度は確かめられません。
  - 合う 23（L116）: 味方の行動妨害を待ち、遠くから確実にスネア。→ 味方チャンピオンのダメージでマーク。射程が長い。
  - 合う 25（L118）: 硬い味方が先に立つと、W と R を止め、罠を踏める。→ W と R は最初のチャンピオンで止まります。罠は敵が触れると咲きます。
  - 合う 29（L120）: Unbreakable と ブラウム 自身が、ダメージの多くを止める。→ 通常攻撃・Q・W・R は投射物として止められます（吹き出し）。E も Unbreakable で止まります（注）。W と R は最初のチャンピオンで止まります。
  - 合う 31（L122）: R とパッシブは、体力が低い相手ほど強い。→ R は 0%〜300%、4発目は減った体力の 15%〜25%。
  - 合う 32（L122）: これを execute と呼ぶ。→ HTML のカテゴリ「Execution champion」。
  - 合う 33（L122）: 満タンでないなら避ける。受けるなら、体力の割合が高い味方。→ R は最初のチャンピオンで止まり、減った体力で増えます。
  - 合う 34（L122）: R の4発目は、ほかの2倍以上。→ 会心「(200% + 30%)」。最小・最大とも2倍です。
  - 合う 35（L124）: R とパッシブの4発目は、強い execute。→ 31 と同じ根拠です。
  - 合う 38（L131）: 撃ち続けるのでなく、機会を選んで撃つ。→ 攻撃速度は上がりません。4発目が強いです。
  - 合う 39（L131）: 弾数を数え、4発目を相手に使う（レーン）。→ 4発、4発目が会心。
  - 合う 41（L131）: Q で安全にラストヒットと牽制（レーン）。→ 射程 550、近くの敵へ跳ねる。
  - 合う 43（L133）: 下がりながら罠を置く（レーン）。→ ステルス、180秒、スロウ。
  - 合う 44（L133）: 敵を罠のほうへ追い込む。→ 罠は敵が触れると咲きます。
  - 合う 45（L133）: 罠が咲いたら、すぐ W でスネアにする。→ 罠でマーク、スロウ2秒。W がマークのある敵をスネアにします。
  - 合う 49（L137）: ドラゴンへの道に罠を置き、先に知る。マークのあるジャングラーをスネアにする（SR）。→ 罠の視界と見えるようにする効果、マーク。
  - 合う 50（L137）: Q で集まった敵を削り、通常攻撃で仕留める。→ Q は最大4体に当たります。
  - 合う 54（L139）: R は遠くまで届くが、角度が決まっている。→ 3500、60°（推定）、前方に固定。
  - 合う 55（L139）: 近すぎ・遠すぎ・位置が悪いと困る。→ 構えている間は、動くと中断します。撃てる方向は前方に固定です。
  - 合う 56（L139）: 遠くから削り、近くで仕留める。→ R の射程 3500 と、通常攻撃の 550。
  - 合う 58（L143）: 後ろに立ち、罠で味方を守り、マークのある敵に W。→ 罠のスロウとマーク、W のスネア。
  - 合う 59（L143）: Q で削り、逃げる敵を R で仕留める。→ Q の跳ね返り、R の減った体力の増加。
  - 合う 60（L145）: R を先に撃つ。→ R は構えてから撃つスキルで、射程 3500 です。
  - 合う 64（L145）: R は体力の多い敵に弱いが、スロウで前衛と逃げる敵を止める。→ 80%・0.5秒のスロウ。
  - 合う 65（L145）: R で、敵は硬い味方の後ろに隠れる。→ R は最初のチャンピオンで止まります。
  - 合う 66（L145）: R の後も、W でマークのある敵を止める。→ W の CD は12秒です。
  - 合う 68（L147）: 硬い前衛と、味方の行動妨害が要る。→ Toughness 1・Mobility 1、ダッシュなし。味方のダメージでマーク。
  - 合う 69（L149）: 長い射程と罠で、偵察と狙撃ができる。→ W 2520（推定）、R 3500、罠の視界。
  - 合う 70（L149）: 罠と視界で、1人でいる敵を仕留める（SR のジャングル）。→ 罠の見えるようにする効果、W のスネア。
  - 合う 71（L154）: Q でキャスターミニオンをまとめて倒せる。→ 倒すと +35%。
  - 合う 72（L154）: 敵がウェーブに近いときに使う。→ 71 と同じ根拠です。
  - 合う 73（L154）: 通常攻撃でウェーブを削り、Q、最後に4発目。→ 71 と同じ根拠です。
  - 合う 75（L156）: いちばん近い対象を優先する。→ 「prioritizing the closest enemy that has not been hit」。
  - 合う 76（L156）: 体力やチャンピオンを優先しない。同じ敵に2回跳ねない。→ 75 と同じ根拠です。
  - 合う 77（L158）: 方向と数を選んで狙える。→ 75 と同じ根拠です。
  - 合う 78（L158）: 強くなった跳ね返りをチャンピオンに当てる。→ 75 と、倒すと +35%。
  - 合う 80（L160）: 跳ねる時間は、距離で決まる。→ 跳ねるときの弾速 600（欄の吹き出し）。
  - 合う 81（L160）: 間に通常攻撃で倒すと、次が強くなる。→ 「killed by any means before it strikes its next target」と、V10.2 の修正。
  - 合う 82（L162）: W はほぼ一瞬で届く。詠唱の時間だけ考える。→ 注「functionally is not a missile」、詠唱 0.75秒。
  - 合う 84（L166）: 逃げと行動妨害のつなぎに、罠を1つ残す。→ 2チャージ、スロウ、マーク。
  - 合う 85（L166）: 茂みと川に罠を置く（SR）。→ ステルス、スロウ、視界。
  - 合う 86（L166）: 2つまで。2つ持つと回復が止まる。→ 最大2（説明文）と合います。満タンで止まることの直接の文は、ページにありません。
  - 合う 87（L166）: 2つ目はすぐ置く。→ 86 と同じ根拠です。
  - 合う 93（L172）: E を上げると、チャージの回復が短くなる。→ 24 → 14秒。
  - 合う 95（L172）: E の基礎ダメージが大きく伸びる。→ 20 → 260。
  - 合う 96（L174）: 行動妨害の危険が無いときに R を使う。→ R はスタン・サイレンスなどで中断します（吹き出し）。
  - 合う 97（L174）: スネア・スロウ・ブラインドでは止まらない。→ 中断する行動妨害の一覧に入っていません。Ground と Root で止まるのは、動きながらの構えだけです。
  - 合う 98（L176）: 遠くから撃つと、レーンの幅を覆える（SR）。→ 60° の扇は、遠いほど幅が広い（計算）。
  - 合う 99・100（L178）: 31・32 と同じ文です。→ 31・32 と同じ根拠です。
  - 合う 101（L180）: 体力が減ると、倒すのに要るダメージは減り、R のダメージは増える。→ 減った体力1%につき3%。
  - 合う 102（L180）: いちばん効率のよい体力がある。→ 101 と同じ根拠です。
  - 合う 103（L180）: 最大の体力が多いほど、その体力は低い。→ 計算: 倒しきれる体力の割合 = 4B ÷ (H + 3B) です（B は防御の前の最小ダメージ、H は最大の体力）。H が大きいほど小さくなります。
  - 合う 105（L182）: 300% は体力0のときだけ。→ 吹き出しの表（減った体力100%で300%）。
  - 合う 109（L186）: 4発目を、しばらく持っておける。→ 戦闘から10秒離れるまでは、残りの弾でリロードしません。
  - 合う 118（L195）: 攻撃速度は攻撃力になる。→ 増加攻撃速度1%につき 0.3%。攻撃速度は上がりません。
  - 合う 121（L200）: 会心で、全体のダメージを伸ばせる。→ 会心率1%につき 0.35% の攻撃力。会心は 150%。
  - 合う 139（L214）: 4発目は必ず会心。→ 説明文「always critically strikes」。
  - 合わない 7（L102）: W でスネアにできるのは、ジンの通常攻撃・罠・味方に4秒以内に当たった敵だけ。→ 今は、ジンのダメージなら何でもマークが付きます（V8.5「Any of Jhin's damage now marks enemy champions with Caught Out」）。4秒は合います。DD の敵向けのヒントも、同じ古い書き方（「ジンの通常攻撃」）です。
  - 合わない 61（L145）: R を先に撃つと、最初は姿が見えない。→ 今は、R を使うと全体に音楽が流れ、範囲が両チームに見えます（説明文、注、V6.17）。
  - 合わない 62（L145）: 敵は最初、ジンのいない戦いだと喜ぶ。→ 61 が前提です。
  - 合わない 63（L145）: ジンの気配は無いが、弾は来る。→ 61 と同じ理由です（音楽が全体に流れます）。
  - 合わない 83（L164）: 射程の外、CD 中、ランク0のときは、マークが付かない。→ 今の注は「CD が4秒より長いとき」と「ランク0のとき」です。CD 中でも、残りが4秒以下ならマークが出るとみられます（推測。注の「cooldown」を残りの CD と読んだ場合）。射程の条件は、今の注に書かれていません。
  - 合わない 94（L172）: クールダウン短縮でチャージの回復も短くなる（40%で最小 9.6秒）。→ 9.6秒 = 16秒 × 0.6 で、16秒は V12.8 より前の最大ランクの値です（今は14秒）。スキルヘイストがチャージの回復に効くかは、ページに見つからず。
  - 合わない 137（L212）: ドラクサー ダスクブレード も使える。→ DD 16.23.1 では、SR の id（6691）は「purchasable」が false で、SR（11）でも ARAM（12）でも買えません。買えるのは Arena（30）の行（446691）だけです。勧めとしては使いません。
  - 確かめられない 13（L108）: 速い敵は、爆発の前に罠を走り抜けられる。→ 爆発が2秒後なのは合います。抜けられるかは速さ次第で、ページの値だけでは決められません。
  - 確かめられない 14（L108）: 罠を壊すときは、誘いに注意。→ 駆け引きの文です。罠は体力3で、見つける効果で見つかります（壊せること自体は合う）。
  - 確かめられない 15・16（L110）: 近距離が得意な相手は正面から戦う。リロード中や1〜2発目なら勝てる。→ 強さの評価です。
  - 確かめられない 24（L118）: 硬い相手はジンが苦手。→ 強さの評価です。
  - 確かめられない 26・27・28・30（L120）: ブラウム が強い相手（パッシブ、ルシアン との組み合わせ、罠を見つけて壊す）。→ 相性の文で、ブラウム のスキルはこのページにありません。
  - 確かめられない 36（L124）: 1500 を超えるダメージ。→ 数値の文です（数値は使いません）。
  - 確かめられない 37（L131）: 違う種類のマークスマン。→ 評価の文です。
  - 確かめられない 40（L131）: 射程は平均かそれ以下。→ ほかのチャンプとの比べは、このページにありません。
  - 確かめられない 42（L133）: 攻撃速度が低いので、タワー下に押される。→ レーンの評価です。
  - 確かめられない 46（L133）: 爆発に必ず巻き込める。→ W が当たれば、スネア（1.25秒以上）は爆発（咲いてから2秒）まで続きます（W の詠唱 0.75秒 + 1.25秒 ≥ 2秒。計算）。ただし、W が届くのは咲いてから0.75秒以上後です。そのとき相手が範囲（260）の中にいるかは決まりません。行動妨害耐性があると、スネアは短くなります。「必ず」は確かめられません。
  - 確かめられない 47（L133）: どのみち倒れる。→ 表現の文です。
  - 確かめられない 48（L137）: オブジェクトの管理が得意。→ 評価です。
  - 確かめられない 51（L137）: 自分でオブジェクトを取るのは苦手。→ 評価です。攻撃速度が上がらないことは合います。
  - 確かめられない 52（L139）: R の話の前置き。→ 主張の無い文です。
  - 確かめられない 53（L139）: R でオブジェクトに強くなる。→ 評価です。
  - 確かめられない 57（L143）: 集団戦の形は2つ（始めか終わりに出る）。→ 立ち回りの評価です。
  - 確かめられない 67（L147）: チームにとても頼る。→ 評価です。
  - 確かめられない 74（L154）: Q と4発目で 800 を超えるダメージ。→ 数値の文です。
  - 確かめられない 79（L158）: レーンで強く、集団戦では効きにくい。→ 評価です。
  - 確かめられない 88・89・90（L168）: バロン・中立モンスターと罠。→ SR の話で、このページに記載がありません。
  - 確かめられない 91（L170）: 重ねた2つの罠は、両方100%のダメージ。→ 今の規則は「1秒以内に別の罠に当たった相手には65%」です。この例外の記載は、ページにありません。
  - 確かめられない 92（L170）: 罠を重ねると、ワードやスロウに使えない。→ 91 が前提です。
  - 確かめられない 104（L180）: 柔らかい相手は体力 40〜50%、硬い相手は 20〜30% で撃つ。→ 数値の文です。
  - 確かめられない 106（L184）: 対象を選べる集団戦で使う考え方。→ 評価です。
  - 確かめられない 107（L184）: 体力わずかの敵を仕留めるのも大事。→ 一般的な話です。
  - 確かめられない 108（L186）: 射程と攻撃速度のせいで、速くて火力のある敵に押される。→ 評価です。攻撃速度が上がらないことは合います。
  - 確かめられない 110（L186）: 4発目が見えると、敵は下がる。→ 敵の動きの話です。
  - 確かめられない 111（L186）: スキルでラストヒットすると、パッシブの時間が戻り、リロードを遅らせられる。→ 今のページは「戦闘から10秒離れると、残りの弾でもリロード。スキルを使うと、このリロードが中断される」だけです。時間が戻るかは書かれていません。
  - 確かめられない 112・113・114（L191）: フリートフットワーク（よく使う、攻撃力の係数、回復）。→ ルーンは今もあります（DD 16.23.1）。今の効果は、このページにありません。
  - 確かめられない 115・116・117（L193）: 秘儀の彗星・エアリー召喚。→ ルーンは今もあります。今の効果は、このページにありません（W のスネアで当てやすい、の部分は W の仕様と合う）。
  - 確かめられない 119（L195）: リーサルテンポ・ヘイルブレード・レジェンド: 迅速 も攻撃力になる。→ ルーンは今もあります。今の効果（攻撃速度を与えるか）は、このページにありません。
  - 確かめられない 120（L200）: クールダウン短縮と攻撃力のアイテムが合う。→ アイテムの方針の文です。前半の「射程が長く、行動妨害がある」は合います。
  - 確かめられない 122（L200）: 移動速度も役に立つ。→ 評価です。
  - 確かめられない 123（L202）: インフィニティ エッジ（SR の id 3031）が最初のアイテムに合う。→ 勧めとしては使いません。仕組み（4発目と R の4発目に会心ダメージが乗る）は合います。数値は今と違います（今は通常攻撃の会心に +22.5%、R の4発目に +30%）。
  - 確かめられない 124・125（L204）: エッセンス リーバー（3508）。→ アイテムは今もあります。効果はこのページにありません。
  - 確かめられない 126・127（L206）: ラピッド ファイアキャノン（3094）。→ アイテムは今もあります。効果はこのページにありません。
  - 確かめられない 128・129（L206）: スタティック シヴ（3087）。→ アイテムは今もあります。効果はこのページにありません。
  - 確かめられない 130（L206）: ファントム ダンサー（3046）・ジール（3086）。→ アイテムは今もあります。効果はこのページにありません。
  - 確かめられない 131・132（L208）: ストームレイザー（3095）。→ アイテムは今もあります。効果はこのページにありません（パッシブの移動速度は合う）。
  - 確かめられない 133・134・135（L210）: 脅威とアーマー貫通の作り方。→ アイテムの方針の文です。スキルが攻撃力で伸びることは合います。
  - 確かめられない 136（L212）: 妖夢の霊剣（3142）。→ アイテムは今もあります。効果はこのページにありません。
  - 確かめられない 138（L212）: ナイト エッジ（3814）。→ アイテムは今もあります。効果はこのページにありません。
  - 確かめられない 140（L214）: 会心とアーマー貫通を両方買う話。→ アイテムの方針の文です。
  - 確かめられない 141（L216）: ラピッド ファイアキャノン をまだ勧める。→ アイテムは今もあります。効果はこのページにありません。
  - 確かめられない 142（L218）: ラスト ウィスパー（3035）を硬い相手に。→ アイテムは今もあります。今は素材のアイテム（1450 ゴールド）です。
  - 確かめられない 143（L218）: タンクはほかのマークスマンより苦手。→ 評価です。
  - 確かめられない 144（L220）: バーサーカー ブーツ（3006）は攻撃力になるが、ほかの靴も選ばれる。→ 靴の選び方の文です。「攻撃速度が攻撃力になる」部分は合います。
  - 確かめられない 145（L220）: スイフトネス ブーツ（3009）が安く、パッシブと合う。→ アイテムは今もあります。DD 16.23.1 の値段は 1000 で、バーサーカー ブーツ の 1100 より安いです。勧めとしては使いません。
  - 確かめられない 146・147・148（L233）: ダリウス と相性がよい。→ 相性の文です。対面の判定は judge.py に従います。メイヘムには対面がありません。
  - 確かめられない 149・150（L239）: ヤスオ が苦手。→ 相性の文です（通常攻撃が Wind Wall で止められることは、吹き出しと合う）。
  - 確かめられない 151・152（L245）: ノーチラス と相性がよい。→ 相性の文です。
  - 確かめられない 153・154（L251）: ジャーヴァンⅣ が苦手。→ 相性の文です。
  - 確かめられない 155・156（L257）: モルガナ と相性がよい。→ 相性の文です。味方のダメージでマークが付く仕組みは合います。
  - 確かめられない 157・158・159・160（L263）: ルシアン が苦手。→ 相性の文です。
  - **数**: 合う 74・合わない 7・確かめられない 79（合計 160）。
- Synergies の表の左右（HTML で確認）: 「Works well with」は ダリウス・ノーチラス・モルガナ です。「Struggles against」は ヤスオ・ジャーヴァンⅣ・ルシアン です。
- Recommended Items の表（文ではないので、数に入れません。勧めとしては使いません。有無は DD 16.23.1 で見ました）:
  - SR の表で今もあるもの（SR の id）: ドラン ブレード（1055）、体力ポーション（2003）、B. F. ソード（1038）、ジール（3086）、インフィニティ エッジ（3031）、スイフトネス ブーツ（3009）、ラピッド ファイアキャノン（3094）、エッセンス リーバー（3508）、ドミニク リガード（3036）、妖夢の霊剣（3142）、マルモティウスの胃袋（3156）、マーキュリアル シミター（3139）、バンシー ヴェール（3102）、コントロール ワード（2055）、ラース エリクサー（2140）。
  - 名前が変わったもの: Boots of Speed は、今は ブーツ（1001。英語名「Boots」）です。The Bloodthirster は、今は ブラッドサースター（3072。英語名「Bloodthirster」）です。
  - SR に無いもの: Warding Totem（日本語名見つからず）。DD 16.23.1 に、この名前はありません。今のトリンケットは ステルス ワード（3340）です。
  - Twisted Treeline の表: 使いません。
  - Howling Abyss の表: ブーツ（1001）、ガーディアン ハンマー（3184）、体力ポーション（2003）、バーサーカー ブーツ（3006）、インフィニティ エッジ（3031）、ラピッド ファイアキャノン（3094）、ブラッドサースター（3072）、エッセンス リーバー（3508）、ドミニク リガード（3036）、マーキュリアル シミター（3139）、マルモティウスの胃袋（3156）、バンシー ヴェール（3102）、ラース エリクサー（2140）は、ARAM のマップ（12）で今も買えます。
  - Howling Abyss の表の続き: Oracle's Extract（日本語名見つからず）は、DD 16.23.1 にありません。

#### wiki: DD との違い
- W の射程: DD は 3000 です。wiki は 2520（吹き出し「Estimated」）と、後ろ方向の −20 です。
- R の射程: DD は 25000 です（使いません）。wiki は 3500（「Missile range」）です。
- W のマークの条件: DD の敵向けのヒントは「ジンの通常攻撃、「女神の足跡」、あるいは味方チャンピオンによるダメージ」です。wiki は「damaged by Jhin or allied champions」（ジンのダメージなら何でも。V8.5）です。
- W のマークの条件の続き: DD の W の説明は「ジンからのダメージ」で、wiki と合います。DD の中で、ヒントだけが古い書き方とみられます（推測）。
- パッシブの攻撃速度: DD は「一定の速度でしか発射できない」です。wiki は「can only be increased through growth」（レベルの成長だけで上がる。成長 +3%）です。
- パッシブの攻撃力: DD の説明には、会心率と攻撃速度で攻撃力が増える効果（Every Moment Matters）がありません。wiki にはあります（4%〜44% など）。
- E のチャージ: DD は、コスト 30・CD 2 だけです。wiki は「30 Mana + 1 Charge」で、チャージの回復 24/21.5/19/16.5/14 秒と、最大2チャージがあります（DD に無い値）。
- R のスロウ: DD は「命中した敵に…スロウ効果を付与する」です。wiki は、弾が止まった敵チャンピオンに 80%・0.5秒です（チャンピオン以外へのスロウは書かれていません）。
- 難易度: DD は 6 です。wiki は「difficulty rating of 2」です。尺度が違うとみられます（推測）。
- タグ: DD は「Marksman, Mage」です。wiki のクラスは Marksman・Catcher で、旧分類が Marksman・Mage です（DD は旧分類と同じ）。
- 一致したもの: Q の CD 7/6.5/6/5.5/5・コスト 40/45/50/55/60・射程 550、W の CD 12・コスト 50/55/60/65/70、E の CD 2・射程 750・コスト 30、R の CD 120/105/90・コスト 100。
- DD のヒントと wiki: 「｢死者への狂奏曲｣は超長距離射程」「アルティメットスキルの威力は減少した体力に比例」「スキルはリロード中にも使える」「「女神の足跡」は設置後ステルス状態」「4発撃った後にリロード」「直前の4秒以内」は、wiki と合います。

#### 取得できなかった項目（wiki・ジン）
- W の正確な射程: 見つからず（wiki は推定の 2520 だけです。DD は 3000）。
- R の正確な角度: 見つからず（推定の 60° だけです）。
- Q のダメージの増え方が、かけ算から足し算に変わった変更: 変更履歴に見つからず（V6.7 はかけ算、V10.25 と今のページは足し算の計算）。
- E のチャージが2つのとき、回復が止まるか: 直接の文は見つからず。
- スキルヘイストが E のチャージの回復に効くか: 見つからず。
- パッシブの「戦闘から10秒」の「戦闘」の決まり（スキルでミニオンを倒すと戦闘になるか）: 見つからず。
- R のスロウが、ミニオンなどチャンピオン以外に付くか: 見つからず。
- 2つの罠を重ねたときのダメージ（Strategy の「両方100%」）: 今のページに記載は見つからず。
- 攻撃速度を下げる効果（Cripple）がパッシブの増加攻撃力に効くか: 今の注（効かない）と V6.4（効く）が食い違います。V6.4 を戻す行は、変更履歴に見つからず。
- W のマークが出る条件の「cooldown」が、残りの CD か: 見つからず。
- 攻撃速度の18レベルの値: 見つからず（AS ratio 0 のときの成長の扱いがページに無いので、計算もしていません）。
- 18レベルのほかの値の表: 見つからず（計算で補いました）。
- Swiftplay の違い: 記載なし（5つのスキルの欄と、情報欄の Swiftplay のタブ）。
- スキルの ARAM の違い: 記載なし（5つとも Arena の違いだけ）。
- ARAM: Mayhem の記載: 読めた範囲に無し。
- V26.19〜V26.23 の変更: 読めた範囲に無し（ChampionData も V26.16。ページの最終編集は 2026年10月28日まで）。

### あなたの試合: ジン（`user_w35.py`）

- 入力
  - processed（12/2 12:08 の build_dataset。468試合）: SR は 12/02 11:57 開始の試合まで、メイヘムは 12/02 00:47 開始の試合まで。
  - processed に無い LCU の試合: なし（12/2 の fetch_lcu は、LoL クライアントが起動していなかったので回していない）
  - あなたのメイヘム（リメイクを除く）: 124試合。
- 勝率は Wilson の95%区間。10試合未満は（参考）。リメイク・Bot・練習・チュートリアルは勝率から除く。
- LCU の試合は、味方への回復・シールドと死亡時間が0、ポジションと challenges の列が空（CLAUDE.md）。ダメージ比率・被ダメ＋軽減の比率・KP は計算した値（dmg_share・tank_share・kp_calc）。
- **ほかのプレイヤーの節は、集計だけ**です（シートにも集計だけを書く。試合ごとの日時・相手の名前は書かない）。

#### ジンを使った試合（全キュー。リメイク等も表に残す）
- 0試合（全キュー）

#### メイヘムの同じ試合の同クラスとの比べ（あなたの試合）
- メイヘムで使った試合なし

#### メイヘムで、あなた以外のジン（あなたを除く両チーム。リメイクを除いた試合。集計だけ）
- （公開するメタメモでは、相手・味方にいたときのあなたのチームの勝敗と、3人未満の体の内訳・範囲・ビルド・オーグメントは載せていない。シートの担当メモ 6章と同じ決まり。数え方は第34波と同じ）
- **人数と平均**: 8人。ダメージ比率の平均 **20.5%**、被ダメ＋軽減の比率の平均 9.7%（第34波と同じ定義）。
- 内訳: 味方 4人・相手 4人。
- ダメージ比率の範囲: 12.9%〜28.0%（中央値 18.2%）。
- そのジンたちの K/D/A の平均: 12.1 / 8.2 / 19.2、デス/10分の平均 3.99。
- 最終ビルドに入っていた人数（8人中。多い順の上位12。消耗品・靴も数えた）: インフィニティ エッジ 8人、コレクター 7人、スイフトネス ブーツ 6人、ドミニク リガード 4人、ラピッド ファイアキャノン 4人、ブラッドサースター 3人、ナイト エッジ 2人、アジリティ クローク 2人、ヒュブリス 2人、ピッケル 2人、アクシオム アーク 2人、モータル リマインダー 1人
- うち、心の鋼 0人・ワーモグ アーマー 0人。
- オーグメントを選んでいた人数（8人中。多い順の上位12。勝率は出さない）: タレントに触れないで 2人、超改造スコープ装着 2人、トリプルショット 2人、ソウルサイフォン 2人、改造スコープ装着 2人、インフィニティ エッジ アップグレード 2人、ジュエル ブレスレット 2人、ジャイアント スレイヤー 2人、ヤケドするぜ 1人、腕利きスナイパー 1人、瞬きより速く 1人、変質: プリズム 1人

#### ジンに倒されたデス（deaths の killer がジン）
- 全キュー 47回、うちメイヘム 16回（processed の deaths.csv と、タイムラインのある LCU の試合）。キュー別: スイフト 28回、メイヘム 16回、ランク 2回、Bot 1回

#### 所持
- 未所持（`champions_minimal` の ownership.owned = False。12/02 12:05 の取得）。この週の無料ローテにも入っていない（freeToPlay = False）

### 選択画面の扱いと第34波の点（共通の担当メモ `brief\ctx\_common_w35.md` の行）
- 選択画面の決まり（[遠隔シート](../common/cheatsheet_ranged_26.23.md) 3-1）・買う判断・ビルドの決まりは、引用だけで、変えていません。

| 体 | 届け方（遠隔シート） | arammayhem（データ日 11/29） | 遠隔シート 3-1（11/23） | 攻略シート 6章（11/18） | デッキと値段 | 第34波の点 | ほかのプレイヤー（あなたの試合） |
|---|---|---|---|---|---|---|---|
| ジン（`jhin`） | 遠隔・通常攻撃型 | #38 A・48.99%・ピック率 13.30%（Rank Δ ▼1） | 3-1 に無い | 6章に無い（11/18 は未所持） | **未所持**（1234 BE / 880 RP（wiki の値のまま））。今週と過去の無料ローテ（git の履歴で分かる3週分）にも無い → **デッキに入らない** | ケイトリン・アッシュの6つ（T）: **4/6**（満たす: T2・T4・T5・T6。満たさない: T1 射程（基本 550。伸ばす技なし）、T3 遠くから当てるスキル（W は射程 3000 だが CD 12秒）） | **人数と平均**: 8人。ダメージ比率の平均 **20.5%**、被ダメ＋軽減の比率の平均 9.7%（第34波と同じ定義）。 |

- **ジン**: 今は **A #38**。**未所持で、デッキに入らない**（1234 BE / 880 RP。wiki の値のまま）。買えば、Tier の決まりでは「取ってよい」。

### 取得できなかった項目（第35波・ジン）
- arammayhem: 試合数・地域・ランク帯（どのページにも書かれていない）。コアと完成品の表のパッチ（ページに書かれていない。第26〜31波では 26.22 の値のままとみていた）。靴とスタートの表のパッチ。
- オーグメントの効果のうち、上の表で「見つからず」の行。説明文が途中で切れているもの（「the required number of」など）は、サイトの表示のまま。
- wiki で読めなかった値は、上の wiki の節の「取得できなかった項目」にあります。

## 取得の不具合と直し方（第35波）
- arammayhem のオーグメントのページの URL は、名前のケバブ（例: jeweled-bracelet）とは限りませんでした（スタックサウルス・レックスは `stackosaurusrex`。ビルドのページのリンクで確かめて取り直した）。
- オーグメントのページの名前の前に「NEW」が付くもの（スライムタイム）で、名前とレア度が1つずれていました。`aug_w35.py` で「NEW」を外すように直しました（第30波の扱いと同じ）。
- `user_w35.py` の作りかけで、ほかのプレイヤーの勝敗の列名が重なる不具合と、デス/10分の列が participants に無い不具合を直しました（出力には影響なし。直した後に回した）。
- wiki の読み取りの一部（ジリアンなど）に、「ARAM の違いは、メイヘムでもそのまま効く」という書き方があります。これは、wiki の「メイヘムは ARAM の調整を引き継ぐ」という記述からの読みです。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとされるため、シートでは「メイヘムにもかかるかは確かではない」と書きました（上の wiki の節は、エージェントの読み取りのまま）。
- 12/2 15:4x に、利用の上限で、wiki の読み取りのエージェント5つ（スウェイン・ドレイヴン・ビクター・グレイブス・ヴェイン）と書き手2つが途中で止まりました。15:50 のリセットの後、止まったところから続けさせました。スウェイン・ドレイヴン・ビクターの読み取りは、止まる前にファイルを書き終えていて（5つの節がそろっていた）、そのまま使いました（最後の自己確認は済んでいない）。
