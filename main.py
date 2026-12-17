"""Write the make.fun contest entry to /output/entry.txt, falling back to output/entry.txt."""

from pathlib import Path

ENTRY = """Cold email formula that travels

Subject lines, pick one: Quick idea for [company], [Result] in [timeframe] for [company], [Mutual contact] thought we should talk, [Team] plus [problem] equals a short call.

Opener: Hi [First name], I saw [specific public detail] and noticed [team] is [doing the thing your product improves]. Most [role] I speak with hit [costly problem] when [trigger].

Bridge: We help [who] get [outcome] without [old way]. [Customer] cut [metric] by [number] in [timeframe].

Ask: Would a 15 minute call on [day] or [day] be useful? If not, reply no and I will not follow up.

Follow up on day three: Hi [First name], one line version. We get [outcome] for [company type] in [timeframe]. Want the short case study? Reply yes and I will send it.

Keep it under 120 words, one ask, no attachments, real placeholders only. Send Tuesday to Thursday morning."""

PRIMARY = Path("/output/entry.txt")
FALLBACK = Path("output/entry.txt")
MIN_CHARS = 850
MAX_CHARS = 970


def write_entry(text: str) -> Path:
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, expected {MIN_CHARS} to {MAX_CHARS}")
    for target in (PRIMARY, FALLBACK):
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
            return target
        except OSError:
            continue
    raise SystemExit("could not write the entry file")


if __name__ == "__main__":
    path = write_entry(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} characters)")
