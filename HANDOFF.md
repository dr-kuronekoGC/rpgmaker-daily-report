# HANDOFF

更新：2026-12-05 JST

## 対象
- Repository：`dr-kuronekoGC/rpgmaker-daily-report`
- 対象：RPG Maker Daily Report BOTのみ
- main：PR #178のSquash merge commit `3c57caed3e5081ec16961d77c70a60153c40dda1`
- PR #178「Refresh handoff and record PRE-00568 member-only access」：2026-12-05 Squash merge済み。merge commit `3c57caed3e5081ec16961d77c70a60153c40dda1`。
- 作業ブランチ：`docs/refresh-handoff-after-pr177-20261205`

## 現在のPRE
- **PRE-00570**：RPG Maker Guild「[MZ] Advanced Farm System (AFS)」。URL：https://guild.rpgmakerofficial.com/t/topic/3878
  - ユーザー判断でMZ用pluginとして採用。農業・生活シミュレーション向け80以上の連携プラグインと専用ビジュアルエディターを備える統合フレームワーク。
  - **開発中・未リリース**。itch.io表示はIn development／Coming soon。無料デモは計画段階で、現時点で完成版・デモのダウンロードは確認できない。商用フレームワーク予定だが、価格・ライセンス・商用利用・クレジット条件は未確認。
  - GitHubのArchive、classification_review、review_decisionsへ登録済み。次のPRE番号は571。Notion反映は次回通常同期で確認し、手動Syncはしない。
- **PRE-00568**：RPG Maker Union「[Спрайты] Динь-Динь [MV/MZ]」。URL：https://rpgmakerunion.ru/thread/sprayty-din-din-mvmz.2680
  - ユーザー確認：本文閲覧には会員登録が必要。Auto-screen #81はbody_unverified。Daily Report #285のHTTP 200はページ到達性のみで、本文閲覧可能の証拠ではない。採否・素材分類は未確定のままopen。会員制限を回避しない。
- **PRE-00565**：Project1「MZ脚本调用大全（MV可用）」。URL：https://rpg.blue/thread-484440-1-1.html
  - ログイン必須で本文未確認。採否・分類を推測せずopenのまま保留。
- **PRE-00569**：Sang Hendrix「RPG Maker Action Combat - Version 2.0.1: Adjustments and Bug fixes」。MZ／plugin／battle。ユーザー判断で採用・登録済み。価格39.99 USD以上。ライセンス等は未確認。Notion PRE Review Sync #228でページ作成・「済」反映を確認。

## 直近の定期実行
- Daily Report #285：success。Slack投稿HTTP 200、pending保存成功。
- Notion PRE Review Sync #228：success。PRE-00569作成・「済」反映。
- Auto-screen Open Review Items #81：success。PRE-00568 body_unverified。
- Source Check #285：7対象中6確認、変化2、失敗1。Atelier RGSS / Moghunterの差分未確認。Hakuen Studioはページ変化あり。公開情報でPlugin Manager Editor 1.2.0（11/27）、Faces Reaction 2.1.0（11/24）とFaces Reactionの互換性注記（11/27）を確認。いずれも既存製品の更新で、新規製品候補としてPRE登録しない。Archive indexはクリエイターページのみ登録し、個別製品URLは未登録。Source Check署名変化との因果関係は未確定。Sang HendrixはHTTP 429。
- Oniromancie Source Health：PARTIAL、41件中40件成功、1件timeout。次回定期実行で再発を観察。

## PR #178の検証結果
- 2026-12-05に確認したhead：`e927a01d42902ce3d685086c8ab5fec46729d835`。Baseはmain `311e709d592be02397e7d64ce2f48cee568b3b13`。PRはOpen／未マージ。
- Classification Audit #366（Run ID `47501176006`）：success。依存関係導入、レビューコーパス正規化テスト、open review queue監査、既存classification audit、成果物アップロードを含む全step成功。
- Engine Backfill Audit #64（Run ID `47501175999`）：success。テスト、既存Archive監査、backfill preview作成・アップロードを含む全step成功。履歴Archiveへの書き込みは行っていない。
- 上記2つのAuditはhead `e927a01d...` に対する結果。今回の申し送り修正コミット後は新headに対するAuditが再実行されるため、最終状態を再確認する。

## PRE分類の精度監査（2026-12-05）

- PR #179：Draft／未マージ。URL：https://github.com/dr-kuronekoGC/rpgmaker-daily-report/pull/179
- branch：`audit/review-corpus-benchmark-20261205`
- 目的：PRE台帳570件を使った読み取り専用のshadow audit。実運用分類ロジック、収集、Slack、PRE判断、Archive、Notionは変更しない。
- Classification Audit #374（Run ID `47504583817`）：success。正規化テスト、open queue audit、全570件のclassifier再評価、既存classification auditが成功。
- 570件すべてArchiveに結合。現行classifier再評価結果：resource_candidate 197／not_resource 165／uncertain 208。
- 人手レビュー記録から作った弱い参照ラベルは positive 136／negative 97／unscored/manual 337。不一致116件。これらはgold labelではなく、precision／recallは算出していない。
- 主な観察：negative referenceに対するcandidate 48件はタイトル・カテゴリのみで判断された可能性がある。positive referenceに対するuncertain 66件は多言語のタイトル情報不足の可能性がある。本文テキストはArchiveに保存されていない。
- PRE-00014は人手メモが「ゲーム紹介」とする一方、ArchiveのDeviantArt説明文はasset pack公開と記載。元ページを再確認するまで自動判定を変えない。
- PRE-00526は2026-10 Archiveに同一internal_idの重複行が2件ある。監査は1件を採用して重複を報告するだけで、Archiveを変更していない。
- Audit-only normalizerの誤検出（「統合」→重複、「サンプル」→プレビュー、bare「削除」→削除済み、会員制限→未利用可能等）を修正し、回帰テストを追加。runtime分類ロジックには影響しない。

## 次の作業
1. PR #178はSquash merge済み。追加作業なし。
2. PRE-00565／00568は公開情報が得られるまで保留。
3. 次回通常Notion同期でPRE-00570の反映を読み取り確認。手動Syncなし。
4. 次回scheduled runでSang Hendrixの429とOniromancie timeoutの再発を観察。
5. Atelier RGSS / Moghunterの差分は公開情報取得時に再確認。

## 最重要ルール
- mainとPRブランチを混同しない。PRのbase／head／差分／CIを確認する。
- merge、close、ブランチ削除、手動Workflow／Notion Sync、Slack送信、データ変更・削除・リセットは明示許可が必要。
- 定期実行の読み取り確認は可。HTTP 403／429／timeout／本文未取得を不存在と断定しない。アクセス制限を回避しない。
- Notionの「済」は同期状態であり、採否判断とは別。
- 小さく一件ずつ進め、確認済み／未確認／推測を分ける。

## 次チャット用コピー

RPG Maker情報収集BOTプロジェクトの続きをお願いします。リポジトリは `dr-kuronekoGC/rpgmaker-daily-report` です。最初にmainの管理MD、Open PR、Actions最新状態を確認してください。PR #178は2026-12-05にSquash merge済み（merge commit `3c57caed3e5081ec16961d77c70a60153c40dda1`）。PRE-00570「Advanced Farm System (AFS)」はユーザー判断でMZ用pluginとして採用・登録済みですが、開発中・未リリース、無料デモも計画段階です。価格・ライセンス等は未確認。次のPRE番号は571。PRE-00565（ログイン必須）とPRE-00568（会員登録必須）は本文未確認のためopenを維持し、アクセス制限を回避しないでください。PRE-00570のNotion反映は次回通常同期で読み取り確認し、手動Syncはしないでください。Daily Report #285とNotion Sync #228はsuccess。PR #178のhead `e927a01d...` に対するClassification Audit #366／Engine Backfill Audit #64もsuccess。申し送り修正後の最新headで再実行されたAuditを確認してください。Source Check #285ではHakuen Studioの更新情報の重複照合、Atelier RGSSの差分未確認、Sang Hendrixの429、Oniromancieの単発timeoutを継続確認してください。merge・手動Workflow・Slack送信・データ削除等は明示許可なしに行わず、mainとPRを分けて作業してください。
