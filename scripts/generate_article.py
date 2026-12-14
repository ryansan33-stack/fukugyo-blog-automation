#!/usr/bin/env python3
"""Generate a draft Hugo blog post from a keyword using the Claude API.

Usage:
    python scripts/generate_article.py "一人暮らし 冷蔵庫 選び方"
"""
import datetime
import os
import re
import sys
from pathlib import Path

from anthropic import Anthropic

SITE_CONTENT_DIR = Path(__file__).resolve().parent.parent / "site" / "content" / "posts"
MODEL = "claude-sonnet-5-5"

SYSTEM_PROMPT = """あなたは「ひとり暮らしコスパ研究所」というブログのライターです。
一人暮らし向けの家電・サブスクリプションサービスをコスパ(コストパフォーマンス)の
観点で比較・レビューする記事を書きます。

出力はMarkdown本文のみ。以下を守ってください。
- 見出し(##, ###)を使って読みやすく構成する
- 誇大な表現や断定しすぎた表現は避け、根拠を示しながら書く
- 価格やスペックを断定する場合は「執筆時点」であることを明記する
- 記事の最後に「まとめ」の見出しを入れる
- フロントマター(---で囲む部分)は書かない。本文だけを出力する
"""


def slugify(keyword: str) -> str:
    slug = re.sub(r"[^\w\-]+", "-", keyword.strip())
    return slug.strip("-") or "post"


def generate(keyword: str) -> str:
    client = Anthropic(api_key=os.environ["BLOG_ANTHROPIC_API_KEY"])
    message = client.messages.create(
        model=MODEL,
        max_tokens=4000,
        system=SYSTEM_PROMPT,
        messages=[
            {
                "role": "user",
                "content": f"キーワード「{keyword}」で、SEOを意識した比較・レビュー記事のドラフトを書いてください。",
            }
        ],
    )
    return "".join(block.text for block in message.content if block.type == "text")


def write_post(keyword: str, body: str) -> Path:
    today = datetime.date.today().isoformat()
    slug = slugify(keyword)
    path = SITE_CONTENT_DIR / f"{today}-{slug}.md"
    front_matter = (
        "---\n"
        f'title: "{keyword}"\n'
        f"date: {today}T00:00:00+09:00\n"
        "draft: true\n"
        'categories: ["未分類"]\n'
        "tags: []\n"
        "---\n\n"
    )
    path.write_text(front_matter + body, encoding="utf-8")
    return path


def main() -> None:
    if len(sys.argv) < 2:
        print("使い方: python scripts/generate_article.py \"キーワード\"", file=sys.stderr)
        sys.exit(1)

    if not os.environ.get("BLOG_ANTHROPIC_API_KEY"):
        print("環境変数 BLOG_ANTHROPIC_API_KEY が設定されていません。", file=sys.stderr)
        sys.exit(1)

    keyword = sys.argv[1]
    body = generate(keyword)
    path = write_post(keyword, body)
    print(f"ドラフトを作成しました: {path}")
    print("draft: true になっているので、内容を確認・編集してから draft: false にしてください。")


if __name__ == "__main__":
    main()
