# PROJECT_STATUS

最終更新：2026-12-12 JST

## プロジェクト概要
RPG Maker関連のプラグイン・素材・開発情報を収集し、Slackへ通知するBOT。PRE確認台帳の正本はGitHub、Notionは確認状況の同期・閲覧用。採用・公開判断は自動化しない。

## 現在の状態
- **main確認SHA**：`28c9ea144a1a26ee583e4c685eac90b45fe99a1e`
- **PRE正本**：`data/review/classification_review.json`
- **登録済み**：573件（resolved 570件／open 3件）。
- **次のPRE番号**：**574**。
- **open PRE**：
  - **00565** Project1「MZ脚本调用大全（MV可用）」：ログイン制限で本文未確認。保留。
  - **00568** RPG Maker Union「[Спрайты] Динь-Динь [MV/MZ]」：会員登録制限で本文未確認。保留。
  - **00573** RPG Maker Union「CC4 музыка из интернета」：本文未確認。音楽素材かどうかも未確定。
- **PRE-00571**：TSR_Mirror中国語翻訳版の配布投稿。ユーザー判断でpluginとして採用。投稿内の条件は個人・商用利用可、クレジット必須、改変・再配布禁止。添付ファイルの検証と翻訳版の再配布適合性は未確認。
- **PRE-00572**：会話中セーブ機能についての質問投稿。既存NovelGameUIの紹介で解決しており、新規素材ではないためnot_applicable。
- **PRE-00569**：Sang Hendrix「RPG Maker Action Combat」v2.0.1。plugin／battleとして採用済み。
- **PRE-00570**：Advanced Farm System (AFS)。MZ用pluginとして採用済み。開発中・未リリース。価格・ライセンス等は未確認。

## Actionsの確認
3つの主要WorkflowはいずれもGitHub上でactive。
| Workflow | 直近確認できたRun | 結果 |
|---|---:|---|
| Notion PRE Review Sync | #48899011026（12/12 08:34 JST） | success |
| RPG Maker Daily Report | #48768213956（12/11 19:55 JST） | success |
| Auto-screen Open Review Items | #48734249679（12/11 16:11 JST） | success |

12/12 11:13 JST時点で、設定上の次回枠に対応するRunが最新履歴に見当たらない：Daily Reportは12/12 06:15 JST、Notion Syncは12/12 10:17 JST、Auto-screenは12/11 23:25 JST。各Workflow自体はactiveで、直近のRunはsuccessだが、予定どおりの頻度で実行されているとは確認できない。GitHubは高負荷時にscheduleを遅延・取りこぼす場合があるため、次のRun履歴を監視する。手動実行は行わない。Notion個別レコードの反映も別途読み取り確認する。

## Open PR
| PR | 内容 | 状態 |
|---|---|---|
| #179 | レビュー済みPREコーパス監査 | Draft / Open |
| #180 | Project1本文抽出改善 | Draft / Open |
| #181 | フォーラムカテゴリと素材種別の分離 | Draft / Open |

いずれもmainへ未マージ。PRブランチの変更をmainの現状として扱わない。

## 重要な参照先
- `data/review/classification_review.json`：PRE番号・open/resolved状態の正本
- `data/review/review_decisions.json`：人手による判定記録
- `data/review/auto_screen_audit.json`：自動スクリーニング監査
- `HANDOFF.md`：次チャット用の現状と引き継ぎ
- `NEXT_STEPS.md`：未完了作業
- `DECISIONS.md`：継続適用する運用ルール

## 更新ルール
- このファイルは現状スナップショットとし、完了履歴を追記し続けない。
- PRE件数・次番号・open一覧は必ず正本台帳から確認する。
- mainとPRブランチを分け、Actions・Notion実データを確認して記録する。
- 手動Workflow、Slack送信、Notion手動Sync、merge、データ変更・削除は明示許可なしに行わない。
