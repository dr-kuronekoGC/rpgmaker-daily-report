# HANDOFF

更新：2026-12-05 JST

## 対象
- Repository：`dr-kuronekoGC/rpgmaker-daily-report`
- 対象：RPG Maker Daily Report BOTのみ（`kuroneko-tavern`とは別プロジェクト）
- main：`4db8451d0f707f387c1389e1cb5f009b62aa977f`
- 作業ブランチ：`review/register-pre-00568-sang-hendrix-20261204`
- PR #177：PRE-00569登録。**Open／未マージ**。ユーザーからSquash merge依頼あり。番号修正後の監査成功を確認してから実行する。
- PRE-00569登録内容を含む直前コミット：`d45b1573cd4a076ea0a66469773b4ed234f53c6a`
- 上記PRE登録コミットのClassification Audit（Run #357）とEngine Backfill Audit（Run #57）は両方success。
- 旧PRE番号（00568）を含むhead `7ff4f742d1206537c8f60abd9e77c1ffce9604f9` のClassification Audit #360／Engine Backfill Audit #60はsuccess。ただしmain側の定期収集でPRE-00568が先に使用されたため、Sang HendrixをPRE-00569へ変更。**番号変更後の監査は未実施で、最新headに対する新しいAudit結果を確認する必要がある。**

## 現在の状態
- 次のPRE番号は**570**。
- **PRE-00568**：RPG Maker Union「[Спрайты] Динь-Динь [MV/MZ]」。mainの定期収集で登録された確認待ち項目。Auto-screen Run #81ではbody_unverified。本文未取得・採否未確定のためopenを維持。
- **PRE-00569**：Sang Hendrix「RPG Maker Action Combat - Version 2.0.1: Adjustments and Bug fixes」。MZ／plugin／battle、有料（39.99 USD以上）としてGitHub台帳・Archive・判定履歴への登録をPR #177で提案済み。PR未マージのためmainには未反映。価格以外のライセンス、商用利用、クレジット条件等は未確認。
- **PRE-00565**：ログイン必須で本文未確認。**PRE-00568**（RPG Maker Union）も本文未取得。どちらも採否・分類を推測せず保留を維持。
- **PRE-00564／00566／00567**：ユーザー判定の反映済み。Notionでは3件「済」、PRE-00565は「未確認」。
- PRE-00569のNotion反映は未確認。PR #177がmainに入った後、次回の通常scheduled syncで確認する。手動Syncはしない。
- Daily Report Run #284（12/05 02:53 JST）：success。
- Notion PRE Review Sync Run #227（12/05 07:03 JST）：success。定期実行。PRE-00568／00569の個別反映は未確認。
- Source Check Run #282：監視7サイト中6サイト確認、変化3・変化なし3・失敗1。Hakuen StudioはHTTP 429。
- Sang HendrixのVersion 2.0.1更新（11/30）を確認。既存プラグインの更新情報であり、新規プラグイン発売とは区別。Atelier RGSS／MoghunterとGameDevMarketの正確な差分は未確認。

## 次の作業
1. PRE-00568（RPG Maker Union）は本文未取得のためopenを維持し、ユーザー確認を行う。
2. PR #177の最新headに対するClassification Audit／Engine Backfill Auditの結果を確認する。旧PRE番号のRun #360／#60は新しい番号の監査として扱わない。
3. ユーザー依頼済みのSquash mergeを実行し、main SHAとPR merged状態を確認する。
4. マージ後、次回の通常scheduled Notion PRE Review SyncでPRE-00569の反映を読み取り確認する。PRE-00568も個別確認する。手動Syncは行わない。
5. PRE-00565は公開情報で確認できるまで保留。
6. 次回の通常scheduled Source CheckでHakuen Studioの429再発と、Atelier RGSS／Sang Hendrix／GameDevMarketの変化を確認。ページ変化だけで新規リリースと断定しない。

## 最重要ルール
- 最初にmainの `PROJECT_STATUS.md`、`NEXT_STEPS.md`、`DECISIONS.md` とOpen PRを確認する。
- mainとPRブランチを混同しない。PRのbase／head／差分／CIを確認する。
- merge、close、ブランチ削除、手動Daily Report／Notion Sync、Slack送信、データ変更・削除・リセットは明示許可が必要。
- 定期実行の確認は読み取りのみ。アクセス制限を回避しない。
- HTTP 403／429／timeout／本文未取得を「情報なし」「サイト閉鎖」と断定しない。
- Notionの「済」は確認キュー同期状態であり、採否判断そのものとは区別する。
- 小さく一件ずつ進め、確認済み・未確認・推測を分ける。

## 次チャット用コピー

RPG Maker情報収集BOTプロジェクトの続きをお願いします。リポジトリは `dr-kuronekoGC/rpgmaker-daily-report` です。最初にmainの `PROJECT_STATUS.md`、`NEXT_STEPS.md`、`DECISIONS.md` とOpen PR、Actions最新状態を確認してください。現在PR #177でPRE-00569（Sang Hendrix Action Combat v2.0.1）の登録を提案中です。PR #177はOpen／未マージです。当初PRE-00568として登録したコミット `d45b1573cd4a076ea0a66469773b4ed234f53c6a` の両Auditはsuccessでしたが、mainの定期収集でPRE-00568が別項目に割り当てられたため、Sang HendrixはPRE-00569へ振り直しました。番号修正後のAudit結果を確認してください。**ユーザーからSquash merge依頼を受けています。PRE番号修正後のClassification Audit／Engine Backfill Auditが成功していることを確認してからSquash mergeし、main SHAとPR状態を検証してください。** 次のPRE番号は570。PRE-00565はログイン必須で未確認のため保留です。PRE-00569のNotion反映は次回通常同期で確認してください。PRE-00568（RPG Maker Union）は未確認のまま保留してください。手動Workflow実行・Slack送信・データ変更等は明示許可なしに行わず、mainとPRブランチを分けて進めてください。
