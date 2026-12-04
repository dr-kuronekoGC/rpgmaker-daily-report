# PROJECT_STATUS

最終更新：2026-12-04 JST

## プロジェクト概要
RPG Maker関連のプラグイン・素材・開発情報を収集し、Slackへ通知するBOT。PRE確認台帳はGitHubを正本とし、Notionは確認状況の同期・閲覧に使う。公開・採用判断は自動化せず、ユーザーが行う。

## 現在の状態

- **main**：`884dd4c2203aa2c470d367b8e5e2698b0fe55de7`（2026-12-03 21:07 UTCの通常Daily Reportデータ更新コミット）
- **Open PR**：[ #175 — 申し送りMD整理・更新 ](https://github.com/dr-kuronekoGC/rpgmaker-daily-report/pull/175)（このPR上で本整理を継続。未マージ）
- **PR #174**：2026-12-03にSquash merge済み。PRE-00564／00566／00567のユーザー判定をArchive・PRE台帳・判定履歴へ反映。
- **次のPRE番号**：568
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

Run #282では監視対象7サイト中6サイトを確認し、3サイトでページ変化、3サイトで変化なし、1サイトで取得失敗。

- 変化検知：Atelier RGSS / Moghunter、Sang Hendrix、GameDevMarket
- 取得失敗：Hakuen Studio（HTTP 429）
- ページ変化は新しい素材・プラグインの追加を意味しない。個別内容を確認してから判断する。
- KageDesu Workshop、DK Plugins等の手動確認用サイトは、現在の監視設定・参考サイト一覧を維持する。サイト閉鎖とは扱わない。

## 重要な参照先

- `NEXT_STEPS.md`：現在の作業順。完了済みの作業は残さない。
- `DECISIONS.md`：継続適用する設計・運用ルール。
- `HANDOFF.md`：次のチャットへ渡す短い申し送り。
- `docs/OPERATIONS.md`：Actions、Source Health、障害時の運用手順。
- `docs/archive/management-md-2026-12-04/`：整理前の管理MD原本。過去の経緯を調べる場合のみ参照。

## 更新ルール

- ここには「今の状態」だけを書く。日々の詳細な作業ログを積み上げない。
- 完了した履歴は必要に応じてアーカイブへ移す。古い状態・件数・PR情報を現在の状態として再利用しない。
- 状態を更新するときは、mainとOpen PRを分け、Actions実行結果やデータ実態を確認してから記録する。
