# PROJECT_STATUS

最終更新：2026-12-07 JST

## プロジェクト概要
RPG Maker関連のプラグイン・素材・開発情報を収集し、Slackへ通知するBOT。PRE確認台帳の正本はGitHub、Notionは確認状況の同期・閲覧用。採用・公開判断は自動化しない。

## 現在の状態
- **main**：最新確認SHA `14d5de6d7e1038efa0a4e0c5b83869861308dfa4`。2026-12-07の定期データ更新を含む。
- **PRE台帳**：572件、568 resolved／4 open。次のPRE番号は573。
- **open PRE**：00565（ログイン必須・本文未確認）、00568（会員登録必須・本文未確認）、00571（Project1「镜子插件TSR_Mirror汉化 New」）、00572（Project1「新人帖 有无对话中存档的MZ插件？」）。00571／00572はページ到達確認のみで、本文の内容・配布物は未確認。採否は推測しない。
- **PR #179**：全件レビュー済みPREを使う読み取り専用分類監査。Draft／未マージ。元の570件監査（Classification Audit #378）はsuccess。現在572件に更新し、弱い参照ラベルの誤り・矛盾を監査対象から分離する作業中。
- **PR #179の安全範囲**：runtime classifier、collector、Slack、PRE決定、Archive、seen/pending、Notionは変更しない。監査用normalizer・レポート・テスト・文書のみ。

## 既知の監査上の注意
- 旧570件の出力：resource_candidate 197／not_resource 165／uncertain 208。不一致116件は弱い参照ラベルとの比較であり、実際の誤分類数や精度指標ではない。
- PRE-00014：人手メモの「ゲーム紹介」とArchive説明文の「asset pack公開」が矛盾。negative referenceとして採点しない。
- PRE-00237：保存URLがフォーラムのlast-comment redirect。
- PRE-00429：保存URLがユーザープロフィール。
- PRE-00526：Archive内に同一PRE IDの重複行を検出。データ自体は変更しない。
- PRE-00424（CharSet配布）とPRE-00242（MZプラグインコード）は公開ページを確認した実例。現行classifierがuncertainでも、これらをruntime変更の根拠にする前に独立テストケース化する。

## 重要な参照先
- `NEXT_STEPS.md`：現在の作業順
- `DECISIONS.md`：継続適用する運用ルール
- `HANDOFF.md`：次チャット用の申し送り
- `docs/classification-benchmark-2026-12-07.md`：最新の全件監査結果（CI完了後に更新）

## 更新ルール
- ここには現状のみを書く。完了履歴を積み上げない。
- mainとPRブランチを分け、Actions・Notion実データを確認して記録する。
- 手動Workflow、Slack送信、Notion手動Sync、merge、データ変更・削除は明示許可なしに行わない。
