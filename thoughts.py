"""How long is the thought, and how long is its summary? Reads the public logs of one model.

    python thoughts.py Gemini-3.1-Pro results/gemini-3.1-pro [output.jsonl.gz]

Writes two files. steps.csv.gz: one line per answer of the model, with session, step, thinking tokens, words in the summary
and a fingerprint of the summary. texts.jsonl.gz: the summaries themselves, each different one once, for all thoughts of up
to 20 tokens and wherever there is an "oops". "answer tokens" is everything the model wrote in that answer, thought included.
The archive is large and OpenHands pays for the traffic. If you already have its output.jsonl, give its path as well.
"""
import csv
import gzip
import hashlib
import json
import re
import sys
import tarfile
import urllib.request

OOPS = re.compile(r"(?i)\b(?:oops|whoops)\b")


def words(text):
    """What stands between two spaces and has a letter or a digit in it. A lone dash isn't a word."""
    return sum(bool(re.search(r"[^\W_]", w)) for w in text.split())


def flat(text):
    return " ".join((text or "").split())


def summary(event):
    """The summary of the thinking. The logs keep it in two fields, usually the same text twice: one copy is enough."""
    a = (event.get("reasoning_content") or "").strip()
    b = "\n".join(t.get("thinking") or "" for t in event.get("thinking_blocks") or []).strip()
    text = a if len(flat(a)) >= len(flat(b)) else b
    line, n = flat(text), len(flat(text)) // 2
    return line[:n].strip() if len(line) > 20 and line[:n].strip() == line[n:].strip() else text


def rows(model, copy):
    if copy:
        with gzip.open(copy, "rt", encoding="utf-8") as f:
            yield from map(json.loads, f)
        return
    address = next(r["log"] for r in csv.DictReader(open("runs.csv", encoding="utf-8")) if r["model"] == model)
    request = urllib.request.Request(address, headers={"User-Agent": "python-urllib"})
    with tarfile.open(fileobj=urllib.request.urlopen(request, timeout=120), mode="r|gz") as members:
        for member in members:
            if member.name.rsplit("/", 1)[-1] == "output.jsonl":
                yield from map(json.loads, members.extractfile(member))


def answers(row):
    """One answer of the model can ask for several tools. The thinking belongs to the answer, so it counts once."""
    tokens = {u["response_id"]: u for u in (row.get("metrics") or {}).get("token_usages") or []}
    seen, step = set(), 0
    for event in row.get("history") or []:
        answer = event.get("llm_response_id")
        if event.get("source") != "agent" or not answer:
            continue
        step += 1
        if answer not in seen:
            seen.add(answer)
            yield step, answer, event, tokens.get(answer), summary(event) or summary(event.get("llm_message") or {})


def main():
    model, name = sys.argv[1:3]
    texts, lines, no_count = {}, 0, 0
    with gzip.open(name + ".steps.csv.gz", "wt", encoding="utf-8", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["session", "step", "thinking tokens", "answer tokens", "words", "oops", "fingerprint", "tool", "response"])
        for row in rows(model, sys.argv[3] if len(sys.argv) > 3 else None):
            for step, answer, event, use, text in answers(row):
                n = use["reasoning_tokens"] if use else ""
                mark = hashlib.sha256(flat(text).encode()).hexdigest()[:12] if text else ""
                out.writerow([row["instance_id"], step, n, use["completion_tokens"] if use else "", words(text), len(OOPS.findall(text)), mark, event.get("tool_name") or "message", answer])
                lines, no_count = lines + 1, no_count + (use is None)
                if text and mark not in texts and (OOPS.search(text) or use and 0 < n <= 20):
                    texts[mark] = {"fingerprint": mark, "thinking tokens": n, "words": words(text), "text": text}
    with gzip.open(name + ".texts.jsonl.gz", "wt", encoding="utf-8") as f:
        f.writelines(json.dumps(t, ensure_ascii=False) + "\n" for t in texts.values())
    print(model, lines, "answers,", no_count, "without a token count,", len(texts), "different texts kept", flush=True)


if __name__ == "__main__":
    main()
