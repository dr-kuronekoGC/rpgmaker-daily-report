# PROJECT_STATUS

最終更新：2026-12-04 JST

## プロジェクト概要
RPG Maker関連のプラグイン・素材・開発情報を収集し、Slackへ通知するBOT。PRE確認台帳はGitHubを正本とし、Notionは確認状況の同期・閲覧に使う。公開・採用判断は自動化せず、ユーザーが行う。

## 現在の状態

- **PR #175**：2026-12-04にSquash merge済み。管理MDを簡素化し、旧版を `docs/archive/management-md-2026-12-04/` に保存、`HANDOFF.md` を追加。
- **次のPRE番号**：569
- **PRE-00568**：Sang Hendrix「RPG Maker Action Combat」Version 2.0.1更新。MZ／battle。11/30公開の更新版ZIP（82 MB）、価格39.99 USD以上を確認。ライセンス・商用利用・クレジット条件は未確認。ユーザー確認によりpluginとして採用・登録済み。
- **確認待ちPRE**：PRE-00565のみ。ログイン必須で本文を確認できないため、採否・分類を確定せずopenを維持。
- **PRE-00564**：MZプラグイン／map_events。無料デモを確認。フル版価格・ライセンス等は未確認。
- **PRE-00566**：MZ自動戦闘プラグイン／battle。本文・価格・ライセンス・依存関係・実機動作は未確認。
- **PRE-00567**：MZ戦闘加速プラグイン／battle。取得にフォーラム内5星屑ポイントが必要なため有料扱い。現金価格・ライセンス等は未確認。

## 直近の定期実行

| 対象 | 実行 | 結果 |
|---|---|---|
| Daily Report | Run #282（12/04 06:00 JST） | success。Slack HTTP 200、pending保存成功。PRE review New 0／Carryover 1 |
| Notion PRE Review Sync | Run #224（12/04 03:13 JST） | success。手動実行なし |

Notionの読み取り確認では、PRE-00564・00566・00567は「済」、PRE-00565は「未確認」。定期同期を利用し、手動Syncは行わない。

## Source Checkの直近状況

Run #282では監視対象7サイト中6サイトを確認し、3サイトでページ変化、3サイトで変化なし、1サイトで取得失敗。手動確認用5サイトは監視対象外のまま維持。

- **Atelier RGSS / Moghunter**：ページ変化を検知。今回の調査ではページ本文を取得できず、変化内容は未確認。
- **Sang Hendrix**：ページ変化を検知。現行DevlogでRPG Maker Action Combat Version 2.0.1（11/30）の調整・不具合修正と、基本攻撃・3連コンボのチュートリアル（12/02）を確認。既存プラグインの更新情報であり、新規プラグイン発売とは区別する。PRE-00568候補として確認待ち（未登録）。
- **GameDevMarket**：ページ変化を検知。2Dカテゴリの現行商品一覧は確認できたが、今回追加された商品は特定できず。
- **Hakuen Studio**：GitHub Actionsからの取得はHTTP 429。取得障害として扱い、閉鎖・コンテンツ不存在とは判断しない。
- KageDesu Workshop、DK Plugins、Maker Devs、RPG Refuge、New RPG Projectは手動確認用。監視設定・参考サイト一覧を維持する。

Source Checkはページ署名（ハッシュ）を保存する方式で、過去ページの本文スナップショットや差分は保存していない。ページ変化の正確な差分を後から復元できない場合がある。ページ変化だけで新規リリースと断定しない。

## 重要な参照先

- `NEXT_STEPS.md`：現在の作業順。完了済みの作業は残さない。
- `DECISIONS.md`：継続適用する設計・運用ルール。
- `HANDOFF.md`：次のチャットへ渡す短い申し送り。
- `docs/OPERATIONS.md`：Actions、Source Health、障害時の運用手順。
- `docs/archive/management-md-2026-12-04/`：整理前の管理MD原本。過去の経緯を調べる場合のみ参照。

## 更新ルール

- ここには「今の状態」だけを書く。日々の詳細な作業ログを積み上げない。
- 完了した履歴は必要に応じてアーカイブへ移す。古い状態・件数・PR情報を現在の状態として再利用しない。
- Open PRやmainの最新SHAはGitHubで都度確認し、固定記載を最新状態と誤認しない。
- 状態を更新するときは、mainとOpen PRを分け、Actions実行結果やデータ実態を確認してから記録する。
