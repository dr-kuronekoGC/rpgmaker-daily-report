# NEXT_STEPS

最終更新：2026-12-05 JST

## 現在の精度監査（PR #179・Draft）

- PR #179「Audit full reviewed PRE corpus without changing collection behavior」：Draft／未マージ。branch `audit/review-corpus-benchmark-20261205`。
- Classification Audit #374（Run ID `47504583817`）：success。正規化テスト、open review queue監査、570件の分類再評価、既存classification auditまで全step成功。
- 570件すべてArchiveに結合。Classifier出力は resource_candidate 197／not_resource 165／uncertain 208。人手メモ由来の弱い参照ラベルとの不一致116件。これは正解ラベルではないため、適合率・再現率とは呼ばない。
- PRE-00014は人手メモとArchiveの説明文が食い違う。PRE-00002／00043等はタイトル語だけでplugin候補になった可能性があり、本文確認が必要。
- PRE-00526が2026-10 Archiveに同一internal_idで2行あることを検出。Archiveは変更せず、データ整合性の別課題として保留。
- 変更は監査専用。PR #179はマージしない。ユーザーの確認後に次段階を決める。

## 次に行うこと
1. **PR #178は完了。** 2026-12-05にSquash merge済み（merge commit `3c57caed3e5081ec16961d77c70a60153c40dda1`）。merge直前のhead `3100e1445c8166dee87894986433e8b3d230f163` に対するClassification Audit #369／Engine Backfill Audit #67は両方success。
2. **Hakuen Studioの更新確認は完了。** Plugin Manager Editor 1.2.0、Faces Reaction 2.1.0と互換性注記はいずれも既存製品の更新情報。新規製品ではないためPRE登録しない。Archive indexにはクリエイターページのみあり、個別製品URLは未登録。Source Check署名変化との因果関係は未確定。
3. **Atelier RGSS / Moghunterは未確認を維持する。** ページ変化の本文・差分が取得できる公開情報を待つ。
4. **PRE-00565とPRE-00568は保留を維持する。** 00565はログイン必須、00568は会員登録必須で本文未確認。アクセス制限を回避せず、公開根拠が得られる場合のみ再評価する。
5. **PRE-00570のNotion反映を次回通常同期で確認する。** GitHub台帳・Archive・review_decisionsへの登録は完了。手動Syncは行わない。
6. **次回の通常scheduled runで障害を観察する。** Sang HendrixのHTTP 429、Oniromancieの単発timeoutが再発するか確認。単発障害だけでコード変更しない。

## 完了済み・再実施不要
- PRE-00570：Advanced Farm System (AFS)をMZ用pluginとして採用。開発中・未リリース、無料デモは計画段階、商用化予定。価格・ライセンス等は未確認。PRE-00570としてGitHub台帳・Archive・判定履歴に登録済み。
- PRE-00569：Sang Hendrix Action Combat v2.0.1をplugin／battleとして登録。価格39.99 USD以上。ライセンス等は未確認。PR #177でSquash merge済み。
- PRE-00568：会員登録必須というユーザー確認をreview_noteと申し送りに記録。未確認のままopenを維持。
- Notion PRE Review Sync #228：PRE-00569を作成し「済」に更新したことをログで確認。
- Daily Report #285：Slack投稿HTTP 200、pending保存成功。
- PRE-00564／00566／00567：ユーザー判定反映済み。再判定しない。
- PR #175：管理MD整理・旧版アーカイブ・HANDOFF追加をmerge済み。
- PR #173／#174：各変更をmerge済み。PR #150／#151は未マージでクローズ済み。

## 作業上の制約
- mainとPRブランチを混同しない。PRのbase／head／差分／CIを確認する。
- merge、PR close、ブランチ削除、デプロイ、データ削除・リセット・一括変更は明示許可が必要。
- Daily Report／Slack通知／Notion Syncの手動実行は明示許可が必要。定期実行の読み取り確認は可。
- HTTP 403／429／timeout／本文未取得を「素材なし」「サイト閉鎖」と断定しない。アクセス制限を回避しない。
- Notionの「済」は確認キューの同期状態であり、採否判断そのものとは区別する。
- 小さく一件ずつ進め、根拠・未確認事項・結果を分ける。
