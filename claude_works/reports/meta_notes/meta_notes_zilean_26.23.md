# メタメモ（ジリアンのメイヘム用シート。第35波）

作成日: 2026-12-02

| 項目 | 内容 |
|---|---|
| 目的 | 12/2 の依頼「ブランドとスレッシュとオレリアン・ソルとジリアンとソナとビクターとルシアンとグレイブスとコーキとドレイヴンとヴェインとジンとカイ＝サとスウェインとのmd fileが欲しい」への調査です。12/2 のあなたの回答で、14体ともメイヘム用の1枚だけを作りました（読み手はあなた）。このファイルはジリアンの分です |
| シート | [ジリアン（メイヘム用）](../mayhem/cheatsheet_zilean_mayhem_26.23.md) |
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
| 2026-12-02 13:53:27 | https://arammayhem.com/build/zilean/ | 200 496,527 |
| 2026-12-02 14:53:40 | https://arammayhem.com/tier-list/ | 200 255,514 |
| 2026-12-02 14:54:44 | https://wiki.leagueoflegends.com/en-us/Zilean | 200 713,427 |
| 2026-12-02 14:54:47 | https://wiki.leagueoflegends.com/en-us/Zilean/Patch_history | 200 373,863 |
| 2026-12-02 14:54:50 | https://wiki.leagueoflegends.com/en-us/Zilean/Strategy | 200 224,155 |
| 2026-12-02 15:05:35 | https://arammayhem.com/augments/archmage/ | 200 103,671 |
| 2026-12-02 15:05:38 | https://arammayhem.com/augments/mind-to-matter/ | 200 135,821 |
| 2026-12-02 15:06:03 | https://arammayhem.com/augments/pursuit-of-haste/ | 200 103,921 |
| 2026-12-02 15:06:06 | https://arammayhem.com/augments/one-hit-wonder/ | 200 91,972 |

- 読み取り（第33・34波のスクリプトを、このセッションの作業フォルダに写して使った）
  - arammayhem のビルド: `aram_only.py`（中身は `sites_parse.aram()`）。オーグメント・コンボ欄・スキル・スタート・靴・コア・完成品。
  - arammayhem のオーグメントの説明文: `aug_w35.py`（新しく書いた。「← Back to Augments 名前 レア度 説明 Last updated」の並び）。
  - wiki: `wiki_text.py` で本文をテキストにし、1体に1つのエージェントが読んだ（指示書 `wiki_brief_w35.md`。WebFetch は使っていない）。
  - メイヘムの調整: `mayhem_overrides.py`（ARAM: Mayhem のページの List of mode overrides と、Module:ChampionData の aram の値）。
  - Data Dragon: 第24波の DD のまとめ（16.23.1。`digest\dd\Zilean.md`・`_items.md`）。
  - あなたの試合: `user_w35.py`（user_w30.py を14体に広げた）。ほかのプレイヤーは、リメイクを除いたあなたのメイヘムの試合で数えた（第34波と同じ定義）。processed だけで第34波のシートの値（ほかのプレイヤーの人数・平均、スレッシュ・スウェインのあなたの値）が出ることを、自己テストで確かめた（`digest\user\_selftest.md`）。

## 結果（第35波）

### arammayhem: ティアリスト（データ日の確かめ）
- 12/2 14:53 の取り直し: 「Updated for Patch 26.23 · Data updated: 2026-11-29」。第34波の取得（13:03）の見出しも「Updated for Patch 26.23 · Data updated: 2026-11-29」で、同じでした。
- ジリアン（Zilean）: Tier A・順位の動き▼1・勝率 52.45%・クラス Support（ティアリストのページ）

### arammayhem: ジリアン（26.23・データ日 2026-11-29。スクリプトで取得）
- **見出し**: A・#49（Rank Δ ▼1）・勝率 52.45%・ピック率 4.56%
- **オーグメント**（ページ上の評価・順位 / 全体の評価・順位 / 出現率）
  - プリズム: 魔帝 A#11 / A#33 / 22.11%、エウレカ S-#4 / S-#10 / 18.26%、無限再帰 S#1 / S#5 / 9.39%、狂気の化学者 S-#5 / S-#12 / 4.60%、変質: 混沌 A+#9 / A+#26 / 3.66%、ジュエル ガントレット S#3 / S#9 / 5.94%
  - ゴールド: 縮小エンジン S-#5 / S#6 / 19.92%、再帰 S-#6 / S#8 / 17.75%、変質: プリズム S#3 / S#3 / 9.66%、ブンブン！ S#2 / S+#2 / 9.45%、素早さの追求 B+#27 / B+#59 / 8.92%、一発屋 A-#25 / A-#54 / 8.46%
  - シルバー: 純粋なるキャスター A+#5 / A+#25 / 16.88%、ホームガード S#2 / S-#18 / 8.88%、変力装置 S-#3 / A+#21 / 6.49%、魔法的思考 A#9 / A#34 / 5.92%、叩きまくれ A-#12 / A#43 / 5.40%、精神の体現 A#8 / A#32 / 5.16%
- **コンボ欄**（0件。説明は英語の原文）: 
- **スキル**（最大にする順。ピック率 / 勝率）: Q＞E＞W 36.88% / 49.89%、Q＞W＞E 29.71% / 50.32%、E＞Q＞W 11.88% / 49.57%
- **スタート**（ピック率 / 勝率）: サファイア クリスタル → ルビー クリスタル → 女神の涙 0.54% / 59.17%、女神の涙 → ガーディアン オーブ 4.19% / 54.22%、ブラスティング ワンド → 女神の涙 3.48% / 54.47%、ブラスティング ワンド → ルビー クリスタル → 女神の涙 0.49% / 55.15%、サファイア クリスタル → 増魔の書 → 輝きのモート → 女神の涙 6.56% / 53.26%
- **靴**: アイオニア ブーツ 31.57% / 50.98%、マーキュリー ブーツ 1.22% / 52.82%、バーサーカー ブーツ 1.05% / 54.42%
- **コア上位5**: ルーデン エコー → シャドウフレイム → ラバドン デスキャップ（7.20% / 48.37%）、ルーデン エコー → ストームサージ → シャドウフレイム（4.19% / 46.40%）、ルーデン エコー → ラバドン デスキャップ → シャドウフレイム（2.11% / 52.11%）、ルーデン エコー → アークエンジェル スタッフ → シャドウフレイム（1.79% / 48.73%）、ルーデン エコー → シャドウフレイム → ストームサージ（1.77% / 46.29%）
- **完成品の上位5**: ルーデン エコー（59.12% / 49.78%）、シャドウフレイム（45.72% / 47.80%）、ラバドン デスキャップ（44.78% / 50.03%）、コズミック ドライブ（23.16% / 49.53%）、マリグナンス（20.17% / 49.78%）
- **ページの履歴**（Stats history のスナップショット。日付はスナップショットの日。48件のうち 11/10 以降）

| スナップショット | パッチ | Tier・順位 | 勝率 | ピック率 |
|---|---|---|---|---|
| 2026-11-10 | 26.22 | B・#58 | 52.22% | 4.38% |
| 2026-11-12 | 26.22 | B・#55 | 52.25% | 4.38% |
| 2026-11-13 | 26.22 | B・#57 | 52.26% | 4.37% |
| 2026-11-14 | 26.22 | B・#55 | 52.28% | 4.37% |
| 2026-11-15 | 26.22 | B・#56 | 52.24% | 4.36% |
| 2026-11-16 | 26.22 | B・#58 | 52.22% | 4.34% |
| 2026-11-17 | 26.22 | B・#57 | 52.19% | 4.35% |
| 2026-11-18 | 26.22 | B・#55 | 52.20% | 4.35% |
| 2026-11-19 | 26.22 | B・#55 | 52.21% | 4.36% |
| 2026-11-20 | 26.22 | B・#66 | 51.94% | 4.30% |
| 2026-11-21 | 26.23 | A・#49 | 52.64% | 4.26% |
| 2026-11-23 | 26.23 | A・#48 | 52.73% | 4.28% |
| 2026-11-24 | 26.23 | A・#46 | 52.85% | 4.33% |
| 2026-11-25 | 26.23 | A・#46 | 52.84% | 4.40% |
| 2026-11-27 | 26.23 | A・#48 | 52.64% | 4.49% |
| 2026-11-28 | 26.23 | A・#48 | 52.58% | 4.52% |
| 2026-11-29 | 26.23 | A・#48 | 52.50% | 4.54% |
| 2026-11-30 | 26.23 | A・#49 | 52.45% | 4.56% |
- スナップショットの日付は、データ日の翌日とみられます（第30波と同じ見方。推測）。

### arammayhem: オーグメントの効果（ジリアンのページに出た18個）
- 出どころ: 第35波（今回取った説明文）、第34波（オーグメントの8ページ。12/2 13時台）、第30波（12ページ。11/30）、第3波（[メタメモ](meta_notes_26.23.md)の「### オーグメントの効果（arammayhem の説明文）」。全体の Tier・順位は 11/19 時点）。どれも英語の説明文のまま（第3波の表は、その表の書き方のまま）。
- オーグメントの勝率は載せない（Riot の開発者ポリシー）。

| レア度 | 日本語名 | 英語名 | ページ上の評価・順位 / 全体の評価・順位 / 出現率 | 説明文（出どころ） |
|---|---|---|---|---|
| プリズム | 魔帝 | Archmage | A#11 / A#33 / 22.11% | Casting a spell refunds another random spell's cost by the required number of% of the original spell's Cooldown.（第35波。サイトの全体 A #79・ピック率 38.91%・更新 Nov 30, 2026） |
| プリズム | エウレカ | Eureka | S-#4 / S-#10 / 18.26% | 第3波の表（下） |
| プリズム | 無限再帰 | Infinite Recursion | S#1 / S#5 / 9.39% | 第3波の表（下） |
| プリズム | 狂気の化学者 | Mad Scientist | S-#5 / S-#12 / 4.6% | 第3波の表（下） |
| プリズム | 変質: 混沌 | Transmute: Chaos | A+#9 / A+#26 / 3.66% | 第3波の表（下） |
| プリズム | ジュエル ガントレット | Jeweled Gauntlet | S#3 / S#9 / 5.94% | 第3波の表（下） |
| ゴールド | 縮小エンジン | Shrink Engine | S-#5 / S#6 / 19.92% | 第3波の表（下） |
| ゴールド | 再帰 | Recursion | S-#6 / S#8 / 17.75% | 第3波の表（下） |
| ゴールド | 変質: プリズム | Transmute: Prismatic | S#3 / S#3 / 9.66% | 第3波の表（下） |
| ゴールド | ブンブン！ | BEES!!! | S#2 / S+#2 / 9.45% | 第3波の表（下） |
| ゴールド | 素早さの追求 | Pursuit of Haste | B+#27 / B+#59 / 8.92% | QUEST: Hit enemy champions with your chosen ability the required number of times. REWARD: Gain Ability Haste on your chosen ability per Quest Level up to the required number of.（第35波。サイトの全体 B+ #134・ピック率 21.99%・更新 Nov 30, 2026） |
| ゴールド | 一発屋 | One Hit Wonder | A-#25 / A-#54 / 8.46% | One ability gains damage based on your Ability Haste but no longer benefits from Ability Haste.（第35波。サイトの全体 A- #121・ピック率 23.50%・更新 Nov 30, 2026） |
| シルバー | 純粋なるキャスター | Purist - Caster | A+#5 / A+#25 / 16.88% | 第3波の表（下） |
| シルバー | ホームガード | Homeguard | S#2 / S-#18 / 8.88% | 第3波の表（下） |
| シルバー | 変力装置 | ADAPt | S-#3 / A+#21 / 6.49% | 第3波の表（下） |
| シルバー | 魔法的思考 | Witchful Thinking | A#9 / A#34 / 5.92% | Grants 20 to 80 ability power.（第30波。更新 Nov 29, 2026） |
| シルバー | 叩きまくれ | Slap Around | A-#12 / A#43 / 5.4% | 第3波の表（下） |
| シルバー | 精神の体現 | Mind to Matter | A#8 / A#32 / 5.16% | Grants bonus health equal to 50% maximum mana.（第35波。サイトの全体 A+ #72・ピック率 15.75%・更新 Nov 30, 2026） |

**第3波の表から写した行**（行をそのまま。全体の Tier・順位は 11/19 時点）

| 日本語名 | 英語名 | レア度 | 全体 Tier・順位 | 効果（原文） | 変更 |
|---|---|---|---|---|---|
| エウレカ | Eureka | プリズム | S #15 | Gain ability haste equal to 30% AP. |  |
| 無限再帰 | Infinite Recursion | プリズム | S #7 | Gain 60 ability haste, increased by 3 each time you score a champion takedown. |  |
| 狂気の化学者 | Mad Scientist | プリズム | S #18 | Upon acquiring this augment and each time you respawn, gain either 30% adaptive force, 20% bonus health, and 40% increased size or 70 ability haste, 40% bonus movement speed, and 40% reduced size. |  |
| 変質: 混沌 | Transmute: Chaos | プリズム | A+ #54 | Gain two completely random augments, excluding the other two offerings in your current assortment. |  |
| ジュエル ガントレット | Jeweled Gauntlet | プリズム | S #14 | Your abilities can now critically strike for (145% + bonus critical damage ) damage. Additionally, gain 25% (+ 4.5% per 100 AP) critical strike chance. If both Jeweled Gauntlet and Vulnerability are equipped, only rolls the critical strike chance of the augment that has the higher critical damage (or either if equal). |  |
| 縮小エンジン | Shrink Engine | ゴールド | S #11 | Scoring a champion takedown generates a stack, stacking infinitely. For each stack, gain 10 ability haste and 2% bonus movement speed, and reduce your size by 4%. Lose 65% of stacks on death. Size reduction is capped at 80% (20 stacks). |  |
| 再帰 | Recursion | ゴールド | S #10 | Grants 60 ability haste. |  |
| 変質: プリズム | Transmute: Prismatic | ゴールド | S+ #3 | Gain one random Prismatic augment, excluding the other two offerings in your current assortment. |  |
| ブンブン！ | BEES!!! | ゴールド | S+ #2 | Your abilities occasionally fling an exploding beehive at your enemies that deals damage, slows, and applies On-Hit effects. | 26.22 弱体化 |
| 純粋なるキャスター | Purist - Caster | シルバー | A+ #62 | Convert all of your bonus attack speed into ability haste at a rate of 0.65 ability haste per 1% bonus attack speed. Additionally, your abilities' total cooldowns are reduced by 10%. |  |
| ホームガード | Homeguard | シルバー | S- #37 | Gain 100% bonus movement speed. This bonus is lost for 3 seconds after taking damage from champions. |  |
| 変力装置 | ADAPt | シルバー | A+ #48 | Convert all of your bonus attack damage into ability power at a rate of 1 ability power per 0.6 bonus attack damage. Additionally, increase your ability power by 15%. |  |
| 叩きまくれ | Slap Around | シルバー | A- #102 | Immobilizing or grounding an enemy champion grants you 10 adaptive force, stacking infinitely (5 second cooldown per cast instance). Lose 50% of stacks on death. |  |

### arammayhem: コンボ欄
- 0件

### メイヘムの調整（wiki。第34波の保存（12/2 13:12）を使い回した）
- 出典: [ARAM: Mayhem](https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem) の「List of mode overrides」と、Module:ChampionData の aram の値（`mayhem_overrides.py`）。
- メイヘムの調整＝ARAM の調整に、メイヘムの上乗せを重ねたもの。メイヘムの表の「changed to X from Y」の Y は ARAM の値（X がメイヘムでの値）。

| チャンプ | ARAM の調整（Module の aram） | メイヘムの表（原文） | wiki の Last changed（Module） |
|---|---|---|---|
| ジリアン（Zilean） | 与えるダメージ +5%、受けるダメージ −5% | 全般: Special modifiers * Damage dealt changed to 0% from +5%. * Damage received changed to 0% from -5%. | V26.08 |
- wiki のページの編集者の注記（原文）: 「In the table below, assume the fork date of the in-game table to be 25.17, per the latest observations」。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとみられ、今の ARAM の値と同じとは限りません（第30波と同じ）。
- 同じページの「Health relic」の行（原文の要約）: 範囲の回復は、減った体力の22%（通常は16%）。マナの回復も、減ったマナの22%（通常は16%）（第30波と同じ）。

### wiki: ARAM の調整の元のデータ（Module:MapChanges/data/aram。第34波の保存）
```
["Zilean I"] = [=[
    * Cooldown changed to 90 seconds.
    ]=],
["Zilean W"] = [=[
    * Cooldown changed to {{ap|13 to 5}} seconds.
    ]=],
["Zilean E"] = [=[
    * Cooldown changed to 13 seconds.
    ]=],
["Zilean R"] = [=[
    * Heal AP ratio changed to {{as|250% AP}}.
    ]=],
```

### Data Dragon 16.23.1: スキル説明とヒント（第24波の DD のまとめ）

#### ジリアン（Zilean・id Zilean・key 26）

- 称号: 時の番人 / タグ: Support, Mage / 難易度: 6 / リソース: マナ
- P タイムインボトル（Time In A Bottle）: 時間を経験値として溜めて、味方に付与できる。味方のレベルを上げるのに必要な経験値が溜まっている状態で相手を右クリックすると、経験値を与えることができる。同時に、与えた量と同じ経験値を自身も獲得する。
- Q タイムボム（Time Bomb）: CD 10/9.5/9/8.5/8 / 射程 900 / コスト 60/65/70/75/80 / 指定地点に爆弾を投げ、近付いたユニットに付着させる(チャンピオン優先)。付着した爆弾は3秒後に爆発し、範囲ダメージを与える。爆発前にもう一つ「タイムボム」を仕掛けられると即時に爆発し、敵にスタン効果を与える。
- W リワインド（Rewind）: CD 14/12/10/8/6 / 射程 600 / コスト 35 / ジリアンは近い未来の戦いに備え、通常スキルのクールダウンを短縮することができる。
- E タイムワープ（Time Warp）: CD 15 / 射程 550 / コスト 50 / 対象ユニット周辺の時間軸を短時間ねじ曲げ、対象が敵の場合はスロウを与え、味方の場合は移動速度を増加させる。
- R クロノシフト（Chronoshift）: CD 120/90/60 / 射程 900 / コスト 125/150/175 / 対象の味方チャンピオンに砂時計の印を付与し、体力がゼロになった瞬間、過去へ遡らせて復活させる。
- allytips（味方向け）:
  - 「タイムボム」をセット後、続けて「リワインド」を発動すると、同一の対象に素早く2個目の「タイムボム」をセットできる。2個目をセットした場合、1個目の「タイムボム」は即座に爆発して周辺の敵ユニットにスタン効果を付与する。
  - 「タイムワープ」は味方の移動速度を増加させるので、敵にとどめを刺したり、逆にピンチからの脱出にも使える。
  - キャリーチャンピオンを敵の攻撃から守りたい時は「クロノシフト」が絶大な抑止力を発揮する。ただし、発動のタイミングが早すぎると対象をあっさりと切り替えられてしまうので注意しよう。
- enemytips（敵向け）:
  - ジリアンのスピードに対抗できるのであれば、アルティメットスキルの効果が消えるのを待ってから止めをさそう。無理な追撃は危険を伴う。
  - ジリアンは大勢から集中攻撃を受けると脆いが、そうでもなければ倒すのが非常に困難だ。チーム一丸となって畳みかけよう。

### Data Dragon 16.23.1: アイテムの説明（ジリアンの表と、あなたの最終ビルド、ほかのプレイヤーの最終ビルドに出たもの。SR の行）
- 出典: 第24波の DD のまとめ（`_items.md`。HTML を除いた説明）。値が空になっている所は、DD の説明文に数値が入っていないものです。

- **ルーデン エコー**（Luden's Echo・6655・2750G）: 魔力100 マナ600 スキルヘイスト10 エコー ダメージスキルが6発のエコーを放ち、対象と周囲の敵に追加魔法ダメージを与える。残りのエコーはメインの対象に向かって放たれ、20%のダメージを与える。
- **シャドウフレイム**（Shadowflame・4645・3200G）: 魔力110 魔法防御貫通15 シンダーブルーム 体力が40%未満の敵に対する魔法ダメージおよび確定ダメージがクリティカルとなり、ダメージが20%増加する。
- **ラバドン デスキャップ**（Rabadon's Deathcap・3089・3500G）: 魔力130 マジカルオーパス 合計魔力を30%増加させる。
- **ストームサージ**（Stormsurge・4646・2800G）: 魔力90 魔法防御貫通15 移動速度6% ストームレイダー チャンピオンに対して、2.5秒以内にその最大体力の25%にあたるダメージを与えると、対象に「スコール」を付与する。 スコール 2秒後、の魔法ダメージを与える。「スコール」が発動する前に対象が倒されると、周囲の敵にダメージを与える。
- **アークエンジェル スタッフ**（Archangel's Staff・3003・2900G）: 魔力70 マナ600 スキルヘイスト25 畏怖 増加マナの1%にあたる魔力を獲得する。 マナフロー (8秒、最大5チャージ) スキルが命中すると最大マナが5(相手がチャンピオンの場合は2倍)増加する。 最大マナが360になると、「セラフ エンブレイス」に変化する。
- **コズミック ドライブ**（Cosmic Drive・4629・3000G）: 魔力70 体力350 スキルヘイスト25 移動速度4% スペルダンス チャンピオンに魔法ダメージまたは確定ダメージを与えると、4秒間移動速度が増加する。
- **マリグナンス**（Malignance・3118・2700G）: 魔力90 マナ600 スキルヘイスト15 嘲り 20のアルティメットスキルヘイストを獲得する。 憎悪の霧 アルティメットスキルでチャンピオンにダメージを与えると、対象の足元の地面が燃え上がり、3秒間、毎秒の魔法ダメージを与えて、対象の魔法防御を低下させる。
- **アイオニア ブーツ**（Ionian Boots of Lucidity・3158・900G）: スキルヘイスト10 移動速度45 アイオニアン・インサイト 10のサモナースペルヘイストを獲得する。
- **マーキュリー ブーツ**（Mercury's Treads・3111・1250G）: 魔法防御20 移動速度45 行動妨害耐性30%
- **バーサーカー ブーツ**（Berserker's Greaves・3006・1100G）: 攻撃速度30% 移動速度45
- **サファイア クリスタル**（Sapphire Crystal・1027・300G）: マナ300
- **ルビー クリスタル**（Ruby Crystal・1028・400G）: 体力150
- **女神の涙**（Tear of the Goddess・3070・400G）: マナ240 マナフロー (8秒、最大4チャージ) スキルが命中すると最大マナが3(相手がチャンピオンの場合は2倍)増加する。最大360。 手助け 通常攻撃がミニオンに5の物理ダメージを追加で与える。
- **ガーディアン オーブ**（Guardian's Orb・3112・950G）: 魔力50 体力150 治癒: 5秒ごとに、マナを10回復する。マナを獲得できない場合は、代わりに体力を15回復する。
- **ブラスティング ワンド**（Blasting Wand・1026・850G）: 魔力45
- **増魔の書**（Amplifying Tome・1052・400G）: 魔力20
- **輝きのモート**（Glowing Mote・2022・250G）: スキルヘイスト5
- **ソーサラー シューズ**（Sorcerer's Shoes・3020・1100G）: 魔法防御貫通12 移動速度45
- **ホライゾン フォーカス**（Horizon Focus・4628・2700G）: 魔力75 スキルヘイスト25 ハイパーショット 射程600以上でチャンピオンにスキルダメージを与えると、そのチャンピオンを6秒間可視化する。 フォーカス 「ハイパーショット」を発動させると、対象から1400ユニット以内にいる他のすべての敵チャンピオンを3秒間可視化する。
- **クリプトブルーム**（Cryptbloom・3137・3000G）: 魔力75 魔法防御貫通30% スキルヘイスト20 死から命へ 自身がダメージを与えたチャンピオンが3秒以内に倒されると、その残骸から新星が発生する。この新星は体力を回復する。
- **黒炎のトーチ**（Blackfire Torch・2503・2800G）: 魔力80 マナ600 スキルヘイスト20 悪意の炎 ダメージスキルが3秒間、の追加魔法ダメージを与える。 黒炎 「悪意の炎」の影響を受けた敵チャンピオン、エピックモンスター、大型モンスター1体ごとに、魔力が4%増加する。
- **セラフ エンブレイス**: 見つからず（`_items.md` の SR の行に無い）
- **詰め替えポーション**（Refillable Potion・2031・150G）: 発動効果(チャージ2回) 体力を12秒間かけて100回復する。 ショップを訪れるとチャージが補充される。

**材料（Data Dragon 16.23.1 の item.json の `from`。コアに出た完成品）**

- ルーデン エコー（2,750G） ＝ ロスト チャプター ＋ ヘクステック オルタネーター
- シャドウフレイム（3,200G） ＝ ヘクステック オルタネーター ＋ ムダニ デカイ ロッド
- ラバドン デスキャップ（3,500G） ＝ ムダニ デカイ ロッド ＋ ムダニ デカイ ロッド
- ストームサージ（2,800G） ＝ ヘクステック オルタネーター ＋ エーテル ウィスプ
- アークエンジェル スタッフ（2,900G） ＝ 女神の涙 ＋ ロスト チャプター ＋ フィンディッシュの古書

### wiki: ジリアン（エージェントの読み取り。`research\zilean_wiki.md` をそのまま入れた）
#### wiki: ジリアンのスキル（情報欄の「Last changed」は V26.08）
- **パッシブ**（Time in a Bottle。DD の名前はタイムインボトル）:
  - 欄の値: STATIC COOLDOWN 120秒。TARGET RANGE 875（Centered range）。コストの欄はありません。
  - 照合（CD）: 120秒は、欄・パッチ履歴ページの吹き出し「STATIC CD: 120」・V5.21「Cooldown: 120 seconds」の3か所で一致します。
  - 照合（射程）: 875 は欄の1か所だけです。V5.21 は「Range reduced to 1000 from 1500.」です。1000 から 875 に変わった版は見つかりません（食い違い）。
  - 溜まる量: 5秒ごとに 2 / 3.5 / 5 / 6 / 12 の経験値です（レベルで変わる）。ジリアン自身のレベルアップには数えません。原文「Zilean generates 2 / 3.5 / 5 / 6 / 12 (based on level) experience (does not count towards his own level up) every 5 seconds.」
  - レベルの区切り（HTML の表）: レベル 1 / 6 / 11 / 16 / 18 で、2 / 3.5 / 5 / 6 / 12 です。照合: V5.21 の「2 / 3.5 / 5 / 6 / 12 (based on level) experience every 5 seconds」と一致します。
  - 始まりと終わり: 試合開始時は CD 中です。ジリアンと味方全員が最大レベルになると、使えなくなります。
  - 渡せる時: 味方1人を次のレベルに上げられる量が溜まった時です。
  - 渡し方: その味方を右クリックで選びます。0.5秒の詠唱の後、1.2秒の詠唱（channel）をします（1か所だけ）。原文「he can select them to channel for 1.2 seconds after a 0.5-second cast time.」
  - 成功した時: 味方とジリアンが、同じ量の経験値を得ます。合計は、溜めた量の15%以上です。原文「A successful channel will grant an equal amount of experience to the ally for them to level up as well as to Zilean, with a combined minimum of 15% of the stored experience.」照合: V5.23「Gives a minimum 15% bottled experience」と一致します。
  - 使う量: 味方のレベルアップに要る量だけを使います。余りは次に残ります。
  - 中断（敵）: 敵チャンピオンとの戦闘に入るか、タワーのダメージを受けると止まります。CD は10秒になります。
  - 中断（自分）: 自分で止めると、CD は1秒です。タワーへの通常攻撃で止めた時は2秒です。
  - 中断（行動妨害）: 行動妨害を受けると、CD は10秒になります。中断の CD（10秒・1秒・2秒）は、どれも1か所だけです。
  - 始められない時: スキルを封じる行動妨害（cast-inhibiting）か、スキルを使えない lockout の間です。
  - 戦闘の条件: 戦闘外でなければならないのは、ジリアンだけです。味方は戦闘中でもかまいません。原文「The target allied champion is not required to be out of combat to be leveled up by Time in a Bottle - only Zilean is.」
  - 食い違い（戦闘の条件）: V5.21 は「Zilean cannot give stored experience while he or his target are in combat.」でした。味方の条件が無くなった版は見つかりません。
  - 距離: 詠唱中に味方が遠くへ離れても、成功します。
  - 仕様: 詠唱中に味方が自分でレベルアップしても、詠唱は止まりません。ただし、どちらにも経験値は入りません。CD にもなりません。
  - 見た目: 味方の足元に2つの円が出ます。内側の円が、レベルアップまでの近さです。使える時は金色になります。
  - 詠唱中の操作（HTML の表で確認。12行）: 攻撃・スキル・移動で止まります。アイテムは、シュレリアの戦歌・妖夢の霊剣・ランデュイン オーメンが使えます。ヘクステック ロケットベルトは使えません。ほかのアイテムの発動では止まります。消耗品は使えます。サモナースペルは、バリア・クラリティ・クレンズ・イグゾースト・ゴースト・ヒール・イグナイト・スマイトが使えます。フラッシュ・テレポート・Recall（日本語名見つからず）・Hexflash（日本語名見つからず）で止まります。死と、詠唱を止める効果でも止まります。
  - V26.01（「Undocumented」）: トップの Role Quest を終えた味方にも、レベル20まで使えるようになりました。
- **Q**（Time Bomb。DD の名前はタイムボム）:
  - 欄の値: コスト 60/65/70/75/80 マナ。CD 10/9.5/9/8.5/8 秒。詠唱 0.25秒。射程 900。当たりの半径（COLLISION RADIUS）140（Edge range）。爆発の半径（EFFECT RADIUS）350（Centered range）。視界 500。
  - 照合（CD）: 欄・吹き出し2つ（チャンプのページとパッチ履歴ページ）・V5.5「Cooldown reduced to 10 / 9.5 / 9 / 8.5 / 8 seconds」・DD で一致します。
  - 照合（射程）: 欄・V5.4「Range increased to 900 from 700.」・DD で一致します。
  - 照合（コスト）: 欄と DD は 60/65/70/75/80 です。変更履歴の最後の記載は、V5.4「Mana cost changed to 60 / 70 / 80 / 90 / 100」です。今の値に変わった版は見つかりません（食い違い）。
  - 照合（半径）: 350・140・視界 500 は、欄の1か所だけです。
  - 投げ方: 地点に爆弾を投げます。飛ぶ間と、その場に残る間、周りの視界を取ります。
  - 付き方: 中心に入ってきたユニットか、落ちた瞬間に直接当たったユニットに付きます。付いた相手とその周りを見えるようにします（Standard sight。ステルスは見えません）。
  - 付く順番（同時に複数の上に落ちた時）: 爆弾をすでに持つユニット → 敵チャンピオン → 味方チャンピオン → 敵ミニオン → 味方ミニオン の順です。
  - 爆発: 3秒後か、付いたユニットが死んだ時に爆発します。周りの敵に魔法ダメージを与えます。照合: 3秒は、本文・V5.4「Bomb arm time reduced to 3 seconds from 4.」・DD で一致します。
  - ダメージ: 75/115/165/230/300 (+90% AP) の魔法ダメージです（範囲ダメージ）。照合: V5.4「Base damage reduced to 75 / 115 / 165 / 230 / 300」と V5.6「AP ratio increased to (+ 90% AP) from (+ 80% AP)」で一致します。
  - スタン: 同じユニットに2つ目が付くと、1つ目がすぐ爆発します。周りの敵を 1.1/1.2/1.3/1.4/1.5秒 スタンさせます。照合: 本文と V5.4「stunning all surrounding enemies for 1.1 / 1.2 / 1.3 / 1.4 / 1.5 seconds」で一致します。
  - 仕様: ステルスの味方に付いた爆弾は、敵に見えません（逆も同じです）。
  - 仕様: 敵に付いた瞬間、0 の proc ダメージが入ります。タワーの狙いを引く・モンスターを怒らせる、などの戦闘の効果が起きます。サドンインパクトとソーサリー エリクサーは発動します。追い打ちは発動しません。
  - 仕様: 相手チームのジリアンの爆弾が付いた相手に、自分の爆弾を付けると、相手の爆弾を爆発させられます（1つ目のダメージは出ます）。
  - 仕様: 持ち主が爆発の前に死ぬダメージを受け、蘇生で助かると、爆弾は消えます。
  - 仕様: 持ち主が対象にできない状態（untargetable）でも、ダメージは入ります。
  - 仕様: スペルシールドは、爆弾が付くこと・爆発のダメージ・スタンを防ぎます。すでに爆弾を持つ相手なら、すぐ爆発することは防ぎません。投射物を止める効果でも防がれます（「Projectile: Blocked」）。
  - 仕様: ニーコがチャンピオン以外の姿に化けている間は、効きません。
  - 用語欄（スタン）: 時間は行動妨害耐性（Tenacity）で短くなります。クレンズで外れます。
  - トリビア: ジリアンのダメージスキルは Q だけです。原文「Zilean is one of the four champions with a single damaging ability」。
- **W**（Rewind。DD の名前はリワインド）:
  - 欄の値: コスト 35 マナ。CD 14/12/10/8/6 秒。詠唱なし（「none」）。射程の欄はありません。入力は「Auto」、対象は自分（「Affects: Self」）です。
  - 照合（CD）: 欄・パッチ履歴ページの吹き出し・V5.6「Cooldown reduced to 14 / 12 / 10 / 8 / 6 seconds」・DD で一致します。
  - 照合（コスト）: ページ内は欄の1か所だけです。DD と一致します。
  - 効果: Q と E の残りの CD を、それぞれ10秒縮めます（10秒は1か所だけ）。原文「Zilean reduces the remaining cooldowns of Time Bomb and Time Warp by 10 seconds each.」
  - 条件: Q か E のどちらかが CD 中でないと、使えません。照合: V5.13「Cannot be cast if Zilean has neither Time Bomb or Time Warp on cooldown.」と一致します。
  - R: R の CD は縮めません。本文は Q と E だけです。V5.4 に「Removed: Interacting with Chronoshift.」とあります。
  - レベル1: 覚えられません。仕様欄に「Rewind cannot be learnt at level 1.」とあります。
  - 食い違い（レベル1）: V1.0.0.139「Removed: Ranking up at level 1.」と、V26.08「New Effect: Can no longer be learnt at level 1.」の2回、同じ変更が載っています。間で元に戻った版は見つかりません。
  - 計算（Q）: Q の CD は10秒以下（10〜8秒）です。Q の直後に W を使うと、Q はすぐ使えます（計算）。
  - 計算（E）: E の CD は15秒（ARAM は13秒）です。E の直後に W を使っても、5秒（ARAM は3秒）残ります（計算）。
  - 計算（E の2回目）: すぐ2回目の E を使うには、E の CD を10秒以下にします。
  - 計算（スキルヘイスト）: 10秒以下にするには、スキルヘイストが 50（ARAM は 30）以上です（計算: 15×100/(100+50)=10、13×100/(100+30)=10。スキルヘイストの式はこのページに無いので、推測）。
- **E**（Time Warp。DD の名前はタイムワープ）:
  - 欄の値: コスト 50 マナ。CD 15秒。詠唱なし（「none」）。射程 550（Edge range）。
  - 照合（CD）: 欄・吹き出し「COOLDOWN: 15」2つ（チャンプのページとパッチ履歴ページ）・V5.4「Cooldown reduced to 15 seconds from 20.」・DD で一致します。
  - 照合（射程・コスト）: 射程は、欄・V5.4「Range changed to 550 (edge to edge)」・DD で一致します。コストは、欄・V5.6「Mana cost reduced to 50 at all ranks」・DD で一致します。
  - 効果: 対象のチャンピオンに2.5秒かかります。味方なら移動速度が上がります。敵ならスロウになります。照合: 2.5秒は、本文と V5.4「Duration reduced to 2.5 seconds at all ranks」で一致します。
  - 量: 40/55/70/85/99% です（「Movement Speed Modifier」）。加速とスロウは、同じ1つの欄です。照合: V5.4「Movement speed modifier changed to 40 / 55 / 70 / 85 / 99%」と一致します。
  - 対象: チャンピオンだけです（本文「the target champion」）。V0.9.22.15 で、ミニオンとモンスターを対象から外しました。
  - 自分にかけられるか: ページに明記はありません。E の対象の欄は「Enemies, Allies」です。R は「Self, Allies」と書き分けています。
  - 仕様: スペルシールドで防がれます。投射物を止める効果では止まりません（「Projectile: Not Blocked」）。
  - 用語欄（スロウ）: 割合のスロウでは、移動速度は110より下がりません。時間は行動妨害耐性（Tenacity）で短くなります。強さはスロウ耐性で弱まります。いちばん強いスロウだけが効きます。
- **R**（Chronoshift。DD の名前はクロノシフト）:
  - 欄の値: コスト 125/150/175 マナ。CD 120/90/60 秒。詠唱なし（「none」）。射程 900（Centered range）。
  - 照合（CD）: 欄・パッチ履歴ページの吹き出し・V5.4「Cooldown reduced to 120 / 90 / 60 seconds」・DD で一致します。
  - 照合（射程・コスト）: 射程は、欄・V1.0.0.72「Range increased to 900 from 600.」・DD で一致します。コストは、欄・V1.0.0.138「Mana cost reduced to 125 / 150 / 175」・DD で一致します。
  - 効果: 味方チャンピオンか自分に、時のルーンを5秒付けます。照合: V5.4「Duration reduced to 5 seconds from 7.」と一致します。
  - 発動の条件: 5秒の間に、死ぬダメージ（fatal damage）を受けることです。
  - 蘇生中: 3秒です（1か所だけ）。無敵（invulnerable）・対象にできない（untargetable）・行動できない（lockout）状態になります。その後、回復して生き返ります。
  - 回復量: 600/850/1100 (+200% AP) です。照合: V1.0.0.113「Base health upon revival increased to 600 / 850 / 1100」「AP ratio reduced to (+ 200% AP) from (+ 300% AP)」と一致します。ARAM は +250% AP です。
  - 用語欄（Resurrection）: 死ぬダメージで蘇生状態に入り、ほとんどのデバフを消します（dispel）。蘇生は、キルにもアシストにも数えません。
  - 仕様（サモナースペル）: 発動すると、CD 中でないサモナースペルが、すべて3秒の CD になります。原文「Upon trigger, Chronoshift places all summoner spells that are not already on cooldown on a 3-second cooldown.」
  - 食い違い（サモナースペル）: V10.5 の修正は「Bug Fix: Summoner spells no longer go on cooldown while reviving.」です。今の仕様欄と逆です。変わった版は見つかりません。
  - 蘇生中の操作（HTML の表で確認。11行）: 攻撃・スキル・移動・アイテム・消耗品は使えません。サモナースペルは、バリア・クラリティ・クレンズ・イグゾースト・ゴースト・ヒール・イグナイト・スマイトが「Usable」です。フラッシュ・テレポート・Recall・Hexflash・マーク・Dash（日本語名見つからず）は使えません。
  - 仕様: 対象にできなくなっても、飛んでいる投射物は消えません。
  - 仕様: クローンには使えません。
  - 仕様（優先）: ほかの蘇生とゾンビ状態より優先されます。用語欄の順番は、ジリアンの R → ザーヘンの Cultivation of War → ガーディアン エンジェル → アニビアの Rebirth・ザックの Cell Division です。レナータ・グラスクの Bailout は、蘇生より優先されます。
  - 仕様: Nexus Obelisk（日本語名見つからず）に倒された時は、発動しません。
  - 仕様: 狙いの許容半径（forgiveness radius）は175です（V14.20 から）。
  - 仕様: 蘇生中は、体力の自動回復が0になります。対象の画面が白くなります。
- **基本ステータス**:
  - 体力: 574（成長 +96）。照合: V12.10「Base health increased to 574 from 504.」「Health growth increased to 96 from 82.」と一致します。
  - マナ: 452（成長 +50）。照合: V8.9「Base mana increased to 452 from 360.8.」、V10.23「Mana growth increased to 50 from 30.」と一致します。
  - 体力回復: 5.5（+0.5）。マナ回復: 11.35（+0.8）。照合: V8.3（5.5）、V12.22（11.35）と一致します。
  - 物理防御: 24（成長 +5）。照合: 成長5は V12.10「Armor growth increased to 5 from 3.8.」と一致します。
  - 食い違い（物理防御）: 変更履歴の最後の記載は、V7.22「Base armor increased to 28 from 19.134.」です。28 から 24 に変わった版は見つかりません。DD（champion.json 16.23.1）は24です。
  - 魔法防御: 30（成長 +1.3）。照合: V1.0.0.111（30）、V12.10（成長 1.3）と一致します。
  - 攻撃力: 52（成長 +3）。照合: V11.1「Base attack damage increased to 52 from 51.64.」と一致します。DD の成長は0です（「DD との違い」の節）。
  - 移動速度: 335。照合: V1.0.0.152「Movement speed increased to 335 from 310.」と一致します。
  - 通常攻撃の射程: 550。照合: V5.4「Attack range reduced to 550 from 600.」と一致します。Acq. radius も550です。
  - 攻撃速度: 0.658（成長 +2.13%）。攻撃モーション 18%。AS ratio 0.625。通常攻撃の弾速 1500。照合: V13.22「Base attack speed increased to 0.658 from 0.625.」「Basic attack missile speed increased to 1500 from 1200.」と一致します。
  - そのほか: クリティカルダメージ 200%。当たり判定の半径（Gameplay radius）65。
  - 情報欄: 発売 2009-04-18。クラス Specialist（旧分類 Support・Mage）。タグ「Crowd Control」「Ally Protection」「Magic」。ロール Support。リソースはマナ。遠隔。適応型は Magic。
  - 情報欄の目安: Damage 2、Toughness 1、Control 2、Mobility 2、Utility 3。
- **値段**: 675 BE / 585 RP です（HTML のリンク先「Category:675 BE champion」「Category:585 RP champion」で確認）。
- **変更履歴**:
  - V26.19〜V26.23: 読めた範囲に変更なし。パッチ履歴ページの「Current version」で、いちばん新しい版は V26.08 です。
  - V26.08（最後の変更）: 「Bug Fix: Fixed a bug that caused his laugh and taunt VO to not play correctly.」と、Rewind の「New Effect: Can no longer be learnt at level 1.」です。
  - V26.01: Time in a Bottle の「Undocumented: Can now continue to target a champion that has completed Top lane Role Quest, up to level 20.」です。
  - それより前の大きな変更1: V5.4 で、Q・E・R を作り直しました。Q は地点に投げる形になりました（「Targeting changed to ground (fixed travel time) from unit.」）。2つ目でスタン（1.1〜1.5秒）、爆発まで3秒、射程900 になりました。E は2.5秒・40〜99%・CD 15秒・射程550（端から端）になりました。R は5秒・CD 120/90/60秒になりました。W は R の CD を縮めなくなりました。続く V5.5・V5.6 で、Q の CD 10〜8秒、Q の AP 90%、W の CD 14〜6秒、E のコスト50 になりました。
  - それより前の大きな変更2: V5.21 で、パッシブを作り直しました。Heightened Learning（経験値 +8%）が、Time in a Bottle（経験値を溜めて味方に渡す）になりました。
  - それより前の大きな変更3: V12.10 で、耐久を上げました。体力 504→574、成長 82→96、物理防御の成長 3.8→5、魔法防御の成長 0.5→1.3 です。

#### wiki: モード別の違い（Map-Specific Differences）
| スキル | 違い（原文） |
|---|---|
| パッシブ | ARAM differences: 「Cooldown changed to 90 seconds.」 / Swiftplay differences: 記載なし（Arena の違いもあります。使いません） |
| Q | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Ultra Rapid Fire と Arena の違いだけです。使いません） |
| W | ARAM differences: 「Cooldown changed to 13 / 11 / 9 / 7 / 5 seconds.」 / Swiftplay differences: 記載なし（Ultra Rapid Fire の違いもあります。使いません） |
| E | ARAM differences: 「Cooldown changed to 13 seconds.」 / Swiftplay differences: 記載なし（One for All の違いもあります。使いません） |
| R | ARAM differences: 「Heal AP ratio changed to 250% AP.」 / Swiftplay differences: 記載なし |
| 基本ステータス（情報欄の Special statistics） | ARAM: 「Damage Dealt +5%」「Damage Received -5%」 / Swiftplay: タブは空です（記載なし）（Arena・Nexus Blitz・One For All・Ultra Rapid Fire・Ultimate Spellbook のタブもあります。使いません） |

- 注（モード名の確かめ）: スキルの違いのモード名は、テキストのアイコンの文字（「ARAM differences」など）と、HTML の出所のリンク（Module:MapChanges/data/aram・urf・ofa・ar）で確かめました。Special statistics のタブ名は、HTML の `data-title`（Swiftplay・ARAM・Arena・Nexus Blitz・One For All・Ultra Rapid Fire・Ultimate Spellbook）で確かめました。
- 注（メイヘムのダメージ補正）: `mayhem_overrides.md` のメイヘムの表では、ジリアンの「与えるダメージ +5%」と「受けるダメージ −5%」が、どちらも 0% になります。原文「Damage dealt changed to 0% from +5%.」「Damage received changed to 0% from -5%.」。上の表の +5%・−5% は ARAM の値です。メイヘムの値ではありません。
- 注（メイヘムのスキル）: メイヘムの表に、ジリアンのスキルの上書きはありません。wiki の説明「ARAM: Mayhem features all overrides from regular ARAM plus an additional layer of overrides」により、上の ARAM の違い（P・W・E・R）は、メイヘムでもそのまま効きます。
- 注（ARAM・メイヘムでの値）: P の CD 90秒。W の CD 13/11/9/7/5秒。E の CD 13秒。R の回復 600/850/1100 (+250% AP)。Q は SR と同じです。
- 注（照合）: ARAM の違いは、どれもページ内1か所だけです（各スキルの欄）。
- **ARAM: Mayhem** の記載: 読めた範囲に無し（3つのテキストと元の HTML で「Mayhem」「KIWI」は0件）。
- **読めた範囲**: Zilean.txt は1〜1908行（全部）。Zilean_Patch_history.txt は1〜908行（全部）。Zilean_Strategy.txt は1〜239行（全部）。元の HTML（Zilean.html・Zilean_Patch_history.html・Zilean_Strategy.html）は、Grep と抜き出しで補いました（値段の BE/RP、Special statistics のタブ名、Map-Specific Differences の出所、P のレベルごとの表、P の操作の表12行と R の操作の表11行、最終編集日、Mayhem・KIWI・Swiftplay の検索）。版は、チャンプのページが oldid=3992955（最終編集 2026-02-20 10:16）、パッチ履歴が oldid=4008700（最終編集 2026-04-15 03:08）、Strategy が oldid=3841288 です。DD は `SP\digest\dd\Zilean.md`（15行、全部）です。基本ステータスとアイテムの有無は、`ROOT\claude_works\data\static\ddragon\16.23.1\` の champion.json と item.json で見ました（読むだけ）。

#### wiki: Strategy（最終編集 2024-12-16 01:06。アーカイブ）
- アーカイブです。冒頭に「the League of Legends Wiki has decided to retire strategy pages」「This page continues to exist for archive purposes.」とあります。
- 最終編集日はテキストに無く、元の HTML のフッター「This page was last edited on 16 December 2024, at 01:06.」で見つけました。
- 節は Recommended Items（表）、Tips、Tricks（Ability Usage・Runes Usage・Item Usage・Countering）です。
- 古い文があります。古い用語「Cooldown reduction」、V9.3 のイレリアの変更の話（Strategy 自身が古いと書いています）、今は無いアイテム（Athene's Unholy Grail（日本語名見つからず）、スペルシーフ エッジ）です。
- 下の要約は、照合で「合う」とした文だけから作りました。数値は使いません。SR のレーンの話は省きました。全120文のうち、合う 50、合わない 6、確かめられない 64 です（下の照合）。
- 集団戦と削り（Q）:
  - Q を同じ相手に2つ付けると、1つ目がすぐ爆発します。周りの敵をまとめてスタンさせます。小競り合いと集団戦で役に立ちます（L91・L166）。
  - 2つ目は、Q → W → Q で素早く付けます。W で Q の残りの CD が縮むからです（L91・L116）。
  - Q は、ジリアンの主なダメージです（L116）。
  - Q → W → Q はマナを多く使います。削りだけに使うのは控えます（L116）。
  - W の CD が短いと、Q を3つ以上つないで、スタンを2回以上入れられます（L172）。
  - つなぎ方: 1つ目の Q の直後に W を使います。2つ目の Q は、1つ目が爆発する直前まで待ちます。その間に W が戻れば、3つ目の Q でもう一度スタンします（L172）。
  - CD を短くする効果（Strategy の用語は「Cooldown reduction」）は、ジリアンに二重に効きます。W 自身の CD も縮むので、W で Q と E を縮める回数が増えます（L204）。
  - Q は、突っ込む味方に付けられます。味方が敵の中に入ると、爆発が周りの敵に当たります（L108）。
  - ステルスの味方に付けた Q は、敵から見えません（L108）。
  - Q は、付いたユニットが死ぬと、すぐ爆発します。体力の少ないミニオンに付けると、待たずに範囲ダメージを出せます（L130）。
  - 体力の少ないミニオンに Q を2つ付けると、2つともすぐ爆発します。2つ分の範囲ダメージになります（L140）。
  - すぐ爆発させると、近くの敵がシールドを張る前に当てられます（L118）。
  - Q のダメージは、爆発の時に出ます。相手のシールドや軽減の時間を考えて投げます（L138）。
  - 動きの遅いミニオンに Q を2つ付けると、範囲から出にくいスタンになります（L128）。
  - ミニオンに Q を付けると、相手を近寄りにくくできます。相手は、爆発を待つか、爆発を受けるかになります（L124）。
  - Q は、飛ぶ間と落ちた場所の周りを見せます。茂みや壁の向こうを確かめられます（L120）。
  - 茂みに投げた Q は、隠れていた敵に付きます（L122）。
- 味方を守る（E・R）:
  - E は味方を速くします。味方がとどめを刺すのも、逃げるのも助けます（L93）。
  - E は、マークスマンの引き撃ちを助けます（L160・L168）。
  - 逃げる敵を追う時は、突っ込む役の味方に E をかけます。ほかの味方が追いついて、行動妨害を入れられます（L148）。
  - E のスロウは1体だけです。複数の敵が味方の ADC に向かう時は、ADC を速くする方が効くことがあります（L160）。
  - W で E の CD も縮みます。E を2回（スロウを2回、または加速を2回）使えます（L146）。
  - 集団戦では、味方の ADC の後ろか横にいます。E と R で守ります（L160）。
  - R は、味方のキャリーを狙わせない抑止力です（L95）。
  - R を早くかけすぎると、敵は狙いを変えます。R には効果の時間があるからです（L95）。
  - R は自分にもかけられます。敵が自分を狙ってきたら、自分にかけます（L152・L156）。
  - R は、死ぬダメージの前にかけておく必要があります。待ちすぎて先に倒れると、使えません（L156）。
  - R で生き返ると、それまでに受けたダメージと行動妨害を流せます（L156）。
  - R をぎりぎりまで取っておき、敵を誘う使い方もあります（L154）。
  - 射程の外の味方を選ぶと、ジリアンは近づいてから R をかけます（L158）。
  - AP を積むと、Q のダメージと R の回復が伸びます。どちらも AP の係数が高いです（L198）。
  - ジリアンはサポート向きです。情報欄のロールも Support です（L164）。
- 相手側から見たジリアン（対策。合う文だけ）:
  - R が切れてからとどめを刺すと、生き返りません（L99）。
  - 一気に倒せば、R を自分にかけられる前に倒せます（L222）。
  - サイレンスで、R をかけるのを止められます（L232）。
  - Q を付けられた相手は、味方から離れます。爆発が周りに当たるからです（L220）。
  - Q を付けられた相手は、自分のミニオンの近くで爆発させることもあります（L218）。
  - ジリアンの守りは低く、アサシンに狙われやすいです（L224）。
- **推奨アイテムの表**（文ではないので数えません。アイテムがあるかだけを DD 16.23.1 で見ました。勧めとしては使いません）:
  - Howling Abyss の表: ブーツ（Boots of Speed）、女神の涙、詰め替えポーション、アイオニア ブーツ、ラバドン デスキャップ、アークエンジェル スタッフ、ヴォイド スタッフ、ルーデン エコー、リーライ クリスタル セプター、バンシー ヴェール、ゾーニャの砂時計、体力ポーション、ソーサリー エリクサー は、DD にあります。マップ12（ハウリングアビス）で買えます。
  - Howling Abyss の表で、今は無いもの: Hextech GLP-800 と Oracle's Extract は、対応表にも DD にもありません（日本語名見つからず）。コラプト ポーションは DD にありますが、買えません（purchasable が false）。
  - SR の表（ミッド・サポート）で、今は無いもの: Warding Totem（日本語名見つからず。DD に同じ英語名は無し）。スペルシーフ エッジとフロストファング（DD にありますが、買えません。どのマップにもありません）。
  - SR の表のそのほか: Shurelya's Reverie は、対応表で シュレリアの思念（id 773069。マップ12・453）です。残りのアイテムは DD にあります。
- **Strategy の文の照合**（今の性能と合う／合わない（理由）／確かめられない）
  - 決め方: 文の仕組みが、今のチャンプのページの行で裏付けられれば「合う」です。今のページと食い違う文と、今は無いアイテムが前提の文は「合わない」です。評価・アイテム（今もあるもの）・ルーン・他チャンプ・相手の動きなど、ページで確かめられない文は「確かめられない」です。
  - 数え方: 本文の1文ずつです。冒頭の引用とアーカイブの札、見出し、Recommended Items の表は数えません。L の数字はテキストの行です。全120文です。
  - **合わない（6文。要約に使いません）**:
    - L150（1文目）「Rewind is Zilean's only ability that is insta-cast.」: 欄の詠唱時間（CAST TIME）は、W・E・R がどれも「none」です（Q だけ0.25秒）。「対象を選ばない」という意味なら、入力が「Auto」なのは W だけなので合います。（1文）
    - L206（3文）「A second choice for all the above stats is the aforementioned Athene's Unholy Grail.」「In combination with Summon Aery's shield, you will be able to heal them for a small amount.」「Despite its stats being all useful on Zilean, it may not be the best item...」: Athene's Unholy Grail（日本語名見つからず）は、対応表にも DD 16.23.1 にもありません。2・3文目も、このアイテムが前提です。（3文）
    - L210「When playing as a support, Spellthief's Edge is the best item...」: スペルシーフ エッジは、DD 16.23.1 で買えません（purchasable が false。どのマップにもありません）。（1文）
    - L212「On the other hand Spellthief's Edge can be risky...」: 同じく、スペルシーフ エッジが前提です。（1文）
  - **合う（50文）**:
    - L91（2文）「You can combine the use of Time Bomb and Rewind to place two Time Bombs on a target quickly.」「Placing the second bomb will detonate the first and stun all nearby enemies.」: W は Q の残りの CD を10秒縮めます（Q の CD は10秒以下）。2つ目でスタンする仕様と合います。DD の味方向けヒントも同じです。（2文）
    - L93「Time Warp is an effective way to enable allies to finish off enemies, or escape from a losing battle.」: E の味方の加速と、敵のスロウに合います。（1文）
    - L95「Chronoshift is a powerful deterrent to attacking your carries, but casting Chronoshift too early ... can cause the enemy to switch targets too soon...」: R は5秒で切れます。ルーンが敵に見えるかは、ページにありません。DD の味方向けヒントも同じです。（1文）
    - L99「...wait until his ultimate has faded before landing the killing blow.」: R は、5秒の間の死ぬダメージでだけ発動します。（1文）
    - L108（2文）「Placing Time Bomb on allied initiators ... is a good way to help rack up burst damage.」「Using Time Bombs on champions with invisibility ... can lead to a heavy unexpected nuke to the enemy team.」: Q は味方チャンピオンにも付きます（付く順番の表）。ステルスの味方に付いた爆弾は、敵に見えません（仕様欄）。例のチャンプの今のスキルは、このページでは確かめていません。（2文）
    - L116（1〜3・5文目）「You can combine the use of Time Bomb and Rewind...」「As this causes the first bomb to instantly explode, this is Zilean main damage combo.」「If the first bomb is enough to kill the target, both bombs will explode.」「This combo costs a lot of mana, so you may not want to use it for harassing.」: 2つ目ですぐ爆発する仕様、付いた相手が死ぬと爆発する仕様、ダメージスキルは Q だけ（トリビア）と合います。コストは、Q 2回と W で 155〜195 マナです（計算）。基本のマナは 452（成長 +50）です。（4文）
    - L118「This strategy can be a good way to damage enemy champions standing near the target before they have a chance to shield themselves from damage.」: 2つ目ですぐ爆発する仕様と合います。（1文）
    - L120（2文）「Time Bombs grant vision to allies.」「They can be used to scout unchecked bushes or over walls.」: Q は、飛ぶ間と落ちた場所の周りの視界を取ります（視界 500）。（2文）
    - L122「Lobbing bombs into bushes can surprise foes for an attack.」: 爆弾はその場に残り、入ってきたユニットに付いて、見えるようにします。（1文）
    - L124（2文）「Using bombs on your own or enemy minions, is a good way of zoning your opponent.」「If the enemy champion is melee, they have to either wait 3 seconds for the bomb to explode, or be damaged by the bomb if they choose to farm that minion.」: Q は敵と味方のミニオンにも付きます。3秒後か、付いたユニットが死ぬと爆発します。（2文）
    - L126（2・3文目）「Place a bomb on the 2nd and 3rd melee minion in your ally minion column.」「They will carry the bombs forwards for you, possibly harassing a careless opponent under their tower.」: Q は味方ミニオンにも付き、付いたまま動きます。爆発は周りの敵に当たります。（2文）
    - L128（3文目）「This strategy can also be used to create a harder to dodge stun that still deals full damage...」: どのユニットに付けても、2つ目でスタンと範囲ダメージになります。（1文）
    - L130（2文）「...use Time Bomb on a low health minion they are about to kill (smartcast helps).」「This transforms Time Bomb from a nuke with a 3-second windup to an instantaneous AoE damage nuke (without the use of Rewind).」: 付いたユニットが死ぬと、すぐ爆発します。（2文）
    - L138（1文目）「Consider enemy champions shield durations or damage reductions when casting time bomb.」: ダメージは、付いた時ではなく、爆発の時（3秒後か2つ目の時）に出ます。（1文）
    - L140（3・4文目）「The safest way to damage him with two bombs is to quickly double bomb a minion that is in the vicinity...」「This would result in the AoE damage to be that of two bombs...」: 2つ目で1つ目がすぐ爆発し、ミニオンが死ぬと2つ目も爆発します。（2文）
    - L146（2文目）「By using Rewind, Zilean can slow or boost an enemy or ally twice allowing an easy kill or escape.」: W は E の残りの CD も10秒縮めます。E の CD は15秒（ARAM 13秒）なので、すぐ2回目を使うにはスキルヘイストが要ります（W の節の計算）。（1文）
    - L148「Placing Time Warp on an initiator ... while chasing an enemy champion running away ... can allow the rest of your team to catch up...」: 味方の加速と合います。例のチャンプは確かめていません。（1文）
    - L152（2文目）「It can prolong the life span of yourself or a team member.」: R の対象は自分と味方です（「Affects: Self, Allies」）。（1文）
    - L154「You can bait low enemies to your tower by saving your Chronoshift till the last second...」: R は自分にかけられます。詠唱もありません（「none」）。（1文）
    - L156（2〜4文目）「If the enemy team focuses you, use Chronoshift on yourself of course.」「If you save it you might die and not be able to use it at all.」「The benefit is the damage and CC you have absorbed only to come back to life.」: R は自分にかけられます。死ぬダメージの前にかけておく必要があります。蘇生の時に、ほとんどのデバフが消えます（用語欄）。（3文）
    - L158（3文目）「If Zilean is out of range, he will walk towards them until he is in range and then automatically cast the spell.」: 欄の「Target out-of-range override: Walk in range of the target unit to cast」と合います。（1文）
    - L160（2文）「In teamfights, Zilean can safely Time Warp the allied ADC ... and Chronoshift the allied ADC as a type of peel...」「...however it only works on one opposing champion...」: E（射程 550）と R（射程 900）は、どちらも1体を選ぶスキルです（入力「Unit」）。（2文）
    - L164「Zilean is viable as a support, trading your early game damage spike for utility.」: 情報欄のロールは Support、目安の Utility は3です。（1文）
    - L166「Placing Time Bomb on top of another provides an AoE stun, which can be helpful during skirmishes or teamfights.」: 2つ目でスタンする仕様と合います。（1文）
    - L168「Time Warp helps a Marksman kite better.」: 味方の加速と合います。（1文）
    - L172（5文）「Zilean can actually cast more than 2 Time Bombs in a single combo, thus allowing for multiple stuns.」「This is done by having a fairly low cooldown on Rewind (... Cooldown reduction).」「Cast the first Time Bomb on the target, then immediately Rewind.」「You then wait as longs as possible to cast it again.」「This way, Rewind will have enough time to refresh, allowing you to chain one more bomb and thus one more stun.」: Q は3秒で爆発します。W は Q の CD を10秒縮めます。W の CD が短いほど、3つ目の Q を2つ目の爆発の前に付けやすくなります。ARAM の W の CD は 13/11/9/7/5秒です。爆弾の飛ぶ時間はページに無いので、W が何秒なら間に合うかは出せません。「Cooldown reduction」は古い用語です。（5文）
    - L198「Building ability power is recommended, due to the high AP ratios on the damage from Time Bomb and the revive from Chronoshift.」: Q は +90% AP、R の回復は +200% AP（ARAM は +250%）です。（1文）
    - L204「Cooldown reduction is doubly effective on Zilean, since ... it decreases the cooldown of Rewind...」: W は、Q と E の残りの CD を決まった秒数（10秒）縮めます。W 自身の CD も縮めば、W を使う回数が増えます。「Cooldown reduction」は古い用語です（今のスキルヘイストのこと（推測））。（1文）
    - L218「When caught by Time Bomb, you can force him to push the lane by intentionally damaging your minions with the explosion.」: 爆発は、付いた相手の周りの（ジリアンから見た）敵に当たります。相手のミニオンも含みます。（1文）
    - L220「Remember to stay away from your allies when he uses his Time Bomb on you so you won't unintentionally damage them.」: 爆発の半径は350です。（1文）
    - L222（1文目）「Ideally you should attempt to take Zilean down quickly with enough burst power to prevent him from making use of Chronoshift.」: R は自分にかけられます。死ぬダメージの前にかける必要があります。（1文）
    - L224（2文目）「However, his low natural defenses make him a good target for assassins.」: 情報欄の Toughness は1です。（1文）
    - L232（2文目）「...you can try to silence Zilean when he is about to cast Chronoshift on one of his allies or kill him before he can use it on himself.」: サイレンスは、スキルを封じる行動妨害です（用語欄）。（1文）
  - **確かめられない（64文）**:
    - L101（2文）「Zilean is fragile if a team focuses on him, but otherwise he's very difficult to kill.」「Commit to killing him as a team.」: 評価と、相手側の助言です。情報欄の Toughness 1 は、前半と同じ向きです。（2文）
    - L110（3文）ザックのパッシブ（Cell Division）の話: ザックのスキルは、このページにありません。（3文）
    - L112「Placing a Time Bomb on an ally as they teleport (Shen, Pantheon, Nocturne, etc.) may help you get an assist.」: 他チャンプのスキルと、アシストの扱いは、このページにありません。（1文）
    - L114「Placing a Time Bomb on an enemy as they teleport may also get you a kill...」: 相手の動きの予想です。（1文）
    - L116（4文目）「This can be very effective for farming and pushing.」: 評価です。（1文）
    - L126（1文目）「When sieging an enemy turret, have your allied champions clear the enemy minion wave.」: 立ち回りの助言です。（1文）
    - L128（1・2文目）「...he can insta-clear all 6...」「Q > W > Q combo on a caster minion will clear the entire wave.」: ミニオンの体力は、このページにありません。（2文）
    - L132（3文）シンドラの Force of Will と組み合わせる話: シンドラのスキルは、このページにありません。（3文）
    - L134「Placing Time Bomb on a minion and then having an ally use a knockback ability on the minion (such as Headbutt or Buster Shot)...」: アリスターとトリスターナのスキルは、このページにありません。（1文）
    - L136（3文）ペット（エリスの子グモ、マルザハールのヴォイドリング）に付ける話: 付く順番の表にペットは無く、他チャンプのスキルも、このページにありません。（3文）
    - L138（2〜5文目）イレリアの Defiant Dance の例: イレリアのスキルは、このページにありません。5文目で、Strategy 自身が V9.3 の後は古いと書いています。（4文）
    - L140（1・2・5文目）リー・シンの Safeguard の例と「However, this is very difficult to pull off and requires you to have high AP.」: 他チャンプのスキルと評価です。（3文）
    - L142「This same technique can be used to harass them under their own tower without taking tower hits as well.」: 仕様欄には「付いた瞬間の 0 の proc ダメージがタワーの狙いを引く」とあります。ミニオンに付けた爆発の後に、タワーに狙われるかは書かれていません。（1文）
    - L144「Use Time Warp to get back to lane faster.」: E を自分にかけられるかは、ページに明記がありません。（1文）
    - L146（1文目）「Time Warp is an effective way to enable allies/yourself to finish off enemies, engage enemies, or escape from a losing battle.」: 味方の部分は合います。「yourself」（自分にかける）は、ページで確かめられません。（1文）
    - L150（2文目）「Casting another ability then Rewind in a quick sequence may end up the Rewind being cast earlier...」: 入力の順番の仕様は、ページにありません（Q の詠唱は0.25秒、W は「none」）。（1文）
    - L152（1文目）「Use Chronoshift strategically for maximum effect.」: 一般論です。（1文）
    - L156（1文目）「Typically it is better to save Chronoshift for an AD carry or tanky DPS...」: 判断の助言です。（1文）
    - L158（1・2文目）乱戦で R の相手を選びにくい話と、味方の顔のアイコン（画面左上）に使う話: 画面の操作は、ページにありません。許容半径175（V14.20）はあります。（2文）
    - L162「Zilean's greatest potential is unleashed around mid to late game...」: 評価です。（1文）
    - L170（2文）「Time Bomb is a great spam.」「A Marksman can kill enemies easily when their health bar was halved thanks to spamming Time Bomb beforehand.」: 評価です。（2文）
    - L174（2文）「...it's not adviseable to upgrade Rewind first instead of Time Bomb...」「Also, his early limited mana access won't allow a large use of this combo.」: スキルを上げる順番の助言と、評価です（W はレベル1で覚えられません）。（2文）
    - L180「Summon Aery allows Zilean to shield his allies when casting Time Warp on them and when Chronoshift revives them.」: エアリー召喚の効果は、このページにありません。（1文）
    - L182「Celerity boosts the effectiveness of Time Warp when casted on yourself.」: 追い風の効果と、E を自分にかけられるかは、ページにありません。（1文）
    - L184「Gathering Storm benefits both Time Bomb and Chronoshift greatly, as both abilities have high AP scalings.」: 強まる嵐の効果は、ページにありません。AP 係数が高い点（Q 90%、R 200%）は合います。（1文）
    - L188「Cheap Shot can be proc'ed easily with Zilean after a single Time Bomb stun or Time Warp.」: 追い打ちの条件は、ページにありません。仕様欄には「Q が付いた瞬間の 0 の proc ダメージでは、追い打ちは発動しない」とあります。（1文）
    - L192「Font of Life allows allies to heal off of enemies stunned/slowed by Time Bomb and Time Warp, respectively.」: 生命の泉の効果は、ページにありません。（1文）
    - L194（2文）「Revitalize can boost the healing of Chronoshift.」「Additionally, the rune will always grant the 15% bonus heal given the nature of Chronoshift.」: 生気付与の効果は、ページにありません。（2文）
    - L200（3文）「Since all of Zilean's abilities are spammable but mana-heavy...」「To aid this, purchase Tear of the Goddess ... which can be later upgraded into an Archangel's Staff.」「For support builds, ... this is essentialy the only offensive item a support Zilean would need.」: 評価とアイテムです。女神の涙とアークエンジェル スタッフは、今もあります。勧めとしては使いません。R は CD 120/90/60秒で、「spammable」ではありません。（3文）
    - L202「Luden's Echo can be a decent item on him...」: アイテムです。ルーデン エコーは今もあります。（1文）
    - L208「Void Staff will greatly increase your burst damage.」: アイテムです。ヴォイド スタッフは今もあります。（1文）
    - L216（3文）「Zilean's early harassment power can be mitigated by sending a tanky or healing champion to lane against him.」「You are more likely to win a battle of attrition due to his high early mana costs.」「Champions with the ability to silence also have an upper hand on Zilean due to his low defense stats」: SR のレーンの話と、評価です。（3文）
    - L222（2文目）「If this proves impossible, consider that you may need to focus on which of Zilean's allies you can kill the fastest...」: 相手側の判断です。（1文）
    - L224（1文目）「Zilean's mobility with Time Warp makes it difficult to finish him off without a well-orchestrated ambush...」: E を自分にかけられるかは、ページに明記がありません。情報欄の Mobility は2です。（1文）
    - L226（2文）「Time Warp is one of the strongest movement speed reduction abilities in the game.」「Boots of Swiftness reduces its effectiveness.」: 他チャンプとの比べと、アイテム（スイフトネス ブーツ。今もあります）です。用語欄には「スロウの強さは、スロウ耐性で弱まる」とあります。（2文）
    - L228（2文）「Zilean cannot usually afford to increase his ability power by late game...」「Attempting to kill Zilean during the laning phase should be a very low priority compared to farming minions.」: SR の評価です。（2文）
    - L230「Chronoshift is less useful versus teams with high sustained damage combined with crowd control like Kassadin and Jax.」: 評価と他チャンプ（カサディン、ジャックス）です。（1文）
    - L232（1文目）「Zilean is heavily susceptible to silence effects.」: 評価です。（1文）
    - L234（3文）ヘクスドリンカーとゾーニャの砂時計の話: アイテムです（どちらも今もあります）。用語欄には「魔法ダメージは、ヘクスドリンカーの Lifeline を発動させる」とあります。（3文）
  - 件数: 合う 50、合わない 6、確かめられない 64（計120文）。

#### wiki: DD との違い
- W の射程: DD は600です。wiki には射程の欄がありません（入力「Auto」、対象「Self」）。
- 攻撃力の成長: wiki は +3 です。DD（`champion.json` 16.23.1 の `attackdamageperlevel`。en_US・ja_JP とも）は0です。digest（`SP\digest\dd\Zilean.md`）には基本ステータスが無いので、champion.json で比べました。
- 基本ステータスのほかの値: 一致します（体力 574/+96、マナ 452/+50、体力回復 5.5/+0.5、マナ回復 11.35/+0.8、物理防御 24/+5、魔法防御 30/+1.3、攻撃力 52、移動速度 335、射程 550、攻撃速度 0.658/+2.13%）。
- E の対象: DD は「対象ユニット」です。wiki は「the target champion」で、チャンピオンだけです（V0.9.22.15 で、ミニオンとモンスターを外しました）。
- モードの値: DD の CD は SR の値です。ARAM（メイヘムも）では、W が 13/11/9/7/5秒（DD は 14/12/10/8/6）、E が13秒（DD は15）です。DD に数値が無い P の CD（SR 120秒）は ARAM で90秒です。R の回復の AP 係数（SR +200%）は、ARAM で +250% です。
- 説明の細かさ（食い違いではありません）:
  - DD の W は、縮める秒数（10秒）と、使える条件（Q か E が CD 中）を書いていません。R の CD を縮めないことも書いていません。
  - DD の Q は、付く順番を「チャンピオン優先」とだけ書いています。wiki では、爆弾をすでに持つユニットが最優先です。その後、敵チャンピオン → 味方チャンピオン → 敵ミニオン → 味方ミニオン の順です。
  - DD の R は、「体力がゼロになった瞬間、過去へ遡らせて復活させる」です。wiki では、3秒の蘇生状態の後に、回復して生き返ります。DD は3秒と回復量を書いていません。
  - DD の P は、詠唱（0.5秒＋1.2秒）・中断の条件・15% の下限を書いていません。
- 一致したもの: Q の CD 10/9.5/9/8.5/8・射程 900・コスト 60/65/70/75/80・3秒で爆発・2つ目でスタン。W の CD 14/12/10/8/6・コスト 35。E の CD 15・射程 550・コスト 50。R の CD 120/90/60・射程 900・コスト 125/150/175。
- DD のヒント: 味方向け（Q → W → Q、E で味方を速くする、R を早くかけすぎない）と敵向け（R が切れてからとどめ、集中して倒す）は、Strategy の L91・L93・L95・L99・L101 と同じ中身です。今の wiki の値とは食い違いません。

#### 取得できなかった項目（wiki・ジリアン）
- Q の爆弾の飛ぶ時間・速さ: 見つからず。V5.4 に「fixed travel time」とあるだけで、秒の値はありません。
- E を自分にかけられるか: ページに明記なし（対象の欄は「Enemies, Allies」。R は「Self, Allies」）。Strategy の L144・L146・L182・L224 は、自分にかけられる前提です。
- R のルーンが敵に見えるか: 見つからず。
- P の ARAM・メイヘムでの経験値の量: 違いの記載なし（ARAM の違いは CD 90秒だけ）。
- 食い違いの版: 次の5つは、今の値に変わった版が見つかりません。
  - Q のコスト: V5.4 の 60/70/80/90/100 → 今 60/65/70/75/80。
  - P の射程: V5.21 の 1000 → 今 875。
  - 物理防御: V7.22 の 28 → 今 24。
  - P の戦闘の条件: V5.21 は「he or his target」 → 今はジリアンだけ。
  - R のサモナースペル: V10.5「no longer go on cooldown」 → 今は発動時に3秒の CD。
- W の「レベル1で覚えられない」: V1.0.0.139 と V26.08 の2回載っています。間で元に戻った版は見つかりません。
- 攻撃力の成長（wiki +3、DD 0）のどちらが正しいか: 見つからず。
- 1か所だけの値: W の10秒。R の蘇生3秒。Q の半径 350・当たり 140・視界 500。P の射程 875、詠唱 0.5秒・1.2秒、中断の CD（10秒・1秒・2秒）。ARAM の違い（P・W・E・R）。
- Swiftplay の違い: 記載なし（Special statistics の Swiftplay のタブは空です。スキルの欄にもありません）。
- ARAM: Mayhem の記載: 無し。
- Strategy の最終編集日: テキストに無し（HTML のフッターで見つけました）。
- Strategy の推奨アイテムのうち、今は無いもの: Warding Totem・Hextech GLP-800・Oracle's Extract（日本語名見つからず）。スペルシーフ エッジ・フロストファング・コラプト ポーション（DD にありますが、買えません）。

### あなたの試合: ジリアン（`user_w35.py`）

- 入力
  - processed（12/2 12:08 の build_dataset。468試合）: SR は 12/02 11:57 開始の試合まで、メイヘムは 12/02 00:47 開始の試合まで。
  - processed に無い LCU の試合: なし（12/2 の fetch_lcu は、LoL クライアントが起動していなかったので回していない）
  - あなたのメイヘム（リメイクを除く）: 124試合。
- 勝率は Wilson の95%区間。10試合未満は（参考）。リメイク・Bot・練習・チュートリアルは勝率から除く。
- LCU の試合は、味方への回復・シールドと死亡時間が0、ポジションと challenges の列が空（CLAUDE.md）。ダメージ比率・被ダメ＋軽減の比率・KP は計算した値（dmg_share・tank_share・kp_calc）。
- **ほかのプレイヤーの節は、集計だけ**です（シートにも集計だけを書く。試合ごとの日時・相手の名前は書かない）。

#### ジリアンを使った試合（全キュー。リメイク等も表に残す）
- 0試合（全キュー）

#### メイヘムの同じ試合の同クラスとの比べ（あなたの試合）
- メイヘムで使った試合なし

#### メイヘムで、あなた以外のジリアン（あなたを除く両チーム。リメイクを除いた試合。集計だけ）
- （公開するメタメモでは、相手・味方にいたときのあなたのチームの勝敗と、3人未満の体の内訳・範囲・ビルド・オーグメントは載せていない。シートの担当メモ 6章と同じ決まり。数え方は第34波と同じ）
- **人数と平均**: 6人。ダメージ比率の平均 **20.6%**、被ダメ＋軽減の比率の平均 9.6%（第34波と同じ定義）。
- 内訳: 味方 1人・相手 5人。
- ダメージ比率の範囲: 14.8%〜33.3%（中央値 18.8%）。
- そのジリアンたちの K/D/A の平均: 8.5 / 6.7 / 28.7、デス/10分の平均 3.10。
- 最終ビルドに入っていた人数（6人中。多い順の上位12。消耗品・靴も数えた）: コズミック ドライブ 4人、ルーデン エコー 4人、アイオニア ブーツ 3人、ラバドン デスキャップ 3人、ソーサラー シューズ 3人、ホライゾン フォーカス 1人、クリプトブルーム 1人、黒炎のトーチ 1人、セラフ エンブレイス 1人、ストームサージ 1人、シャドウフレイム 1人、詰め替えポーション 1人
- うち、心の鋼 0人・ワーモグ アーマー 0人。
- オーグメントを選んでいた人数（6人中。多い順の上位12。勝率は出さない）: 徹頭徹尾 1人、パンとジャム 1人、大急ぎ 1人、魔帝 1人、ホームガード 1人、貪欲な束縛 1人、力の追求 1人、ジュエル ガントレット 1人、至高の発明家 1人、ストームサージ アップグレード 1人、再帰 1人、文武両道 1人

#### ジリアンに倒されたデス（deaths の killer がジリアン）
- 全キュー 11回、うちメイヘム 10回（processed の deaths.csv と、タイムラインのある LCU の試合）。キュー別: メイヘム 10回、ドラフト 1回

#### 所持
- 所持（`champions_minimal` の ownership.owned。12/02 12:05 の取得）。購入日時 2026-10-12 21:27

### 選択画面の扱いと第34波の点（共通の担当メモ `brief\ctx\_common_w35.md` の行）
- 選択画面の決まり（[遠隔シート](../common/cheatsheet_ranged_26.23.md) 3-1）・買う判断・ビルドの決まりは、引用だけで、変えていません。

| 体 | 届け方（遠隔シート） | arammayhem（データ日 11/29） | 遠隔シート 3-1（11/23） | 攻略シート 6章（11/18） | デッキと値段 | 第34波の点 | ほかのプレイヤー（あなたの試合） |
|---|---|---|---|---|---|---|---|
| ジリアン（`zilean`） | 遠隔・スキル型 | #49 A・52.45%・ピック率 4.56%（Rank Δ ▼1） | 「交換（好みに合わない）」の行に「ジリアン（#46 A）」（同じ行） | 「55（B・52.21%）／ジリアン／—／交換（支援役（マルチタスク））／…／ルーデン エコー → シャドウフレイム → ラバドン デスキャップ」 | 所持（値段 675 BE / 585 RP） | TF・アーリ型の6つ（B）: **6/6**（満たさない: なし）／ケイトリン・アッシュの6つ（A）: 2/6（満たさない: T1・T3・T5・T6） | **人数と平均**: 6人。ダメージ比率の平均 **20.6%**、被ダメ＋軽減の比率の平均 9.6%（第34波と同じ定義）。 |

- **ジリアン**: 今は **A #49**。3-1 では「**交換（好みに合わない）**」（支援役。攻略シート 6章では「交換（支援役（マルチタスク））」）。第34波では、TF・アーリ型の6つを全部満たしたが、この理由で候補に入れていない。**決まりは変えない**（取るかは、あなたが決める）。

### 取得できなかった項目（第35波・ジリアン）
- arammayhem: 試合数・地域・ランク帯（どのページにも書かれていない）。コアと完成品の表のパッチ（ページに書かれていない。第26〜31波では 26.22 の値のままとみていた）。靴とスタートの表のパッチ。
- オーグメントの効果のうち、上の表で「見つからず」の行。説明文が途中で切れているもの（「the required number of」など）は、サイトの表示のまま。
- wiki で読めなかった値は、上の wiki の節の「取得できなかった項目」にあります。

## 取得の不具合と直し方（第35波）
- arammayhem のオーグメントのページの URL は、名前のケバブ（例: jeweled-bracelet）とは限りませんでした（スタックサウルス・レックスは `stackosaurusrex`。ビルドのページのリンクで確かめて取り直した）。
- オーグメントのページの名前の前に「NEW」が付くもの（スライムタイム）で、名前とレア度が1つずれていました。`aug_w35.py` で「NEW」を外すように直しました（第30波の扱いと同じ）。
- `user_w35.py` の作りかけで、ほかのプレイヤーの勝敗の列名が重なる不具合と、デス/10分の列が participants に無い不具合を直しました（出力には影響なし。直した後に回した）。
- wiki の読み取りの一部（ジリアンなど）に、「ARAM の違いは、メイヘムでもそのまま効く」という書き方があります。これは、wiki の「メイヘムは ARAM の調整を引き継ぐ」という記述からの読みです。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとされるため、シートでは「メイヘムにもかかるかは確かではない」と書きました（上の wiki の節は、エージェントの読み取りのまま）。
- 12/2 15:4x に、利用の上限で、wiki の読み取りのエージェント5つ（スウェイン・ドレイヴン・ビクター・グレイブス・ヴェイン）と書き手2つが途中で止まりました。15:50 のリセットの後、止まったところから続けさせました。スウェイン・ドレイヴン・ビクターの読み取りは、止まる前にファイルを書き終えていて（5つの節がそろっていた）、そのまま使いました（最後の自己確認は済んでいない）。
