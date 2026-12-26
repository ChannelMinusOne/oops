"""Reads an archive of the OpenHands Index: one session per line of output.jsonl."""
import gzip
import re
import tarfile
import urllib.request


def flat(x):
    if isinstance(x, str):
        return x
    if isinstance(x, dict):
        return flat(x.get("text") or x.get("content") or "")
    return "\n".join(filter(None, map(flat, x or [])))


def thinking(e):
    """The thinking is stored in up to three places, sometimes in two at once. We take the longest one and remember when there was a second."""
    places = [flat(e.get("reasoning_content")), "\n".join(b.get("thinking") or "" for b in e.get("thinking_blocks") or [] if isinstance(b, dict)),
              flat((e.get("responses_reasoning_item") or {}).get("content")) or flat((e.get("responses_reasoning_item") or {}).get("summary"))]
    full = [p for p in places if p.strip()]
    best = max(full, key=len, default="")
    half = len(best) // 2
    twice = len(best) > 40 and best[:half].strip() == best[half:].strip()
    return best[:half] if twice else best, len(full) > 1, twice


def words(text):
    return sum(bool(re.search(r"[^\W_]", w)) for w in text.split())


def lines(address):
    if address.endswith(".jsonl.gz"):
        yield from gzip.open(address)
        return
    request = urllib.request.Request(address, headers={"User-Agent": "python-urllib"})
    with tarfile.open(fileobj=urllib.request.urlopen(request, timeout=120), mode="r|gz") as archive:
        for member in archive:
            if member.name.rsplit("/", 1)[-1] == "output.jsonl":
                yield from archive.extractfile(member)
                return
