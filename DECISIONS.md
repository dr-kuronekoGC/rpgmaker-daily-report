# DECISIONS

このファイルには、今後も継続して適用する設計・運用ルールだけを記録する。個別PRや一時的な調査の詳細履歴は `docs/archive/management-md-2026-12-04/DECISIONS.md` を参照。

## 1. データ保全と権限

- `seen_*.json`、`seen_global.json`、`pending_items.json`、月別Archive、PRE台帳、判定履歴を理由なく削除・リセット・一括書換えしない。
- PRE ID・既存履歴は再採番・削除しない。重複・不一致・複数候補は自動統合せず、調査して提示する。
- mainと未マージPRは別の状態として扱う。古いbaseのPRをそのままマージせず、必要な変更だけ最新main基準で再構成する。
- merge、PR close、ブランチ削除、デプロイ、データ変更・削除・リセット、手動Actions実行はユーザーの明示許可を得る。定期実行の観察・読み取り確認は可。
- Slack送信・pending保存は通常Workflowの成功ログで確認する。コードやWorkflowがsuccessでも、外部同期・保存まで成功したとは限らない。

## 2. 収集元とアクセス障害

- HTTP 403／429、timeout、TLSエラー、空・不正なfeed、本文抽出失敗は取得障害として扱い、コンテンツ不存在・サイト閉鎖の証拠にしない。
- アクセス制限をUser-Agent偽装、Cookie、proxy、非公式API等で回避しない。公式に公開されたfeed/API等の正規経路を優先する。
- サイトの活動状態、個別ページの到達性、自動収集の可否、Source Checkの監視可否を分けて管理する。自動収集停止でも、サイトを閉鎖扱いにせず手動参考リンクとして残せる。
- 「自動収集」は個別素材・プラグイン等の抽出を指す。Source Checkはページ変化検知であり、別機能として表示・集計する。
- ページ変化通知は新規リリースの証明ではない。元ページ・更新日・内容を確認してから判断する。

## 3. PREレビューと分類

- PREキューの `status`、自動分類の `classification_status`、人手レビュー由来の `classification_review_status` は別の状態軸として扱う。
- Notionの「済」は確認キューの同期状態であり、必ずしも分類判断を意味しない。分類判断なしは `notion_checked_only`、明示的な人手判定は `human_decision_recorded` と区別する。
- 人手の明示判定・根拠付き注記を自動分類より優先する。本文未取得・ログイン制限・短いメタデータだけで除外しない。
- 不確かな項目は未確認のまま残す。ユーザー判断が必要な場合は候補と根拠を示して確認する。
- 有料であることだけを理由に素材を除外しない。価格・通貨・ライセンス・商用利用・クレジット条件は確認できた範囲だけを記録する。

## 4. データモデルと検索方針

- 素材・プラグイン・ゲームと開発情報を区別する。開発情報は `content_type=development_info` とし、`development_info_type`（runtime_player／development_tool／conversion_tool／technical_reference／tutorial／tip）を使う。`development_debug` はプラグイン詳細分類であり、開発情報の代用にしない。
- `engine` は対象RPG Maker、`supported_platforms` はOS・端末・実行環境を示し、混同しない。
- 元投稿URLと、配布先・商品ページ・公式ページ・説明書・リポジトリ等のリンクを区別して保持する。
- `author` は作者、`publisher` は販売元・配布元。投稿日時と製品の公開・発売日を混同しない。
- 音声の用途（BGM／BGS／ME／SE／VOICE等）、ファイル形式、エンジン関連性は別項目として扱う。URL拡張子や空タグから属性を推測しない。
- 既存Archiveを遡及変換する場合は、対象・照合条件・変更前後・根拠を明示したdry-runを先に行い、重複や不一致を自動統合しない。

## 5. 変更・検証の進め方

- 原因調査 → 最小変更 → 回帰テスト → PR／CI確認 → 必要な通常scheduled runで実運用確認、の順に進める。
- 一度に一つの問題を扱い、無関係なリファクタリングを混ぜない。
- 「CI成功」「定期Workflow成功」「Slack HTTP 200」「Notion実データ反映」を区別して報告する。
- 完了・未完了・未確認・推測を明示する。古いログや申し送りを最新状態として扱わない。
- BOTと公開検索サイト、ならびに別リポジトリのWebサイト開発を混同しない。このリポジトリではRPG Maker Daily Report BOTを扱う。
