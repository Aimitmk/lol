# メタメモ（カイ＝サのメイヘム用シート。第35波）

作成日: 2026-12-02

| 項目 | 内容 |
|---|---|
| 目的 | 12/2 の依頼「ブランドとスレッシュとオレリアン・ソルとジリアンとソナとビクターとルシアンとグレイブスとコーキとドレイヴンとヴェインとジンとカイ＝サとスウェインとのmd fileが欲しい」への調査です。12/2 のあなたの回答で、14体ともメイヘム用の1枚だけを作りました（読み手はあなた）。このファイルはカイ＝サの分です |
| シート | [カイ＝サ（メイヘム用）](../mayhem/cheatsheet_kaisa_mayhem_26.23.md) |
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
| 2026-12-02 13:11:25 | https://arammayhem.com/build/kaisa/ | 200 517,703 |
| 2026-12-02 13:12:20 | https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem?action=raw | 200 68,323 |
| 2026-12-02 13:12:23 | https://wiki.leagueoflegends.com/en-us/Module:ChampionData/data?action=raw | 200 392,299 |
| 2026-12-02 13:12:26 | https://wiki.leagueoflegends.com/en-us/Module:MapChanges/data/aram?action=raw | 200 18,232 |
| 2026-12-02 14:53:40 | https://arammayhem.com/tier-list/ | 200 255,514 |
| 2026-12-02 14:55:57 | https://wiki.leagueoflegends.com/en-us/Kai%27Sa | 200 864,947 |
| 2026-12-02 14:56:00 | https://wiki.leagueoflegends.com/en-us/Kai%27Sa/Patch_history | 200 382,220 |
| 2026-12-02 14:56:02 | https://wiki.leagueoflegends.com/en-us/Kai%27Sa/Strategy | 200 142,055 |
| 2026-12-02 15:06:59 | https://arammayhem.com/augments/hextech-soul/ | 200 107,225 |

- 読み取り（第33・34波のスクリプトを、このセッションの作業フォルダに写して使った）
  - arammayhem のビルド: `aram_only.py`（中身は `sites_parse.aram()`）。オーグメント・コンボ欄・スキル・スタート・靴・コア・完成品。
  - arammayhem のオーグメントの説明文: `aug_w35.py`（新しく書いた。「← Back to Augments 名前 レア度 説明 Last updated」の並び）。
  - wiki: `wiki_text.py` で本文をテキストにし、1体に1つのエージェントが読んだ（指示書 `wiki_brief_w35.md`。WebFetch は使っていない）。
  - メイヘムの調整: `mayhem_overrides.py`（ARAM: Mayhem のページの List of mode overrides と、Module:ChampionData の aram の値）。
  - Data Dragon: 第24波の DD のまとめ（16.23.1。`digest\dd\Kaisa.md`・`_items.md`）。
  - あなたの試合: `user_w35.py`（user_w30.py を14体に広げた）。ほかのプレイヤーは、リメイクを除いたあなたのメイヘムの試合で数えた（第34波と同じ定義）。processed だけで第34波のシートの値（ほかのプレイヤーの人数・平均、スレッシュ・スウェインのあなたの値）が出ることを、自己テストで確かめた（`digest\user\_selftest.md`）。

## 結果（第35波）

### arammayhem: ティアリスト（データ日の確かめ）
- 12/2 14:53 の取り直し: 「Updated for Patch 26.23 · Data updated: 2026-11-29」。第34波の取得（13:03）の見出しも「Updated for Patch 26.23 · Data updated: 2026-11-29」で、同じでした。
- カイ＝サ（Kai'Sa）: Tier A・順位の動き▲1・勝率 48.79%・クラス Marksman（ティアリストのページ）

### arammayhem: カイ＝サ（26.23・データ日 2026-11-29。スクリプトで取得）
- **見出し**: A・#41（Rank Δ ▲1）・勝率 48.79%・ピック率 14.44%
- **オーグメント**（ページ上の評価・順位 / 全体の評価・順位 / 出現率）
  - プリズム: エウレカ S-#5 / S#13 / 10.37%、初志貫徹 S#3 / S#10 / 10.07%、無限再帰 S#2 / S#6 / 4.85%、クエスト: ウーグレット ウィッチキャップ A+#11 / S-#26 / 4.74%、ジャイアント スレイヤー A+#10 / S-#25 / 3.80%、狂気の化学者 S-#6 / S-#16 / 3.64%
  - ゴールド: エーテル武器 S-#10 / S-#17 / 20.47%、ブンブン！ S#2 / S+#2 / 11.34%、ストームサージ アップグレード A+#16 / A+#36 / 7.67%、縮小エンジン S-#6 / S#9 / 7.24%、再帰 S-#7 / S#11 / 6.37%、運命の武器 S+#1 / S+#1 / 6.36%
  - シルバー: 狂信的 S-#5 / A+#32 / 9.48%、変力装置 S-#6 / A+#34 / 8.10%、魔法的思考 A#16 / A#52 / 5.72%、純粋なるキャスター A+#11 / A+#41 / 5.65%、ツインファイア A+#12 / A#47 / 5.32%、ヘクステック ソウル B+#25 / B+#89 / 4.13%
- **コンボ欄**（1件。説明は英語の原文）: Ethereal Weapon（S・Strong）「Tech」
- **スキル**（最大にする順。ピック率 / 勝率）: Q＞E＞W 35.14% / 48.28%、Q＞W＞E 24.64% / 48.29%、W＞Q＞E 14.14% / 48.66%
- **スタート**（ピック率 / 勝率）: ルビー クリスタル → シーン 1.36% / 50.86%、ダガー → エーテル ウィスプ 1.40% / 50.71%、女神の涙 → ガーディアン ブレード 2.52% / 49.62%、ヘクステック オルタネーター 1.53% / 49.48%、ロスト チャプター 21.21% / 48.92%
- **靴**: ソーサラー シューズ 18.77% / 47.50%、バーサーカー ブーツ 13.80% / 44.40%、スイフトネス ブーツ 0.29% / 48.70%
- **コア上位5**: クラーケン スレイヤー → ルインドキング ブレード → グインソー レイジブレード（2.93% / 48.74%）、ルーデン エコー → ホライゾン フォーカス → シャドウフレイム（1.92% / 45.31%）、ルーデン エコー → 黄昏と暁 → シャドウフレイム（1.83% / 48.36%）、スタティック シヴ → グインソー レイジブレード → ナッシャー トゥース（1.79% / 50.72%）、クラーケン スレイヤー → グインソー レイジブレード → ルインドキング ブレード（1.62% / 48.64%）
- **完成品の上位5**: スタティック シヴ（40.35% / 49.40%）、グインソー レイジブレード（39.95% / 48.17%）、黄昏と暁（38.77% / 49.62%）、クラーケン スレイヤー（33.79% / 47.78%）、ルインドキング ブレード（33.69% / 47.46%）
- **ページの履歴**（Stats history のスナップショット。日付はスナップショットの日。48件のうち 11/10 以降）

| スナップショット | パッチ | Tier・順位 | 勝率 | ピック率 |
|---|---|---|---|---|
| 2026-11-10 | 26.22 | A・#44 | 48.65% | 13.54% |
| 2026-11-12 | 26.22 | A・#47 | 48.61% | 13.54% |
| 2026-11-13 | 26.22 | A・#45 | 48.59% | 13.56% |
| 2026-11-14 | 26.22 | A・#48 | 48.57% | 13.58% |
| 2026-11-15 | 26.22 | A・#48 | 48.54% | 13.60% |
| 2026-11-16 | 26.22 | A・#48 | 48.54% | 13.60% |
| 2026-11-17 | 26.22 | A・#47 | 48.53% | 13.59% |
| 2026-11-18 | 26.22 | A・#49 | 48.53% | 13.57% |
| 2026-11-19 | 26.22 | A・#49 | 48.53% | 13.55% |
| 2026-11-20 | 26.22 | A・#34 | 49.02% | 13.28% |
| 2026-11-21 | 26.23 | A・#47 | 48.60% | 14.93% |
| 2026-11-23 | 26.23 | A・#47 | 48.53% | 15.32% |
| 2026-11-24 | 26.23 | A・#49 | 48.49% | 15.51% |
| 2026-11-25 | 26.23 | A・#48 | 48.54% | 15.35% |
| 2026-11-27 | 26.23 | A・#45 | 48.66% | 14.88% |
| 2026-11-28 | 26.23 | A・#44 | 48.70% | 14.72% |
| 2026-11-29 | 26.23 | A・#42 | 48.74% | 14.57% |
| 2026-11-30 | 26.23 | A・#41 | 48.79% | 14.44% |
- スナップショットの日付は、データ日の翌日とみられます（第30波と同じ見方。推測）。

### arammayhem: オーグメントの効果（カイ＝サのページに出た18個）
- 出どころ: 第35波（今回取った説明文）、第34波（オーグメントの8ページ。12/2 13時台）、第30波（12ページ。11/30）、第3波（[メタメモ](meta_notes_26.23.md)の「### オーグメントの効果（arammayhem の説明文）」。全体の Tier・順位は 11/19 時点）。どれも英語の説明文のまま（第3波の表は、その表の書き方のまま）。
- オーグメントの勝率は載せない（Riot の開発者ポリシー）。

| レア度 | 日本語名 | 英語名 | ページ上の評価・順位 / 全体の評価・順位 / 出現率 | 説明文（出どころ） |
|---|---|---|---|---|
| プリズム | エウレカ | Eureka | S-#5 / S#13 / 10.37% | 第3波の表（下） |
| プリズム | 初志貫徹 | Back To Basics | S#3 / S#10 / 10.07% | 第3波の表（下） |
| プリズム | 無限再帰 | Infinite Recursion | S#2 / S#6 / 4.85% | 第3波の表（下） |
| プリズム | クエスト: ウーグレット ウィッチキャップ | Quest: Wooglet's Witchcap | A+#11 / S-#26 / 4.74% | 第3波の表（下） |
| プリズム | ジャイアント スレイヤー | Giant Slayer | A+#10 / S-#25 / 3.8% | Become tiny, reducing your size by 75% and gaining 30% bonus movement speed. Additionally, deal 10;15;25;30 bonus damage against enemy champions with greater size than you.（第34波。更新 Nov 30, 2026） |
| プリズム | 狂気の化学者 | Mad Scientist | S-#6 / S-#16 / 3.64% | 第3波の表（下） |
| ゴールド | エーテル武器 | Ethereal Weapon | S-#10 / S-#17 / 20.47% | 第3波の表（下） |
| ゴールド | ブンブン！ | BEES!!! | S#2 / S+#2 / 11.34% | 第3波の表（下） |
| ゴールド | ストームサージ アップグレード | Upgrade Stormsurge | A+#16 / A+#36 / 7.67% | When Stormsurge applies Squall, it now detonates in an area, dealing additional damage and marking enemies with a secondary Squall.（第34波。更新 Nov 30, 2026） |
| ゴールド | 縮小エンジン | Shrink Engine | S-#6 / S#9 / 7.24% | 第3波の表（下） |
| ゴールド | 再帰 | Recursion | S-#7 / S#11 / 6.37% | 第3波の表（下） |
| ゴールド | 運命の武器 | Weapon of Destiny | S+#1 / S+#1 / 6.36% | 第3波の表（下） |
| シルバー | 狂信的 | Zealot | S-#5 / A+#32 / 9.48% | 第3波の表（下） |
| シルバー | 変力装置 | ADAPt | S-#6 / A+#34 / 8.1% | 第3波の表（下） |
| シルバー | 魔法的思考 | Witchful Thinking | A#16 / A#52 / 5.72% | Grants 20 to 80 ability power.（第30波。更新 Nov 29, 2026） |
| シルバー | 純粋なるキャスター | Purist - Caster | A+#11 / A+#41 / 5.65% | 第3波の表（下） |
| シルバー | ツインファイア | Twin Fire | A+#12 / A#47 / 5.32% | 第3波の表（下） |
| シルバー | ヘクステック ソウル | Hextech Soul | B+#25 / B+#89 / 4.13% | Grants the Hextech Dragon Soul, or a different Dragon Soul if you aleady have it.（第35波。サイトの全体 B+ #146・ピック率 15.10%・更新 Nov 30, 2026） |

**第3波の表から写した行**（行をそのまま。全体の Tier・順位は 11/19 時点）

| 日本語名 | 英語名 | レア度 | 全体 Tier・順位 | 効果（原文） | 変更 |
|---|---|---|---|---|---|
| エウレカ | Eureka | プリズム | S #15 | Gain ability haste equal to 30% AP. |  |
| 初志貫徹 | Back To Basics | プリズム | S #16 | Your champion abilities deal 35% increased damage and you gain 70 ability haste and 35% increased healing and shielding from all sources, but your ultimate ability is permanently sealed. |  |
| 無限再帰 | Infinite Recursion | プリズム | S #7 | Gain 60 ability haste, increased by 3 each time you score a champion takedown. |  |
| ウーグレット ウィッチキャップ | Quest: Wooglet's Witchcap | プリズム | S- #39 | Gain a Needlessly Large Rod. Quest: Obtain Rabadon's Deathcap and Zhonya's Hourglass. Reward: Upon completing your Quest, convert the items you obtained for the quest into Wooglet's Witchcap. |  |
| 狂気の化学者 | Mad Scientist | プリズム | S #18 | Upon acquiring this augment and each time you respawn, gain either 30% adaptive force, 20% bonus health, and 40% increased size or 70 ability haste, 40% bonus movement speed, and 40% reduced size. |  |
| エーテル武器 | Ethereal Weapon | ゴールド | S #19 | Your abilities apply on-hit effects (1 second cooldown per target). |  |
| ブンブン！ | BEES!!! | ゴールド | S+ #2 | Your abilities occasionally fling an exploding beehive at your enemies that deals damage, slows, and applies On-Hit effects. | 26.22 弱体化 |
| 縮小エンジン | Shrink Engine | ゴールド | S #11 | Scoring a champion takedown generates a stack, stacking infinitely. For each stack, gain 10 ability haste and 2% bonus movement speed, and reduce your size by 4%. Lose 65% of stacks on death. Size reduction is capped at 80% (20 stacks). |  |
| 再帰 | Recursion | ゴールド | S #10 | Grants 60 ability haste. |  |
| 運命の武器 | Weapon of Destiny | ゴールド | S+ #1 | The first Legendary Item you buy gets stronger stats with every takedown. | 26.22 弱体化 |
| 狂信的 | Zealot | シルバー | S- #38 | Gain 35% (+ 5% per 100 AP) bonus attack speed and 25% (+ 5% per 100 AP) critical strike chance. |  |
| 変力装置 | ADAPt | シルバー | A+ #48 | Convert all of your bonus attack damage into ability power at a rate of 1 ability power per 0.6 bonus attack damage. Additionally, increase your ability power by 15%. |  |
| 純粋なるキャスター | Purist - Caster | シルバー | A+ #62 | Convert all of your bonus attack speed into ability haste at a rate of 0.65 ability haste per 1% bonus attack speed. Additionally, your abilities' total cooldowns are reduced by 10%. |  |
| ツインファイア | Twin Fire | シルバー | A+ #64 | Damaging abilities launch 1 (+ 1 per 33.33% critical strike chance) firecracker missiles at the target that each deal 10 to 30 (+ 7% bonus AD) (+ 7% AP) magic damage (5 second cooldown). Additionally, gain 25% critical strike chance. |  |

### arammayhem: コンボ欄
- Ethereal Weapon（S・Strong）: 「Tech」

### メイヘムの調整（wiki。第34波の保存（12/2 13:12）を使い回した）
- 出典: [ARAM: Mayhem](https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem) の「List of mode overrides」と、Module:ChampionData の aram の値（`mayhem_overrides.py`）。
- メイヘムの調整＝ARAM の調整に、メイヘムの上乗せを重ねたもの。メイヘムの表の「changed to X from Y」の Y は ARAM の値（X がメイヘムでの値）。

| チャンプ | ARAM の調整（Module の aram） | メイヘムの表（原文） | wiki の Last changed（Module） |
|---|---|---|---|
| カイ＝サ（Kai'Sa） | 攻撃速度 +2.5%、与えるダメージ ±0%、受けるダメージ −10% | 全般: Special modifiers * Damage received changed to 0% from -10%. | V26.16 |
- wiki のページの編集者の注記（原文）: 「In the table below, assume the fork date of the in-game table to be 25.17, per the latest observations」。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとみられ、今の ARAM の値と同じとは限りません（第30波と同じ）。
- 同じページの「Health relic」の行（原文の要約）: 範囲の回復は、減った体力の22%（通常は16%）。マナの回復も、減ったマナの22%（通常は16%）（第30波と同じ）。

### wiki: ARAM の調整の元のデータ（Module:MapChanges/data/aram。第34波の保存）
```
["Kai'Sa Q"] = [=[
    * Bonus AD ratio changed to {{as|65% '''bonus''' AD}}.
    ]=],
```

### Data Dragon 16.23.1: スキル説明とヒント（第24波の DD のまとめ）

#### カイ＝サ（Kai'Sa・id Kaisa・key 145）

- 称号: 虚無を知る娘 / タグ: Marksman, Mage / 難易度: 6 / リソース: マナ
- P ヴォイドスキン（Second Skin）: カイ＝サの通常攻撃はプラズマスタックを付与し、スタック数に応じて与える追加魔法ダメージが増加していく。味方の移動不能効果もプラズマスタックを付与する。さらに、アイテム購入によってアルティメット以外のスキルがアップグレードされる。
- Q イカシアの雨（Icathian Rain）: CD 10/9/8/7/6 / 射程 600 / コスト 55 / 多数のミサイルを乱射する。ミサイルは周囲の敵を追尾する。 共生兵器: 「イカシアの雨」がアップグレードされて、ミサイル数が増加する。
- W ヴォイドシーカー（Void Seeker）: CD 20/18.5/17/15.5/14 / 射程 3000 / コスト 55/60/65/70/75 / 遠距離ミサイルを発射して、命中した敵にプラズマスタックを付与する。 共生兵器: 「ヴォイドシーカー」がアップグレードされて、付与するスタック数が増加し、チャンピオンに当たるとクールダウンが短縮されるようになる。
- E スーパーチャージ（Supercharge）: CD 16/14.5/13/11.5/10 / 射程 （使わない: DD の値が 1） / コスト 30 / 一時的に移動速度が増加し、その後攻撃速度が増加する。 共生兵器: 「スーパーチャージ」がアップグレードされて、一時的にインビジブル状態を獲得できるようになる。
- R キラーヴォイド（Killer Instinct）: CD 130/100/70 / 射程 2000/2500/3000 / コスト 100 / 敵チャンピオンの近くまでダッシュする。
- allytips（味方向け）:
  - 孤立しているキャリーを捕まえて「イカシアの雨」で一気に倒してしまおう。
  - チームメイトと上手く連携を取り、固有スキルのダメージを最大限引き出せるタイミングでアルティメットスキルを使おう。
  - 少なくとも1つか2つはスキルを進化させられるように考えつつアイテムを購入しよう。
- enemytips（敵向け）:
  - カイ＝サは孤立した敵を狙い撃ちにするのが得意だ。彼女が相手のときは味方から離れないようにしよう。
  - カイ＝サは距離をとるメイジや射程距離が長いキャリーに対しては無防備になる。
  - 不意を突かれないよう、死角には必ずワードを設置しよう。

### Data Dragon 16.23.1: アイテムの説明（カイ＝サの表と、あなたの最終ビルド、ほかのプレイヤーの最終ビルドに出たもの。SR の行）
- 出典: 第24波の DD のまとめ（`_items.md`。HTML を除いた説明）。値が空になっている所は、DD の説明文に数値が入っていないものです。

- **クラーケン スレイヤー**（Kraken Slayer・6672・3000G）: 攻撃力45 攻撃速度40% 移動速度4% 打倒 通常攻撃が3回ごとに追加物理ダメージ 通常攻撃時効果を与える。このダメージは減少体力に応じて増加する。
- **ルインドキング ブレード**（Blade of The Ruined King・3153・3200G）: 攻撃力40 攻撃速度25% ライフ スティール10% ミストエッジ 通常攻撃が敵の現在体力の一定割合にあたる追加物理ダメージ 通常攻撃時効果を与える。 引き裂く影 チャンピオンに3回通常攻撃を行うと、対象に1秒間、30%のスロウ効果を与える。
- **グインソー レイジブレード**（Guinsoo's Rageblade・3124・3000G）: 攻撃力30 魔力30 攻撃速度25% 激憤 通常攻撃が30の追加魔法ダメージ通常攻撃時効果を与える。 シージングストライク 通常攻撃を行うと4秒間、攻撃速度が8%増加する(最大4回スタック)。 スタックが最大の間は、通常攻撃3回ごとに通常攻撃時効果を2回適用する。
- **ルーデン エコー**（Luden's Echo・6655・2750G）: 魔力100 マナ600 スキルヘイスト10 エコー ダメージスキルが6発のエコーを放ち、対象と周囲の敵に追加魔法ダメージを与える。残りのエコーはメインの対象に向かって放たれ、20%のダメージを与える。
- **ホライゾン フォーカス**（Horizon Focus・4628・2700G）: 魔力75 スキルヘイスト25 ハイパーショット 射程600以上でチャンピオンにスキルダメージを与えると、そのチャンピオンを6秒間可視化する。 フォーカス 「ハイパーショット」を発動させると、対象から1400ユニット以内にいる他のすべての敵チャンピオンを3秒間可視化する。
- **シャドウフレイム**（Shadowflame・4645・3200G）: 魔力110 魔法防御貫通15 シンダーブルーム 体力が40%未満の敵に対する魔法ダメージおよび確定ダメージがクリティカルとなり、ダメージが20%増加する。
- **黄昏と暁**（Dusk and Dawn・2510・3100G）: 体力300 魔力60 スキルヘイスト20 攻撃速度20% 追撃 (0秒) スキル使用後、次の通常攻撃で0の追加魔法ダメージを与え、体力を0通常攻撃時効果回復し、1回追加で通常攻撃時効果を適用する。
- **スタティック シヴ**（Statikk Shiv・3087・3000G）: 攻撃力45 魔力45 攻撃速度30% 移動速度4% エレクトロスパーク エネルギー充填状態の通常攻撃で連鎖する電撃を放ち、周囲の対象に通常攻撃時効果を付与し、魔法ダメージを与える。 エレクトロショック 通常攻撃時にエネルギー充填のスタックが追加で増加する。
- **ナッシャー トゥース**（Nashor's Tooth・3115・2900G）: 魔力80 攻撃速度50% スキルヘイスト15 イカシアの牙 通常攻撃が追加魔法ダメージ 通常攻撃時効果を与える。
- **ソーサラー シューズ**（Sorcerer's Shoes・3020・1100G）: 魔法防御貫通12 移動速度45
- **バーサーカー ブーツ**（Berserker's Greaves・3006・1100G）: 攻撃速度30% 移動速度45
- **スイフトネス ブーツ**（Boots of Swiftness・3009・1000G）: 移動速度55 俊足 スロウ効果が25%低下する。
- **ルビー クリスタル**（Ruby Crystal・1028・400G）: 体力150
- **シーン**（Sheen・3057・900G）: スキルヘイスト10 追撃 スキル使用後、次の通常攻撃で追加物理ダメージ 通常攻撃時効果を与える。
- **ダガー**（Dagger・1042・250G）: 攻撃速度10%
- **エーテル ウィスプ**（Aether Wisp・3113・900G）: 魔力30 移動速度4%
- **女神の涙**（Tear of the Goddess・3070・400G）: マナ240 マナフロー (8秒、最大4チャージ) スキルが命中すると最大マナが3(相手がチャンピオンの場合は2倍)増加する。最大360。 手助け 通常攻撃がミニオンに5の物理ダメージを追加で与える。
- **ガーディアン ブレード**（Guardian's Blade・3177・950G）: 攻撃力30 体力150 スキルヘイスト15
- **ヘクステック オルタネーター**（Hextech Alternator・3145・1100G）: 魔力45 レヴド チャンピオンにダメージを与えると追加魔法ダメージを与える。
- **ロスト チャプター**（Lost Chapter・3802・1200G）: 魔力40 マナ300 スキルヘイスト10 啓発 レベルアップすると最大マナの20%を3秒かけて回復する。
- **テルミヌス**（Terminus・3302・3000G）: 攻撃力30 攻撃速度35% シャドウ 通常攻撃が0の追加魔法ダメージ 通常攻撃時効果を与える。 ジャクスタポジション チャンピオンに対する通常攻撃時に、通常攻撃時効果を「ライト」と「ダーク」の間で切り替える。「ライト」の通常攻撃は物理防御と魔法防御を5秒間増加させる。「ダーク」の通常攻撃は、物理防御貫通と魔法防御貫通を5秒間10%増加させる。
- **リカーブ ボウ**（Recurve Bow・1043・700G）: 攻撃速度15% 刺傷 通常攻撃が15の追加物理ダメージ通常攻撃時効果を与える。
- **ピッケル**（Pickaxe・1037・875G）: 攻撃力25
- **詰め替えポーション**（Refillable Potion・2031・150G）: 発動効果(チャージ2回) 体力を12秒間かけて100回復する。 ショップを訪れるとチャージが補充される。
- **ラバドン デスキャップ**（Rabadon's Deathcap・3089・3500G）: 魔力130 マジカルオーパス 合計魔力を30%増加させる。

**材料（Data Dragon 16.23.1 の item.json の `from`。コアに出た完成品）**

- クラーケン スレイヤー（3,000G） ＝ レクトリクス ＋ ハースバウンド アックス ＋ リカーブ ボウ
- ルインドキング ブレード（3,200G） ＝ ヴァンパイア セプター ＋ リカーブ ボウ ＋ ピッケル
- グインソー レイジブレード（3,000G） ＝ 増魔の書 ＋ リカーブ ボウ ＋ ピッケル
- ルーデン エコー（2,750G） ＝ ロスト チャプター ＋ ヘクステック オルタネーター
- ホライゾン フォーカス（2,700G） ＝ フィンディッシュの古書 ＋ フィンディッシュの古書 ＋ 増魔の書
- シャドウフレイム（3,200G） ＝ ヘクステック オルタネーター ＋ ムダニ デカイ ロッド
- 黄昏と暁（3,100G） ＝ シーン ＋ ブラスティング ワンド ＋ キンドルジェム ＋ ダガー
- スタティック シヴ（3,000G） ＝ 偵察兵のパチンコ ＋ エーテル ウィスプ ＋ ピッケル
- ナッシャー トゥース（2,900G） ＝ リカーブ ボウ ＋ ブラスティング ワンド ＋ フィンディッシュの古書

### wiki: カイ＝サ（エージェントの読み取り。`research\kaisa_wiki.md` をそのまま入れた）
#### wiki: カイ＝サのスキル（情報欄の「Last changed」は V26.16）
- **パッシブ**（Second Skin。DD の日本語名はヴォイドスキン）:
  - 欄の値: 「EFFECT RADIUS: 3000」。何の範囲かは、本文に書かれていません。
  - 共生兵器（Living Weapon）: アイテムとレベルの成長で得た、永続の能力値が一定に届くと、Q・W・E が進化します。「by gaining a set amount of permanent stats from items and stat growth」。R は進化しません。
  - Q の進化の条件: 攻撃力 100（アイテムとレベルの成長の合計）。「100 attack damage from items and stat growth」。
    - 表示の切り替えで「100 – 56 (based on level) attack damage from items」とも出ます。アイテムから要る攻撃力は、レベル1で 100、レベル18で 56 です（HTML のレベルごとの値）。
  - W の進化の条件: 魔力 100（アイテムから）。「Requires 100 ability power from items to upgrade」。レベルでは減りません。
  - E の進化の条件: 攻撃速度 100%（アイテムとレベルの成長の合計）。「100% attack speed from items and stat growth」。
    - 表示の切り替えで「100% – 70% (based on level) attack speed from items」とも出ます。アイテムから要る攻撃速度は、レベル1で 100%、レベル18で 70% です（HTML のレベルごとの値）。
  - AD の道では Q（攻撃速度も積めば E）が、AP の道では W が進化します。メイヘムでどちらの道が良いかは、wiki に記載がありません。
  - 進化の詠唱: 進化すると、2秒の詠唱（cast time）に入ります。「Evolving an ability causes her to enter a 2-second cast time.」照合: V8.5（追加時）の「channel time of 2 seconds」と同じです。
  - 条件を満たさなくなると、進化は消えます。「The upgrade is lost if the stat requirement is no longer met.」
  - アイテムの適応型の能力値（Adaptive force）は、進化に数えません。「Adaptive force from items does not count toward evolutions.」
  - まだ覚えていないスキルも、進化できます。進化の詠唱中に倒されても、進化は得られます。
  - 小技（Tips & Tricks）: 進化の始めにリコールか E を使うと、詠唱を避けられる、とあります。HTML では、この文に「(bug)」の印が付いています。
    - 食い違い: 変更履歴の V25.21 には「Recall's cast time no longer illegally cancels the evolution animation, instantly granting the effect.」とあります。リコールで詠唱を消す動きは、ここで直されています。ページの小技の文は、そのまま残っています。E の部分は、変更履歴に書かれていません。
  - プラズマ（Plasma）: 通常攻撃（on-hit）と W で付きます。4秒続き、付け直すと時間が戻ります。最大5スタックです。
  - 付くスタック数: 通常攻撃は1、W は2（進化で3）です。照合: W の説明の「applies 2 Plasma」「applies 3 Plasma instead」と同じです。
  - 味方の行動妨害: 本人と近くの味方が、敵チャンピオンに当てた移動不能（immobilize）とポリモーフでも、1スタック付きます。「Her and nearby allies' immobilizing effects and polymorphs against enemy champions will also apply a stack of Plasma.」
  - ダメージ（Caustic Wounds）: 通常攻撃か W でプラズマを付けるたびに、魔法ダメージ 4 – 30（レベルで変化）（+ 12% AP）を足します。「Plasma stacks applied by Kai'Sa's basic attacks or Void Seeker deal …」。
    - さらに、付ける前のスタック1つにつき 1 – 8（レベルで変化）（+ 3% AP）を足します。
    - 付ける前が4スタックのとき、最大の 8 – 62（レベルで変化）（+ 24% AP）です。
    - 照合: V26.15 の「4 – 30」「1 – 8」と同じです。AP の係数は、V14.21 の「12% – 24% (based on Plasma stacks before application) AP」と同じです。
  - 破裂: 5スタック目で全部を消費し、対象の減っている体力の 15%（+ 100 AP ごとに 6%）の魔法ダメージを足します。モンスターには最大 400 です。照合: V8.18 の「15% of the target's missing health」、V12.19 の「6% per 100 AP」と同じです。
  - W でスタックを付けたときは、破裂の後に余ったスタックが付き直します（「Plasma stacks will roll over」）。スタックごとのダメージは、1つずつ付けたように計算します。
  - スペルシールドが止めるのは、W によるプラズマの付与だけです。
  - ダメージの種類: Proc damage（魔法）。
- **Q**（Icathian Rain。DD の日本語名はイカシアの雨）:
  - 欄の値: コスト 55 マナ。CD 10/9/8/7/6 秒。詠唱時間なし。射程 600。
  - 照合: CD は V11.12、射程は V8.6 の変更と同じです。DD とも同じです。
  - 効果: 近くの見えている敵に、ミサイル6発を均等に分けます。各ミサイルは 0.4秒後に当たります。
  - ダメージ（1発）: 物理 40/55/70/85/100（+ 55% 増加攻撃力）（+ 20% AP）。照合: V11.4 の基本値、V14.8 の 55%、V13.15 の 20% AP と同じです。
  - 2発目から: ミニオン以外への2発目からは 25% です。「Non-minions take 25% damage from missiles beyond their first.」値は 10/13.75/17.5/21.25/25（+ 13.75% 増加攻撃力）（+ 5% AP）。照合: V9.22 の「25%」と同じです。
  - 1体への合計（6発）: 90/123.75/157.5/191.25/225（+ 123.75% 増加攻撃力）（+ 45% AP）。照合: V11.4 の「Maximum single target base damage」と同じです。
  - 体力 35% 未満のミニオンには、2倍のダメージです。
  - 進化: ミサイルが 12発になります。進化後の1体への合計は 150/206.25/262.5/318.75/375（+ 206.25% 増加攻撃力）（+ 75% AP）です。照合: V10.5 の「Upgraded missiles fired increased to 12」、V11.4 の進化後の基本値と同じです。
  - 説明の中の値どうしも合います（合計＝1発目＋2発目からの値×5。進化後は×11）。
  - 使う条件: 近くに敵がいないと撃てません。
  - 撃った時に狙いが決まり、動いても変わりません。1体に全部が当たるまで、1秒かかります。
  - E の溜めの間も、ミサイルは止まりません。「Charging Supercharge will not stop the missiles from firing.」
  - スペルシールドは、ミサイル1発分だけを止めます。投射物を止める効果（Projectile）で止まります。
  - 1発目は範囲ダメージ（area）、同じ対象への2発目からは persistent area damage です。
  - ARAM の違い: 増加攻撃力の係数が 65% です（下の表）。
- **W**（Void Seeker。DD の日本語名はヴォイドシーカー）:
  - 欄の値: コスト 55/60/65/70/75 マナ。CD 20/18.5/17/15.5/14 秒。詠唱時間 0.4秒。射程 3000。幅 200。弾の速さ 1750。
  - 照合: CD は V26.13 の変更と、ページ下のツールチップの「COOLDOWN: 20 / 18.5 / 17 / 15.5 / 14」と同じです。射程とコストは DD と同じです。詠唱時間・幅・弾の速さは1か所だけです。
  - 効果: 指定した方向に弾を撃ち、最初に当たった敵に魔法ダメージを与えます。
  - 視界: 弾の通り道の周りに、短い間だけ視界を得ます。当たった敵は、4秒間、真の視界（True sight）で見えます。
  - プラズマ: 当たった敵に2スタック付けます。
  - ダメージ: 魔法 30/55/80/105/130（+ 130% AD）（+ 45% AP）。AD の係数は、増加ではなく合計の攻撃力です。照合: V10.5 の基本値と 130% AD、V12.8 の 45% AP と同じです。
  - 進化: プラズマが3スタックになります。敵チャンピオンに当たると、CD の 75% が戻ります。照合: V13.15 の「Cooldown refund reduced to 75%」と同じです。
  - 詠唱の終わりに立っている場所から撃ちます。
  - スペルシールドで止まります。投射物を止める効果でも止まります。
  - 視界の広さ: 「PENDING FOR TEST: Size of area revealed around target」とあり、値は見つかりませんでした。
- **E**（Supercharge。DD の日本語名はスーパーチャージ）:
  - 欄の値: コスト 30 マナ。CD 16/14.5/13/11.5/10 秒。詠唱時間 1.2 – 0.6秒（増加攻撃速度で短くなる）。攻撃の弾速 2500。
  - 照合: CD は V11.18 の変更と、ページ下のツールチップと同じです。詠唱時間は V8.6 の変更と同じです。攻撃の弾速は1か所だけです。
  - 溜め（詠唱時間）の間: 動けます。ゴースト化（Ghosted）し、移動速度が上がります。この効果は、増加攻撃速度で 0% – 100% 強くなります。
  - 移動速度: 最小 55/60/65/70/75%、最大 110/120/130/140/150%。照合: 最小は V8.6 の変更と同じです。最大は1か所だけです（値は最小のちょうど2倍で、「0% – 100%」の説明と合います）。
  - 溜めの間の攻撃の指示は、移動の指示に変わります。溜めの間は、通常攻撃をしません。
  - 溜めの後: 4秒間、攻撃速度が 40/50/60/70/80% 上がります。この間、攻撃の振りかぶり（windup）は 6.44% に短くなり、攻撃の弾が速くなります。照合: V10.17 の値と、V8.9 の「4 seconds」と同じです。
  - 通常攻撃を撃つたび（on-attack）に、E の残りの CD が 0.5秒縮みます。
  - 進化: 溜めの始めに 0.5秒、インビジブル（Invisibility）になります。
  - 小技: スキルヘイストと攻撃速度がとても高いと、移動速度の効果が少し長く残ります（時間は見つからず）。
- **R**（Killer Instinct。DD の日本語名はキラーヴォイド）:
  - 欄の値: コスト 100 マナ。CD 130/100/70 秒。詠唱時間なし。射程 2000/2500/3000。EFFECT RADIUS 525。ダッシュの速さ 3800。
  - 照合: CD は V25.23、射程は V14.4 の変更と同じです。525 は V8.6 の「Radius around enemy champions increased to 525」と同じです。CD・射程・コストは DD とも同じです。ダッシュの速さは1か所だけです。
  - 使う条件: 射程内に、4秒以内にプラズマを受けた、見えている敵チャンピオンがいることです。「a visible enemy champion that was affected by Plasma within the last 4 seconds」。
  - 射程に入る必要があるのは、その敵チャンピオンです。着地する場所ではありません。
  - 条件を満たさない場所を指定すると、その場所へ歩く指示になります。歩いて条件を満たしても、自動ではダッシュしません。
  - 効果: 自分にシールドを張り、その敵の近く（半径 525）の指定した場所へダッシュします。
  - シールド: 100/150/200（+ 90/135/180% AD）（+ 120% AP）。2秒続き、ダッシュの終わりに時間が戻ります。照合: V26.13 の基本値、V12.10 の AD 係数、V12.16 の 120% AP、V8.21 の「2 seconds」と同じです。
  - 通常攻撃のタイマーをリセットします。V26.09 で、ヘイルブレードの攻撃のリセットにも数えるよう直されました。
  - ダッシュ中も、ほかのスキルを使えます。
  - 行動妨害: ありません（説明に、敵を止める効果が書かれていません）。
  - Grounded の間は使えません（「Disabled」）。Knockdown で中断されます（「Interrupted」）。
- **基本ステータス**（情報欄。かっこ内はレベルごとの成長）:
  - 体力 640（+102）。照合: V13.15、V12.10。
  - マナ 345（+40）。照合: V13.1b。
  - 体力回復 4（+0.55）/5秒。照合: V25.06、V8.8。
  - マナ回復 8.2（+0.7）/5秒。成長は V13.1b と同じです。基本値は1か所だけです。
  - 物理防御 25（+4.2）。照合: V25.23、V12.10。
  - 魔法防御 33（+1.1）。照合: V26.16。
  - 攻撃力 59（+2.6）。照合: V8.11、V13.12。
  - 移動速度 335（1か所だけ）。
  - 通常攻撃の射程 525。照合: V8.6 の「Base attack range increased to 525 from 500.」
  - 攻撃速度 0.644。AS ratio は「N/A」で、基本の攻撃速度と同じという意味です（ページの説明）。成長は増加攻撃速度 +1.8%。振りかぶり（Windup）は 16.108%。どれも1か所だけです。
  - クリティカルのダメージ 200%。通常攻撃の弾速 2000。
  - 当たり判定（Gameplay radius）65。Selection radius 100。Pathing radius 41。Selection height 122。Acquisition radius 800。
  - 適応型（Adaptive type）は魔法です。リソースはマナで、遠隔です。クラスは Marksman（Legacy class は Marksman, Mage）。
- **値段**: 675 BE / 585 RP。テキストは「Store price: 675 | 585」です。HTML のカテゴリ名（「675 BE champion」「585 RP champion」）で、BE と RP を確かめました。
- **変更履歴**（変更履歴のページと、チャンプのページの Patch history の節は、同じ内容でした）:
  - V26.19〜V26.23: 読めた範囲に変更なし。最後の変更は V26.16 です。
  - V26.16（能力値）: 「Base magic resistance increased to 33 from 30.」「Magic resistance growth reduced to 1.1 from 1.3.」
  - それより前の大きな変更（3件）:
    - V26.15（パッシブ）: 「Caustic Wounds base damage increased to 4 – 30 (based on level) from 4 – 24 (based on level).」「Caustic Wounds base damage per Plasma stack before application increased to 1 – 8 (based on level) from 1 – 6 (based on level).」
    - V26.13（W・R）: W は「Cooldown reduced to 20 / 18.5 / 17 / 15.5 / 14 seconds from 22 / 20 / 18 / 16 / 14.」。R は「Base shield increased to 100 / 150 / 200 from 70 / 90 / 110.」
    - V25.23（R・能力値）: R は「Cooldown increased to 130 / 100 / 70 seconds from 120 / 90 / 60.」。能力値は「Base armor reduced to 25 from 27.」

#### wiki: モード別の違い（Map-Specific Differences）
| スキル | 違い（原文） |
|---|---|
| パッシブ | ARAM differences: 記載なし / Swiftplay differences: 記載なし（Arena の違いだけがある。使わない） |
| Q | ARAM differences: 「Bonus AD ratio changed to 65% bonus AD.」 / Swiftplay differences: 記載なし（Arena の違いもある。使わない） |
| W | ARAM differences: 記載なし / Swiftplay differences: 記載なし |
| E | ARAM differences: 記載なし / Swiftplay differences: 記載なし |
| R | ARAM differences: 記載なし / Swiftplay differences: 記載なし |

- Q の ARAM の係数は、通常の 55% より +10 ポイント高い 65% です。2発目からの値と1体への合計は、ARAM 用には書かれていません。
- モードの名前は、HTML で確かめました。Map-Specific Differences は、パッシブと Q の2か所だけです。見出しは「ARAM differences」（Q）と「Arena differences」（パッシブ・Q）です。
- **能力値の調整**（情報欄の Special statistics。HTML のタブ名で確認）:
  - ARAM: 「Damage Dealt +0%」「Damage Received -10%」「Total Attack Speed +2.5%」。与えるダメージ ±0%、受けるダメージ −10%、攻撃速度 +2.5% です。別にまとめた Module:ChampionData の aram の値と同じです。
  - Swiftplay: タブが空です（調整なし）。
  - Arena のタブも空です。Nexus Blitz・One For All・Ultra Rapid Fire・Ultimate Spellbook は使いません。
- **ARAM: Mayhem** の記載: 読めた範囲に無し（3ページの HTML に「Mayhem」の語は0件）。
  - 別にまとめた ARAM: Mayhem のページの表には、「Damage received changed to 0% from -10%.」があります。
  - そのページの説明（「all overrides from regular ARAM plus an additional layer」）に従うと、メイヘムでは、与えるダメージ ±0%、受けるダメージ 0%、攻撃速度 +2.5%、Q の係数 65% になります。
- **読めた範囲**:
  - チャンプのページ（`Kaisa.txt`）: 1〜2495行目（全部）。
  - 変更履歴（`Kaisa_Patch_history.txt`）: 1〜811行目（全部）。
  - Strategy（`Kaisa_Strategy.txt`）: 1〜213行目（全部）。
  - HTML（`Kaisa.html`）: モードのタブ、Special statistics、Map-Specific Differences の2か所、値段のカテゴリ名、レベルごとの値（ツールチップ）、最終編集日を確かめました。
  - 能力値とスキルの節の文を、HTML とテキストで機械的に照らしました。テキストに無い文はありませんでした（違いは「edit」の文字と、小技の「(bug)」の印だけ）。
  - 最終編集: チャンプのページは 2026-10-16 16:39、変更履歴のページは 2026-08-19 14:28 です。保存は 2026-12-02 14:55〜14:56 です。

#### wiki: Strategy（最終編集 2024-12-16 01:03。アーカイブ）
- ページの冒頭に、廃止のバナーがあります。「the League of Legends Wiki has decided to retire strategy pages」「This page continues to exist for archive purposes.」
- 節: Champion Spotlight（テキストなし）、Recommended Items（3つのマップの表）、Tips、Playstyle（Ability Usage）、Runes、Items（Riot Jag の解説）、Counterpicks（空）。
- 要約（「合う」文だけ。数値は使いません。メイヘムに関わる文を先にします）:
  - **味方と組む（集団戦）**:
    - 味方の移動不能の効果でも、敵にプラズマが付きます。味方が敵を捕まえたら、遠くから R で追い打ちできます。
    - プラズマが付いた敵が下がっても、R でもう一度仕掛けられます。
    - 集団戦では、5スタック目（破裂）を当てることに気を配ります。
    - 破裂は、体力の減った敵ほど痛いです。体力の低い敵が狙い目です。
  - **孤立した敵を狙う**:
    - Q のミサイルは、近くの敵に分かれます。チャンピオンに全部を当てたいときは、敵のミニオンの近くで撃ちません。
    - カイ＝サは、孤立した敵を倒すのが得意です。敵がまとまると、狙いにくくなります。
  - **遠くからの削り・とどめ（W）**:
    - W は詠唱が見えるので、避けられやすいです。敵が油断している時に撃ちます。
    - W を当てると、その敵に R で飛び込めます。そのため、敵は W を避けようとします。
    - W は、敵のプラズマのスタックが多いほど、パッシブを通して痛くなります。逃げる敵へのとどめに向きます。
    - R のランクが低いうちは、W の射程のほうが R より長いです。W を当てて飛び込むときは、この差に気をつけます。
  - **E**:
    - E の溜めの間は、通常攻撃で仕掛けられません。
    - Q を撃ってすぐ E を使っても、ミサイルは止まりません。
    - 攻撃速度を上げると、E の溜めが短くなり、溜めの間の移動速度が上がります。
    - 逃げのスキルが無くても、E で離れられます。
  - **R で身を守る**:
    - R は、仕掛けだけでなく、位置の取り直しにも使えます。
    - 敵がフラッシュなどの逃げを使った後に R を使うと、追いつきやすいです。R に、敵を止める効果はありません。
    - 1対1では、R のシールドでダメージをしのげます。
  - **能力値と伸び方（アイテムの勧めではありません）**:
    - スキルのほとんどが、攻撃の能力値で伸びます。タンクの能力値では伸びません。
    - 進化に数えるのは、アイテムとレベルの成長の能力値です。ルーンは数えません。
    - Q は AD、W は AP、E は攻撃速度で進化します。そのため、ビルドの幅が広いです。
    - パッシブは魔法ダメージで、攻撃速度と AP で伸びます。Q は物理ダメージで、AD が主です。W は魔法ダメージで、AD と AP の両方で伸びます。
    - ダメージは、物理と魔法が混ざります。
    - R のシールドは AD と AP で伸び、AD の係数はランクで上がります。
- **Strategy の文の照合**（59文。数えない文は、バナーと冒頭の引用の5文と、Riot Jag の解説のあいさつ・前置き・小見出し・締めの9文です。節の見出しも数えません）
  - **合う（39）**:
    1. Tips「reengage with Killer Instinct if the enemy retreats with stacks of Plasma」→ R は、4秒以内にプラズマを受けた敵へ使えます。
    2. Tips「Stay near your minions … Icathian Rain won't home in on you」→ Q は、近くの見えている敵に均等に分かれます。
    3. Tips「Avoid Void Seeker … engaging your backline with Killer Instinct」→ W でプラズマが付き、R の条件になります。
    4. Tips「Disengage once you've been hit with 4 stacks of Plasma」→ 今は5スタック目で破裂します（4スタックなら次で破裂）。破裂は減った体力の割合です。
    5. Tips「she can still effectively disengage with Supercharge」→ E の溜めの間は、ゴースト化と移動速度があります。
    6. Tips「very good at defeating isolated targets」→ Q のミサイルが分かれる仕組みと合います。
    7. Tips「Each of Kai'Sa's abilities can tune to her item stats」→ Q・W・E は AD・AP・攻撃速度で進化し、R のシールドは AD・AP で伸びます。
    8. Tips「Frequently check what items she has picked」→ 進化は、アイテムの能力値で決まります。
    9. Tips「follow up from a far distance with Killer Instinct … immobilizing effect」→ 味方の移動不能でプラズマが付きます。R の射程は 2000/2500/3000 です。
    10. Ability Usage（パッシブ）「rupture hurts more on low health targets」→ 破裂は、減った体力の割合です。
    11. Ability Usage（パッシブ）「trying to hit 5 stacks in a teamfight」→ 5スタック目で破裂します。
    12. Ability Usage（パッシブ）「only works off of bonus stats from Items and Champion Levels, not with Runes」→ 今のページも「items and stat growth」です。ルーンを名指しする文はありません。
    13. Ability Usage（Q）「do not fire near enemy minions」→ Q は、ミニオンにも分かれます。
    14. Ability Usage（Q）「quickly use Supercharge to fire rockets during the disarm time」→ 「Charging Supercharge will not stop the missiles from firing.」と合います。
    15. Ability Usage（W）「noticeable cast time for enemies to dodge」→ 詠唱 0.4秒で、最初に当たった敵で止まる弾です。
    16. Ability Usage（W）「range is far larger than Killer Instinct at lower ranks」→ W は 3000、R は 2000/2500/3000 です。
    17. Ability Usage（W）「more damage based on the number of plasma stacks」→ パッシブの、付ける前のスタックごとのダメージと、破裂で増えます。
    18. Ability Usage（E）「cannot engage during the initial disarm period」→ 溜めの間の攻撃の指示は、移動に変わります（今のページは「disarm」と呼びません）。
    19. Ability Usage（R）「re-positioning can put you in a tender side of the fight」→ R は、敵の近くの指定した場所へダッシュします。
    20. Ability Usage（R）「Like a Vi ult … after baiting out an enemy's flash」（ヴァイの R にたとえた文）→ 追うための使い方として合います。R に行動妨害はありません。
    21. Ability Usage（R）「survive or dodge incoming damage with the shield」→ R のシールドと合います。
    22. Items「Kai'Sa is intended to be a versatile champion」→ 3つの進化が、別々の能力値です。
    23. Items「multiple roles, playstyles, and builds」→ 同じ理由です。
    24. Items「Almost everything on Kai'Sa's kit scales directly with an offensive stat」→ 係数は AD・AP・攻撃速度だけです。
    25. Items「Caustic Wounds: Magic damage, scales primarily with AS and AP」→ 魔法ダメージで、AP の係数があり、通常攻撃ごとに付きます。
    26. Items「pair her up with a CC monster like Leona or a Thresh」（レオナ・スレッシュ）→ 味方の移動不能でプラズマが付きます。SR のレーンの話は使いません。
    27. Items「Icathian Rain: Physical damage, scales primarily with AD and CDR」→ 物理ダメージで、増加攻撃力の係数が主です。
    28. Items「Void Seeker: Magic damage, scales primarily with AP, AD, and CDR」→ 魔法ダメージで、AD と AP の係数があります。
    29. Items「AP builds scale this spell harder … Luden's Echo or Lich Bane」→ ルーデン エコーとリッチ ベインは、今もあります（DD で map 12 に有り）。勧めとしては使いません。W の AP の係数は、今は 45% です（V12.8 で 70% から下がった）。
    30. Items「Hybrid builds that utilize Hextech Gunblade or Guinsoo's Rageblade」→ ヘクステック ガンブレードとグインソー レイジブレードは、今もあります。勧めとしては使いません。
    31. Items「Supercharge: Scales primarily with AS and CDR」→ 溜めの時間と移動速度が、増加攻撃速度で変わります。
    32. Items「Attack Speed purchases scale down E's cast time and scale up the MS」→ 同じ理由です。
    33. Items「Blade of the Ruined King or Statikk Shiv … upgrade Supercharge first」→ ルインドキング ブレードとスタティック シヴは、今もあります。勧めとしては使いません。
    34. Items「Shield scales primarily with AD, AP, CDR」→ シールドの係数は AD と AP です。
    35. Items「just don't build tank」→ シールドに、体力や防御の係数はありません。
    36. Items「The AD ratio gets much better with level」→ AD の係数は、ランクで 90/135/180% に上がります。
    37. Items「as long as they're offensive (if you're thinking about Tank Kai'Sa, just don't!)」→ スキルの係数は、攻撃の能力値だけです。
    38. Items「Blade of the Ruined King … (AD for Q Evolve, AS for E Evolve …)」→ ルインドキング ブレードは、今もあります。Q は AD、E は攻撃速度で進化します。勧めとしては使いません。
    39. Items「her damage profile is fairly mixed」→ 物理（通常攻撃・Q）と魔法（パッシブ・W）が混ざります。
  - **合わない（4）＝使わない文**:
    1. Runes「Future's Market can be a great pick to expedite her ability upgrades.」→ Future's Market（日本語名見つからず）は、DD 16.23.1 のルーン（runesReforged）にありません。
    2. Runes「Having 6 missiles vs 10 is a very big difference in her damage potential.」→ 今の Q は、進化で 6発から 12発になります（V10.5 で 10 → 12）。
    3. Runes「Because of the added effects with item power, it prioritizes over leveling stats and abilities.」→ Future's Market を勧める話の続きです。そのルーンが、今はありません。
    4. Items「builds that include Essence Reaver, Infinity Edge, or Duskblade」→ ドラクサー ダスクブレードは、DD 16.23.1 で SR（map 11）でも ARAM（map 12）でも買えません（Arena 用の id だけ）。エッセンス リーバーとインフィニティ エッジは、今もあります。
  - **確かめられない（16）**:
    1. Tips「A quick follow-up engage is key to keeping her in check.」→ 敵の立ち回りの意見で、スキルでは照らせません。
    2. Tips「Once she does, prepare to provide cover.」→ 味方の動きの意見です。
    3. Tips「Keeping the map warded … easy picks with Void Seeker」→ SR のワードの話です。DD 16.23.1 で、ステルス ワード（3340）は map 12 で買えません。
    4. Playstyle「damaging abilities are connected with her Plasma stacks; … high risk marksman」→ W と R はプラズマとつながりますが、Q はつながりません。後半は好みの話です。
    5. Runes「Press the Attack vulnerability give's Kai'sa's attacks greater impact」→ プレスアタックは、今もあります。今の効果は、このページでは照らせません。
    6. Runes「This helps in duels and assassinations」→ 同じく、ルーンの効果の話です。
    7. Runes「Fleet Footwork … its healing scales more with AP than AD」→ フリートフットワークは、今もあります。回復の係数は、このページでは照らせません。
    8. Runes「heal in lane … survive oppressive laning phases」→ SR のレーンの話で、ルーンの効果も照らせません。
    9. Items「you don't need to upgrade every ability every game … no more than 2 spells」→ ビルド次第です。DD のヒントに「少なくとも1つか2つはスキルを進化させられるように」とあります（DD）。
    10. Items「Kai'Sa's passive is the backbone of her damage output」→ 意見です。
    11. Items「about 65% … as Physical Damage, and around 35% as Magic Damage」→ 古い数値です。今の割合は、ページにありません。
    12. Items「Almost every build will get a lot of value here.」→ 意見です。
    13. Items「Assassin style with Lethality, this is your bread and butter」→ ビルドの意見です。
    14. Items「some of the worst level scaling in the game … (her AD and AS per level are extremely low)」→ ほかのチャンプとの比べは、ページにありません。攻撃力の成長は、V8.11 で 1.7、V10.17 で 2、V13.12 で 2.6 に上がりました。
    15. Items「Life steal is always a good purchase for ADCs with short attack ranges」→ 射程 525 は確かです。「いつも良い」は意見です。
    16. Items「Critical Strike becomes quite potent in conjunction with a few rankups in her E」→ ページに、クリティカルと E の関係の文がありません。
  - **おすすめアイテムの表**（文ではないので数えません。勧めとしては使いません）:
    - Howling Abyss（ARAM のマップ）: ガーディアン オーブ、ブーツ（表の名前は Boots of Speed）、詰め替えポーション、モレロノミコン、ソーサラー シューズ、ルーデン エコー、リッチ ベイン、ライアンドリーの仮面、ヴォイド スタッフ、ゾーニャの砂時計、バンシー ヴェール、アビサル マスク、コラプト ポーション、ラース エリクサー。AP のアイテムが中心です。DD 16.23.1 では、コラプト ポーションだけが買えません（「purchasable」が false、map 12 も false）。ほかは map 12 で買えます。
    - Summoner's Rift: ドラン ブレード、体力ポーション、Warding Totem（日本語名見つからず）、女神の涙、ブーツ、ピッケル、マナムネ、バーサーカー ブーツ、グインソー レイジブレード、ナッシャー トゥース、ルナーン ハリケーン、インフィニティ エッジ、マーキュリアル シミター、ファントム ダンサー、ガーディアン エンジェル、バンシー ヴェール、ゾーニャの砂時計、ラース エリクサー。Warding Totem は、DD 16.23.1 に無い名前です。ほかは今もあります。
    - Twisted Treeline: メイヘムと関係ないので、使いません。
  - **数**: 合う 39・合わない 4・確かめられない 16。

#### wiki: DD との違い
- 数値（CD・射程・コスト）: 違いは見つかりませんでした。
  - Q: CD 10/9/8/7/6、射程 600、コスト 55（DD も同じ）。
  - W: CD 20/18.5/17/15.5/14、射程 3000、コスト 55/60/65/70/75（DD も同じ）。
  - E: CD 16/14.5/13/11.5/10、コスト 30（DD も同じ）。DD の射程「1」は使いません。wiki の E に、射程の欄はありません。
  - R: CD 130/100/70、射程 2000/2500/3000、コスト 100（DD も同じ）。
- 説明の違い（数値の食い違いではありません）:
  - パッシブ: DD は「アイテム購入によって」進化すると書きます（DD）。wiki は「items and stat growth」です。Q と E は、レベルの成長も数えます。W は、アイテムの魔力だけです。
  - パッシブ: DD は「味方の移動不能効果も」プラズマを付けると書きます（DD）。wiki は、本人と近くの味方の、敵チャンピオンへの移動不能とポリモーフです。
  - R: DD は「敵チャンピオンの近くまでダッシュする」だけです（DD）。wiki には、シールドと、プラズマ（4秒以内）の条件があります。
  - 分類: DD のタグは Marksman, Mage です（DD）。wiki のクラスは Marksman で、Legacy class が Marksman, Mage です。

#### 取得できなかった項目（wiki・カイ＝サ）
- W の視界の広さ: 見つからず（「PENDING FOR TEST: Size of area revealed around target」）。弾の通り道の視界が残る時間も見つからず（「briefly」とだけある）。
- パッシブの欄の「EFFECT RADIUS: 3000」の意味: 見つからず（本文に説明なし）。味方の行動妨害でプラズマが付く「nearby allies」の距離も見つからず。
- 味方の移動不能で5スタック目が付いたときに、破裂するか: 見つからず。説明は「The fifth stack against a target consumes them all」だけです。スタックごとのダメージは「applied by Kai'Sa's basic attacks or Void Seeker」のときと書かれています。
- メイヘムのオーグメントで得た能力値が、進化の条件に数えられるか: 見つからず（ページに記載なし。Arena の違いに「Stat Shard bonuses count toward evolutions.」があるだけ）。
- ARAM とメイヘムでの、Q の2発目からの値と1体への合計: 見つからず（ARAM の違いは、係数の1行だけ）。
- E の後に、移動速度が「少し長く残る」時間: 見つからず。
- メイヘムで、AD と AP のどちらの道が良いか: 見つからず（wiki に記載なし）。
- Strategy の Champion Spotlight（動画）と Counterpicks: テキストなし。

### あなたの試合: カイ＝サ（`user_w35.py`）

- 入力
  - processed（12/2 12:08 の build_dataset。468試合）: SR は 12/02 11:57 開始の試合まで、メイヘムは 12/02 00:47 開始の試合まで。
  - processed に無い LCU の試合: なし（12/2 の fetch_lcu は、LoL クライアントが起動していなかったので回していない）
  - あなたのメイヘム（リメイクを除く）: 124試合。
- 勝率は Wilson の95%区間。10試合未満は（参考）。リメイク・Bot・練習・チュートリアルは勝率から除く。
- LCU の試合は、味方への回復・シールドと死亡時間が0、ポジションと challenges の列が空（CLAUDE.md）。ダメージ比率・被ダメ＋軽減の比率・KP は計算した値（dmg_share・tank_share・kp_calc）。
- **ほかのプレイヤーの節は、集計だけ**です（シートにも集計だけを書く。試合ごとの日時・相手の名前は書かない）。

#### カイ＝サを使った試合（全キュー。リメイク等も表に残す）
- 0試合（全キュー）

#### メイヘムの同じ試合の同クラスとの比べ（あなたの試合）
- メイヘムで使った試合なし

#### メイヘムで、あなた以外のカイ＝サ（あなたを除く両チーム。リメイクを除いた試合。集計だけ）
- （公開するメタメモでは、相手・味方にいたときのあなたのチームの勝敗と、3人未満の体の内訳・範囲・ビルド・オーグメントは載せていない。シートの担当メモ 6章と同じ決まり。数え方は第34波と同じ）
- **人数と平均**: 12人。ダメージ比率の平均 **27.3%**、被ダメ＋軽減の比率の平均 12.5%（第34波と同じ定義）。
- 内訳: 味方 6人・相手 6人。
- ダメージ比率の範囲: 13.1%〜49.8%（中央値 27.6%）。
- そのカイ＝サたちの K/D/A の平均: 16.4 / 8.5 / 17.4、デス/10分の平均 4.63。
- 最終ビルドに入っていた人数（12人中。多い順の上位12。消耗品・靴も数えた）: バーサーカー ブーツ 9人、ナッシャー トゥース 7人、グインソー レイジブレード 7人、テルミヌス 5人、スタティック シヴ 5人、クラーケン スレイヤー 4人、ルインドキング ブレード 3人、ルーデン エコー 3人、リカーブ ボウ 2人、ピッケル 2人、詰め替えポーション 2人、ラバドン デスキャップ 2人
- うち、心の鋼 0人・ワーモグ アーマー 0人。
- オーグメントを選んでいた人数（12人中。多い順の上位12。勝率は出さない）: マジックミサイル 3人、エウレカ 2人、ブンブン！ 2人、マークスメイジ 2人、ツインファイア 2人、偉大なる悪 2人、狂信的 2人、改造スコープ装着 2人、脱出プラン 1人、ロングシュート 1人、闘争交響曲 1人、スコープ装着 1人

#### カイ＝サに倒されたデス（deaths の killer がカイ＝サ）
- 全キュー 31回、うちメイヘム 12回（processed の deaths.csv と、タイムラインのある LCU の試合）。キュー別: メイヘム 12回、スイフト 7回、Bot 4回、ランク 4回、ドラフト 4回

#### 所持
- 未所持（`champions_minimal` の ownership.owned = False。12/02 12:05 の取得）。この週の無料ローテにも入っていない（freeToPlay = False）

### 選択画面の扱いと第34波の点（共通の担当メモ `brief\ctx\_common_w35.md` の行）
- 選択画面の決まり（[遠隔シート](../common/cheatsheet_ranged_26.23.md) 3-1）・買う判断・ビルドの決まりは、引用だけで、変えていません。

| 体 | 届け方（遠隔シート） | arammayhem（データ日 11/29） | 遠隔シート 3-1（11/23） | 攻略シート 6章（11/18） | デッキと値段 | 第34波の点 | ほかのプレイヤー（あなたの試合） |
|---|---|---|---|---|---|---|---|
| カイ＝サ（`kaisa`） | 遠隔・通常攻撃型 | #41 A・48.79%・ピック率 14.44%（Rank Δ ▲1） | 3-1 に無い | 6章に無い（11/18 は未所持） | **未所持**（675 BE / 585 RP）。今週と過去の無料ローテ（git の履歴で分かる3週分）にも無い → **デッキに入らない** | ケイトリン・アッシュの6つ（T）: **2/6**（満たす: T4・T6。満たさない: T1 射程（基本 525。伸ばす技なし）、T2 自衛（E は移動速度だけ（ダッシュ・妨害なし））、T3 遠くから当てるスキル（W は射程 3000 だが CD 14秒）、T5 同じ型のビルド（0/5）） | **人数と平均**: 12人。ダメージ比率の平均 **27.3%**、被ダメ＋軽減の比率の平均 12.5%（第34波と同じ定義）。 |

- **カイ＝サ**: 今は **A #41**。**未所持で、デッキに入らない**（675 BE / 585 RP）。買えば、Tier の決まりでは「取ってよい」。

### 取得できなかった項目（第35波・カイ＝サ）
- arammayhem: 試合数・地域・ランク帯（どのページにも書かれていない）。コアと完成品の表のパッチ（ページに書かれていない。第26〜31波では 26.22 の値のままとみていた）。靴とスタートの表のパッチ。
- オーグメントの効果のうち、上の表で「見つからず」の行。説明文が途中で切れているもの（「the required number of」など）は、サイトの表示のまま。
- wiki で読めなかった値は、上の wiki の節の「取得できなかった項目」にあります。

## 取得の不具合と直し方（第35波）
- arammayhem のオーグメントのページの URL は、名前のケバブ（例: jeweled-bracelet）とは限りませんでした（スタックサウルス・レックスは `stackosaurusrex`。ビルドのページのリンクで確かめて取り直した）。
- オーグメントのページの名前の前に「NEW」が付くもの（スライムタイム）で、名前とレア度が1つずれていました。`aug_w35.py` で「NEW」を外すように直しました（第30波の扱いと同じ）。
- `user_w35.py` の作りかけで、ほかのプレイヤーの勝敗の列名が重なる不具合と、デス/10分の列が participants に無い不具合を直しました（出力には影響なし。直した後に回した）。
- wiki の読み取りの一部（ジリアンなど）に、「ARAM の違いは、メイヘムでもそのまま効く」という書き方があります。これは、wiki の「メイヘムは ARAM の調整を引き継ぐ」という記述からの読みです。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとされるため、シートでは「メイヘムにもかかるかは確かではない」と書きました（上の wiki の節は、エージェントの読み取りのまま）。
- 12/2 15:4x に、利用の上限で、wiki の読み取りのエージェント5つ（スウェイン・ドレイヴン・ビクター・グレイブス・ヴェイン）と書き手2つが途中で止まりました。15:50 のリセットの後、止まったところから続けさせました。スウェイン・ドレイヴン・ビクターの読み取りは、止まる前にファイルを書き終えていて（5つの節がそろっていた）、そのまま使いました（最後の自己確認は済んでいない）。
