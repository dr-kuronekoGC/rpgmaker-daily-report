# NEXT_STEPS

最終更新：2026-12-07 JST

## 次に行うこと
1. **PR #179の572件監査は完了。** Classification Audit #382（Run ID `47774308284`）success。572件すべてArchiveに照合、classifier execution errors 0。
2. **監査結果の次段階：独立検証セットを作る。** PRE-00424（CharSet配布）、PRE-00242（MZプラグインコード）など、公開ページで実物を確認できたpositive例を登録する。質問・相談・ゲーム紹介のnegative例も原文確認できるものに限定する。
3. **runtime classifierはまだ変更しない。** 47件のnegative-reference candidateはタイトル／URL／タグの一般的なasset分類シグナルのみ。66件のpositive-reference uncertainは63件で検出証拠がなく、Archive descriptionも3件のみ。語彙を広く追加する前に本文・カテゴリ・配布証拠を照合する。
4. **PR #179はDraftのまま維持する。** 監査専用の変更であり、マージは行わない。runtime改善は独立した別PRで提案する。

## PRE確認待ち
- PRE-00565：ログイン必須で本文未確認。openを維持。
- PRE-00568：会員登録必須で本文未確認。openを維持。
- PRE-00571：ページ到達は確認したが本文未確認。plugin素材と断定しない。
- PRE-00572：質問形式のタイトル。本文未確認のため質問・相談か配布物かを断定しない。

## 完了済み・再実施不要
- PRE-00570：Advanced Farm System (AFS)をMZ用pluginとして採用。開発中・未リリース、無料デモは計画段階、価格・ライセンス等は未確認。
- PRE-00569：Sang Hendrix Action Combat v2.0.1をplugin／battleとして登録。価格39.99 USD以上。ライセンス等は未確認。
- PRE-00564／00566／00567：ユーザー判断反映済み。再判定しない。
- Classification Audit #382：572件のread-only audit、すべてのstep success。成果物はActions artifactに保存。

## 作業上の制約
- mainとPRブランチを混同しない。PRのbase／head／差分／CIを確認する。
- merge、PR close、ブランチ削除、デプロイ、データ削除・リセット・一括変更は明示許可が必要。
- Daily Report／Slack通知／Notion Syncの手動実行は明示許可が必要。定期実行の読み取り確認は可。
- HTTP 403／429、timeout、本文未取得を「素材なし」「サイト閉鎖」と断定しない。アクセス制限を回避しない。
- Notionの「済」は確認キューの同期状態であり、採否判断そのものとは区別する。
- 小さく一件ずつ進め、根拠・未確認事項・推測を分ける。
