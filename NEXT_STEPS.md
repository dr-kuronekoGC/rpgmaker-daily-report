# NEXT_STEPS

最終更新：2026-12-04 JST

## 次に行うこと

1. **PRE-00568候補の確認**：Sang HendrixのRPG Maker Action Combat Version 2.0.1更新（11/30）をPREとして登録するかユーザー判断を確認する。現時点では候補情報のみで、PRE台帳・Archive・Notionへは未登録。
2. **PRE-00565は保留を維持する。** 投稿本文はログイン必須で未確認。アクセス可能な公開情報が得られない限り、推測で採否・分類を決めない。
3. **次のPREが登録されたら一件ずつ確認する。** 次のPRE番号は568。ユーザーの確認・判断を台帳へ反映する。
4. **次回の通常scheduled runでSource Checkを確認する。** Hakuen StudioのHTTP 429再発有無と、Atelier RGSS／Sang Hendrix／GameDevMarketの変化を確認する。ページ変化だけで新規リリースと断定しない。
5. **Notionは通常の定期同期で確認する。** PRE-00564・00566・00567は「済」、00565は「未確認」を維持する。手動Syncは行わない。

## 完了済み・再実施不要

- PR #175：管理MDの整理・旧版アーカイブ・HANDOFF.md追加を2026-12-04にSquash merge済み。
- PR #174：PRE-00564／00566／00567の判定反映をSquash merge済み。
- PR #173：DK Pluginsを手動確認用参考サイトとして保持する変更をSquash merge済み。
- PR #150／#151：未マージでクローズ済み。ブランチ削除なし。
- PR #168／#169：判定再統合・状態分離の作業は整理済み。最新状態はmainとGitHubで再確認する。
- PRE-00564・00566・00567の判定とNotion確認は完了。再判定しない。
- Daily Report Run #282のSource Checkを確認済み。Sang Hendrixの現行DevlogにVersion 2.0.1更新と12/02チュートリアルを確認。Atelier RGSS / MoghunterとGameDevMarketの正確な差分は未確認。

## 作業上の制約

- mainの内容とPRブランチの提案内容を混同しない。PRの差分・base・headを確認する。
- Squash merge、PR close、ブランチ削除、デプロイ、データ削除・リセット・一括変更は、ユーザーの明示許可が必要。
- Daily Report／Slack通知／Notion Syncの手動実行は、実行前にユーザーの明示許可を得る。定期実行の読み取り確認は可。
- HTTP 403／429／timeout／本文未取得を「素材なし」「サイト閉鎖」と断定しない。アクセス制限を回避しない。
- 小さく一件ずつ調査し、根拠・未確認事項・実行結果を分けて報告する。
