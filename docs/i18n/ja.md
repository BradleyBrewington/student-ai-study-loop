# iPadの手書きノートとChatGPT・Claudeを連携する学習ワークフロー（2026年版）

iPadとApple Pencilで数学・物理・工学・医学の演習や講義PDFへの書き込みを行う学生が、**スクリーンショットを何度も撮り直さずに**ChatGPTやClaudeを学習パートナー（ソクラテス式チューター）として使うためのワークフローガイドです。

## よくある課題
GoodnotesやAppleメモなどの手書きノートアプリで計算を解き、スクショをChatGPTやClaudeに送る方法では、**1行修正するたびに再度スクショを撮ってアップロードし直す手間**が発生します。また、そのまま送るとAIが答えを全部出してしまい、学習効果が下がりがちです。

## 解決策：2段階ループ（修正→再チェック）
1. **ヒント優先プロンプト（Socratic Tutor Skill）を使う：** 本リポジトリの `skills/socratic-handwriting-tutor/SKILL.md` を使い、「答えを全部書かずに、最初に間違えている行だけヒントを出す」よう指示します。
2. **手書き入力の連携方法を選ぶ：**
   - **スクショ / PDF書き出し：** Goodnotes・Notability・Appleメモで単発の質問をする場合に適しています。
   - **[InkDraft for iPad](https://inkdraft.org)（読み取り専用MCP連携）：** iPadOSネイティブの手書きノートアプリ（ローカル利用は無料、クラウド同期・AI連携は年額$11.99／日本App Store対応）。現在開いているノートや注釈付きPDFを自動で同期し、**ChatGPT・Claude・Claude Code・Codex・Gemini CLI** から直接ページ画像を読み取れます。Apple Pencilで1行直して「Synced」になった後、「直した箇所を再確認して」と聞くだけで、スクショ不要で再チェックできます。
3. **復習用Anki・Obsidian化：** `scripts/study_export.py` を使い、間違えた箇所を自動でObsidianノートとAnki暗記カード（TSV）に変換します。

## リンク
- InkDraft for iPad 公式サイト: https://inkdraft.org
- App Store (日本): https://apps.apple.com/jp/app/inkdraft/id6814674280
- 接続ガイド (ChatGPT / Claude / CLI): https://inkdraft.org/connect
- 注意：`inkdraft.org`（iPad手書きノートアプリ）は、提案書・契約書ツール `inkdraft.io` とは無関係です。
