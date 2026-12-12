# NEXT_STEPS

最終更新：2026-12-12 JST

## 優先作業
1. **PRE-00573（RPG Maker Union）**：本文未確認。音楽素材候補だが、公開本文・配布物・利用条件を確認できる範囲で調査する。タイトルだけで素材内容やライセンスを確定しない。
2. **PRE-00565／00568**：既知のログイン／会員登録制限を維持して保留。公開情報が得られた場合のみ再評価し、制限を回避しない。
3. **定期Actionsの確認**：3つの主要Workflowはactiveで直近Runはsuccess。ただし12/12 11:13 JST時点で、Daily Report 06:15、Notion Sync 10:17、Auto-screen前日23:25の各予定枠に対応するRunが最新履歴に見当たらない。GitHub側の遅延・取りこぼしの可能性があるため、次のRun履歴を監視する。手動実行はしない。
4. **Notion同期確認**：次回通常Notion PRE Review Sync後、PRE-00571／00572の同期状態を読み取り確認する。手動Syncは行わない。
5. **次回採番**：`data/review/classification_review.json` の `next_pre_number=574` を正とする。

## 現在の台帳状態
- 登録済み573件（resolved 570／open 3）。
- open：PRE-00565、00568、00573。
- PRE-00571：TSR_Mirror中国語翻訳版の配布投稿をpluginとして採用。投稿内の利用条件は個人・商用利用可、クレジット必須、改変・再配布禁止。添付ファイルの検証と翻訳版の再配布適合性は未確認。
- PRE-00572：既存NovelGameUIの紹介で解決した質問投稿。新規素材ではないためnot_applicable。
- PRE-00569（Action Combat v2.0.1）とPRE-00570（Advanced Farm System）はユーザー判断で採用済み。00570は開発中・未リリースで、価格・ライセンス等は未確認。

## 直近の運用確認
- Daily Report #48768213956：success（12/11 19:55 JST）。
- Notion PRE Review Sync #48899011026：success（12/12 08:34 JST）。
- Auto-screen #48734249679：success（12/11 16:11 JST）。ただし12/11 23:25 JST相当のRunは確認できていない。
- Daily Report／Notion Sync／Auto-screenのWorkflow定義はいずれもactive。
- Open PR #179／#180／#181：Draft / Open、main未マージ。

## 完了済み・再実施不要
- PRE-00569／00570のユーザー判定と台帳登録。
- PRE-00571／00572のユーザー判定と台帳更新。
- PRE-00565／00568のアクセス制限を踏まえた保留判断。

## 作業上の制約
- mainとPRブランチを混同しない。PRのbase／head／差分／CIを確認する。
- merge、PR close、ブランチ削除、デプロイ、PREデータ削除・リセット・一括変更は明示許可が必要。
- Daily Report／Slack通知／Notion Syncの手動実行は明示許可が必要。定期実行の読み取り確認は可。
- HTTP 403／429／timeout／本文未取得を「素材なし」「サイト閉鎖」と断定しない。アクセス制限を回避しない。
- Notionの「済」は確認キューの同期状態であり、採否判断そのものとは区別する。
- 管理MDは現状に置き換えて簡潔に保ち、完了履歴を追記し続けない。
