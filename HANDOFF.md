# HANDOFF

更新：2026-12-07 JST

## 対象
- Repository：`dr-kuronekoGC/rpgmaker-daily-report`
- 対象：RPG Maker Daily Report BOTのみ
- main確認SHA：`14d5de6d7e1038efa0a4e0c5b83869861308dfa4`
- PRE台帳：572件、568 resolved／4 open。次のPRE番号573。
- PR #179：`Audit full reviewed PRE corpus without changing collection behavior`。Draft／未マージ。元の570件監査Run #378（ID `47504952024`）はsuccess。572件で再評価するため更新中。

## 現在のopen PRE
- PRE-00565：Project1「MZ脚本调用大全（MV可用）」。ログイン必須で本文未確認。
- PRE-00568：RPG Maker Union「[Спрайты] Динь-Динь [MV/MZ]」。会員登録必須で本文未確認。
- PRE-00571：Project1「镜子插件TSR_Mirror汉化 New」。ページ到達は確認済みだが、本文・配布物は未確認。
- PRE-00572：Project1「新人帖 有无对话中存档的MZ插件？」。ページ到達は確認済みだが、本文・配布物は未確認。
アクセス制限を回避せず、未確認を理由に採否を推測しない。

## PR #179の監査上の論点
- 監査はshadow auditのみ。runtime classifier、collector、Slack、PRE判定、Archive、seen/pending、Notionは変更しない。
- 旧570件結果：resource_candidate 197／not_resource 165／uncertain 208。不一致116件は人手メモ由来の弱い参照ラベルとの相違であり、精度指標ではない。
- PRE-00014：review noteはゲーム紹介とする一方、Archive説明文はasset pack公開を示す。reference conflictとしてunscoredにする。
- PRE-00237：URLがフォーラムのlast-comment redirect。PRE-00429：URLがユーザープロフィール。いずれも実際のコンテンツページではないため、weak referenceのpositive/negative採点から外す。
- PRE-00526：Archiveに同一PRE IDの重複行。検出・報告のみでデータ変更しない。
- 公開ページ確認済みの例：PRE-00424はCharSet配布、PRE-00242はMZプラグインコード。これらは現行classifierのuncertain例として独立テスト化候補。

## 次の作業
1. PR #179の最新headでClassification Auditがsuccessすることを確認する。
2. CI artifactの572件全行・Archive join・分類分布・weak reference matrix・不一致例を確認する。
3. 実測結果で`docs/classification-benchmark-2026-12-07.md`を更新する。
4. classifier runtimeの変更は監査結果と独立検証セットを作った後、別PRで提案する。

## 最重要ルール
- mainとPRブランチを混同しない。PRのbase／head／差分／CIを確認する。
- merge、close、ブランチ削除、手動Workflow／Notion Sync、Slack送信、データ変更・削除・リセットは明示許可なしに行わない。
- 定期実行の読み取り確認は可。HTTP 403／429／timeout／本文未取得を不存在と断定しない。
- Notionの「済」は同期状態であり、採否判断とは別。
- 小さく一件ずつ進め、確認済み／未確認／推測を分ける。
