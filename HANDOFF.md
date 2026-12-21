# HANDOFF

更新：2026-12-21 JST

## 対象
- Repository：`dr-kuronekoGC/rpgmaker-daily-report`
- 正本ブランチ：`main`
- 確認時点のmain SHA：`790fb3f1bcd7db18ebfb321f1483abe1e71c1eea`
- PR #185：RPG Maker Web Forum閉鎖に伴うGuild移行。マージ済み。

## 現在の台帳
正本：`data/review/classification_review.json`
- 登録済み：593件
- resolved：571件
- open：22件
- `next_pre_number`：594
- open：PRE-00565、00568、00574～00593
- PRE-00571～00573はresolved。次回も台帳を再取得し、件数・状態を確認する。

## 直近の実行確認
- RPG Maker Daily Report Run #318：success
  - [Run #50745487863](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/actions/runs/50745487863)
  - RPG MAKER GUILD：OK、新着0、seen 413件維持。接続・カテゴリ取得は正常。
  - `community_tkool_forum`：ERROR。forum.tkool.jp接続タイムアウト。
  - `official_source_check`：PARTIAL。6件中1件失敗。失敗先は未特定。
  - Slack通知：HTTP 200。
- Notion PRE Review Sync #50737437014：success。個別PREの反映状況は別途確認が必要。

## 次に行うこと
1. **ツクールフォーラム（forum.tkool.jp）の停止対応を検討。**
   - 旧RPG Maker Web Forum（SITE-00006）とは別サイト。
   - コミュニティアーカイブではforum.tkool.jpの閉鎖が記録され、Run #318でも接続timeout。
   - 現在のmainではSITE-00004がactive、collection/source_check/discovery=trueで、`community_tkool_forum`も`sources/registry.py`に登録されたまま。
   - SITE-00004をclosed、3フラグをfalseにし、registryから除外する案が妥当。ただし**ユーザー承認待ち。未変更・未PR**。
   - collectorコード、seenデータ、過去データは削除しない。
2. `official_source_check` の失敗1件を、次回ログでサイト名まで特定する。
3. PRE-00565／00568の本文確認はアクセス制限を回避せず、公開情報が得られた場合のみ再評価。
4. PRE-00574～00593を順に確認。採否・分類はユーザー判断を優先する。
5. 次回Notion同期後、必要な場合のみ個別PREの同期状態を読み取り確認する。手動Syncはしない。

## サイト移行の区別
- SITE-00006「RPG Maker Web Forum」：閉鎖済み。PR #185でGuildへ移行済み。
- SITE-00009「RPG Maker Guild」：active、収集対象。Run #318で正常。
- SITE-00004「ツクールフォーラム」（forum.tkool.jp）：別サイト。閉鎖記録とtimeoutを確認。停止設定は未実施・承認待ち。

## Open PR
確認時点で#179～#184はDraft / Open。内容の重複・古さを確認してから扱う。特に#183／#184は管理文書やPRE状態に関係するため、mainと差分を照合し、現状と混同しない。#185はマージ済み。

## 最重要ルール
- mainとPRブランチを混同しない。作業前にmain SHA、PR差分、Actionsを確認する。
- merge、PR close、ブランチ削除、デプロイ、手動Workflow／Notion Sync、Slack送信、PREデータ変更は明示許可が必要。
- timeout／403／429／本文未取得を、根拠なく閉鎖・不存在と断定しない。アクセス制限を回避しない。
- 確認済み／未確認／推測を分ける。履歴を追記し続けず、管理MDは現状に置き換えて簡潔に保つ。

## 次チャット用コピー

RPG Maker情報収集BOTの続きをお願いします。Repoは`dr-kuronekoGC/rpgmaker-daily-report`。最初に最新main、Actions、Open PR、`data/review/classification_review.json`、HANDOFF.mdを読み直してください。2026-12-21確認時点のPRE台帳は593件（resolved 571／open 22）、次番号594。openは00565、00568、00574～00593です。PR #185で旧RPG Maker Web Forum（SITE-00006）からRPG MAKER GUILD（SITE-00009）への移行はマージ済み。Run #318（#50745487863）はsuccess、GuildはOK（新着0／seen 413）、一方で別サイトのツクールフォーラム（forum.tkool.jp／SITE-00004）はtimeout、official_source_checkは6件中1件失敗（サイト未特定）。forum.tkool.jpは旧RPG Maker Web Forumとは別サイトで、アーカイブに閉鎖記録があります。SITE-00004の停止（closed化、収集・監視・発見フラグfalse、registry除外）は提案段階で、ユーザー承認待ち。まだ変更しないでください。collector／seen／過去データは保持。次はSITE-00004停止案の承認確認と、official_source_checkの失敗先特定を優先。PRE確認も継続してください。merge、手動Workflow／Notion Sync、Slack送信、データ変更等は明示許可なしに実行しないでください。
