# PROJECT_STATUS

最終更新：2026-12-05 JST

## プロジェクト概要
RPG Maker関連のプラグイン・素材・開発情報を収集し、Slackへ通知するBOT。PRE確認台帳の正本はGitHub、Notionは確認状況の同期・閲覧用。採用・公開判断は自動化しない。

## 現在の状態
- **main**：`311e709d592be02397e7d64ce2f48cee568b3b13`（PR #177 merge後、Daily Report #285の更新を含む）
- **Open PR**：#178「Refresh handoff and record PRE-00568 member-only access」。baseはmain `311e709d592be02397e7d64ce2f48cee568b3b13`。未マージ。最新head `e927a01d42902ce3d685086c8ab5fec46729d835` のClassification Audit #366／Engine Backfill Audit #64は両方success。マージしない。
- **次のPRE番号**：571
- **PRE-00570**：RPG Maker Guild「Advanced Farm System (AFS)」。ユーザー判断でMZ用プラグインとして採用・登録。農業／生活シミュレーション向け80以上の連携プラグインとビジュアルエディターを含む統合フレームワーク。**開発中・未リリース**。無料デモは計画段階。商用フレームワーク予定だが、価格・ライセンス・商用利用・クレジット条件は未確認。
- **PRE-00568**：RPG Maker Union「[Спрайты] Динь-Динь [MV/MZ]」。ユーザー確認で本文閲覧に会員登録が必要。HTTP 200はページ到達性のみで本文確認を意味しない。採否・分類未確定、openを維持。
- **PRE-00565**：Project1「MZ脚本调用大全（MV可用）」。ログイン必須で本文未確認。採否・分類未確定、openを維持。
- **PRE-00569**：Sang Hendrix「RPG Maker Action Combat」Version 2.0.1更新。MZ／plugin／battle。ユーザー判断で採用・登録済み。39.99 USD以上。ライセンス等は未確認。
- **PRE-00564／00566／00567**：ユーザー判断の反映済み。Notion「済」を確認済み。

## 直近の定期実行
| Workflow | Run | 結果 |
|---|---:|---|
| Daily Report | #285 | success。Slack投稿HTTP 200、pending保存成功 |
| Notion PRE Review Sync | #228 | success。PRE-00569ページ作成・「済」反映をログで確認 |
| Auto-screen Open Review Items | #81 | success。PRE-00568はbody_unverified |

PRE-00570のNotion反映は次回の通常同期で確認する。手動Syncは行わない。Notionの「済」は同期状態であり、採用判断とは別。

## Source Check・取得状況
- Daily Report #285のSource Check：7対象中6確認、ページ変化2、取得失敗1。
- **Atelier RGSS / Moghunter**：ページ変化あり。本文・差分未確認。
- **Hakuen Studio**：ページ変化あり。公開情報ではPlugin Manager Editor 1.2.0、Faces Reaction 2.1.0等の更新を確認。ただしSource Checkの署名変化の原因と個別更新の因果関係は未確定。既存Archiveとの重複照合が必要。
- **Sang Hendrix**：HTTP 429。不存在・閉鎖とは判断しない。
- **Oniromancie**：Source Health PARTIAL。41件中40件成功、1件が30秒read timeout。単発のため次回定期実行を観察し、現時点でコード変更しない。
- その他の監視対象は定期Runのログを参照。手動確認用サイトの設定は維持。

## 重要な参照先
- `NEXT_STEPS.md`：現在の作業順
- `DECISIONS.md`：継続適用する運用ルール
- `HANDOFF.md`：次チャット用の申し送り
- `docs/OPERATIONS.md`：Actions・Source Healthの運用
- `docs/archive/management-md-2026-12-04/`：整理前の管理MD原本

## 更新ルール
- ここには現状のみを書く。完了履歴を積み上げない。
- mainとPRブランチを分け、Actions・Notion実データを確認して記録する。
- 手動Workflow、Slack送信、Notion手動Sync、merge、データ変更・削除は明示許可なしに行わない。
