# Management MD archive — 2026-12-04

このフォルダは、2026-12-04に申し送り資料を整理する前の管理MD原本を保存するものです。

- 保存元：main（snapshot commit `884dd4c2203aa2c470d367b8e5e2698b0fe55de7`）
- 対象：`PROJECT_STATUS.md`、`NEXT_STEPS.md`、`DECISIONS.md`
- 原本は内容を編集せず保存しています。過去の経緯・調査記録の確認用です。
- 現在の状況・次の作業・継続ルールは、リポジトリ直下の同名ファイルを正としてください。
- 古い記録にあるPR状態・PRE件数・Notion状態・Actions実行結果を現在の状態として扱わないでください。

## 2026-12-03：DK Pluginsを手動確認用参考サイトとして保持

- DK Pluginsは通常Source Checkの複数回（Run #275、#276、#278、#279）で接続timeout、または有効な本文・コンテンツリンクなしとなった。GitHub Actionsから安定してページ変化を確認できないため、自動監視を停止する。
- サイト自体は閉鎖扱いにしない。公開検索では2026-06-30のDK-Doctorニュースや2026-05-25のプラグイン更新が確認できる。既存のDKToolsページURLを保持し、`reference_only=true`、`automatic_collection=false`、`monitoring_enabled=false` として手動確認用一覧に表示する。
- 公式の代替RSS/APIは今回確認できていない。通常の公開情報・許可された経路が確認できるまでは、アクセス制限回避や認証情報・proxy等の利用はしない。
- 再開は、通常scheduled runで有効なページ内容を安定して取得できるか、公式に公開された代替feedを確認できた場合に別途判断する。
- PR #173で変更・テストし、Classification Audit Run #342 successを確認。ユーザー許可を受けて2026-12-03にSquash merge済み（`043dd886ddd895de7bfb75870d54a761bdab702d`）。次回通常scheduled runで実運用反映を確認する。

## 2026-12-02：古いPR #150/#151の整理

- PR #150（2026-11-16時点の管理MD更新）は、その後のmainに同内容・後続情報が反映済みであり、古い申し送りを上書きする危険があるため未マージでクローズ。追加の変更は不要。
- PR #151（PRE-00552の読み取り専用診断）はRun #44087664074で専用診断を実行済み。HTTP 200でも本文は229文字の `body_unverified`。代替経路・Waybackを試行し、公開JSからfetch／XHR系API呼び出しは検出されなかった。PRE-00552はmainでユーザー判断によりpluginとしてresolved済みであり、診断Workflowを恒久採用する必要性は低いため未マージでクローズ。
- Run #44087672710は専用診断ではなくClassification Audit。以前の管理MDの「診断実行証拠なし」という記載を訂正する。
- 両PRともGitHubの `merged=false`／`merged_at=null` を確認。#151の `merge_commit_sha` フィールドには値があるが、マージ実績を示すものではない。ブランチは削除せず保持。今後必要な変更が生じた場合は最新mainから独立して再構成する。今後必要な変更が生じた場合は最新mainから独立して再構成する。

---

## 2026-12-02：PRE-00553〜00563の明示的なユーザー判定を最新mainへ再統合

- PR #168の11件の判定を最新main基準で再構成。`review_decisions.json` に既存328件を維持したまま11件を追加。
- `classification_review.json` は最新mainの全566件を保持し、PRE-00553〜00563の判定・注記のみを反映。PRE-00564〜00566とNotion確認状態を維持する。
- 11件は `classification_review_status=human_decision_recorded` とし、Notion「済」のみを示す `notion_checked_only` と区別する。
- Archive、seen／pending、収集データ、Notion、Slackは変更しない。Daily Report／Notion Syncの手動実行も行わない。

---

## 2026-12-01：PRE確認完了と分類判定の区別

- PRE台帳の `status=resolved` は確認キュー上の作業完了を示し、分類判断の確定を必ずしも意味しない。
- Notionの「済」はPRE確認の完了として扱い、分類判断を記録していない場合は `classification_review_status=notion_checked_only` とする。これは分類精度評価の正解ラベルに含めない。
- `review_decisions.json` に明示されたユーザー判断を台帳へ適用した場合は `classification_review_status=human_decision_recorded` とする。同じ判定の再取込では既存decision・noteを上書きせず、状態フィールドが欠けている場合だけ補完する。
- 既存の `classification_status`（自動分類の確認要否）とPREキューの `status` は別軸。今回の状態フィールドは両者を置き換えない。
- 精度評価では `human_decision_recorded` のみを人手ラベルとして使い、Notion確認のみ・由来不明の旧データは未評価とする。
- Archive、Slack、収集済みデータ、Notionの分類値はこの設計変更では書き換えない。

---

## 2026-11-30：参考サイト一覧に自動収集可否を表示

- 参考サイト一覧に「自動収集：○／×」を表示する。○は個別の素材・プラグイン情報を有効なcollectorで自動抽出する対象、×は手動確認を要するサイト。
- Source Checkはページ変化の検知であり、個別情報の自動収集とは別機能。両者を同じ「自動収集」として扱わない。
- 表示値はサイト名だけで推測せず、現行の有効collector／SITE台帳の `collection` 状態に基づいて設定する。実装ファイルが残っていても、active registryに未登録またはSITE台帳で `collection=false` なら×。
- reference_onlyの全サイトに `automatic_collection` を明示し、将来の追加時に未設定のまま表示されないようテストする。現状のreference_onlyサイトは全て×。

---

## 2026-11-30：断続的に到達不能な個人プラグインサイトの扱い

- Source Checkはサイトのページ変化を検知する機能であり、個々のプラグインや素材を自動抽出するcollectorとは区別する。
- GitHub Actionsからの接続が複数回・複数リージョンでTCP timeoutとなり、通常scheduled runでも再発するサイトは、自動監視を続けるより手動確認用参考サイトとして残すことを優先する。
- `reference_only=true` と `monitoring_enabled=false` を併用し、Slackの「素材・プラグイン関連サイト一覧」にリンク・対象分野・言語・サイト種別を残す。サイト状態は閉鎖扱いにせず、URL・既存データ・seen状態を削除しない。
- 公開RSS/APIが存在する場合も、Actionsの通常実行で安定取得できることを確認できなければ、自動監視の継続根拠とはしない。公開フィードURLは再評価のため保持してよい。
- 自動監視の再開は通常scheduled runで3回連続して取得成功を確認してから検討する。接続障害を回避するためのproxy、Cookie、偽装User-Agent等は使わない。
- 対象サイトは一件ずつ変更・テストし、次のサイトへ進む前にPRのCIと差分を確認する。マージ・手動Daily Report実行はユーザーの明示許可を必要とする。

---

## 2026-11-25：Reddit RSS停止PRマージ後の確認方針

- PR #163をSquash merge（commit `970f2b07dddd25242feaffd428bb5e448c1f9ac0`）。SITE-00008はactiveを維持しつつ、collection/source_check/discoveryをfalse、定期収集registryからcollectorを除外する。
- Run #263はマージ前の実行であり、Reddit除外後の実地確認とはみなさない。次回通常scheduled runで検証し、手動Daily Reportは起動しない。
- Source CheckのKageDesu WorkshopとDK PluginsはRun #263でconnect timeout=10秒、1回再試行後も失敗。公開情報は検索で確認できるためサイト閉鎖とは判定しない。
- 接続タイムアウトを理由にtimeout延長・再試行増加・collector停止を即決しない。通常runで再発を確認し、必要ならDNS/TCP段階と公式公開feed/APIを調査する。アクセス制限回避は行わない。
- PR #151の専用PRE-00552診断はRun #44087664074で実行済み。Run #44087672710は別のClassification Audit。診断結果とPRの整理は2026-12-02の最新記録を参照。
- PR #150/#151は古いbaseを持つ。最新mainにそのままマージせず、必要な変更のみ再構成する。

---

## Comunidad RPG Maker ES：next URLの限定補正（2026-11-25）

- Flarum応答の `links.next` が同一サイトの `/discussions?...` を指す場合に限り、API用の `/api/discussions?...` へパスを補正する。
- 補正条件は同一origin（scheme／host／port一致）かつpath完全一致 `/discussions`。クエリ・fragmentは保持する。別ホスト、別scheme、別port、資格情報付きURL、想定外パス、既に `/api/discussions` のURLは変更しない。
- URL補正はページ送りURLだけに適用し、初回API URL、既読データ、取得件数上限、分類処理、部分取得時のエラー処理は変更しない。
- テスト成功と実地取得成功を区別する。GitHub ActionsのCI成功後も、通常scheduled runで2ページ目のHTTP成功を確認するまでは修正完了としない。
- Daily Reportの手動実行・Slack通知、seen／pending／Archive／PRE／Notionの変更は行わない。マージはユーザーの明示許可を必要とする。

---
## Comunidad RPG Maker ES：ページ送りの原因を推測で修正しない（2026-11-25）

- Run #259では1ページ目の取得・解析後、API応答の次ページを取得した際にHTTP 404。Flarum REST APIの一般的なnext link例は `page[offset]` を用いるが、それだけで当該フォーラムの404原因を特定したことにはならない。
- まず次回のscheduled runで失敗したページURLをログに出す診断を行う。レスポンス本文はログに出さず、公開API URLのみ記録する。
- 実URL／応答が確認できるまでは、page limitを50から20へ変更する、paginationを無効化する、collectorを停止する等の修正は行わない。既存の部分取得結果保持を継続する。
- Daily Reportの手動実行・Slack通知はユーザーの明示許可なしに行わない。

---

## 素材候補の通知と既読状態の保存（2026-11-19・main反映済み）

- BOTの役割は情報を自動収集し、ユーザーが採用・公開を判断できるよう候補を見せること。`resource_intent=resource_candidate` は、詳細分類が `needs_review` であっても収集候補としてSlackに表示する。詳細分類が未確定である旨を明示し、素材として確定・公開済みとは表現しない。
- 上記候補は通常の分類確認PREキューと混同しない。`resource_candidate` 以外の `needs_review` の既存表示・抑制ルールは、別途根拠を確認せず変更しない。
- collectorが使う既読ファイルはworkflowのcommit対象に含める。`seen_*.json` だけでなく、旧形式の `seen.json` も保存対象とする。既読データの削除・リセットは行わない。
- 実装はPR #152（Slack表示）・PR #153（既読保存）に分離し、2026-11-19に両方mainへsquash merge済み。次回定期実行でのSlack表示・seen.json commitによる実運用確認は未完了。

---

## PRE台帳の状態フィールドの意味（2026-11-15）

- `status` はPRE確認キュー上の状態（`open`／`resolved`）を表す。人手判定の取込、自動事前確認、Notionの「済」同期によって更新される。
- `classification_status` はItemの自動詳細分類の確信度・人手確認要否を表す（例：`auto`／`needs_review`）。PREキューの解決状態とは別の軸である。
- 現行コードでは、`review_queue.py` の自動事前確認、`tools/apply_review_decisions.py` の人手判定取込、`tools/sync_notion_review.py` のNotion同期は、PREの `status` 等を更新しても `classification_status` を原則更新しない。そのため `status=resolved` と `classification_status=needs_review` は併存し得る。
- 2026-11-15時点の552件では、`status=resolved` 552件、`classification_status=needs_review` 548件、`reviewed` 4件。これは548件がPREキューで未解決という意味ではない。
- この状態だけを根拠に既存レコードを一括書き換えない。将来変更する場合は、自動分類の結果履歴を残すのか、人手レビュー完了状態を別フィールドにするのかを先に決め、既存データ・Archive・Notion・Slack表示への影響を確認する。

---

## 開発情報・学習資料の扱い（2026-11-14）

- 書籍・記事・チュートリアル・技術資料のパックは、グラフィック／サウンド素材やプラグインの配布物とは別に評価する。素材ファイルの配布リンクが切れていることだけで、資料自体の情報価値まで否定しない。
- RPG Maker開発に直接役立つ内容が確認できる場合は、schema v8の `content_type=development_info` と `development_info_type=technical_reference` または `tutorial` の候補として検討する。関連性が確認できない一般的な学習資料は対象外候補とする。
- 「配布先が利用できない」と「情報源の内容が収集対象外」は別の判断として記録する。本文・タイトルで資料の種類を確認し、配布リンクのHTTP状態だけで自動解決しない。
- PRE-00504（音響技術・編曲・音楽理論等の書籍／記事パック）は、この区別が必要な実例。元投稿本文は確認できるが、Yandex Disk上の配布物の現状とRPG Makerとの直接的関連性は未確認。既存の自動 `not_applicable` は人手確認前の正解ラベルとして使わない。

---
## PRE-to-Archive patch preview（2026-11-12）

- PREからArchiveへの反映候補は、明示patch manifestに対象PRE ID・internal_id・URL・変更前期待値・変更後値・根拠を記録する。判定がconfirmedであることだけを根拠にArchive値を推測しない。
- プレビューはPRE IDとinternal_idの一意一致、URL一致、ledger／review decisionのconfirmed状態、expected before values等を検証する。不一致・重複・競合時は停止し、既に指定値と一致する場合は冪等な `already_matches` とする。
- 許可フィールド以外の変更、根拠のない価格・ライセンス・エンジン等の補完、重複レコードの自動統合・削除は禁止。
- PR #146でread-only previewをmainへ実装済み。Archiveへの書き込み・applyは未実装であり、PRE-00543を含め実データは未変更。実反映は別途、差分確認とユーザーの明示許可を必要とする。

---

# DECISIONS.md

最終確認日：2026-11-13（JST）

このファイルには、複数の作業で繰り返し守るべき設計判断のみを記録する。直近の作業順・実行結果は `NEXT_STEPS.md`、プロジェクト全体像は `PROJECT_STATUS.md` を参照する。

## データ保全
- `seen_*.json`、`seen_global.json`、`pending_items.json`、`data/archive/`、`data/review/` を障害対応のために削除・リセットしない。リセットはユーザーの明示的な指示が必要。
- サイトの監視を停止しても、参照リンクや蓄積済みデータは理由なく削除しない。

## 情報源の閉鎖ステータス
- `source_site_status` は情報源サイト自体の状態を示し、リンク先の素材・プラグインが利用可能かどうかを示すものではない。値は `active`／`transition`／`closed` を用いる。
- 情報源が閉鎖した場合、原則として過去Archiveは保持し、SITEマスターの `source_site_status` を `closed` にする。既存Archive Itemに状態がない／古い場合は `data/archive/source_status_overrides.json` を `internal_id` で適用する。
- `source_status_overrides.json` は旧データの状態を補う対応表であり、素材分類用の `tags` とは混ぜない。閉鎖を理由に個々の素材のライセンス・利用可否を推測しない。

## 取得失敗の扱い
- HTTP 403、429、TLS・タイムアウト・ネットワーク障害、アクセスチャレンジは、それだけでサイト閉鎖や素材削除の証拠とはみなさない。
- ログイン・WAF・アクセス制限を迂回せず、公開RSS/API、公式ページ、正規の別ホストなどの取得経路を調べる。TLS証明書検証は無効化しない。
- 代替経路を使う場合は、対象サイトの正規コンテンツを示すことと、GitHub Actionsから取得可能なことを別々に確認する。
- 正規の取得経路が確認できない場合は自動監視を一時停止し、手動確認用の参照先を残す。自動監視できていないサイトを成功扱いにしない。

## 小さく検証可能な変更
- 外部サイトの障害対応は、原則として1サイトずつ原因調査、代替案比較、最小修正、回帰テスト、GitHub Actions実行ログの順で進める。
- テスト成功と実地取得成功、Baseline保存と実際の変更検知を区別して記録する。
- 既存のデータ構造・サイトID・既読キー・レビュー判断に影響する変更は、必要性と影響範囲を先に確認する。無関係なリファクタリングをしない。

## 自動分類・レビュー
- 自動スクリーニングで「配布待ち」として除外できるのは、近日公開・配布予定・未リリース等の明示的な将来配布表現があり、素材種別が特定でき、現行版・利用可能な商品ページ・配布先候補がない場合に限る。「currently in development」「under development」「開発中」「制作中」など一般的な制作進捗表現だけでは除外しない。本文未取得・403・タイムアウト・確認不能リンクは未確認として残す。
- 有用な素材の誤除外防止を優先する。本文未取得、短いメタデータ、403等を理由に素材なしと断定しない。
- 人手の修正・再確認注記を自動判定より優先し、根拠が不十分な項目は未確認のまま残す。
- PRE IDや既存履歴を理由なく再採番・削除しない。

## 表示・収益化の長期方針
- 将来の「素材酒場」はランキングサイトではなく、RPG Maker素材・プラグイン・開発情報を探しやすくする検索サイトを目指す。
- 有料素材も価格情報を含めて対象とし、有料であることだけで除外しない。配布元へリンクし、無断転載を目的としない。


## 検索メタデータ（2026-10-26確認）
- サウンド素材は `engine_relevant=false` とし、将来の検索画面で対応エンジンを表示・絞り込みに使わない。エンジン指定検索でもサウンド素材を除外しない。
- サウンドの種類（BGM/BGS/ME/SE/VOICE等）、ファイル形式（`file_formats`）、エンジン関連性は別の情報として扱う。形式は素材ページのタイトル・タグ・説明・本文に明示された根拠がある場合だけ登録し、ページURLの拡張子から推測しない。
- グラフィックでは用途分類、明示的な描画スタイル（`graphic_style`）、テーマ（`graphic_theme`）を分けて保持する。エンジン情報が不明でも検索結果から除外しない。タグが空であることを「その特徴がない」と解釈しない。

## 人手レビューと分類改善（2026-10-28確認）
- 人手の判定・再確認注記は自動分類より優先する。リンク切れ／アクセス不能は利用可能性の判断であり、素材の種類そのものとは分けて記録する。
- 依頼、素材を求める投稿、雑談、制作ツール紹介、音声作成BOTの案内は、具体的な配布物が確認できない場合は素材配布として扱わない。ただし今回の個別判断だけを根拠に、全ツール紹介や全音楽投稿を一律除外する一般ルールにはしない。
- 「resource pack」「released」「free to use」など曖昧な語句だけで配布済みと断定しない。具体的なダウンロード根拠がある場合はそれを優先し、英語・ロシア語・日本語の依頼表現は回帰テストで保護する。


## 運用上の引き継ぎ確認（2026-11-07）

- BOTとWebサイトは別リポジトリ・別作業として扱う。このリポジトリではRPG Maker Daily Report BOTだけを対象とし、`kuroneko-tavern` の開発・変更を行わない。
- GitHubのPRE台帳を正本として扱う。2026-11-07当時は544件（resolved 538／open 6）だった。Notionの413件という過去集計は古い値であり、現況として使用しない。
- 当時は `NOTION_DATABASE_ID` のみ登録報告があったが、その後ユーザーが `NOTION_API_KEY` と `NOTION_DATABASE_ID` の両方をActions Secretsへ登録した。Secretの値は取得・表示・記録しない。最新PRE判定のNotion反映は定期同期後に別途確認する。
- Notion同期workflowがsuccessでも、同期ステップがSkipped、Notion APIへのアクセス件数が0、または同期後のGitHubコミットがない場合は、実同期成功と扱わない。
- Notionの「済」は同期スクリプト上、GitHub台帳のopen項目をresolvedにする意味を持つ。ユーザーによる内容確認の有無と単なる状態同期を混同しない。根拠のない一括「済」設定をしない。
- 管理ファイルの更新はmainに直接反映した場合、同じ目的の未マージPRとの差分・競合を再確認する。古い申し送りPRをそのままマージしない。
- Actionsの最新実行を確認できていない場合、過去の失敗を現在も継続中と断定しない。過去の実行結果と最新状態を分けて記録する。
- 現在の作業順は `NEXT_STEPS.md` 冒頭の最新更新を正とし、日付付きの過去記録は履歴として扱う。
- 現在の作業順は `NEXT_STEPS.md` 冒頭の最新更新を正とし、日付付きの過去記録は履歴として扱う。


## 開発情報カテゴリー（2026-11-09）
- RPG Maker向けのゲームプレイヤー／実行環境、開発支援ツール等は、グラフィック・サウンド素材やプラグインとは別の「開発情報」カテゴリーで扱う。
- これらは素材・プラグインの分類に無理に含めない。具体的な用途を確認し、汎用的な開発・実行支援ツールとして有用なものは情報収集対象にできる。
- PRE-00543は、ユーザー確認に基づきiPhone用の自作RPG Makerゲームプレイヤーとして「開発情報」に分類した。Reddit本文はHTTP 403で未取得であることを記録し、本文を直接確認したとは扱わない。


## PRE-00539・00541・00546のユーザー判定（2026-11-09）

- PRE-00539は不具合報告を踏まえ、ユーザー判断で今回は収集対象から除外する。プラグインが恒久的に使用不能と断定せず、作者による修正情報があれば再評価可能。
- PRE-00541はイラストであることを確認したうえで、ユーザー判断により今回は収集対象から除外する。イラスト一般を一律除外する方針ではなく、この投稿に対する個別判断。
- PRE-00546はキャラクター素材として扱う。投稿タイトルにFree Resourceとあっても、実際の配布先が有料であれば有料素材として登録する。価格額・利用条件が未確認の場合は推測しない。
- 有料素材も検索対象に含めるという既存方針を維持し、無料・有料は区別して記録する。


## 古いPRの整理（2026-11-09）

- PR #139（`docs/handoff-refresh-20261028`）：2026-10-28作成の管理ファイル更新PR。Notion Secrets未設定、Auto-screen push失敗など、当時の状態を含む古い申し送りであり、現在のmainの管理MDと矛盾するため、マージせずクローズした。
- PR #83（`review/resolve-pre-00163-00174`）：判定記録PR。タイトル範囲外のPRE-00177、00179、00180、00186、00190も含む10件の追加差分を確認。10件すべてについて、同じPRE IDの判断が現在のmainの `review_decisions.json` とPRE台帳に既に存在することを確認した。PR側の一部理由文は現在の記録と異なり、PRE-00172はリンク切れだけを理由にexcludeする古い判断だった。現行の記録を維持し、PRはマージせずクローズした。
- 両PRとも未マージでクローズ。mainへの変更・判定の追加は不要。ブランチ削除は行っていない。


## 公開検索サイトとの連携（2026-11-10）

- 公開検索サイトはBOTとは別プロジェクト・別チャットで構築中。BOTリポジトリではサイト自体の実装・運用を扱わない。
- サイト側の技術構成は未確定として扱い、WordPress等の特定プラットフォームを前提にしない。サイト側の実装状況を確認する前に、CMS固有の検索UIや移行仕様を設計しない。
- BOT側では、将来の連携に備えてPRE ID、分類、対応エンジン、ファイル形式、用途、価格・利用条件、作者・配布元URL等の既存データ品質と機械可読性を確認する。新規フィールドやデータ形式の変更は、必要性・既存データへの影響を調べてから判断する。
- BOTとサイトの間で、収集・判定・公開の責務を混同しない。BOTは収集と整理を担い、公開方法・検索画面はサイト側のプロジェクトで決める。



## 開発情報の分類・レビューとArchiveの分離（2026-11-10）

- `development_debug` はプラグインの詳細サブカテゴリであり、一般的な開発情報・開発支援ツールのトップレベル分類として流用しない。
- PREの人手判断が `classification_review.json` に記録されても、現行の `apply_review_decisions.py` はレビュー台帳の状態・判定メモを更新するだけで、月別ArchiveのItemメタデータは変更しない。レビュー解決とArchiveへの分類反映を同一視しない。
- Archiveへの人手判断の反映方法は未決定。対象PRE、既存Itemの上書き条件、重複・履歴保全を確認し、別途設計してから実装する。
- （2026-11-10時点）「開発情報」の正規データモデル、Slack表示、検索メタデータ、自動分類ルールは未決定だった。2026-11-12に方針を決定し、後段の「正規Itemモデル v8」に記録。

## 正規Itemモデル v8（2026-11-12）

- 開発情報は `content_type=development_info` として、素材・プラグイン・ゲームから分離する。`development_info_type` は `runtime_player`／`development_tool`／`conversion_tool`／`technical_reference`／`tutorial`／`tip` を使い、プラグイン詳細分類の `development_debug` は流用しない。
- `asset_type` は既存の graphic／sound／plugin／game／other を維持し、development_info では null とする。過去Archiveの other は一括変換しない。
- 既存Tipsカテゴリーは新規正規化時に development_info／tip として扱う。元の `category` はSlack互換性のため保持し、既存Archiveを遡及変更しない。
- `engine` は対象RPG Makerの種類・バージョン、`supported_platforms` はOS・端末・実行環境を示す。両者を混同しない。
- `url` は元投稿・掲載ページを保持し、配布先・商品ページ・公式ページ・説明書・リポジトリは種別付きの `links` に保存する。
- `author` は作者・制作者、`publisher` は販売元・配布元。価格額・通貨は確認できた場合のみ保存し、`source_published_at` と `release_date` を分ける。
- SITEマスターの名称・種別・言語はItem側にスナップショットを保持する。情報源サイトの状態と個別リンクの利用可能性は別管理。
- 共通検索項目 `engine_relevant`／`file_formats`／`graphic_style`／`graphic_theme` をschema v8に正式登録する。
- Collector固有情報は `collector_metadata` の下にCollector名で名前空間化する。DeviantArtの固有IDは `source_item_id`、投稿日時は `source_published_at` に正規化する。
- 今回の実装ではschema・正規化・Slack表示互換性・DeviantArt metadata構造・回帰テストを更新する。Archive／PRE台帳／判定履歴／seen／Notionの遡及変更は行わない。
- 実装は `feature/canonical-item-model-v8` で行い、PRは未マージのままレビューする。PR #143とは独立させる。



## PRE判断からArchiveへの反映（設計案・2026-11-12、未実装）

- PREの判定解決とArchiveの更新は別の処理・状態として扱う。review_decisionsの `confirmed` だけからArchiveの値を推測しない。
- PRE IDとinternal_idの両方で照合し、URLも補助確認する。不一致・複数Archive候補は自動反映しない。
- Archiveへの更新は、根拠付きで明示されたフィールドpatchに限定する。source-specific categoryや既存の収集情報を単純上書きしない。
- schema v8のenumに正規化してから反映する。例：audio→sound。開発情報は `content_type=development_info`、`development_info_type` を用い、`asset_type=null`。
- 競合時は停止して差分を提示する。dry-runを既定とし、反映履歴・変更前後・反映元を保存して冪等性を確保する。
- 同じPRE IDに複数Archiveレコードがある場合、自動統合・削除しない。
- 2026-11-12の読み取り監査では、PRE ID付きArchive 550レコード／549種類、PRE-00526の重複1組、分類差32 PRE IDを確認。詳細は `docs/pre-archive-reconciliation-audit.md`。
- これは設計提案であり、Archive／PRE台帳／判定履歴の実データ変更は未実施。最初の試験候補はPRE-00543。PRE-00540のproject表現はschema未定義のため保留。


## 2026-11-20：RPG Maker SUの自動取得停止
- RPG Maker SUはHTTP 403が素材板・プラグイン板の両方で継続し、サイト運営者がボット対策の追加を公表しているため、自動取得を続けない。
- HTTP 403を閉鎖・コンテンツ消失とは扱わない。サイトは `active` のまま維持し、`collection=false`、`source_check=false`、`discovery=false` として手動確認対象にする。
- RSS/APIは正規の公開経路とActions環境での取得成功が確認できるまで導入しない。アクセス制限の回避、User-Agent偽装の強化、プロキシ等は行わない。
- 再開には公開経路の確認とGitHub Actionsでの読み取り専用検証を必要とする。


## 2026-11-21：RM Planetの自動取得停止
- RM Planetはサイト自体の活動が確認できる一方、GitHub ActionsからのRSS取得がHTTP 403で継続している。サイト閉鎖とは扱わない。
- 正規の公開RSS/APIまたはActionsから許可された取得経路が確認できるまで、自動収集・Source Check・Discoveryを停止し、手動確認対象として残す。SITE-00032のsource_site_statusはactiveを維持し、collection/source_check/discoveryをfalseにする。
- HTTP 403のアクセス制限をUser-Agent偽装、Cookie取得、プロキシ等で回避しない。再開には正規経路とGitHub Actionsからの読み取り専用検証の両方を必要とする。


## 2026-11-21：RPG Maker Networkの自動取得停止
- RPG Maker Network（SITE-00035）のGitHub Actions収集は、通常Run #250・#251の2回で /resources/ がHTTP 403となった。失敗はHTML取得段階で発生。
- サイト自体の状態は未確定。2026年6月の復旧報告、11月の第三者オフライン判定、Cloudflare Radarの有効証明書記録があり、証拠は一貫しない。HTTP 403だけで閉鎖とは判定しない。
- 正規の公開RSS/APIまたはActionsから許可された取得経路が確認できるまで、自動収集・Source Check・Discoveryを停止し、手動確認対象として残す。source_site_statusはactiveを維持し、collection/source_check/discoveryをfalseにする。
- HTTP 403のアクセス制限をUser-Agent偽装、Cookie取得、プロキシ等で回避しない。再開には正規経路とGitHub Actionsからの読み取り専用検証の両方を必要とする。

## 2026-11-25：Oniromancieカテゴリ探索の一時的HTTPエラー
- Oniromancieのカテゴリ探索ページ取得に限り、HTTP 500／502／503／504を最大2回再試行する。待機は1秒・2秒。
- 404、403、429、タイムアウト、接続例外などは今回の再試行対象にしない。アクセス制限の回避や共通HTTP層の既定挙動変更は行わない。
- 再試行中の一時エラーはsource healthの失敗数に重複計上せず、最終結果のみ1件として記録する。最終的に成功した場合は成功1件・失敗0件。
- この方針はPRで検証中。実際のActions環境での効果はマージ後の通常Runで確認する。


## 2026-11-25：Reddit RSS提供終了に伴う自動収集停止（確定）

- Reddit公式ヘルプはRSSフィードのサポートを2026-11-13に終了し、モデレーターを務めていないコミュニティのRSS利用には代替手段がないと案内している。Run #263でも `https://www.reddit.com/r/RPGMaker/.rss` がHTTP 404。
- Reddit r/RPGMaker（SITE-00008）はサイト自体を `active` のまま保持し、定期収集registryから `community_reddit` を除外する。サイト台帳は `collection=false`、`source_check=false`、`discovery=false` とする。
- 公式に許可されたアクセス経路が確認されない限り、非公式RSS中継、未承認API、ログインCookie、proxy等を使った代替・アクセス制限回避は行わない。
- 既存Archive、seen／seen_global、PRE台帳、判定履歴は変更・削除・リセットしない。過去のReddit情報は履歴として保持する。
- 再開にはReddit公式の許可条件・利用経路の確認と、GitHub Actionsからの読み取り専用検証を必要とする。


## 2026-11-28 JST — KageDesu公開RSSをSource Check fallbackに利用

- KageDesu Workshopの公開RSS `https://kdworkshop.net/feed/` は、診断でHTTP 200・妥当なRSS/XML・10件のitemを確認済み。
- 既存の `alternate_feed_url` fallback機構を再利用し、ページ取得に失敗した場合のSource Check署名取得先として設定する。
- RSSは公開された通常のfeed URLのみを使用する。challenge/access-control回避、cookie、proxy、認証情報は使わない。
- これはSource Checkの監視方式変更であり、通常collectorや公開判断は変更しない。PRレビュー・CI確認後もマージはユーザーの明示許可待ち。


## 2026-11-28 — GitHub ActionsからのKageDesu／DK Plugins接続診断

- Run #10は診断コード修正後にsuccess。Run #11では同じread-only診断を2つのLinux runnerで並列実行。DNS解決は成功したが、KageDesu／DK PluginsともTCP接続timeout。実行リージョンはAzure centralus/eastusで、AWS runnerからの到達性は未確認。
- GitHub-hosted Linux runnerのAWS/Azure配置は自動スケジュールであり、通常の `runs-on` でクラウド／リージョンを直接固定しない。複数runnerでの検証もAzureに割り当てられたため、今回の調査はここで打ち切り、同じ条件での無制限な再試行はしない。
- DK PluginsはトップページとDKToolsページのどちらも今回HTTP応答に到達せず、監視URLの変更根拠は得られていない。現行URLを維持し、次回通常Source Checkまたは新しい確実な外部証拠を待つ。



## 2026-11-28 JST — PR #165/#166のマージと定期Run確認

- PR #165はread-only接続診断workflowのみを追加。squash merge済み。
- PR #166はKageDesu Workshopの `alternate_feed_url=https://kdworkshop.net/feed/` と設定回帰テストを追加。既存RSS fallbackを再利用し、challenge回避や通常collector変更は行わない。340 tests passedを確認してsquash merge済み。
- 定期Daily Report Run #46102340862はsuccess。Source Health 31/31 OK、Source Check failed=0、Slack HTTP 200、PRE-00553〜00562を生成。今回のRunはPR #166マージ前のため、RSS fallbackの実地検証は次回の定期Runで行う。
- Notion同期は別workflow（2時間ごと、cron minute 17）。Daily Report後の同期は未確認のため、次回runでPREの同期状態を確認する。
- DK PluginsはGitHub-hosted Azure runnersでDNS成功後TCP timeout。トップページ／DKToolsページの優劣は確認できず、URL変更は行わない。
