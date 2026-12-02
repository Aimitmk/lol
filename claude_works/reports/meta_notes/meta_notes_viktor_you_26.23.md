# メタメモ（ビクターのメイヘム用シート・あなた用。第35波）

作成日: 2026-12-02

| 項目 | 内容 |
|---|---|
| 目的 | 12/2 の依頼「ブランドとスレッシュとオレリアン・ソルとジリアンとソナとビクターとルシアンとグレイブスとコーキとドレイヴンとヴェインとジンとカイ＝サとスウェインとのmd fileが欲しい」への調査です。12/2 のあなたの回答で、14体ともメイヘム用の1枚だけを作りました（読み手はあなた）。このファイルはビクターの分です |
| シート | [ビクター（メイヘム用・あなた用）](../mayhem/cheatsheet_viktor_you_mayhem_26.23.md) |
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
| 2026-12-02 13:53:19 | https://arammayhem.com/build/viktor/ | 200 487,556 |
| 2026-12-02 14:53:40 | https://arammayhem.com/tier-list/ | 200 255,514 |
| 2026-12-02 14:54:58 | https://wiki.leagueoflegends.com/en-us/Viktor | 200 633,705 |
| 2026-12-02 14:55:01 | https://wiki.leagueoflegends.com/en-us/Viktor/Patch_history | 200 438,055 |
| 2026-12-02 14:55:04 | https://wiki.leagueoflegends.com/en-us/Viktor/Strategy | 200 210,772 |

- 読み取り（第33・34波のスクリプトを、このセッションの作業フォルダに写して使った）
  - arammayhem のビルド: `aram_only.py`（中身は `sites_parse.aram()`）。オーグメント・コンボ欄・スキル・スタート・靴・コア・完成品。
  - arammayhem のオーグメントの説明文: `aug_w35.py`（新しく書いた。「← Back to Augments 名前 レア度 説明 Last updated」の並び）。
  - wiki: `wiki_text.py` で本文をテキストにし、1体に1つのエージェントが読んだ（指示書 `wiki_brief_w35.md`。WebFetch は使っていない）。
  - メイヘムの調整: `mayhem_overrides.py`（ARAM: Mayhem のページの List of mode overrides と、Module:ChampionData の aram の値）。
  - Data Dragon: 第24波の DD のまとめ（16.23.1。`digest\dd\Viktor.md`・`_items.md`）。
  - あなたの試合: `user_w35.py`（user_w30.py を14体に広げた）。ほかのプレイヤーは、リメイクを除いたあなたのメイヘムの試合で数えた（第34波と同じ定義）。processed だけで第34波のシートの値（ほかのプレイヤーの人数・平均、スレッシュ・スウェインのあなたの値）が出ることを、自己テストで確かめた（`digest\user\_selftest.md`）。

## 結果（第35波）

### arammayhem: ティアリスト（データ日の確かめ）
- 12/2 14:53 の取り直し: 「Updated for Patch 26.23 · Data updated: 2026-11-29」。第34波の取得（13:03）の見出しも「Updated for Patch 26.23 · Data updated: 2026-11-29」で、同じでした。
- ビクター（Viktor）: Tier A・順位の動き▲1・勝率 51.73%・クラス Mage（ティアリストのページ）

### arammayhem: ビクター（26.23・データ日 2026-11-29。スクリプトで取得）
- **見出し**: A・#43（Rank Δ ▲1）・勝率 51.73%・ピック率 5.82%
- **オーグメント**（ページ上の評価・順位 / 全体の評価・順位 / 出現率）
  - プリズム: エウレカ S-#4 / S#10 / 16.41%、ジュエル ガントレット S#3 / S#9 / 13.44%、無限再帰 S#1 / S#5 / 7.85%、クエスト: ウーグレット ウィッチキャップ A+#8 / S-#19 / 7.44%、獄炎路 A+#9 / A+#24 / 5.05%、狂気の化学者 S-#5 / S-#13 / 4.51%
  - ゴールド: 大魔導師のジュースボックス A+#10 / S-#15 / 14.10%、ストームサージ アップグレード A+#13 / A+#27 / 12.37%、ブンブン！ S#2 / S+#2 / 11.53%、縮小エンジン S-#5 / S#6 / 10.72%、再帰 S-#6 / S#8 / 10.02%、変質: プリズム S#3 / S+#3 / 9.79%
  - シルバー: 変力装置 S-#4 / A+#25 / 11.89%、ホームガード S#2 / A+#21 / 7.30%、魔法的思考 A#10 / A#36 / 7.09%、ツインファイア A+#7 / A+#32 / 5.57%、ゴアドリンク S-#3 / A+#23 / 5.30%、マナなんていらない B+#15 / A-#52 / 4.04%
- **コンボ欄**（1件。説明は英語の原文）: Ethereal Weapon（C・Trap）「Abilities can't trigger Q's empowered auto.」
- **スキル**（最大にする順。ピック率 / 勝率）: Q＞E＞W 32.83% / 50.69%、Q＞W＞E 23.07% / 50.59%、E＞Q＞W 12.17% / 50.17%
- **スタート**（ピック率 / 勝率）: ヘクステック オルタネーター 1.47% / 56.22%、増魔の書 → ガーディアン オーブ 2.46% / 54.10%、ロスト チャプター 29.03% / 53.31%、詰め替えポーション → ロスト チャプター 12.00% / 53.05%、ムダニ デカイ ロッド 2.16% / 53.35%
- **靴**: ソーサラー シューズ 39.43% / 51.41%、アイオニア ブーツ 4.60% / 50.98%、スイフトネス ブーツ 1.57% / 52.15%
- **コア上位5**: ルーデン エコー → シャドウフレイム → ラバドン デスキャップ（13.08% / 50.71%）、黒炎のトーチ → ライアンドリーの仮面 → シャドウフレイム（7.70% / 53.82%）、ルーデン エコー → シャドウフレイム → ストームサージ（5.51% / 48.54%）、ルーデン エコー → リッチ ベイン → シャドウフレイム（3.44% / 48.92%）、黒炎のトーチ → シャドウフレイム → ラバドン デスキャップ（2.81% / 52.84%）
- **完成品の上位5**: シャドウフレイム（69.84% / 50.59%）、ラバドン デスキャップ（54.97% / 51.09%）、ルーデン エコー（52.53% / 50.34%）、ライアンドリーの仮面（39.63% / 52.49%）、黒炎のトーチ（35.55% / 53.73%）
- **ページの履歴**（Stats history のスナップショット。日付はスナップショットの日。48件のうち 11/10 以降）

| スナップショット | パッチ | Tier・順位 | 勝率 | ピック率 |
|---|---|---|---|---|
| 2026-11-10 | 26.22 | A・#29 | 52.22% | 6.21% |
| 2026-11-12 | 26.22 | A・#29 | 52.17% | 6.26% |
| 2026-11-13 | 26.22 | A・#29 | 52.17% | 6.28% |
| 2026-11-14 | 26.22 | A・#29 | 52.20% | 6.30% |
| 2026-11-15 | 26.22 | A・#31 | 52.23% | 6.33% |
| 2026-11-16 | 26.22 | A・#29 | 52.23% | 6.40% |
| 2026-11-17 | 26.22 | A・#28 | 52.22% | 6.43% |
| 2026-11-18 | 26.22 | A・#31 | 52.19% | 6.46% |
| 2026-11-19 | 26.22 | A・#31 | 52.19% | 6.48% |
| 2026-11-20 | 26.22 | A・#31 | 51.71% | 6.98% |
| 2026-11-21 | 26.23 | A・#42 | 51.57% | 6.22% |
| 2026-11-23 | 26.23 | A・#44 | 51.51% | 6.07% |
| 2026-11-24 | 26.23 | A・#45 | 51.49% | 5.95% |
| 2026-11-25 | 26.23 | A・#45 | 51.53% | 5.89% |
| 2026-11-27 | 26.23 | A・#44 | 51.62% | 5.84% |
| 2026-11-28 | 26.23 | A・#45 | 51.66% | 5.83% |
| 2026-11-29 | 26.23 | A・#44 | 51.70% | 5.82% |
| 2026-11-30 | 26.23 | A・#43 | 51.73% | 5.82% |
- スナップショットの日付は、データ日の翌日とみられます（第30波と同じ見方。推測）。

### arammayhem: オーグメントの効果（ビクターのページに出た18個）
- 出どころ: 第35波（今回取った説明文）、第34波（オーグメントの8ページ。12/2 13時台）、第30波（12ページ。11/30）、第3波（[メタメモ](meta_notes_26.23.md)の「### オーグメントの効果（arammayhem の説明文）」。全体の Tier・順位は 11/19 時点）。どれも英語の説明文のまま（第3波の表は、その表の書き方のまま）。
- オーグメントの勝率は載せない（Riot の開発者ポリシー）。

| レア度 | 日本語名 | 英語名 | ページ上の評価・順位 / 全体の評価・順位 / 出現率 | 説明文（出どころ） |
|---|---|---|---|---|
| プリズム | エウレカ | Eureka | S-#4 / S#10 / 16.41% | 第3波の表（下） |
| プリズム | ジュエル ガントレット | Jeweled Gauntlet | S#3 / S#9 / 13.44% | 第3波の表（下） |
| プリズム | 無限再帰 | Infinite Recursion | S#1 / S#5 / 7.85% | 第3波の表（下） |
| プリズム | クエスト: ウーグレット ウィッチキャップ | Quest: Wooglet's Witchcap | A+#8 / S-#19 / 7.44% | 第3波の表（下） |
| プリズム | 獄炎路 | Infernal Conduit | A+#9 / A+#24 / 5.05% | 第3波の表（下） |
| プリズム | 狂気の化学者 | Mad Scientist | S-#5 / S-#13 / 4.51% | 第3波の表（下） |
| ゴールド | 大魔導師のジュースボックス | Warlock Juicebox | A+#10 / S-#15 / 14.1% | 第3波の表（下） |
| ゴールド | ストームサージ アップグレード | Upgrade Stormsurge | A+#13 / A+#27 / 12.37% | When Stormsurge applies Squall, it now detonates in an area, dealing additional damage and marking enemies with a secondary Squall.（第34波。更新 Nov 30, 2026） |
| ゴールド | ブンブン！ | BEES!!! | S#2 / S+#2 / 11.53% | 第3波の表（下） |
| ゴールド | 縮小エンジン | Shrink Engine | S-#5 / S#6 / 10.72% | 第3波の表（下） |
| ゴールド | 再帰 | Recursion | S-#6 / S#8 / 10.02% | 第3波の表（下） |
| ゴールド | 変質: プリズム | Transmute: Prismatic | S#3 / S+#3 / 9.79% | 第3波の表（下） |
| シルバー | 変力装置 | ADAPt | S-#4 / A+#25 / 11.89% | 第3波の表（下） |
| シルバー | ホームガード | Homeguard | S#2 / A+#21 / 7.3% | 第3波の表（下） |
| シルバー | 魔法的思考 | Witchful Thinking | A#10 / A#36 / 7.09% | Grants 20 to 80 ability power.（第30波。更新 Nov 29, 2026） |
| シルバー | ツインファイア | Twin Fire | A+#7 / A+#32 / 5.57% | 第3波の表（下） |
| シルバー | ゴアドリンク | Goredrink | S-#3 / A+#23 / 5.3% | 第3波の表（下） |
| シルバー | マナなんていらない | No Mana, No Problem | B+#15 / A-#52 / 4.04% | All mana from your items is converted to Ability Power.（第30波。更新 Nov 29, 2026） |

**第3波の表から写した行**（行をそのまま。全体の Tier・順位は 11/19 時点）

| 日本語名 | 英語名 | レア度 | 全体 Tier・順位 | 効果（原文） | 変更 |
|---|---|---|---|---|---|
| エウレカ | Eureka | プリズム | S #15 | Gain ability haste equal to 30% AP. |  |
| ジュエル ガントレット | Jeweled Gauntlet | プリズム | S #14 | Your abilities can now critically strike for (145% + bonus critical damage ) damage. Additionally, gain 25% (+ 4.5% per 100 AP) critical strike chance. If both Jeweled Gauntlet and Vulnerability are equipped, only rolls the critical strike chance of the augment that has the higher critical damage (or either if equal). |  |
| 無限再帰 | Infinite Recursion | プリズム | S #7 | Gain 60 ability haste, increased by 3 each time you score a champion takedown. |  |
| ウーグレット ウィッチキャップ | Quest: Wooglet's Witchcap | プリズム | S- #39 | Gain a Needlessly Large Rod. Quest: Obtain Rabadon's Deathcap and Zhonya's Hourglass. Reward: Upon completing your Quest, convert the items you obtained for the quest into Wooglet's Witchcap. |  |
| 獄炎路 | Infernal Conduit | プリズム | A+ #43 | Your Abilities apply an infinitely stacking Burn, dealing 2 to 20 (+ 2.8% bonus AD) (+ 1.2% AP) magic damage per second for 3 seconds. All your Burn effects lower your basic Ability Cooldowns by 0.08 seconds when they damage enemy champions. |  |
| 狂気の化学者 | Mad Scientist | プリズム | S #18 | Upon acquiring this augment and each time you respawn, gain either 30% adaptive force, 20% bonus health, and 40% increased size or 70 ability haste, 40% bonus movement speed, and 40% reduced size. |  |
| 大魔導師のジュースボックス | Warlock Juicebox | ゴールド | S #21 | Gain the required number of Omnivamp. |  |
| ブンブン！ | BEES!!! | ゴールド | S+ #2 | Your abilities occasionally fling an exploding beehive at your enemies that deals damage, slows, and applies On-Hit effects. | 26.22 弱体化 |
| 縮小エンジン | Shrink Engine | ゴールド | S #11 | Scoring a champion takedown generates a stack, stacking infinitely. For each stack, gain 10 ability haste and 2% bonus movement speed, and reduce your size by 4%. Lose 65% of stacks on death. Size reduction is capped at 80% (20 stacks). |  |
| 再帰 | Recursion | ゴールド | S #10 | Grants 60 ability haste. |  |
| 変質: プリズム | Transmute: Prismatic | ゴールド | S+ #3 | Gain one random Prismatic augment, excluding the other two offerings in your current assortment. |  |
| 変力装置 | ADAPt | シルバー | A+ #48 | Convert all of your bonus attack damage into ability power at a rate of 1 ability power per 0.6 bonus attack damage. Additionally, increase your ability power by 15%. |  |
| ホームガード | Homeguard | シルバー | S- #37 | Gain 100% bonus movement speed. This bonus is lost for 3 seconds after taking damage from champions. |  |
| ツインファイア | Twin Fire | シルバー | A+ #64 | Damaging abilities launch 1 (+ 1 per 33.33% critical strike chance) firecracker missiles at the target that each deal 10 to 30 (+ 7% bonus AD) (+ 7% AP) magic damage (5 second cooldown). Additionally, gain 25% critical strike chance. |  |
| ゴアドリンク | Goredrink | シルバー | S- #34 | Gain 15% omnivamp. |  |

**同じ節の「wiki で補った数値」から写したもの**

| オーグメント | wiki の値 | arammayhem の説明文との違い |
|---|---|---|
| 大魔導師のジュースボックス | オムニヴァンプ 10%（＋魔力100ごとに3%） | 説明文は数値なし |

### arammayhem: コンボ欄
- Ethereal Weapon（C・Trap）: 「Abilities can't trigger Q's empowered auto.」
- コンボ欄にだけ出るオーグメント（エーテル武器。このチャンプのページの表に無いので、ページ上の評価と出現率は無い）の効果: 第3波の表の行: | エーテル武器 | Ethereal Weapon | ゴールド | S #19 | Your abilities apply on-hit effects (1 second cooldown per target). |  |

### メイヘムの調整（wiki。第34波の保存（12/2 13:12）を使い回した）
- 出典: [ARAM: Mayhem](https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem) の「List of mode overrides」と、Module:ChampionData の aram の値（`mayhem_overrides.py`）。
- メイヘムの調整＝ARAM の調整に、メイヘムの上乗せを重ねたもの。メイヘムの表の「changed to X from Y」の Y は ARAM の値（X がメイヘムでの値）。

| チャンプ | ARAM の調整（Module の aram） | メイヘムの表（原文） | wiki の Last changed（Module） |
|---|---|---|---|
| ビクター（Viktor） | 与えるダメージ ±0%、受けるダメージ ±0% | 表に無し（ARAM の調整のまま） | V26.22 |
- wiki のページの編集者の注記（原文）: 「In the table below, assume the fork date of the in-game table to be 25.17, per the latest observations」。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとみられ、今の ARAM の値と同じとは限りません（第30波と同じ）。
- 同じページの「Health relic」の行（原文の要約）: 範囲の回復は、減った体力の22%（通常は16%）。マナの回復も、減ったマナの22%（通常は16%）（第30波と同じ）。

### wiki: ARAM の調整の元のデータ（Module:MapChanges/data/aram。第34波の保存）
```
["Viktor I"] = [=[
    * Stacks per takedown changed to 8.
    * Stacks per large minion reduced to 5.
    * {{sbc|New Effect:}} Passively generates 1 stack every 5 seconds.
    ]=],
```

### Data Dragon 16.23.1: スキル説明とヒント（第24波の DD のまとめ）

#### ビクター（Viktor・id Viktor・key 112）

- 称号: アーケインの先触れ / タグ: Mage / 難易度: 9 / リソース: マナ
- P グロリアス・エヴォリューション（Glorious Evolution）: 敵を倒すたびに「ヘクス フラグメント」を獲得する。「ヘクス フラグメント」を100個獲得するごとに、発動効果スキルが1つ恒久的に強化される。すべての通常スキルをアップグレードすると、「ヘクス フラグメント」を100個獲得してアルティメットスキルが強化できる。
- Q パワーブラスト（Siphon Power）: CD 9/8/7/6/5 / 射程 600 / コスト 45/50/55/60/65 / 敵ユニットを狙い撃って魔法ダメージを与え、自身にシールドを張り、次の通常攻撃のダメージが強化される。 強化: 「パワーブラスト」のシールドが60%増加し、このスキルを発動後、移動速度が増加する。
- W グラビティフィールド（Gravity Field）: CD 17/16/15/14/13 / 射程 800 / コスト 65 / 強力な重力場を発生させる装置を展開し、範囲内の敵にスロウ効果を付与する。 また、装置から抜け出せなかった敵にスタン効果を付与する。 強化: スキルが敵にスロウ効果を付与する。
- E ヘクステック レイ（Hextech Ray）: CD 12/11/10/9/8 / 射程 525 / コスト 60/70/80/90/100 / バイオメカニカルアームから「ヘクステック レイ」を発射し、一直線にフィールドを焼き払いながら、命中した敵ユニットにダメージを与える。 強化: 「ヘクステック レイ」が焼き払った地面が爆発し、魔法ダメージを与える。
- R アーケインストーム（Arcane Storm）: CD 120/100/80 / 射程 700 / コスト 100 / フィールド上に「アーケインストーム」を召喚し、魔法ダメージを与えて、敵の詠唱を中断させる。嵐は一定時間ごとに周囲のすべての敵に魔法ダメージを与え、ビクターが移動方向を変えられる。 強化: 「アーケインストーム」の移動速度が25%増加し、嵐でダメージを受けたチャンピオンが倒されるたびに嵐が大きくなり、効果時間が延長される。
- allytips（味方向け）:
  - 「ヘクステック レイ」は、離れた敵の体力を削ったり、牽制にも使える強力なスキルだ。「グラビティフィールド」と組み合わせて使い、敵に思い通りの位置取りをさせないようにしよう。
  - 適切なタイミングで適切なスキルを強化するのがポイント。選択はくれぐれも慎重に。
- enemytips（敵向け）:
  - ビクターは中距離戦で本領を発揮する。彼の得意な距離に入らないよう注意しよう。
  - ビクターがどれだけスキルを強化しているかは、杖の玉の色(紫、黄、青、赤)から判断できる。

### Data Dragon 16.23.1: アイテムの説明（ビクターの表と、あなたの最終ビルド、ほかのプレイヤーの最終ビルドに出たもの。SR の行）
- 出典: 第24波の DD のまとめ（`_items.md`。HTML を除いた説明）。値が空になっている所は、DD の説明文に数値が入っていないものです。

- **ルーデン エコー**（Luden's Echo・6655・2750G）: 魔力100 マナ600 スキルヘイスト10 エコー ダメージスキルが6発のエコーを放ち、対象と周囲の敵に追加魔法ダメージを与える。残りのエコーはメインの対象に向かって放たれ、20%のダメージを与える。
- **シャドウフレイム**（Shadowflame・4645・3200G）: 魔力110 魔法防御貫通15 シンダーブルーム 体力が40%未満の敵に対する魔法ダメージおよび確定ダメージがクリティカルとなり、ダメージが20%増加する。
- **ラバドン デスキャップ**（Rabadon's Deathcap・3089・3500G）: 魔力130 マジカルオーパス 合計魔力を30%増加させる。
- **黒炎のトーチ**（Blackfire Torch・2503・2800G）: 魔力80 マナ600 スキルヘイスト20 悪意の炎 ダメージスキルが3秒間、の追加魔法ダメージを与える。 黒炎 「悪意の炎」の影響を受けた敵チャンピオン、エピックモンスター、大型モンスター1体ごとに、魔力が4%増加する。
- **ライアンドリーの仮面**（Liandry's Torment・6653・3000G）: 魔力60 体力300 苦悶 ダメージスキルが敵を燃やし、3秒間、最大体力の2%の魔法ダメージを毎秒与える。 重苦 敵チャンピオンと戦闘状態の間、与えるダメージが毎秒2%(最大6%)増加する。
- **ストームサージ**（Stormsurge・4646・2800G）: 魔力90 魔法防御貫通15 移動速度6% ストームレイダー チャンピオンに対して、2.5秒以内にその最大体力の25%にあたるダメージを与えると、対象に「スコール」を付与する。 スコール 2秒後、の魔法ダメージを与える。「スコール」が発動する前に対象が倒されると、周囲の敵にダメージを与える。
- **リッチ ベイン**（Lich Bane・3100・2900G）: 魔力100 移動速度6% スキルヘイスト10 追撃 スキル使用後、次の通常攻撃で追加魔法ダメージ 通常攻撃時効果を与える。
- **ソーサラー シューズ**（Sorcerer's Shoes・3020・1100G）: 魔法防御貫通12 移動速度45
- **アイオニア ブーツ**（Ionian Boots of Lucidity・3158・900G）: スキルヘイスト10 移動速度45 アイオニアン・インサイト 10のサモナースペルヘイストを獲得する。
- **スイフトネス ブーツ**（Boots of Swiftness・3009・1000G）: 移動速度55 俊足 スロウ効果が25%低下する。
- **ヘクステック オルタネーター**（Hextech Alternator・3145・1100G）: 魔力45 レヴド チャンピオンにダメージを与えると追加魔法ダメージを与える。
- **増魔の書**（Amplifying Tome・1052・400G）: 魔力20
- **ガーディアン オーブ**（Guardian's Orb・3112・950G）: 魔力50 体力150 治癒: 5秒ごとに、マナを10回復する。マナを獲得できない場合は、代わりに体力を15回復する。
- **ロスト チャプター**（Lost Chapter・3802・1200G）: 魔力40 マナ300 スキルヘイスト10 啓発 レベルアップすると最大マナの20%を3秒かけて回復する。
- **詰め替えポーション**（Refillable Potion・2031・150G）: 発動効果(チャージ2回) 体力を12秒間かけて100回復する。 ショップを訪れるとチャージが補充される。
- **ムダニ デカイ ロッド**（Needlessly Large Rod・1058・1200G）: 魔力65
- **ブラスティング ワンド**（Blasting Wand・1026・850G）: 魔力45
- **ヴォイド スタッフ**（Void Staff・3135・3000G）: 魔力95 魔法防御貫通40%

**材料（Data Dragon 16.23.1 の item.json の `from`。コアに出た完成品）**

- ルーデン エコー（2,750G） ＝ ロスト チャプター ＋ ヘクステック オルタネーター
- シャドウフレイム（3,200G） ＝ ヘクステック オルタネーター ＋ ムダニ デカイ ロッド
- ラバドン デスキャップ（3,500G） ＝ ムダニ デカイ ロッド ＋ ムダニ デカイ ロッド
- 黒炎のトーチ（2,800G） ＝ ロスト チャプター ＋ 運命の灰
- ライアンドリーの仮面（3,000G） ＝ 悲愴な仮面 ＋ 運命の灰
- ストームサージ（2,800G） ＝ ヘクステック オルタネーター ＋ エーテル ウィスプ
- リッチ ベイン（2,900G） ＝ シーン ＋ エーテル ウィスプ ＋ ブラスティング ワンド

### wiki: ビクター（エージェントの読み取り。`research\viktor_wiki.md` をそのまま入れた）
#### wiki: ビクターのスキル（情報欄の「Last changed」は V26.22）
- **パッシブ**（Glorious Evolution・DD: グロリアス・エヴォリューション）:
  - 仕組み: 敵を倒すと「ヘクス フラグメント」（Hex Fragments）が溜まります。100個ごとに、スキルを1つ強化（Augment）できます。
  - 強化するスキルは、自分で選びます（「he gains an Augment to apply to any of his abilities」）。
  - R の強化の条件: Q・W・E の3つを強化した後でないと、R は強化できません（「Arcane Storm can be augmented after all of Viktor's basic abilities have been augmented.」）。
  - R は自動では強化されません。4つ目の強化が要ります（V14.24 から）。
  - 溜まり方（SR の値）: ミニオン・モンスター 1。攻城ミニオン・スーパーミニオン・エピックモンスター 10。敵チャンプのテイクダウン 20。
  - 溜まり方（ARAM の違い。原文は下の表）: テイクダウン 8。大きいミニオン 5。さらに、5秒ごとに1つ自動で溜まります。
  - 自動の分だけで100個溜まるのは、500秒（8分20秒）です（計算）。
  - 照合: 100個と R の条件は、スキルの説明文と詳しい仕様の節の2か所で一致。SR の量（10・20）は、詳しい仕様の節とページの変更履歴（V14.24）の2か所で一致。ARAM の値は Map-Specific Differences の1か所だけ。
- **Q**（Siphon Power・DD: パワーブラスト）:
  - 欄の値: コスト 45/50/55/60/65 マナ。CD 9/8/7/6/5 秒。詠唱 0.25秒。射程 600（端から測る）。装置の速さ 2000。
  - CD の数え始め: 発動した時（HTML のツールチップ「Starts on-cast」）。
  - 撃ち方: 敵ユニット1体を指定します（Targeting input: Unit）。射程の外なら、歩いて近づいてから撃ちます。
  - ダメージ（装置）: 60/75/90/105/120（+AP の40%）の魔法ダメージ。
  - シールド: 30〜130（レベルで増える）（+AP の20%）、2秒。HTML のレベル別の表は、1レベル 30、18レベル 130。
  - Discharge（日本語名見つからず）: 4秒の間、次の通常攻撃が強くなります。
  - その通常攻撃は、弾が飛ばない攻撃（non-projectile）になります。ダメージは魔法ダメージに置き換わります（「modified magic damage」）。
  - 強くなった通常攻撃のダメージ: 20/45/70/95/120（+AD の100%）（+AP の50%）の魔法ダメージ。
  - この値は、上乗せではなく通常攻撃の全体のダメージです（ページの変更履歴 V25.15「the stated damage is the total damage dealt instead of an "additional" amount」）。
  - 合計（装置＋強くなった通常攻撃）: 80/120/160/200/240（+AD の100%）（+AP の90%）。装置と通常攻撃の値の足し算と一致します（計算）。
  - 強化（Turbocharge・日本語名見つからず）: 「After the device hits, Viktor gains 30% bonus movement speed for 2.5 seconds and the shield's strength is increased」。装置が当たった後に、移動速度 +30% を2.5秒。シールドも増えます（増え方は下の「食い違い」）。
  - ミニオンの敵意: 「Minion Aggro: Drawn」。
  - 防がれるもの: スペルシールドと受け流し（Parries）で防がれます。Projectile を止める効果で止まるのは、装置だけです（下の注記）。
  - 照合: CD は欄と、ページ下のスキルカードの2か所。ダメージは説明文と「Total Magic Damage」の2か所。シールドは説明文と、ページの変更履歴（V26.21）の2か所。Discharge の4秒は、説明文とページの変更履歴（V25.17）の2か所。射程 600 は欄の1か所だけ（DD も 600）。Turbocharge の +30%・2.5秒は、説明文の1か所だけ。
  - 食い違い（Turbocharge のシールド）: wiki の表示の切り替えで、値が2つあります。表示1は「by 60%.」、表示2は「to 64 – 224 (based on level) (+ 40% AP).」です。
    - 今の基本シールド（30〜130、AP の20%）の1.6倍は、48〜208（AP の32%）です（計算）。表示2とは合いません。
    - 表示2の 64〜224（AP の40%）は、V26.21 より前の基本シールド（40〜140、AP の25%）の1.6倍と同じです（計算）。HTML のレベル別の表も 64〜224 です。
    - V26.21 の弱体化の後に、表示2が直されていない可能性があります（推測）。
    - DD は「シールドが60%増加」で、表示1と同じです。
  - **強くなった通常攻撃のくわしい仕様**（詳しい仕様の節。原文）:
    - 「Discharge does not convert the bonus damage dealt by Spellblade to magic damage from physical.」（HTML では「(bug)」の印。ツールチップは「This is not intended.」）
    - 「Discharge disables the bonus damage from critical strikes.」（同じく「(bug)」の印）
    - 「Spell shield does not prevent Viktor from gaining Discharge.」
    - 「Only the initial projectile can be intercepted.」（風の壁などで止められるのは、装置だけ）
    - 「The empowered attack will trigger against turrets but not be consumed nor apply its effects against wards.」
    - 詠唱中に、対象が対象にできなくなる・死ぬ・離れすぎる・見えなくなると、Q は取り消されます。そのときは CD に入らず、コストも払いません。
    - スキルで強くなった通常攻撃を発動できるか: wiki に直接の記述なし。説明は「Viktor's next basic attack is empowered」（次の通常攻撃）だけです。arammayhem の「Abilities can't trigger Q's empowered auto.」を確かめる文も、反対する文も、読めた範囲にありません。
    - 古い変更履歴（作り直しの前の記録。今のページの説明ではない）: V9.6「Empowered attack portion now activates on-ability-hit procs.」。V5.22「The empowered basic attack buff will be consumed and the attack will do no damage and apply no effects if the attack misses.」。V14.12「Discharge attack is now consumed against turrets, dealing 100% damage.」
- **W**（Gravity Field・DD: グラビティフィールド）:
  - 欄の値: コスト 65 マナ。CD 17/16/15/14/13 秒。詠唱 0.25秒。射程 800。半径 340。
  - 場の時間: 4.5秒。置いてから0.75秒後に動き始めます。
  - スロウ: 33/36/39/42/45%。効果は1秒で、中にいる間は0.25秒ごとに更新されます。
  - スタンの条件: 中にいる敵に、0.25秒ごとに「Heavy Gravity」（日本語名見つからず）が1つ付きます（最大5）。
  - 5つ目で全部を消費して、ノックダウンとスタン1.5秒を与えます。
  - スタンは、1回の W で敵1人につき1回だけです（「The knockdown and stun can be triggered only once per cast per enemy.」）。
  - 消費の後もスタックは付きますが、行動妨害が出るのは最初の消費だけです。
  - スタンまでの時間: 0.25秒×5 なので、場の中に約1〜1.25秒いるとスタンします（推測。最初の1つが付く時はページに無い）。
  - ノックダウン: ダッシュ中・打ち上げ中の敵は、その動きを止められて地面に落ちます（ページの Knockdown の説明）。
  - スタン: Cleanse で消え、行動妨害無効で防がれます（ページの Stun の説明）。
  - 強化（Magnetize・日本語名見つからず）: ほかのスキル（R の継続ダメージを除く）が当たった敵に、スロウ 20% を1秒。
  - 詳しい仕様: スロウとスタックは1つのデバフ（1秒）です。ビクターが死んでも、場は残ります。場の見た目は、霧の中でも両チームに見えます。スペルシールドで防がれます。
  - 「(bug)」の印（HTML）: 対象にできない状態で場に入った敵は、1回の W で最大3回スタンすることがあります。
  - 照合: CD は欄とスキルカードの2か所。スロウ・4.5秒・半径 340・0.25秒ごと・最大5は、説明文とページの変更履歴（V14.24）の2か所。スタン1.5秒と遅れ0.75秒は、説明文の1か所だけ。射程 800 は欄の1か所だけ（DD も 800。Patch history のページの V8.14 も 800）。Magnetize の20%・1秒は、説明文と Patch history のページ（V9.20）の2か所。
- **E**（Hextech Ray・DD: ヘクステック レイ）:
  - 欄の値: コスト 60/70/80/90/100 マナ。CD 12/11/10/9/8 秒。詠唱なし。
  - 射程（欄の値）: TARGET RANGE 550。RANGE 500（HTML のツールチップ「Missile range (both)」。レーザーと余震の線の長さ）。EFFECT RADIUS 500。WIDTH 90（ツールチップ「Missile width (both)」）。
  - 速さ: 1050（ツールチップ「Laser missile speed」）・1500（ツールチップ「Aftershock missile speed」）。
  - 撃ち方: 始点と向きを決めます（Targeting input: Vector）。
  - ダメージ: 70/110/150/190/230（+AP の50%）の魔法ダメージ。線上の敵に当たります。
  - 視界: 当たった場所の視界を、少しの間取ります。
  - 強化（Aftershock・日本語名見つからず）: 1秒後に、ビームの通った跡が爆発します。20/50/80/110/140（+AP の80%）の魔法ダメージ。
  - 合計（両方当たったとき）: 90/160/230/300/370（+AP の130%）。足し算と一致します（計算）。
  - 詳しい仕様: レーザーが飛ぶ間も、ビクターは自由に動けます。範囲は撃った時に決まります。
  - Projectile を止める効果（風の壁など）で止められても、最初のレーザーは消えません。止められるのは、レーザーが地面に当たる部分だけです。壁の向こうへ撃つと、止められません。
  - 強化した E は、レーザーが止められても、範囲全体が爆発します。
  - 撃っている途中でビクターが死ぬと、その時の位置までしかダメージが入りません。スペルシールドで防がれます。
  - 照合: CD は欄とスキルカードの2か所。ダメージは説明文と「Total Magic Damage」の2か所。余震の値は、説明文と Patch history のページ（V10.23 の11月12日の修正）の2か所。余震の1秒は、説明文と Patch history のページ（V6.9）の2か所。射程 550 は欄の1か所だけ（DD は 525）。
- **R**（Arcane Storm・DD: アーケインストーム）:
  - 欄の値: コスト 100 マナ。CD 120/100/80 秒。詠唱 0.25秒。射程 700。嵐の半径 325。
  - CD の数え始め: 効果が終わってから（HTML のツールチップ「Starts post-effect」）。
  - 最初の一撃: 100/175/250（+AP の60%）の魔法ダメージ。範囲内の敵のチャネリングを中断します。
  - 嵐: 6.5秒残ります。1秒ごとに、中の敵に 65/105/145（+AP の35%）の魔法ダメージ。
  - 当たる回数: 最初の一撃を含めて7回です（「The base duration allows for 7 strikes (including the initial one).」）。
  - 合計: 490/805/1120（+AP の270%）。最初の一撃と6回の足し算と一致します（計算）。
  - 動き: 最初の一撃がチャンプに当たると、当たった中で一番近いチャンプを自動で追います。
  - 再発動: 嵐が残っている間は、いつでもできます。場所・敵チャンプ・ビクター自身を指定できます。
  - 速さ: 200〜300。ビクターに近いほど速く動きます。HTML のツールチップの表では、ビクターから 900 離れると 200、300 まで近いと 300 です。
  - 視界: 嵐の範囲とその周り（700。強化で嵐の半径が 700 を超えたら、その半径）。
  - 強化（Perfect Storm・日本語名見つからず）: 速さ +25%（250〜375）。
  - 嵐のダメージを受けた敵チャンプがテイクダウンされるたびに、大きさ +40%、時間 +3秒です。
  - 大きくなるのは6回までです（半径 325〜1105。ツールチップの表で1回ごとに +130）。時間の延長は原文のまま「the duration can be extended only up to the original duration」です。
  - 詳しい仕様: 再発動は、スキルを使えなくする行動妨害の中でも使えます（「cast-inhibiting crowd control」）。嵐との距離に関係なく、操作できます。
  - ビクターが死んでも、嵐は残ります。まだ誰も追っていなければ、その時近くにいる敵チャンプを追います。死ぬ前の命令は続きます。
  - 自動で追う相手を決めるのは1回だけです。その相手が無効になっても、次の相手には移りません。
  - スペルシールドは、最初の一撃だけを防ぎます。地形に邪魔されません。
  - 見えていない敵も追うので、その敵の位置が分かります。追われているチャンプの頭の上に、印が出ます。
  - 強化した R の最初の一撃で敵チャンプを倒すと、大きくなった状態で出ます（倒した人数に応じて）。
  - 照合: CD は欄・スキルカード・Patch history のページ（V8.3）の3か所。最初の一撃は、説明文・合計・ページの変更履歴（V26.22 で AP の60%）の3か所。1秒ごとの値は、説明文・合計・Patch history のページ（V9.20 の 65/105/145、V25.S1.2 の AP の35%）。6.5秒は、説明文・注記（7回）・Patch history のページ（V6.9）。半径 325 は、欄と Patch history のページ（V4.17）の2か所。射程 700 は欄の1か所だけ（DD も 700）。Perfect Storm は、説明文・欄（半径 325〜1105、速さ 250〜375）・ページの変更履歴（V14.24）の3か所。
- **基本ステータス**:
  - 体力 600（+105）。マナ 405（+45）。体力回復 8（+0.65）。マナ回復 8（+0.8）。
  - 物理防御 23（+4.4）。魔法防御 30（+1.3）。攻撃力 53（+3）。
  - 移動速度 330。通常攻撃の射程 525。
  - 攻撃速度 0.658（成長 +2.11%）。攻撃の溜め 18%。通常攻撃の弾の速さ 2300。
  - 情報欄: 分類はバトルメイジ（旧分類はメイジ）。リソースはマナ。遠隔。適応タイプは魔法。タグは「Sustained Damage」「AoE」「Magic」。
  - 照合: 体力の成長 105 はページの変更履歴（V26.22）と一致。移動速度 330 は（V26.21）と一致。物理防御の成長 4.4 は（V14.24 の12月18日の修正）と一致。
- **値段**: 2400 BE / 880 RP（HTML の分類名「2400 BE champion」「880 RP champion」で確認）
- **変更履歴**:
  - V26.22（原文）: 「Health growth increased to 105 from 100.」／R「Initial AP ratio increased to 60% AP from 50% AP.」
  - V26.21（原文）: 「Base movement speed reduced to 330 from 335.」／Q「Base shield reduced to 30 – 130 (based on level) from 40 – 140 (based on level).」「Shield AP ratio reduced to 20% AP from 25% AP.」「Shield duration reduced to 2 seconds from 2.5.」
  - V26.19・V26.20・V26.23: 読めた範囲に変更なし（Patch history のページは 2026-11-03 21:32 の版）。
  - それより前の大きな変更（3件）:
    - V14.24（Visual & Gameplay Update）: ヘクス フラグメントの量を変更しました（大きいミニオン・エピックモンスター 5 → 10、テイクダウン 25 → 20）。R は自動で強化されなくなり、4つ目の強化が要るようになりました。
    - V14.24 の続き: W を作り直しました（半径 310 → 340、時間 3.75 → 4.5秒、スロウの効果 0.25 → 1秒、スタック 0.5秒ごと → 0.25秒ごと、最大 3 → 5、5つ目で消費）。R の強化に、テイクダウンで大きくなる効果が付きました。
    - V10.23: パッシブが、ゴールドで強化する Hex Core（専用アイテム）から、ヘクス フラグメントで強化する仕組みに変わりました。
    - V25.S1.2: 「Discharge AP ratio reduced to 50% AP from 60% AP.」／R「AP ratio per second reduced to 35% AP from 45% AP.」

#### wiki: モード別の違い（Map-Specific Differences）
| スキル | 違い（原文） |
|---|---|
| パッシブ | ARAM differences: 「Stacks per takedown changed to 8.」「Stacks per large minion reduced to 5.」「New Effect: Passively generates 1 stack every 5 seconds.」 / Swiftplay differences: 記載なし / Arena: 使わない（省略） |
| Q | ARAM differences: 記載なし / Swiftplay differences: 記載なし / Arena: 使わない（省略） |
| W | ARAM differences: 記載なし / Swiftplay differences: 記載なし（W には Map-Specific Differences のタブ自体が無い） |
| E | ARAM differences: 記載なし / Swiftplay differences: 記載なし / Arena: 使わない（省略） |
| R | ARAM differences: 記載なし / Swiftplay differences: 「Base damage per hit changed to 60 / 100 / 140.」「AP ratio per hit changed to 40% AP.」 / Arena: 使わない（省略） |

- タブの確認: HTML の Map-Specific Differences のタブは4つです（P・Q・E・R）。見出しのアイコン名で、ARAM（P だけ）・Swiftplay（R だけ）・Arena（P・Q・E・R）を確かめました。
- 情報欄の Special statistics（モード別の値。タブ7つを読めた）: ARAM タブは「Damage Dealt +0%」「Damage Received +0%」です。
- Swiftplay タブは「HP 600 (+ 97)」「600 – 2249」です（基本の体力の成長は 105）。
- Arena・Nexus Blitz・One For All・Ultra Rapid Fire・Ultimate Spellbook のタブは、使わない（省略）。
- メイヘムの調整（`SP\digest\mayhem_overrides.md`）: ビクターはメイヘムの表に無く、ARAM の調整のままです。Module の aram は、与えるダメージ ±0%・受けるダメージ ±0% です。情報欄の ARAM タブと一致します。
- **ARAM: Mayhem** の記載: 読めた範囲に無し（チャンプのページ・Patch history・Strategy の、テキストと HTML のどちらにも「Mayhem」の語が無い）。
- **読めた範囲**:
  - `wikitext\Viktor.txt`: 1〜1696行（全部）。
  - `wikitext\Viktor_Patch_history.txt`: 1〜1113行（全部）。
  - `wikitext\Viktor_Strategy.txt`: 1〜212行（全部）。
  - `dl\wiki\Viktor.html`（Grep で確認）: モードのタブ名、Special statistics、Map-Specific Differences、「(bug)」の印3つ、ツールチップ（CD の数え始め、E の速さと線の長さ、Q のシールドのレベル別、嵐の速さ・大きさの表）、値段の分類名、最終編集日（2026-10-25 14:41、oldid 4090316）。
  - `dl\wiki\Viktor_Patch_history.html`: 最終編集日（2026-11-03 21:32、oldid 4092090）。
  - `dl\wiki\Viktor_Strategy.html`: 最終編集日（2025-02-13 06:33、oldid 3861897）と、廃止のバナー。

#### wiki: Strategy（最終編集 2025-02-13 06:33。アーカイブ）
- 廃止のバナー（原文）: 「the League of Legends Wiki has decided to retire strategy pages」「This page continues to exist for archive purposes.」
- 中身の時期: Gameplay の節は、2014年の更新（V4.17）の告知の文です。
- 多くの文が、今は無い仕組みを前提にしています。Hex Core（V10.23 で廃止）、W の強化の引き寄せ（Implosion。V9.20 で廃止）、R の自動の強化（V14.24 で廃止）です。
- Champion Spotlight と Recommended Items は、テキストにも HTML にも中身がありません。Mastery Usage は見出しだけです。
- 要約（合う文だけ。数値は使わない。集団戦と遠くからの削りを先に。SR のレーンの文は入れない）:
  - R は、敵が固まるほど強いです（L54）。
  - 敵が戦いに深く入った後か、W に捕まった後に R を使います。嵐の中に敵がとどまるほど、継続ダメージが大きくなります（L144・L54）。
  - R だけでも、範囲ダメージで敵の位置取りと追撃を止められます（L54）。
  - 嵐は、ビクターから離れるほど遅くなります（L40）。近くで使うと、嵐が速く動き、敵を追い続けられます（L91・L178）。
  - R の最初の一撃は、敵のチャネリングを中断します。チャネリングする大技に合わせて使えます（L146）。
  - E は、遠くから削る道具です。マナが重いので、撃ちどころを選びます（L132）。
  - E は線上の敵すべてに当たり、ミニオンの後ろの敵にも届きます（L134）。集団戦では、敵の後衛の列をまとめて焼けます（L54）。
  - E は、始点と向きを決めるスキルで、練習が要ります。始点にカーソルを置き、撃ちたい向きへはじく方法があります（L140）。
  - E は通り道の視界を取ります。茂みの確認にも使えます（L138）。
  - W は、そのままでもビクターと味方のコンボの起点になります（L104）。W を先に置くと、E を当てやすくなります（L128）。
  - 近接の敵に追われたら、逃げ道に W を置きます。敵は回り道をするか、中を通って遅くなります（L126）。
  - Q は、ダメージを与えながら自分にシールドを張ります。その後の次の通常攻撃が強くなります（L22）。通常攻撃をすぐ撃てる状態で、Q を使います（L114）。
  - Q の相手と、強くなった通常攻撃の相手は別でかまいません。ミニオンに Q を撃って、準備できます（L116）。
  - シールドの量は、与えたダメージと関係ありません。ミニオンに撃っても同じです（L120）。
  - Q の強化（Turbocharge）の加速で、動き回りやすくなります。強くなった通常攻撃も、当てやすくなります（L102）。
  - スキルの強化は、状況に合わせて、よいタイミングで選びます（L46・L87）。
  - 相手は、E を横に動いてよけ、W からすぐ出てスタンを避けようとします（L194・L196）。行動妨害を消せる敵には、W のスタンが効きにくいです（L198）。
  - ビクターは打たれ弱く、逃げる手段が少なく、足が遅いです（L192）。
  - 味方を守る使い方を書いた文は、読めた範囲にありません。
- **Strategy の文の照合**:
  - 数え方: `wikitext\Viktor_Strategy.txt` の12〜202行の本文を、文に分けて数えました。見出し・中身の無い節（Champion Spotlight・Recommended Items・Mastery Usage）・廃止のバナー・冒頭の引用は数えません。全124文です。
  - 文の示し方: 行番号（L）と、文の最初の英語の数語です。
  - 判定の決まり: 今のチャンプのページ（とその変更履歴）が文を支えるか、文と食い違うかだけで分けました。どちらでもなければ「確かめられない」です。ゲームの知識（ほかのチャンプのスキル、アイテムの効果）では判定していません。
  - アイテムの文: 今は無い仕組み（Hex Core など）が前提の文は「合わない」です。それ以外の「合う」は、DD 16.23.1 にそのアイテムがある、という意味だけです。効果の説明は確かめていません。勧めとしては使いません。
  - **合う（70）**:
    - Gameplay: L22「Viktor creates a shield around him…」（Q のダメージとシールド）。L22「Additionally, Viktor deals bonus magic damage…」（Q の後の次の通常攻撃）。L28「Viktor creates a gravitational field…」（W のスロウ）。L34「Viktor fires a beam of energy…」（E は線上の敵に当たる）。L36「Augment- Aftershock – The beam of energy explodes…」（強化した E は1秒後に爆発）。
    - Gameplay の続き: L40「Viktor creates an electrical storm…」（R はチャネリングを中断し、継続ダメージ）。L40「Viktor can move the storm at will…」（再発動で動かせる。ビクターから離れると遅い）。L42「Augment- Velocity – Chaos Storm moves slightly faster…」（今の名前は Perfect Storm で、速さ +25%。ほかの効果もある）。L46「Viktor's augments offer him unique ways…」（強化するスキルを選べる）。L46「If the enemy team's built for skirmishing…」（Q の強化で加速（装置が当たった後）、E の強化で跡が爆発）。
    - Laning（SR の話。要約には入れない）: L50「Viktor's a sustained damage mage…」（情報欄のタグ Sustained Damage、ロール Middle）。L50「He trades effectively with Siphon Power…」（Q のシールド）。L50「Crucially, Viktor wins hardest…」（Q の後の強くなった通常攻撃）。L50「With clever positioning…」（E）。L50「If this attracts the enemy jungler's attention…」（W を逃げ道に置く）。
    - Teamfights: L54「Chaos Storm thrives once teams start grouping…」（R は範囲）。L54「Though unleashing it after an augmented Gravity Field…」（W の後の R。今の W の強化は引き寄せではなくスロウ（Magnetize））。L54「Death Ray gains huge power in clustered teamfights…」（E は線上の全員に当たる）。
    - Tips: L87「Make sure you choose the right augment…」（強化は選べる）。L91「Be careful about how close you let Viktor get…」（次の文と同じ理由）。L91「Viktor's control of the battlefield increases…」（嵐はビクターに近いほど速い）。
    - Tricks（Q）: L100「Arguably more important are the Augments…」（強化はスキルごと）。L102「The burst of movement speed after each cast…」（加速は装置が当たった後）。L102「It allows him to kite…」（加速 +30%・2.5秒）。L102「It also makes Discharge-enhanced attacks…」（Discharge は4秒）。
    - Tricks（W・E）: L104「In its base form Gravity Field already…」（スロウとスタン）。L106「The extra explosions in Death Ray…」（余震は別のダメージ）。
    - Tricks（Q の続き）: L114「When aiming to deal damage with Discharge…」（次の通常攻撃、4秒以内）。L116「Keep in mind that the initial target…」（説明は「次の通常攻撃」で、相手の条件は無い）。L116「Viktor can prime the Discharge buff…」（Q は敵ユニットに撃てる）。L118「Siphon Power can be used to last-hit minions…」（Q の CD とコストは、ビクターのスキルで一番小さい）。L118「Do note the low initial damage…」（装置だけのダメージは、強くなった通常攻撃を含む合計より小さい）。L120「Furthermore, the shield's strength not based on the damage…」（シールドはレベルと AP で決まる）。
    - Tricks（W・E の続き）: L126「…Gravity Field old.png can be very powerful for escaping…」（W のスロウとスタン）。L126「By placing Gravity Field in your path…」（中にいる間スロウ）。L128「By using Gravity Field first…」（スロウ・スタンで E を当てやすい）。L132「Death Ray is a useful long-range poke…」（撃つ位置 550 と線 500。コスト 60〜100 は、ランク2から基本スキルで一番重い）。L134「Viktor holds an advantage over most casters…」（E は線上の敵すべてに当たる。風の壁などでは止まる、の注記あり）。L134「Use it to punish a brazen opponent…」（同じ理由）。
    - Tricks（E・R）: L138「Death Ray provides sight along its path.」（当たった場所の視界）。L138「Use it to safely check the brush…」（同じ理由）。L140「Smart-casting Death Ray is very different…」（撃ち方は Vector）。L140「One method is to place your mouse…」（同じ理由）。L144「Try to wait for people to fully commit…」（嵐は6.5秒・1秒ごと。W のスタン1.5秒）。L146「Don't forget Chaos Storm has an interrupt on cast.」（最初の一撃でチャネリングを中断）。L146「Viktor can easily interrupt deadly channeled abilities…」（同じ理由。例のカタリナの R がチャネリングかは、このページでは確かめていない）。
    - Item Usage（アイテムの有無だけ）: L156「Void Staff and Sorcerer's Shoes…」（ヴォイド スタッフ・ソーサラー シューズ）。L160「Lich Bane has fantastic synergy…」（リッチ ベイン。Q の Discharge は次の通常攻撃）。L160「The combination of Spellblade and Discharge…」（同じ。Q の CD 9〜5秒。注記: Discharge は Spellblade の物理ダメージを魔法に変えない（bug））。L164「Liandry's Torment is perhaps Viktor's core…」（ライアンドリーの仮面）。L164「With cheap components…」（同じ）。
    - Item Usage の続き: L166「Seraph's Embrace's active also boosts…」（セラフ エンブレイス。DD では買えるアイテムではない）。L172「Viktor's need to fight up close…」（バンシー ヴェール）。L172「It may also be necessary to get Banshee's Veil…」（同じ）。L174「A Rod of Ages is a great pick-up…」（ロッド オブ エイジス・カタリストプロテクター）。L176「If against LeBlanc or Veigar…」（バンシー ヴェール）。L176「It will give him some AP and magic resist…」（同じ）。L178「Rylai's Crystal Scepter grants…」（リーライ クリスタル セプター）。L178「More importantly, its slow effects…」（同じ）。
    - Item Usage の最後（スキルの文）: L178「If you are close-up to the foe, Chaos Storm's increased movement speed…」（嵐はビクターに近いほど速く、当てた一番近いチャンプを追う）。
    - Countering: L182「Invest in a magic resistance item…」（ダメージはすべて魔法）。L184「It is wise to know the Hex Core's Augments…」（今も強化するスキルを選ぶ。元は Hex Core ではなく、ヘクス フラグメント）。L186「Remember that augmented Siphon Power…」（Turbocharge の加速）。L188「Keep in mind that Death Ray has a deceptive long range…」（RANGE 500）。L192「Viktor is a vulnerable champion early-game…」（情報欄の Toughness 1・Mobility 1、移動速度 330）。
    - Countering の続き: L194「Death Ray travels in a straight line…」（Vector 指定の直線）。L196「Quickly move away from the AoE of Gravity Field…」（5つ目のスタックでスタン）。L198「Champions who can remove disables…」（ページの Stun の説明: Cleanse で消え、行動妨害無効で防がれる。例のオラフ・ガングプランクは確かめていない。「only defense mechanism」は言い過ぎで、Q のシールドもある）。L200「Chaos Storm will damage you continuously…」（嵐の中は1秒ごと）。L202「Exploit his low mobility…」（Mobility 1。スキルにダッシュ・ブリンクが無い）。
  - **合わない＝使わない文（33）**:
    - L12「We've given him a fresh coat of paint…」: Hex Core は V10.23 で無くなりました。
    - L18「Viktor begins the game with a Hex Core…」: 同じ理由です。今はヘクス フラグメント100個ごとに強化します。
    - L24「Augment- Turbocharge – … movement speed boost on cast.」: 今は「After the device hits」（装置が当たった後）です。
    - L28「The field triggers after a few seconds, stunning all caught enemies.」: 今は、0.25秒ごとのスタックの5つ目でスタンします。1回の W で1人1回です。
    - L30「Augment- Implosion – The gravitational field sucks…」: V9.20 で Magnetize に変わり、引き寄せはありません。
    - L36「Enemies caught by both rounds take reduced damage…」: V6.9 で軽減は削除されました。余震には別のダメージの値があります。
    - L46「On the other hand, if his team has the makings of a wombo combo comp…」: 引き寄せは V9.20 で削除されました。
    - L46「Most importantly, these augments can be used together once Viktor has spent the required gold…」: ゴールドで買う Hex Core は V10.23 で廃止です。今のパッシブに、AP・マナが増える記述はありません。
    - L46「Finally, once Viktor augments all three…」: V14.24 から、R には4つ目の強化が要ります。
    - L85「Never use your Death Ray unless…」: 今のスキルに、そうする理由になる仕組みがありません。E は最初から使えるダメージのスキルです。
    - L100「Even by their stat bonuses alone, the Hex Core…」: Hex Core はありません。
    - L100「They grant Viktor substantial ability power and mana.」: 同じ理由です。
    - L104「Augment- Implosion is of mediocre use.」: Implosion はありません（V9.20 で Magnetize）。
    - L104「In select cases, the repositioning effect…」: 引き寄せはありません。
    - L104「But on the negative side, you and your allies…」: 引き寄せ（Implosion）についての注意です。今はありません。
    - L108「Augment- Velocity is not an actual choice of Augments…」: V14.24 から、R には4つ目の強化が要ります。
    - L108「Its actual value is negligible…」: V14.24 で、テイクダウンで大きくなり、時間も延びる効果が付きました。
    - L110「As a suggestion: Augment- Aftershock should be strongly considered…」: Hex Core を買うことが前提です。
    - L110「The second Hex Core upgrade and Augment- Turbocharge…」: 同じ理由です。
    - L110「The third and final upgrade…」: 同じ理由です（Implosion と自動の Velocity も、今はありません）。
    - L112「If, however, you find yourself at base with 1000…」: 同じ理由です。
    - L122「This instant effect also applies to Augment- Turbocharge.」: 今は「After the device hits」です。
    - L152「It can be difficult to decide what items Viktor requires…」: Hex Core はありません（アイテムの枠を取りません）。
    - L152「That being said, items that provide mana…」: Hex Core のマナが前提です。
    - L158「A Rabadon's Deathcap…」: Hex Core の AP が前提です（ラバドン デスキャップ自体は DD にある）。
    - L162「Athene's Unholy Grail is a well-rounded option…」: DD 16.23.1 に無いアイテムです。
    - L166「If you don't mind the relatively slow early-game stacking of Tear of the Goddess…」: Perfect Hex Core が前提です（女神の涙・アークエンジェル スタッフ自体は DD にある）。
    - L168「If you're planning to go support Viktor, Spellthief's Edge…」: スペルシーフ エッジは、DD 16.23.1 でどのマップでも買えません。
    - L168「Frost Queen's Claim and its slowing active…」: DD 16.23.1 に無いアイテムです。
    - L170「As Viktor is primarily a burst mage…」: 今の分類はバトルメイジで、タグは Sustained Damage です。R のダメージは6.5秒かけて入ります。
    - L184「Viktor gains a Hex Core at the start of the game…」: Hex Core はありません。
    - L190「Death Ray deals 40% more damage once augmented…」: V6.9 で仕組みが変わりました。今の余震は、別の値（20/50/80/110/140（+AP の80%））です。
    - L202「Viktor only has his Gravity Field to escape pursuers…」: Q を強化すると、装置が当たった後に移動速度 +30%（2.5秒）があります。
  - **確かめられない（21）**:
    - L12「Proving it's not just League's exoskeletal beings…」: 2014年の更新の告知で、性能の主張がありません。
    - L50「However, the ability's raw power often pushes the lane…」: SR のレーンの押し引きの話です。ページにありません。
    - L93「Be aware of how many augments Viktor has upgraded…」: チャンプのページにありません（DD の enemytips には同じ内容がある）。
    - L100「However, these have varying levels of importance…」: 主観です。
    - L102「Augment- Turbocharge is very helpful…」: 主観です。
    - L106「Augment- Aftershock is absolutely vital…」: 主観です。
    - L106「It also allows Death Ray to perform wave-clear duty…」: ミニオンの体力との比べは、ページにありません。
    - L120「Remember that the shield from Siphon Power is instantly gained…」: 今のページに、シールドが詠唱時か命中時かの記述がありません。
    - L124「Keep in mind that offensive use of Gravity Field…」: 安全に使えるかは相手の射程しだいで、ページでは決められません（W の射程 800 は、ビクターのスキルで一番長い）。
    - L124「Try to use it for zone denial…」: 主観です（前の文が前提）。
    - L130「Keep in mind when the enemy notices the Gravity Field…」: 相手の動き方の話です（W の見た目が霧の中でも見えることは、ページにある）。
    - L130「Place your Death Ray appropriately.」: 中身が一般的です。
    - L136「Death Ray can be used to quickly clear waves…」: SR の話です。ウェーブを消せるかは、ページにありません。
    - L136「This becomes especially simple once Augment- Aftershock…」: 前の文と同じ理由です。
    - L142「Viktor's lane presence increases significantly…」: SR のレーンの話で、主観です。
    - L152「He can also use the Crest of Insight…」: SR のジャングルのバフの話です。ページにありません。
    - L154「Due to Viktor's relatively short spell casting range…」: 「射程が短い」と比べる基準が、ページにありません。
    - L170「Gravity Field and Chaos Storm will also remain active while he is in Stasis.」: ページには「ビクターが死んでも残る」とだけあります。ゾーニャの停止中のことは書いていません。
    - L192「Harass him if you are particularly good at doing it…」: SR のレーンの話です。
    - L192「Most importantly, due to his vulnerability…」: SR のガンクの話です。
    - L200「By moving away from it, you can negate Chaos Storm's damage.」: 嵐は当てた一番近いチャンプを自動で追います（速さ 200〜300、強化で 250〜375）。離れて避けられるかは相手の移動速度しだいで、ページでは決められません。
  - **数**: 合う 70・合わない 33・確かめられない 21（計 124）。

#### wiki: DD との違い
- E の射程: DD は「射程 525」です。wiki は TARGET RANGE 550（線の長さ RANGE 500、幅 90）です。シートは wiki の値を使います。
- Q の強化の加速の条件: DD は「このスキルを発動後、移動速度が増加する」です。wiki は「After the device hits」（装置が当たった後）です。
- Q の強化のシールド: DD は「シールドが60%増加」で、wiki の表示1「by 60%.」と同じです。wiki の表示2「to 64 – 224 (based on level) (+ 40% AP).」は、DD とも今の基本シールドとも合いません（上の Q の「食い違い」）。
- W の説明: DD の「装置から抜け出せなかった敵にスタン効果を付与する」は、wiki の「5つ目のスタックでスタン」と食い違いません（DD は簡単な書き方）。
- 同じだった値: CD は4つとも同じです（Q 9/8/7/6/5、W 17/16/15/14/13、E 12/11/10/9/8、R 120/100/80）。コストも4つとも同じです。射程は Q 600・W 800・R 700 が同じです。
- DD の enemytips「杖の玉の色(紫、黄、青、赤)」は、wiki のチャンプのページにありません（Strategy の L93 には同じ内容がある）。

#### 取得できなかった項目（wiki・ビクター）
- Q の基本シールドが付く時（詠唱した時か、装置が当たった時か）: 見つからず（説明は「He also grants himself a shield」だけ）。
- Q の強くなった通常攻撃を、スキルで発動できるか: wiki に直接の記述なし（arammayhem の「Abilities can't trigger Q's empowered auto.」は確かめられない）。
- W の最初のスタックが付く時（場に入った瞬間か、0.25秒後か）: 見つからず。スタンまでの正確な秒数も見つからず。
- R の強化（Perfect Storm）の時間の上限「the duration can be extended only up to the original duration」の意味（延長の合計の上限か、残り時間の上限か）: 見つからず。
- ARAM での小さいミニオン・モンスターの溜まり方: ARAM の違いに記載なし。
- Q・W・E・R の ARAM の違い: 記載なし（W は Map-Specific Differences のタブ自体が無い）。
- 「Mayhem」の語: 3ページとも、読めた範囲に無し。
- Strategy の Champion Spotlight（動画）と Recommended Items（表の中身）: テキストにも HTML にも中身が無く、見つからず。Mastery Usage は見出しだけ。

### あなたの試合: ビクター（`user_w35.py`）

- 入力
  - processed（12/2 12:08 の build_dataset。468試合）: SR は 12/02 11:57 開始の試合まで、メイヘムは 12/02 00:47 開始の試合まで。
  - processed に無い LCU の試合: なし（12/2 の fetch_lcu は、LoL クライアントが起動していなかったので回していない）
  - あなたのメイヘム（リメイクを除く）: 124試合。
- 勝率は Wilson の95%区間。10試合未満は（参考）。リメイク・Bot・練習・チュートリアルは勝率から除く。
- LCU の試合は、味方への回復・シールドと死亡時間が0、ポジションと challenges の列が空（CLAUDE.md）。ダメージ比率・被ダメ＋軽減の比率・KP は計算した値（dmg_share・tank_share・kp_calc）。
- **ほかのプレイヤーの節は、集計だけ**です（シートにも集計だけを書く。試合ごとの日時・相手の名前は書かない）。

#### ビクターを使った試合（全キュー。リメイク等も表に残す）
- 0試合（全キュー）

#### メイヘムの同じ試合の同クラスとの比べ（あなたの試合）
- メイヘムで使った試合なし

#### メイヘムで、あなた以外のビクター（あなたを除く両チーム。リメイクを除いた試合。集計だけ）
- （公開するメタメモでは、相手・味方にいたときのあなたのチームの勝敗と、3人未満の体の内訳・範囲・ビルド・オーグメントは載せていない。シートの担当メモ 6章と同じ決まり。数え方は第34波と同じ）
- **人数と平均**: 11人。ダメージ比率の平均 **22.7%**、被ダメ＋軽減の比率の平均 12.3%（第34波と同じ定義）。
- 内訳: 味方 3人・相手 8人。
- ダメージ比率の範囲: 15.2%〜34.7%（中央値 22.5%）。
- そのビクターたちの K/D/A の平均: 7.1 / 7.0 / 24.0、デス/10分の平均 4.62。
- 最終ビルドに入っていた人数（11人中。多い順の上位12。消耗品・靴も数えた）: シャドウフレイム 8人、黒炎のトーチ 7人、ソーサラー シューズ 7人、ライアンドリーの仮面 6人、ラバドン デスキャップ 4人、ムダニ デカイ ロッド 3人、詰め替えポーション 3人、ルーデン エコー 3人、ブラスティング ワンド 2人、ヴォイド スタッフ 2人、アイオニア ブーツ 2人、ストームサージ 2人
- うち、心の鋼 0人・ワーモグ アーマー 0人。
- オーグメントを選んでいた人数（11人中。多い順の上位12。勝率は出さない）: エウレカ 4人、ツインファイア 3人、腕利きスナイパー 2人、偉大なる悪 2人、マジックミサイル 2人、敵まっしぐら 2人、スラッシュ 2人、（GoH_PentakillAug_Generic） 2人、ストームサージ アップグレード 2人、パンとチーズ 2人、力の追求 1人、殺戮の時 1人

#### ビクターに倒されたデス（deaths の killer がビクター）
- 全キュー 10回、うちメイヘム 8回（processed の deaths.csv と、タイムラインのある LCU の試合）。キュー別: メイヘム 8回、スイフト 2回

#### 所持
- 未所持（`champions_minimal` の ownership.owned = False。12/02 12:05 の取得）。この週の無料ローテにも入っていない（freeToPlay = False）

### 選択画面の扱いと第34波の点（共通の担当メモ `brief\ctx\_common_w35.md` の行）
- 選択画面の決まり（[遠隔シート](../common/cheatsheet_ranged_26.23.md) 3-1）・買う判断・ビルドの決まりは、引用だけで、変えていません。

| 体 | 届け方（遠隔シート） | arammayhem（データ日 11/29） | 遠隔シート 3-1（11/23） | 攻略シート 6章（11/18） | デッキと値段 | 第34波の点 | ほかのプレイヤー（あなたの試合） |
|---|---|---|---|---|---|---|---|
| ビクター（`viktor`） | 遠隔・スキル型 | #43 A・51.73%・ピック率 5.82%（Rank Δ ▲1） | 3-1 に無い | 6章に無い（11/18 は未所持） | 無料ローテ（11/21 に見た週。12/2 12:05 の取得では今週の無料ローテに入っていない）。未所持（2400 BE / 880 RP） | TF・アーリ型の6つ（B）: **3/6**（満たさない: M1 射程（ダメージの技は Q 600・E 525（W はダメージなし））、M3 遠くから当てるスキル（900 以上のダメージの技なし）、M4 操作が簡単（DD 9））／ケイトリン・アッシュの6つ（A）: 1/6（満たさない: T1・T3・T4・T5・T6） | **人数と平均**: 11人。ダメージ比率の平均 **22.7%**、被ダメ＋軽減の比率の平均 12.3%（第34波と同じ定義）。 |

- **ビクター**: 今は **A #43**。3-1 に無い。第34波で、3-1 に無い体に同じ決まり（難易度 8 以上など）を当て、**難易度 9（DD）で「好みに合わない」**として外した。Tier だけなら「取ってよい」（A）。**決まりは変えない**。デッキには、無料ローテ（11/21 に見た週）で入っている。

### 取得できなかった項目（第35波・ビクター）
- arammayhem: 試合数・地域・ランク帯（どのページにも書かれていない）。コアと完成品の表のパッチ（ページに書かれていない。第26〜31波では 26.22 の値のままとみていた）。靴とスタートの表のパッチ。
- オーグメントの効果のうち、上の表で「見つからず」の行。説明文が途中で切れているもの（「the required number of」など）は、サイトの表示のまま。
- wiki で読めなかった値は、上の wiki の節の「取得できなかった項目」にあります。

## 取得の不具合と直し方（第35波）
- arammayhem のオーグメントのページの URL は、名前のケバブ（例: jeweled-bracelet）とは限りませんでした（スタックサウルス・レックスは `stackosaurusrex`。ビルドのページのリンクで確かめて取り直した）。
- オーグメントのページの名前の前に「NEW」が付くもの（スライムタイム）で、名前とレア度が1つずれていました。`aug_w35.py` で「NEW」を外すように直しました（第30波の扱いと同じ）。
- `user_w35.py` の作りかけで、ほかのプレイヤーの勝敗の列名が重なる不具合と、デス/10分の列が participants に無い不具合を直しました（出力には影響なし。直した後に回した）。
- wiki の読み取りの一部（ジリアンなど）に、「ARAM の違いは、メイヘムでもそのまま効く」という書き方があります。これは、wiki の「メイヘムは ARAM の調整を引き継ぐ」という記述からの読みです。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとされるため、シートでは「メイヘムにもかかるかは確かではない」と書きました（上の wiki の節は、エージェントの読み取りのまま）。
- 12/2 15:4x に、利用の上限で、wiki の読み取りのエージェント5つ（スウェイン・ドレイヴン・ビクター・グレイブス・ヴェイン）と書き手2つが途中で止まりました。15:50 のリセットの後、止まったところから続けさせました。スウェイン・ドレイヴン・ビクターの読み取りは、止まる前にファイルを書き終えていて（5つの節がそろっていた）、そのまま使いました（最後の自己確認は済んでいない）。
