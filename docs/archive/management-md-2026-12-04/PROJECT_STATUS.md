# Management MD archive — 2026-12-04

このフォルダは、2026-12-04に申し送り資料を整理する前の管理MD原本を保存するものです。

- 保存元：main（snapshot commit `884dd4c2203aa2c470d367b8e5e2698b0fe55de7`）
- 対象：`PROJECT_STATUS.md`、`NEXT_STEPS.md`、`DECISIONS.md`
- 原本は内容を編集せず保存しています。過去の経緯・調査記録の確認用です。
- 現在の状況・次の作業・継続ルールは、リポジトリ直下の同名ファイルを正としてください。
- 古い記録にあるPR状態・PRE件数・Notion状態・Actions実行結果を現在の状態として扱わないでください。

## 最新確認（2026-12-03 JST・PRE-00564〜00567判定）

- PRE-00564：ユーザー確認でRPG Maker MZ用プラグインとして採用。パララックスマップ編集系（map_events）。itch.ioの無料デモを確認。フル版価格・ライセンス等は未確認。
- PRE-00565：投稿本文はログイン必須で未確認。スクリプトリファレンス／開発情報の可能性はあるが、採否・分類を確定せずopenを維持。
- PRE-00566：ユーザー確認でRPG Maker MZ用自動戦闘プラグインとして採用（battle）。本文未取得のため価格・ライセンス・依存関係・実機動作は未確認。
- PRE-00567：RPG Maker MZ用戦闘加速プラグインとして採用（battle）。フォーラム内5星屑ポイントが必要で有料扱い、現金価格・ライセンス等は未確認。
- PRE-00564・00566・00567の判定をArchive／classification_review／review_decisionsへ反映するPR #174を更新。CI確認中。マージは未実施。Notion Sync／Daily Reportの手動実行なし。

---

## 最新確認（2026-12-03 JST・PRE-00567確認）

- PRE-00567「【MZ】飞猫云工作室上新了！战斗加速插件」をユーザー確認に基づきpluginとして確定。RPG Maker MZ用、機能分類battle、フォーラム内5星屑ポイントが必要なため有料扱い（現金価格は未確認）。
- ZIP添付（8.6 KB）を確認。ライセンス、商用利用、クレジット条件は不明のまま保持。投稿公開日は2020-12-14であり、2026-12-03はBOTの初回収集日。
- Archive、classification_review、review_decisionsに判定を反映するPRを作成。Notion PRE確認台帳は既存の定期同期Workflowに任せ、手動実行しない。

---

## 最新確認（2026-12-03 JST・DK Pluginsの手動確認用参考サイト化PR）

- 作業開始時のmain：`ee05a5f8efae7fdee7acc0f8c5d517b9d36ae496`。Open PRは0件だった。
- PR [#173](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/pull/173) を2026-12-03にSquash merge。merge commit `043dd886ddd895de7bfb75870d54a761bdab702d`。DK PluginsをSource Check監視対象から外し、手動確認用参考サイト一覧に保持する変更をmainへ反映。
- 変更は合計5ファイル（コード・テスト2ファイル、管理MD3ファイル）。既存URL `https://dk-plugins.ru/mz/dktools/` は維持し、`reference_only=true`／`automatic_collection=false`／`monitoring_enabled=false` とする。サイト閉鎖扱いにはしない。
- 根拠：通常Run #275（46342685053）、#276（46527100840）、#278（46827675829）、#279（46929011572）で、DK Pluginsは接続タイムアウトまたは有効な本文・コンテンツリンクなしとして繰り返し取得できなかった。Source Checkの監視継続より手動参考リンクとして保持する方が適切と判断。
- 公開検索ではDK Pluginsのサイト活動を確認。DK-Doctorのニュースは2026-06-30付、プラグイン更新は2026-05-25付で掲載されている。サイト閉鎖とは判断しない。今回、GitHub Actionsから利用できる公式代替RSS/APIは確認できていない。
- Run #279のSource Healthは28/31 OK、PARTIAL 2、ERROR 1。Oniromancieは39成功／2失敗で、VX／VX Aceカテゴリページが各30秒のread timeout。Run #278では別のXPカテゴリページが1件timeout。失敗URLが固定されていないため、一時的な通信障害とみなし、再試行拡大・共通timeout延長は行わない。
- Project1 RPG Maker（中国語）はRun #279で1ページ目が30秒timeout。直前のRun #277/#278では取得できており、現時点では単発障害としてコード変更しない。
- PR #171の参考サイト一覧表示はRun #279で確認済み。Slack送信HTTP 200、一覧に「自動収集：×」と手動監視注記が表示された。
- 今回はPRブランチ上の設定・テスト・管理MDのみ。Archive、seen／seen_global、pending、PRE台帳、判定履歴、Notion、Slackデータは手動変更していない。Daily Report／Source Checkの手動実行もしていない。
- PR #173のClassification Audit Run #342（47058967172）はsuccess。`python -m unittest discover -s tools -p 'test_*.py' -v` を含む全stepがsuccessし、追加したDK Pluginsの回帰テストも実行対象。Squash merge後、main上のconfig.pyで既存URL維持とreference_only／automatic_collection／monitoring_enabled設定を確認済み。次回通常scheduled runで表示・監視対象除外を確認する。

---

## 最新確認（2026-12-02 JST・PR #150/#151整理）

- 最新main確認時点：`3ac5d38a6142c370cde0c5e9efcc2cd0c15eae1a`。PR #168はSquash merge済み（main反映SHA `cdc674e04bbea53e510b863efda944bb807dafd6`）、PR #169は重複のため未マージでクローズ済み。
- PR #150（古い管理MD更新）とPR #151（PRE-00552読み取り専用診断）を2026-12-02に未マージでクローズ。両PRともGitHubの `merged=false`／`merged_at=null` を確認。#151の `merge_commit_sha` フィールドには値があるが、マージ実績を示すものではない。ブランチは削除していない。
- PR #151の専用診断はRun #44087664074で実行され、job `diagnose` はsuccess。ログ上、PRE-00552はHTTP 200、`body_unverified`、本文229文字、`#ipsLayout_mainArea` 抽出。代替経路・Waybackを試行し、公開JSはHTTP 200／4,381 bytes、検出したfetch／XHR系API呼び出しは0件。
- 専用Artifact `pre-00552-body-diagnostic` は14日保存で作成されたが、2026-12-02時点でArtifacts一覧には存在せず、期限切れと判断。診断結果はActions job logで確認できた。
- 以前の記録にある「専用診断の実行証拠なし」「専用Artifactなし」は誤り。Run #44087664074が診断実行の証拠。Run #44087672710は別のClassification Auditである。
- PRE-00552は最新mainでユーザー判断によりpluginとしてresolved済み。診断Workflowを恒久的にmainへ取り込む必要性は低く、#151の変更は採用しない。
- #150の管理MDは2026-11-16時点の古い申し送りで、現在のmainに後続記録があるため採用しない。必要な最新情報はmainの管理MDへ本記録として反映。
- 今回はPR状態と管理MDのみ変更。ブランチ削除、Archive／seen／pending／PRE実データ、Notion、Slack、Daily Report／Notion Syncの手動実行は行っていない。

---

## 最新確認（2026-12-01 JST・PR #171マージ／PRE状態分離対応）

- PR [#171](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/pull/171) をSquash merge。merge commit：`2764e0d6a809dd5f29835acf13d8e9603a7db95b`。参考サイト一覧の「自動収集：○／×」表示をmainへ反映。
- PRE台帳では、Notion「済」による確認キュー完了と、分類内容の人手判定を区別する方針。Notion確認のみは `notion_checked_only`、明示的なユーザー判定は `human_decision_recorded` とする。
- PR #169の状態分離変更を最新main基準に再構成中。PR #168のPRE-00553〜00563の判定記録は、この変更の安全性確認後に別途反映する。
- 手動Daily Report、Slack送信、seen／pending／Archive／PRE／Notionデータの手動変更は行っていない。

---

## 最新確認（2026-11-30 JST・KageDesu参考サイト化と自動収集表示）

- PR [#170](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/pull/170) をSquash merge。merge commit：`7e3cf5b118e3e6747c8e7fe41d2d4500905d22f2`。
- Slackの「素材・プラグイン関連サイト一覧」に「自動収集：○／×」を追加する方針。ここでの自動収集は個別の素材・プラグイン情報を抽出する機能であり、ページ変化を検知するSource Checkとは区別する。
- 現在のreference_onlyサイト（KageDesu Workshop、GameDevMarket、Maker Devs、RPG Refuge、New RPG Project）は全て自動収集×。GameDevMarketはcollector実装ファイルが残っているが、現行 `data/sites/sites.json` では `collection=false`、`sources/registry.py` の有効SOURCESにも含まれないため×が正しい。Maker DevsもSITE台帳で `collection=false`。その他は有効collectorなし。
- PR [#171](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/pull/171) を作成済み・Open・未マージ。Classification Audit Run #337（46386045946）とCanonical Item model tests Run #8（46386045869）は両方success。構文検証・回帰テストもsuccess。
- DK Pluginsは引き続き別件として扱う。KageDesuの自動監視は停止済みだが、参考リンクと公開RSS URLは保持。Daily Report手動実行、Slack送信、seen／pending／Archive／PRE／Notion変更は行っていない。

---

## 最新確認（2026-11-30 JST・KageDesu Workshopを手動確認用参考サイトへ移行）

- main基準：`103675b3d3d56a23588bb9121180a36f1ac8a414`。PR #166でKageDesuの公開RSS fallbackを追加済みだが、通常Daily Report Run #275（2026-11-30 11:43 JST）ではトップページ・RSSともConnectTimeout。1回再試行後も取得できなかった。
- 直近の接続診断では、KageDesuとDK Pluginsの両方でDNS解決は成功する一方、複数のGitHub Actions実行環境・リージョンからTCP接続がタイムアウト。11月29日の通常Run #273ではSource Check 9/9成功しており、恒久的な閉鎖や常時拒否ではなく断続的な到達性問題と判断する。
- Source Checkは個別素材の自動収集ではなく、登録サイトのページ変化を検知する機能。KageDesuは公開RSS fallbackを設定しても通常実行で安定取得できず、監視対象として残すメリットより失敗ノイズの方が大きい。
- PR `fix/kagedesu-reference-only-20261130` でKageDesuを `reference_only=true`／`monitoring_enabled=false` に変更し、Slackの「素材・プラグイン関連サイト一覧」に手動確認用リンクとして残す。公開RSS URLは将来の再評価用に保持する。
- この変更はサイト自体を閉鎖扱いせず、URL・既存データ・seen状態は削除しない。Daily Reportの手動実行、Slack通知、seen／pending／Archive／PRE／Notionの変更は行っていない。PR CIと次回scheduled runでの表示確認は未完了。
- 次の対象はDK Plugins。KageDesuのPRを先にCI確認し、その後に独立した小さな変更として判断する。マージはユーザーの明示許可待ち。

---

## 最新確認（2026-11-25 JST・Reddit RSS停止PRマージ後）

- PR [#163](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/pull/163) をSquash merge。merge commit: `970f2b07dddd25242feaffd428bb5e448c1f9ac0`。
- `sources/registry.py` から `community_reddit` を除外。SITE-00008 Reddit r/RPGMakerは `source_site_status=active` を維持し、`collection=false`／`source_check=false`／`discovery=false`。
- 回帰テスト `test_reddit_rss_retirement_disables_automated_collection` を追加。PR CIは339 tests passed。
- Run #263（45580543789）はPRマージ前の実行であり、Reddit除外後の実地確認には使えない。マージ後の通常Daily Report実行はまだ確認できていない。手動Daily Reportは起動しない。
- Run #263のSource Checkは7/9 monitored、failed=2。KageDesu Workshop（`kdworkshop.net`）とDK Plugins（`dk-plugins.ru`）はどちらもconnect timeout=10秒、1回再試行後も失敗。HTTP 403等の拒否ではない。
- 2026-11-25の外部検索では両サイトの公開情報・プラグイン掲載が確認できた。KageDesuは11/20付近の投稿情報、DK Pluginsは2026-06-30のニュース等が検索インデックスに存在する。ただしGitHub Actionsからの到達性は別問題で、ブラウザ直接取得もタイムアウトした。サイト閉鎖とは判断しない。
- Source Checkの接続タイムアウトは現行コードで1回再試行済み。単純なtimeout延長や再試行増加は未実施。ネットワーク制約回避やアクセス制限回避はしない。
- PR #151の専用診断はRun #44087664074（job `diagnose`）で実行済み。Run #44087672710は別のClassification Audit。診断結果は2026-12-02の最新確認記録を参照。
- PR #150/#151はいずれも古いbase SHA `63df019c681f898db071b444fb8e608fa3f3e6de`。現mainへそのままマージしない。既存の判定・Archive・seen・pending・Notion・Slackデータは変更していない。

---

## 最新確認（2026-11-25 JST・Reddit RSS提供終了対応）

- Run #263（45580543789）で `https://www.reddit.com/r/RPGMaker/.rss` がHTTP 404。Reddit公式ヘルプはRSSサポートを2026-11-13に終了し、モデレーターを務めていないコミュニティのRSS利用には代替手段がないと明記している。
- Reddit r/RPGMaker（SITE-00008）はサイト自体を `active` のまま保持し、定期収集registryから `community_reddit` を除外。サイト台帳は `collection=false`／`source_check=false`／`discovery=false` とする。
- 既存PR #159は古いmainをbaseとしておりmergeable=falseだったため、最新main `51528f08917e9e22065cada4df9b92ec937329f2` から専用ブランチ `fix/reddit-rss-retired-20261125` を作り直した。registry／SITE台帳／回帰テスト／管理MD3点を対象とする。
- Reddit collectorの実装ファイル、既存Archive、seen／seen_global、pending、PRE台帳、判定履歴は削除・変更しない。Slack／Notionも変更しない。非公式RSS中継、未承認API、Cookie・proxy等による回避は採用しない。
- PRはCI確認後にレビューする。Daily Reportの手動実行・Slack通知なし。マージはユーザーの明示許可待ち。

---

## 最新確認（2026-11-25 JST・Comunidad ES next URL補正PR）

- 実際の作業開始時mainは `de8e99704664e48379aa940fc87763a67da3ae56`。申し送り記載の `6ca9bad...` の後、2026-11-25 04:16 UTCに定期実行由来の `Update report data` コミットが入っていた。
- Run #261（45545419969、2026-11-25 13:14 JST）のscheduled実行でも、診断ログにより失敗URLが `https://comunidad.rpgmaker.es/discussions?include=tags&page%5Blimit%5D=50&page%5Boffset%5D=50&sort=-lastPostedAt` と確認できた。2ページ目はHTTP 404、1ページ取得のPARTIAL、seenは57→57。`sources/community_rpgmaker_es.py` は診断ログ追加済みで、`links.next` をそのまま次ページURLに設定していた。`tools/test_community_rpgmaker_es.py` が既存テストの配置先。
- 専用ブランチ `fix/comunidad-es-next-api-url-20261125` で、同一origin・パス完全一致 `/discussions` の場合だけ `/api/discussions` に補正する関数を追加。クエリは保持し、別ホスト／別scheme／別port／想定外パス／既にAPIパスのURLは変更しない。
- 同じファイルのテストに、クエリ保持、異常URLを変更しないこと、補正後URLで2ページ目を取得することを追加。既存の404時部分取得テストは維持。
- 変更対象はcollector、専用テスト、管理MD3点のみ。seen／pending／Archive／PRE台帳・判定履歴／Notion／Slackデータは変更しない。Daily Reportの手動実行・Slack通知も行わない。
- PR [#161](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/pull/161) を作成済み・Open・未マージ。GitHub ActionsのClassification AuditはRun #45550830855（head `2a45658c63c5b2f73786f1dc39adcc486d0ffd86`）でsuccess。unittest、PRE監査、レビューコーパス正規化、Classification Auditの全ステップがsuccess。実際の `/api/discussions?...offset=50` の取得成功も未確認であり、次回の通常scheduled runで検証する。
- 未マージPRは #159（Reddit）、#151（PRE-00552診断）、#150（管理MD）。#159はbase SHAが現mainより古く、今回のPRとは分離して扱う。

---
## 最新確認（2026-11-25 JST・Comunidad RPG Maker ESのページ送り診断）

- main確認時点：`431f9f02e1a141699992939cb056c895fb6480cf`。Run #259（45477270019）のログで、APIの1ページ目取得後に `links.next` の2ページ目がHTTP 404。コード／テスト上、Flarumの標準形式 `page[offset]=50` が返るケースを確認。
- 原因の確定に必要な実URLは、既存ログでは出力されていない。次回の通常実行で失敗したページURLを記録する診断PRを作成。応答本文はログに出さない。
- PRは未マージ。次回定期実行で診断ログが得られるまで、ページサイズ変更や収集停止などの修正は行わない。
- Daily Reportの手動実行、Slack通知、seen／pending／Archive／PRE／Notionの変更なし。既存PR #159はOpen・未マージで、現在のmainより古いbaseから作成されているため、別途最新mainとの整合が必要。

---

## 最新申し送り（2026-11-21 JST・RPG Maker Networkの自動取得停止）

- PR [#156](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/pull/156)（RPG Maker SU）とPR [#157](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/pull/157)（RM Planet）はマージ済み。
- RPG Maker Network（SITE-00035）は通常収集Run #250（2026-11-20 02:21 UTC）とRun #251（2026-11-20 17:44 UTC）の両方で、`https://rpgmaker.net/resources/` がHTTP 403。collectorはHTML取得段階で失敗し、ページ解析には到達していない。
- サイトの状態は断定しない。2026-06-02に復旧したというコミュニティ投稿がある一方、2026-11月の第三者稼働確認はオフラインとするものがあり、Cloudflare Radarには2026-09-30発行の有効期間中証明書が記録されている。いずれもGitHub Actionsからの取得可否を説明する決定的証拠ではない。
- 正規の代替RSS/APIおよびActionsから許可された取得経路は未確認。HTTP 403の回避は行わず、SITE-00035は`active`のままcollector registryから除外し、collection/source_check/discoveryをfalseにする。手動確認対象として保持。
- 変更PR `fix/rpgmaker-network-manual-only-20261121` は独立PRとしてレビューする。Classification Audit等のCI成功を確認してから、マージはユーザーの明示許可を得る。
- seen／pending／Archive／PRE台帳・判定履歴／Slack／Notionは変更しない。Daily Reportの手動実行・Slack通知も行わない。

---

## 最新申し送り（2026-11-21 JST・RM Planetの自動取得停止）

- PR [#156](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/pull/156) を2026-11-21にマージ。mainのmerge commit：`6821a58751bcf72e58116d35343096e0a2f929cc`。RPG Maker SUはサイト状態activeのまま、collection/source_check/discovery=falseとして手動確認対象。
- RM Planetは通常収集Run #250・#251でRSS取得がHTTP 403。サイトは活動中であり閉鎖ではない。正規の代替RSS/API・Actionsから許可された取得経路は未確認。アクセス制限の回避は行わない。
- 今回の変更PR `fix/rmplanet-manual-only-20261121` はRM Planet（SITE-00032）の自動収集を停止する独立PR。collector registryから除外し、サイト状態activeを維持したままcollection/source_check/discovery=falseにする。
- コード・設定変更後にClassification Audit等のCIを確認する。PRは未マージのままレビューし、マージはユーザーの明示許可を得る。
- seen／pending／Archive／PRE台帳・判定履歴／Slack／Notionは変更しない。Daily Reportの手動実行・Slack通知も行わない。

---

## 最新確認（2026-11-19 JST・Slack通知漏れ／seen保存漏れの修正PR）

- 定期実行Run #245（2026-11-18 11:55 JST）はworkflow success／Slack webhook HTTP 200。ただしSource Healthは29 OK／1 PARTIAL／5 ERROR。Slack送信成功は全情報源の取得成功を意味しない。
- Archiveに保存された `resource_intent=resource_candidate` かつ `classification_status=needs_review` の38件（Reddit 20、RPG Maker Guild 18）が、PRE分類確認キューにもSlack通常レポートにも表示されず、Webhook成功後にpendingから消える経路を確認。Run #245のGuild新着MZero3DもArchiveには存在するがSlack本文に出ていなかった。
- PR [#152](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/pull/152) を2026-11-19 12:40 JSTにmainへsquash merge。merge commit：`1d918b6c90de7be8a8b3c97b7e91dbf8f25076eb`。素材候補（分類確認中）の専用欄を追加し、他のneeds_review項目の従来動作は維持。回帰テスト2件を追加。Classification Audit Run #289 success。次回定期実行での実地表示は未確認。
- Reddit collectorの既読ファイル `seen.json` がworkflowの `git add 'seen_*.json'` に一致せず、commitされていないことを確認。PR [#153](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/pull/153) を2026-11-19 12:40 JSTにmainへsquash merge。merge commit：`4281860a6fe529f6033142813edbfa80f598a90f`。workflowに `git add seen.json` を追加。Classification Audit Run #290 success。次回定期実行での実際のcommitは未確認。
- PR [#154](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/pull/154) の申し送りMD更新も2026-11-19 12:41 JSTにsquash merge。merge commit：`fe52ce664b87e84106d38296dc607e435a012959`。PR #150（管理MD更新）・#151（PRE-00552 read-only診断）は別PRとしてopen・未マージ。PR #151のRun #44087672710はClassification Auditでsuccessだが、診断本体の実行結果ではない。診断workflowのrun／artifactは別途特定が必要。
- 今回、PRE台帳・判定履歴・Archive・seen／pending実データ・Notion・Slackは変更していない。Daily Reportの手動／定期workflowも起動していない。PR CIのClassification Auditは実行済み。

最終確認日：2026-11-19（JST）

今回のmain反映：PR #152／#153／#154をマージ済み。merge commitは上記参照。Daily Reportの次回実行・Slack表示・seen.json commitによる実運用確認は未完了。
---

## 最新確認（2026-11-15 JST・PR #148マージ／PRE状態の併存調査）

- PR [#148](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/pull/148)「Record PRE-00504 as reference material」をmainへマージ。merge commit：`93c1b92a6e9ff925bbbc9aac33fe6557a4a07dbb`。
- `data/review/classification_review.json` のPRE台帳は552件、`review_decisions.json` は328件。台帳上の `status=resolved` は552件すべて。`classification_status=needs_review` は548件、`reviewed` は4件。
- PRE-00504は `tags` に「参考資料」を追加し、音響技術・編曲・音楽理論等の学習資料として保持するユーザー判断を `review_note` に記録。`decision=not_applicable`、`status=resolved`、`classification_status=needs_review`、自動判定の `resolution_method`／`resolution_evidence` は維持。PR #148はこの1ファイルのみ変更。
- 状態併存の原因をmainのコードで確認。`status` はPRE確認キュー上の解決状態、`classification_status` はItemの自動詳細分類の確信度／人手確認要否を表す別フィールド。
- `review_queue.py` の自動事前確認は、ページ404/410・明示的削除表示・配布物のない明確な素材募集等を確定した場合、`status`／`decision`／`resolved_at`／`review_note` を更新するが、`classification_status` は変更しない。
- `tools/apply_review_decisions.py` の人手判定取込も、`status`／`decision`／`resolved_at`／`review_note` の更新に限定し、`classification_status` は変更しない。`tools/sync_notion_review.py` もNotion「済」をGitHubの `status=resolved` に反映するが、`classification_status` は変更しない。
- よって `resolved` と `needs_review` の併存は、現行実装上は別の意味を持つフィールドが独立して更新されるために発生する。PRE確認キューからは解決済みでも、自動分類確信度の履歴値は `needs_review` のまま残る。現時点でデータ破損とは断定しない。
- 今回は読み取り調査と管理MD更新のみ。コード、PRE台帳、判定履歴、Archive、Notion、Slack、Actions実行状態は変更していない。全552件のNotion同期状態も再確認していない。

最終確認日：2026-11-15（JST）
---

## 最新確認（2026-11-14 JST・PRE-00504再確認／分類点検）

- データ確認時のmain基準コミット：`f9718650074ec9b93831a009cf15f796cff378bb`（この後、管理MD3点の更新コミットを追加）。PRE台帳552件、判定履歴328件。未マージPR 0件。
- Auto-screen監査：2026-11-14 05:55 JST、4件を検査、自動解決0件。PRE-00549〜00552はすべて人手判定が台帳・判定履歴に記録済み。Notionの該当4ページも「済」を確認した前回照合結果を引き継ぐが、全件同期は未確認。
- PRE-00504を再確認。元投稿は現在も閲覧でき、本文には音響技術・編曲・音楽理論・楽器演奏レッスンの書籍／記事を集めた大規模パックと明記。元投稿の配布リンクはYandex Diskへ転送されるが、今回の閲覧環境では取得できず、現在の配布可否は未確認。
- PRE-00504はRPG Maker向けの音楽素材そのものではない。一方、音楽制作の学習資料・技術参考資料としての可能性がある。過去のユーザー注記も「チュートリアル等の開発資料の可能性があり、除外根拠不足」としている。現行台帳は自動判定 `not_applicable` のままなので、人手で再判定するまで自動判定を正解扱いしない。
- PRE-00504のGitHub台帳／Archive／判定履歴／Notionは変更していない。コード・workflow・Slackも変更・実行なし。GitHub Actionsの最新run一覧は今回取得できず、監査JSONの記録と実行成功は区別する。
- 今回は管理MD3点のみ更新。次の判断事項はPRE-00504を「開発情報（technical_reference／tutorial候補）」として残すか、RPG Makerとの関連性不足で対象外とするかの人手確認。

最終確認日：2026-11-14（JST）
---

## 最新確認（2026-11-13 JST・Classification Audit起動条件確認）

- PR #147のClassification Audit Run #43353057499（PR head `a84f384`）はsuccess。auditジョブの全ステップが成功。
- mainの `.github/workflows/classification-audit.yml` は `workflow_dispatch` と `pull_request`（main向けPR）のみ。schedule／pushトリガーはない。
- PR #147マージ後のmainで自動再実行されないのは現行workflow設定どおり。mainでの手動実行は未実施。
- 最新管理MD commit：`a74a5cc`。open PR：0件。
- 今回はworkflow、コード、PRE台帳、Archive、判定履歴、seen／pending、Notionの実データ変更なし。

最終確認日：2026-11-13（JST）
---

## 最新確認（2026-11-13 JST・PREレビュー／Archive preview確認）

- PRE台帳：550件（resolved 548／open 2：PRE-00549、PRE-00550）。PRE-00549・00550ともReddit HTTP 403で本文未取得のためkeep_open。Notionでは該当2ページの存在、URL一致、確認状態「未確認」を直接確認。Notion全550件の同期は未確認。
- PRE-00543：read-only previewの検証条件を、2026-09〜11 Archive全4,216件、PRE台帳、review_decisions、manifestに対して照合。PRE ID／internal_id各1件、URL一致、ledger resolved/confirmed、decision confirmed、expected値一致。結果相当は `ready_for_review`、変更候補4項目。重複・競合なし。
- PRE-00543の検証は読み取りのみ。Archive実データ、PRE台帳、判定履歴、seen／pending、Notionは変更していない。GitHub上の `tools/preview_archive_patches.py` を実行したものではなく、同ツールの照合ロジックに沿ったデータ検証。CLI実行成功とは区別する。
- PRE-00549／00550は本文・配布先の確認ができていないためopenを維持。タイトルだけでnot_applicableにしない。
- PR #147はmainへマージ済み。Classification Auditのmain上最新runは別途読み取り確認が必要。手動dispatchなし。

最終確認日：2026-11-13（JST）
---

## 最新確認（2026-11-13 JST・PR #143マージ後）

- PR [#143](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/pull/143) は2026-11-13 18:50 JSTにmerged。merge commit：`b578d3aaa2c0bbe7096dca18339d6adccc08100d`。
- PR #143後のコード／監査データ確認点：`c7b50e515b07598286160807d07f63b38926f7b6`。PR merge commitから後続の監査記録更新が1件入り、base `c2d30d1` から4コミット先行。その後、管理MD更新commit `5ba238c`、`dda7e18`、`d7ad2db` がmainに追加。
- 追加されたpending-release判定は、明示的な将来配布表現＋識別可能な素材種別＋現行成果物／利用可能な商品ページ／配布先候補なし、の条件を満たす場合だけ除外する。一般的な制作進捗表現だけでは除外しない。
- 現行版、到達可能な個別ストア商品ページ、確認不能・不確実な配布リンクは保護。ストアトップページのみでは商品ページ扱いしない。
- PR CI：Auto-screen triage Run #43401436999 success（構文検証＋55テスト）、Classification Audit Run #43401436863 success（全工程）。
- merge後のmain監査記録（commit `c7b50e5`）：2件確認、auto-resolved 0件。Reddit HTTP 403等の取得不能項目は未確認として保持。監査JSONの更新のみで、PRE判定の自動解決はなし。
- 今回の確認範囲ではPRE台帳／review_decisions／Archive／seen／pending／Notionの変更なし。mainでの手動workflow dispatchなし。

### 次の作業
- PRE-00543のread-only previewを確認。Archive実反映は明示許可待ち。
- PRE-00549・00550のopen理由とNotion同期を確認。
- main上のClassification Audit再実行は必要性を判断し、dispatch前に許可を確認。

最終確認日：2026-11-13（JST）
---

## 最新確認（2026-11-13 JST・PR #147マージ後）

- main HEAD：`607495f331023b3084838c0ec90e9ba293407a96`。
- PR #147はマージ済み。月別Archive `20??-??.json` のみをClassification Audit対象にし、metadata JSONを除外する修正と回帰テストをmainで確認。
- PR #147のCI Run #43353057499は全工程success。mainでの再実行は未確認。
- PR #144、#146、#145、#147はマージ済み。
- PRE台帳550件（resolved 548／open 2：PRE-00549、PRE-00550）、判定記録324件。Archive 4,216件（9月1,862／10月2,255／11月99）。Pending 0件、Global seen 4,494件（前回確認値）。
- PRE-00543は読み取り照合で提案差分の前提一致を確認したが、実際のpreview CLI実行・Archive反映は未実施。
- Notionの最新直接確認は2026-11-10の546件。550件同期は未確認。
- Archive／PRE台帳／判定履歴／seen／pending／Notionに今回変更なし。

最終確認日：2026-11-13（JST）

---




## 最新確認（2026-11-12 JST・PR #146マージ後）

**この節を現在の状態の正とする。**

- main HEAD：`c22580f05a17caa5aa9e2a33c2f42021d36858be`（PR #146のmerge commit）。PR [#146](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/pull/146) はマージ済み。
- mainには読み取り専用のPRE-to-Archive patch previewが反映済み。manifestの明示patch候補をPRE ID／internal_id／URL／expected before values等で照合し、条件不一致・重複・競合時は停止する。既に指定値と一致する場合は `already_matches` として冪等に扱う。
- PRE-00543を使った実データ検証テストを含むテスト工程は成功。PR #146のworkflow全体では、既存のClassification Auditが `source_status_overrides.json` の形式不整合で失敗しており、テスト工程成功とは区別する。
- この機能はread-only previewのみ。Archiveへの書き込み・applyは実装していない。PRE-00543のArchive実データ、Archive全体、PRE台帳、判定履歴、seen／pending、Notionは未変更。
- Archive監査：2026-09〜11で4,211件、PRE ID付き550レコード／549種類。PRE-00526の同一internal_id重複1組。分類フィールド差は32 PRE ID。一括コピー・自動統合はしない。
- 個別保留：PRE-00540はproject表現がschema v8未定義。PRE-00460はaudio→sound正規化候補。PRE-00546はgraphic・tags候補。PRE-00543は開発情報／runtime_player候補で、read-only preview manifestに明示patch案を登録済み。
- PR #145（監査・設計文書）は別ブランチでopen・未マージ。PR #143もopen・未マージ。PR #145の最新差分確認後、マージ可否を判断する。

最終確認日：2026-11-12（JST）

---

## 最新確認（2026-11-12 JST・PR #144マージ後／Archive監査）

- main HEAD：`f9b7e9f082b80afbb0424819112d645e00fe4e27`。PR [#144](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/pull/144) は2026-11-12 13:20 JSTにmerged。schema v8がmainへ反映済み。
- PR #144のCanonical Item model testsは41件成功、Engine Backfill Audit成功（previewのみ）。Classification Auditは既存の `source_status_overrides.json` 形式不整合で失敗。PR #143は別件で未変更。
- PRE台帳549件（resolved 548／open 1）、判定記録324件。
- 2026-09〜11 Archiveは計4,211件。PRE ID付き550レコード／549種類。PRE-00526の同一internal_id重複が1組。PRE IDの台帳不一致0、resolved台帳項目のArchive未対応0。
- 台帳側に該当フィールドがある場合のArchiveとの差は32 PRE ID（category 31、asset_type 6、content_type 2、tags 2）。Rpg2S ITの28件は情報源固有categoryと一般化categoryの違いが中心で、一括コピーは不適切。
- 個別注意：PRE-00460（audio→sound正規化候補）、PRE-00540（project表現がschema v8未定義）、PRE-00543（開発情報／runtime_player候補）、PRE-00546（graphic・tags候補）。PRE-00526は重複を保持し、自動削除しない。
- 詳細監査と反映設計は `docs/pre-archive-reconciliation-audit.md`。読み取りのみで、Archive／PRE台帳／判定履歴／seen／pending／Notionは未変更。実反映は未実施。

最終確認日：2026-11-12（JST）

---

## 最新確認（2026-11-12 JST・作業ブランチ）

- main HEAD：`9fc1c9671d16228ed44bc42f692acf97d8c28772`。PRE台帳549件（resolved 548／open 1）、判定記録324件、11月Archive94件。
- 正規Itemモデルv8の実装ブランチ：`feature/canonical-item-model-v8`。PR [#144](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/pull/144)、1コミット・12ファイル変更、open・未マージ。
- schema v8で `development_info` と `development_info_type` を導入。Tipsの既存category文字列を保持しつつ、新規正規化時は開発情報として分類する。開発情報の `asset_type` はnull。
- 対応コード：Item正規化、開発情報のasset分類除外、Slack表示グループ、DeviantArt固有metadataの `collector_metadata.deviantart` 化。旧ArchiveのDeviantArtフラット項目はSlack表示側で後方互換を維持。
- CI：Canonical Item model testsは構文検証＋41テスト成功。Engine Backfill Audit成功（プレビューのみ）。Classification Auditは既存の `source_status_overrides.json` 形式不整合で最終監査失敗。今回のPR変更による失敗ではない。
- PR #143は独立してopen。PR #144も未マージ。どちらもマージ許可なし。
- Archive／PRE台帳／判定履歴／seen／pending／Notionのデータ変更なし。Workflow手動実行なし。Notionの最新同期は未確認。

最終確認日：2026-11-12（JST）

## 最新確認（2026-11-11 午後 JST・main）

- PRE-00547：ユーザー判断で `not_applicable`。自作作品・企画の案内で、Coming Soonのため現時点では配布素材なし。将来実際の配布が始まれば再評価可能。
- PRE-00548：ユーザー判断で `plugin`。プラグイン素材として登録。
- 上記2件を `data/review/classification_review.json` と `data/review/review_decisions.json` に記録。PRE台帳548件すべてresolved、open 0件。判定記録324件。コミット：台帳 `cab81358`、判定記録 `3b024043`。
- Notionは11/10時点で546件すべて「済」を直接確認済み。今回のPRE-00547・00548のNotion同期は未確認。同期Workflowの手動実行はしていない。
- Auto-screen監査（11/11 05:54 JST）は2件を検査し、自動解決0件。PRE-00547はReddit HTTP 403で本文取得不可、PRE-00548はRPG Maker UnionのSPAでHTTP 200ながら本文ノードがなくmeta descriptionのみ（body_unverified）。いずれも安全側にkeep_openとしていた。今回の解決はユーザーによる内容確認に基づく。
- 情報源の読み取り再点検：RPG Maker SUは現在ページを閲覧可能。プラグイン板は143スレッド・8ページで2026年9月の投稿を確認、素材板は37スレッドで新しい投稿は2025年11月。RM Planetは運営者の2026年10月報告で活動継続・プラグイン投稿を確認したが、登録RSS URLの取得は未確認。RPG Maker Networkは現在のWeb確認でトップが520、/resources/が403となり、稼働状況は未確定。Comunidad RPG Maker ESは現在も投稿があり、Flarum API方式は妥当だが2ページ目404によるPARTIALが残る。Project1（rpg.blue）のMZ板は現在も投稿があり、プラグイン等を確認。Steam Workshopは現在閲覧可能で377件、Resources 77件を表示。既存collectorはPlugins／Tilesets／Music／Sound Effects／Packの5種を検索し、Animation・Character Sets・Icons等は検索対象外。
- 上記の外部確認はWeb閲覧による現状確認であり、GitHub Actions実行環境からの到達性や最新のSource Health結果を直接証明するものではない。サイトコード・collector・Source Check設定・収集状態は変更していない。
- 今回はPRE台帳・判定記録の更新と読み取り調査のみ。workflow手動実行、情報源の停止・再開、コード変更なし。

最終確認日：2026-11-11（JST）

# PROJECT_STATUS.md

## 最新確認（2026-11-11 JST・main）

**この節を現在の状態の正とする。** 以下の過去節は当時の履歴。

- 最新データ更新コミット：`f9504d8004fa6a0e4badad4e30dc32df91128b98`（11/11 10:17 JST、`Update report data`）。この後の管理MD更新もmainへ反映済み。未マージPR：0件。
- PRE台帳：548件（resolved 546／open 2、PRE-00547・00548がopen）。判定記録322件。今回、PRE判断は変更していない。
- Notion：最後に実データを直接確認した11/10時点では546件すべて「済」。その後追加されたPRE-00547・00548の同期状態は未確認。Notionが548件に同期済みとは扱わない。
- 最新データ：`pending_items.json` 0件、`seen_global.json` 4,480件、11月Archive 85件。RMRKの既読ファイル `seen_rmrk.json` は1,575件を保持。
- RMRK整理はcommit `3609fd5042a1f76eb727684c0734e468dfb176bf` で完了済み。Pendingの旧RMRK951件を除外し、ほかのPending項目もなかった。SITE-00034は `source_site_status: closed`／`collection: false`。collector registryにもRMRKは登録されていない。
- 2026-10 Archiveは2,255件、そのうちRMRKは1,571件。月別Archive本体は保持し、`data/archive/source_status_overrides.json` に1,571件の `internal_id` と `source_site_status: closed` を登録。ID重複なし、10月ArchiveのRMRK全件と一致（漏れ・余分なし）。うち671件は旧 `SITE-UNREGISTERED` だがID対応表で識別できる。
- 閉鎖状態は素材分類用 `tags` ではなく、独立した `source_site_status` として管理する。これは情報源サイトの状態であり、各素材のリンク先が利用可能か、ライセンスが有効かを意味しない。Item schemaと `docs/OPERATIONS.md` に定義済み。
- 今回の確認ではデータ・コード・PRE台帳・Archive・seen・Notionを変更していない。Workflowの手動実行もしていない。RMRK整理後のmainを読み取り照合した。

最終確認日：2026-11-11（JST）

## 過去の確認記録（2026-11-10 JST・main）

以下は2026-11-10時点の確認結果。現在の状態は冒頭の2026-11-11節を参照。

- 今回のRMRK整理データコミット：`3609fd5042a1f76eb727684c0734e468dfb176bf`（2026-11-10）。Pendingと情報源マスター、Archive閉鎖ステータスの対応表、Item schema、運用説明を更新。未マージPR：0件。管理MD更新後のmainは最新コミットを参照。
- PRE台帳 `data/review/classification_review.json`：546件、resolved 546件／open 0件。判定記録 `data/review/review_decisions.json`：322件。今回、PRE判断・台帳は変更なし。
- Notion PRE確認台帳：546件、確認状態「済」546件／「未確認」0件。PRE-00539・00541・00543・00546もすべて「済」。Notion同期Run #138（11/10 13:08 JST、schedule）はsuccess、ページ更新・新規作成とも0件。Notion実データを直接照合済み。Run #137（08:28 JST、workflow_run）もsuccess。手動Workflow実行はしていない。
- Auto-screen Run #56（11/10 08:28 JST、schedule）はsuccess。構文検証・安全性／リンク判定テスト61件すべて成功。open項目0件のため `scanned_item_count: 0`／`auto_resolved_count: 0`。予定cron `25 14 * * *`（23:25 JST）に対して約9時間遅れて起動。次回cron（11/10 23:25 JST）は今回確認時点（13:41 JST）では未到来。設定は変更せず観察継続。
- RPG Maker Daily Report Run #228（11/10 04:44 JST）と#229（11/10 12:36 JST）はどちらもschedule／success、Slack HTTP 200。#228はArchive +4（合計77）、Global seen +4（4472）、pending 975→961（14件選択）。#229はArchive +1（合計78）、Global seen 4472→4473、pending 962→951（11件選択）。#229の新着はRedditのゲーム紹介1件で、Slackにも掲載された。
- 収集元ヘルスは#228のOK 28/35・PARTIAL 3・ERROR 4から、#229ではOK 30/35・PARTIAL 1・ERROR 4へ改善。#229時点のERRORはcommunity_rpgmaker_su、community_rpgmaker_cn（403）、community_rmplanet（RSS解析エラー）、community_rpgmaker_net（403）。community_rpgmaker_esはページネーション404を含むPARTIAL。HTTP 403や取得失敗をコンテンツ消失とは判断しない。
- RMRK整理完了：`pending_items.json` は951件すべてRMRK由来だったため、RMRK951件を除外し現在0件。ほかの収集元のPending項目はなかった。`seen_rmrk.json` は削除・リセットしていない。RMRKは既に定期収集対象外（SITEマスター `collection:false`）で、新規収集は行われない。
- Archiveは削除せず保持。`data/archive/2026-10.json` は2,255件で、そのうちRMRK由来1,571件。月別Archive本体はそのままにし、`data/archive/source_status_overrides.json` に1,571件すべての `internal_id` と `source_site_status:"closed"` を記録した。1,571 IDは重複なし。古い671件は `SITE-UNREGISTERED` のため、ID単位の対応表で閉鎖タグを適用できるようにした。RMRKのSITEマスターも `source_site_status:"closed"` に変更。これは情報源サイトの状態であり、各素材の利用可能性・ライセンスを示すものではない。
- `data/schema/item_schema.json` に任意の `source_site_status`（active／transition／closed）を追加し、`docs/OPERATIONS.md` に対応表の適用方法を記録。Archive内の素材分類・タイトル・URL・PRE判定、Archive index、seenファイルは変更していない。コード変更・Workflow実行・Slack投稿なし。
- PRE-00539・00541・00543・00546のユーザー判断は既存記録のまま。追加判定なし。
- PR #139/#83は2026-11-09に差分確認後クローズ済み（未マージ、ブランチ削除なし）。現在open PRなし。
- 「開発情報」カテゴリーの既存構造調査は完了。正規データモデル、PRE判断をArchiveへ反映する方法、Slack表示・検索メタデータとの整合は未決定。コード変更・Archive修正はまだ行わない。
- 公開検索サイトは別プロジェクト・別チャットで構築中。サイト側の技術をWordPressと決めつけず、BOT側では既存データの互換性を確認する。サイト実装そのものは扱わない。
- 今回はユーザーの明示指示に基づき、PendingのRMRK951件を除外し、Archive用の閉鎖ステータス対応表を追加。PRE台帳・判定記録・月別Archive本体・archive_index・seenを変更していない。コード変更・Workflow実行はなし。

最終確認日：2026-11-10（JST）

## 過去の確認記録（2026-11-08 JST・main）

以下は2026-11-08時点の履歴。現在の状態は冒頭の2026-11-09節を参照する。

- 対象は `dr-kuronekoGC/rpgmaker-daily-report` のBOTのみ。Webサイト `kuroneko-tavern` は別プロジェクト。
- 2026-11-08のmain確認時点でPRE-00546まで反映。PRE台帳は546件、resolved 538件／open 8件（PRE-00539〜PRE-00546）。この後、2026-11-09にPRE-00540等のユーザー確認・追加調査結果を反映した。
- Auto-screenの2026-11-08実行では、PRE-00539・PRE-00540のRPG Maker Unionページ取得が `SSLError` で失敗し、両方とも `keep_open`。本文がないと判断したわけではなく、未解決のまま維持。
- PRE-00539（RPG Maker Union、スレッドID 2625）をユーザーのブラウザで追加調査。通常HTMLには本文がなく、ページのXHR JSONを取得する方法を確認。`fetch(location.href, {headers: {'X-Requested-With': 'XMLHttpRequest'}})` で `data.messages` と `data.uploadedFiles` を取得できた。
- PRE-00539のメッセージ4件を確認。最初の投稿は `Villa_MapLightAndShadow.js` の添付のみ。後続投稿では、変数を使って影を生成し、角度・透明度・色調などを制御できるとの説明がある。ただし説明者自身が詳細未確認と述べており、仕様確定ではない。
- 同スレッドではグリッドずれ、画面スクロールに対する光の座標ずれの報告がある。利用者の比較対象としてTausiLighting、QJ-Lighting V3.0.6への言及があるが、互換性・優劣の検証結果ではない。
- ユーザーはRPG Maker Unionに登録済み。添付ファイルの直接URLでは登録ユーザー限定メッセージが表示されたが、登録後、元スレッド内の添付リンクをクリックするとダウンロード画面へ進むことを確認。**ファイル本体の保存・内容確認はまだ未確認**。
- 添付ファイルIDは63505。ファイル名は `Villa_MapLightAndShadow.js`。添付画像ID 63827も確認済み。画像URL・ファイルの詳細は必要に応じてスレッドJSONの `uploadedFiles` を参照する。
- 現時点で分かったのはプラグインの概要と利用者報告まで。対応エンジン、正確な機能、プラグインコマンド、ライセンス・再配布条件は未確認。ユーザー判断により、今回はファイル本体のダウンロード・コード解析には進まず、情報収集方法の確認までで終了。
- 投稿にはグリッドずれ・画面スクロール時の光の座標ずれという実用上の不具合報告があり、投稿者も解決できていない。このため現時点で素材としての採用は見送り。ただし環境固有の可能性もあるため、プラグイン自体が恒久的に使用不能とは断定しない。修正報告等があれば再評価可能。
- PRE-00539は情報収集方法の確認まで完了したが、素材の実用性・仕様は未確定のためopen/未解決のまま維持する。
- 今回の調査ではコード、PRE台帳、判定記録、既読状態、pending、archive、Slack通知、Notionレコードを変更していない。管理ファイルのみ更新。

最終確認日：2026-11-07（JST）

## 過去の確認記録（2026-11-07 JST・main）

以下は2026-11-07時点の履歴。現在の状態は冒頭の最新確認節を参照する。

- 対象リポジトリ：`dr-kuronekoGC/rpgmaker-daily-report`。Webサイト `kuroneko-tavern` は別プロジェクトであり、このBOTの作業対象に含めない。
- 確認時のmain最新コミット：`4eb4ff68e8e1306691bee9f0aea417755925395f`（2026-11-06 16:45 UTC、`Update report data`）。直近のコミットは通常のレポートデータ更新。main上の管理ファイル3点を確認した。
- PRE台帳 `data/review/classification_review.json`：544件、resolved 538件、open 6件。未確認はPRE-00539〜PRE-00544（2026-11-07時点）。
- 判定入力 `data/review/review_decisions.json`：314件。末尾にはPRE-00527〜PRE-00538のユーザー判定が記録されている。既存判定を二重登録しない。
- Notion PRE確認台帳：2026-11-07の再集計で544件。PRE-00001〜PRE-00544が重複なく存在し、URL空欄なし。確認状態は「済」538件（PRE-00001〜PRE-00538）、「未確認」6件（PRE-00539〜PRE-00544）。GitHubのclassification_review.json（544件、resolved 538／open 6）と件数・番号範囲・状態が一致。以前の413件という集計は古い結果であり、131件の同期漏れとは判断しない。
- ユーザー確認：`NOTION_DATABASE_ID` はGitHub Actions Secretsに登録済みとのこと。Secretsの値は閲覧できないため、`NOTION_API_KEY` の登録・有効性と、ActionsからのNotion API実アクセスは未確認。過去の「両Secretsが空」という記録は2026-10-28当時の状態であり、現在の状態を示さない。
- Notion同期workflow `.github/workflows/notion-pre-review-sync.yml` は2時間ごと、手動実行、および関連監査workflow完了後に起動する設定。同期スクリプトはGitHub台帳を基準にNotionの不足ページを作成し、Notionの「済」をGitHubのresolvedへ反映する。2026-11-07の再集計ではNotionとGitHubのPRE番号・件数・状態が一致しているため、追加同期は不要。どのActions実行で現在の一致状態になったかという実行ログの追跡のみ未確認。今回、workflowの新規実行は行っていない。
- open PR：#139（管理ファイル更新、head `docs/handoff-refresh-20261028`、base mainから29コミット遅れ）と #83（判定記録）。PR #139の内容は2026-10-28時点の古い状態で、Secrets未設定など現在と異なる記述がある。未マージPRの内容をmainへ反映済みと扱わない。どちらも今回マージしていない。
- Auto-screen：Run #51（42355888989）・#52（42356724457）・#53（42357110004）はsuccess。#53では構文検証・60テスト成功、未確認6件を検査し、PRE-00539/00540はHTTP 200だが本文未取得、PRE-00541〜00544はReddit HTTP 403。6件すべてkeep_open、自動解決0件。#53で監査ログにJavaScriptのscript asset URLを記録する診断を追加し、PRE台帳は544件（resolved 538／open 6）のまま。RPG Maker Unionの2ページともHTMLは約34KB、`div#app`のみで本文ノードなし。script URLは `https://rpgmakerunion.ru/dist/js/main.e2fa8446.js` とlegacy bundle `https://rpgmakerunion.ru/dist/js/main-legacy.2a16b241.js`、ほかprism.js。クライアント側JavaScriptで本文を描画するSPA構造と判断。bundleの取得・解析は未完了。workflowは毎日23:25 JST（14:25 UTC）のschedule設定済みだが、scheduleイベント初回実行は未確認。
- 今回は診断用コード・回帰テストを追加し、Auto-screen #53をpush起動で実行。監査ログのみ更新。PRE台帳（544件、538 resolved／6 open）、判定入力、収集履歴、既読状態、pending、アーカイブ、Slack通知、Notionレコードは変更していない。


最終確認日：2026-10-28（JST）

## 最新確認（2026-10-28）
- mainの最新確認ではPR #138までマージ済み。PRE台帳は531件中523件解決済み、8件未確認（PRE-00524〜PRE-00531）。
- ユーザー確認の9件（PRE-00425、00430、00431、00433、00455、00471、00481、00491、00507）は、`data/review/review_decisions.json` に記録され、`data/review/classification_review.json` でも全件 `resolved`。PR #137で依頼表現の検出と回帰テストを追加済み。
- Classification Audit Run [40609149323](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/actions/runs/40609149323) は成功（292 tests）。通常収集Run [40609352093](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/actions/runs/40609352093) はsuccess。ただしPR #137後のAuto-screen Run [40609231407](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/actions/runs/40609231407) は判定テストまで成功したが、Commit high-confidence resolutions stepで失敗。失敗理由の詳細ログは未確認。
- NotionにはPRE-00524〜PRE-00531の8件を未確認として個別追加した記録があるが、一括件数照合は未完了。Notion同期Run [40658009044](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/actions/runs/40658009044) はsuccess表示でも、同期実行・Secrets設定の有効性はログで再確認する。
- サウンド／グラフィックの検索メタデータはPR #135で実装済み。WordPress側の検索UIは未実装。


分類改善：PR #137（2026-10-28マージ）で、本文に含まれる明示的な依頼表現を検出し、グラフィック／音楽カテゴリに掲載された依頼投稿の誤分類を抑える回帰テストを追加。汎用的な「resource pack」「released」「free to use」だけでは配布済みと断定せず、具体的なダウンロード根拠と区別する。Classification Audit Run [40609149323](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/actions/runs/40609149323) は292テスト成功。ユーザー確認9件の判定は反映済み。PR #134（2026-10-28マージ）で、これまでユーザーが確認済みながらmainに残っていた47件を解決済みに反映した。mainのPRE台帳は531件中8件未確認／523件解決済み。NotionのPRE確認台帳にも残る8件（PRE-00524〜PRE-00531）を「未確認」として登録し、各ページの状態を個別に確認した。Notionの一括再集計は利用上限に達したため未実施。最新のNotion同期Run [40658009044](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/actions/runs/40658009044) では同期処理と同期台帳のコミットがともに成功し、この実行での同期動作を確認。全件数の再集計は別途未完了。
検索メタデータ：PR #135（2026-10-26マージ）で、素材検索用の `file_formats`、グラフィックの `graphic_style` / `graphic_theme`、エンジン検索対象を示す `engine_relevant` を追加。サウンドは `engine_relevant=false` とし、将来のWordPressではエンジン表示・エンジン絞り込みの対象外にする。音声のVOICE分類とグラフィックのmap_object分類も追加。Classification Auditは286テスト成功、Engine Backfill Auditも成功。既存の収集履歴・既読状態・pendingデータは変更していない。WordPress側の検索UI実装は未着手。
PR #125でMaker Devs専用の診断スクリプトと手動実行可能なGitHub Actions workflowを追加。診断Run [40159739308](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/actions/runs/40159739308) でDNS解決成功、3つのIPすべてでTCP接続後にTLS `TLSV1_ALERT_INTERNAL_ERROR`、GET/HEADも同じTLSエラーを確認。TLS検証無効化や未確認ホストへの切替は行わず、Maker Devsは手動確認のみを維持。根本原因がサイト側か接続経路・環境との相性かは未確定。GameDevMarketはPR #124で公開代替ホストへ変更し、Run #196でBaseline保存済み。読み取り専用照合Run [40162817759](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/actions/runs/40162817759) で現在ページのsignatureがBaselineと一致することを確認したが、実際のページ更新を検知する動作は未確認。Source Checkは9/9監視対象を確認、失敗0、手動確認のみ3件。PR #127で診断を拡張し、RPG Refugeの通常ページと公式XenForo RSSをGitHub Actionsから確認。Run [40162535349](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/actions/runs/40162535349) ではDNS/TCP/TLSは成功したが、GETは両URLとも `/.stile/challenge` へ転送され、RSSではなくHTMLチャレンジを返した。HEADは両URLともHTTP 429。通常ページ・公開RSSとも同じアクセス保護に止められており、回避は行わずRPG Refugeは手動確認のみを維持。PR #127とClassification Auditは成功。PR #129でNew RPG Projectのトップページと公開RDFフィードを診断。Run [40162662728](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/actions/runs/40162662728) ではDNS/TCP/TLSは成功したが、トップページと `index.rdf` のGET/HEADがすべてHTTP 403 Forbidden。サイトのトップページとフィードはWeb上で閲覧可能だが、GitHub Actionsからは両方とも取得拒否された。正規の別ホストは確認できず、403を回避しないため手動確認のみを維持。PR #129とClassification Auditは成功。3つの手動確認サイトの調査が一巡したため、次はGameDevMarketの変更検知を検証する。
確認対象：GitHub mainブランチ。PR #113〜#119をマージし、関連テスト・監査を確認。PR #117でPRE-00229の判定メモ差分による定期実行停止、スペイン語フォーラムの2ページ目404による全件破棄、サイト台帳と収集レジストリの不一致を修正した。PR #117の全 tools/test_*.py テストとClassification Auditは成功。
2026-10-23時点ではPRE台帳523件中84件未確認／439件解決済みだった（履歴）。2026-10-28時点の最新値は冒頭の531件中8件未確認／523件解決済み。Rpg2S ITの本文取得品質に関する過去の監査記録は履歴として保持する。
PR #117マージ後の通常収集Run 40042036545（2026-10-24 08:52 JST）は成功。Slack HTTP 200、pending保存、データpushを確認。サイト状況は35収集モジュール中30 OK／2 PARTIAL／3 ERROR。Comunidad RPG Maker ESはページ2の404（先行ページの結果は保持）、RPG Maker SU・RM Planet・RPG Maker Networkは403。Source Checkは12件中8件を確認、4件更新・4件失敗（GameDevMarket 403、Maker Devs TLSエラー、RPG Refugeアクセスチャレンジ、New RPG Project 403）。403/アクセスチャレンジを回避せず、公開RSS/API等の正規代替経路を調査する。RPG RefugeはPR #127の診断で公式RSSも同じアクセスチャレンジに転送されることを確認したため、現時点で安全な自動監視経路は未確認。PR #122（2026-10-25マージ）で失敗を繰り返した4サイトを手動確認のみへ移行。PR #124（同日マージ）でGameDevMarketは公開代替ホスト `mail.gamedevmarket.net/category/2d` がGitHub Actionsから取得可能と確認できたため、自動監視を再有効化。Run #196ではBaseline保存に成功。読み取り専用照合Run [40162817759](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/actions/runs/40162817759) で保存済みsignatureと現在ページが一致し、状態ファイルを書き換えずに照合できることを確認した。実際のページ更新を検知する動作は未確認。現在は9件を自動監視、Maker Devs・RPG Refuge・New RPG Projectの3件を手動確認のみとして表示する。既読・収集データは変更していない。
PR #118（2026-10-24マージ）でOfficial Informationリンクを毎回のSlackレポートに表示するよう変更。公式ニュース、ツクール開発部X、U2U公式Xの日英アカウント、公式フォーラム、YouTube、Discordを掲載する。2026-10-24 22:04 JSTの手動Run 40096568691はリンク切替前のコードで成功。Official InformationのXリンクは、ユーザー提示のU2U公式日本語・英語アカウント（https://x.com/rpgmakeru2u_jp、https://x.com/rpgmakeru2u_en）に切り替えた。変更後の再実行は行わず、次回の通常収集で表示を確認する。Xの投稿日時の自動検知は未実装であり、リンク常設とは別課題として扱う。
PR #119（2026-10-24マージ）で、公式ニュース一覧から個別記事URLと公開日を取得し、Slack項目に記事リンクと「公開日：YYYY.MM.DD」を表示するよう変更。テストは278件すべて成功（[Classification Audit](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/actions/runs/40055876293)）。公式ページに正確な公開時刻が確認できないため、日付のみを表示する。次回の通常収集で実際の公式ニュースが検出された際にSlack表示を確認する。
この文書は長期的な目的・設計方針・実装状況を記録する。次の具体的な作業は NEXT_STEPS.md を参照する。

## 1. プロジェクトの目的

### 現在の目的
RPG Maker／RPGツクールに関連する素材、プラグイン、開発情報などを複数の公式サイト・個人サイト・掲示板・マーケットプレイスから継続的に収集し、重複を抑えながらSlackで確認できるようにする。

### 長期目標
収集・整理した情報を、将来的にWordPress上の検索可能な情報サイト「素材酒場」として活用する。ランキングサイトではなく、素材・プラグイン・開発情報を探しやすくすることを重視する。無料・有料の両方を対象とし、有料であることだけを理由に除外しない。

## 2. 技術スタックと実行環境

- Python（GitHub ActionsではPython 3.12または3.xを使用。ワークフローごとに指定が異なる）
- `requests`、BeautifulSoup等によるHTTP取得・HTML解析
- GitHub Actionsによる定期実行、手動実行、テスト、監査
- JSONファイルによる既読状態、掲載待ち、アーカイブ、分類レビュー、判定記録の永続化
- Slack Incoming Webhookによるレポート通知
- Notion PRE確認台帳との同期機能（GitHub Actions Secretsが必要。確認時点ではSecrets未設定により同期がスキップされている）
- 開発・コード管理：GitHub。開発時のユーザー環境はWindows／VS Codeを想定（現在の端末環境はこの台帳作成では未確認）

秘密情報そのものはこの文書に記載しない。Webhook URL、APIキー、トークンはGitHub Actions Secretsで管理する。

## 3. ディレクトリと主要ファイル

### 収集・実行
- `main.py`：収集元を順次実行し、項目の正規化、重複処理、レビューキュー、アーカイブ、レポート送信等を統括する。
- `sources/registry.py`：定期実行する収集元の登録一覧。収集元の追加・削除時は、原則としてここを確認する。
- `sources/`：各サイト・掲示板・マーケットプレイス等の個別収集処理。
- `config.py`：収集URL、カテゴリ別設定、各種上限等。
- `common.py`：状態ファイル、共通処理等。
- `item_model.py`：収集項目の正規化、安定ID、サイトメタデータ等。
- `language.py`：言語判定。
- `archive.py`：アーカイブ保存。
- `report.py`、`report_formatters.py`：レポート作成・整形。
- `slack_client.py`：Slack送信処理。

### 分類・メタデータ
- `asset_metadata.py`：素材種別、ライセンス・価格、分類、詳細カテゴリ等のメタデータ構築。
- `asset_metadata_engine.py`：対応するRPG Makerエンジンの判定。
- `asset_metadata_fields.py`：分類・ライセンス・価格等のフィールド定義と補助判定。
- `asset_metadata_intent.py`：素材・プラグイン等の目的判定。
- `classification_rules.py`、`classification_scoring.py`：分類規則・根拠スコアリング。
- `categories/`：素材、フォーラム、公式情報、Steam、itch.io等のカテゴリ判定。

### レビュー・監査
- `review_queue.py`：PREレビューキューの生成、持ち越し、既存項目の監査。
- `data/review/classification_review.json`：PRE項目の永続的なレビュー台帳。2026-10-28に確認した最新状態は531件（未確認8件、解決済み523件）。
- `data/review/review_decisions.json`：明示的に記録された判定を日次処理に取り込むための入力。2026-10-28確認時点で299件の判定レコード。
- `tools/apply_review_decisions.py`：判定記録の検証・取り込み。
- `tools/auto_screen_open_reviews.py`：未確認PREの自動スクリーニング。本文・配布先・リンク状態等を使い、高確度の項目のみ自動処理する。
- `tools/fetch_historical_review_bodies.py`：レビュー済み項目等の本文・リンクを取得する監査用処理。通常のレビュー台帳を直接変更する目的ではない。
- `tools/audit_review_links.py`、`tools/audit_open_review_queue.py`：リンク状態・レビュー対象の監査。
- `tools/sync_notion_review.py`：Notionの確認状態とGitHub台帳の同期。
- `tools/test_*.py`：各機能の回帰テスト。

### データ・運用資料
- `data/sites/sites.json`：収集元ID、名称、種別、言語、状態等のサイト台帳。内部IDは安定識別子として扱い、理由なく変更・再採番しない。
- `data/archive/`：収集した履歴データ。
- `data/schema/`：データ形式関連。
- `data/forum_vault/`：フォーラム関連の保存データ。独立したForum Vaultの運用範囲・連携状態は、この確認だけでは詳細未確認。
- `seen_*.json`、`seen_global.json`：収集済み項目の状態。
- `pending_items.json`：Slack通知等の掲載待ち状態。
- `docs/OPERATIONS.md`：運用・障害時の基本方針。
- `docs/classification-policy-analysis.md`：人手で確認したPRE事例に基づく分類方針の分析。
- `docs/source-category-taxonomy.md`：収集元の種類と言語・収集意図の整理。
- `docs/review-decision-import.md`、`docs/notion-pre-review-sync.md`：判定記録・Notion同期の手順。
- `PROJECT_STATUS.md`：長期的なプロジェクト台帳（本ファイル）。
- `NEXT_STEPS.md`：短期的な作業台帳。

## 4. 主要機能と確認状況

「実装済み」はコードや設定が存在すること、「動作確認済み」は確認できたテスト・Actions実行の範囲を意味する。すべてのサイトが常時正常に取得できることを保証するものではない。

| 機能 | 実装状況 | 確認状況・制約 |
|---|---|---|
| 複数サイトからの収集 | 実装済み | `sources/registry.py` に35収集モジュールを登録。サイトごとの直近稼働状況は個別ログで確認が必要 |
| 既読・重複処理 | 実装済み | URLを基本にグローバル重複判定。Source Checkは同一URLを繰り返し使うため例外扱い |
| 掲載待ち・アーカイブ | 実装済み | JSON状態ファイルを利用。通常運用で手動削除・リセットしない |
| Slackレポート | 実装済み | 成功前に掲載済みとして状態を進めない方針。各実行のHTTP結果・通知結果はログで確認する |
| 言語・素材種別・エンジン分類 | 実装済み | 分類コードと回帰テストあり。個別項目の誤分類が完全になくなったことは未確認 |
| PREレビュー台帳・判定取込 | 実装済み | 2026-11-09確認時点で546件すべてresolved。判定記録322件。Notionへの最新反映は次回定期同期後に照合する |
| 未確認PREの自動スクリーニング | 実装済み・継続改善中 | 2026-11-09時点でPRE台帳のopen項目なし。Auto-screenは毎日23:25 JST設定。実行時刻の遅延を継続観察中。過去のpush競合は後続実行で成功を確認済み |
| リンク監査 | 実装済み | 404/410等を検査する。403/429、タイムアウト、ネットワークエラーをリンク切れと同一視しない |
| Notion同期 | 実装済み・定期同期の反映確認待ち | NOTION_API_KEY と NOTION_DATABASE_ID はユーザーがActions Secretsへ登録済み。過去のRun #134で同期成功を確認したが、最新PRE判定の反映は次回定期同期後に照合する |
| WordPress公開・検索サイト | 構想段階 | 本リポジトリで完成済みとは確認できない |
| 収集データ全体の正確性・網羅性 | 継続改善中 | サイト側の仕様変更、アクセス制限、取得範囲の差があり、全収集元を一括して保証できない |

## 5. GitHub Actionsの運用

| Workflow | 主な役割 | 起動方法・注意点 |
|---|---|---|
| `RPG Maker Daily Report` | 通常収集・レポート | 毎日2回（日本時間おおむね6:15・18:15）および手動実行 |
| `Auto-screen Open Review Items` | 未確認PREの本文・配布リンク等を確認し、高確度項目を自動処理 | 手動実行、および関連コード／ワークフロー変更時のmainへのpush |
| `Auto-screen triage tests` | 自動仕分けの安全性テスト | 関連ファイルを変更するPull Request |
| `Review Link Audit` | リンク監査・レビューキュー監査 | 手動実行、または関連コード変更時 |
| `Classification Audit` | 分類・レビュー台帳の監査 | ワークフロー定義を参照。各監査提案が台帳を直接変更するとは限らない |
| `Historical Review Body Audit` | 過去のレビュー項目の本文取得 | 手動実行または関連ファイル変更時。監査結果は成果物として保存 |
| `Notion PRE Review Sync` | NotionとPRE台帳の同期 | 2時間ごと、手動実行、関連監査ワークフロー終了後。Secretsは登録済み。最新判定の反映は次回定期同期後に確認 |

- 通常収集ワークフローは、収集状態・掲載待ち・アーカイブ・レビュー台帳等をGitに保存する。
- PRE IDの採番やレビュー台帳を変更するワークフローは、競合を避けるため同じconcurrencyグループ `rpg-maker-daily-report-main` を使用する。自動スクリーニングにも2026-10-22に設定を追加した。さらに待機中のイベントSHAが古くなる問題を避けるため、最新mainをcheckoutするよう指定した。設定後の自動スクリーニング結果がmainへ反映され、台帳更新が保存されたことを確認済み。今後も実行ごとにpushと件数を確認する。
- リセット系ワークフローも存在する。データ消失を防ぐため、ユーザーが明示的に希望しない限り実行しない。
- 「Actionsがsuccess」と表示されても、外部サービスとの同期が実際に行われたとは限らない。ログのSkipped、処理件数、最終コミットまで確認する。

## 6. 確定済みの設計方針・制約

1. **収集データを保全する。** `seen_*.json`、`seen_global.json`、`pending_items.json`、`data/archive/`、`data/review/` を通常の障害対応で削除しない。リセットは明示的な承認が必要。
2. **リンク確認は証拠に基づく。** HTTP 404/410や明確な削除表示は強い証拠だが、403/429、タイムアウト、TLS・ネットワーク障害は「存在しない」根拠にしない。
3. **有用な素材と有料商品は対象。** 無料／有料だけで除外しない。商品・配布物そのものと、短期セール・抽選告知だけの投稿を区別する。
4. **配布素材と質問・相談・制作日記・ゲーム紹介を区別する。** タイトルだけで断定せず、利用可能な本文、タグ、添付、配布リンク等を参照する。
5. **自動判定は高確度に限定する。** 人手の修正・例外を尊重する。未確定のものを、確認件数を減らす目的だけで無理に解決しない。
6. **分類の意味を混同しない。** PREの `decision` 値だけをそのまま機械学習の正解ラベルとみなさず、用途・採否・根拠・理由を分けて扱う。
7. **サイトIDと履歴を保つ。** `data/sites/sites.json` のIDは安定識別子。停止サイトの既存データも、理由なく消去しない。
8. **変更は小さく、検証可能にする。** 関連テストを追加・実行し、Pull RequestやActionsログで根拠を確認する。長いファイルを分割する場合も、重複処理や既存動作への影響を先に評価する。
9. **説明・コード変更は初心者にも追える形にする。** 大きなコード変更を提案する場合は、目的、リスク、確認方法を説明し、必要時には修正後のファイル全文を提示する。

## 6.1 収集元ヘルス確認の履歴（2026-10-20〜10-25）

以下は当時の診断記録であり、現在の収集状態を示すものではない。最新の稼働状況はActionsの直近実行ログで確認する。

Run 39347372727では、35収集モジュールのうち31件がOK、1件がPARTIAL、3件がERRORだった。

- **Comunidad RPG Maker ES**：APIの1ページ目は取得できたが、次ページURLがHTTP 404となり、従来コードでは収集全体が失敗扱いになっていた。PR #117で、取得済みページの結果を保持しつつ失敗リクエストをヘルス情報に残すよう修正。
- **RM Planet**：RSSがHTTP 403。アクセス制限を回避せず、現状は取得失敗として扱う。
- **RPG Maker Network**：リソースページがHTTP 403。アクセス制限を回避せず、現状は取得失敗として扱う。
- **Source Check（2026-10-24以降）**：PR #122で失敗を繰り返した4サイトを手動確認のみへ変更。PR #124でGameDevMarketを公開代替ホストへ変更し、Run #196でBaseline保存を確認（変更検知は未確認）。Maker Devs診断Run #3ではDNS解決成功、3つのIPすべてでTCP接続後のTLSハンドシェイクが失敗し、GET/HEADもTLSエラー。根本原因は未確定のため、Maker Devsは手動確認のみを維持。現在は9件監視・3件手動確認のみ、failed=0。アクセス制限の突破やTLS検証の無効化は行わず、正規の公開経路を利用する。
- **サイト台帳**：GameDev MarketとMaker DevsはSource Checkで監視されているが、定期収集レジストリには登録されていない。data/sites/sites.json の collection を false に修正し、状態表示を実態に合わせた。RMRKも新規収集対象外のまま履歴を保持する。

2026-10-25：PR #122で4サイトを手動確認のみへ移行し、Classification Auditで280テスト成功。その後PR #124でGameDevMarketを公開代替ホストへ変更して監視を再有効化。Run #196で取得・Baseline保存を確認したが、変更検知は未確認。現在は監視対象9件、手動確認3件。

PR #117マージ後の通常収集で、各項目が改善・継続・解消のどれに当たるか再確認する。

## 7. 今後の課題

- 「開発情報」カテゴリーについて、既存の分類コード、自動判定、検索メタデータ、検索対象を調査する。PRE-00543の個別手動分類を、そのまま自動分類ルールに拡張しない。
- 開発情報の分類候補（ゲームプレイヤー・実行環境／開発支援ツール／変換・移植ツール／互換性・技術情報）を既存構造と照合し、必要性・粒度・誤分類リスクを検討する。
- PREの自動分類精度を継続改善する。人手で戻された項目や境界事例は回帰テスト候補として扱う。
- 収集元の取得状態は変動するため、必要に応じてSource Healthとサイトごとのログを確認する。
- 公開検索サイトとの連携に向け、BOT側の既存メタデータと実データ品質を確認する。サイト側の技術構成・検索UIは別プロジェクトで確認し、BOT側で先回りして決めない。

## 8. 将来的な構想（未実装・進行中を含む）

- 素材・プラグイン・開発情報を探しやすい公開検索サイトとの連携。
- 素材種別、プラグイン用途、対応RPG Maker、言語、作者、利用条件、価格、公開・更新日など、検索に必要な項目を整理する。
- 開発情報も素材・プラグインと混同せず、内容に応じた検索・絞り込みを可能にする。
- BOTで蓄積したデータを維持し、サイト側の実装・データ形式を確認してから移行方法を決める。WordPress等の特定プラットフォームを前提にしない。
- 自動分類の品質を高めるため、過去の人手判定を構造化した回帰テストデータとして活用する。
- 収集元の追加・保守を継続し、更新頻度や情報の有用性を考慮して情報源を選ぶ。

## 9. 更新ルール

- 本ファイルは、目的、主要な構造、確定方針、実装状況、長期課題が変わったときに更新する。
- 具体的な作業順、直近のActions結果、承認待ち事項は `NEXT_STEPS.md` に記録する。
- GitHubの実状態と会話上の合意を区別する。未確認事項は推測で埋めず「未確認」と記載する。
- 秘密情報を記載しない。

- 2026-11-09：PRE-00540（RPG Maker Union、スレッドID 2624）は、ユーザー確認により素材・プラグインではなくRPG Makerプロジェクト一式の配布と判明。`classification_review.json` を「プロジェクト配布」として記録し、素材・プラグインの登録対象外（`not_applicable`／resolved）に更新。判定記録にも追加。Notionへの反映は次回の同期実行待ち。


## 2026-11-20：RPG Maker SUの自動取得を一時停止（PR確認待ち）
- RPG Maker SU（Нейтральная полоса）はサイト自体と投稿が存続している一方、GitHub Actionsから素材板・プラグイン板の両方がHTTP 403。運営者も2026-10-20に「ボットをブロックする新しい層を追加」と公表している。
- 公開RSSの利用可否は確認できず、Web取得でもRSSエンドポイントは検証不能。アクセス制限を回避する手段は採用しない。
- PR `fix/rpgmaker-su-manual-only-20261120` でcollector registryから除外し、`data/sites/sites.json` の `collection/source_check/discovery` をfalseに変更。サイトの状態は `active` のまま（閉鎖扱いではない）。
- PRのテスト・レビュー・マージは未完了。既読データ、Archive、PRE、Slack、Notionは変更していない。


## 2026-11-21：RM Planetの取得失敗を再確認
- 通常収集Run #250（2026-11-20 11:21 JST）およびRun #251（2026-11-21 02:44 JST）で、登録済みRSS `https://forum.rmplanet.com/forums/-/index.rss` がHTTP 403。両実行で `community_rmplanet` はERROR、HTTP成功0／失敗1、seen_before=0。
- collectorは共通 `get_feed()` によるRSS取得を行う。HTTP 403のため、フィード解析・分類処理まで到達していない。タイムアウトやRSSパーサーエラーではない。
- 運営者Casper Gamingの2026年10月RecapはRM Planetの活動継続と新規投稿を案内している。閉鎖ではなく、GitHub Actionsからのアクセス拒否と判断。
- XenForo標準のRSS URL形式と一致するが、Actionsから利用可能な公開RSS/APIや別の正規取得経路は確認できていない。アクセス制限の回避は行わない。
- 自動収集を一時停止し、サイト状態はactiveのまま手動確認対象にする案が妥当。ただし、コード・サイト台帳は未変更。PR #156の扱いが確定してから別PRで行う。
- 調査のみ。seen／Archive／PRE台帳・判定履歴／pending／Slack／Notionに変更なし。

## 2026-11-25：Oniromancieカテゴリ取得の一時的HTTPエラー対策（PR作成）
- Oniromancieのカテゴリ探索リクエストに限り、HTTP 500／502／503／504を最大2回再試行する変更を `fix/oniromancie-category-retry` に実装。
- 待機は1秒、2秒。最終的に失敗した場合のみsource healthのfailedを1件計上し、成功時はfailedを残さない。
- 共通HTTP層はデフォルト動作を維持し、再試行は呼び出し側が明示指定した場合のみ有効。
- テストを追加。GitHub Actionsでの実行結果はPR CI確認後に追記する。main未反映。


## 最新確認（2026-11-28 JST・KageDesu RSS fallback準備）

- KageDesu Workshopの公開RSS `https://kdworkshop.net/feed/` は、PR #165の診断Run #7でHTTP 200・RSS/XML正常・item 10を確認済み。
- `sources/official_source_check.py` には既存の公開RSS fallback機構（`alternate_feed_url`）があり、ページ取得失敗時にRSSを検証して署名化する。challenge応答をRSSで代用する設計ではなく、challenge応答の場合はheader fallbackにも進まない。
- 専用ブランチ `fix/kagedesu-rss-source-check-fallback-20261128` でKageDesuの `alternate_feed_url` を追加し、設定テストを追加。変更対象は `config.py` と `tools/test_source_check_site_metadata.py`。
- この変更はSource Checkの監視方法のみ。通常の情報収集collector、Slack通知、Notion、PRE、Archive、seen/pendingデータは変更しない。PR [#166](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/pull/166) を作成済み・Open・未マージ。Classification Audit Run #46102168865 success。全340 tests passed。PRは未マージ。
- PR #165は診断ワークフロー専用。mainは `74aac923`、PR headは診断コード更新中。mainより4 commits behindだが、GitHub PR APIはmergeable=trueを返しており、コンフリクトは報告されていない。マージは未実施。


- 追加診断：PR #165 Run #9は診断コード内の変数定義順ミスで失敗したため修正。Run #10は正常終了し、Run #11では2つのLinux runnerを並列実行。いずれもDNS成功・TCP timeout。Run #9/#10/#11はAzure（eastusまたはcentralus）で、DK Pluginsトップページ・DKToolsページともにHTTP応答を得られなかった。Run #11の2 runnerもAzure eastus/centralusで、AWS側の検証は未実施。
- PR #165は最新head `738d234b`、mainより4 commits behind／PR側12 commits ahead。GitHub PR APIは `mergeable=true`／`mergeable_state=clean`。変更ファイルは診断workflowのみ。未マージ。
- PR #166の最新head `210a612e` はClassification Audit Run #46102290328 success、全340 tests passed。PRはOpen・未マージ。



## 最新状態（2026-11-28 JST・PR #165/#166マージ後）

- main: `b305a6a81eee54576466260188bfd9b2f68f1f6f`
- PR #165（read-only Source Connectivity Diagnostic）はsquash merge済み。merge commit `d07c6f78f9de44fcb4457e1f37beb2b9a4c86156`。
- PR #166（KageDesu公開RSSをSource Check fallbackに設定）はsquash merge済み。merge commit `b305a6a81eee54576466260188bfd9b2f68f1f6f`。マージ前のClassification Auditは340 tests passed。
- 2026-11-28の定期Daily Report Run #46102340862はsuccess。Source Health 31/31 OK、Source Check 9/9・failed=0・updated=2（Sang Hendrix、Raizen Plugins）・manual_only=3、Global seen 4566→4567、Archive 173、PRE-00553〜00562、Slack HTTP 200、pending保存、seen等のコミット成功。
- このDaily ReportはPR #166のマージ前に実行されたため、KageDesu RSS fallbackの実地検証はまだ。次回の通常scheduled Daily Report／Source Checkで確認する。
- Notion PRE Review Syncは2時間ごとのschedule（cron 17 */2 * * *）で別workflow。Daily Report完了後の同期runは現時点で未確認。次の同期runでPRE-00553〜00562の反映を確認する。
- DK Pluginsはトップページ／DKToolsページともGitHub ActionsのAzure runnerからTCP timeout。監視URLは変更しない。
