# PROJECT_STATUS

最終更新：2026-12-12 JST

## プロジェクト概要
RPG Maker関連のプラグイン・素材・開発情報を収集し、Slackへ通知するBOT。PRE確認台帳の正本はGitHub、Notionは確認状況の同期・閲覧用。採用・公開判断は自動化しない。

## 現在の状態
- **main確認時点**：2026-12-12。基準コミット `29d94511606919ad0429107e5f8f8628b8c4a98b`（今回の文書修正ブランチ作成元）。
- **PRE正本**：`data/review/classification_review.json`
- **登録済み**：573件（resolved 568件／open 5件）。
- **次のPRE番号**：**574**（次回採番対象）。
- **open PRE**：
  - **00565** Project1「MZ脚本调用大全（MV可用）」：ログイン制限で本文未確認。保留。
  - **00568** RPG Maker Union「[Спрайты] Динь-Динь [MV/MZ]」：会員登録制限で本文未確認。保留。
  - **00571** Project1「镜子插件TSR_Mirror汉化 New」：本文未確認。
  - **00572** Project1「新人帖 有无对话中存档的MZ插件？ New」：本文未確認。
  - **00573** RPG Maker Union「CC4 музыка из интернета」：本文未確認。音楽素材候補。
- **PRE-00569**：Sang Hendrix「RPG Maker Action Combat」Version 2.0.1更新。ユーザー判断でplugin／battleとして採用済み。
- **PRE-00570**：Advanced Farm System (AFS)。ユーザー判断でMZ用pluginとして採用済み。開発中・未リリース。価格・ライセンス等は未確認。

## 直近のActions（main）
| Workflow | Run | 結果 |
|---|---:|---|
| Notion PRE Review Sync | #48899011026 | success |
| RPG Maker Daily Report | #48768213956 | success |
| Auto-screen Open Review Items | #48734249679 | success |

上記はWorkflow実行結果。Notion上でPRE-00571～00573まで個別に反映されたかは、この一覧だけでは断定しない。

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
