# katazuke-compass

「かたづけコンパス」— トランクルーム・収納、遺品整理、ゴミ屋敷清掃など
「家の片付け」にまつわる悩みを比較・解説するブログ。
副業として月10万円の収益を目指すプロジェクト。詳しいプランは [PLAN.md](./PLAN.md)、
ジャンル選定の経緯は [NICHE_RESEARCH.md](./NICHE_RESEARCH.md) を参照。

現在はフェーズ1として、トランクルーム特化で記事を投入中（詳細は PLAN.md 参照）。

## 構成

```
site/      Hugoサイト本体（Congoテーマ使用、Tailwind CSS）
scripts/   記事ドラフト自動生成スクリプト（Claude API使用）
.github/   GitHub Pages自動デプロイ用ワークフロー
```

## セットアップ

```bash
pip install -r scripts/requirements.txt
export BLOG_ANTHROPIC_API_KEY=sk-ant-...
```

## 記事を書く

```bash
python scripts/generate_article.py "トランクルーム 比較 おすすめ"
```

`site/content/posts/` にドラフト（`draft: true`）が生成されます。
内容を確認・編集し、`draft: false` にしてから `main` にpushすると
GitHub Actions経由でGitHub Pagesに公開されます。

## ローカルでサイトを確認する

テーマ（Congo）がTailwind CSSを使っているため、初回・テーマ更新後は
CSSのビルドが必要です。

```bash
cd site/themes/congo
npm install
npm run build

cd ../..
hugo server
```

## GitHub Pagesの設定（初回のみ・手動）

リポジトリの Settings > Pages で、Source を
「GitHub Actions」に変更してください。
