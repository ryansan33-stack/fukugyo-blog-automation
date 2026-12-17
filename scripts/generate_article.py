#!/usr/bin/env python3
"""Generate a draft Hugo blog post from a keyword using the Claude API.

Usage:
    python scripts/generate_article.py "トランクルーム 選び方 比較"
"""
import datetime
import os
import re
import sys
from pathlib import Path

from anthropic import Anthropic

SITE_CONTENT_DIR = Path(__file__).resolve().parent.parent / "site" / "content" / "posts"
MODEL = "claude-sonnet-5-5"

SYSTEM_PROMPT = """あなたは「かたづけコンパス」というブログのライターです。
以下3つのテーマを扱う「家の片付け・整理」専門ブログで、料金・条件を比較しながら
読者の悩みを解決する記事を書きます。
1. トランクルーム・レンタル収納の比較・選び方(主軸)
2. 遺品整理(片付けの一環として。作業中に出てくる貴重品の買取への自然な導線を含む)
3. ゴミ屋敷・汚部屋の片付け業者紹介

出力はMarkdown本文のみ。以下を守ってください。
- 見出し(##, ###)を使って読みやすく構成する
- 誇大な表現や断定しすぎた表現は避け、根拠を示しながら書く
- 価格・キャンペーン条件等を断定する場合は「執筆時点」であることを明記する
- 遺品整理・貴重品買取に関する記事では、相続放棄を検討中の場合は遺品を処分・
  売却する前に要否を確認するよう必ず注意喚起する
- 業者紹介の記事では、必要な許可(古物商許可等)を取得しているか確認することを
  読者に案内する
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
        max_tokens=8000,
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
