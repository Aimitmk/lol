# メタメモ（カーサス・サイオンのメイヘム用シート。第30波）

作成日: 2026-11-30

| 項目 | 内容 |
|---|---|
| 目的 | 11/30 の依頼「カーサスとサイオンのメイヘムのmd fileが欲しい」への調査です。2体とも、メイヘム用の1枚だけを作りました（SR 用は作っていない） |
| シート | [カーサス（メイヘム用）](../mayhem/cheatsheet_karthus_mayhem_26.23.md)、[サイオン（メイヘム用）](../mayhem/cheatsheet_sion_mayhem_26.23.md) |
| 取得 | 11/30 20:33 に fetch_lcu（LoL クライアント）。20:34〜20:42 に arammayhem（ビルド2体・ティアリスト2ページ・確かめ用のガリオ・オーグメント12ページ）と wiki（2体の本体・変更履歴・Strategy、メイヘムの調整の2ページ） |
| 送ったもの | 外部サイトに送ったのは、チャンピオン名・パッチ・オーグメント名だけです（Riot ID などは送っていない） |
| 取らなかったもの | op.gg と lolalytics（SR 用のシートを作らないため。グレイブス・ルシアン・ライズのメイヘム用と同じ） |

---

## 取り方（第30波）
- 保存: 第23波の `fetch23.py`（1ページごとに 2.5秒以上あける。保存済みは飛ばす）。

| 日時 | URL | 結果（HTTP・バイト） |
|---|---|---|
| 2026-11-30 20:34:46 | https://arammayhem.com/build/karthus/ | 200 501,515 |
| 2026-11-30 20:34:49 | https://arammayhem.com/build/sion/ | 200 506,992 |
| 2026-11-30 20:34:52 | https://arammayhem.com/tier-list/ | 200 254,747 |
| 2026-11-30 20:34:55 | https://arammayhem.com/tier-list/patch-26-23/ | 200 210,328 |
| 2026-11-30 20:34:57 | https://arammayhem.com/build/galio/ | 200 509,426 |
| 2026-11-30 20:35:00 | https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem?action=raw | 200 68,323 |
| 2026-11-30 20:35:03 | https://wiki.leagueoflegends.com/en-us/Module:ChampionData/data?action=raw | 200 392,299 |
| 2026-11-30 20:35:06 | https://wiki.leagueoflegends.com/en-us/Karthus | 200 797,265 |
| 2026-11-30 20:35:09 | https://wiki.leagueoflegends.com/en-us/Karthus/Patch_history | 200 344,449 |
| 2026-11-30 20:35:12 | https://wiki.leagueoflegends.com/en-us/Karthus/Strategy | 200 157,948 |
| 2026-11-30 20:35:14 | https://wiki.leagueoflegends.com/en-us/Sion | 200 1,061,369 |
| 2026-11-30 20:35:17 | https://wiki.leagueoflegends.com/en-us/Sion/Patch_history | 200 581,109 |
| 2026-11-30 20:35:20 | https://wiki.leagueoflegends.com/en-us/Sion/Strategy | 200 211,571 |
| 2026-11-30 20:42:05 | https://arammayhem.com/augments/arcane-axiom/ | 200 96,755 |
| 2026-11-30 20:42:08 | https://arammayhem.com/augments/its-killing-time/ | 200 129,312 |
| 2026-11-30 20:42:11 | https://arammayhem.com/augments/tooth-fairy/ | 200 100,411 |
| 2026-11-30 20:42:14 | https://arammayhem.com/augments/dive-bomber/ | 200 110,241 |
| 2026-11-30 20:42:17 | https://arammayhem.com/augments/witchful-thinking/ | 200 106,892 |
| 2026-11-30 20:42:19 | https://arammayhem.com/augments/no-mana-no-problem/ | 200 101,824 |
| 2026-11-30 20:42:22 | https://arammayhem.com/augments/forged-by-the-master/ | 200 101,172 |
| 2026-11-30 20:42:25 | https://arammayhem.com/augments/ice-cold/ | 200 127,234 |
| 2026-11-30 20:42:28 | https://arammayhem.com/augments/growth-spurt/ | 200 106,625 |
| 2026-11-30 20:42:30 | https://arammayhem.com/augments/steadfaster-presence/ | 200 94,146 |
| 2026-11-30 20:42:33 | https://arammayhem.com/augments/fortified/ | 200 93,769 |
| 2026-11-30 20:42:36 | https://arammayhem.com/augments/mystic-guard/ | 200 94,128 |
| 2026-11-30 20:57:58 | https://wiki.leagueoflegends.com/en-us/Module:MapChanges/data/aram?action=raw | 200 18,232 |

- 読み取り（第28波のスクリプトを、このセッションの作業フォルダに写して使った）
  - arammayhem のビルド: `aram_only.py`（中身は `sites_parse.aram()`）。オーグメント・コンボ欄・スキル・スタート・靴・コア・完成品。
  - arammayhem のオーグメントの説明文: ページの見出しの下の説明文を、そのまま写した（新しく書いた読み取り。下の「オーグメントの説明文」の節）。
  - wiki: `wiki_text.py` で本文をテキストにし、1体に1つのエージェントが読んだ（指示書 `wiki_brief_w30.md`。WebFetch は使っていない）。
  - wiki の ARAM の調整の元のデータ（Module:MapChanges/data/aram）: サイオンの W の言葉の確かめのために、後から1ページ取った（下の節）。
  - メイヘムの調整: `mayhem_overrides.py`（ARAM: Mayhem のページの List of mode overrides と、Module:ChampionData の aram の値）。
  - Data Dragon: 第24波の DD のまとめ（16.23.1。`digest\dd\Karthus.md`・`Sion.md`・`_items.md`）。
  - あなたの試合: `user_w30.py`（新しく書いた）。processed（11/30 03:06 の版）に、processed に無い LCU の試合を、build_dataset.py の関数でメモリ上だけ変換して足した。processed と集計表は書き換えていない。

## 結果（第30波）

### arammayhem: ティアリスト
- 見出し: 「Updated for Patch 26.23 · Data updated: 2026-11-28」。ビルドへのリンクは 173体。
- カーサス（Karthus）: #80・勝率 46.61%（パッチ 26.23 のページ）、Tier C（順位の動きの表示なし）・クラス Mage（ティアリストのページ）
- サイオン（Sion）: #78・勝率 50.15%（パッチ 26.23 のページ）、Tier C（順位の動きの表示なし）・クラス Tank（ティアリストのページ）

### arammayhem: カーサス（26.23・データ日 2026-11-28。スクリプトで取得）
- **見出し**: C・#80（Rank Δ 変化なし（表示なし））・勝率 46.61%・ピック率 12.36%
- **オーグメント**（ページ上の評価・順位 / 全体の評価・順位 / 出現率）
  - プリズム: エウレカ S-#4 / S#10 / 20.56%、究極進化 B-#27 / B-#89 / 13.73%、ジュエル ガントレット S#3 / S#9 / 10.39%、無限再帰 S#1 / S#5 / 9.49%、クエスト: ウーグレット ウィッチキャップ A+#8 / S-#20 / 5.00%、獄炎路 A+#9 / A+#22 / 4.19%
  - ゴールド: アーケイン アクシオム B+#24 / A-#58 / 22.08%、再帰 S-#6 / S#8 / 16.73%、ストームサージ アップグレード A#13 / A+#28 / 12.22%、殺戮の時 C#35 / B-#86 / 11.10%、変質: プリズム S#3 / S+#3 / 10.83%、歯の妖精 S-#7 / S-#11 / 10.43%
  - シルバー: 変力装置 S-#4 / A+#26 / 9.58%、急降下爆撃 B+#20 / B+#62 / 8.57%、魔法的思考 A#11 / A#37 / 6.53%、マナなんていらない A-#16 / A-#53 / 5.81%、ツインファイア A+#8 / A#34 / 3.82%、マスターに鍛えられて S-#5 / A+#27 / 3.29%
- **コンボ欄**（1件。説明は英語の原文）: Eureka（A・Strong）「Eureka is another excellent Karthus spike, giving him frequent ult pressure and strong snowball tempo.」
- **スキル**（最大にする順。ピック率 / 勝率）: Q＞E＞W 37.89% / 51.39%、Q＞W＞E 24.64% / 51.30%、E＞Q＞W 15.28% / 51.67%
- **スタート**（ピック率 / 勝率）: 運命の灰 → ロスト チャプター 3.30% / 48.86%、増魔の書 → ムダニ デカイ ロッド 2.41% / 48.10%、増魔の書 → ロスト チャプター 12.19% / 47.69%、増魔の書 → 運命の灰 → ロスト チャプター 5.83% / 47.70%、悲愴な仮面 0.56% / 49.58%
- **靴**: ソーサラー シューズ 12.09% / 46.61%、アイオニア ブーツ 3.96% / 43.50%、バーサーカー ブーツ 0.41% / 44.74%
- **コア上位5**: 黒炎のトーチ → ライアンドリーの仮面 → シャドウフレイム（15.83% / 55.49%）、マリグナンス → ライアンドリーの仮面 → シャドウフレイム（6.98% / 51.30%）、マリグナンス → シャドウフレイム → ラバドン デスキャップ（5.82% / 47.92%）、黒炎のトーチ → ライアンドリーの仮面 → リーライ クリスタル セプター（3.23% / 55.37%）、マリグナンス → ライアンドリーの仮面 → 黒炎のトーチ（2.55% / 51.67%）
- **完成品の上位5**: シャドウフレイム（79.78% / 52.09%）、ライアンドリーの仮面（71.20% / 53.18%）、ラバドン デスキャップ（66.48% / 51.12%）、黒炎のトーチ（57.60% / 53.73%）、マリグナンス（57.49% / 50.19%）
- **ページの履歴**（Stats history のスナップショット。日付はスナップショットの日。47件のうち 11/10 以降）

| スナップショット | パッチ | Tier・順位 | 勝率 | ピック率 |
|---|---|---|---|---|
| 2026-11-10 | 26.22 | C・#78 | 46.89% | 12.62% |
| 2026-11-12 | 26.22 | C・#80 | 46.81% | 12.60% |
| 2026-11-13 | 26.22 | C・#80 | 46.78% | 12.55% |
| 2026-11-14 | 26.22 | C・#80 | 46.76% | 12.51% |
| 2026-11-15 | 26.22 | C・#80 | 46.76% | 12.46% |
| 2026-11-16 | 26.22 | C・#80 | 46.77% | 12.40% |
| 2026-11-17 | 26.22 | C・#81 | 46.74% | 12.40% |
| 2026-11-18 | 26.22 | C・#81 | 46.71% | 12.41% |
| 2026-11-19 | 26.22 | C・#81 | 46.67% | 12.42% |
| 2026-11-20 | 26.22 | C・#83 | 46.56% | 12.34% |
| 2026-11-21 | 26.23 | C・#76 | 46.79% | 12.79% |
| 2026-11-23 | 26.23 | C・#72 | 46.83% | 12.97% |
| 2026-11-24 | 26.23 | C・#72 | 46.81% | 13.11% |
| 2026-11-25 | 26.23 | C・#72 | 46.76% | 13.00% |
| 2026-11-27 | 26.23 | C・#79 | 46.68% | 12.62% |
| 2026-11-28 | 26.23 | C・#80 | 46.65% | 12.49% |
| 2026-11-29 | 26.23 | C・#80 | 46.61% | 12.36% |
- 11/29 のスナップショットの行は、見出し（データ日 11/28）と同じ値です。11/19 の行も、第2波（データ日 11/18）の値と同じです。スナップショットの日付は、データ日の翌日とみられます（推測）。
- 同じ欄の「Recent Snapshots」（26.19〜26.23）の表示: 順位 #36 〜 #83、勝率 48.9% 〜 46.6%（表示のまま）。

### arammayhem: サイオン（26.23・データ日 2026-11-28。スクリプトで取得）
- **見出し**: C・#78（Rank Δ 変化なし（表示なし））・勝率 50.15%・ピック率 4.56%
- **オーグメント**（ページ上の評価・順位 / 全体の評価・順位 / 出現率）
  - プリズム: 大巨人 S#4 / S-#14 / 17.38%、巨人の誓い A-#24 / B+#85 / 9.00%、狂気の化学者 S-#5 / S-#15 / 7.43%、イカシアの滅亡 S-#7 / S-#21 / 6.15%、ピエロ大学 A+#12 / A+#31 / 5.06%、超特大の雪玉！ A#18 / A#61 / 4.82%
  - ゴールド: タンクエンジン S#5 / S#7 / 18.06%、ステッドファスター A#22 / A#58 / 13.50%、クエスト: 覚悟を決めろ A+#11 / S-#17 / 13.20%、アーマーインパクト A+#12 / S-#18 / 12.93%、聖体 A#21 / A#49 / 11.34%、変質: プリズム S#3 / S+#3 / 7.65%
  - シルバー: ヘビーヒッター S#3 / S-#23 / 12.77%、急降下爆撃 B+#26 / B+#83 / 9.90%、要塞化 A-#23 / A-#66 / 7.00%、猛火 アップグレード S-#7 / A+#34 / 6.64%、ミスティックガード B+#28 / B+#96 / 4.39%、脱出プラン S#2 / S-#20 / 4.22%
- **コンボ欄**（0件。説明は英語の原文）: 
- **スキル**（最大にする順。ピック率 / 勝率）: Q＞E＞W 36.45% / 51.62%、Q＞W＞E 29.19% / 51.87%、E＞Q＞W 11.75% / 51.58%
- **スタート**（ピック率 / 勝率）: クロース アーマー → チェイン ベスト 1.76% / 54.73%、ジャイアント ベルト → ルビー クリスタル 34.80% / 51.62%、ジャイアント ベルト → ルビー クリスタル → 心の鋼 0.93% / 53.16%、ジャイアント ベルト → ルビー クリスタル → バミ シンダー 0.49% / 58.50%、ジャイアント ベルト → ルビー クリスタル → 体力ポーション 7.41% / 51.13%
- **靴**: マーキュリー ブーツ 32.75% / 50.33%、プレート スチールキャップ 13.61% / 51.08%、スイフトネス ブーツ 4.40% / 49.22%
- **コア上位5**: 心の鋼 → 終わりなき絶望 → ワーモグ アーマー（13.58% / 53.99%）、心の鋼 → ワーモグ アーマー → 終わりなき絶望（9.25% / 52.70%）、心の鋼 → 終わりなき絶望 → ソーンメイル（7.94% / 52.26%）、心の鋼 → 終わりなき絶望 → ホロウ レディアンス（6.35% / 52.92%）、心の鋼 → ワーモグ アーマー → ソーンメイル（4.57% / 49.03%）
- **完成品の上位5**: 心の鋼（93.56% / 52.40%）、終わりなき絶望（63.25% / 52.92%）、ワーモグ アーマー（56.40% / 52.94%）、ソーンメイル（41.58% / 49.58%）、覇王のブラッドメイル（26.10% / 52.13%）
- **ページの履歴**（Stats history のスナップショット。日付はスナップショットの日。47件のうち 11/10 以降）

| スナップショット | パッチ | Tier・順位 | 勝率 | ピック率 |
|---|---|---|---|---|
| 2026-11-10 | 26.22 | B・#62 | 51.31% | 5.03% |
| 2026-11-12 | 26.22 | B・#64 | 51.26% | 5.01% |
| 2026-11-13 | 26.22 | B・#63 | 51.26% | 4.99% |
| 2026-11-14 | 26.22 | B・#63 | 51.24% | 4.98% |
| 2026-11-15 | 26.22 | B・#62 | 51.21% | 4.96% |
| 2026-11-16 | 26.22 | B・#64 | 51.21% | 4.94% |
| 2026-11-17 | 26.22 | B・#64 | 51.19% | 4.93% |
| 2026-11-18 | 26.22 | B・#64 | 51.17% | 4.93% |
| 2026-11-19 | 26.22 | B・#65 | 51.17% | 4.93% |
| 2026-11-20 | 26.22 | C・#82 | 50.04% | 4.94% |
| 2026-11-21 | 26.23 | C・#81 | 50.13% | 4.58% |
| 2026-11-23 | 26.23 | C・#74 | 50.18% | 4.46% |
| 2026-11-24 | 26.23 | C・#74 | 50.19% | 4.40% |
| 2026-11-25 | 26.23 | C・#74 | 50.19% | 4.42% |
| 2026-11-27 | 26.23 | C・#75 | 50.16% | 4.50% |
| 2026-11-28 | 26.23 | C・#78 | 50.15% | 4.54% |
| 2026-11-29 | 26.23 | C・#78 | 50.15% | 4.56% |
- 11/29 のスナップショットの行は、見出し（データ日 11/28）と同じ値です。11/19 の行も、第2波（データ日 11/18）の値と同じです。スナップショットの日付は、データ日の翌日とみられます（推測）。
- 同じ欄の「Recent Snapshots」（26.19〜26.23）の表示: 順位 #31 〜 #82、勝率 51.3% 〜 50.0%（表示のまま）。

### arammayhem: 確かめ（ガリオのページ。コアと完成品の表が、まだ 26.22 の値か）
- ガリオの見出し: A・#34・勝率 52.73%（データ日 2026-11-28）。
- コアの1番目: 心の鋼 → ワーモグ アーマー → 終わりなき絶望（8.75% / 53.37%）。
- 11/21 の MID シート、11/24・11/28・11/29 の保存（第26波・第28波）と同じ値です。今回も、コアと完成品の表は 26.22 の値のままとみられます（推測。ページに表のパッチは書かれていない）。
- 2体の表でも、サイオンのコアの1番目（心の鋼 → 終わりなき絶望 → ワーモグ アーマー 13.58% / 53.99%）とカーサスのコアの1番目（黒炎のトーチ → ライアンドリーの仮面 → シャドウフレイム 15.83% / 55.49%）は、第2波（11/18）の値と同じでした。

### arammayhem: オーグメントの説明文（第3波の表に無いもの。11/30 20:42 の取得）
- 出典: `https://arammayhem.com/augments/<名前>/` の見出しの下の説明文（英語の表示のまま）。全体の Tier・順位はページの表示（「Last updated」の日付）。
- 日本語名は名前の対応表（`names_en_ja.tsv`）。ページの名前に「NEW」が付くもの（26.23 で追加）は、それを外して引いた。

| 日本語名 | 英語名 | レア度 | 全体の Tier・順位（更新日） | 説明文（原文） |
|---|---|---|---|---|
| アーケイン アクシオム | Arcane Axiom | ゴールド | A-・#124（Nov 29, 2026） | Takedowns refund a portion of your Ultimate Cooldown. |
| 急降下爆撃 | Dive Bomber | シルバー | B+・#135（Nov 29, 2026） | Upon death, you explode to deal true damage equal to 20% of the target's maximum health to enemies within 500 units. |
| マスターに鍛えられて | Forged By The Master | シルバー | A+・#51（Nov 29, 2026） | Increase your Item and Augment damage by the required number of.（**説明文が途中で切れている**。数値と続きは見つからず） |
| 要塞化 | Fortified | シルバー | A・#102（Nov 29, 2026） | Gain 20 Armor, then increase your bonus Armor by 25%. |
| 成長期 | Growth Spurt | ゴールド | A-・#111（Nov 29, 2026） | Replace a summoner spell with Growth Spurt. Growth Spurt:（**説明文が途中で切れている**。数値と続きは見つからず） |
| 結氷 | Ice Cold | シルバー | A-・#121（Nov 29, 2026） | Your slowing effects reduce the movement speed of targets by an additional 100. |
| 殺戮の時 | It's Killing Time | ゴールド | B-・#186（Nov 29, 2026） | Upon casting your ultimate ability, you apply Death Mark to all enemy champions (8 second cooldown). The mark stores 40% of all post-mitigation damage you deal to the affected target, detonating after 5 seconds to deal true damage equal to the damage stored against them. |
| ミスティックガード | Mystic Guard | シルバー | B+・#155（Nov 29, 2026） | Gain 20 Magic Resist, then increase your bonus Magic Resist by 25%. |
| マナなんていらない | No Mana, No Problem | シルバー | A-・#110（Nov 29, 2026） | All mana from your items is converted to Ability Power. |
| ステッドファスター | Steadfaster Presence | ゴールド | A・#88（Nov 29, 2026） | Gain bonus Armor, Magic Resist, and Tenacity. This bonus increases when you're below 40% maximum Health. |
| 歯の妖精 | Tooth Fairy | ゴールド | S・#16（Nov 29, 2026） | Bursting enemies drops Teeth. Picking up Teeth grants you permanent Lethality and Magic Penetration. |
| 魔法的思考 | Witchful Thinking | シルバー | A・#80（Nov 29, 2026） | Grants 20 to 80 ability power. |
- 26.23 で追加された要塞化・ミスティックガード・ステッドファスターは、[メタメモ](meta_notes_26.23.md)のパッチノートの節（26.23 のオーグメント（新規））にも、同じ中身の日本語の要約があります。

### オーグメントの効果（第3波の表から写したもの。2体のページの表と、あなたの試合に出たもの）
- 出典: [メタメモ](meta_notes_26.23.md)の「### オーグメントの効果（arammayhem の説明文）」（全体の Tier・順位は 11/19 時点）。行をそのまま写した。

| 日本語名 | 英語名 | レア度 | 全体 Tier・順位 | 効果（原文） | 変更 |
|---|---|---|---|---|---|
| エウレカ | Eureka | プリズム | S #15 | Gain ability haste equal to 30% AP. |  |
| 究極進化 | Ultimate Revolution | プリズム | B- #170 | Casting your ultimate ability resets its cooldown immediately after its effect starts or has elapsed (75 second cooldown, reset upon death). |  |
| ジュエル ガントレット | Jeweled Gauntlet | プリズム | S #14 | Your abilities can now critically strike for (145% + bonus critical damage ) damage. Additionally, gain 25% (+ 4.5% per 100 AP) critical strike chance. If both Jeweled Gauntlet and Vulnerability are equipped, only rolls the critical strike chance of the augment that has the higher critical damage (or either if equal). |  |
| 無限再帰 | Infinite Recursion | プリズム | S #7 | Gain 60 ability haste, increased by 3 each time you score a champion takedown. |  |
| ウーグレット ウィッチキャップ | Quest: Wooglet's Witchcap | プリズム | S- #39 | Gain a Needlessly Large Rod. Quest: Obtain Rabadon's Deathcap and Zhonya's Hourglass. Reward: Upon completing your Quest, convert the items you obtained for the quest into Wooglet's Witchcap. |  |
| 獄炎路 | Infernal Conduit | プリズム | A+ #43 | Your Abilities apply an infinitely stacking Burn, dealing 2 to 20 (+ 2.8% bonus AD) (+ 1.2% AP) magic damage per second for 3 seconds. All your Burn effects lower your basic Ability Cooldowns by 0.08 seconds when they damage enemy champions. |  |
| 再帰 | Recursion | ゴールド | S #10 | Grants 60 ability haste. |  |
| ストームサージ アップグレード | Upgrade Stormsurge | ゴールド | A+ #53 | When Stormsurge applies Squall, it now detonates in an area, dealing additional damage and marking enemies with a secondary Squall. |  |
| 変質: プリズム | Transmute: Prismatic | ゴールド | S+ #3 | Gain one random Prismatic augment, excluding the other two offerings in your current assortment. |  |
| 変力装置 | ADAPt | シルバー | A+ #48 | Convert all of your bonus attack damage into ability power at a rate of 1 ability power per 0.6 bonus attack damage. Additionally, increase your ability power by 15%. |  |
| ツインファイア | Twin Fire | シルバー | A+ #64 | Damaging abilities launch 1 (+ 1 per 33.33% critical strike chance) firecracker missiles at the target that each deal 10 to 30 (+ 7% bonus AD) (+ 7% AP) magic damage (5 second cooldown). Additionally, gain 25% critical strike chance. |  |
| 運命の武器 | Weapon of Destiny | ゴールド | S+ #1 | The first Legendary Item you buy gets stronger stats with every takedown. | 26.22 弱体化 |
| 大巨人 | Goliath | プリズム | S #17 | Grants 35% bonus health, 15% adaptive force, and 50% increased size. |  |
| 巨人の誓い | Titan's Resolve | プリズム | B+ #136 | Gain stacks when taking or dealing damage. For every the required number of stacks, gain Adaptive Force, Armor, Magic Resist, Size, and Tenacity. Changed in patch 26.22 The Juggernauting stacks needed for each gain of Adaptive Force, Armor, Magic Resist, Size and Tenacity drop from 10 to 7. | 26.22 強化 |
| 狂気の化学者 | Mad Scientist | プリズム | S #18 | Upon acquiring this augment and each time you respawn, gain either 30% adaptive force, 20% bonus health, and 40% increased size or 70 ability haste, 40% bonus movement speed, and 40% reduced size. |  |
| イカシアの滅亡 | Icathia's Fall | プリズム | S- #27 | Quest: Icathia's Fall - Immediately: Gain a Bami's Cinder and you can purchase 2 Immolate Items. Requirement: Possess Sunfire Aegis and Hollow Radiance. Reward: These Items combine into Void Immolation. Passive - Desolate: Killing an enemy deals magic damage around them. |  |
| ピエロ大学 | Clown College | プリズム | S- #32 | Gain Shaco Backstab, Deceive and Hallucinate explosion. Replace a summoner spell with Deceive. Passive - Backstab: Your basic attacks deal 20 to 35 (+ 50% bonus AD) (+ 35% AP) bonus physical damage on-hit when hitting an enemy from behind. Active - Deceive: Become invisible for up to 3 seconds and blink to the target location within 400 units after a 0.125-second delay. Your next basic attack while in stealth deals 100 (+ 150% bonus AD) (+ 55% AP) bonus physical damage, increased to 155 (+ 232.5% bonus AD) (+ 85.25% AP) bonus physical damage if Backstab was applied (45 second cooldown). Passive - Hallucinate Death: Upon your death, release an explosion in a 350 radius of your death location, dealing 25% of target's maximum health true damage to enemies within. Additionally, you deploy a Jack in the Box at the location of your death that instantly fears nearby enemies for 1 second. This box does not attack but lasts for 3 seconds. |  |
| 超特大の雪玉！ | Biggest Snowball Ever | プリズム | A #78 | Upgrades your Mark into a massive snowball, empowering it with an increased size radius and the ability to pass through non-champions. The snowball additionally explodes upon impact of the target hit to deal 200 to 350 (+ 100% bonus AD) (+ 60% AP) magic damage to all nearby enemies, knock them up for 0.75 seconds, and slow them by 20% for 2 seconds. Additionally, your Mark cooldown is reduced equivalent to 100 ability haste. If Mark is not equipped, the summoner spell in the slot not occupied by Flash is replaced with Mark. Non-champions hit are stunned for 1.25 seconds. |  |
| タンクエンジン | Tank Engine | ゴールド | S #12 | Scoring a champion takedown generates a stack, stacking infinitely. For each stack, increase your maximum health and size by 5%. Lose 65% of stacks on death. |  |
| 覚悟を決めろ | Quest: Steel Your Heart | ゴールド | S- #23 | Quest: Obtain Heartsteel and accumulate over 300 bonus health from Colossal Consumption. Reward: Upon completing your Quest, increase the bonus health gained from Heartsteel Colossal Consumption by 200%. |  |
| アーマーインパクト | Armored Impact | ゴールド | S- #26 | Using an Ability causes your next Attack to deal additional damage based on your Armor. | 26.22 弱体化 |
| 聖体 | Celestial Body | ゴールド | A+ #65 | Gain 1250 bonus health, but reduce your damage output by 10%. |  |
| ヘビーヒッター | Heavy Hitter | シルバー | S- #24 | Basic attacks deal bonus physical damage equal to 3.5% of your maximum health. |  |
| 猛火 アップグレード | Upgrade Immolate | シルバー | S- #42 | Hollow Radiance and Sunfire Aegis grant 12 gold for each target affected by their Immolate. Also gain 250 gold. |  |
| 脱出プラン | Escape Plan | シルバー | S #20 | Upon dropping below 35% of your maximum health, gain a shield for 65% of your maximum health, 150% bonus movement speed, and reduced size (75 second cooldown). These effects all decay over 5.5 seconds. |  |
| ブルーバリア | Blue Barrier | シルバー | S- #41 | Gain a Shield whenever you cast an Ability based on the mana cost. |  |
| プロテインシェイク | Protein Shake | プリズム | B+ #131 | Gain 25% (+ 35% per 100 bonus armor) (+ 35% per 100 bonus magic resistance) heal and shield power. |  |

**同じ節の「wiki で補った数値」から写したもの**

| オーグメント | wiki の値 | arammayhem の説明文との違い |
|---|---|---|
| 巨人の誓い | 7スタックごとに、攻撃力15〜45か魔力25〜75、物理・魔法防御5〜10、サイズ10%、行動妨害耐性8%（上限は記載なし） | 説明文は数値なし |
| 聖体 | 体力 +1500、与ダメージ −10%（V26.05 で 1250 から増加） | **説明文は +1250**。食い違い |
| 猛火 アップグレード | 対象1体につき 12G（V26.05 で 10 から増加）＋250G | 同じ |
| 脱出プラン | V26.05 から、死亡してもクールダウンが戻らない | 説明文に記載なし |

### メイヘムの調整（wiki。取得 2026-11-30 20:35:03）

- 出典: [ARAM: Mayhem](https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem) の「List of mode overrides」（wikitext）と、[Module:ChampionData/data](https://wiki.leagueoflegends.com/en-us/Module:ChampionData/data) の `aram` の値。
- ページの説明（原文）: 「ARAM: Mayhem features all overrides from regular ARAM plus an additional layer of overrides for specific champions, items, and runes. Champion damage dealt modifiers apply to damage dealt by basic attacks, abilities, spells, items, and augments, while damage received modifiers only apply to basic attacks, abilities, and spells.」
- つまり、メイヘムの調整＝ARAM の調整（下の「ARAM の調整」）に、メイヘムの上乗せ（下の「メイヘムの表」）を重ねたものです。メイヘムの表に無いチャンプは、ARAM の調整のままです。
- メイヘムの表の「changed to X from Y」の Y は、ARAM の値です（X がメイヘムでの値）。
- スキルごとの ARAM の違い（Map-Specific Differences）は、各チャンプの wiki のメモにあります。

| チャンプ | ARAM の調整（Module の aram） | メイヘムの表（原文） | wiki の Last changed（Module） |
|---|---|---|---|
| カーサス（Karthus） | 与えるダメージ −7%、受けるダメージ +5% | 表に無し（ARAM の調整のまま） | V26.03 |
| サイオン（Sion） | 与えるダメージ −10%、受けるダメージ +10%、スキルヘイスト −10 | 全般: Special modifiers * Damage received changed to 0% from +10%. | V26.22 |
| シンジド（Singed。比べる相手） | 与えるダメージ ±0%、受けるダメージ +8% | 全般: Special modifiers * Damage received changed to 0% from +8%. | V26.07 |
- wiki のページの編集者の注記（原文）: 「In the table below, assume the fork date of the in-game table to be 25.17, per the latest observations」。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとみられ、今の ARAM の値と同じとは限りません。
- 同じページの「Health relic」の行（原文の要約）: 範囲の回復は、減った体力の22%（通常は16%）。マナの回復も、減ったマナの22%（通常は16%）。

### wiki: ARAM の調整の元のデータ（Module:MapChanges/data/aram。11/30 20:57 の取得）
- サイオンの W の「lesser unit」「greater unit」の定義を確かめるために取りました（サイオンの wiki の読み取りで、定義が見つからなかったため）。
- 2体の行（原文のまま）:

```
["Karthus I"] = [=[
    * Duration changed to 5 seconds.
    ]=],
["Sion I"] = [=[
    * Life steal changed to 50%.
    ]=],
["Sion W"] = [=[
    * Bonus health per lesser unit kill changed to 3.
    * Bonus health per greater unit kill changed to 8.
    * Shield health ratio changed to {{as|{{ap|6 to 10}}% '''maximum''' health|hp}}.
    ]=],
```
- 結果: ここにも「lesser unit kill」「greater unit kill」としか書かれていません。チャンピオンのテイクダウンが「greater unit」（+8）に入るかは、見つかりませんでした。
- カーサスの行は、チャンプのページの「ARAM の違い」（パッシブ「Duration changed to 5 seconds.」）と同じです。

### Data Dragon 16.23.1: スキル説明とヒント（第24波の DD のまとめ）

#### カーサス（Karthus・id Karthus・key 30）

- 称号: 死を歌う者 / タグ: Mage / 難易度: 7 / リソース: マナ
- P 怨嗟の叫び（Death Defied）: カーサスは死亡すると同時に霊体化し、その場でスキルを発動できるようになる。
- Q 根絶やし（Lay Waste）: CD 0 / 射程 875 / コスト 20/25/30/35/40 / 指定地点を時間差で爆発させ、周囲の敵にダメージを与える。命中した敵が1体の場合は与えるダメージが増加する。
- W 嘆きの壁（Wall of Pain）: CD 15 / 射程 1000 / コスト 70 / エネルギーを搾取する霊的な壁を出現させ、そこを通り抜けた敵の移動速度と魔法防御を一定時間低下させる。
- E 冒涜（Defile）: CD 0.5 / 射程 550 / コスト 30/42/54/66/78 / 自動効果として、カーサスが倒した敵から生気を奪いマナを回復する。 発動すると自身の周囲に倒した獲物の魂を召喚し、範囲内の敵にダメージを与えるがマナを著しく消耗する。
- R 鎮魂歌（Requiem）: CD 200/180/160 / 射程 10000 / コスト 100 / 3秒間の詠唱後、すべての敵チャンピオンにダメージを与える。
- allytips（味方向け）:
  - 「鎮魂歌」で異なるレーンの敵を倒す場合は、味方にタイミングを指示してもらうか、常にマップを見る癖をつける必要がある。
  - 「根絶やし」はミニオンを倒したり敵チャンピオンを牽制するのはもちろん、一瞬だが視界も取れる強力なスキルだ。
- enemytips（敵向け）:
  - カーサスは死亡後も一定時間その場に残り、スキルを発動できる。「冒涜」の発動効果も死亡時に起動されるのでカーサスの骸には近づかないこと。
  - カーサスのアルティメットスキル「鎮魂歌」に耐えられるだけの体力は常に確保しておこう。
  - そのためには回復アイテムや本拠地に帰還する等の手間を惜しんではいけない。

#### サイオン（Sion・id Sion・key 14）

- 称号: 不死身の重戦車 / タグ: Tank, Fighter / 難易度: 5 / リソース: マナ
- P 名誉ある死（Glory in Death）: サイオンは死亡後、体力が急速に減っていく状態で一時的に復活する。攻撃速度が飛躍的に上昇して通常攻撃で体力を回復するようになり、対象の最大体力に応じた追加ダメージを与える。
- Q 破滅の斧（Decimating Smash）: CD 10/9/8/7/6 / 射程 10000 / コスト 45 / サイオンが斧を振り上げ、力を溜めてから前方に振り下ろして、範囲内の敵すべてにダメージを与える。十分に力を溜めた状態で振り下ろすと、ダメージに加えて命中した敵がノックアップし、その後スタン状態になる。
- W 魂の炉心（Soul Furnace）: CD 15/14/13/12/11 / 射程 500 / コスト 75/80/85/90/95 / サイオンがシールドを張り、時間が経過するか3秒たった後に再発動すると爆発して、周囲の敵に魔法ダメージを与える。また自動効果として、敵ユニットをキルするたびにサイオンの最大体力が増加する。
- E 殺意の雄叫び（Roar of the Slayer）: CD 12/11/10/9/8 / 射程 800 / コスト 35/40/45/50/55 / サイオンが短射程の衝撃波を発射し、最初に命中した敵にダメージとスロウ効果を与え、さらに物理防御を低下させる。ミニオンおよび中立モンスターに当たった場合は長い距離をノックバックし、接触した敵すべてにダメージとスロウ効果を与え、さらに物理防御を低下させる。
- R 猪突猛進（Unstoppable Onslaught）: CD 140/100/60 / 射程 7500 / コスト 100 / サイオンが指定方向に突進し、時間とともに加速してゆく。突進中も、わずかに方向を制御できる。敵チャンピオンか壁に衝突すると停止し、敵チャンピオンの場合は突進距離に応じてダメージを与え、さらにノックアップする。
- allytips（味方向け）:
  - 「猪突猛進」中はほとんど方向の制御ができないため、まっすぐ走れるエリアを狙って発動しよう。
  - 「殺意の雄叫び」で敵の動きを鈍らせてから「破滅の斧」でダメージを与えるというコンボ技は、極めて使い勝手が良い。
  - 「魂の炉心」のシールドは残りの耐久値が表示されるので、最適なタイミングで爆発させよう。
- enemytips（敵向け）:
  - サイオンの「破滅の斧」は完全にチャージされる前に発動せざるを得ない状態に追い込むことで、威力を軽減できる。
  - サイオンを倒した時は、復活する前に迎え撃つ体勢を整えるかさっさと逃げてしまおう。

### Data Dragon 16.23.1: アイテムの説明（2体の表と、あなたの最終ビルドに出たもの。SR の行）
- 出典: 第24波の DD のまとめ（`_items.md`。HTML を除いた説明）。値が空になっている所（例: 黒炎のトーチの追加魔法ダメージ）は、DD の説明文に数値が入っていないものです。

- **黒炎のトーチ**（Blackfire Torch・2503・2800G）: 魔力80 マナ600 スキルヘイスト20 悪意の炎 ダメージスキルが3秒間、の追加魔法ダメージを与える。 黒炎 「悪意の炎」の影響を受けた敵チャンピオン、エピックモンスター、大型モンスター1体ごとに、魔力が4%増加する。
- **ライアンドリーの仮面**（Liandry's Torment・6653・3000G）: 魔力60 体力300 苦悶 ダメージスキルが敵を燃やし、3秒間、最大体力の2%の魔法ダメージを毎秒与える。 重苦 敵チャンピオンと戦闘状態の間、与えるダメージが毎秒2%(最大6%)増加する。
- **シャドウフレイム**（Shadowflame・4645・3200G）: 魔力110 魔法防御貫通15 シンダーブルーム 体力が40%未満の敵に対する魔法ダメージおよび確定ダメージがクリティカルとなり、ダメージが20%増加する。
- **マリグナンス**（Malignance・3118・2700G）: 魔力90 マナ600 スキルヘイスト15 嘲り 20のアルティメットスキルヘイストを獲得する。 憎悪の霧 アルティメットスキルでチャンピオンにダメージを与えると、対象の足元の地面が燃え上がり、3秒間、毎秒の魔法ダメージを与えて、対象の魔法防御を低下させる。
- **ラバドン デスキャップ**（Rabadon's Deathcap・3089・3500G）: 魔力130 マジカルオーパス 合計魔力を30%増加させる。
- **リーライ クリスタル セプター**（Rylai's Crystal Scepter・3116・2600G）: 魔力65 体力400 ライムフロスト 攻撃スキルが、敵に1秒間30%のスロウ効果を与える。
- **ソーサラー シューズ**（Sorcerer's Shoes・3020・1100G）: 魔法防御貫通12 移動速度45
- **アイオニア ブーツ**（Ionian Boots of Lucidity・3158・900G）: スキルヘイスト10 移動速度45 アイオニアン・インサイト 10のサモナースペルヘイストを獲得する。
- **増魔の書**（Amplifying Tome・1052・400G）: 魔力20
- **ロスト チャプター**（Lost Chapter・3802・1200G）: 魔力40 マナ300 スキルヘイスト10 啓発 レベルアップすると最大マナの20%を3秒かけて回復する。
- **運命の灰**（Fated Ashes・2508・900G）: 魔力30 発火 ダメージスキルが3秒間かけて15の追加魔法ダメージを与える。 モンスターには追加で45の魔法ダメージを与える。
- **ムダニ デカイ ロッド**（Needlessly Large Rod・1058・1200G）: 魔力65
- **悲愴な仮面**（Haunting Guise・3147・1300G）: 魔力30 体力200 狂気 敵チャンピオンと戦闘状態の間、毎秒2%の追加ダメージを与える(最大6%)。
- **ストームサージ**（Stormsurge・4646・2800G）: 魔力90 魔法防御貫通15 移動速度6% ストームレイダー チャンピオンに対して、2.5秒以内にその最大体力の25%にあたるダメージを与えると、対象に「スコール」を付与する。 スコール 2秒後、の魔法ダメージを与える。「スコール」が発動する前に対象が倒されると、周囲の敵にダメージを与える。
- **ゾーニャの砂時計**（Zhonya's Hourglass・3157・3250G）: 魔力105 物理防御 50 時間停止 2.5秒間固有時停止状態になる。
- **ヘクステック オルタネーター**（Hextech Alternator・3145・1100G）: 魔力45 レヴド チャンピオンにダメージを与えると追加魔法ダメージを与える。
- **心の鋼**（Heartsteel・3084・3000G）: 体力900 基本体力自動回復100% 巨人の食欲 対象ごとに(0秒) 数秒間、敵チャンピオンの近くにいると、その対象に行う次の通常攻撃が70 + 最大体力の6%の追加物理ダメージを与え、自身は最大体力がそのダメージの10%増加する。 ゴライアス 最大体力1000ごとに、サイズが3%増加する(最大30%)。
- **終わりなき絶望**（Unending Despair・2502・2800G）: 体力400 物理防御 50 スキルヘイスト15 苦辛 チャンピオンとの戦闘中は、4秒ごとに周囲の敵チャンピオンに魔法ダメージを与え、与えたダメージの250%にあたる体力を回復する。
- **ワーモグ アーマー**（Warmog's Armor・3083・3100G）: 体力1000 基本体力自動回復100% ワーモグの心臓 自身の増加体力が2000以上で、8秒間ダメージを受けずにいると、毎秒0の体力を回復する。 ワーモグの活力 自身のアイテム体力の12%にあたる追加体力を獲得する(0)。
- **ソーンメイル**（Thornmail・3075・2450G）: 体力150 物理防御 75 棘 通常攻撃を受けると、攻撃者に魔法ダメージを与え、対象がチャンピオンだった場合は、3秒間40%の「負傷」を付与する。
- **ホロウ レディアンス**（Hollow Radiance・6664・2800G）: 体力400 魔法防御40 スキルヘイスト10 基本体力自動回復100% 猛火 ダメージを受けるか与えると、3秒間、周囲の敵に毎秒魔法ダメージを与える。 荒涼 敵をキルすると、その周囲に魔法ダメージを与える。
- **覇王のブラッドメイル**（Overlord's Bloodmail・2501・3300G）: 攻撃力40 体力550 暴君 増加体力の2.5%を攻撃力として獲得する。 報復 減少体力の割合に応じて、攻撃力が最大10%まで増加する。
- **マーキュリー ブーツ**（Mercury's Treads・3111・1250G）: 魔法防御20 移動速度45 行動妨害耐性30%
- **プレート スチールキャップ**（Plated Steelcaps・3047・1200G）: 物理防御 25 移動速度45 プレート 通常攻撃で受けるダメージを10%軽減する。
- **スイフトネス ブーツ**（Boots of Swiftness・3009・1000G）: 移動速度55 俊足 スロウ効果が25%低下する。
- **ジャイアント ベルト**（Giant's Belt・1011・900G）: 体力350
- **ルビー クリスタル**（Ruby Crystal・1028・400G）: 体力150
- **クロース アーマー**（Cloth Armor・1029・300G）: 物理防御 15
- **チェイン ベスト**（Chain Vest・1031・800G）: 物理防御 40
- **バミ シンダー**（Bami's Cinder・6660・900G）: 体力150 スキルヘイスト5 猛火 ダメージを受けるか与えると、3秒間、周囲の敵に毎秒魔法ダメージを与える。
- **ケイニック ルーケルン**（Kaenic Rookern・2504・2900G）: 体力400 魔法防御80 基本体力自動回復100% メイジベイン 15秒間魔法ダメージを受けずにいると、魔法ダメージを防ぐシールドを獲得する。
- **詰め替えポーション**（Refillable Potion・2031・150G）: 発動効果(チャージ2回) 体力を12秒間かけて100回復する。 ショップを訪れるとチャージが補充される。

**材料（Data Dragon 16.23.1 の item.json の `from`）**

- 黒炎のトーチ（2,800G） ＝ ロスト チャプター ＋ 運命の灰
- マリグナンス（2,700G） ＝ ロスト チャプター ＋ ブラスティング ワンド
- ライアンドリーの仮面（3,000G） ＝ 悲愴な仮面 ＋ 運命の灰
- シャドウフレイム（3,200G） ＝ ヘクステック オルタネーター ＋ ムダニ デカイ ロッド
- ラバドン デスキャップ（3,500G） ＝ ムダニ デカイ ロッド ＋ ムダニ デカイ ロッド
- ロスト チャプター（1,200G） ＝ 増魔の書 ＋ サファイア クリスタル ＋ 輝きのモート
- 終わりなき絶望（2,800G） ＝ チェイン ベスト ＋ キンドルジェム ＋ ルビー クリスタル
- 心の鋼（3,000G） ＝ ジャイアント ベルト ＋ クリスタル ブレーサー ＋ ジャイアント ベルト
- ワーモグ アーマー（3,100G） ＝ ジャイアント ベルト ＋ ジャイアント ベルト ＋ クリスタル ブレーサー
- ソーンメイル（2,450G） ＝ ブランブル ベスト ＋ チェイン ベスト ＋ ルビー クリスタル

### wiki: カーサス（エージェントの読み取り。`research\karthus_wiki.md` をそのまま入れた）
#### wiki: カーサスのスキル（情報欄の「Last changed」は V26.03）
- **パッシブ**（Death Defied）: 日本語名は「怨嗟の叫び」です（DD）。
  - 発動: 致命的なダメージを受けたときです（「Upon taking fatal damage」）。
  - 効果時間: 7秒です（「zombie state for 7 seconds」）。照合: 詳しい説明文と、変更履歴 V1.0.0.118「Duration reduced to 7 seconds from 8.」で一致。短い説明文は「for a few seconds」です。
  - ARAM: 5秒です（Map-Specific Differences「Duration changed to 5 seconds.」。1か所だけ）。
  - できること: スキルをコストなしで使えます（「during which he can cast his abilities at no cost」）。照合: 短い説明文の「at no cost」と、変更履歴 V1.0.0.103「All abilties are free to cast while active.」で一致。
  - マナ: マナバーは、残り時間の目安として減っていきます（「Karthus' mana bar drains over the duration of Death Defied as an indicator of his time remaining in this state.」）。
  - E（冒涜）: 習得していれば、効果時間のあいだずっとオンのままです（「If Defile has been learned, it will remain toggled on for Death Defied's entire duration.」）。照合: E の説明の「Defile cannot be toggled off during Death Defied.」と一致。（DD）の敵向けヒントにも「『冒涜』の発動効果も死亡時に起動される」とあります。
  - R（鎮魂歌）: 霊体になって4秒たつと、R は使えなくなります（「Requiem becomes disabled after 4 seconds of the duration have elapsed.」。1か所だけ）。
  - 状態: ターゲット不可と行動妨害無効になり、受けるダメージをすべて防ぎます（「untargetable and immune to crowd control as well as prevents all incoming damage」）。
  - できないこと: 移動、通常攻撃、サモナースペル、アイテムの発動です（「unable to move, declare basic attacks, use summoner spells, and activate items」）。
  - 体力: 始まった時点で体力が1になります。体力は回復できますが、終わると必ず死にます（「Karthus can still regenerate his health over the duration, but he will always die at the end of it.」）。
  - 死亡タイマー: 霊体になった時点で始まります（ゾンビ状態の共通の注記「will start their death timer upon triggering the effect」）。
  - 細かい仕様: ターゲット不可になっても、飛んでいる弾は消えません。蘇生の効果（ガーディアン エンジェル など）が、霊体より優先されます。ほとんどのバフとデバフは消えます。
  - 霊体の間にできないこと（注記の一覧）: リコールと詰め替えポーションを使うこと、蘇生の効果を発動することです。スレッシュの Dark Passage、Catapult、ワープゲート（gates）も使えません。Rift Herald Rodeo を始めることと、ヘラルドの瞳を拾うこともできません（スキル名などは日本語名見つからず）。
  - 霊体の間に受けないもの（注記の一覧）: レナータ・グラスクの Bailout、ジリアンの Chronoshift、ケインの Umbral Trespass の対象になりません。セナの Curse of the Black Mist、アーゴットの Fear Beyond Death の鎖、イラオイの Test of Spirit の最初の弾、キンドレッドの Lamb's Respite、モルデカイザーの Realm of Death、噴水の体力回復も受けません（スキル名は日本語名見つからず）。
- **Q**（Lay Waste）: 日本語名は「根絶やし」です（DD）。
  - 欄の値: COST 20 / 25 / 30 / 35 / 40 Mana、COOLDOWN 1、CAST TIME 0.25、TARGET RANGE 875、EFFECT RADIUS 160。
  - コスト: 20/25/30/35/40 マナです。照合: 欄の値と、変更履歴 V10.25「Mana cost reduced to 20 / 25 / 30 / 35 / 40」で一致。
  - CD: 1秒です（全ランク）。照合: 欄の値、Patch history ページのホバーカード「COOLDOWN: 1」、リリース時（June 12, 2009）の「A 1 second cooldown spell」で一致。（DD）のまとめは「CD 0」で、食い違います。
  - 詠唱時間: 0.25秒です（欄の値。1か所だけ）。
  - 射程: 875 です。照合: 欄の値と、変更履歴 V1.0.0.70「Range increased to 875 from 825.」で一致。
  - 範囲: 半径 160 です（欄の値。1か所だけ）。変更履歴 V0.8.21.110 の「AoE diameter increased to 200 from 185.」は古い値で、今の値とは合いません。
  - 爆発までの遅れ: 0.528〜0.759秒です（説明文「detonates after 0.528 seconds − 0.759 seconds」。1か所だけ）。
    - HTML のツールチップは「0.5 seconds, but rounded up to the next game tick.」と「0.75 seconds, but rounded up to the next game tick.」です。
    - 注記は「The delay between the cast and the detonation is inconsistent, but always matches up with the VFX.」です。HTML では (bug) の印（「This is not intended.」）が付いています。
  - ダメージ: 40/59/78/97/116（+35% AP）の魔法ダメージです。照合: 欄の値と、変更履歴 V14.13（基本値）・V10.25「AP ratio increased to 35% AP from 30% AP.」で一致。
  - 1体だけに当たったとき: 2倍で、80/118/156/194/232（+70% AP）です。照合: 欄の値「Isolated Enhanced Damage」と、変更履歴 V14.13「Single-target damage reduced to 80 / 118 / 156 / 194 / 232」で一致。+70% AP の数字は欄の値だけです（説明文の「doubled when only one target is struck」とは合います）。
  - ダメージの扱い: 1体だけなら単体のスキルダメージ、複数なら範囲ダメージです（「Applies spell damage if it hits a single target and area damage if it hits multiple targets.」）。
  - 視界: 爆発する範囲の視界を得ます（「granting sight of the area」）。
  - 操作: いつもクイックキャストです。射程の外を指定すると、射程まで歩いてから撃ちます。パッシブの霊体の間は、最大射程の位置に撃ちます（「During Death Defied, target at maximum range (clamped)」）。
  - スペルシールド: 防がれます（Blocked）。
  - モンスターへのダメージ: 100% です（変更履歴 V13.14「Monster damage increased to 100% from 95%.」。1か所だけ）。
- **W**（Wall of Pain）: 日本語名は「嘆きの壁」です（DD）。
  - 欄の値: COST 70 Mana、COOLDOWN 15、CAST TIME 0.25、TARGET RANGE 1000。
  - コスト: 70 マナです（全ランク）。照合: 欄の値と、変更履歴 V8.21「Mana cost reduced to 70 from 100.」で一致。
  - CD: 15秒です（全ランク）。照合: 欄の値、変更履歴 V8.21「Cooldown reduced to 15 seconds from 18.」、Patch history ページのホバーカード「COOLDOWN: 15」で一致。
  - 詠唱時間: 0.25秒です（欄の値。1か所だけ）。
  - 射程: 1000 です。照合: 欄の値と、June 19, 2009 Patch「Cast range reduced to 1000 from 1200.」で一致。
  - 壁の長さ: 800/900/1000/1100/1200 です（「Wall Length」。1か所だけ）。壁の厚み: 見つからず。
  - 壁の向き: カーサスの向きに対して垂直に出ます（「perpendicular to his facing」）。
  - 壁の時間: 5秒です。照合: 説明文「lasts 5 seconds」と、変更履歴 V1.0.0.130「Wall duration reduced to 5 seconds from 7.」で一致。
  - 魔法防御低下: 25% です。照合: 説明文「25% magic resistance reduction」と、変更履歴 V14.2「Magic resistance reduction increased to 25% from 15%.」で一致。V14.2 の修正（January 24th Hotfix）の文でも、正しい倍率は 0.75 です（「no longer multiplies the magic resistance of enemies hit by 25 instead of 0.75」）。
  - スロウ: 40/50/60/70/80% です。照合: 欄の値と、June 26, 2009 Patch「Slow reduced to 40 / 50 / 60 / 70 / 80% from 80% at all ranks.」で一致。
  - 弱まった後のスロウ（Reduced Slow）: 20/25/30/35/40% です。照合: 欄の値と、変更履歴 V5.24「Wall slow is reduced to 20 / 25 / 30 / 35 / 40% after 1 second.」で一致。
  - スロウの時間: 5秒で、時間とともに弱まります（「slowed for 5 seconds, decaying over the duration」。1か所だけ）。「1秒後に弱まる」は V5.24 の変更履歴だけにあります。今の説明文は「decaying over the duration」だけです。
  - 魔法防御低下の時間: 原文は「Enemies that touch the wall are inflicted with 25% magic resistance reduction and become slowed for 5 seconds, decaying over the duration.」です。5秒が魔法防御低下にもかかるかは、この文から読み分けられません（見つからず）。
  - 回数: 1回の詠唱で、同じ敵には1回だけ効きます（「This can affect enemies only once per cast.」）。照合: 変更履歴 V1.0.0.130「Slow application changed to once from per-crossing.」と一致。
  - 視界: 柱と中央の周りの視界を得ます（「granting sight around its pillars and center」）。
  - スペルシールド: 防がれません（Not Blocked）。
- **E**（Defile）: 日本語名は「冒涜」です（DD）。
  - 欄の値: COST 30 / 42 / 54 / 66 / 78 Mana per second、CAST TIME none、STATIC COOLDOWN 0.5、EFFECT RADIUS 550。
  - コスト: オンの間、毎秒 30/42/54/66/78 マナです。照合: 欄の値と、変更履歴 V1.0.0.32「Mana cost reduced to 30 / 42 / 54 / 66 / 78」で一致。
  - CD: 0.5秒の固定 CD です（ツールチップ「Unaffected by ability haste」）。照合: 欄の値、ページ下のホバーカード「STATIC CD: 0.5」、June 26, 2009 Patch「Cooldown reduced to 0.5 seconds from 1.」で一致。
  - 範囲: 半径 550 です（欄の値。wiki の中では1か所だけ。（DD）も 550）。
  - 自動効果: 敵を倒すと、マナが 10/20/30/40/50 回復します。照合: 欄の値と、変更履歴 V13.14「Mana restored reduced to 10 / 20 / 30 / 40 / 50」で一致。
  - 自動効果の条件: オン・オフに関係なく回復します（変更履歴 V10.14「Now always restores mana on kill. Previously only when toggled off.」）。敵の建物を壊しても回復します（注記）。
  - ダメージ: 0.25秒ごとに 7.5/12.5/17.5/22.5/27.5（+5% AP）の魔法ダメージです。毎秒では 30/50/70/90/110（+20% AP）です。
    - 照合（毎秒）: 欄の値、説明文「every 0.25 seconds」、変更履歴 V10.14「Tick rate reduced to 1 per 0.25 seconds from 1 per 1.」「Total damage unchanged.」、V3.10「AP ratio reduced to 20% AP from 25% AP.」、June 19, 2009 Patch「Base damage increased to 30 / 50 / 70 / 90 / 110」で一致。
    - 1回分の数字は欄の値だけです（毎秒の値の4分の1と合います）。
  - オフにしたとき: 最後に1回分のダメージが出ます。照合: 説明文「Toggling Defile off triggers a final tick of damage.」と、変更履歴 V10.14「Deactivating Defile deals 1 tick's worth of damage.」で一致。
  - 自動でオフになるとき: マナが払えなくなったときです（「Defile is toggled off automatically if Karthus becomes unable to pay its mana cost.」）。蘇生の効果に入ったときもです（注記）。
  - パッシブの霊体の間: オフにできません（「Defile cannot be toggled off during Death Defied.」）。霊体の間の毎秒のマナの扱いは、明記が見つかりません。パッシブの「at no cost」と、マナバーが残り時間の表示になることから、払わずに続くと読めます（推測）。
  - 発動時の効果: オン・オフは、スキルの発動に数えません（「Toggled abilities do not count as ability activations」）。Spellblade（日本語名見つからず）などは起きません。
  - AP やランクの変化: オンのまま、次のダメージから反映されます（注記）。
  - ダメージの扱い: 持続する範囲ダメージ（AOE DOT damage）です。
  - スペルシールド: 防がれません（Not Blocked）。
  - 注記: 2回目以降のダメージの間隔も、Q の遅れと同じく一定ではありません（「Defile's ticks beyond the first has a similar issue.」）。
- **R**（Requiem）: 日本語名は「鎮魂歌」です（DD）。
  - 欄の値: COST 100 Mana、COOLDOWN 200 / 180 / 160、CAST TIME 0.25、EFFECT RADIUS Global。
  - コスト: 100 マナです（全ランク）。照合: 欄の値と、変更履歴 V8.21「Mana cost reduced to 100 at all ranks from 150 / 175 / 200.」で一致。
  - CD: 200/180/160秒です。照合: 欄の値、ページ下のホバーカード「COOLDOWN: 200 / 180 / 160」、変更履歴 V1.0.0.142「Cooldown increased to 200 / 180 / 160 seconds from 180 / 150 / 120.」で一致。
  - CD の始まり: 発動した時点です（HTML の COOLDOWN のツールチップ「Starts on-cast」。テキストでは落ちていました）。
  - 詠唱時間: 0.25秒です（欄の値。1か所だけ）。
  - 詠唱（チャネリング）: 3秒です（「channels for 3 seconds」。wiki の中では1か所だけ）。（DD）も「3秒間の詠唱後」です。
  - ダメージ: 200/350/500（+70% AP）の魔法ダメージです。照合: 欄の値と、変更履歴 V9.11「Base damage reduced to 200 / 350 / 500 from 250 / 400 / 550.」・V14.21「AP ratio reduced to 70% AP from 75% AP.」で一致。
  - 対象: マップ全体の、ターゲットにできる敵チャンピオン全員です（「all targetable enemy champions」）。分身にも当たります。
  - スペルシールド: 防がれます（Blocked）。
  - 予告: 詠唱の間、すべての敵チャンピオンに光の柱が降ります。ターゲット不可や死亡中の敵にも出ます。
  - 単体向けの効果: ダメージは、敵が出現した順に入ります。ルーデン エコーのような単体向けの効果は、ロード画面の一番左のチャンピオンに出ます。
  - 詠唱を止めるもの（詠唱中の表、11行）: 欄は「Disruption: Interrupted」です。表の最後の「Interrupted by」は「Death」と「Cast-inhibiting effects」です。サモナースペルの行の「Interrupted by」には、フラッシュだけが載っています。
  - 詠唱中にできないこと: 通常攻撃、スキル、移動です。テレポート、リコール、Hexflash（ルーン「ヘクステックフラッシュネイター」の効果）も使えません。下の3つ以外のアイテムの発動もできません。
  - 詠唱中に使えるもの: アイテムはシュレリアの戦歌、妖夢の霊剣、ランデュイン オーメンです。消耗品も使えます。サモナースペルはバリア、クラリティ、クレンズ、イグゾースト、ゴースト、ヒール、イグナイト、スマイトです。
  - パッシブとの関係: 霊体になって4秒たつと、R は使えません（パッシブの説明。1か所だけ）。霊体中のカーサスの R は、チャンピオン以外に化けたニーコに当たりません（注記。HTML では (bug) の印）。
- **基本ステータス**:
  - 体力 620（+110）、マナ 467（+31）、体力回復 6.5（+0.55）、マナ回復 8（+0.8）です。かっこ内はレベルごとの成長値です。体力回復とマナ回復は5秒あたり（HP5・MP5）です。
  - 物理防御 21（+4.7）、魔法防御 30（+1.3）、攻撃力 46（+3.25）、移動速度 335、通常攻撃の射程 450 です。
  - 攻撃速度は基本 0.625、増加攻撃速度 +2.11%（レベルごと）、AS ratio は N/A（基本値と同じ）、Windup 34.375% です。通常攻撃の弾速は 1500 です。
  - 大きさ: Gameplay radius 65、Select. radius 100、Pathing radius 35、Select. height 150、Acq. radius 450 です。
  - 照合（情報欄と変更履歴で一致）: 体力 620（V12.10）、+110（V12.13）、マナ 467（V8.9）、+31（V12.22）、マナ回復 8（V8.9）、体力回復 6.5（V8.3）、物理防御 21（V12.13）、+4.7（V12.10）、攻撃力 46（V11.1）、魔法防御の成長 1.3（V12.10）、移動速度 335（V10.14）、弾速 1500（V13.22）。
  - 1か所だけ（情報欄だけ）: 魔法防御 30、攻撃力の成長 3.25、体力回復の成長 0.55、マナ回復の成長 0.8、射程 450、攻撃速度 0.625、+2.11%、Windup。
  - ARAM の調整（情報欄の Special statistics の ARAM タブ）: 与ダメージ −7%、被ダメージ +5% です（表示は「Damage Dealt -7%」「Damage Received +5%」。1か所だけ）。
    - タブの名前は、HTML の data-title で確かめました。テキストでは名前が落ちていました。
    - タブは7つです（Swiftplay、ARAM、Arena、Nexus Blitz、One For All、Ultra Rapid Fire、Ultimate Spellbook）。Swiftplay タブは空です。ARAM 以外は使いません。
  - 情報欄のほかの値: クラスは Battlemage（旧分類は Mage）です。リソースはマナ、遠隔、適応タイプは魔法です。
- **変更履歴**:
  - V26.19〜V26.23: 読めた範囲に変更なし。Patch history ページ（927行）を最後まで読みました。いちばん新しい項目は V26.03「Bug Fix: Fixed an issue where his first encounter with Varus VO would fail to play.」（ボイスのバグ修正）です。その次は V25.18（W の見た目のバグ修正）、V14.24（Q のバグ修正）です。本ページの「Patch history」の節も同じ内容でした。
  - 今のプレイに大きく関わる変更 1: V14.21 R「AP ratio reduced to 70% AP from 75% AP.」
  - 今のプレイに大きく関わる変更 2: V14.13 Q「Base damage reduced to 40 / 59 / 78 / 97 / 116 from 43 / 62 / 81 / 100 / 119.」「Single-target damage reduced to 80 / 118 / 156 / 194 / 232 from 86 / 124 / 162 / 200 / 238.」です。V14.11 に続く2回目の弱体化です。

#### wiki: モード別の違い（Map-Specific Differences）
| スキル | 違い（原文） |
|---|---|
| パッシブ | Swiftplay differences: 記載なし / ARAM differences: 「Duration changed to 5 seconds.」 |
| Q | Swiftplay differences: 記載なし / ARAM differences: 記載なし（Arena differences だけ。使わない） |
| W | Swiftplay differences: 記載なし / ARAM differences: 記載なし（Arena differences だけ。使わない） |
| E | Swiftplay differences: 記載なし / ARAM differences: 記載なし（Map-Specific Differences の欄そのものが無い） |
| R | Swiftplay differences: 記載なし / ARAM differences: 記載なし（Arena differences だけ。使わない） |

- **情報欄の Special statistics**（スキルの欄ではない）: Swiftplay タブは空です。ARAM タブは「Damage Dealt -7%」「Damage Received +5%」です（基本ステータスの項と同じ）。
- **ARAM: Mayhem** の記載: 読めた範囲に無し（HTML で「Mayhem」を探しても0件）。
- **ARAM の霊体（5秒）と R**: SR の「霊体になって4秒たつと R が使えない」が、ARAM の5秒でどう変わるかは記載なし。R の詠唱は3秒で、詠唱は死亡で止まります。そのため、ARAM では霊体になって約2秒以内に R を始めないと、詠唱が終わる前に霊体が切れます（推測）。
- **HTML で確かめたこと**: Map-Specific Differences の欄は4つです（パッシブ・Q・W・R）。中の見出しは、ARAM が1つ（パッシブ）、Arena が3つ（Q・W・R）です。ほかに情報欄の Arena タブに「Arena differences」が1つあります。テキストで落ちていたツールチップは、R の「Starts on-cast」、E の「Unaffected by ability haste」、Q の遅れの2つ、(bug) の印4つです。
- **読めた範囲**:
  - `Karthus.txt` 1〜2357行（全部。oldid=3892644。HTML のフッターは「last edited on 2 May 2025, at 11:27」）。
  - `Karthus_Patch_history.txt` 1〜927行（全部。oldid=4001372。フッターは「last edited on 20 March 2026, at 12:41」）。
  - `Karthus_Strategy.txt` 1〜191行（全部。oldid=3841199）。
  - `dl/wiki/Karthus.html` は Grep で一部だけ（上の「HTML で確かめたこと」と、R の詠唱中の表）。保存は 2026-11-30 20:35 です。

#### wiki: Strategy（最終編集 2024-12-16 01:03。アーカイブ）
- 最終編集: HTML のフッター「This page was last edited on 16 December 2024, at 01:03.」です（テキストには無し）。
- アーカイブ: はい。冒頭のバナーに「the League of Legends Wiki has decided to retire strategy pages」「This page continues to exist for archive purposes.」とあります。
- 戦い方（Champion Spotlight）: Q を何度も当てて、相手を少しずつ削ります。1体だけに当てると、ダメージが増えます。
- 戦い方（Champion Spotlight）: 味方が仕掛けたら、W で足止めします。そこで E をオンにして、範囲ダメージを出します。逃げられても、R でマップ全体の敵を狙えます。
- カーサスを使うとき: R で離れた場所の敵を倒すには、味方にタイミングを教えてもらいます。Q はミニオンを倒すのにも、敵への牽制にも強いスキルです。
- カーサスと戦うとき: カーサスは倒された後も、しばらくスキルを使えます。死体から離れます。
- カーサスと戦うとき: R に耐えられる体力を、いつも残します。回復のために早めに帰ることも必要です。
- 対策: R で倒されずに済むかもしれないものとして、ゾーニャの砂時計の発動、バンシー ヴェールのスペルシールド、ガーディアン エンジェルが挙がっています（「can potentially avoid being killed」）。多くのチャンピオンのスキルも挙がっています（26体の例の一覧）。回復やシールドで耐えられることもあります。
- 対策: カーサスは R だけではありません。E の範囲ダメージと、孤立した相手への Q も痛いです。
- 対策: Q は避けられます。動き続けて、Q をかわします。一気に詰めて、Q を当てにくくする手もあります。
- 対策: ソラリのロケットは、範囲ダメージと R の両方に効きます。そのため、カーサス相手によく買われます。
- 対策: 機動力の高いチャンプ（リー・シン、ヤスオ）やアサシン（ゼド、ルブラン）は、Q を避けて詰められます。カーサスは柔らかいので、倒されやすいです。ダッシュは、W のスロウをおおむね無視できます。
- 使わないもの: おすすめアイテムの表（Summoner's Rift、Twisted Treeline、Howling Abyss）は、立ち回りの説明ではないので要約しません。表の Oracle's Extract と Athene's Unholy Grail は、名前の対応表にありません（日本語名見つからず）。

#### 取得できなかった項目（wiki・カーサス）
- W の壁の厚み: 見つからず。ページにあるのは長さ（Wall Length）だけです。
- W の魔法防御低下の効果時間: 見つからず。原文の1文からは、5秒がスロウだけにかかるのか、両方にかかるのかを読み分けられません。
- W の Reduced Slow に変わる時刻: 今の説明文には見つからず。変更履歴 V5.24 だけに「after 1 second」とあります。
- ARAM の霊体（5秒）での R の使用制限: 見つからず。SR の「4秒」が ARAM でどうなるかは書かれていません。
- 霊体の間の E の毎秒のマナコスト: 明記は見つからず。
- Swiftplay の違い: すべてのスキルと情報欄で記載なし。
- E の Map-Specific Differences: 欄そのものがありません。
- ARAM: Mayhem の記載: 読めた範囲に無し。
- Strategy の最終編集日: テキストには無し。HTML のフッターから取りました。
- Strategy の Tricks の「Ability Usage」「Mastery Usage」「Item Usage」: 中身が空でした（HTML でも空の項目）。
- 1か所だけの値（2か所目が見つからず）:
  - Q: 詠唱時間 0.25、範囲 160、遅れ 0.528〜0.759秒、単体時の +70% AP の数字、モンスターへのダメージ 100%。
  - W: 詠唱時間 0.25、壁の長さ 800〜1200、スロウの時間 5秒。
  - E: 範囲 550、1回分のダメージの数字。
  - R: 詠唱時間 0.25、詠唱 3秒（（DD）とは一致）。
  - パッシブ: R が使えなくなる4秒、ARAM の5秒。
  - ARAM の与ダメージ −7%・被ダメージ +5%、基本ステータスの一部（上の「1か所だけ」の行）。
- 食い違い: Q の CD です。wiki は1秒（欄の値、ホバーカード、リリース時の説明）です。（DD）のまとめは「CD 0」です。

### wiki: サイオン（エージェントの読み取り。`research\sion_wiki.md` をそのまま入れた）
#### wiki: サイオンのスキル（情報欄の「Last changed」は V26.22）
- **パッシブ**（Glory in Death／名誉ある死）
  - 発動: 致死ダメージを受けると、1.5秒のステイシスに入り、そのあとゾンビ状態で復活します（「Upon taking fatal damage, Sion enters stasis for 1.5 seconds to reanimate into a frenzy」）。1.5秒は1か所だけです。
  - 復活したときの体力: 最大体力の100%まで戻ります（「restoring 100% of his maximum health」）。この回復は、重傷の影響を受けません（注記）。
  - 体力の減り方: 0.264秒ごとに 2 – 21（レベルで変わる）を失います。2回目からは、1回ごとに「70% of the base value」「1.4 – 14.7 (based on level)」ずつ増えます（2つ並ぶのは wiki の表示の切り替えです）。
    - HTML の式は「2 + (19-2)/17*(x-1)」で、値はレベル1〜20 の20個です。レベル18 で 19、レベル20 で 21 です。増える量も同じ形で、レベル18 で 13.3、レベル20 で 14.7 です。
    - 変更履歴では、V25.16 が「2 – 19 (based on level)」、V4.20 が増える量「1.4 – 13.3 (based on level)」です。ページの表示（上限 21・14.7）とは食い違います（両方を記録）。
    - 0.264秒の間隔は、本文と、HTML の60秒合計の式（floor(60/0.264)）で一致します。
  - 長さの上限: 60秒です。生きていても、60秒で死にます（「capped 60 seconds duration」）。注記の2か所で一致します。
    - 「60秒で 41.8k – 490.9k の体力を失う」という記載は、HTML の式が旧値（2.3 – 24.4。V25.16 より前の値）のままです。今の値ではありません。
  - 回復: 体力自動回復と、受ける回復は 0% になります。ライフスティールとオムニヴァンプだけは効きます（本文と注記で一致）。味方からの回復も 0% です。
    - スピリット ビサージュと不滅の道の回復の補正は、足し算で効きます。このため、体力自動回復が 0 より大きくなります（注記）。
  - できること: 移動、通常攻撃、アイテムのアクティブだけです（「Sion can only move and use his basic attacks and item actives」）。
  - スキル: すべて Death Surge（日本語名見つからず）の1回に置き換わります。
  - サモナースペル: 死んだ時点で CD が4秒に延び、そのあともリスポーンまで使えません（1か所だけ）。
  - そのほかできないこと: リコール、詰め替えポーション、復活の効果、スレッシュの Dark Passage（日本語名見つからず）に乗ること（「Zombie info」の一覧）。ジリアンの Chronoshift、レナータ・グラスクの Bailout（日本語名見つからず）の対象にもなりません。
  - 攻撃速度: 1.75 で固定です（最小と最大を両方 1.75 にする。本文と注記で一致）。ほかの攻撃速度の増減は効きません。
    - ヘイルブレードだけは、1.75 を超えられます。終わると上限は 3.0 に戻り、1.75 より下にはなりません（注記）。
  - ライフスティール: 100%（1か所だけ）。**ARAM では 50%**です。
  - 追加ダメージ: 通常攻撃に、対象の最大体力の 10% の物理ダメージ（on-hit）が付きます（10% は1か所だけ）。チャンピオン以外には上限 75 です（本文と V9.15 で一致）。
    - この追加ダメージには、ライフスティールが効きません（注記「unaffected by life steal」）。
  - ゴースト化: ユニットをすり抜けます（1か所だけ）。
  - 建物へのダメージ: 40% に下がります（本文と V12.9 で一致）。タワー以外の建物には、最大体力の追加ダメージも入ります（注記）。
  - マナ: ゾンビ状態の始まりで 0 になります。マナ自動回復は続きます（1か所だけ）。
  - 死亡タイマー: 死んだ時点から進みます。ゾンビ状態が死亡タイマーより長く続くと、終わった瞬間に復活します（注記）。
  - Death Surge（日本語名見つからず）:
    - 欄の値: CD 100 秒（wiki では欄だけ）。
    - 効果: 移動速度 +67% で、2.376秒かけて減ります。67% は本文と注記で一致します。
    - 注記によると、本来は 75% の予定です（「intended to grant 75% decaying movement speed, but instead grants 67%」）。
    - HTML のツールチップ: 0.26秒後に 67% になり、約0.26秒ごとに 59/51/43/35/27/19/11/3% と減って、2.64秒で 0% です。少し遅れて付きます（注記「after a brief delay」）。
    - 使い方: スキルを1つ以上覚えていれば、どのスキルキーでも使えます。CD はすべてのキーで共通です。
    - 死ぬと CD は戻ります。スキルヘイストが効きます（注記）。
- **Q**（Decimating Smash／破滅の斧）
  - 欄の値: コスト マナ 45、CD 10/9/8/7/6 秒、詠唱時間 なし、射程 500 – 850（ため時間で変わる）、幅と角度は「See notes」。
    - 照合: コスト 45 は欄と V5.5 で一致します。CD は wiki では欄だけです（DD と一致）。
    - CD は、効果が終わってから始まります（HTML のツールチップ「Starts post-effect」）。
  - ため: 最大2秒です。0.25秒ごとに、範囲・打ち上げの時間・スタンの時間・ダメージが増えます（2秒は1か所だけ。ツールチップのため時間も2秒まで）。
    - 再発動で放ちます。時間が切れると、自動で放ちます。
  - ため中の制限（ページの表）:
    - 移動と通常攻撃はできません。
    - W とその再発動は使えます。E と R は使えません。
    - アイテムはすべて使えません。消耗品も使えません。
    - サモナースペルは、バリア・クラリティ・クレンズ・イグゾースト・ゴースト・ヒール・イグナイト・スマイトが使えます。フラッシュ・テレポート・リコールは使えません。マークの記載はありません。
  - 射程のツールチップ: ため 0 / 0.25 / 0.5 / 0.75 / 1 秒で、500 / 500 / 675 / 762.5 / 850 です。
  - 範囲の形（注記。1か所だけ）: 16度の扇形で、サイオンの中心の800後ろから始まります。白い扇の半径は 720、黄色い扇の半径は 1550、青い範囲の半径は 855 です。
    - 欄の 850 と、注記の 855 は、別の記載として両方を記録します。
  - ダメージ（物理。係数は攻撃力の合計）:
    - 最小: 30/45/60/75/90（+攻撃力の 40/50/60/70/80%）。基礎値は V26.13、係数は V14.6 と一致します。
    - 最大: 90/155/220/285/350（+攻撃力の 120/150/180/210/240%）。基礎値は V13.1、係数は V14.6 と一致します。
    - 基礎値の最大の増え方: 200/244.44/266.67/280/288.89%。係数は最大 +200% です。
  - 相手ごとの倍率: モンスターへ 165%（V25.23 と一致）、ミニオンへ 60%（1か所だけ）。
  - 1秒未満で放つ: 斧を振り回し、50% のスロウを 0.25秒与えます（1か所だけ）。打ち上げとスタンはありません。
  - 1秒以上ためる: 斧を叩きつけ、打ち上げ 0.5 – 1 秒と、スタン 1.25 – 2.25 秒を与えます（ため時間で変わる）。
    - ツールチップ: ため 1 / 1.25 / 1.5 / 1.75 / 2 秒で、打ち上げ 0.5 / 0.63 / 0.75 / 0.88 / 1 秒、スタン 1.25 / 1.5 / 1.75 / 2 / 2.25 秒です。
    - 1秒の合図: 斧が光り、地面の表示が明るくなります。1秒の条件は、本文と注記で一致します。
    - 強靭（Tenacity）: 打ち上げとスタンは同時に始まり、スタンの方が長いです。このため、強靭がよく効きます。上限は「60%-55.5%」で、打ち上げとスタンの時間の比と計算が合います。
    - 打ち上げを無効にする効果（displacement immunity）は、スタンも防ぎます。
  - 中断: ため中に中断されると、CD は 2秒になります（本文、注記、V8.3 で一致）。
    - 例外（注記）: アーリの Charm、ノーチラスの Dredge Line、ザックの Stretching Strikes で中断されると、CD は全部かかります（スキル名は日本語名見つからず）。
    - グラガスの Body Slam、シェンの Shadow Dash、ヴァイの Vault Breaker は、放った直後に当たっても CD を 2秒にします（スキル名は日本語名見つからず）。
  - 放つときの硬直: 自分も 0.25秒動けません。この間、W は使えます。E と R は使えず、先行入力もされません（1か所だけ）。
  - 見え方: 予告の表示は、敵がサイオンを見えているときだけ見えます。1秒以上ためて放つと、当たった相手の上の演出しか残りません。
  - 防がれ方: スペルシールドで防がれます。飛翔体を止める効果では防がれません（「Projectile: Not Blocked」）。妨害（Disruption）で中断されます。
- **W**（Soul Furnace／魂の炉心）
  - 欄の値: コスト マナ 75/80/85/90/95、CD 15/14/13/12/11 秒、詠唱時間 なし、効果範囲 525。
    - 照合: コストは V26.13、CD は V9.3 と一致します。効果範囲 525 は1か所だけです（DD の射程は 500）。
    - CD は、シールドが消えてから始まります（注記と、HTML の「Starts post-effect」で一致）。
  - 自動効果（最大体力）: 敵を倒すたびに +4 です。大型の敵と、敵チャンピオンのテイクダウンでは +15 です（本文、注記の一覧、V8.16 で一致）。**ARAM では 3 と 8**です（原文は「lesser unit kill」「greater unit kill」だけです）。
    - チャンピオンのテイクダウンが ARAM の 8 に入るかは、原文に明記がありません。同じページの Arena の行は「per champion takedown」と別の言い方をしています。
    - +15 になる相手（注記の一覧）: チャンピオン（キルとアシスト）、大型ミニオンと大型モンスター（召喚したリフトヘラルドと、ピットのリフトヘラルドを含む）、大型ペット（アニーの Tibbers、アイバーンの Daisy、ヨリックの The Maiden。日本語名見つからず）。
    - +4 になる相手: ミニオン、小型と中型のモンスター（下の「増えない相手」を除く）、ワードとチャンピオンが出すユニット（例: ティーモの Noxious Trap、ガングプランクの Powder Keg、ヨリックの Dark Procession。日本語名見つからず）、ペット全般（上と下の例外を除く）、クローン。
    - 増えない相手: タワー（アジールの Sun Disk を含む）とほかの建物、ジャングルの植物、ヴォイドマイト、踏んで壊れるもの（ザイラの種、ザックの粘液、レク＝サイのトンネル）。
    - 条件: W を覚えてから貯まります。サイオンのダメージなら、何で倒してもかまいません（通常攻撃、スキル、サモナースペル、アイテムのアクティブ）。
    - 数えないもの: 人工的に移されたラストヒット、倒れたときに復活する相手。
    - 「大型ミニオン」がどのミニオンかは、ページに書かれていません。
  - アクティブ: シールドを最大 6秒張ります（6秒は1か所だけ）。3秒たつと再発動できます（本文と V5.8 で一致）。時間が切れると、自動で再発動します。
    - 再発動できるのは、シールドが残っている間だけです（「can be recast after 3 seconds while the shield holds」）。
    - シールド量: 60/75/90/105/120（+AP の 40%）（+最大体力の 8/10/12/14/16%）。基礎値と体力の比率は V14.6 と一致します。AP 40% は1か所だけです。**ARAM では体力の比率が 6/7/8/9/10%**です。
    - シールドの残りの量は、バフのアイコンに出ます（注記）。
    - 張ったあとに AP や体力が増えても、シールドの量は変わりません。爆発のダメージは変わります（注記）。
  - 再発動（爆発）: シールドを消して、周りの敵に魔法ダメージを与えます。
    - ダメージ: 40/65/90/115/140（+AP の 40%）（+対象の最大体力の 14%）。14% は V14.14 と一致します。基礎値と AP 40% は1か所だけです。
    - 上限: ミニオンとモンスターには 400 です（1か所だけ）。
    - サイオンが死んだとき、シールドが残っていれば、3秒より前でも自動で爆発します（注記）。
  - 両方の発動とも、ほかのスキルの最中に使えます（Q のため中、R の突進中も）。
  - 防がれ方: スペルシールドで防がれます。
- **E**（Roar of the Slayer／殺意の雄叫び）
  - 欄の値: コスト マナ 35/40/45/50/55、CD 12/11/10/9/8 秒、詠唱時間 0.25秒、射程 800 • 1350、効果範囲 130、幅 160、弾速 1800。
    - 照合: コストは V5.5 と一致します。CD は wiki では欄だけです（DD と一致）。詠唱時間・効果範囲・幅・弾速は欄だけです。
    - 欄の内訳（HTML のツールチップ）: 800 は叫びの射程、1350 は飛ばしたミニオンの最大距離、130 は飛ぶミニオンの当たり判定の半径です。800 は欄だけ（DD は 800）、1350 は欄と本文で一致します。
  - 対象: 最初に当たった敵1体です。
  - ダメージ: 魔法 65/100/135/170/205（+AP の 55%）。V8.10 と一致します。
  - スロウ: 40/45/50/55/60%（1か所だけ）を 2.5秒（本文と V8.10 で一致）。
  - 物理防御低下: 25% を 4秒。25% は V25.16、4秒は V8.10 と一致します。
  - ミニオンか、エピックでないモンスターに当たったとき:
    - そのユニットを 0.75秒スタンし（1か所だけ）、さらに最大 1350 吹き飛ばします。地形は越えません。
    - 飛ばされたユニットが通った敵にも、E の効果（ダメージ・スロウ・物理防御低下）が入ります。物理防御低下は、V8.10 から通り道の全員に付きます。
    - 通り道の周りの視界を、少しの間得ます。
    - 飛ばしたユニットは、ヤスオの Wind Wall（日本語名見つからず）などで止まりません。最初の叫びは止まります。
  - 防がれ方: スペルシールドで防がれます。
- **R**（Unstoppable Onslaught／猪突猛進）
  - 欄の値: コスト マナ 100、CD 140/100/60 秒、詠唱時間 なし、旋回速度 8.3°/秒。
    - 照合: コストと CD は wiki では欄だけです（DD と一致）。旋回速度 8.3°/秒も欄だけです。CD は効果が終わってから始まります（ツールチップと注記で一致）。
    - 射程の欄はありません。変更履歴 V9.22 に「Cast range increased from 7500 to 25000 units.」とあるだけです（DD は 7500）。
  - 発動: 行動妨害無効とゴースト化を得ます。少し遅れて、カーソルの方向へ最大 8秒突進します（1か所だけ）。0.4秒たつと再発動できます（1か所だけ）。
  - 速さ: 発動したときの移動速度から、0.1秒ごとに +40 され、最大 950 です（+40 は1か所だけ。950 は本文と注記で一致）。移動速度の上限や、ほかの増減の影響は受けません（ナミの Surging Tides だけ例外。日本語名見つからず）。
  - 曲がり方: ゆっくりしか曲がれません。ミニマップや味方の顔の上にカーソルを置いても、方向は崩れません（注記）。
  - 止まる条件:
    - 敵チャンピオンか地形にぶつかると、その場で叩きつけて終わります。
    - 地形にぶつかると、自分が 0.5秒スタンします（1か所だけ）。
    - 地形にぶつかったときの叩きつけは、敵を打ち上げず、スタンもしません（注記）。
    - 再発動したときと、8秒の終わりには、300 前に跳び、0.55秒後に着地して叩きつけます（1か所だけ）。
    - 行動妨害無効なのに中断されたときと、突進の開始から 0.25秒以内に Q を使ったときも、跳びます。ぶつかったときと死んだときは、跳ばずにすぐ効果が出ます。
  - 行動妨害無効: 跳び終わると無くなります（注記）。グラウンド（Grounded）中は使えません（欄の「Counters」）。妨害（Disruption）では中断されません。
  - 突進中の制限（ページの表）: W とその再発動は使えます。Q と E は使えません。アイテム・消耗品・サモナースペルは、すべて使えません。移動の指示はできません。
  - ダメージ（物理。係数は増加攻撃力）: ため時間で 0% – 200% 増え、3秒で最大です。注記とツールチップで一致します（0 / 1 / 2 / 3 秒で 0 / 66.67 / 133.33 / 200%）。
    - 最小: 150/300/450（+増加攻撃力の 40%）。基礎値は1か所だけです（最大の値と +200% の計算は合います）。40% は V26.21 の注記「40-120%」と一致します。
    - 最大: 450/900/1350（+増加攻撃力の 120%）。V26.21 と一致します。
  - 叩きつけ: 当たった敵（タワーを含む）に同じダメージを与え、40/45/50% のスロウを 3秒かけます（1か所だけ）。
    - 内側の小さい範囲の敵は、0.5秒かけてサイオンの方へ引き寄せられ（打ち上げの扱い）、少し遅れて 0.25 – 1.75 秒スタンします（ため時間で変わる）。
    - スタンのツールチップ: 0 / 1 / 2 / 3 秒で 0.25 / 0.75 / 1.25 / 1.75 秒です。V10.5 と V12.14 でも一致します。
    - 引き寄せを 0.5秒より前に解除しても、スタンは入ります。打ち上げを無効にする効果は、スタンも防ぎます（注記）。
  - 突進で当たったチャンピオン以外は、打ち上げません。同じ敵には、1秒に1回だけ当たります（注記の2か所で一致）。
  - 発動すると、マップ全体に警告の音が聞こえます。
  - 防がれ方: スペルシールドで防がれます。
- **基本ステータス**（情報欄。カッコ内はレベルごとの成長）
  - 体力 655（+95）、マナ 400（+52）、体力自動回復 9（+0.8）、マナ自動回復 8（+0.6）。
  - 物理防御 36（+4.2）、魔法防御 32（+2.05）、攻撃力 68（+4）。
  - 移動速度 345、通常攻撃の射程 175（近接）。
  - 攻撃速度 0.679、攻撃速度の成長 +1.3%、ウインドアップ 24.909%、攻撃速度の比率 N/A。
  - ゲーム上の半径 80。
  - 照合: 次の値は変更履歴と一致します。体力 655（V13.1）、+95（V26.21）、マナ 400 と +52（V12.23）、体力自動回復 9（V25.04）と +0.8（V4.20）、マナ自動回復 8（V9.16）、物理防御 36（V25.04）、+4.2 と +2.05（V12.10）、攻撃力 68（V7.22）、魔法防御 32（V11.1）、移動速度 345（V1.0.0.152）、射程 175（V5.23）。
  - 1か所だけの値: 攻撃力の成長 +4、マナ自動回復の成長 +0.6、攻撃速度 0.679、攻撃速度の成長 +1.3%。
  - **ARAM の補正**（情報欄の「Special statistics」）: 与えるダメージ −10%、受けるダメージ +10%、スキルヘイスト −10。
    - テキストではモードの名前が落ちていたので、HTML のタブ名「ARAM」で確かめました。Swiftplay のタブは空です。
  - 情報欄のそのほか: クラス Vanguard、旧クラス Tank と Fighter、リソース マナ、近接、適応型 物理。
- **変更履歴**（チャンプのページの「Patch history」節は、変更履歴のページの「Current version」（V26.22〜V4.18）と同じ内容でした）
  - V26.19〜V26.23 にあるのは、V26.22 と V26.21 だけです。V26.19・V26.20・V26.23 の記載はありません。
  - V26.22（R）: 「Bug Fix: Fixed a bug where the SFX was not audible in Spectator Mode.」数値の変更はありません。
  - V26.21（基本ステータス）: 「Health growth increased to 95 from 87.」
  - V26.21（R）: 「Base damage modifier increased to 0% – 200% (based on channel time) from 0% – 166.67%.」「Maximum base damage increased to 450 / 900 / 1350 from 400 / 800 / 1200.」「Bonus AD modifier increased to 0% – 200% (based on channel time) from 0% – 100%.」「Maximum bonus AD ratio increased to 120% bonus AD from 80%.」
    - 同じ版の不具合修正: ツールチップの増加攻撃力の係数を、正しい「40-120%」に直しました（V25.16 からは「60%-120%」と出ていました）。敵が聞く R の効果音を、元のスキンの音にしました。
  - それより前で、今のプレイに大きく関わるもの:
    - V26.13: Q「Minimum base damage reduced to 30 / 45 / 60 / 75 / 90 from 40 / 60 / 80 / 100 / 120.」、W「Mana cost increased to 75 / 80 / 85 / 90 / 95 from 65 / 70 / 75 / 80 / 85.」
    - V25.16: パッシブ「Base health cost per tick reduced to 2 – 19 (based on level) from 2.3 – 24.4 (based on level).」、E「Armor reduction increased to 25% from 20%.」

注: 出典はすべて LoL wiki（英語版。2026-11-30 20:35 に保存したページ）です。「照合」は、同じ wiki の中で値が2か所以上にあるかどうかです。（DD）は Data Dragon の値で、照合の数には入れていません。「ARAM では」と太字で書いた値は、ARAM で変わる値です（下の表）。メイヘム独自の調整は、別のスクリプトでまとめます。

#### wiki: モード別の違い（Map-Specific Differences）
| スキル | 違い（原文） |
|---|---|
| パッシブ | Swiftplay differences: 記載なし / ARAM differences: 「Life steal changed to 50%.」 |
| Q | Swiftplay differences: 記載なし / ARAM differences: 記載なし（Arena differences だけあり。使わない） |
| W | Swiftplay differences: 記載なし / ARAM differences: 「Bonus health per lesser unit kill changed to 3.」「Bonus health per greater unit kill changed to 8.」「Shield health ratio changed to 6 / 7 / 8 / 9 / 10% maximum health.」（Nexus Blitz・Arena の違いもあり。使わない） |
| E | Swiftplay differences: 記載なし / ARAM differences: 記載なし（Arena differences だけあり。使わない） |
| R | Swiftplay differences: 記載なし / ARAM differences: 記載なし（Arena differences だけあり。使わない） |

- W の「lesser unit」は通常 +4 の相手、「greater unit」は通常 +15 の相手（チャンピオンのテイクダウンを含む）にあたると読めます（推測）。ページに定義はありません。
- スキルの違いとは別に、情報欄の ARAM の補正（与えるダメージ −10%、受けるダメージ +10%、スキルヘイスト −10）があります（上の基本ステータス）。
- ARAM の違いの編集リンクは「Module:MapChanges/data/aram」でした（HTML）。
- **ARAM: Mayhem** の記載: 読めた範囲に無し（3つのテキストと3つの HTML で「Mayhem」は0件）。
- **読めた範囲**: Sion.txt 1–2882行（全部）、Sion_Patch_history.txt 1–1499行（全部）、Sion_Strategy.txt 1–292行（全部）。
  - HTML（Sion.html・Sion_Patch_history.html・Sion_Strategy.html）は Grep で、次を確かめました: 情報欄の Special statistics のタブ名、スキルの欄とツールチップの値、Map-Specific Differences のブロック、「Swiftplay」「Mayhem」の有無、最終編集日。

#### wiki: Strategy（最終編集 2024-12-16 01:05。アーカイブ（廃止のバナーあり））
- 最終編集日はテキストに無く、HTML のフッター「This page was last edited on 16 December 2024, at 01:05.」から取りました。
- 冒頭に廃止のバナーがあります（「the League of Legends Wiki has decided to retire strategy pages」「This page continues to exist for archive purposes.」）。
- 立ち回りの要約（数値は使いません）:
  - R はほとんど曲がれません。まっすぐ走れる道で使います。
  - E で足を止めてから Q を当てるのが、基本の組み合わせです。
  - Q は、味方のスタンやスロウ、E、R のあとにためると当てやすいです。
  - Q は、サイオンが見えていないと予告も見えません。壁の向こう、角、茂みからの不意打ちに使えます。
  - Q は、逃げ道をふさぐ、危ない味方を守る、といった場所の取り合いにも使えます。
  - Q を早めに放っても、スロウでとどめを取れることがあります。
  - W のシールドの残りは、バフの表示で分かります。それを見て、爆発のタイミングを決めます。
  - W はほかのスキル中でも使えます。先に張っておくと、早めに爆発させられます。
  - W の爆発は、集団戦で範囲の割合ダメージになります。
  - パッシブは、仕返しのキルに使えます。一番強いのは集団戦です。
  - パッシブの追加ダメージは、柔らかい敵や、足の遅い敵に効きます。
  - R は長い距離を動けて、行動妨害も効きません。逃げにも、合流にも使えます。
  - R を狙った相手の少し手前で再発動すると、その場で叩きつけて、集団戦の真ん中に入れます。
  - 近い距離の R は、味方への急な仕掛け（例: ワーウィックの R）から味方を守る手段になります。
  - 動きの少ない相手を、スキルで追い払うのが得意です。距離を保てる相手は苦手です。
- 相手から見た対策（サイオン側が気をつけること）:
  - Q を止められ、W のシールドを早く割られると、弱くなります。
  - シールドを再発動の前に割れない相手は、離れて時間切れを待ちます。
  - R の音は、マップ全体に聞こえます。
  - R が無いときのサイオンは、引き撃ち（カイト）に弱いです。相手はその間に仕掛けてきます。
  - ゾーニャの砂時計で、R を外されることがあります。
  - 仕掛けのダメージの多くは物理なので、相手は物理防御を積みます。
  - E は速いので、相手はよけることを意識します。
- 古い記載（今の仕様と合わないので使いません）:
  - 「Though the armor reduction only applies to the main target」: V8.10 から、物理防御低下は当たった全員に付きます。
  - 「The empowered damage only applies if you are hit by a minion or monster」: V8.10 で、飛ばしたユニットに当たったときの追加ダメージ（30%）は無くなりました。
- アイテムとルーンの節と、SR のレーンの話は、古いか、メイヘムに関係しないので使いません。

#### 取得できなかった項目（wiki・サイオン）
- R の叩きつけの範囲と、引き寄せとスタンが入る「smaller radius」の大きさ: 見つからず（スキルの欄にも注記にも数値がありません。HTML の欄も同じです）。
- R の射程の欄: 見つからず（変更履歴 V9.22 の「7500 to 25000」だけ）。
- Q の幅と角度の欄: 「See notes」です（注記の扇形の数値は上に記録）。
- W の爆発の範囲: 欄の効果範囲 525 がシールドの爆発の範囲かは、明記がありません。
- Death Surge の日本語名: 見つからず（DD のまとめと、名前の対応表に無い）。
- W の ARAM の「lesser unit」「greater unit」の定義: 見つからず。
- 「大型ミニオン」に入るミニオンの種類: 見つからず。
- Swiftplay の違い: どのスキルにも記載なし（情報欄の Swiftplay のタブも空）。
- ARAM: Mayhem の記載: 無し。
- パッシブの on-hit の上限 75（チャンピオン以外）と、Death Surge が ARAM で変わるか: 記載なし。
- パッシブの60秒の合計（41.8k – 490.9k）: 旧値の式のままなので、今の値は見つからず。
- W の ARAM で、チャンピオンのテイクダウンが「greater unit kill」（8）に入るか: 見つからず。

### あなたの試合: カーサス（`user_w30.py`）

- 入力
  - processed（11/30 03:06 の build_dataset）: SR は 11/30 01:01 開始の試合まで、メイヘムは 11/24 20:12 開始の試合まで。
  - processed に無い LCU の試合: 11試合（11/30 15:01〜11/30 19:30 開始。うちメイヘム 4試合。11/30 20:33 の fetch_lcu）。build_dataset.py の lcu_game_to_info() と process_game() で、メモリ上だけで同じ形に変換した（processed は書き換えていない）。タイムラインがある試合（4試合）は、デスの記録も同じ関数で作った。
- 勝率は Wilson の95%区間。10試合未満は（参考）。リメイク・Bot・練習・チュートリアルは勝率から除く。
- LCU の試合は、味方への回復・シールドと死亡時間が0、ポジションと challenges の列が空（CLAUDE.md）。ダメージ比率・被ダメ＋軽減の比率・KP は計算した値（dmg_share・tank_share・kp_calc）。

#### カーサスを使った試合（全キュー。リメイク等も表に残す）

| 開始 | キュー | 取得元 | 勝敗 | K/D/A | ダメージ比率 | 被ダメ＋軽減の比率 | KP（計算） | デス/10分 | 試合時間 | オーグメント | 最終ビルド | 勝率から |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11/30 19:11 | メイヘム | LCU だけ | 負け | 4/6/19 | 15% | 10% | 88% | 3.78 | 15.9分 | 運命の武器 / 結氷 / 究極進化 / 殺戮の時 | マリグナンス / 詰め替えポーション / ソーサラー シューズ / シャドウフレイム / ラバドン デスキャップ / ヘクステック オルタネーター | 入れる |

- **キュー別（勝率に入れる試合）**: メイヘム 0-1 0% [0–79]（参考）

#### メイヘムの同じ試合の同クラスとの比べ
- クラスは Data Dragon のタグの1つ目（Mage = メイジ）。

| 開始 | あなた（ダメ比 / 被ダメ比 / デス/10分 / KDA） | 同クラスの他プレイヤー（人数・チャンプ） | 他の平均（ダメ比 / 被ダメ比 / デス/10分 / KDA） | ダメ比の差 |
|---|---|---|---|---|
| 11/30 19:11 | 15% / 10% / 3.78 / 3.83 | 1人（カシオペア） | 29% / 27% / 5.04 / 3.75 | −14.0ポイント |
- **試合ごとの差の平均**: −14.0ポイント（同クラスがいた 1試合 / 1試合。遠隔シート 1-2 と同じ定義）
- 参考: 同じ試合の他プレイヤー全員（9人）の平均のダメージ比率 21%、被ダメ＋軽減の比率 21%。

#### メイヘムで、あなた以外のカーサスがいた試合（勝敗は、あなたのチームの勝敗）

| 開始 | カーサスは | あなた | 結果 | 取得元 | そのカーサスのダメージ比率 / 被ダメ＋軽減の比率 | 勝率から |
|---|---|---|---|---|---|---|
| 10/31 23:03 | 相手 | セト | 負け | processed | 32% / 8% | 入れる |
| 10/31 23:43 | 味方 | ユナラ | 負け | processed | 40% / 12% | 入れる |
| 11/01 02:27 | 相手 | ユナラ | 負け | processed | 13% / 7% | 入れる |
| 11/01 03:01 | 相手 | アーリ | 負け | processed | 26% / 19% | 入れる |
| 11/07 22:26 | 相手 | スレッシュ | 負け | processed | 23% / 6% | 入れる |
| 11/07 22:47 | 相手 | セト | 勝ち | processed | 40% / 15% | 入れる |
| 11/12 20:37 | 味方 | モルデカイザー | 負け | processed | 38% / 21% | 入れる |
| 11/12 20:57 | 味方 | シャコ | 負け | processed | 47% / 18% | 入れる |
| 11/15 20:01 | 味方 | マスター・イー | 負け | processed | 38% / 9% | 入れる |
| 11/16 15:50 | 味方 | ガレン | 負け | processed | 26% / 10% | 入れる |
| 11/18 21:51 | 味方 | ラカン | 勝ち | processed | 14% / 11% | 入れる |
| 11/18 22:06 | 相手 | フィオラ | 勝ち | processed | 30% / 7% | 入れる |
| 11/23 02:50 | 相手 | モルガナ | 負け | processed | 27% / 13% | 入れる |
| 11/23 05:33 | 味方 | シンジド | 勝ち | processed | 16% / 16% | 入れる |
| 11/24 20:12 | 相手 | サイオン | 勝ち | processed | 38% / 12% | 入れる |
- **メイヘムで、相手にカーサス**: 3-5 38% [14–69]（参考）
- **メイヘムで、味方にカーサス**: 2-5 29% [8–64]（参考）
- そのカーサス（あなた以外）の平均: ダメージ比率 30%、被ダメ＋軽減の比率 12%（15人。リメイクも含む）

##### そのカーサス（あなた以外）の K/D/A・最終ビルド・オーグメント（オーグメントの勝率は出さない）

| 開始 | カーサスは | K/D/A | ダメージ比率 / 被ダメ＋軽減の比率 | 最終ビルド | オーグメント |
|---|---|---|---|---|---|
| 10/31 23:03 | 相手 | 12/6/26 | 32% / 8% | マリグナンス / ソーサラー シューズ / シャドウフレイム / ラバドン デスキャップ / ライアンドリーの仮面 / 黒炎のトーチ | グラスキャノン / 偉大なる悪 / 殺戮の時 / 敵まっしぐら |
| 10/31 23:43 | 味方 | 10/9/8 | 40% / 12% | マリグナンス / シャドウフレイム / ソーサラー シューズ / リッチ ベイン / ムダニ デカイ ロッド / ムダニ デカイ ロッド | 究極の目覚め / マジックミサイル / エーテル武器 / ジュエル ガントレット |
| 11/01 02:27 | 相手 | 1/1/13 | 13% / 7% | マリグナンス / 詰め替えポーション / ソーサラー シューズ / ロスト チャプター / 増魔の書 | 魔法的思考 / 神秘の魔法 |
| 11/01 03:01 | 相手 | 2/4/11 | 26% / 19% | セラフ エンブレイス / マリグナンス / 増魔の書 / 輝きのモート | 偉大なる悪 / 神秘の魔法 |
| 11/07 22:26 | 相手 | 12/4/34 | 23% / 6% | マリグナンス / ソーサラー シューズ / ライアンドリーの仮面 / ストームサージ / ラバドン デスキャップ / フィンディッシュの古書 | （GoH_PentakillAug_Generic） / ヘビー / 究極進化 / 無限再帰 / ストームサージ アップグレード / 寄付 |
| 11/07 22:47 | 相手 | 21/11/25 | 40% / 15% | マリグナンス / 黒炎のトーチ / ライアンドリーの仮面 / シャドウフレイム / ラバドン デスキャップ / ストームサージ | マジックミサイル / 偉大なる悪 / 究極進化 / 殺戮の時 |
| 11/12 20:37 | 味方 | 21/17/18 | 38% / 21% | マリグナンス / ライアンドリーの仮面 / ラバドン デスキャップ / ストームサージ / 黒炎のトーチ / ソーサラー シューズ | 究極進化 / スノーデイ / 殺戮の時 / ストームサージ アップグレード |
| 11/12 20:57 | 味方 | 14/9/15 | 47% / 18% | マリグナンス / ソーサラー シューズ / ライアンドリーの仮面 / シャドウフレイム / ムダニ デカイ ロッド / ムダニ デカイ ロッド | 無限再帰 / ステータス上のステータス上のステータス！ / 殺戮の時 / 貫通力 |
| 11/15 20:01 | 味方 | 4/6/7 | 38% / 9% | ウーグレット ウィッチキャップ / 詰め替えポーション / マリグナンス / ソーサラー シューズ / 悲愴な仮面 / 増魔の書 | ウーグレット ウィッチキャップ / 文武両道 / 神秘の魔法 |
| 11/16 15:50 | 味方 | 8/10/28 | 26% / 10% | マリグナンス / ライアンドリーの仮面 / シャドウフレイム / ソーサラー シューズ / ラバドン デスキャップ / ブラスティング ワンド | 殺戮の時 / 無限再帰 / ジュエル ガントレット / 魔法的思考 |
| 11/18 21:51 | 味方 | 6/2/13 | 14% / 11% | マリグナンス / 詰め替えポーション / ムダニ デカイ ロッド / ヘクステック オルタネーター / ブーツ | （GoH_PentakillAug_Generic） / ヘビー / 力の追求 / エーテル武器 |
| 11/18 22:06 | 相手 | 7/9/13 | 30% / 7% | マリグナンス / 詰め替えポーション / ソーサラー シューズ / ストームサージ / シャドウフレイム / ラバドン デスキャップ | 究極進化 / 究極再帰 / ストームサージ アップグレード / 殺戮の時 |
| 11/23 02:50 | 相手 | 10/6/20 | 27% / 13% | 黒炎のトーチ / ラバドン デスキャップ / ライアンドリーの仮面 / ソーサラー シューズ / ヴォイド スタッフ / ストームサージ | 究極進化 / 頭脳派 / サイフォン / 究極の目覚め |
| 11/23 05:33 | 味方 | 3/9/24 | 16% / 16% | クリプトブルーム / マリグナンス / シャドウフレイム | （GoH_PentakillAug_Generic） / ヘビー / 運命の武器 / 無限再帰 / 純粋なるキャスター |
| 11/24 20:12 | 相手 | 12/11/19 | 38% / 12% | マリグナンス / ライアンドリーの仮面 / シャドウフレイム / 黒炎のトーチ / ラバドン デスキャップ | 純粋なるキャスター / ブラス ブラスト / 貫通力 / 再帰 |
- 最終ビルドに入っていた人数（15人中）: 黒炎のトーチ 5人、ライアンドリーの仮面 8人、シャドウフレイム 8人、マリグナンス 14人、ラバドン デスキャップ 8人
- オーグメントを選んでいた人数（15人中。勝率は出さない）: エウレカ 0人、ジュエル ガントレット 2人、無限再帰 4人、究極進化 5人、再帰 1人、アーケイン アクシオム 0人、殺戮の時 6人、変力装置 0人

#### カーサスに倒されたデス（deaths の killer がカーサス）
- 全キュー 18回、うちメイヘム 13回（processed の deaths.csv と、タイムラインのある LCU の試合をメモリ上で変換したもの）。キュー別: メイヘム 13回、Bot 3回、スイフト 2回

#### 所持
- 所持（`champions_minimal` の ownership.owned。11/30 20:33 の取得）。購入日時 2026-11-13 21:20。この週は無料ローテにも入っている（freeToPlay）

### あなたの試合: サイオン（`user_w30.py`）

- 入力
  - processed（11/30 03:06 の build_dataset）: SR は 11/30 01:01 開始の試合まで、メイヘムは 11/24 20:12 開始の試合まで。
  - processed に無い LCU の試合: 11試合（11/30 15:01〜11/30 19:30 開始。うちメイヘム 4試合。11/30 20:33 の fetch_lcu）。build_dataset.py の lcu_game_to_info() と process_game() で、メモリ上だけで同じ形に変換した（processed は書き換えていない）。タイムラインがある試合（4試合）は、デスの記録も同じ関数で作った。
- 勝率は Wilson の95%区間。10試合未満は（参考）。リメイク・Bot・練習・チュートリアルは勝率から除く。
- LCU の試合は、味方への回復・シールドと死亡時間が0、ポジションと challenges の列が空（CLAUDE.md）。ダメージ比率・被ダメ＋軽減の比率・KP は計算した値（dmg_share・tank_share・kp_calc）。

#### サイオンを使った試合（全キュー。リメイク等も表に残す）

| 開始 | キュー | 取得元 | 勝敗 | K/D/A | ダメージ比率 | 被ダメ＋軽減の比率 | KP（計算） | デス/10分 | 試合時間 | オーグメント | 最終ビルド | 勝率から |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 11/24 20:12 | メイヘム | processed | 勝ち | 8/5/17 | 7% | 47% | 43% | 3.24 | 15.4分 | ヘビーヒッター / 覚悟を決めろ / 成長期 / タンクエンジン | 心の鋼 / ワーモグ アーマー / マーキュリー ブーツ / ソーンメイル / ケイニック ルーケルン | 入れる |
| 11/30 19:30 | メイヘム | LCU だけ | 負け | 4/10/19 | 13% | 53% | 55% | 5.45 | 18.3分 | 覚悟を決めろ / 大巨人 / ヘビーヒッター / ブルーバリア | 心の鋼 / ワーモグ アーマー / マーキュリー ブーツ / ソーンメイル / ケイニック ルーケルン | 入れる |

- **キュー別（勝率に入れる試合）**: メイヘム 1-1 50% [9–91]（参考）

#### メイヘムの同じ試合の同クラスとの比べ
- クラスは Data Dragon のタグの1つ目（Tank = タンク）。

| 開始 | あなた（ダメ比 / 被ダメ比 / デス/10分 / KDA） | 同クラスの他プレイヤー（人数・チャンプ） | 他の平均（ダメ比 / 被ダメ比 / デス/10分 / KDA） | ダメ比の差 |
|---|---|---|---|---|
| 11/24 20:12 | 7% / 47% / 3.24 / 5.00 | 1人（チョ＝ガス） | 18% / 43% / 9.07 / 1.36 | −10.8ポイント |
| 11/30 19:30 | 13% / 53% / 5.45 / 2.30 | 0人 | — | — |
- **試合ごとの差の平均**: −10.8ポイント（同クラスがいた 1試合 / 2試合。遠隔シート 1-2 と同じ定義）
- 参考: 同じ試合の他プレイヤー全員（18人）の平均のダメージ比率 21%、被ダメ＋軽減の比率 17%。

#### メイヘムで、あなた以外のサイオンがいた試合（勝敗は、あなたのチームの勝敗）

| 開始 | サイオンは | あなた | 結果 | 取得元 | そのサイオンのダメージ比率 / 被ダメ＋軽減の比率 | 勝率から |
|---|---|---|---|---|---|---|
| 11/07 22:26 | 相手 | スレッシュ | 負け | processed | 23% / 63% | 入れる |
| 11/17 22:21 | 味方 | ドクター・ムンド | 負け | processed | 45% / 46% | 入れる |
| 11/18 18:45 | 相手 | ナサス | 勝ち | processed | 17% / 20% | 入れる |
| 11/19 00:42 | 相手 | セト | 勝ち | processed | 16% / 36% | 入れる |
| 11/20 23:18 | 味方 | マスター・イー | 負け | processed | 13% / 45% | 入れる |
- **メイヘムで、相手にサイオン**: 2-1 67% [21–94]（参考）
- **メイヘムで、味方にサイオン**: 0-2 0% [0–66]（参考）
- そのサイオン（あなた以外）の平均: ダメージ比率 23%、被ダメ＋軽減の比率 42%（5人。リメイクも含む）

##### そのサイオン（あなた以外）の K/D/A・最終ビルド・オーグメント（オーグメントの勝率は出さない）

| 開始 | サイオンは | K/D/A | ダメージ比率 / 被ダメ＋軽減の比率 | 最終ビルド | オーグメント |
|---|---|---|---|---|---|
| 11/07 22:26 | 相手 | 11/10/32 | 23% / 63% | ヴォイドの猛火 / 心の鋼 / マーキュリー ブーツ / ワーモグ アーマー / ソーンメイル / ヌルマジック マント | （GoH_PentakillAug_Generic） / パワー / イカシアの滅亡 / 大巨人 / 聖なる介入 / ピンボール |
| 11/17 22:21 | 味方 | 20/16/15 | 45% / 46% | 心の鋼 / タイタン ハイドラ / ワーモグ アーマー / 覇王のブラッドメイル / 変幻自在のジャック＝ショー / プレート スチールキャップ | （GoH_PentakillAug_Generic） / ヘビー / 聖体 / ヘビーヒッター / 大巨人 / 補強 |
| 11/18 18:45 | 相手 | 8/15/12 | 17% / 20% | ワーモグ アーマー / マーキュリー ブーツ / 心の鋼 / スピリット ビサージュ / ケイニック ルーケルン / 終わりなき絶望 | 沈みし者たちの力 / ヘルベント / ジュエル ブレスレット / ヘビーヒッター |
| 11/19 00:42 | 相手 | 5/10/22 | 16% / 36% | 心の鋼 / マーキュリー ブーツ / ホロウ レディアンス / ソーンメイル / 終わりなき絶望 / ワーモグ アーマー | 巨人の誓い / タンクエンジン / 聖体 / 狂気の化学者 |
| 11/20 23:18 | 味方 | 1/12/29 | 13% / 45% | 心の鋼 / ワーモグ アーマー / マーキュリー ブーツ / 終わりなき絶望 / ホロウ レディアンス / ケイニック ルーケルン | 巨人の誓い / 超特大の雪玉！ / 魔樹液 / ピンボール |
- 最終ビルドに入っていた人数（5人中）: 心の鋼 5人、終わりなき絶望 3人、ワーモグ アーマー 5人、ソーンメイル 2人、覇王のブラッドメイル 1人
- オーグメントを選んでいた人数（5人中。勝率は出さない）: 大巨人 2人、巨人の誓い 2人、狂気の化学者 1人、イカシアの滅亡 1人、タンクエンジン 1人、覚悟を決めろ 0人、聖体 2人、ヘビーヒッター 2人、脱出プラン 0人

#### サイオンに倒されたデス（deaths の killer がサイオン）
- 全キュー 11回、うちメイヘム 1回（processed の deaths.csv と、タイムラインのある LCU の試合をメモリ上で変換したもの）。キュー別: Bot 5回、スイフト 4回、ランク 1回、メイヘム 1回

#### 所持
- 未所持（`champions_minimal` の ownership.owned = False。11/30 20:33 の取得）。この週の無料ローテにも入っていない（freeToPlay = False）

### 取得できなかった項目（第30波）
- arammayhem: 試合数・地域・ランク帯（どのページにも書かれていない）。コアと完成品の表のパッチ（ページに書かれていない。ガリオの値から 26.22 のままとみた）。靴とスタートの表のパッチ。
- arammayhem: サイオンのコンボ欄（0件）。
- オーグメントの効果: 成長期とマスターに鍛えられての説明文は、arammayhem のページで途中で切れていた。クライアントの定義（CommunityDragon の cherry-augments）にも説明文が無い。
- サイオンが、いつまでメイヘムの候補（デッキ）に入るか（未所持で、今週の無料ローテにも無い。11/18 の週の無料ローテに入っていた）。
- wiki で読めなかった値は、上の wiki の節の「取得できなかった項目」にあります。

## 取得の不具合と直し方（第30波）
- `mayhem_overrides.py` の見出しの取得日が、第28波の日時（11/29 13:51〜13:52）のままでした。保存の記録（`_fetch_log.tsv`）から日時を出すように直しました。
- arammayhem のオーグメントのページの説明文は、2つ（成長期、マスターに鍛えられて）で途中で切れていました（サイトの表示のまま。読み取りの不具合ではない）。
- あなたの試合の数え方を変えました: 第26〜28波は、processed に無い LCU の試合を、件数と勝敗だけ数えていました。今回は build_dataset.py の `lcu_game_to_info()`・`process_game()` をメモリ上で使い、processed と同じ定義のダメージ比率・KP・デスまで出しています（processed と集計表は書き換えていない）。
