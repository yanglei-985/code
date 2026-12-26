"""Search the bundled course index offline. Python 3.9+, standard library only."""
import argparse
import csv
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / "references" / "index"
ALIASES = {
    "算法": "algorithm", "数据库": "database", "二分查找": "binary search",
    "递归": "recursion", "闭包": "closure", "机器学习": "machine learning",
    "网页": "web", "前端": "frontend", "后端": "backend", "人工智能": "ai",
    "数据分析": "data analysis", "链表": "linked list", "网络": "network",
    "测试": "testing", "线性代数": "linear algebra", "图表": "visualization",
    "容器": "docker", "游戏": "game", "函数": "function", "设计": "design",
    "面试": "interview", "存储": "storage", "播客": "podcast", "调试": "debug",
}

def search(rows, query, scope="text", max_minutes=None):
    phrase = " ".join(ALIASES.get(s, s) for s in query.casefold().split())
    keys = phrase.split()
    for row in rows:
        status = row["evidence"]
        if status == "范围外" or (scope == "text" and status not in ("字幕", "片段")):
            continue
        if scope == "subtitles" and status != "字幕":
            continue
        if max_minutes is not None and int(row["seconds"]) > max_minutes * 60:
            continue
        if re.fullmatch(r"c[0-9]{2}", phrase) and phrase not in row["cases"].casefold().split():
            continue
        title = row["title"].casefold()
        rest = " ".join(row[k] for k in ("video_id","topic","part_1","part_2","part_3","cases","case_terms")).casefold()
        def match(key, value):
            if len(key) > 3:
                return key in value
            return bool(re.search(r"(?<![a-z0-9])" + re.escape(key) + r"(?![a-z0-9])", value))
        if not keys or not all(match(k, title) or match(k, rest) for k in keys):
            continue
        rank = 10 * int(phrase in title) + sum(3 for k in keys if match(k, title))
        rank += 5 * int(status == "字幕") + 2 * int(bool(row["cases"]))
        rank += 30 * int(phrase == row["video_id"].lower())
        yield rank, row

def read_index():
    files = sorted(BASE.glob("*.tsv"))
    if not files:
        raise SystemExit("Missing references/index/*.tsv")
    for path in files:
        with path.open(encoding="utf-8", newline="") as fh:
            yield from csv.DictReader(fh, delimiter="\t", quoting=csv.QUOTE_NONE)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", nargs="+")
    parser.add_argument("--scope", choices=("text","subtitles","all"), default="text")
    parser.add_argument("--max-minutes", type=int)
    parser.add_argument("--limit", type=int, default=5)
    args = parser.parse_args()
    matches = search(read_index(), " ".join(args.query), args.scope, args.max_minutes)
    ranked = sorted(matches, key=lambda r: (-r[0], int(r[1]["seconds"]), r[1]["video_id"]))
    if not ranked:
        print("未找到匹配内容。可换英文关键词或使用 --scope all 查看目录记录。")
    for _, r in ranked[:max(1, min(args.limit, 50))]:
        print(f"{r['title']}  [{r['evidence']} · {r['source']} · {int(r['seconds'])/60:.1f} min]  {r['cases']}")
        print(" | ".join(r[k] for k in ("part_1","part_2","part_3") if r[k] and r[k] != "—"))
        print(r["url"])
