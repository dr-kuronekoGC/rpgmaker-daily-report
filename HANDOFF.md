# HANDOFF

更新：2026-12-07 JST

## 対象
- Repository：`dr-kuronekoGC/rpgmaker-daily-report`
- 対象：RPG Maker Daily Report BOTのみ
- main確認SHA：`14d5de6d7e1038efa0a4e0c5b83869861308dfa4`
- PRE台帳：572件、568 resolved／4 open。次のPRE番号573。
- PR #179：`Audit full reviewed PRE corpus without changing collection behavior`。Draft／未マージ。head `eabf86d6c15930a1c1744e4656be28cd8f37219c`、mainとの差分ahead 11／behind 0。

## 現在のopen PRE
- PRE-00565：Project1「MZ脚本调用大全（MV可用）」。ログイン必須で本文未確認。
- PRE-00568：RPG Maker Union「[Спрайты] Динь-Динь [MV/MZ]」。会員登録必須で本文未確認。
- PRE-00571：Project1「镜子插件TSR_Mirror汉化 New」。ページ到達は確認済みだが、本文・配布物は未確認。
- PRE-00572：Project1「新人帖 有无对话中存档的MZ插件？」。ページ到達は確認済みだが、本文・配布物は未確認。
アクセス制限を回避せず、未確認を理由に採否を推測しない。

## PR #179の監査結果
- Classification Audit #382（Run ID `47774308284`）：success。572件、Archive照合572/572、classifier execution errors 0。
- classifier出力：resource_candidate 197／not_resource 165／uncertain 210。
- weak reference群：positive 134／negative 96／unscored/manual 342。不一致113件（positive→uncertain 66、negative→candidate 47）。gold-standardではなく、precision／recall／accuracyではない。
- Archiveのsource field：title・URL・category各572件、description 27、source_tags 25、tags 27、body text 0。
- PRE-00014：レビュー注記とArchive説明が矛盾するためreference conflictとしてunscored。
- 66件：Rpg2S ITのlast-comment view URL。67件：RPG Maker RUのuser profile URL。いずれもweak referenceから除外したが、元PREレコードは変更していない。
- PRE-00526：Archiveの重複行を1件検出。修正・統合はしていない。
- 公開ページで確認済みのpositive例：PRE-00424（CharSet配布）、PRE-00242（MZプラグインコード）。現行classifierはuncertain。独立テストセット候補。

## 次の作業
1. 独立検証セットを作り、positive／negativeの原文根拠を記録する。
2. 47件のnegative-reference candidateと66件のpositive-reference uncertainを、取得できる原文から代表サンプル確認する。
3. runtime classifier変更は検証後に別PRで提案する。PR #179は監査専用で、Draftのまま。mergeしない。

## 最重要ルール
- mainとPRブランチを混同しない。PRのbase／head／差分／CIを確認する。
- merge、close、ブランチ削除、手動Workflow／Notion Sync、Slack送信、データ変更・削除・リセットは明示許可なしに行わない。
- 定期実行の読み取り確認は可。HTTP 403／429／timeout／本文未取得を不存在と断定しない。
- Notionの「済」は同期状態であり、採否判断とは別。
- 小さく一件ずつ進め、確認済み／未確認／推測を分ける。
