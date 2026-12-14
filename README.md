# fukugyo-blog-automation

「ひとり暮らしコスパ研究所」— 一人暮らし向け家電・サブスクのコスパ比較ブログ。
副業として月10万円の収益を目指すプロジェクト。詳しいプランは [PLAN.md](./PLAN.md) を参照。

## 構成

```
site/      Hugoサイト本体（PaperModテーマ使用）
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
python scripts/generate_article.py "一人暮らし 冷蔵庫 選び方"
```

`site/content/posts/` にドラフト（`draft: true`）が生成されます。
内容を確認・編集し、`draft: false` にしてから `main` にpushすると
GitHub Actions経由でGitHub Pagesに公開されます。

## ローカルでサイトを確認する

```bash
cd site
hugo server
```

## GitHub Pagesの設定（初回のみ・手動）

リポジトリの Settings > Pages で、Source を
「GitHub Actions」に変更してください。
