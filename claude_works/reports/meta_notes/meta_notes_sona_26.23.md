# メタメモ（ソナのメイヘム用シート。第35波）

作成日: 2026-12-02

| 項目 | 内容 |
|---|---|
| 目的 | 12/2 の依頼「ブランドとスレッシュとオレリアン・ソルとジリアンとソナとビクターとルシアンとグレイブスとコーキとドレイヴンとヴェインとジンとカイ＝サとスウェインとのmd fileが欲しい」への調査です。12/2 のあなたの回答で、14体ともメイヘム用の1枚だけを作りました（読み手はあなた）。このファイルはソナの分です |
| シート | [ソナ（メイヘム用）](../mayhem/cheatsheet_sona_mayhem_26.23.md) |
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
| 2026-12-02 13:52:54 | https://arammayhem.com/build/sona/ | 200 468,570 |
| 2026-12-02 13:57:31 | https://wiki.leagueoflegends.com/en-us/Sona | 200 842,742 |
| 2026-12-02 14:53:40 | https://arammayhem.com/tier-list/ | 200 255,514 |
| 2026-12-02 14:54:53 | https://wiki.leagueoflegends.com/en-us/Sona/Patch_history | 200 486,482 |
| 2026-12-02 14:54:56 | https://wiki.leagueoflegends.com/en-us/Sona/Strategy | 200 155,532 |
| 2026-12-02 15:05:35 | https://arammayhem.com/augments/archmage/ | 200 103,671 |
| 2026-12-02 15:05:38 | https://arammayhem.com/augments/mind-to-matter/ | 200 135,821 |
| 2026-12-02 15:06:08 | https://arammayhem.com/augments/spirit-bomb/ | 200 101,368 |
| 2026-12-02 15:06:11 | https://arammayhem.com/augments/empowered-by-the-faithful/ | 200 111,824 |
| 2026-12-02 15:06:14 | https://arammayhem.com/augments/enchanting-butterflies/ | 200 97,399 |
| 2026-12-02 15:06:16 | https://arammayhem.com/augments/sonata/ | 200 107,530 |
| 2026-12-02 15:06:19 | https://arammayhem.com/augments/mercys-strike/ | 200 104,055 |
| 2026-12-02 15:06:22 | https://arammayhem.com/augments/all-for-you/ | 200 113,455 |
| 2026-12-02 15:06:25 | https://arammayhem.com/augments/wee-woo-wee-woo/ | 200 104,021 |
| 2026-12-02 15:06:28 | https://arammayhem.com/augments/first-aid-kit/ | 200 128,514 |
| 2026-12-02 15:06:31 | https://arammayhem.com/augments/sonic-boom/ | 200 107,275 |
| 2026-12-02 15:06:34 | https://arammayhem.com/augments/sound-barrier/ | 200 97,563 |

- 読み取り（第33・34波のスクリプトを、このセッションの作業フォルダに写して使った）
  - arammayhem のビルド: `aram_only.py`（中身は `sites_parse.aram()`）。オーグメント・コンボ欄・スキル・スタート・靴・コア・完成品。
  - arammayhem のオーグメントの説明文: `aug_w35.py`（新しく書いた。「← Back to Augments 名前 レア度 説明 Last updated」の並び）。
  - wiki: `wiki_text.py` で本文をテキストにし、1体に1つのエージェントが読んだ（指示書 `wiki_brief_w35.md`。WebFetch は使っていない）。
  - メイヘムの調整: `mayhem_overrides.py`（ARAM: Mayhem のページの List of mode overrides と、Module:ChampionData の aram の値）。
  - Data Dragon: 第24波の DD のまとめ（16.23.1。`digest\dd\Sona.md`・`_items.md`）。
  - あなたの試合: `user_w35.py`（user_w30.py を14体に広げた）。ほかのプレイヤーは、リメイクを除いたあなたのメイヘムの試合で数えた（第34波と同じ定義）。processed だけで第34波のシートの値（ほかのプレイヤーの人数・平均、スレッシュ・スウェインのあなたの値）が出ることを、自己テストで確かめた（`digest\user\_selftest.md`）。

## 結果（第35波）

### arammayhem: ティアリスト（データ日の確かめ）
- 12/2 14:53 の取り直し: 「Updated for Patch 26.23 · Data updated: 2026-11-29」。第34波の取得（13:03）の見出しも「Updated for Patch 26.23 · Data updated: 2026-11-29」で、同じでした。
- ソナ（Sona）: Tier A（順位の動きの表示なし）・勝率 53.60%・クラス Support（ティアリストのページ）

### arammayhem: ソナ（26.23・データ日 2026-11-29。スクリプトで取得）
- **見出し**: A・#40（Rank Δ 変化なし（表示なし））・勝率 53.60%・ピック率 4.60%
- **オーグメント**（ページ上の評価・順位 / 全体の評価・順位 / 出現率）
  - プリズム: スピリットボム A+#10 / A+#31 / 13.36%、信ずる者の加護 B#28 / B#93 / 10.68%、プロテインシェイク A-#19 / A-#58 / 10.20%、風詠みの祝福 S#2 / S#7 / 6.49%、魔帝 A#14 / A#41 / 6.25%、無限再帰 S+#1 / S#5 / 4.88%
  - ゴールド: 魅惑の蝶 A+#11 / S-#18 / 25.38%、ソナタ A+#15 / A+#27 / 13.56%、慈悲の一撃 B+#33 / B+#76 / 12.06%、縮小エンジン S-#5 / S#6 / 11.89%、キミのためさ B+#32 / B+#75 / 10.24%、うぃ～！おりゃっ！ A+#14 / A+#25 / 9.72%
  - シルバー: 救急セット A#11 / A#43 / 15.10%、ソニックブーム A-#18 / A-#59 / 11.05%、純粋なるキャスター S-#5 / A+#32 / 7.45%、サウンドバリア A#13 / A#47 / 7.38%、ブルーバリア S#1 / S-#22 / 6.00%、精神の体現 A+#8 / A#39 / 4.03%
- **コンボ欄**（0件。説明は英語の原文）: 
- **スキル**（最大にする順。ピック率 / 勝率）: Q＞E＞W 35.07% / 50.61%、Q＞W＞E 27.62% / 51.10%、W＞Q＞E 13.14% / 51.90%
- **スタート**（ピック率 / 勝率）: 女神の涙 → バンドルグラスの鏡 20.34% / 57.96%、フェアリー チャーム → 女神の涙 → フォビドゥン アイドル 3.12% / 58.16%、増魔の書 → 女神の涙 → フォビドゥン アイドル 1.08% / 59.13%、女神の涙 → フォビドゥン アイドル 1.46% / 57.87%、ルビー クリスタル → 女神の涙 → フォビドゥン アイドル 7.72% / 56.44%
- **靴**: アイオニア ブーツ 33.41% / 53.63%、スイフトネス ブーツ 2.39% / 55.78%、マーキュリー ブーツ 2.25% / 53.64%
- **コア上位5**: ムーンストーンの再生 → 囁きのサークレット → アーデント センサー（10.21% / 52.88%）、ルーデン エコー → リッチ ベイン → シャドウフレイム（4.18% / 46.64%）、ムーンストーンの再生 → 囁きのサークレット → ドーンコア（3.97% / 52.73%）、囁きのサークレット → ムーンストーンの再生 → アーデント センサー（2.91% / 54.34%）、ムーンストーンの再生 → アーデント センサー → 囁きのサークレット（2.17% / 54.63%）
- **完成品の上位5**: ムーンストーンの再生（59.06% / 51.40%）、旋律のダイアデム（55.50% / 52.43%）、アーデント センサー（37.08% / 52.42%）、ルーデン エコー（28.15% / 47.90%）、ドーンコア（27.18% / 52.34%）
- **ページの履歴**（Stats history のスナップショット。日付はスナップショットの日。48件のうち 11/10 以降）

| スナップショット | パッチ | Tier・順位 | 勝率 | ピック率 |
|---|---|---|---|---|
| 2026-11-10 | 26.22 | B・#63 | 52.67% | 4.04% |
| 2026-11-12 | 26.22 | B・#62 | 52.70% | 4.01% |
| 2026-11-13 | 26.22 | B・#64 | 52.68% | 3.99% |
| 2026-11-14 | 26.22 | B・#64 | 52.65% | 4.00% |
| 2026-11-15 | 26.22 | B・#64 | 52.63% | 4.02% |
| 2026-11-16 | 26.22 | B・#63 | 52.62% | 4.03% |
| 2026-11-17 | 26.22 | B・#62 | 52.61% | 4.05% |
| 2026-11-18 | 26.22 | B・#62 | 52.58% | 4.06% |
| 2026-11-19 | 26.22 | B・#61 | 52.56% | 4.08% |
| 2026-11-20 | 26.22 | A・#48 | 53.36% | 4.38% |
| 2026-11-21 | 26.23 | A・#44 | 53.43% | 4.32% |
| 2026-11-23 | 26.23 | A・#37 | 53.57% | 4.33% |
| 2026-11-24 | 26.23 | A・#39 | 53.61% | 4.34% |
| 2026-11-25 | 26.23 | A・#37 | 53.56% | 4.38% |
| 2026-11-27 | 26.23 | A・#39 | 53.54% | 4.46% |
| 2026-11-28 | 26.23 | A・#39 | 53.54% | 4.50% |
| 2026-11-29 | 26.23 | A・#40 | 53.57% | 4.55% |
| 2026-11-30 | 26.23 | A・#40 | 53.60% | 4.60% |
- スナップショットの日付は、データ日の翌日とみられます（第30波と同じ見方。推測）。

### arammayhem: オーグメントの効果（ソナのページに出た18個）
- 出どころ: 第35波（今回取った説明文）、第34波（オーグメントの8ページ。12/2 13時台）、第30波（12ページ。11/30）、第3波（[メタメモ](meta_notes_26.23.md)の「### オーグメントの効果（arammayhem の説明文）」。全体の Tier・順位は 11/19 時点）。どれも英語の説明文のまま（第3波の表は、その表の書き方のまま）。
- オーグメントの勝率は載せない（Riot の開発者ポリシー）。

| レア度 | 日本語名 | 英語名 | ページ上の評価・順位 / 全体の評価・順位 / 出現率 | 説明文（出どころ） |
|---|---|---|---|---|
| プリズム | スピリットボム | Spirit Bomb | A+#10 / A+#31 / 13.36% | Healing and Shielding allied champions builds up a Spirit Bomb. At max stacks, toss the bomb onto lowest Health ally to heal and shield them and nearby allies.（第35波。サイトの全体 A+ #58・ピック率 4.37%・更新 Nov 30, 2026） |
| プリズム | 信ずる者の加護 | Empowered By The Faithful | B#28 / B#93 / 10.68% | Granting a heal or shield to an allied champion blesses them for 8 seconds. Whenever a blessed ally damages an enemy champion, you generate a stack of Devotion, stacking up to 50 times. Upon reaching maximum stacks, you unleash a shockwave that deals 50 to 350 magic damage to nearby enemies. Enemy champions damaged below 25% of their maximum health are executed.（第35波。サイトの全体 B #172・ピック率 3.35%・更新 Nov 30, 2026） |
| プリズム | プロテインシェイク | Protein Shake | A-#19 / A-#58 / 10.2% | 第3波の表（下） |
| プリズム | 風詠みの祝福 | Windspeaker's Blessing | S#2 / S#7 / 6.49% | 第3波の表（下） |
| プリズム | 魔帝 | Archmage | A#14 / A#41 / 6.25% | Casting a spell refunds another random spell's cost by the required number of% of the original spell's Cooldown.（第35波。サイトの全体 A #79・ピック率 38.91%・更新 Nov 30, 2026） |
| プリズム | 無限再帰 | Infinite Recursion | S+#1 / S#5 / 4.88% | 第3波の表（下） |
| ゴールド | 魅惑の蝶 | Enchanting Butterflies | A+#11 / S-#18 / 25.38% | Healing and Shielding allies summons butterflies. Once you have enough butterflies, they’ll fly at enemies you damage, dealing additional damage.（第35波。サイトの全体 S- #31・ピック率 7.05%・更新 Nov 30, 2026） |
| ゴールド | ソナタ | Sonata | A+#15 / A+#27 / 13.56% | Alternate between automatically casting Aria of Perseverance and Song of Celerity, with the former being cast first (10 second cooldown). Aria of Perseverance: Heal yourself and send out a tone to the most wounded allied champion within 1000 units that heals them for the same amount. Additionally, generate an aura that grants you and tagged allied champions a shield for 1.5 seconds. Song of Celerity: Gains bonus movement speed for 7 seconds. If you take damage during this time, the duration ends prematurely once or if 3 seconds have elapsed. Additionally, generate an aura that grants tagged allied champions bonus movement speed for 3 seconds.（第35波。サイトの全体 A+ #51・ピック率 3.67%・更新 Nov 30, 2026） |
| ゴールド | 慈悲の一撃 | Mercy's Strike | B+#33 / B+#76 / 12.06% | After using your chosen ability, your next basic attack gains attack range, attack speed and deals bonus max Health magic damage.（第35波。サイトの全体 B+ #132・ピック率 2.16%・更新 Nov 30, 2026） |
| ゴールド | 縮小エンジン | Shrink Engine | S-#5 / S#6 / 11.89% | 第3波の表（下） |
| ゴールド | キミのためさ | All For You | B+#32 / B+#75 / 10.24% | Your heals and shields on allied champions are increased in effectiveness by 30%.（第35波。サイトの全体 A- #128・ピック率 3.23%・更新 Nov 30, 2026） |
| ゴールド | うぃ～！おりゃっ！ | Wee Woo Wee Woo | A+#14 / A+#25 / 9.72% | When moving towards allies with low Health, gain Movement Speed. Your Healing and Shielding are greater based on how low your target's Health is.（第35波。サイトの全体 S- #44・ピック率 2.58%・更新 Nov 30, 2026） |
| シルバー | 救急セット | First-Aid Kit | A#11 / A#43 / 15.1% | Grants 20% heal and shield power.（第35波。サイトの全体 A #81・ピック率 5.12%・更新 Nov 30, 2026） |
| シルバー | ソニックブーム | Sonic Boom | A-#18 / A-#59 / 11.05% | Granting a buff, heal, or shield to your ally deals 30 to 150 true damage to enemies within 450 units of them and slows targets by 30% for 2 seconds (2 second cooldown).（第35波。サイトの全体 A- #105・ピック率 4.20%・更新 Nov 30, 2026） |
| シルバー | 純粋なるキャスター | Purist - Caster | S-#5 / A+#32 / 7.45% | 第3波の表（下） |
| シルバー | サウンドバリア | Sound Barrier | A#13 / A#47 / 7.38% | Your shields grant Move Speed.（第35波。サイトの全体 A #87・ピック率 2.20%・更新 Nov 30, 2026） |
| シルバー | ブルーバリア | Blue Barrier | S#1 / S-#22 / 6.0% | 第3波の表（下） |
| シルバー | 精神の体現 | Mind to Matter | A+#8 / A#39 / 4.03% | Grants bonus health equal to 50% maximum mana.（第35波。サイトの全体 A+ #72・ピック率 15.75%・更新 Nov 30, 2026） |

**第3波の表から写した行**（行をそのまま。全体の Tier・順位は 11/19 時点）

| 日本語名 | 英語名 | レア度 | 全体 Tier・順位 | 効果（原文） | 変更 |
|---|---|---|---|---|---|
| プロテインシェイク | Protein Shake | プリズム | B+ #131 | Gain 25% (+ 35% per 100 bonus armor) (+ 35% per 100 bonus magic resistance) heal and shield power. |  |
| 風詠みの祝福 | Windspeaker's Blessing | プリズム | S- #22 | Your or allies' heals and shields on yourself, or your heals and shields on allies, grant the target 30 to 60 bonus armor and bonus magic resistance for 3 seconds. |  |
| 無限再帰 | Infinite Recursion | プリズム | S #7 | Gain 60 ability haste, increased by 3 each time you score a champion takedown. |  |
| 縮小エンジン | Shrink Engine | ゴールド | S #11 | Scoring a champion takedown generates a stack, stacking infinitely. For each stack, gain 10 ability haste and 2% bonus movement speed, and reduce your size by 4%. Lose 65% of stacks on death. Size reduction is capped at 80% (20 stacks). |  |
| 純粋なるキャスター | Purist - Caster | シルバー | A+ #62 | Convert all of your bonus attack speed into ability haste at a rate of 0.65 ability haste per 1% bonus attack speed. Additionally, your abilities' total cooldowns are reduced by 10%. |  |
| ブルーバリア | Blue Barrier | シルバー | S- #41 | Gain a Shield whenever you cast an Ability based on the mana cost. |  |

### arammayhem: コンボ欄
- 0件

### メイヘムの調整（wiki。第34波の保存（12/2 13:12）を使い回した）
- 出典: [ARAM: Mayhem](https://wiki.leagueoflegends.com/en-us/ARAM:_Mayhem) の「List of mode overrides」と、Module:ChampionData の aram の値（`mayhem_overrides.py`）。
- メイヘムの調整＝ARAM の調整に、メイヘムの上乗せを重ねたもの。メイヘムの表の「changed to X from Y」の Y は ARAM の値（X がメイヘムでの値）。

| チャンプ | ARAM の調整（Module の aram） | メイヘムの表（原文） | wiki の Last changed（Module） |
|---|---|---|---|
| ソナ（Sona） | 与えるダメージ ±0%、受けるダメージ ±0% | スキル: Hymn of Valor（Sona） * Cooldown reduced to 8 seconds from 10. Aria of Perseverance（Sona） * Heal AP ratio increased to 30% AP from 20% AP. * Shield AP ratio increased to 25% AP from 20% AP. | V26.23 |
- wiki のページの編集者の注記（原文）: 「In the table below, assume the fork date of the in-game table to be 25.17, per the latest observations」。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとみられ、今の ARAM の値と同じとは限りません（第30波と同じ）。
- 同じページの「Health relic」の行（原文の要約）: 範囲の回復は、減った体力の22%（通常は16%）。マナの回復も、減ったマナの22%（通常は16%）（第30波と同じ）。

### wiki: ARAM の調整の元のデータ（Module:MapChanges/data/aram。第34波の保存）
```
["Sona I"] = [=[
    * Maximum Accelerando stacks changed to 60.
    ** Maximum basic ability haste changed to 30.
    ]=],
["Sona Q"] = [=[
    * Cooldown changed to 10 seconds.
    ]=],
["Sona W"] = [=[
    * Cooldown changed to 13 seconds.
    * Base heal changed to {{ap|45 to 90}}.
    * Heal AP ratio changed to {{as|20% AP}}.
    * Aura base shield changed to {{ap|65 to 105}}.
    * Shield AP ratio changed to {{as|20% AP}}.
    ]=],
```

### Data Dragon 16.23.1: スキル説明とヒント（第24波の DD のまとめ）

#### ソナ（Sona・id Sona・key 37）

- 称号: 沈黙の弦奏師 / タグ: Support, Mage / 難易度: 4 / リソース: マナ
- P パワーコード（Power Chord）: アッチェレランド: 通常スキルを使用し条件を満たすたびに、恒久的に通常スキルヘイストを獲得する。獲得可能な上限を超えると、スキルの使用成功時にアルティメットの残りクールダウン時間が短縮されるようになる。 パワーコード: スキルを数回発動するたびに、次の通常攻撃で追加魔法ダメージを与え、さらに最後に発動した通常スキルに応じた追加効果が発生する。
- Q ヒム・オブ・ヴァロー（Hymn of Valor）: CD 8 / 射程 825 / コスト 50/55/60/65/70 / ソナが「ヒム・オブ・ヴァロー」を演奏し、音波を放って周囲の敵2体(チャンピオンか中立モンスターを優先)に魔法ダメージを与え、さらに一時的にオーラをまとって、接触した味方の次の攻撃に追加ダメージを付与する。
- W パーセヴァランス（Aria of Perseverance）: CD 10 / 射程 1000 / コスト 80/85/90/95/100 / ソナが「パーセヴァランス」を演奏し、癒しの旋律によって自身と周囲の味方の体力を回復する。さらにしばらくオーラをまとい、接触した味方に一時的なシールドを与える。
- E セレリティ（Song of Celerity）: CD 14 / 射程 430 / コスト 65 / ソナが「セレリティ」を演奏して周囲の味方の移動速度を増加させる。さらに一時的にオーラをまとって、接触した味方チャンピオンの移動速度を増加させる。
- R クレッシェンド（Crescendo）: CD 140/120/100 / 射程 900 / コスト 100 / ソナが究極の和音を演奏し、触れた敵チャンピオンに魔法ダメージを与え、強制的に踊らせてスタン効果を付与する。
- allytips（味方向け）:
  - オーラはできるだけ多くの味方チャンピオンに付与する事が望ましいが、ソナ自身が敵に捕まってしまっては元も子もない。集団戦では前に出ないようにしよう。
  - ソナは決して打たれ強いチャンピオンではないが「パーセヴァランス」をタイミングよく使用することでより多くのダメージに耐えられるようになる。
  - 「クレッシェンド」は戦局を左右する重要なスキルだ、使いどころをよく考えよう！
- enemytips（敵向け）:
  - 彼女のアルティメットスキル「クレッシェンド」でチームの全員が踊らされないように固まらないこと。
  - ソナは非常に防御力が低いが、放っておくと味方をどんどん回復させてしまうので、優先して倒そう。

### Data Dragon 16.23.1: アイテムの説明（ソナの表と、あなたの最終ビルド、ほかのプレイヤーの最終ビルドに出たもの。SR の行）
- 出典: 第24波の DD のまとめ（`_items.md`。HTML を除いた説明）。値が空になっている所は、DD の説明文に数値が入っていないものです。

- **ムーンストーンの再生**（Moonstone Renewer・6617・2200G）: 魔力25 体力200 スキルヘイスト20 基本マナ自動回復125% 星明りの恩寵 味方への体力回復またはシールド効果が、別の味方1体(自身を除く)に連鎖する。連鎖による体力回復量は元の値の30%、シールド耐久値は元の値の35%となる。
- **囁きのサークレット**（Whispering Circlet・2526・2250G）: 体力200 体力回復量とシールド量8% 基本マナ自動回復75% マナ300 調和 体力回復およびシールド効果が0%増加する。 マナフロー (8秒、最大5チャージ) スキルが命中すると最大マナが4(相手がチャンピオンの場合は2倍)増加する。 最大マナが360に到達すると、このアイテムは「旋律のダイアデム」に変化する。
- **アーデント センサー**（Ardent Censer・3504・2200G）: 魔力45 体力回復量とシールド量10% 基本マナ自動回復125% 移動速度4% サンクティファイ 味方に体力回復効果またはシールドを付与すると、6秒間、自身とその味方の両方が強化され、攻撃速度が25%増加して、20の魔法ダメージ 通常攻撃時効果を与える。
- **ルーデン エコー**（Luden's Echo・6655・2750G）: 魔力100 マナ600 スキルヘイスト10 エコー ダメージスキルが6発のエコーを放ち、対象と周囲の敵に追加魔法ダメージを与える。残りのエコーはメインの対象に向かって放たれ、20%のダメージを与える。
- **リッチ ベイン**（Lich Bane・3100・2900G）: 魔力100 移動速度6% スキルヘイスト10 追撃 スキル使用後、次の通常攻撃で追加魔法ダメージ 通常攻撃時効果を与える。
- **シャドウフレイム**（Shadowflame・4645・3200G）: 魔力110 魔法防御貫通15 シンダーブルーム 体力が40%未満の敵に対する魔法ダメージおよび確定ダメージがクリティカルとなり、ダメージが20%増加する。
- **ドーンコア**（Dawncore・6621・2500G）: 魔力45 体力回復量とシールド量16% 基本マナ自動回復100% ファーストライト 基本マナ自動回復100%ごとに、体力回復量とシールド量が2%、魔力が15増加する。
- **旋律のダイアデム**: 見つからず（`_items.md` の SR の行に無い）
- **アイオニア ブーツ**（Ionian Boots of Lucidity・3158・900G）: スキルヘイスト10 移動速度45 アイオニアン・インサイト 10のサモナースペルヘイストを獲得する。
- **スイフトネス ブーツ**（Boots of Swiftness・3009・1000G）: 移動速度55 俊足 スロウ効果が25%低下する。
- **マーキュリー ブーツ**（Mercury's Treads・3111・1250G）: 魔法防御20 移動速度45 行動妨害耐性30%
- **女神の涙**（Tear of the Goddess・3070・400G）: マナ240 マナフロー (8秒、最大4チャージ) スキルが命中すると最大マナが3(相手がチャンピオンの場合は2倍)増加する。最大360。 手助け 通常攻撃がミニオンに5の物理ダメージを追加で与える。
- **バンドルグラスの鏡**（Bandleglass Mirror・4642・900G）: 魔力20 基本マナ自動回復100% スキルヘイスト10
- **フェアリー チャーム**（Faerie Charm・1004・200G）: 基本マナ自動回復50%
- **フォビドゥン アイドル**（Forbidden Idol・3114・600G）: 基本マナ自動回復50% 体力回復量とシールド量8%
- **増魔の書**（Amplifying Tome・1052・400G）: 魔力20
- **ルビー クリスタル**（Ruby Crystal・1028・400G）: 体力150
- **リデンプション**（Redemption・3107・2300G）: 魔力30 スキルヘイスト15 基本マナ自動回復100% 体力回復量とシールド量10% 介入 2.5秒後に味方ユニットの体力を150 - 350回復し、敵チャンピオンに最大体力の10%の確定ダメージを与える。
- **セラフ エンブレイス**: 見つからず（`_items.md` の SR の行に無い）
- **ラバドン デスキャップ**（Rabadon's Deathcap・3089・3500G）: 魔力130 マジカルオーパス 合計魔力を30%増加させる。
- **ブラスティング ワンド**（Blasting Wand・1026・850G）: 魔力45

**材料（Data Dragon 16.23.1 の item.json の `from`。コアに出た完成品）**

- ムーンストーンの再生（2,200G） ＝ キンドルジェム ＋ バンドルグラスの鏡
- 囁きのサークレット（2,250G） ＝ フォビドゥン アイドル ＋ ルビー クリスタル ＋ 女神の涙
- アーデント センサー（2,200G） ＝ エーテル ウィスプ ＋ フォビドゥン アイドル
- ルーデン エコー（2,750G） ＝ ロスト チャプター ＋ ヘクステック オルタネーター
- リッチ ベイン（2,900G） ＝ シーン ＋ エーテル ウィスプ ＋ ブラスティング ワンド
- シャドウフレイム（3,200G） ＝ ヘクステック オルタネーター ＋ ムダニ デカイ ロッド
- ドーンコア（2,500G） ＝ ブラスティング ワンド ＋ フォビドゥン アイドル ＋ フォビドゥン アイドル

### wiki: ソナ（エージェントの読み取り。`research\sona_wiki.md` をそのまま入れた）
#### wiki: ソナのスキル（情報欄の「Last changed」は V26.23）
- 出典: LoL wiki（英語版）の `Sona`・`Sona/Patch_history`・`Sona/Strategy` です。保存済みの HTML を本文だけにしたテキスト（`SP\wikitext\Sona.txt` ほか2つ）を読みました。テキストの変換で落ちたもの（タブ名・吹き出し・レベルごとの値・値段の種類）は、`SP\dl\wiki\Sona*.html` で確かめました。
- 版: Sona は oldid=4012300 です（「This page was last edited on 25 April 2026, at 15:51.」。HTML の parser cache の timestamp は 20261202032725）。Patch history は oldid=4095241（最終編集 2026-11-17 22:49）です。Strategy は oldid=3841253（最終編集 2024-12-16 01:05）です。
- 照合に使ったもの: DD は `SP\digest\dd\Sona.md` です。基本ステータスとアイテムの有無は、リポジトリの Data Dragon 16.23.1（`claude_works\data\static\ddragon\16.23.1\` の champion.json・item.json）と、maps.json・queues.json で見ました。メイヘムの調整は `SP\digest\mayhem_overrides.md`（以下「メイヘムの表」）です。
- 印: 印のない値は wiki です。（DD）は Data Dragon、（メイヘムの表）は mayhem_overrides.md、（組み合わせ）は wiki の ARAM の違いにメイヘムの表を重ねた値です。
- 「Last changed」の照合: 情報欄の V26.23 は、メイヘムの表の Module の「Last changed」（V26.23）と一致します。変更履歴のいちばん新しい行（V26.23）とも一致します。ただし V26.23 の行は、スキン DJ Sona の音楽の変更だけです（下の「変更履歴」）。
- 名前の注: スキル名は DD の日本語名です。パッシブの中の効果名 Melody・Staccato・Diminuendo・Tempo は、対応表にも DD にも無いので英語のままです（日本語名見つからず）。Accelerando は DD の「アッチェレランド」です。ほかのチャンピオンのスキル名（Wind Wall など）も英語のままです（日本語名見つからず）。

- **パッシブ**（Power Chord）:
  - 日本語名: パワーコード（DD）。中身は3つです。(1) Accelerando（アッチェレランド）: スキルヘイストのスタック。(2) Melody: 通常スキルを使うたびに出るオーラ。(3) Power Chord: 通常スキル3回の後の、強化した通常攻撃。
  - Accelerando の溜まり方: Q が敵チャンピオンに当たるたびに、1スタックです。W で傷ついた味方を回復したとき、または盾で一定のダメージを防いだときも、1スタックです。原文「each time she hits an enemy champion with Hymn of Valor and each time she mitigates sufficient damage or heals damaged allies with Aria of Perseverance」
  - Q の数え方: 音波1本ごとに数えます（「for each bolt that hits an enemy champion」）。音波は2本なので、1回で最大2スタックです（計算）。
  - W の「一定のダメージ」: W の欄の「Minimum Damage Mitigated: 25 / 45 / 65 / 85 / 105」です。
  - 1スタックの効果: 通常スキルのスキルヘイスト +0.5 です。原文「For each stack, Sona gains 0.5 basic ability haste, up to 60 at maximum stacks.」
  - 最大（SR）: 120スタック、スキルヘイスト60です（「stacking up to 120 times」）。
  - 最大（ARAM）: 60スタック、スキルヘイスト30です。原文「Maximum Accelerando stacks changed to 60.」「Maximum basic ability haste changed to 30.」
  - 最大（メイヘム）: メイヘムの表に、パッシブの行はありません。そのため、ARAM と同じ60スタック・30です（組み合わせ）。
  - 最大の後: 条件を満たすたびに、R の残りの CD が1.5秒縮みます。原文「At maximum stacks, she instead reduces the current cooldown of Crescendo by 1.5 seconds each time.」
  - ARAM・メイヘムの最大の後: 最大が60なので、60スタックの後から R の CD が縮むとみられます（推測）。
  - Accelerando の照合: 0.5・120・60・1.5秒は、説明文と V11.16 の文で一致します。V11.16 の原文「She gains 0.5 basic ability haste per stack of Accelerando, up to 60 basic ability haste at 120 stacks. At maximum stacks, each stack gained thereafter reduces Crescendo's current cooldown by 1.5 seconds per stack.」
  - Melody の共通 CD: 通常スキルを使うと、ほかの通常スキルに0.5秒の共通 CD が付きます。照合: 説明文と V1.0.0.143「Global cooldown reduced to 0.5 seconds from 2.」で一致します。
  - オーラの時間: 3秒です。オーラは、自分と近くの味方チャンピオンを強くします。原文「she generates a unique aura for 3 seconds that empowers herself and nearby allied champions.」
  - オーラの時間の照合: V4.13「Aura duration changed to 3 seconds from indefinite.」と一致します。V6.14 から、味方に付けても時間は延びません（「Aura duration no longer extends for up to 2 seconds when affecting allies.」）。
  - オーラの数: 同時に1つだけです（「Only one aura can be active at a time.」。1か所だけ）。
  - オーラの半径: 400（Edge range）です。Q・W・E の欄の「EFFECT RADIUS」の 400 で、HTML の吹き出しは「Aura radius, center-to-edge」です。照合: V6.14「Aura radius increased to 400 from 350.」と一致します。
  - オーラで付く効果の時間: スキルごとに違います。Q は次の通常攻撃まで5秒以内、W の盾は1.5秒、E の移動速度は3秒です（各スキルの欄）。
  - Power Chord の溜まり方: 通常スキル1回で1スタック、最大3です。原文「Sona's basic abilities generate a stack of Power Chord, stacking up to 3 times.」要約の文は「permanent stacks」（時間で消えない）です。
  - 強化攻撃: 3スタックで、次の通常攻撃が強化されます。振りかぶりは止められません（uncancellable windup）。
  - 強化攻撃のダメージ: 20〜270（レベルに応じて）(+20% AP) の追加の魔法ダメージです。
  - レベルごとの値（HTML の吹き出し。20個）: 20 / 30 / 40 / 50 / 60 / 70 / 80 / 90 / 105 / 120 / 135 / 150 / 165 / 180 / 195 / 210 / 225 / 240 / 255 / 270。式は「10 + 10 per level until level 8, then + 15 per level」です。
  - ダメージの照合: レベル18の値は240です。V11.19「Base damage reduced to 20 – 240 (based on level) from 20 – 245 (based on level).」と一致します。表示が270（20個目）まで続く理由は、変更履歴に見つからず。
  - 20% AP の照合: 説明文だけです（1か所）。V14.7 の Staccato の「28% AP → 30% AP」は、20% AP × 1.4 と × 1.5 に当たり、合います（計算）。
  - Q の後（Staccato）: ダメージが 30〜405（レベルに応じて）(+30% AP) になります。ふつうの1.5倍です。
  - Staccato のレベルごとの値（HTML。20個）: 30 / 45 / 60 / 75 / 90 / 105 / 120 / 135 / 157.5 / 180 / 202.5 / 225 / 247.5 / 270 / 292.5 / 315 / 337.5 / 360 / 382.5 / 405。
  - Staccato の照合: レベル18の360と 30% AP は、V14.7「Staccato base damage increased to 30 – 360 (based on level) from 28 – 336 (based on level).」「Stacatto AP ratio increased to 30% AP from 28% AP.」と一致します。1.5倍は V14.7「Staccato damage modifier increased to 150% from 140%.」と一致します。
  - W の後（Diminuendo）: 対象の大きさを8%小さくし、与えるダメージを 25% (+100 AP ごとに 4%) 下げます。3秒です。原文「Reduces the target's size by 8% and damage dealt by 25% (+ 4% per 100 AP) for 3 seconds.」
  - Diminuendo の照合: 25%・4%・3秒・小さくなることは、V6.14 と一致します（「Target now deals 25% less damage for 3 seconds」「AP scaling increased to 4% AP per 100 AP」「Now shrinks targets for duration of debuff.」）。8% は1か所だけです。
  - E の後（Tempo）: 50% (+100 AP ごとに 4%) のスロウを、2秒付けます。上限は99%です。
  - Tempo の照合: 50% は V12.19「Base slow increased to 50% from 40%.」と一致します。2秒は V1.0.0.113 の文「Slows the target by 25% for 2 seconds.」と一致します。99% は E の注「it would require at least 1225 AP」と、計算で合います（50 + 4 × 12.25 = 99）。
  - Tempo が効かない相手: 行動妨害を受けない状態の敵には、スロウが効きません（Unknown Patch「Undocumented / Bug Fix: Tempo no longer slows cc-immune targets.」）。
  - 攻撃のリセット: 強化攻撃を得たとき、通常攻撃のタイマーがリセットされます。原文「Gaining Power Chord's empowered attack resets Sona's basic attack timer.」照合: V1.0.0.143「New Effect: Resets Sona's basic attack timer.」と一致します。
  - 注: 強化攻撃は、ほかの on-hit の効果も付けます。会心も、ふつうに出ます。
  - 注: 投射物が飛んでいる間にスキルを使っても、効果は変わりません。
  - 注: 蘇生（resurrection）に入っても、スタックは残ります。
  - 注: ワードと植物には、発動しても消費されず、効果も付きません。
  - 注: スタックの数は、体力バーの下に、自分にだけ見えます。準備ができると、最後のスキルの色の輪（Q 青・W 緑・E 紫）が出ます。
  - 防がれ方: スペルシールドで防がれます。パリィ（通常攻撃を防ぐ効果）でも防がれます。ダメージの種類は Proc damage の魔法です。

- **Q**（Hymn of Valor）:
  - 日本語名: ヒム・オブ・ヴァロー（DD）。
  - 欄の値: コスト 50 / 55 / 60 / 65 / 70 マナ。CD 8。詠唱 none。範囲（EFFECT RADIUS）825（Centered range。吹き出し「Sound bolts search range」）と 400（Edge range。吹き出し「Aura radius, center-to-edge」）。速さ 1300（吹き出し「Sound bolts missile speed」）。
  - CD（SR）: 8秒です。照合: 欄、ページ末の吹き出し「COOLDOWN: 8」、V4.13「Cooldown increased to 8 seconds from 7.」、DD の CD 8 で一致します。
  - CD（ARAM）: 10秒です（「Cooldown changed to 10 seconds.」）。
  - CD（メイヘム）: 8秒です（メイヘムの表「Cooldown reduced to 8 seconds from 10.」。ARAM から −2秒）。表の「from 10」は、ページの ARAM の違い（10秒）と一致します。
  - コストの照合: 欄、V11.16「Mana cost reduced to 50 / 55 / 60 / 65 / 70 from 75 / 80 / 85 / 90 / 95.」、DD で一致します。
  - 対象: 近くの見えている敵2体に、音波を撃ちます。チャンピオンを優先します。原文「Sona sends out bolts of sound to the two nearest visible enemies, prioritizing champions.」照準は Auto（自動）です。
  - 見えていない敵: 狙いません。V11.19「Removed: Bolts no longer target enemies that are not in vision.」と、今の「visible enemies」が合います。
  - ダメージ: 音波1本ごとに、50 / 85 / 120 / 155 / 190 (+40% AP) の魔法ダメージです。照合: V25.08「Bolt base damage increased to 50 / 85 / 120 / 155 / 190 from 50 / 80 / 110 / 140 / 170.」と V10.17「Active AP ratio reduced to 40% AP from 50% AP.」で一致します。
  - ダメージ（ARAM・メイヘム）: ARAM の違いにも、メイヘムの表にも、ダメージの行はありません。SR と同じ値です（組み合わせ）。
  - 視界: 当たった敵の周りの視界を、1秒出します。詠唱の時点で付きます（注「Sight of the targets' area is granted on-cast.」）。照合: V11.16「Now grants vision of targets for 1 second as soon as it is cast.」と一致します。
  - Accelerando: 敵チャンピオンに当たった音波1本ごとに、1スタックです。
  - Melody（オーラ）: ソナとタグした味方チャンピオンの次の通常攻撃（5秒以内）に、追加の魔法ダメージ（on-hit）が付きます。量は 10 / 15 / 20 / 25 / 30 (+ソナの AP の10%) です。
  - Melody の照合: 基本値は V7.24「Base on-hit magic damage reduced to 10 / 15 / 20 / 25 / 30 from 20 / 30 / 40 / 50 / 60.」と一致します。係数は V14.7「On-hit AP ratio reduced to 10% AP from 20% AP.」と一致します。5秒は V4.13 の文「within the next 5 seconds」と一致します。
  - Melody の仕様: 追加ダメージは、ソナ自身のダメージの効果を発動します。キルは、付けた味方のものです（V13.21「Damage now triggers Sona's own damage effects but still grants kill credit to the ally applying it.」）。
  - Melody の仕様: 味方への強化は、enchantment redirection に従います（注「The Melody empowerment given to tagged allies respects enchantment redirection.」）。
  - 範囲の照合: 825 は、欄と DD の射程 825 で一致します（ページの中では欄だけ）。
  - 範囲の食い違い: V4.17 は「Fixed a bug where the damage range was 700 instead of the intended 850.」です。今の 825 との間の変更は、変更履歴に見つからず（両方を記録）。
  - 速さ 1300: 欄だけです（1か所）。
  - 防がれ方: スペルシールドで防がれます。投射物として止められます（吹き出し「This ability will be intercepted by Yasuo's Wind Wall, Braum's Unbreakable, Samira's Blade Whirl, and Mel's Rebuttal.」）。
  - ダメージの種類: 音波は Area damage、Melody の攻撃は Proc damage です（注）。
  - 注: Melody の強化攻撃は、ワードには発動しても消費されません。

- **W**（Aria of Perseverance）:
  - 日本語名: パーセヴァランス（DD）。
  - 欄の値: コスト 80 / 85 / 90 / 95 / 100 マナ。CD 10。詠唱 none。範囲 1000（Centered range。吹き出し「Heal search range」）と 400（Edge range。吹き出し「Aura radius, center-to-edge」）。速さ 1300（吹き出し「Heal missile speed」）。
  - CD（SR）: 10秒です。照合: 欄、吹き出し「COOLDOWN: 10」、V4.13「Cooldown increased to 10 seconds from 7.」、DD の CD 10 で一致します。
  - CD（ARAM）: 13秒です（「Cooldown changed to 13 seconds.」）。
  - CD（メイヘム）: メイヘムの表に、CD の行はありません。そのため13秒です（組み合わせ）。
  - コストの照合: 欄、V11.16「Mana cost reduced to 80 / 85 / 90 / 95 / 100 from 105 / 110 / 115 / 120 / 125.」、DD で一致します。
  - 回復の対象: 自分と、近くで最も傷ついた味方チャンピオン1人です。原文「Sona heals herself and sends out a tone to heal the most wounded allied champion nearby.」
  - 「most wounded」の意味: HTML の吹き出しは「Based on greatest % missing health」です（減った体力の割合が、最も大きい味方）。テキストの変換で落ちていました。
  - 誰も傷ついていないとき: 最も近い味方が対象です（注「If no one is injured, Aria of Perseverance will target the closest allied champion.」）。
  - ステルスの味方: 音は追いかけます。ただし、見えるようにはしません（注）。
  - 回復量（SR）: 30 / 45 / 60 / 75 / 90 (+30% AP) です。照合: V12.10「Base heal reduced to 30 / 45 / 60 / 75 / 90 from 30 / 50 / 70 / 90 / 110.」と V14.7「Heal AP ratio increased to 30% AP from 15% AP.」で一致します。
  - 回復量（ARAM）: 45 / 56.25 / 67.5 / 78.75 / 90 (+20% AP) です。原文「Base heal changed to 45 / 56.25 / 67.5 / 78.75 / 90.」「Heal AP ratio changed to 20% AP.」
  - 回復量（メイヘム）: 45 / 56.25 / 67.5 / 78.75 / 90 (+30% AP) です（組み合わせ）。基本値は ARAM のままです。係数はメイヘムの表「Heal AP ratio increased to 30% AP from 20% AP.」です。表の「from 20%」は、ページの ARAM の違いと一致します。
  - Melody（オーラの盾）: ソナとタグした味方チャンピオンに、1.5秒の盾が付きます。
  - 盾の量（SR）: 25 / 45 / 65 / 85 / 105 (+ソナの AP の25%) です。照合: V12.10「Base shield reduced to 25 / 45 / 65 / 85 / 105 from 25 / 50 / 75 / 100 / 125.」「Shield AP ratio reduced to 25% AP from 30% AP.」で一致します。1.5秒は V4.13 の文「for up to 1.5 seconds」と一致します。
  - 盾の量（ARAM）: 65 / 75 / 85 / 95 / 105 (+20% AP) です。原文「Aura base shield changed to 65 / 75 / 85 / 95 / 105.」「Shield AP ratio changed to 20% AP.」
  - 盾の量（メイヘム）: 65 / 75 / 85 / 95 / 105 (+25% AP) です（組み合わせ）。基本値は ARAM のままです。係数はメイヘムの表「Shield AP ratio increased to 25% AP from 20% AP.」です。表の「from 20%」は、ページの ARAM の違いと一致します。
  - メイヘムの注: 回復と盾の係数だけが、SR と同じ値に戻っています。CD（13秒）と基本値は、ARAM の値のままです（組み合わせ）。
  - Accelerando: 傷ついた味方を回復したとき、または盾で味方の最低量のダメージを防いだときに、1スタックです。最低量は 25 / 45 / 65 / 85 / 105 です。照合: V12.11「Minimum damage blocked reduced to 25 / 45 / 65 / 85 / 105 from 25 / 50 / 75 / 100 / 125.」と一致します。ARAM の違いに、最低量の行はありません。
  - 不具合の修正: ムーンストーンの再生 を持つとき、W の詠唱だけでは Accelerando が付きません（V13.14「Bug Fix: Cast no longer grants a stack of Accelerando while having Moonstone Renewer.」）。
  - 範囲の照合: 1000 は、欄と DD の射程 1000 で一致します（ページの中では欄だけ）。速さ 1300 は欄だけです。
  - 防がれ方: 投射物として止められます（Counters の Projectile）。照準は Auto、対象は Self と Allies です。

- **E**（Song of Celerity）:
  - 日本語名: セレリティ（DD）。
  - 欄の値: コスト 65 マナ。CD 14。詠唱 none。範囲 400（Edge range。吹き出し「Aura radius, center-to-edge」）。
  - CD: 14秒です。照合: 欄、吹き出し「COOLDOWN: 14」、V12.1「Cooldown increased to 14 seconds from 12.」、DD の CD 14 で一致します。
  - CD（ARAM・メイヘム）: ARAM の違いは記載なしです。メイヘムの表にも行がありません。そのため、どちらも14秒です（組み合わせ）。
  - コストの照合: 欄、V11.16「Mana cost reduced to 65 from 90.」、DD で一致します。
  - 自分の加速: 20% (+100 AP ごとに 2%) の移動速度を、7秒得ます。原文「Sona gains 20% (+ 2% per 100 AP) bonus movement speed for 7 seconds.」
  - ダメージを受けたとき: 3秒の時点で終わります。3秒を過ぎていれば、すぐ終わります。原文「If she takes damage during this time, the duration ends prematurely once or if 3 seconds have elapsed.」
  - 自分の加速の照合: 20% は V10.5「Self bonus movement speed increased to 20% at all ranks」と一致します。2% は V10.17「Self bonus movement speed AP ratio reduced to 2% per 100 AP」と一致します。7秒は V6.14 の「up to 7 seconds if Sona is out of combat」と一致します。
  - Melody（味方の加速）: タグした味方チャンピオンが、10 / 12 / 14 / 16 / 18% (+ソナの AP 100 ごとに 2%) の移動速度を、3秒得ます。
  - Melody の対象: E は「Tagged allied champions」だけです。Q・W は「Sona and tagged allied champions」です。
  - 味方の加速の照合: V14.7「Ally bonus movement speed increased to 10 / 12 / 14 / 16 / 18% from 10 / 11 / 12 / 13 / 14%.」と一致します。V10.17「Ally bonus movement speed AP ratio reduced to 2% per 100 AP from 3% per 100 AP.」、V6.14「Aura movement speed duration increased to 3 seconds from 1.5.」とも一致します。
  - 注: パッシブの Tempo で99%のスロウにするには、1225 AP 以上が要ります。
  - 照準は Auto、対象は Self と Allies です。
  - 範囲の照合: 400 は欄だけです（ページの中で1か所）。V6.14 のオーラの半径（400）と合います。DD の射程は 430 です（下の「DD との違い」）。
  - V25.22: 加速の音（SFX）の不具合の修正だけです（「Bug Fix: Haste no longer triggers both perspectives' SFX (self and others) for the player.」）。

- **R**（Crescendo）:
  - 日本語名: クレッシェンド（DD）。
  - 欄の値: コスト 100 マナ。CD 140 / 120 / 100。詠唱 0.25秒。射程（RANGE）1000（Centered range）。幅 280（Edge range）。速さ 2400。
  - CD の照合: 欄、吹き出し「COOLDOWN: 140 / 120 / 100」、V1.0.0.113「Cooldown decreased to 140 / 120 / 100 seconds from 170 / 150 / 130.」、DD で一致します。
  - CD（ARAM・メイヘム）: ARAM の違いは記載なしです。メイヘムの表にも行がありません。そのため、どちらも同じ値です（組み合わせ）。
  - CD を縮める仕組み: Accelerando が最大の後、Q・W の条件を満たすたびに1.5秒縮みます（パッシブ）。
  - コストの照合: 欄、V5.5「Mana cost reduced to 100 at all ranks from 100 / 150 / 200.」、DD で一致します。
  - 効果: 狙った方向に和音を放ちます。当たった敵に魔法ダメージを与え、1.5秒スタンさせます。原文「Sona strikes an irresistible chord in the target direction that deals magic damage to enemies hit and stuns them for 1.5 seconds.」
  - スタンの時間: 1.5秒は、詳しい説明文だけです（1か所）。要約の文は「briefly stuns them」です。
  - ダメージ: 150 / 250 / 350 (+50% AP) の魔法ダメージです。照合: 50% AP は V3.14「AP ratio reduced to (+50% AP) from (+80% AP).」と一致します。基本値は、登場時（V1.0.0.101）の「150 / 250 / 350」と同じです。その間の変更は見つからず。
  - 対象: 敵のユニット全部です（V11.16「New Effect: Now affects every enemy unit, instead of only enemy champions.」）。今の説明文も「enemies hit」です。
  - 射程の照合: 1000 は、欄と V1.0.0.105「Range reduced to 1000 from 1100.」で一致します。DD は 900 です。
  - 1か所だけ（欄）の値: 詠唱 0.25、幅 280、速さ 2400。
  - 撃つ位置: 詠唱の始まりにいた場所から出ます（注「This ability will cast from wherever the caster is at the start of the cast time.」）。
  - 注: スタン中の敵は、ダンスのエモートをします。
  - 防がれ方: スペルシールドで防がれます。投射物として止められます（Q と同じ吹き出し）。ダメージの種類は Area damage の魔法です。照準は Direction（方向）です。

- **基本ステータス**:
  - 体力 550（+91）。マナ 340（+45）。
  - 体力回復 5.5（+0.55）。マナ回復 11.5（+0.4）。どちらも5秒あたり（HP5・MP5）です。
  - 物理防御 26（+4.2）。魔法防御 30（+1.3）。
  - 攻撃力 49（+3）。会心のダメージ 200%。
  - 移動速度 325。通常攻撃の射程 550。
  - 攻撃速度 0.644（成長 +2.3%）。振りかぶり 17.182%。AS ratio は「N/A」（基本の攻撃速度と同じという意味）。弾速 1500。
  - 当たり判定など: Gameplay radius 65、Selection radius 110、Pathing radius 35、Selection height 145、Acquisition radius 800。
  - DD との照合: DD の champion.json（16.23.1）と、攻撃力の成長のほかは一致します。攻撃力の成長は、DD が 0、wiki が +3 です。wiki の値は V10.5「Attack damage growth increased to 3 from 2.」と一致します。
  - 変更履歴との照合: 体力 550・成長91・物理防御の成長4.2・魔法防御の成長1.3 は、V12.10 と一致します。物理防御 26 は V11.19、マナ 340 は V10.17、攻撃力 49 は V10.5 と一致します。体力回復 5.5 は V8.3、マナ回復 11.5 は V5.22、移動速度 325 は V5.1 と一致します。
  - 弾速の食い違い: 情報欄は 1500 です。V1.0.0.143 は「Basic attack and Power Chord projectile speeds increased to 2000 from 1500.」です。その後の変更は、変更履歴に見つからず（両方を記録）。
  - 情報欄の Special statistics（HTML のタブで確認。テキストではタブ名が落ちていました）:
    - ARAM: 与えるダメージ +0%、受けるダメージ +0%。メイヘムの表の Module の aram（±0%・±0%）と一致します。
    - Swiftplay と Arena: 値なし（空のタブ）。
    - Nexus Blitz: 与える −5%、受ける +0%、回復 −10%、シールド −10%（使わない）。
    - One For All: 与える +0%、受ける +0%（使わない）。
    - Ultra Rapid Fire: 与える −10%、受ける +0%、回復 −30%（使わない）。
    - Ultimate Spellbook: 与える +0%、受ける +0%（使わない）。
    - ARAM: Mayhem のタブはありません。
  - 情報欄のほかの値: 難易度の内訳は Damage 2・Toughness 1・Control 2・Mobility 1・Utility 2 です。Role は Support、Tag は Ally Protection・Crowd Control・Magic です。クラスは Enchanter、Range type は Ranged、Adaptive type は Magic、リソースはマナです。登場は 2010-09-21 です。

- **値段**: 225 BE / 260 RP。テキストは「225 | 260」だけでした。HTML のカテゴリ「Category:225 BE champion」「Category:260 RP champion」で、どちらが BE か RP かを確かめました。

- **変更履歴**:
  - V26.19〜V26.23: スキルと数値の変更は、読めた範囲になし。
  - V26.23: スキン DJ Sona（日本語名見つからず）の音楽の変更だけです。要点は「With each use of Sona's ability, the music will respond by "unlocking" an additional layer, building towards a full track.」です。HUD のミュートのボタンの修正もあります。
  - V26.19〜V26.22: 読めた範囲に変更なし。
  - V25.22・V25.15: 音の不具合の修正だけです（E の SFX、DJ Sona の音楽）。
  - 大きい変更1（最後の数値の変更）: V25.08「Bolt base damage increased to 50 / 85 / 120 / 155 / 190 from 50 / 80 / 110 / 140 / 170.」（Q）。
  - 大きい変更2: V14.7 です。W の回復の係数が 15% → 30% AP になりました。Staccato が 140% → 150% になりました。Q の Melody の係数が 20% → 10% AP になりました。E の味方の加速が 10 / 12 / 14 / 16 / 18% に上がりました。
  - 大きい変更3: V11.16（Gameplay Update）です。Accelerando が加わりました。Q・W・E のマナが下がりました。味方にオーラを付けたときのマナの返還（30）が無くなりました。R の「通常スキルの CD を 10 / 25 / 40% 縮める」効果が無くなり、R が敵のユニット全部に効くようになりました。
  - メイヘムの表の変更（Q の CD、W の係数）: ソナの変更履歴のページには載っていません（「ARAM」「Mayhem」の語がありません）。いつ変わったかは見つからず。

#### wiki: モード別の違い（Map-Specific Differences）
| スキル | 違い（原文） |
|---|---|
| パッシブ | ARAM differences: 「Maximum Accelerando stacks changed to 60.」「Maximum basic ability haste changed to 30.」 / Swiftplay differences: 記載なし |
| Q | ARAM differences: 「Cooldown changed to 10 seconds.」 / Swiftplay differences: 記載なし |
| W | ARAM differences: 「Cooldown changed to 13 seconds.」「Base heal changed to 45 / 56.25 / 67.5 / 78.75 / 90.」「Heal AP ratio changed to 20% AP.」「Aura base shield changed to 65 / 75 / 85 / 95 / 105.」「Shield AP ratio changed to 20% AP.」 / Swiftplay differences: 記載なし |
| E | ARAM differences: 記載なし / Swiftplay differences: 記載なし |
| R | ARAM differences: 記載なし / Swiftplay differences: 記載なし |

- タブの確認: HTML の「Map-Specific Differences」のタブは3つ（パッシブ・Q・W）だけです。E と R にはありません。中の見出し（ARAM differences など）は、テキストにも残っていました。
- ほかのモード（使わない）: パッシブに Ultra Rapid Fire の違い（「Global cooldown set to 0.5 seconds.」）と、Arena の違い（「New Effect: Gains 12.5 Accelerando stacks per round.」）があります。
- Swiftplay: スキルの違いは、どこにもありません。情報欄の Special statistics の Swiftplay のタブも空です。
- **メイヘムでの値（組み合わせ）**: メイヘムの表の説明「ARAM: Mayhem features all overrides from regular ARAM plus an additional layer of overrides for specific champions, items, and runes.」に従い、ページの ARAM の違いにメイヘムの表を重ねました。ソナのページ自体には、メイヘムの値は書かれていません。
  - パッシブ: 最大60スタック・スキルヘイスト30です（ARAM のまま）。
  - Q: CD 8秒です（メイヘムの表。ARAM の10秒から −2秒で、SR と同じ値）。ダメージは SR と同じです。
  - W: CD 13秒（ARAM のまま）。回復 45 / 56.25 / 67.5 / 78.75 / 90 (+30% AP)。盾 65 / 75 / 85 / 95 / 105 (+25% AP)。係数だけが SR と同じ値で、CD と基本値は ARAM の値です。
  - E・R: SR と同じ値です（違いの記載なし）。
  - チャンプ全体: 与えるダメージ ±0%、受けるダメージ ±0% です（Module の aram。メイヘムの表に全般の行なし）。
  - 照合: メイヘムの表の「from」の値（Q 10秒、W の回復 20% AP、盾 20% AP）は、ページの ARAM の違いと一致します。
- **ARAM: Mayhem** の記載: 読めた範囲に無し。Sona・Patch history・Strategy の3ページのテキストと HTML に、「Mayhem」の語がありません。
- **読めた範囲**: `Sona.txt` 1〜2503行（全部）、`Sona_Patch_history.txt` 1〜1303行（全部）、`Sona_Strategy.txt` 1〜200行（全部）です。HTML は、Grep と Python（読むだけ）で、タブ（data-title）、吹き出し（title・data-bot-values）、値段のカテゴリ、最終編集日、版を見ました。
  - チャンプのページの HTML のファイルの時刻は 14:52 でした（指示では 13:57 の保存）。中身の版は oldid=4012300、parser cache の timestamp は 20261202032725 です。

#### wiki: Strategy（最終編集 2024-12-16 01:05。アーカイブ）
- アーカイブ: 冒頭に「Strategy is highly subjective and may become outdated without any notice. Because of this, the League of Legends Wiki has decided to retire strategy pages and would recommend using other platforms (such as YouTube) to find guides.」「This page continues to exist for archive purposes.」とあります。最終編集は「This page was last edited on 16 December 2024, at 01:05.」です。
- 節: Champion Spotlight（YouTube の動画だけで、文なし）、Recommended Items（アイコンの表）、Tips、Tricks（Ability Usage・Runes Usage・Item Usage）、Countering です。Runes Usage は中身が空です。
- 要約（集団戦と味方の守り方を先に。数値は使わない。「合う」の文だけから）:
  - 味方の近くで戦います。オーラは、味方が固まっているときに最も効きます。
  - スキルを使ったら、オーラが出ている間に味方に触れて、効果を付けます（タグ）。ただし、自分が敵に捕まらないようにします。
  - 狙われている味方がいるときに W を使い、オーラの盾を付けます。W は、自分の生き残りにも使えます。
  - パワーコードは、最後に使った通常スキルで効果が変わります。効果は、どれも AP で伸びます。
  - 戦いの前にパワーコードを溜めておくと、最初から効果を使えます。
  - パワーコードは、通常攻撃のタイマーをリセットします。通常攻撃の後に3つ目のスキルを使うと、続けて強化攻撃を出せます。
  - 敵のキャリーに W の後の強化攻撃（Diminuendo）を当てると、敵のダメージが下がり、戦いを変えられます。
  - E の移動速度は、味方にも付きます。E の後の強化攻撃（Tempo）のスロウと合わせると、追うのも逃げるのも楽になります。
  - R は、敵のチーム全体をスタンさせられる強い行動妨害です。無駄にせず、大事な場面で使います。迎え撃つ（カウンターエンゲージ）のに使うと成功しやすい、と書かれています。
  - フラッシュで位置を直すと、R を多くの敵に当てられます。
  - スキルを回し続けると、マナがすぐ減ります。マナの元になるものを使って、戦場にいる時間を延ばします。
  - 敵として: ソナを見たら散らばります（R でまとめてスタンされないように）。ソナは打たれ弱いので、味方と一緒に先に倒します。
  - 敵として: Q は見えている敵だけを自動で狙うので、茂みと視界で避けられます。ソナのダメージは魔法なので、魔法防御が効きます。ソナがいる敵は深追いしません（E で逃げられる）。
- Recommended Items の表（文ではないので、照合の数に入れません。アイテムの有無だけ。DD 16.23.1 と、地図12＝ハウリング・アビス（queues.json でメイヘムの地図））:
  - Howling Abyss の表: ガーディアン オーブ、体力ポーション、ラバドン デスキャップ、アイオニア ブーツ、モレロノミコン、ルーデン エコー、ヴォイド スタッフ、ジーク コンバージェンス、ミカエルのるつぼ（DD の 773222）、ソラリのロケット、バンシー ヴェール、ゾーニャの砂時計、ソーサリー エリクサー は、地図12で買えます。Oracle's Extract（日本語名見つからず）は、DD に無いアイテムです。
  - Summoner's Rift の表で、今は無い・買えないもの: スペルシーフ エッジ（DD にあるが買えない）、Warding Totem（DD に同じ名前のアイテムなし）、Remnant of the Watchers と Athene's Unholy Grail（DD のアイテムに無い）。
  - Twisted Treeline の表: Athene's Unholy Grail のほかは、DD にあります。
- **Strategy の文の照合**:
  - 数え方: Tips・Tricks・Countering の箇条書きを、1行1つで数えました（49行）。1行の中で判定が分かれる3行（161・169・185行）は、2つに分けました。合計52です。行番号は `Sona_Strategy.txt` の行です。
  - 判定の決め方: 「合う」は、文が前提にするスキルの仕組み・値が、今のチャンプのページと合うものです（強さの評価の部分は、確かめていません）。「合わない」は、今のページの値と食い違うもの、または今は無いアイテムが前提のものです。「確かめられない」は、ページに無いこと（ほかのチャンピオン、アイテムの性能、SR の役割、評価だけの文）が前提のものです。
  - 合う:
    1. 86行「Make sure to tag your allies while Sona's auras are active, but avoid getting caught out by enemies.」: オーラ（3秒・半径400）で味方に効果を付ける仕組みと合います。
    2. 88行「Save Crescendo for the game-altering moment.」: R の CD が長い（140 / 120 / 100）ことと合います。
    3. 90行「Well-timed uses of Aria of Perseverance will grant you maximum survivability.」: W は自分も回復し、自分にも盾が付きます。
    4. 94行（敵として）「Spread out when you see Sona so she can't make your entire team dance.」: R は直線（幅280）で、当たった敵が全員スタン（ダンス）します。
    5. 96行（敵として）「Kill Sona first, as she will heal up her team if left alone for too long.」: W の回復と盾と合います。回復は自分と味方1人、盾はタグした味方全員です。
    6. 103行「Power Chord has three distinct effects based on the last basic ability Sona used. All of these effects scale with AP.」: 今のパッシブと合います。
    7. 105行「It will reset your auto attack, so use it after an initial attack for maximum output.」: 「Gaining Power Chord's empowered attack resets Sona's basic attack timer.」と合います。
    8. 107行「By charging it before a fight, you can gain the advantage from any of the effects at the very start.」: スタックは時間で消えません（「permanent stacks」）。
    9. 111行「Power Chord - Staccato makes Sona a good early game harasser.」: Staccato でダメージが増える前提は合います（SR のレーンの評価）。
    10. 113行「Power Chord - Diminuendo will apply a 25% (+ 4% per 100 AP) damage reduction debuff upon a target for 3 seconds.」: 今の値と同じです。今は大きさ −8% も付きます。
    11. 115行「In a battle using Aria of Perseverance along with Power Chord to hit the enemy's carry can help turn the tides of the fight.」: Diminuendo の仕組みと合います。
    12. 121行（E の移動速度と Tempo のスロウ）: E で味方も速くなり、Tempo でスロウが付く仕組みと合います。今は、E の詠唱で自分が速くなり、味方は Melody（タグ）で速くなります。
    13. 123行「Before leaving base, prepare Power Chord. ... chain Hymn of Valor and a basic attack IMMEDIATELY.」: スタックが消えないこと、Q の後は Staccato になることと合います（SR の話）。
    14. 125行「Sona's Hymn of Valor is very strong if leveled up quickly. ...」: Q のダメージは、ランクで上がります（50 → 190）。
    15. 127行（SR のレーンでの打ち合いと、W のマナ）: Q・W の効果と合います。W のコスト（80〜100）は、通常スキルで最も高いです。
    16. 129行「Use Aria of Perseverance when an ally is being focused in order to take advantage of the aura's shield.」: W の Melody の盾（1.5秒）と合います。
    17. 131行（チームと一緒にいる。オーラ・R・E はチームで効く）: オーラの半径400、R の直線、E の Melody と合います。一人で捕まりやすいことは、情報欄の Toughness 1・Mobility 1 と合います。
    18. 133行（スキルを回すとマナが減る）: コスト（Q 50〜70、W 80〜100、E 65、R 100）と、マナ 340（+45）と合います。
    19. 135行「Crescendo is a powerful CC that can stun an entire team. ... use it to counter-engage for the highest chance of success.」: R は、当たった敵を全員スタンさせます。
    20. 137行「Flash can be used to quickly reposition for a maximum target Crescendo.」: R は、詠唱の始まりの位置から出ます（注）。そのため、フラッシュは R の前に使う必要があるとみられます（推測）。
    21. 161行の前半「All of Sona's abilities (including her passive) scale with AP」: どのスキルにも AP の係数があります。
    22. 165行（集団戦で強いが、マナが減る。マナの元を使う）: 18 と同じ理由です。
    23. 169行の前半「Sona's Aria of Perseverance can shield multiple allies at once.」: W の盾は、タグした味方全員に付きます。
    24. 173行「Sona is fairly squishy throughout the game, especially at level 1. Work with your allies to kill her fast.」: 情報欄の Toughness 1 と合います。
    25. 177行（ソナとレーンの相方を削ると、W を使わせてマナを減らせる）: W のコストと合います（SR の話）。
    26. 179行（レーンでソナは相方を強くする）: Q・W・E の Melody と合います（SR の話）。
    27. 181行「Sona's harass is targeted, which means that to avoid her damage, you need to either block the damage or not be there to take it in the first place.」: Q は自動で狙い、スペルシールドと投射物を止める効果で防がれます。
    28. 183行「Hymn of Valor cannot auto-target enemies not in vision, so take advantage of brush and control vision.」: 今の「visible enemies」と V11.19 と合います。
    29. 185行の前半「Magic Resist in general can counter a Sona focusing on damage.」: ソナのダメージは魔法です。
    30. 187行「Do not overextend when chasing an enemy that is accompanied with Sona. Her Song of Celerity allows her to outrun you very quickly.」: E の自分の加速（7秒）と合います。
    31. 191行「Avoid grouping against a Sona. She can end up hitting all members of your team with Crescendo.」: R の直線と合います。
  - 合わない（使わない文）:
    1. 109行「Power Chord - Staccato will deal 40% more damage than Power Chord's base damage.」: 今は1.5倍（50%増し）です（V14.7 で 140% → 150%）。
    2. 119行「Power Chord - Tempo will apply a 40% (+ 4% per 100 AP) slow for 2 seconds.」: 今のスロウは50%です（V12.19 で 40% → 50%）。
    3. 145行（Spellthief's Edge が理想。ゴールドを稼ぐ）: スペルシーフ エッジ は、DD 16.23.1 で買えません（purchasable が false で、地図なし）。
    4. 147行（Ancient Coin）: Ancient Coin（日本語名見つからず）は、DD 16.23.1 に無いアイテムです。
    5. 163行（CDR のアイテムの一覧）: 一覧の Remnant of the Watchers と Athene's Unholy Grail は、DD 16.23.1 のアイテムに無いです。「CDR」も古い呼び方です（今のページは「ability haste」）。
  - 確かめられない:
    1. 117行「Aria of Perseverance's Power Chord also affects Dragon.」: ページに、ドラゴンへの効き方の記載がありません。
    2. 143行（サポートは ADC を守り、ワードを置き、少ないゴールドで作る）: SR の役割の話です。ワード（コントロール ワード・ステルス ワード）は、DD では地図12で売っていません。
    3. 149行（調和の聖杯）: アイテムはあります（DD の 773028。地図12）。性能はページに無いです。
    4. 151行（シーン・リッチ ベイン）: どちらも地図12で買えます。性能はページに無いです。
    5. 153行（オーラのアイテム）: ページに無い話です。
    6. 155行（フローズン ハート）: アイテムはあります（地図12）。性能はページに無いです。
    7. 157行（アビサル マスク）: アイテムはあります（地図12）。性能はページに無いです。
    8. 159行（ミカエルのるつぼ）: アイテムはあります（DD の 773222。地図12）。性能はページに無いです。
    9. 161行の後半「support Sona should prioritize CDR over AP」: ステータスの優先は、ページから決められません。
    10. 167行（アークエンジェル スタッフ と 調和の聖杯）: どちらもあります（地図12）。性能はページに無いです。
    11. 169行の後半（アーデント センサー の効果を延ばす）: アイテムはあります（地図12）。アイテムの時間は、ページに無いです。
    12. 175行（ソナの味方を無視しない）: 状況の評価で、ページから決められません。
    13. 185行の後半（ソラリのロケット・スペクター カウル）: どちらもあります（地図12）。性能はページに無いです。
    14. 189行（ソナは早く倒す価値がある）: 評価だけの文です。
    15. 193行（ブリッツクランク・スレッシュ・レオナで対抗）: ほかのチャンピオンの話です。
    16. 195行（ナミ・ソラカでレーンを止める）: ほかのチャンピオンの話です。
  - 数: 合う 31、合わない 5、確かめられない 16（計52）。

#### wiki: DD との違い
- E の射程: DD は 430 です。wiki の欄は範囲 400（オーラの半径）だけで、430 は見つからず。
- R の射程: DD は 900 です。wiki は 1000 です（欄。V1.0.0.105 とも一致）。
- 攻撃力の成長: DD の champion.json（16.23.1）は 0 です。wiki は +3 です。
- Q の対象: DD は「周囲の敵2体(チャンピオンか中立モンスターを優先)」です。wiki は「two nearest visible enemies, prioritizing champions」です。wiki に中立モンスターの優先は無く、DD に「見えている敵」の条件は無いです。
- W の回復の対象: DD は「自身と周囲の味方の体力を回復する」です。wiki は、自分と「最も傷ついた味方チャンピオン1人」です。
- E の詠唱の効果: DD は「周囲の味方の移動速度を増加させる」（詠唱の効果として）です。wiki では、詠唱で速くなるのはソナ自身です。味方は Melody（タグ）で速くなります。
- R の対象: DD は「触れた敵チャンピオン」です。wiki は「enemies hit」で、V11.16 から敵のユニット全部です。
- CD: DD の Q 8・W 10 は、SR の値です。wiki の ARAM の違いは Q 10・W 13 です。メイヘムでは Q 8・W 13 です（組み合わせ）。DD の E 14・R 140 / 120 / 100 は、wiki と同じです。
- 同じもの: コスト（Q・W・E・R）と、Q・W の射程（825・1000）は、DD と wiki で同じです。
- パッシブ: DD の説明には数値（0.5・120・1.5秒・3スタック）がありません。食い違いは見つからず。

#### 取得できなかった項目（wiki・ソナ）
- ソナのページの ARAM: Mayhem の記載: 見つからず（3ページとも「Mayhem」の語なし）。メイヘムの値は、メイヘムの表との組み合わせです。
- メイヘムの表の変更（Q の CD・W の係数）の時期: 見つからず。ソナの変更履歴に、ARAM・メイヘムの変更が載っていません。
- Swiftplay の違い: どのスキルにも記載なし。
- R のスタン1.5秒の2か所目: 見つからず（詳しい説明文だけ。要約は「briefly」）。
- Diminuendo の大きさ −8% の2か所目: 見つからず。
- R の詠唱 0.25・幅 280・速さ 2400、Q・W の速さ 1300 の2か所目: 見つからず（欄だけ）。
- パワーコードのダメージの表示が20レベル分（270・405 まで）になった理由: 見つからず。メイヘムのレベルの上限も、読めた範囲に無し。
- 弾速 1500 と、V1.0.0.143 の 2000 の食い違いの理由: 見つからず。
- Q の範囲 825 と、V4.17 の 850 の間の変更: 見つからず。
- DD の E の射程 430・R の射程 900 の根拠: wiki に見つからず。
- Strategy の Champion Spotlight: 動画だけで、文は無し。Runes Usage: 中身が空。
- 日本語名見つからず: Melody・Staccato・Diminuendo・Tempo、DJ Sona（スキン）、Oracle's Extract・Ancient Coin・Athene's Unholy Grail・Warding Totem（アイテム）。Remnant of the Watchers は、アイテムとしては DD に無いです（対応表には、オーグメント「ウォッチャーのレムナント」としてだけあります）。

### あなたの試合: ソナ（`user_w35.py`）

- 入力
  - processed（12/2 12:08 の build_dataset。468試合）: SR は 12/02 11:57 開始の試合まで、メイヘムは 12/02 00:47 開始の試合まで。
  - processed に無い LCU の試合: なし（12/2 の fetch_lcu は、LoL クライアントが起動していなかったので回していない）
  - あなたのメイヘム（リメイクを除く）: 124試合。
- 勝率は Wilson の95%区間。10試合未満は（参考）。リメイク・Bot・練習・チュートリアルは勝率から除く。
- LCU の試合は、味方への回復・シールドと死亡時間が0、ポジションと challenges の列が空（CLAUDE.md）。ダメージ比率・被ダメ＋軽減の比率・KP は計算した値（dmg_share・tank_share・kp_calc）。
- **ほかのプレイヤーの節は、集計だけ**です（シートにも集計だけを書く。試合ごとの日時・相手の名前は書かない）。

#### ソナを使った試合（全キュー。リメイク等も表に残す）
- 0試合（全キュー）

#### メイヘムの同じ試合の同クラスとの比べ（あなたの試合）
- メイヘムで使った試合なし

#### メイヘムで、あなた以外のソナ（あなたを除く両チーム。リメイクを除いた試合。集計だけ）
- （公開するメタメモでは、相手・味方にいたときのあなたのチームの勝敗と、3人未満の体の内訳・範囲・ビルド・オーグメントは載せていない。シートの担当メモ 6章と同じ決まり。数え方は第34波と同じ）
- **人数と平均**: 11人。ダメージ比率の平均 **13.4%**、被ダメ＋軽減の比率の平均 15.5%（第34波と同じ定義）。
- 内訳: 味方 7人・相手 4人。
- ダメージ比率の範囲: 4.2%〜27.1%（中央値 11.7%）。
- そのソナたちの K/D/A の平均: 4.1 / 8.5 / 29.9、デス/10分の平均 5.02。
- 最終ビルドに入っていた人数（11人中。多い順の上位12。消耗品・靴も数えた）: ムーンストーンの再生 10人、アイオニア ブーツ 7人、アーデント センサー 6人、旋律のダイアデム 5人、リデンプション 4人、ルーデン エコー 4人、囁きのサークレット 3人、セラフ エンブレイス 3人、リッチ ベイン 3人、ラバドン デスキャップ 2人、ドーンコア 2人、ブラスティング ワンド 1人
- うち、心の鋼 0人・ワーモグ アーマー 0人。
- オーグメントを選んでいた人数（11人中。多い順の上位12。勝率は出さない）: キミのためさ 2人、うぃ～！おりゃっ！ 2人、ソニックブーム 2人、クリティカルヒール 2人、マジックミサイル 2人、ヘクステック ソウル 2人、サウンドバリア 1人、魔帝 1人、死者の集い 1人、大急ぎ 1人、救急セット 1人、オーバーフロー 1人

#### ソナに倒されたデス（deaths の killer がソナ）
- 全キュー 1回、うちメイヘム 1回（processed の deaths.csv と、タイムラインのある LCU の試合）。キュー別: メイヘム 1回

#### 所持
- 所持（`champions_minimal` の ownership.owned。12/02 12:05 の取得）。購入日時 2026-10-14 21:31

### 選択画面の扱いと第34波の点（共通の担当メモ `brief\ctx\_common_w35.md` の行）
- 選択画面の決まり（[遠隔シート](../common/cheatsheet_ranged_26.23.md) 3-1）・買う判断・ビルドの決まりは、引用だけで、変えていません。

| 体 | 届け方（遠隔シート） | arammayhem（データ日 11/29） | 遠隔シート 3-1（11/23） | 攻略シート 6章（11/18） | デッキと値段 | 第34波の点 | ほかのプレイヤー（あなたの試合） |
|---|---|---|---|---|---|---|---|
| ソナ（`sona`） | 遠隔・スキル型 | #40 A・53.60%・ピック率 4.60%（Rank Δ 変化なし（表示なし）） | 「交換（好みに合わない）」の行に「ソナ（#39 A）」（理由の列: 攻略シート 6章（操作が難しい・アサシン・回復役・支援役）） | 「61（B・52.56%）／ソナ／—／交換（回復役（マルチタスク））／…／ムーンストーンの再生 → 囁きのサークレット → アーデント センサー」 | 所持（値段 225 BE / 260 RP） | TF・アーリ型の6つ（B）: **3/6**（満たさない: M1 射程（Q 825）、M3 遠くから当てるスキル（900 以上のダメージの技なし）、M5 同じ型のビルド（1/5））／ケイトリン・アッシュの6つ（A）: 2/6（満たさない: T1・T3・T5・T6） | **人数と平均**: 11人。ダメージ比率の平均 **13.4%**、被ダメ＋軽減の比率の平均 15.5%（第34波と同じ定義）。 |

- **ソナ**: 今は **A #40**。3-1 では「**交換（好みに合わない）**」（攻略シート 6章では「交換（回復役（マルチタスク））」）。**決まりは変えない**。

### 取得できなかった項目（第35波・ソナ）
- arammayhem: 試合数・地域・ランク帯（どのページにも書かれていない）。コアと完成品の表のパッチ（ページに書かれていない。第26〜31波では 26.22 の値のままとみていた）。靴とスタートの表のパッチ。
- オーグメントの効果のうち、上の表で「見つからず」の行。説明文が途中で切れているもの（「the required number of」など）は、サイトの表示のまま。
- wiki で読めなかった値は、上の wiki の節の「取得できなかった項目」にあります。

## 取得の不具合と直し方（第35波）
- arammayhem のオーグメントのページの URL は、名前のケバブ（例: jeweled-bracelet）とは限りませんでした（スタックサウルス・レックスは `stackosaurusrex`。ビルドのページのリンクで確かめて取り直した）。
- オーグメントのページの名前の前に「NEW」が付くもの（スライムタイム）で、名前とレア度が1つずれていました。`aug_w35.py` で「NEW」を外すように直しました（第30波の扱いと同じ）。
- `user_w35.py` の作りかけで、ほかのプレイヤーの勝敗の列名が重なる不具合と、デス/10分の列が participants に無い不具合を直しました（出力には影響なし。直した後に回した）。
- wiki の読み取りの一部（ジリアンなど）に、「ARAM の違いは、メイヘムでもそのまま効く」という書き方があります。これは、wiki の「メイヘムは ARAM の調整を引き継ぐ」という記述からの読みです。メイヘムの表は 25.17 の時点で ARAM の表から分かれたとされるため、シートでは「メイヘムにもかかるかは確かではない」と書きました（上の wiki の節は、エージェントの読み取りのまま）。
- 12/2 15:4x に、利用の上限で、wiki の読み取りのエージェント5つ（スウェイン・ドレイヴン・ビクター・グレイブス・ヴェイン）と書き手2つが途中で止まりました。15:50 のリセットの後、止まったところから続けさせました。スウェイン・ドレイヴン・ビクターの読み取りは、止まる前にファイルを書き終えていて（5つの節がそろっていた）、そのまま使いました（最後の自己確認は済んでいない）。
