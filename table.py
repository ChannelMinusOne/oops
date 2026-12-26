"""The two tables of the README, from the files that thoughts.py wrote.

    python table.py results/gemini-3.1-pro results/gemini-3-flash results/gemini-3.5-flash results/gemini-3-pro
"""
import collections
import csv
import gzip
import json
import statistics
import sys

GROUPS = [(1, 5), (6, 10), (11, 20), (21, 50), (51, 100), (101, 200), (201, 500), (501, 10 ** 9)]


def main():
    for name in sys.argv[1:]:
        rows = list(csv.DictReader(gzip.open(name + ".steps.csv.gz", "rt", encoding="utf-8")))
        thought = [r for r in rows if r["thinking tokens"] not in ("", "0")]
        both = [(int(r["thinking tokens"]), int(r["words"])) for r in thought if int(r["words"])]
        print(f"\n## {name.rsplit('/', 1)[-1]}\n\n{len(rows)} answers in {len({r['session'] for r in rows})} sessions, {len(thought)} with thinking tokens, {len(both)} with a summary")
        if not both:
            continue
        print("\n| Tokens in the thought | Steps | Median words in the summary | Summary longer than the thought |\n|---|---:|---:|---:|")
        for low, high in GROUPS:
            group = [(t, w) for t, w in both if low <= t <= high]
            if group:
                label = f"{low} to {high}" if high < 10 ** 9 else "more than 500"
                print(f"| {label} | {len(group)} | {statistics.median(w for _, w in group):g} | {100 * sum(w > t for t, w in group) / len(group):.1f}% |")
        print(f"\nAll steps: {sum(t for t, _ in both)} tokens of thinking, {sum(w for _, w in both)} words of summary")
        whole = [(int(r["answer tokens"]), int(r["words"])) for r in rows if int(r["words"]) and r["answer tokens"]]
        print(f"{sum(w > t for t, w in whole)} of {len(whole)} summaries have more words than the whole answer has tokens, thought included")
        times, place = collections.Counter(r["fingerprint"] for r in thought if int(r["words"])), collections.defaultdict(set)
        for r in thought:
            place[r["fingerprint"]].add(r["session"])
        print(f"{sum(n for n in times.values() if n > 1)} steps have a summary that comes back word for word somewhere else")
        short = {x["fingerprint"]: x for x in map(json.loads, gzip.open(name + ".texts.jsonl.gz", "rt", encoding="utf-8"))}
        size = collections.defaultdict(set)
        for r in thought:
            size[r["fingerprint"]].add(int(r["thinking tokens"]))
        print("\n| Steps | Sessions | Tokens in the thought | Words in the summary | How the summary starts |\n|---:|---:|---:|---:|---|")
        for mark, n in times.most_common(25):
            if n > 1 and mark in short:
                text = " ".join(short[mark]["text"].split())
                print(f"| {n} | {len(place[mark])} | {', '.join(map(str, sorted(size[mark])))} | {short[mark]['words']} | {text[:140].replace('|', '/')} |")


if __name__ == "__main__":
    main()
