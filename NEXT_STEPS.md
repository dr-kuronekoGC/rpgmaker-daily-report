# NEXT_STEPS

最終更新：2026-12-12 JST

## 優先作業
1. **PRE-00571／00572（Project1）**：公開状態で本文を確認できるか調査する。ログイン壁・本文未取得の場合は未確認のまま保留。
2. **PRE-00573（RPG Maker Union）**：音楽素材候補。公開本文・配布物・利用条件を確認できる範囲で調査する。タイトルだけで素材の内容やライセンスを確定しない。
3. **PRE-00565／00568**：既知のログイン／会員登録制限を維持して保留。公開情報が得られた場合のみ再評価し、制限を回避しない。
4. **Notion同期確認**：次回通常Notion PRE Review Sync後、未反映PREがあれば読み取り確認する。手動Syncは行わない。
5. **次回採番**：`data/review/classification_review.json` の `next_pre_number=574` を正とする。

## 現在の台帳状態
- 登録済み573件（resolved 568／open 5）。
- open：PRE-00565、00568、00571、00572、00573。
- PRE-00569（Action Combat v2.0.1）とPRE-00570（Advanced Farm System）はユーザー判断で採用済み。
- PRE-00570は開発中・未リリース。価格・ライセンス等は未確認。

## 直近の運用確認
- Notion PRE Review Sync #48899011026：success
- RPG Maker Daily Report #48768213956：success
- Auto-screen Open Review Items #48734249679：success
- Open PR #179／#180／#181：Draft / Open、main未マージ。

## 完了済み・再実施不要
- PRE-00569／00570のユーザー判定と台帳登録。
- PRE-00565／00568のアクセス制限を踏まえた保留判断。
- 直近Workflowの実行結果確認。

## 作業上の制約
- mainとPRブランチを混同しない。PRのbase／head／差分／CIを確認する。
- merge、PR close、ブランチ削除、デプロイ、PREデータ削除・リセット・一括変更は明示許可が必要。
- Daily Report／Slack通知／Notion Syncの手動実行は明示許可が必要。定期実行の読み取り確認は可。
- HTTP 403／429／timeout／本文未取得を「素材なし」「サイト閉鎖」と断定しない。アクセス制限を回避しない。
- Notionの「済」は確認キューの同期状態であり、採否判断そのものとは区別する。
- 管理MDは現状に置き換えて簡潔に保ち、完了履歴を追記し続けない。
