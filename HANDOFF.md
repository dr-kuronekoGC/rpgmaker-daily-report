# HANDOFF

更新：2026-12-12 JST

## 対象
- Repository：`dr-kuronekoGC/rpgmaker-daily-report`
- 正本ブランチ：`main`
- 今回のPRE台帳更新後のmain SHA：`28c9ea144a1a26ee583e4c685eac90b45fe99a1e`

## 現在地
PRE台帳の正本は `data/review/classification_review.json`。
- 登録済み：573件
- resolved：570件
- open：3件
- `next_pre_number`：574

### open PRE
| PRE | 概要 | 現在の扱い |
|---|---|---|
| 00565 | Project1「MZ脚本调用大全（MV可用）」 | ログイン制限で本文未確認。保留 |
| 00568 | RPG Maker Union「[Спрайты] Динь-Динь [MV/MZ]」 | 会員登録制限で本文未確認。保留 |
| 00573 | RPG Maker Union「CC4 музыка из интернета」 | 本文未確認。音楽素材かどうか未確定 |

### 直近で確定したPRE
- **00571**：TSR_Mirror中国語翻訳版の配布投稿。ユーザー判断でplugin採用。投稿内の条件は個人・商用利用可、クレジット必須、改変・再配布禁止。添付ファイル自体と翻訳版の再配布適合性は未確認。
- **00572**：会話中セーブ機能の質問投稿。既存NovelGameUI紹介で解決した投稿であり、新規素材ではないためnot_applicable。NovelGameUIは参考情報として記録。

00569（Sang Hendrix Action Combat v2.0.1）と00570（Advanced Farm System）はユーザー判断でpluginとして採用済み。00570は開発中・未リリース。価格・ライセンス条件等は未確認。

## Actions
- 主要Workflow（Daily Report／Notion Sync／Auto-screen）はGitHub上でactive。
- Notion PRE Review Sync #48899011026：12/12 08:34 JST、success。
- RPG Maker Daily Report #48768213956：12/11 19:55 JST、success。
- Auto-screen Open Review Items #48734249679：12/11 16:11 JST、success。
- 12/12 11:13 JST時点で、予定枠に対応するRunが最新履歴に見当たらない：Daily Report 12/12 06:15 JST、Notion Sync 12/12 10:17 JST、Auto-screen 12/11 23:25 JST。各Workflowはactiveで直近Runはsuccessだが、定期頻度どおりの実行は未確認。GitHub側のschedule遅延・取りこぼしの可能性もあるため、次のRun履歴を監視する。手動実行はしない。
- Workflow successはNotion個別レコードの反映やSlack内容の正しさを保証しない。

## Open PR
#179（レビュー済みPREコーパス監査）、#180（Project1本文抽出改善）、#181（フォーラムカテゴリと素材種別の分離）はDraft / Open、main未マージ。

## 次に行うこと
1. PRE-00573の公開本文・配布物・利用条件を確認できる範囲で調査。確認できない場合は未確認のまま保留。
2. PRE-00565／00568はアクセス制限を回避せず、公開情報が得られた場合のみ再評価。
3. 次回の通常Auto-screen実行履歴を確認し、23:25 JSTのスケジュール実行が継続しているか確認。
4. 次回通常Notion同期後、PRE-00571／00572の同期状態を読み取り確認。手動Syncは行わない。
5. 次の採番は台帳の `next_pre_number=574` に従う。

## 最重要ルール
- mainとPRブランチを混同しない。PRのbase／head／差分／CIを確認する。
- merge、close、ブランチ削除、手動Workflow／Notion Sync、Slack送信、PREデータ変更・削除・リセットは明示許可が必要。
- HTTP 403／429／timeout／本文未取得を不存在と断定しない。アクセス制限を回避しない。
- Notionの「済」は同期状態であり、採否判断とは別。
- 小さく一件ずつ進め、確認済み／未確認／推測を分ける。
- 管理MDは現状を置き換えて簡潔に保ち、古い履歴や重複した申し送りを積み上げない。

## 次チャット用コピー

RPG Maker情報収集BOTプロジェクトの続きをお願いします。Repositoryは `dr-kuronekoGC/rpgmaker-daily-report`。最初に最新main、Actions、Open PR、`data/review/classification_review.json`、管理MDを再確認してください。2026-12-12確認時点のPRE台帳は573件（resolved 570／open 3）、次の採番は574です。openはPRE-00565、00568、00573。00565はログイン制限、00568は会員登録制限で本文未確認、00573は本文未確認。00571はTSR_Mirror中国語翻訳版のプラグイン配布として採用済み（翻訳版の再配布適合性は未確認）。00572は既存NovelGameUIの紹介で解決した質問投稿のためnot_applicable。主要Workflowはactiveですが、Auto-screenの12/11 23:25 JST相当のRunは最新履歴に見当たらないため、次回実行を確認してください。Daily Report #48768213956とNotion Sync #48899011026はsuccess。Open PR #179／#180／#181はDraft / Openで未マージです。merge、手動Workflow、手動Notion Sync、Slack送信、台帳変更などは明示許可なしに行わないでください。
