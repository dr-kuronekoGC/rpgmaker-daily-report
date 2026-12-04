# HANDOFF

更新：2026-12-04 JST

## 対象
- Repository：`dr-kuronekoGC/rpgmaker-daily-report`
- 対象：RPG Maker Daily Report BOTのみ（`kuroneko-tavern`とは別プロジェクト）
- main：`debfa44b5556033e659fdab7c290dc3fd2180562`
- 作業ブランチ：`review/register-pre-00568-sang-hendrix-20261204`
- PR #177：PRE-00568登録。**Open／未マージ**。Squash mergeの明示許可待ち。
- PRE-00568登録内容を含む直前コミット：`d45b1573cd4a076ea0a66469773b4ed234f53c6a`
- 上記PRE登録コミットのClassification Audit（Run #357）とEngine Backfill Audit（Run #57）は両方success。
- 最新head `7ff4f742d1206537c8f60abd9e77c1ffce9604f9` に対するClassification Audit（Run #360）とEngine Backfill Audit（Run #60）も両方success（2026-12-04）。

## 現在の状態
- 次のPRE番号は**569**。
- **PRE-00568**：Sang Hendrix「RPG Maker Action Combat - Version 2.0.1: Adjustments and Bug fixes」。MZ／plugin／battle、有料（39.99 USD以上）としてGitHub台帳・Archive・判定履歴への登録をPR #177で提案済み。PR未マージのためmainには未反映。価格以外のライセンス、商用利用、クレジット条件等は未確認。
- **PRE-00565**：ログイン必須で本文未確認。採否・分類を推測せず保留を維持。
- **PRE-00564／00566／00567**：ユーザー判定の反映済み。Notionでは3件「済」、PRE-00565は「未確認」。
- PRE-00568のNotion反映は未確認。PR #177がmainに入った後、次回の通常scheduled syncで確認する。手動Syncはしない。
- Daily Report Run #282（12/04 06:00 JST）：success。Slack HTTP 200、pending保存成功。PRE review New 0／Carryover 1。
- Notion PRE Review Sync Run #224（12/04 03:13 JST）：success。手動実行なし。
- Source Check Run #282：監視7サイト中6サイト確認、変化3・変化なし3・失敗1。Hakuen StudioはHTTP 429。
- Sang HendrixのVersion 2.0.1更新（11/30）を確認。既存プラグインの更新情報であり、新規プラグイン発売とは区別。Atelier RGSS／MoghunterとGameDevMarketの正確な差分は未確認。

## 次の作業
1. **PR #177の内容と最新状態を再確認し、ユーザーにSquash mergeの許可を求める。許可前にマージしない。** 最新headのClassification Audit（Run #360）とEngine Backfill Audit（Run #60）はsuccess。
2. マージ許可が得られた場合のみSquash mergeし、main SHAとPR merged状態を確認する。
3. マージ後、次回の通常scheduled Notion PRE Review SyncでPRE-00568が反映されたか読み取り確認する。手動Syncは行わない。
4. PRE-00565は公開情報で確認できるまで保留。
5. 次回の通常scheduled Source CheckでHakuen Studioの429再発と、Atelier RGSS／Sang Hendrix／GameDevMarketの変化を確認。ページ変化だけで新規リリースと断定しない。

## 最重要ルール
- 最初にmainの `PROJECT_STATUS.md`、`NEXT_STEPS.md`、`DECISIONS.md` とOpen PRを確認する。
- mainとPRブランチを混同しない。PRのbase／head／差分／CIを確認する。
- merge、close、ブランチ削除、手動Daily Report／Notion Sync、Slack送信、データ変更・削除・リセットは明示許可が必要。
- 定期実行の確認は読み取りのみ。アクセス制限を回避しない。
- HTTP 403／429／timeout／本文未取得を「情報なし」「サイト閉鎖」と断定しない。
- Notionの「済」は確認キュー同期状態であり、採否判断そのものとは区別する。
- 小さく一件ずつ進め、確認済み・未確認・推測を分ける。

## 次チャット用コピー

RPG Maker情報収集BOTプロジェクトの続きをお願いします。リポジトリは `dr-kuronekoGC/rpgmaker-daily-report` です。最初にmainの `PROJECT_STATUS.md`、`NEXT_STEPS.md`、`DECISIONS.md` とOpen PR、Actions最新状態を確認してください。現在PR #177でPRE-00568（Sang Hendrix Action Combat v2.0.1）の登録を提案中です。PR #177はOpen／未マージです。PRE登録コミット `d45b1573cd4a076ea0a66469773b4ed234f53c6a` の両Auditに加え、最新head `7ff4f742d1206537c8f60abd9e77c1ffce9604f9` のClassification Audit #360とEngine Backfill Audit #60もsuccessでした。**Squash mergeはまだ許可されていないため、PRの最新状態と差分を再確認してからユーザーに許可を求め、許可前にマージしないでください。** 次のPRE番号は569。PRE-00565はログイン必須で未確認のため保留です。PRE-00568のNotion反映は次回通常同期で確認してください。手動Workflow実行・Slack送信・データ変更等は明示許可なしに行わず、mainとPRブランチを分けて進めてください。
