# HANDOFF

更新：2026-12-04 JST

## 対象
- Repository：`dr-kuronekoGC/rpgmaker-daily-report`
- 対象：RPG Maker Daily Report BOTのみ
- PR #175：管理MD整理・旧版アーカイブ・HANDOFF.md追加をSquash merge済み。

## 現在の状態
- 次のPRE番号は569。PRE-00565のみ確認待ち。ログイン必須で本文未確認のためopenのまま保留。
- PRE-00564／00566／00567のユーザー判定は反映済み。PRE-00568もGitHub台帳に登録・plugin判定済み。NotionはPRE-00564／00566／00567が「済」、PRE-00565は「未確認」。PRE-00568は次回の通常定期同期で反映確認。
- Daily Report Run #282（12/04 06:00 JST）はsuccess。Slack HTTP 200、pending保存成功。PRE review New 0／Carryover 1。
- Notion PRE Review Sync Run #224（12/04 03:13 JST）はsuccess。手動実行なし。
- Source Check Run #282：監視7サイト中6サイト確認、変化3・変化なし3・失敗1。Hakuen StudioはHTTP 429。
- Sang HendrixのRPG Maker Action Combat Version 2.0.1更新（11/30）をPRE-00568として登録・plugin判定済み。価格39.99 USD以上、ライセンス等は未確認。Atelier RGSS / MoghunterとGameDevMarketの正確な差分は未確認。

## 次の作業
1. PRE-00565は公開情報で確認できるまで保留。
2. 次の通常scheduled runでHakuen Studioの429再発とSource Checkの変化を確認。
3. Notionは通常の定期同期のみ確認。手動Syncは行わない。

## 最重要ルール
- 最初にmainの `PROJECT_STATUS.md`、`NEXT_STEPS.md`、`DECISIONS.md` とOpen PRを確認する。
- mainとPRブランチを混同しない。PRのbase／head／差分／CIを確認する。
- merge、close、ブランチ削除、手動Daily Report／Notion Sync、Slack送信、データ変更・削除・リセットは明示許可が必要。
- 定期実行の確認は読み取りのみ。アクセス制限を回避しない。
- 小さく一件ずつ進め、確認済み・未確認・推測を分ける。

## 次チャット用コピー

このプロジェクトの続きをお願いします。リポジトリは `dr-kuronekoGC/rpgmaker-daily-report` です。最初にmainの `PROJECT_STATUS.md`、`NEXT_STEPS.md`、`DECISIONS.md` とOpen PRを確認してください。詳細ルールは `DECISIONS.md`、現在の状態と作業順は `PROJECT_STATUS.md`／`NEXT_STEPS.md`、短い申し送りは `HANDOFF.md` を正としてください。PR #175はSquash merge済みです。次のPRE番号は569、PRE-00565はログイン必須で未確認のため保留です。Sang HendrixのRPG Maker Action Combat Version 2.0.1更新はPRE-00568としてGitHub台帳・Archiveに登録し、plugin判定済みです。Notionは次回の通常定期同期で反映を確認してください。マージ・手動Workflow実行・Slack送信・データ変更等は明示許可なしに行わず、mainとPRブランチを分けて小さく進めてください。
