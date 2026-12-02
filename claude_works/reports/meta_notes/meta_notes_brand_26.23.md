# メタメモ（ブランドのメイヘム用シート。第35波）

作成日: 2026-12-02

| 項目 | 内容 |
|---|---|
| 目的 | 12/2 の依頼「ブランドとスレッシュとオレリアン・ソルとジリアンとソナとビクターとルシアンとグレイブスとコーキとドレイヴンとヴェインとジンとカイ＝サとスウェインとのmd fileが欲しい」への調査です。12/2 のあなたの回答で、14体ともメイヘム用の1枚だけを作りました（読み手はあなた）。このファイルはブランドの分です |
| シート | [ブランド（メイヘム用）](../mayhem/cheatsheet_brand_mayhem_26.23.md) |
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
| 2026-12-02 13:52:11 | https://arammayhem.com/build/brand/ | 200 517,210 |
| 2026-12-02 14:53:40 | https://arammayhem.com/tier-list/ | 200 255,514 |
| 2026-12-02 14:54:18 | https://wiki.leagueoflegends.com/en-us/Brand | 200 753,571 |
| 2026-12-02 14:54:21 | https://wiki.leagueoflegends.com/en-us/Brand/Patch_history | 200 323,833 |
| 2026-12-02 14:54:24 | https://wiki.leagueoflegends.com/en-us/Brand/Strategy | 200 95,384 |
| 2026-12-02 15:05:25 | https://arammayhem.com/augments/phenomenal-evil/ | 200 135,533 |
| 2026-12-02 15:05:27 | https://arammayhem.com/augments/erosion/ | 200 111,849 |
| 2026-12-02 15:05:47 | https://arammayhem.com/augments/magic-missile/ | 200 141,212 |
| 2026-12-02 15:05:49 | https://arammayhem.com/augments/ultimate-recursion/ | 200 96,938 |

- 読み取り（第33・34波のスクリプトを、このセッションの作業フォルダに写して使った）
  - arammayhem のビルド: `aram_only.py`（中身は `sites_parse.aram()`）。オーグメント・コンボ欄・スキル・スタート・靴・コア・完成品。
  - arammayhem のオーグメントの説明文: `aug_w35.py`（新しく書いた。「← Back to Augments 名前 レア度 説明 Last updated」の並び）。
  - wiki: `wiki_text.py` で本文をテキストにし、1体に1つのエージェントが読んだ（指示書 `wiki_brief_w35.md`。WebFetch は使っていない）。
  - メイヘムの調整: `mayhem_overrides.py`（ARAM: Mayhem のページの List of mode overrides と、Module:ChampionData の aram の値）。
  - Data Dragon: 第24波の DD のまとめ（16.23.1。`digest\dd\Brand.md`・`_items.md`）。
  - あなたの試合: `user_w35.py`（user_w30.py を14体に広げた）。ほかのプレイヤーは、リメイクを除いたあなたのメイヘムの試合で数えた（第34波と同じ定義）。processed だけで第34波のシートの値（ほかのプレイヤーの人数・平均、スレッシュ・スウェインのあなたの値）が出ることを、自己テストで確かめた（`digest\user\_selftest.md`）。

## 結果（第35波）

### arammayhem: ティアリスト（データ日の確かめ）
- 12/2 14:53 の取り直し: 「Updated for Patch 26.23 · Data updated: 2026-11-29」。第34波の取得（13:03）の見出しも「Updated for Patch 26.23 · Data updated: 2026-11-29」で、同じでした。
- ブランド（Brand）: Tier A・順位の動き▲1・勝率 49.57%・クラス Mage（ティアリストのページ）

### arammayhem: ブランド（26.23・データ日 2026-11-29。スクリプトで取得）
- **見出し**: A・#30（Rank Δ ▲1）・勝率 49.57%・ピック率 11.90%
- **オーグメント**（ページ上の評価・順位 / 全体の評価・順位 / 出現率）
  - プリズム: 獄炎路 A+#10 / A+#26 / 20.33%、エウレカ S-#4 / S#10 / 11.98%、無限再帰 S+#1 / S#5 / 6.39%、狂気の化学者 S-#5 / S-#13 / 3.16%、ジャイアント スレイヤー S-#7 / S-#19 / 2.30%、ジュエル ガントレット S#3 / S#9 / 7.95%
  - ゴールド: 大魔導師のジュースボックス A+#10 / S-#15 / 13.68%、ブンブン！ S#2 / S+#2 / 12.34%、縮小エンジン S-#5 / S#6 / 12.30%、再帰 S-#6 / S#8 / 12.16%、マジックミサイル A#17 / A#43 / 11.66%、偉大なる悪 A+#12 / S-#23 / 10.31%
  - シルバー: 結氷 B+#20 / A-#65 / 11.53%、ツインファイア A+#8 / A+#36 / 7.63%、浸食 A#13 / A#42 / 5.62%、ホームガード S#3 / S-#22 / 4.74%、マスターに鍛えられて S-#6 / A+#28 / 4.68%、究極再帰 A-#14 / A#45 / 7.40%
- **コンボ欄**（0件。説明は英語の原文）: 
- **スキル**（最大にする順。ピック率 / 勝率）: Q＞E＞W 34.27% / 52.90%、Q＞W＞E 23.78% / 52.83%、E＞Q＞W 12.15% / 52.46%
- **スタート**（ピック率 / 勝率）: 運命の灰 → 女神の涙 5.13% / 50.44%、ロスト チャプター 24.96% / 50.20%、詰め替えポーション → ロスト チャプター 12.45% / 49.88%、サファイア クリスタル → 運命の灰 0.72% / 52.42%、体力ポーション → 運命の灰 → 女神の涙 3.95% / 49.77%
- **靴**: ソーサラー シューズ 33.15% / 48.54%、アイオニア ブーツ 6.28% / 47.98%、スイフトネス ブーツ 0.74% / 50.77%
- **コア上位5**: 黒炎のトーチ → ライアンドリーの仮面 → リーライ クリスタル セプター（21.06% / 55.32%）、黒炎のトーチ → ライアンドリーの仮面 → シャドウフレイム（11.64% / 53.97%）、黒炎のトーチ → リーライ クリスタル セプター → ライアンドリーの仮面（8.26% / 54.93%）、マリグナンス → ライアンドリーの仮面 → リーライ クリスタル セプター（3.18% / 52.94%）、ライアンドリーの仮面 → 黒炎のトーチ → リーライ クリスタル セプター（2.89% / 55.89%）
- **完成品の上位5**: ライアンドリーの仮面（89.85% / 54.95%）、黒炎のトーチ（78.60% / 55.40%）、リーライ クリスタル セプター（58.48% / 54.10%）、シャドウフレイム（47.70% / 52.30%）、ラバドン デスキャップ（33.35% / 51.64%）
- **ページの履歴**（Stats history のスナップショット。日付はスナップショットの日。48件のうち 11/10 以降）

| スナップショット | パッチ | Tier・順位 | 勝率 | ピック率 |
|---|---|---|---|---|
| 2026-11-10 | 26.22 | A・#48 | 48.69% | 11.98% |
| 2026-11-12 | 26.22 | A・#48 | 48.69% | 11.91% |
| 2026-11-13 | 26.22 | A・#49 | 48.70% | 11.85% |
| 2026-11-14 | 26.22 | A・#49 | 48.72% | 11.80% |
| 2026-11-15 | 26.22 | A・#49 | 48.74% | 11.75% |
| 2026-11-16 | 26.22 | A・#49 | 48.75% | 11.69% |
| 2026-11-17 | 26.22 | A・#48 | 48.75% | 11.69% |
| 2026-11-18 | 26.22 | A・#46 | 48.76% | 11.68% |
| 2026-11-19 | 26.22 | A・#46 | 48.75% | 11.68% |
| 2026-11-20 | 26.22 | A・#29 | 49.92% | 11.49% |
| 2026-11-21 | 26.23 | A・#34 | 49.48% | 12.11% |
| 2026-11-23 | 26.23 | A・#35 | 49.38% | 12.23% |
| 2026-11-24 | 26.23 | A・#37 | 49.32% | 12.31% |
| 2026-11-25 | 26.23 | A・#34 | 49.35% | 12.25% |
| 2026-11-27 | 26.23 | A・#34 | 49.46% | 12.05% |
| 2026-11-28 | 26.23 | A・#31 | 49.52% | 12.00% |
| 2026-11-29 | 26.23 | A・#31 | 49.54% | 11.95% |
| 2026-11-30 | 26.23 | A・#30 | 49.57% | 11.90% |
- スナップショットの日付は、データ日の翌日とみられます（第30波と同じ見方。推測）。

### 前のシートとの比べ（作り直した体）
- 前のシート（2026-11-24 作成。第22波）の値: A #35・勝率 49.38%・ピック率 12.23%（データ日 11/22。ページの表示は ▼1）
- コア（最多）: 黒炎のトーチ → ライアンドリーの仮面 → リーライ クリスタル セプター（21.06% / 55.32%）
- スタート: ロスト チャプター（25.14% / 49.49%）。靴: ソーサラー シューズ（34.81% / 47.81%）
- 今回のコア（最多）: 黒炎のトーチ → ライアンドリーの仮面 → リーライ クリスタル セプター（21.06% / 55.32%）。
- コアと完成品の表は、第26〜31波でも 26.22 の値のままとみられていました（ガリオのページで確かめた）。今回のコアの1番目が前のシートと同じ値なら、表は変わっていません（下の表で照らす）。

### arammayhem: オーグメントの効果（ブランドのページに出た18個）
- 出どころ: 第35波（今回取った説明文）、第34波（オーグメントの8ページ。12/2 13時台）、第30波（12ページ。11/30）、第3波（[メタメモ](meta_notes_26.23.md)の「### オーグメントの効果（arammayhem の説明文）」。全体の Tier・順位は 11/19 時点）。どれも英語の説明文のまま（第3波の表は、その表の書き方のまま）。
- オーグメントの勝率は載せない（Riot の開発者ポリシー）。

| レア度 | 日本語名 | 英語名 | ページ上の評価・順位 / 全体の評価・順位 / 出現率 | 説明文（出どころ） |
|---|---|---|---|---|
| プリズム | 獄炎路 | Infernal Conduit | A+#10 / A+#26 / 20.33% | 第3波の表（下） |
| プリズム | エウレカ | Eureka | S-#4 / S#10 / 11.98% | 第3波の表（下） |
| プリズム | 無限再帰 | Infinite Recursion | S+#1 / S#5 / 6.39% | 第3波の表（下） |
| プリズム | 狂気の化学者 | Mad Scientist | S-#5 / S-#13 / 3.16% | 第3波の表（下） |
| プリズム | ジャイアント スレイヤー | Giant Slayer | S-#7 / S-#19 / 2.3% | Become tiny, reducing your size by 75% and gaining 30% bonus movement speed. Additionally, deal 10;15;25;30 bonus damage against enemy champions with greater size than you.（第34波。更新 Nov 30, 2026） |
| プリズム | ジュエル ガントレット | Jeweled Gauntlet | S#3 / S#9 / 7.95% | 第3波の表（下） |
| ゴールド | 大魔導師のジュースボックス | Warlock Juicebox | A+#10 / S-#15 / 13.68% | 第3波の表（下） |
| ゴールド | ブンブン！ | BEES!!! | S#2 / S+#2 / 12.34% | 第3波の表（下） |
| ゴールド | 縮小エンジン | Shrink Engine | S-#5 / S#6 / 12.3% | 第3波の表（下） |
| ゴールド | 再帰 | Recursion | S-#6 / S#8 / 12.16% | 第3波の表（下） |
| ゴールド | マジックミサイル | Magic Missile | A#17 / A#43 / 11.66% | Dealing damage to an enemy champion with an ability within 1000 units fires 3 missiles at them that each deal true damage equal to 0.33% of the target's maximum health, increased to up to 1% based on distance travelled. This effect can only trigger once every 6 seconds from the same cast.（第35波。サイトの全体 A #84・ピック率 22.40%・更新 Nov 30, 2026） |
| ゴールド | 偉大なる悪 | Phenomenal Evil | A+#12 / S-#23 / 10.31% | Gain Phenomenal Evil Power. Phenomenal Evil Power: Generate a permanent stack of Phenomenal Evil each time you damage an enemy champion with ability damage. This effect cannot trigger more than once every second globally and once every 3 seconds from the same cast instance. For each stack, gain 1 ability power. If this is your second augment, start with 40 Phenomenal Evil stacks, granting you 40 ability power.（第35波。サイトの全体 S- #39・ピック率 26.63%・更新 Nov 30, 2026） |
| シルバー | 結氷 | Ice Cold | B+#20 / A-#65 / 11.53% | Your slowing effects reduce the movement speed of targets by an additional 100.（第30波。更新 Nov 29, 2026） |
| シルバー | ツインファイア | Twin Fire | A+#8 / A+#36 / 7.63% | 第3波の表（下） |
| シルバー | 浸食 | Erosion | A#13 / A#42 / 5.62% | Each instance of damage dealt to an enemy reduces their armor and magic resistance by 1.5% for 4 seconds, stacking up to 20 times for a total of 30% resistances reduction.（第35波。サイトの全体 A #83・ピック率 18.83%・更新 Nov 30, 2026） |
| シルバー | ホームガード | Homeguard | S#3 / S-#22 / 4.74% | 第3波の表（下） |
| シルバー | マスターに鍛えられて | Forged By The Master | S-#6 / A+#28 / 4.68% | Increase your Item and Augment damage by the required number of.（第30波。更新 Nov 29, 2026） |
| シルバー | 究極再帰 | Ultimate Recursion | A-#14 / A#45 / 7.4% | Gain 50 Ultimate Ability Haste.（第35波。サイトの全体 A #86・ピック率 43.28%・更新 Nov 30, 2026） |

**第3波の表から写した行**（行をそのまま。全体の Tier・順位は 11/19 時点）

| 日本語名 | 英語名 | レア度 | 全体 Tier・順位 | 効果（原文） | 変更 |
|---|---|---|---|---|---|
| 獄炎路 | Infernal Conduit | プリズム | A+ #43 | Your Abilities apply an infinitely stacking Burn, dealing 2 to 20 (+ 2.8% bonus AD) (+ 1.2% AP) magic damage per second for 3 seconds. All your Burn effects lower your basic Ability Cooldowns by 0.08 seconds when they damage enemy champions. |  |
| エウレカ | Eureka | プリズム | S #15 | Gain ability haste equal to 30% AP. |  |
| 無限再帰 | Infinite Recursion | プリズム | S #7 | Gain 60 ability haste, increased by 3 each time you score a champion takedown. |  |
| 狂気の化学者 | Mad Scientist | プリズム | S #18 | Upon acquiring this augment and each time you respawn, gain either 30% adaptive force, 20% bonus health, and 40% increased size or 70 ability haste, 40% bonus movement speed, and 40% reduced size. |  |
| ジュエル ガントレット | Jeweled Gauntlet | プリズム | S #14 | Your abilities can now critically strike for (145% + bonus critical damage ) damage. Additionally, gain 25% (+ 4.5% per 100 AP) critical strike chance. If both Jeweled Gauntlet and Vulnerability are equipped, only rolls the critical strike chance of the augment that has the higher critical damage (or either if equal). |  |
| 大魔導師のジュースボックス | Warlock Juicebox | ゴールド | S #21 | Gain the required number of Omnivamp. |  |
| ブンブン！ | BEES!!! | ゴールド | S+ #2 | Your abilities occasionally fling an exploding beehive at your enemies that deals damage, slows, and applies On-Hit effects. | 26.22 弱体化 |
| 縮小エンジン | Shrink Engine | ゴールド | S #11 | Scoring a champion takedown generates a stack, stacking infinitely. For each stack, gain 10 ability haste and 2% bonus movement speed, and reduce your size by 4%. Lose 65% of stacks on death. Size reduction is capped at 80% (20 stacks). |  |
| 再帰 | Recursion | ゴールド | S #10 | Grants 60 ability haste. |  |
| ツインファイア | Twin Fire | シルバー | A+ #64 | Damaging abilities launch 1 (+ 1 per 33.33% critical strike chance) firecracker missiles at the target that each deal 10 to 30 (+ 7% bonus AD) (+ 7% AP) magic damage (5 second cooldown). Additionally, gain 25% critical strike chance. |  |
| ホームガード | Homeguard | シルバー | S- #37 | Gain 100% bonus movement speed. This bonus is lost for 3 seconds after taking damage from champions. |  |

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
| ブランド（Brand） | 与えるダメージ −5%、受けるダメージ +10%、スキルヘイスト −10 | 全般: Special modifiers * Damage received changed to +5% from +10%. | V26.13 |
- wiki のページの編集者の注記（原文）: 「In the table below, assume the fork date of the in-game table to be 25.17, per the latest observations」。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとみられ、今の ARAM の値と同じとは限りません（第30波と同じ）。
- 同じページの「Health relic」の行（原文の要約）: 範囲の回復は、減った体力の22%（通常は16%）。マナの回復も、減ったマナの22%（通常は16%）（第30波と同じ）。

### wiki: ARAM の調整の元のデータ（Module:MapChanges/data/aram。第34波の保存）
- Brand の行は見つからず（このモジュールに、このチャンプのスキルごとの ARAM の調整の行が無い）。

### Data Dragon 16.23.1: スキル説明とヒント（第24波の DD のまとめ）

#### ブランド（Brand・id Brand・key 63）

- 称号: 復讐の炎 / タグ: Mage, Support / 難易度: 4 / リソース: マナ
- P 炎上（Blaze）: スキルで攻撃するたびに対象が炎上し、4秒かけて魔法ダメージを与える。この効果は3回までスタックする。炎上中の敵ユニットを倒すとマナを回復する。チャンピオンまたは大型モンスターに付与されたスタックが最大になると臨界点に達して2秒後に爆発し、周囲の敵にスキル命中時効果を付与して大ダメージを与える。
- Q 焦炎（Sear）: CD 8/7.5/7/6.5/6 / 射程 1050 / コスト 70 / 指定方向に火の玉を放ち、最初に命中した敵ユニットに魔法ダメージを与える。炎上中の対象は、このスキルが命中するとスタン状態になる。
- W 烈火の柱（Pillar of Flame）: CD 10/9.5/9/8.5/8 / 射程 900 / コスト 60/70/80/90/100 / 発動から一瞬遅れて指定地点に火柱を発生させ、範囲内の敵ユニットに魔法ダメージを与える。炎上中の対象は、火柱から受けるダメージが25%増加する。
- E 焼灼（Conflagration）: CD 13/12/11/10/9 / 射程 625 / コスト 90 / 強力な爆風で対象を攻撃し、周囲の敵も巻き込んで魔法ダメージを与える。炎上中の対象に爆風が命中すると、効果範囲が2倍になる。
- R 業火（Pyroclasm）: CD 100/90/80 / 射程 750 / コスト 100 / 指定した対象に最大5回まで跳ね返る強力な火炎弾を放つ。この火炎弾は自身と付近にいる敵の間で跳ね返り、敵に命中するたびに魔法ダメージを与える。この跳ね返りは、優先的に敵チャンピオンの「炎上」スタックを最大にしようとする。炎上中の対象に命中すると、短い間その対象にスロウを与える。
- allytips（味方向け）:
  - 敵ミニオンを炎上させれば「焼灼」を警戒した敵チャンピオンがミニオンの群れから離れてくれる。
  - ブランドのスキルは、状況に応じてさまざまな組み合わせが可能だ。
  - その場に合ったコンボで効果的にダメージを与えよう。
  - 「業火」で放たれる火炎弾は、最初に放った対象が炎上中でない場合、ランダムに跳ね返る。同じ対象に何度も命中させたいなら、少人数の集団を狙おう。
- enemytips（敵向け）:
  - ブランドは、コンボ攻撃のために敵を炎上させなければならない。「焦炎」や「烈火の柱」をよけることで大きくリズムを崩せる。
  - ブランドが「業火」を発動させたら、跳ね返ってダメージをくらわないように味方から離れよう。発射直後の「業火」は速度が遅いので、気をつけていれば逃げられる。
  - ブランドの固有スキルは固まった敵チームに最も高い効果を発揮する。ブランドと戦うときは密集せずに戦おう！

### Data Dragon 16.23.1: アイテムの説明（ブランドの表と、あなたの最終ビルド、ほかのプレイヤーの最終ビルドに出たもの。SR の行）
- 出典: 第24波の DD のまとめ（`_items.md`。HTML を除いた説明）。値が空になっている所は、DD の説明文に数値が入っていないものです。

- **黒炎のトーチ**（Blackfire Torch・2503・2800G）: 魔力80 マナ600 スキルヘイスト20 悪意の炎 ダメージスキルが3秒間、の追加魔法ダメージを与える。 黒炎 「悪意の炎」の影響を受けた敵チャンピオン、エピックモンスター、大型モンスター1体ごとに、魔力が4%増加する。
- **ライアンドリーの仮面**（Liandry's Torment・6653・3000G）: 魔力60 体力300 苦悶 ダメージスキルが敵を燃やし、3秒間、最大体力の2%の魔法ダメージを毎秒与える。 重苦 敵チャンピオンと戦闘状態の間、与えるダメージが毎秒2%(最大6%)増加する。
- **リーライ クリスタル セプター**（Rylai's Crystal Scepter・3116・2600G）: 魔力65 体力400 ライムフロスト 攻撃スキルが、敵に1秒間30%のスロウ効果を与える。
- **シャドウフレイム**（Shadowflame・4645・3200G）: 魔力110 魔法防御貫通15 シンダーブルーム 体力が40%未満の敵に対する魔法ダメージおよび確定ダメージがクリティカルとなり、ダメージが20%増加する。
- **マリグナンス**（Malignance・3118・2700G）: 魔力90 マナ600 スキルヘイスト15 嘲り 20のアルティメットスキルヘイストを獲得する。 憎悪の霧 アルティメットスキルでチャンピオンにダメージを与えると、対象の足元の地面が燃え上がり、3秒間、毎秒の魔法ダメージを与えて、対象の魔法防御を低下させる。
- **ラバドン デスキャップ**（Rabadon's Deathcap・3089・3500G）: 魔力130 マジカルオーパス 合計魔力を30%増加させる。
- **ソーサラー シューズ**（Sorcerer's Shoes・3020・1100G）: 魔法防御貫通12 移動速度45
- **アイオニア ブーツ**（Ionian Boots of Lucidity・3158・900G）: スキルヘイスト10 移動速度45 アイオニアン・インサイト 10のサモナースペルヘイストを獲得する。
- **スイフトネス ブーツ**（Boots of Swiftness・3009・1000G）: 移動速度55 俊足 スロウ効果が25%低下する。
- **運命の灰**（Fated Ashes・2508・900G）: 魔力30 発火 ダメージスキルが3秒間かけて15の追加魔法ダメージを与える。 モンスターには追加で45の魔法ダメージを与える。
- **女神の涙**（Tear of the Goddess・3070・400G）: マナ240 マナフロー (8秒、最大4チャージ) スキルが命中すると最大マナが3(相手がチャンピオンの場合は2倍)増加する。最大360。 手助け 通常攻撃がミニオンに5の物理ダメージを追加で与える。
- **ロスト チャプター**（Lost Chapter・3802・1200G）: 魔力40 マナ300 スキルヘイスト10 啓発 レベルアップすると最大マナの20%を3秒かけて回復する。
- **詰め替えポーション**（Refillable Potion・2031・150G）: 発動効果(チャージ2回) 体力を12秒間かけて100回復する。 ショップを訪れるとチャージが補充される。
- **サファイア クリスタル**（Sapphire Crystal・1027・300G）: マナ300
- **体力ポーション**（Health Potion・2003・50G）: 使用 体力を15秒間かけて120回復する。
- **モレロノミコン**（Morellonomicon・3165・2850G）: 魔力75 体力350 スキルヘイスト15 重傷 チャンピオンに魔法ダメージを与えると、3秒間40%の「負傷」を付与する。
- **ムダニ デカイ ロッド**（Needlessly Large Rod・1058・1200G）: 魔力65
- **ヴォイド スタッフ**（Void Staff・3135・3000G）: 魔力95 魔法防御貫通40%
- **ヘクステック オルタネーター**（Hextech Alternator・3145・1100G）: 魔力45 レヴド チャンピオンにダメージを与えると追加魔法ダメージを与える。

**材料（Data Dragon 16.23.1 の item.json の `from`。コアに出た完成品）**

- 黒炎のトーチ（2,800G） ＝ ロスト チャプター ＋ 運命の灰
- ライアンドリーの仮面（3,000G） ＝ 悲愴な仮面 ＋ 運命の灰
- リーライ クリスタル セプター（2,600G） ＝ ブラスティング ワンド ＋ ジャイアント ベルト ＋ 増魔の書
- シャドウフレイム（3,200G） ＝ ヘクステック オルタネーター ＋ ムダニ デカイ ロッド
- マリグナンス（2,700G） ＝ ロスト チャプター ＋ ブラスティング ワンド

### wiki: ブランド（エージェントの読み取り。`research\brand_wiki.md` をそのまま入れた）
#### wiki: ブランドのスキル（情報欄の「Last changed」は V26.13）
- **パッシブ**（Blaze）: 日本語名は「炎上」です（DD）。
  - 欄の値: 「EFFECT RADIUS: 475」（中心から）だけです。何の範囲かの説明はありません。炎の輪（爆発）の範囲とみられます（推測）。値は1か所だけです。
  - 付け方: スキルが当たった敵に、炎上（Ablaze）のスタックを1つ付けます。効果時間は4秒です（原文「apply a stack of Ablaze to enemies hit for 4 seconds, stacking up to 3 times and refreshing the duration of all stacks with each application.」）。
  - スタック: 最大3つです。付けるたびに、すべてのスタックの時間が4秒に戻ります（同じ原文）。
  - 強化: 炎上中の敵に次のスキルを当てると、そのスキルが強くなります（原文「Subsequent abilities used against a target with Ablaze are empowered.」）。中身は、各スキルの「Ablaze Bonus」です。
  - 燃焼のダメージ: 1スタックごとに、最大体力の 2% の魔法ダメージを、4秒かけて与えます。表示の切り替えでは「0.25秒ごとに最大体力の 0.167%（4秒間）」です（原文「2% of their maximum health over 4 seconds.」「0.167% of their maximum health every 0.25 seconds over 4 seconds.」）。
  - スタックは、別々にダメージを与えます。刻みのタイミングは、そのスタックを付けた時刻で決まります。時間が戻っても同じです（原文「Each stack of Ablaze deals damage to the target individually and applies their damage ticks dependent on the time they were applied, even if the duration of all the stacks are refreshed.」）。
  - 注記の目安（2スタック）: 最大体力の 6%（悪いタイミング）〜7%（良いタイミング）です（原文「At sub-optimal applied times, 2 stacks will deal a minimum of 6% maximum health damage over 4 seconds, but will deal 7% maximum health at optimal applied times.」）。
  - 注記の目安（3スタック）: 小型・中型のユニットに対しての値です。9%〜11%、良いタイミングで付け直すと最大 12% です（原文「Against small-medium units 3 stacks will deal a minimum of 9% maximum health at sub-optimal times, but 11% maximum health at optimal times.」「If these stacks are further refreshed at optimal times they can deal up to 12% maximum health over 4 seconds.」）。
  - 「付け直す（refreshed）」のツールチップは「By ablazing a target that's already at 3 stacks」です。チャンピオンは3スタックで爆発するので、この3スタックの値はチャンピオンには当てはまらないとみられます（推測）。
  - 注記の数値の計算の根拠は、書かれていません。今の「1スタック 2%」と合うかは、確かめられません。
  - 爆発の条件: 敵チャンピオンか大型モンスターに3スタック目を付けると、周りに炎の輪ができます。輪の中は視界が取れます。2秒後にスタックを消費して爆発します（原文「causing it to form a fiery ring around the target that grants sight within its radius and, after 2 seconds, consumes their stacks to explode.」）。
  - 爆発する対象として書かれているのは、チャンピオンと大型モンスターだけです（原文「At three stacks, champions and large monsters become unstable and explode」）。
  - 爆発のダメージ: 範囲内のすべての敵に、最大体力の 6%〜12%（レベルで上がる）（＋魔力100ごとに 2%）の魔法ダメージを与えます。同時に、炎上を1スタック付けます（原文「All enemies within the detonation are applied a stack of Ablaze and dealt magic damage equal to 6% – 12% (based on level) (+ 2% per 100 AP) of their maximum health」）。
  - 爆発のレベルごとの値（HTML のツールチップ）: Lv1 6%、Lv2 6.35%、Lv3 6.71%、Lv4 7.06%、Lv5 7.41%、Lv6 7.76%、Lv7 8.12%、Lv8 8.47%、Lv9 8.82%、Lv10 9.18%、Lv11 9.53%、Lv12 9.88%、Lv13 10.24%、Lv14 10.59%、Lv15 10.94%、Lv16 11.29%、Lv17 11.65%、Lv18 12% です。
  - 照合: 6%〜12% は V26.13「Base detonation damage reduced to 6% – 12% (based on level) of target's maximum health from 8% – 12% (based on level).」と一致します。魔力の係数は V10.22「Explosion AP ratio increased to 2% per 100 AP from 1.5% per 100 AP.」と一致します。2秒は V6.9「After 2 seconds」と DD（「2秒後に爆発」）と一致します。
  - 爆発の後: 輪が爆発した敵には、4秒間、炎上が1スタックより多く付きません（原文「Brand cannot stack Ablaze more than once on enemies that have had a ring explode from them in the last 4 seconds.」）。V6.9「they will not generate Blaze stacks again for 4 seconds」とも合います。3スタックにならないので、同じ敵を4秒以内に続けて爆発させることはできません（推測）。
  - 対象が倒れたとき: 3スタック目のスキルで対象が倒れても、輪はできます。爆発の前に対象が倒れても、爆発します（原文「The ring will form even if the target dies to the ability applying the third stack, and will still trigger the explosion if the target dies before it.」）。
  - マナの回復: 炎上中の敵を倒すか、スキルで敵を倒すと、マナが 20〜40（レベルで上がる）回復します（原文「Killing an enemy afflicted with Ablaze or any enemy with an ability restores 20 – 40 (based on level) mana.」）。
  - マナの回復のレベルごとの値（HTML のツールチップ）: Lv1 20、Lv6 25、Lv9 30、Lv12 35、Lv15 40 です（原文「20 at level 1, then +5 every 3 levels starting at level 6 and capped at level 15」）。V14.13「Mana restore reduced to 20 – 40 (based on level) from 30 – 50 (based on level).」と一致します。
  - 死んでも消えない: 炎上はデバフで、死んでも残ります（原文「Ablaze is a debuff that persists through death.」）。
  - 対象にできない敵: 爆発は、対象にできない状態（untargetable）の敵には当たりません。爆発の元になった敵でも同じです（原文「will not affect untargetable targets, even if the explosion originated from them.」）。
  - ダメージの種類: 燃焼は persistent damage、爆発は area damage です。どちらも indirect damage の扱いです。スペルシールドに防がれます（「Spell shield: Blocked」）。
  - モンスター: 燃焼はモンスターに 270% です。上限は、1回の刻みで非エピック 12.5/25/37.5、エピック 20/40/60、合計で非エピック 200/400/600、エピック 320/640/960 です（どれもスタック数1/2/3ごと）。爆発のモンスターへの上限は 270/355/440/525（Lv1/6/11/16）です。
- **Q**（Sear）: 日本語名は「焦炎」です（DD）。
  - 欄の値: コスト マナ 70、クールダウン 8/7.5/7/6.5/6 秒、詠唱 0.25秒、射程 1100（中心から）・1040（端から）、幅 120（端から）、速度 1600 です。
  - 発動: 指定した方向に火の玉を飛ばします。最初に当たった敵に、魔法ダメージを与えます。
  - ダメージ: 70/100/130/160/190（＋魔力の65%）です。
  - 炎上ボーナス: 炎上中の敵に当たると、1.75秒スタンします（原文「The target is stunned for 1.75 seconds.」）。
  - 照合: スタン 1.75秒は V25.16「Stun duration increased to 1.75 seconds from 1.5.」と一致します。基本ダメージは V14.3、係数 65% は V13.16 と一致します。コスト 70 は V14.21「Mana cost increased to 70 from 50.」と一致します。
  - クールダウンは、本体ページでは欄の1か所だけです。Patch_history のページ末尾のツールチップと DD も、同じ値です。
  - 射程・幅・速度・詠唱時間は、欄の1か所だけです。DD の射程は 1050 です（下の「DD との違い」）。
  - Q だけでスタン: スキルヘイストが 81/70/58/47/36〜162/145/129/113/96（相手との距離で変わる）あれば、ほかのスキルを使わずに Q→Q でスタンできます。1発目の炎上が切れる前に、2発目が当たるためです（原文「With an ability haste value of 81 / 70 / 58 / 47 / 36 to 162 / 145 / 129 / 113 / 96 based on the ranges of applications from the target, it is possible to apply the stun without having to use other abilities.」）。
  - 2回とも同じ距離なら、必要なスキルヘイストは 114/100/87/74/60 です（原文「The needed ability haste value if you remained at the same range from the target for both casts would be 114 / 100 / 87 / 74 / 60.」）。
  - ARAM には、スキルヘイスト −10 の補正があります（下の「モード別の違い」）。上の値が、この補正を考えに入れているかは、書かれていません。
  - 撃つ位置: 詠唱が終わったときの位置から撃ちます（原文「This ability will cast from wherever the caster is at the end of the cast time.」）。
  - 防がれるもの: スペルシールドに防がれます。ヤスオ・ブラウム・サミーラ・メルの、飛び道具を止めるスキルにも止められます（「Projectile: Blocked」）。
- **W**（Pillar of Flame）: 日本語名は「烈火の柱」です（DD）。
  - 欄の値: コスト マナ 60/70/80/90/100、クールダウン 10/9.5/9/8.5/8 秒、詠唱 0.25秒、射程 900、効果範囲 260（中心から）です。
  - 発動: 少し遅れて、指定した地点に火柱を出します。当たった敵に、魔法ダメージを与えます。
  - 遅れ（詠唱の後）: 0.627秒です（原文「After a 0.627 seconds delay」）。ツールチップは「0.625 seconds, but rounded up to the next game tick.」です。
  - 遅れ（詠唱を含む）: 0.891秒です（原文「The delay before the eruption does not include the cast time. The delay would be a total of 0.891 seconds if it included the cast time.」）。ツールチップは「0.889 seconds, but rounded up to the next game tick.」です。
  - ダメージ: 75/120/165/210/255（＋魔力の70%）です。
  - 炎上ボーナス: 炎上中の敵は、ダメージが 25% 増えます。増えた後は 93.75/150/206.25/262.5/318.75（＋魔力の87.5%）です（欄の名前は「Increased Damage」）。93.75 は 75 の 1.25倍、87.5% は 70% の 1.25倍です（計算で確認）。
  - 照合: 係数 70% と 87.5% は V25.19 と一致します。基本ダメージは V1.0.0.125 と一致します。クールダウンは、欄とページ末尾のツールチップの2か所で一致します（V6.9・DD とも一致）。コストは V6.9 と DD に一致します。25% は DD とも一致します。
  - 効果範囲 260 と詠唱 0.25秒は、欄の1か所だけです。射程 900 は、欄と DD で一致します。
  - 射程の外を指定すると、射程に入るまで歩いてから撃ちます（「Walk in range of the target location to cast」）。
  - スペルシールドに防がれます。
- **E**（Conflagration）: 日本語名は「焼灼」です（DD）。
  - 欄の値: コスト マナ 90、クールダウン 13/12/11/10/9 秒、詠唱 0.25秒、射程 675（中心から）、効果範囲 300・600（中心から）、速度 900 です。
  - 効果範囲のツールチップ: 300 は「Secondary target spread radius」、600 は「Secondary target spread radius if primary target was Ablaze」です。表示の切り替えではなく、2つの別の値です。
  - 発動: 指定した敵を燃やし、魔法ダメージを与えます。炎は周りの敵に広がり、同じダメージを与えます（原文「creates a blast that deals magic damage to them and causes the flame to spread from the target to nearby enemies, dealing them the same damage.」）。
  - ダメージ: 55/80/105/130/155（＋魔力の60%）です。
  - 炎上ボーナス: 対象が炎上中なら、広がる範囲が2倍（300 → 600）になります（原文「Conflagration's spread range is doubled.」）。
  - 広がる相手: 詠唱した時点で、対象の近くにいた敵です（原文「The flame spreads to enemies near the primary target at the time of cast.」）。
  - 後から範囲の外へ出た敵にも当たります。追いかける弾で広がるためです（原文「Enemies that move out of range after the fact will still be hit, as the flame is spread as homing missiles to each of its targets.」）。
  - 取り消し: 詠唱中に、対象が対象にできなくなる・倒れる・離れすぎる・見えなくなると、取り消されます。クールダウンにならず、コストも払いません。
  - 照合: 300 と 600 は V10.22（「Spread radius reduced to 300 units from 375.」「Blaze now increases Conflagration's spread radius to 600 units.」）と一致します。基本ダメージは V14.14、係数 60% は V13.22 と一致します。クールダウンは、欄・ページ末尾のツールチップ・V14.14・DD で一致します。コスト 90 は V26.13 と DD に一致します。
  - 射程の食い違い: 欄は 675 です。変更履歴は V3.15「Range reduced to 625 from 650.」です（その前に V1.0.0.125「Range reduced to 625 from 675.」）。DD も 625 です。両方を記録します。
  - 速度 900 と詠唱 0.25秒は、欄の1か所だけです。
  - 防がれるもの: スペルシールドに防がれます。飛び道具を止めるスキル（ヤスオなど）には止められません（「Projectile: Not Blocked」。ツールチップ「This projectile-like effect will bypass Yasuo's Wind Wall, Braum's Unbreakable, Samira's Blade Whirl, and Mel's Rebuttal.」）。
  - 敵チャンピオンに当てると、近くの敵ミニオンに狙われます（「Minion Aggro: Drawn」）。
- **R**（Pyroclasm）: 日本語名は「業火」です（DD）。
  - 欄の値: コスト マナ 100、クールダウン 100/90/80 秒、詠唱 0.25秒、射程 750（中心から）、効果範囲 600（中心から）、速度 750〜3000 です。
  - ツールチップ: 効果範囲 600 は「Bounce range, checked when fireball arrives at a target」、速度は「Acceleration 500u/s」です。
  - 発動: 指定した敵に火の玉を撃ちます。火の玉は、近くの敵とブランド自身の間を、最大4回跳ね返ります。敵に当たるたびに魔法ダメージです（原文「bounces between nearby enemies and Brand up to four times, dealing magic damage to enemies each time」）。
  - 跳ね返りの間隔: 0.15秒です（原文「having a 0.15-second delay between bounces.」）。1か所だけです。
  - ダメージ: 1回 100/175/250（＋魔力の30%）です。
  - 1人に当たる合計（「Total Single-Target Damage」）: 300/525/750（＋魔力の90%）です。1回の値のちょうど3倍です（計算で確認）。
  - 跳ね返りの優先: 炎上中の敵チャンピオン → ほかの敵チャンピオン → ほかの当てられる対象 → ブランド、の順です（原文「Pyroclasm prioritizes Ablaze enemy champions, then other enemy champions, then any valid bounce target, then Brand.」）。
  - 炎上ボーナス: 炎上中の敵に当たると、0.25秒スロウします。同じ敵に何度でも掛かります（原文「The target is slowed for 0.25 seconds. This can affect the same enemy more than once.」）。
  - スロウの強さ: 30/45/60% です。R のランクで上がります。スタック数による違いは、書かれていません。
  - 見えない敵にも跳ね返ります（原文「The target does not have to be visible for the fireball to bounce to them.」）。
  - 跳ね返る回数の食い違い: 本文は「up to four times」です。変更履歴は V1.0.0.151「Maximum bounces reduced to 5.」です。DD は「最大5回まで跳ね返る」です。最初の1発を数えるかどうかの違いとみられます（推測）。
  - 照合: 基本ダメージ 100/175/250 は V14.5 と一致します。係数 30% は V25.19「AP ratio per bounce increased to 30% AP from 25% AP.」と一致します。クールダウンは、欄・ページ末尾のツールチップ・V25.16・DD で一致します。コスト 100 は V3.9 と DD に一致します。スロウ 30/45/60% は V6.9 と一致します。
  - スロウの 0.25秒は、1か所だけです。射程 750 は、欄と DD で一致します。
  - スペルシールド: 最初の対象がスペルシールドを使うと、跳ね返りません。跳ね返りがスペルシールドに防がれると、その敵にはダメージが入りません。跳ね返りは続きます。
  - 対象にできなくなったとき: 飛んでいる先の敵が対象にできなくなると、弾は消えます。その位置に新しい弾ができ、残りの回数だけ跳ね返ります。
  - 新しい弾ができるのは、そのとき跳ね返れる相手がいるときだけです。行き先がブランドのときは、弾は消えません。
  - 着いたときに相手が倒れていても、そこから跳ね返ります（原文「The fireball will still bounce from the target even if they were dead upon arrival.」）。
  - 取り消し: 詠唱中に、対象が対象にできなくなる・倒れる・離れすぎる・見えなくなると、取り消されます。クールダウンにならず、コストも払いません。
  - ミニオン: 敵チャンピオンに当てても、近くの敵ミニオンに狙われません。ただし、これは意図しない動き（bug）と書かれています（原文「Pyroclasm's damage against enemy champions will not aggro nearby enemy minions.」の後に「(bug)」。ツールチップ「This is not intended.」）。テキストの変換では「(bug)」が落ちていたので、HTML で確認しました。
  - 飛び道具を止めるスキル（ヤスオなど）に止められます（「Projectile: Blocked」）。
- **基本ステータス**: 体力 570（＋105/Lv）、マナ 469（＋21）、体力自動回復 5.5（＋0.55）、マナ自動回復 11（＋0.6）（どちらも5秒あたり）、物理防御 24（＋4.2）、魔法防御 30（＋1.3）、攻撃力 57（＋3）、移動速度 340、通常攻撃の射程 550（遠隔）です。
  - 攻撃速度 0.681、AS ratio 0.625、Bonus AS「+2%」、攻撃の振りかぶり 18.75%、弾速 2000、会心ダメージ 200% です。
  - Bonus AS の「+2%」は、レベルごとの攻撃速度の伸びとみられます（推測）。V13.21「Attack speed growth increased to 2% from 1.36%.」と同じ値です。
  - 当たり判定の半径（Gameplay radius）65、選択の半径 120、通常攻撃の索敵範囲（Acq. radius）600 です。
  - 照合（変更履歴）: マナ自動回復 11 は V26.13、物理防御 24 は V26.11 と一致します。体力 570・体力の成長 105・物理防御の成長 4.2・攻撃速度 0.681 は V13.21 と一致します。マナ 469・マナの成長 21 は V8.9、魔法防御の成長 1.3 は V12.10、体力自動回復 5.5 は V8.3、移動速度 340 は V1.0.0.152、攻撃力 57 は V11.1 と一致します。
  - 魔法防御 30・体力自動回復の成長 0.55・マナ自動回復の成長 0.6・攻撃力の成長 3・射程 550 は、情報欄の1か所だけです。
  - 情報欄のほかの値: 分類 Burst（旧分類 Mage・Support）、リソース マナ、適応型は魔法、役割 Jungle・Support、発売日 2011-04-12 です。評価は Damage 3、Toughness 1、Control 2、Mobility 1、Utility 1 です。スタイルは「Exclusively uses abilities.」（100）です。
- **値段**: 225 BE / 260 RP（情報欄の「Store price: 225 | 260」。どちらが BE・RP かは、HTML のカテゴリ名「225 BE champion」「260 RP champion」で確認しました）。
- **変更履歴**: V26.19〜V26.23 は、読めた範囲に変更なし。Patch_history の最新の見出しは V26.13 です（本体ページの変更履歴の節も同じ）。
  - V26.13（最新。情報欄の Last changed と同じ）: 基本ステータス「Base mana regeneration increased to 11 from 9.」、パッシブ「Base detonation damage reduced to 6% – 12% (based on level) of target's maximum health from 8% – 12% (based on level).」、E「Mana cost increased to 90 at all ranks from 70 / 75 / 80 / 85 / 90.」。
  - それより前の大きな変更（1）V25.19: W「AP ratio increased to 70% AP from 60% AP.」「Empowered AP ratio increased to 87.5% AP from 75% AP.」、R「AP ratio per bounce increased to 30% AP from 25% AP.」。
  - それより前の大きな変更（2）V25.16: Q「Stun duration increased to 1.75 seconds from 1.5.」、R「Cooldown reduced to 100 / 90 / 80 seconds from 110 / 100 / 90.」。
  - ほかに、V26.11「Base armor reduced to 24 from 27.」と、V26.04・V25.08・V25.07 のモンスターへのダメージの変更があります。

#### wiki: モード別の違い（Map-Specific Differences）
| スキル | 違い（原文） |
|---|---|
| パッシブ | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena differences だけある。使わない） |
| Q | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Ultra Rapid Fire differences と Arena differences だけある。使わない） |
| W | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena differences だけある。使わない） |
| E | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena differences だけある。使わない） |
| R | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena differences だけある。使わない） |

- **確かめ方**: 元の HTML のタブ名（data-title）で確かめました。「Map-Specific Differences」の欄は5つ（スキルごとに1つ）です。中身は「Arena differences」（5つ）と「Ultra Rapid Fire differences」（Q だけ）だけです。data-title="ARAM" と data-title="Swiftplay" は、情報欄の補正のタブに1つずつあるだけです。
- **チャンピオン全体の補正**（情報欄の「Special statistics」）:
  - ARAM のタブ: 「Damage Dealt」「-5%」、「Damage Received」「+10%」、「Ability Haste」「-10」です。与えるダメージ −5%、受けるダメージ +10%、スキルヘイスト −10 です。
  - この値は、`digest\mayhem_overrides.md` の「ARAM の調整（Module の aram）」と同じです。同じファイルのメイヘムの表では、受けるダメージが +10% から +5% に変わります（原文「Damage received changed to +5% from +10%.」）。
  - Swiftplay のタブ: 値が無く、空です。
  - ほかのタブ（Arena は空。Nexus Blitz・One For All・Ultra Rapid Fire・Ultimate Spellbook には値あり）は、使わないので省略します。
  - テキストの変換では、どの値がどのモードかが分かりません（タブ名が落ちて、5組の値だけが並ぶ）。HTML で確かめました。
- **ARAM: Mayhem** の記載: 読めた範囲に無し。本体ページ・Patch_history・Strategy の HTML とテキストのどれにも、「Mayhem」の語がありません。
- **読めた範囲**:
  - 本体ページのテキスト `wikitext\Brand.txt`: 1〜2323行（全部）。スキルと基本ステータスは 1〜683行、スキンは 684〜1147行、ページ内の変更履歴は 1148〜1851行、Trivia・用語集・参考文献は 1852〜2323行です。
  - Patch_history `wikitext\Brand_Patch_history.txt`: 1〜785行（全部）。
  - Strategy `wikitext\Brand_Strategy.txt`: 1〜140行（全部）。
  - 元の HTML `dl\wiki\Brand.html`: タブ名（data-title）、ツールチップ（title 属性）、レベルごとの値（data-bot-values）、値段のカテゴリ、フッターを、スクリプトで探しました。
  - 本体ページのフッター: 「This page was last edited on 30 May 2026, at 00:40.」。Patch_history のフッター: 「This page was last edited on 23 June 2026, at 21:04.」。
  - DD `digest\dd\Brand.md`: 1〜17行（全部）。

#### wiki: Strategy（最終編集 2024-12-16 01:02。アーカイブ）
- バナーの原文: 「the League of Legends Wiki has decided to retire strategy pages and would recommend using other platforms (such as YouTube) to find guides.」「This page continues to exist for archive purposes.」
- フッターの原文: 「This page was last edited on 16 December 2024, at 01:02.」（`dl\wiki\Brand_Strategy.html`）
- 節: 「Champion Spotlight」（動画。テキスト無し）、「Recommended Items」（マップ別の表）、「Tips」、「Tricks」（Item Usage と Countering）です。「Ability Usage」と「Mastery Usage」は、見出しだけで中身がありません。
- 「Tips」の6段落は、DD の allytips・enemytips とほぼ同じ内容です。
- **要約**（照合で「合う」だった文から。数値は使いません）:
  - 集団戦: ブランドは、敵が固まっているほど大きなダメージを出します（S8・S29）。パッシブの爆発、E の延焼、R の跳ね返りが、どれも周りの敵に広がるためです（本体ページ）。
  - 集団戦: 味方に守ってもらえると、集団戦で強いです（S20）。
  - 炎上を付ける順番: スキルの組み合わせは、状況に合わせて変えます（S2）。
  - ミニオン: ミニオンを炎上させておくと、敵は E の延焼を嫌がって、ミニオンの近くに立ちにくくなります（S1）。
  - 相手から見た弱点: 最初の1発（Q か W）をよけられると、流れが崩れます（S4・S5）。
  - 相手から見た弱点: R の弾は出だしが遅いので、敵は味方から離れて跳ね返りを減らそうとします（S6・S7）。
  - 相手から見た弱点: 敵は、散らばって戦うのが対策です（S9・S30）。
  - 遠くからの削り: ブランドには回復が無いので、遠くからの削りに弱いです（S28）。
  - 行動妨害: ほかの柔らかいチャンピオンと同じく、行動妨害で止められると弱いです（S21）。
- **推奨アイテムの表**（文ではないので、照合の数に入れません。今のアイテムがあるかだけを、DD 16.23.1 の `item.json` で見ました。勧めとしては使いません）:
  - Howling Abyss の表: DD にあるのは、ガーディアン オーブ、ブーツ（Boots of Speed）、詰め替えポーション、ソーサラー シューズ、ラバドン デスキャップ、悲愴な仮面、ヴォイド スタッフ、ライアンドリーの仮面、リーライ クリスタル セプター、ゾーニャの砂時計、バンシー ヴェール、体力ポーション、ソーサリー エリクサーです。どれも map 12（ハウリング・アビス）で true です。
  - Howling Abyss の表で DD に無いもの: Hextech GLP-800（日本語名見つからず）、Oracle's Extract（日本語名見つからず）。
  - コラプト ポーションは DD にありますが、map 12 が false で、買えない扱い（purchasable: false）です。
  - Summoner's Rift の表: Warding Totem（日本語名見つからず）だけが DD に無いです。ほか（ドラン リング、体力ポーション、ブーツ、久遠のカタリスト、ブラスティング ワンド、アイオニア ブーツ、ロッド オブ エイジス、リーライ クリスタル セプター、ライアンドリーの仮面、ヴォイド スタッフ、ラバドン デスキャップ、モレロノミコン、ルーデン エコー、ゾーニャの砂時計、コントロール ワード、ソーサリー エリクサー）は DD にあります。
  - Twisted Treeline の表: メイヘムに関係しないので、細かくは省略します。名前の出るアイテムは、どれも DD にあります（ウーグレット ウィッチキャップは ID 228002 だけ）。
- **Strategy の文の照合**（単位は1つの文です。見出し・バナー・推奨アイテムの表は数えません。全30文です。S は文の番号です）:
  - 合う（13）:
    - S1「You can deter enemies from standing near their minions by setting them ablaze, due to Conflagration.」→ E は、対象が炎上中だと、広がる範囲が2倍になります。
    - S2「You can use Brand's abilities in a variety of combinations to maximize his in different situations.」→ 炎上中の敵には、次のスキルが強くなります。一般論として合います。
    - S4「Brand must land an ability before his combo is able to get started.」→ 炎上はスキルの命中で付きます。Q のスタンなどのボーナスは、炎上中だけです。
    - S5「Dodging his Sear or Pillar of Flame will disrupt his rhythm.」→ Q は方向指定、W は地点指定で遅れがあり、よけられます。E と R は対象指定です（「Targeting input: Unit」）。E も炎上を付けるので、E から始めれば、よけられずに炎上を付けられるとみられます（推測）。
    - S6「Try to move away from allies when you see Pyroclasm being cast.」→ R は、着いた相手の近くの敵に跳ね返ります。
    - S7「The initial missile speed is slow, which should give your team time to react.」→ R の弾は、遅い速度から加速します（欄の値とツールチップ）。
    - S8「Brand's passive allows him to excel against teams that cluster together.」→ 爆発は、範囲内のすべての敵に当たり、炎上を付けます。
    - S9「Be sure to split up against him.」→ S8 と同じ理由です。
    - S20「However, they tend to have poor teamfighting presence, while Brand excels at teamfighting, especially if he gets protection from his allies.」→ ブランドの部分が合います（範囲スキルが多い。逃げるスキルが無い。評価は Toughness 1・Mobility 1）。暗殺者の部分は確かめられません。
    - S21「Alternatively, just like any other squishy champion, CC locking Brand is an effective way to deal with him.」→ キットに、行動妨害を防ぐ・解く・逃げるスキルがありません。
    - S28「Brand has no natural sustain, and as such, he is vulnerable to continuous poke damage.」→ キットに回復とシールドがありません。あるのはマナの回復だけです。
    - S29「Brand deals the most damage against enemies which are very close to each other.」→ パッシブの爆発、E の延焼、R の跳ね返り、W の範囲が当てはまります。
    - S30「Stay spread from the rest of your team to avoid this, but watch out for when Brand is paired with dangerous assassins like Rengar or Kha'Zix which can prey at isolated enemies.」→ 散る部分が合います。レンガー・カ＝ジックスの部分は確かめられません。
  - 合わない（1）＝ **使わない文**:
    - S3「Pyroclasm bounces randomly between enemies, so try to cast it on a small group of enemies if you want to hit the same target multiple times.」→ 今は、跳ね返り先に優先順位があります（炎上中の敵チャンピオン → ほかの敵チャンピオン → ほかの対象 → ブランド）。「ランダム」は、今の説明と合いません。ブランドにも跳ね返るので、近くの敵が1人でも、同じ敵に3回当たるとみられます（「Total Single-Target Damage」が1回の3倍）（推測）。
  - 確かめられない（16）:
    - S10「Rylai's Crystal Scepter is a core item for Brand because his passive Blaze can apply it, …」→ アイテムの効果は、チャンプのページにありません。リーライ クリスタル セプターは DD にあります。
    - S11「Also, it allows Brand to more easily hit Sear on an enemy, to stun them.」→ S10 と同じです。
    - S12「Because Brand has a lot of area of effect damage, he can potentially slow entire teams this way.」→ 範囲ダメージが多いのは合います。スロウはアイテムの効果です。
    - S13「Liandry's Torment has great synergy with Brand's kit, …」→ アイテムの効果です。ライアンドリーの仮面は DD にあります。
    - S14「Also, the flat magic penetration helps a lot agains low magic resistance targets.」→ アイテムの性能です。
    - S15「Keep in mind that the burn damage is doubled if the enemy is affected by CC, thus having synergy with Rylai, …」→ 文脈から、ライアンドリーの仮面の燃焼の話とみられます（推測）。ブランドの炎上が行動妨害で2倍になる記載は、今の本体ページにありません。
    - S16「Magic penetration is a core for any AP caster, but in Brand's case, he benefits even more from it when compared to other AP champions, …」→ 前提の「炎上は最大体力の割合の魔法ダメージ」は今も同じです。ほかの AP チャンピオンより得をするかは、確かめられません。「対策は魔法防御だけ」は言い過ぎです（本体ページの用語集では、魔法ダメージはシールドなどでも減ります）。
    - S17「Void Staff allows Brand to bypass it directly, …」→ アイテムの効果です。ヴォイド スタッフは DD にあります。
    - S18「Brand is pretty hard to 1x1 if you can't burst him down quickly, …」→ 1対1の強さは主観です。スキルの部分（パッシブの継続ダメージ、炎上中の Q のスタン）は今も合います。リーライと体力のビルドは、アイテムの話です。
    - S19「Assassins like Fizz, LeBlanc, Zed, and Talon are the most reliable way to get rid of Brand.」→ フィズ・ルブラン・ゼド・タロンのキットは、このページにありません。
    - S22「Although Brand has a fantastic mid and late game, his early game is pretty weak.」→ 強い時間帯は主観です。
    - S23「He doesn't have enough damage, he doesn't have Rylai on his kit yet, his abilities cost a fair amount of mana …」→ コストが多いかどうかは主観です。リーライはアイテムです。
    - S24「With that in mind, you can prey on his early game by bullying him … or by camping him if you are the jungler.」→ SR のレーンとジャングルの話です。
    - S25「Try to prevent Brand from getting his core items.」→ アイテムの話です。
    - S26「Another way to deal with Brand is picking a mage with superior range, like Lux or Xerath.」→ ラックス・ゼラスの射程は、このページにありません。
    - S27「They can poke Brand from a safe distance where it is pretty hard for him to catch them with his spells.」→ S26 と同じです。
  - 数: 合う 13、合わない 1、確かめられない 16（合計 30）。

#### wiki: DD との違い
- Q の射程: wiki は 1100（中心から）・1040（端から）、DD は 1050 です。
- E の射程: wiki の欄は 675、DD は 625 です。wiki の変更履歴（V3.15「Range reduced to 625 from 650.」）も 625 です。
- R の跳ね返る回数: wiki の本文は「up to four times」、DD は「最大5回まで跳ね返る」です。wiki の変更履歴（V1.0.0.151「Maximum bounces reduced to 5.」）も5回です。
- R の跳ね返りの優先: DD は「優先的に敵チャンピオンの「炎上」スタックを最大にしようとする」です。wiki は「炎上中の敵チャンピオン → ほかの敵チャンピオン → ほかの対象 → ブランド」です。DD の書き方は、V6.9 の「Now prioritizes giving enemies 3 stacks of Blaze.」（2スタック → 1スタック → 無し の順）に近いです。DD が古い説明のままの可能性があります（推測）。
- DD の allytip「最初に放った対象が炎上中でない場合、ランダムに跳ね返る」: wiki の本文に、ランダムの記載はありません。
- パッシブのマナの回復: DD は「炎上中の敵ユニットを倒すとマナを回復する」だけです。wiki は「炎上中の敵か、スキルで倒した敵」で、量は 20〜40 です。
- 一致したもの: クールダウン（Q 8/7.5/7/6.5/6、W 10/9.5/9/8.5/8、E 13/12/11/10/9、R 100/90/80）、コスト（Q 70、W 60/70/80/90/100、E 90、R 100）、W の射程 900、R の射程 750、W の炎上ボーナス 25%、E の範囲が2倍、パッシブの4秒・3スタック・2秒後の爆発です。

#### 取得できなかった項目（wiki・ブランド）
- スキル別の ARAM の違い: 見つからず。どのスキルにも「ARAM differences」がありません（Arena と Ultra Rapid Fire の違いだけ）。
- スキル別の Swiftplay の違い: 見つからず。情報欄の Swiftplay のタブも空です。
- ARAM: Mayhem の記載: 見つからず。
- V26.19〜V26.23 の変更: 見つからず。Patch_history の最新の見出しは V26.13 です。
- パッシブの「EFFECT RADIUS 475」が何の範囲か: 説明が見つからず。
- 燃焼の刻みの回数: 見つからず。「0.25秒ごとに 0.167%」と「4秒で 2%」が何回の刻みでつながるかは、書かれていません。
- 注記の「2スタックで 6〜7%」などの計算の根拠: 見つからず。
- R でブランドに跳ね返るときの間隔: 見つからず。V10.22 に「Bounces off Brand "sticks" to him slightly longer to temper 0-distance instant bursts.」とありますが、今の本文は「0.15-second delay between bounces」だけです。
- Q→Q のスタンに要るスキルヘイストが、ARAM のスキルヘイスト −10 を考えに入れているか: 見つからず。
- E の射程（675 と 625）と Q の射程（1100・1040 と 1050）の、どちらがクライアントの表示に近いか: wiki からは分からず。
- Strategy の「Champion Spotlight」: 動画で、テキストがありません。
- Strategy の「Ability Usage」「Mastery Usage」: 見出しだけで、中身がありません。

### あなたの試合: ブランド（`user_w35.py`）

- 入力
  - processed（12/2 12:08 の build_dataset。468試合）: SR は 12/02 11:57 開始の試合まで、メイヘムは 12/02 00:47 開始の試合まで。
  - processed に無い LCU の試合: なし（12/2 の fetch_lcu は、LoL クライアントが起動していなかったので回していない）
  - あなたのメイヘム（リメイクを除く）: 124試合。
- 勝率は Wilson の95%区間。10試合未満は（参考）。リメイク・Bot・練習・チュートリアルは勝率から除く。
- LCU の試合は、味方への回復・シールドと死亡時間が0、ポジションと challenges の列が空（CLAUDE.md）。ダメージ比率・被ダメ＋軽減の比率・KP は計算した値（dmg_share・tank_share・kp_calc）。
- **ほかのプレイヤーの節は、集計だけ**です（シートにも集計だけを書く。試合ごとの日時・相手の名前は書かない）。

#### ブランドを使った試合（全キュー。リメイク等も表に残す）
- 0試合（全キュー）

#### メイヘムの同じ試合の同クラスとの比べ（あなたの試合）
- メイヘムで使った試合なし

#### メイヘムで、あなた以外のブランド（あなたを除く両チーム。リメイクを除いた試合。集計だけ）
- （公開するメタメモでは、相手・味方にいたときのあなたのチームの勝敗と、3人未満の体の内訳・範囲・ビルド・オーグメントは載せていない。シートの担当メモ 6章と同じ決まり。数え方は第34波と同じ）
- **人数と平均**: 15人。ダメージ比率の平均 **29.2%**、被ダメ＋軽減の比率の平均 12.6%（第34波と同じ定義）。
- 内訳: 味方 6人・相手 9人。
- ダメージ比率の範囲: 17.9%〜40.4%（中央値 29.6%）。
- そのブランドたちの K/D/A の平均: 11.1 / 8.6 / 20.8、デス/10分の平均 5.11。
- 最終ビルドに入っていた人数（15人中。多い順の上位12。消耗品・靴も数えた）: ソーサラー シューズ 14人、ライアンドリーの仮面 13人、黒炎のトーチ 12人、リーライ クリスタル セプター 10人、シャドウフレイム 6人、モレロノミコン 5人、ラバドン デスキャップ 4人、ムダニ デカイ ロッド 3人、マリグナンス 3人、ヴォイド スタッフ 2人、ヘクステック オルタネーター 2人、詰め替えポーション 2人
- うち、心の鋼 0人・ワーモグ アーマー 0人。
- オーグメントを選んでいた人数（15人中。多い順の上位12。勝率は出さない）: 腕利きスナイパー 4人、マジックミサイル 4人、獄炎路 3人、エウレカ 3人、ツインファイア 2人、マークスメイジ 2人、貪欲な束縛 2人、再帰 2人、エーテル武器 2人、アーケイン アクシオム 2人、クリムゾン・コバルト 2人、ブンブン！ 2人

#### ブランドに倒されたデス（deaths の killer がブランド）
- 全キュー 22回、うちメイヘム 20回（processed の deaths.csv と、タイムラインのある LCU の試合）。キュー別: メイヘム 20回、Bot 2回

#### 所持
- 所持（`champions_minimal` の ownership.owned。12/02 12:05 の取得）。購入日時 2026-10-12 00:03

### 選択画面の扱いと第34波の点（共通の担当メモ `brief\ctx\_common_w35.md` の行）
- 選択画面の決まり（[遠隔シート](../common/cheatsheet_ranged_26.23.md) 3-1）・買う判断・ビルドの決まりは、引用だけで、変えていません。

| 体 | 届け方（遠隔シート） | arammayhem（データ日 11/29） | 遠隔シート 3-1（11/23） | 攻略シート 6章（11/18） | デッキと値段 | 第34波の点 | ほかのプレイヤー（あなたの試合） |
|---|---|---|---|---|---|---|---|
| ブランド（`brand`） | 遠隔・スキル型 | #30 A・49.57%・ピック率 11.90%（Rank Δ ▲1） | 「**取ってよい**／遠隔・スキル型／ブランド／#37 A・49.32%／4」 | 「46（A・48.75%）／ブランド（26.23 強化）／A／取ってよい／…／黒炎のトーチ → ライアンドリーの仮面 → リーライ クリスタル セプター」（型A＝遠くから削る） | 所持（値段 225 BE / 260 RP） | TF・アーリ型の6つ（B）: **5/6**（満たさない: M5 同じ型のビルド（0/5））／ケイトリン・アッシュの6つ（A）: 4/6（満たさない: T1・T5） | **人数と平均**: 15人。ダメージ比率の平均 **29.2%**、被ダメ＋軽減の比率の平均 12.6%（第34波と同じ定義）。 |

- **ブランド**: 今は **A #30**。3-1 では「**取ってよい**」（遠隔・スキル型。3-1 の時点は #37 A）。今も A なので、段は同じ。

### 取得できなかった項目（第35波・ブランド）
- arammayhem: 試合数・地域・ランク帯（どのページにも書かれていない）。コアと完成品の表のパッチ（ページに書かれていない。第26〜31波では 26.22 の値のままとみていた）。靴とスタートの表のパッチ。
- オーグメントの効果のうち、上の表で「見つからず」の行。説明文が途中で切れているもの（「the required number of」など）は、サイトの表示のまま。
- wiki で読めなかった値は、上の wiki の節の「取得できなかった項目」にあります。

## 取得の不具合と直し方（第35波）
- arammayhem のオーグメントのページの URL は、名前のケバブ（例: jeweled-bracelet）とは限りませんでした（スタックサウルス・レックスは `stackosaurusrex`。ビルドのページのリンクで確かめて取り直した）。
- オーグメントのページの名前の前に「NEW」が付くもの（スライムタイム）で、名前とレア度が1つずれていました。`aug_w35.py` で「NEW」を外すように直しました（第30波の扱いと同じ）。
- `user_w35.py` の作りかけで、ほかのプレイヤーの勝敗の列名が重なる不具合と、デス/10分の列が participants に無い不具合を直しました（出力には影響なし。直した後に回した）。
- wiki の読み取りの一部（ジリアンなど）に、「ARAM の違いは、メイヘムでもそのまま効く」という書き方があります。これは、wiki の「メイヘムは ARAM の調整を引き継ぐ」という記述からの読みです。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとされるため、シートでは「メイヘムにもかかるかは確かではない」と書きました（上の wiki の節は、エージェントの読み取りのまま）。
- 12/2 15:4x に、利用の上限で、wiki の読み取りのエージェント5つ（スウェイン・ドレイヴン・ビクター・グレイブス・ヴェイン）と書き手2つが途中で止まりました。15:50 のリセットの後、止まったところから続けさせました。スウェイン・ドレイヴン・ビクターの読み取りは、止まる前にファイルを書き終えていて（5つの節がそろっていた）、そのまま使いました（最後の自己確認は済んでいない）。
