# PROJECT_STATUS

最終更新：2026-12-07 JST

## プロジェクト概要
RPG Maker関連のプラグイン・素材・開発情報を収集し、Slackへ通知するBOT。PRE確認台帳の正本はGitHub、Notionは確認状況の同期・閲覧用。採用・公開判断は自動化しない。

## 現在の状態
- **main**：最新確認SHA `14d5de6d7e1038efa0a4e0c5b83869861308dfa4`。2026-12-07の定期データ更新を含む。
- **PRE台帳**：572件、568 resolved／4 open。次のPRE番号は573。
- **open PRE**：00565（ログイン必須・本文未確認）、00568（会員登録必須・本文未確認）、00571（Project1「镜子插件TSR_Mirror汉化 New」）、00572（Project1「新人帖 有无对话中存档的MZ插件？」）。00571／00572はページ到達確認のみで、本文の内容・配布物は未確認。採否は推測しない。
- **PR #179**：Draft／未マージ。最新head `eabf86d6c15930a1c1744e4656be28cd8f37219c`。mainとの差分はahead 11／behind 0。
- **Classification Audit #382**：Run ID `47774308284`、success。572件すべてArchiveに照合、分類実行エラー0。resource_candidate 197／not_resource 165／uncertain 210。弱い参照ラベルとの不一致113件。
- **PR #179の安全範囲**：runtime classifier、collector、Slack、PRE決定、Archive、seen/pending、Notionは変更していない。監査用normalizer・レポート・テスト・文書のみ。

## 監査で確認したデータ品質
- PRE-00014：人手メモの「ゲーム紹介」とArchive説明文の「asset pack公開」が矛盾。reference conflictとしてunscored。
- 66件：Rpg2S ITの保存URLがlast-comment view。タイトルがコメント日付になっているものがあり、weak referenceから除外。
- 67件：RPG Maker RUの保存URLがユーザープロフィール。個別投稿の根拠ではないためweak referenceから除外。
- PRE-00526：Archive内に同一PRE ID・同一internal_idの重複行を検出。監査で報告するのみで、データは変更しない。
- Archive本文の保存は0件。descriptionは27件、source_tags 25件、tags 27件のみ。本文未保存は否定根拠ではない。
- PRE-00424（CharSet配布）とPRE-00242（MZプラグインコード）は公開ページで実物を確認したが、classifierはuncertain。独立した回帰テスト候補。

## 重要な参照先
- `NEXT_STEPS.md`：現在の作業順
- `DECISIONS.md`：継続適用する運用ルール
- `HANDOFF.md`：次チャット用の申し送り
- `docs/classification-benchmark-2026-12-07.md`：572件の監査結果

## 更新ルール
- ここには現状のみを書く。完了履歴を積み上げない。
- mainとPRブランチを分け、Actions・Notion実データを確認して記録する。
- 手動Workflow、Slack送信、Notion手動Sync、merge、データ変更・削除は明示許可なしに行わない。
