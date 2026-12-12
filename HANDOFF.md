# HANDOFF

更新：2026-12-12 JST

## 対象
- Repository：`dr-kuronekoGC/rpgmaker-daily-report`
- 正本ブランチ：`main`
- 今回の管理文書修正ブランチ：`docs/reconcile-pre-ledger-20261212`
- main確認時点の基準SHA：`29d94511606919ad0429107e5f8f8628b8c4a98b`

## 現在地
PRE台帳の正本は `data/review/classification_review.json`。
- 登録済み：573件
- resolved：568件
- open：5件
- `next_pre_number`：574

### open PRE
| PRE | 概要 | 現在の扱い |
|---|---|---|
| 00565 | Project1「MZ脚本调用大全（MV可用）」 | ログイン制限で本文未確認。保留 |
| 00568 | RPG Maker Union「[Спрайты] Динь-Динь [MV/MZ]」 | 会員登録制限で本文未確認。保留 |
| 00571 | Project1「镜子插件TSR_Mirror汉化 New」 | 本文未確認 |
| 00572 | Project1「新人帖 有无对话中存档的MZ插件？ New」 | 本文未確認 |
| 00573 | RPG Maker Union「CC4 музыка из интернета」 | 本文未確認。音楽素材候補 |

00569（Sang Hendrix Action Combat v2.0.1）と00570（Advanced Farm System）はユーザー判断でpluginとして採用済み。00570は開発中・未リリース。未確認の価格・ライセンス条件等は確定扱いしない。

## 直近の運用状態
- Notion PRE Review Sync #48899011026：success
- RPG Maker Daily Report #48768213956：success
- Auto-screen Open Review Items #48734249679：success
- Open PR：#179、#180、#181（すべてDraft / Open、main未マージ）

Workflowのsuccessだけで、各PREのNotion反映や本文確認完了を推定しない。

## 次に行うこと
1. PRE-00571～00573の公開本文を確認できる範囲で調査し、確認できない場合は未確認のまま保留する。
2. PRE-00565／00568もアクセス制限を回避せず、公開情報が得られた場合のみ再評価する。
3. 次回通常Notion同期で未反映PREの同期状況を読み取り確認する。手動Syncは行わない。
4. 次の採番は台帳の `next_pre_number=574` に従う。

## 最重要ルール
- mainとPRブランチを混同しない。PRのbase／head／差分／CIを確認する。
- merge、close、ブランチ削除、手動Workflow／Notion Sync、Slack送信、PREデータ変更・削除・リセットは明示許可が必要。
- HTTP 403／429／timeout／本文未取得を不存在と断定しない。アクセス制限を回避しない。
- Notionの「済」は同期状態であり、採否判断とは別。
- 小さく一件ずつ進め、確認済み／未確認／推測を分ける。
- 管理MDは現状を置き換えて簡潔に保ち、古い履歴や重複した申し送りを積み上げない。

## 次チャット用コピー

RPG Maker情報収集BOTプロジェクトの続きをお願いします。Repositoryは `dr-kuronekoGC/rpgmaker-daily-report`。最初に最新main、Actions、Open PR、`data/review/classification_review.json`、管理MDを再確認してください。2026-12-12確認時点のPRE台帳は573件（resolved 568／open 5）、次の採番は574です。openはPRE-00565、00568、00571、00572、00573。00565はログイン制限、00568は会員登録制限で本文未確認。00571～00573も本文未確認のため、公開情報で確認できる範囲だけ調べ、アクセス制限を回避しないでください。00569と00570はユーザー判断で採用済み。Notion Sync #48899011026、Daily Report #48768213956、Auto-screen #48734249679はsuccessですが、PREごとのNotion反映は別途読み取り確認してください。Open PR #179／#180／#181はDraft / Openで未マージです。merge、手動Workflow、手動Notion Sync、Slack送信、台帳変更などは明示許可なしに行わないでください。
