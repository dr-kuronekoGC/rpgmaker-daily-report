# HANDOFF

更新：2026-12-04 JST

## 対象
- Repository：`dr-kuronekoGC/rpgmaker-daily-report`
- 対象：RPG Maker Daily Report BOTのみ
- 現在のmain：`884dd4c2203aa2c470d367b8e5e2698b0fe55de7`
- 作業中PR：[ #175 — 申し送りMD整理・更新 ](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/pull/175)（未マージ）

## 現在の状態
- PR #174はSquash merge済み。PRE-00564／00566／00567のユーザー判定を反映済み。
- 次のPRE番号は568。確認待ちはPRE-00565のみ。
- PRE-00565はログイン必須で本文未確認。openのまま保留し、推測で分類しない。
- Notion定期同期Run #224はsuccess。00564／00566／00567は「済」、00565は「未確認」。
- Daily Report Run #282はsuccess。Slack HTTP 200、pending保存成功。PRE reviewはNew 0／Carryover 1。
- Source CheckはAtelier RGSS / Moghunter、Sang Hendrix、GameDevMarketで変化検知。Hakuen StudioはHTTP 429。ページ変化を新規リリースと決めつけない。

## 次の作業
1. PR #175の整理後の差分とCIを確認する。
2. マージはユーザーの明示許可を得てから行う。
3. 次の通常scheduled runでSource Checkの再発・変化内容を確認する。
4. 新しいPREが来たら一件ずつ確認する。PRE-00565はアクセス可能な根拠が得られるまで保留。

## 最重要ルール
- 最初にmainの `PROJECT_STATUS.md`、`NEXT_STEPS.md`、`DECISIONS.md` とOpen PRを確認する。
- mainとPRブランチを混同しない。PRのbase／head／差分／CIを確認する。
- merge、close、ブランチ削除、手動Daily Report／Notion Sync、Slack送信、データ変更・削除・リセットは明示許可が必要。
- 定期実行の確認は読み取りのみ。アクセス制限を回避しない。
- 小さく一件ずつ進め、確認済み・未確認・推測を分ける。

## 次チャット用コピー

このプロジェクトの続きをお願いします。リポジトリは `dr-kuronekoGC/rpgmaker-daily-report` です。最初にmainの `PROJECT_STATUS.md`、`NEXT_STEPS.md`、`DECISIONS.md` とOpen PRを確認してください。詳細ルールは `DECISIONS.md`、現在の状態と作業順は `PROJECT_STATUS.md`／`NEXT_STEPS.md`、短い申し送りは `HANDOFF.md` を正としてください。PR #175は申し送りMD整理の作業PRで未マージです。PRE-00565はログイン必須で未確認のためopenのまま保留、次のPRE番号は568です。マージ・手動Workflow実行・Slack送信・データ変更等は明示許可なしに行わず、mainとPRブランチを分けて小さく進めてください。
