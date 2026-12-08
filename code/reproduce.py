"""Apply the Clavis and check every slot, word division and uncertainty mark."""
import csv
import re
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def records(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source, delimiter="\t"))


def lines(name):
    return [line for line in (ROOT / name).read_text(encoding="utf-8").splitlines()
            if line and not line.startswith("#")]


def check(condition, message):
    if not condition:
        raise ValueError(message)


def main():
    key_entries = records("key.tsv")
    key = {row["sign"]: row["value"] for row in key_entries}
    word_codes = {row["sign"] for row in key_entries if row["kind"] == "word or phrase"}
    check(len(key) == len(key_entries), "Duplicate key entry")
    slot_signs = []
    slot_lines = []
    mechanical = []
    clear_figures = {"136000", "3000"}
    used = set()
    for line in lines("transcription.txt"):
        label, tokens = line.split(None, 1)
        decoded = []
        for token in tokens.split():
            if token == "«clear»":
                decoded.append(token)
                continue
            sign, caret, ending = token.partition("^")
            slot_signs.append(token)
            slot_lines.append(label)
            if sign in clear_figures:
                value = sign
            else:
                value = key[sign]
                used.add(sign)
            decoded.append(value + caret + ending)
        mechanical.append(label + "  " + " | ".join(decoded))
    check(mechanical == lines("decryption.txt"), "Mechanical decryption differs")
    check(used == set(key), "Key contains unused signs")

    passes = records("transcription_passes.tsv")
    check(len(slot_signs) == len(passes) == 352, "Slot count differs")
    for i, row in enumerate(passes, 1):
        check(int(row["slot"]) == i and row["line"] == slot_lines[i - 1],
              f"Transcriptions disagree on numbering at slot {i}")
    sign_edits = sum(r["first_sign"] != r["second_sign"] for r in passes)
    ending_edits = sum(r["first_ending"] != r["second_ending"] for r in passes)
    check((sign_edits, ending_edits) == (4, 1), "Pre-key collation differs")

    words = records("words.tsv")
    previous_span = None
    next_slot = 1
    editorial = []
    counts = Counter()
    for word in words:
        span = [int(n) for n in word["slots"].split("-")]
        start, end = span[0], span[-1]
        check(1 <= start <= end <= len(slot_signs), f"Invalid span {span}")
        if (start, end) != previous_span:
            check(start == next_slot, f"Gap or overlap at {span}")
            next_slot = end + 1
        else:
            sign = slot_signs[start - 1].partition("^")[0]
            check(start == end and sign in word_codes, f"Repeated span is not a word code at {span}")
        previous_span = (start, end)
        check(word["signs"].split() == slot_signs[start-1:end], f"Signs differ at {span}")
        grade, text = word["class"], word["reading"]
        if grade == "clear numeral":
            check(text in clear_figures and word["signs"] == text, "Clear figures differ")
        counts[grade] += 1
        prefix = {"sure": "", "clear numeral": "", "probable": "[?",
                  "restored": "[+", "unresolved": "["}[grade]
        editorial.append((prefix + text + ("]" if prefix else "")).lower())
    check(next_slot == len(slot_signs) + 1, "Uncounted final slot")

    reading = (ROOT / "reading_la.md").read_text(encoding="utf-8").split("\n\n")
    # Omit the heading, the notation guide, the final footnote and italic clear prose.
    latin = re.sub(r"\*[^*]+\*", " ", " ".join(reading[2:-1])).replace("¹", "")
    tokens = [token.strip(",.;:!").lower() for token in latin.split()]
    check([token for token in tokens if token] == editorial, "Latin text or hole marks differ")
    check(counts == {"sure": 91, "probable": 11, "restored": 14, "unresolved": 4,
                     "clear numeral": 2}, f"Word tally differs: {counts}")
    cipher_words = sum(counts.values()) - counts["clear numeral"]
    print(f"{len(slot_signs)} slots verified (including two clear numerals).")
    print(f"Pre-key passes differ at {sign_edits} signs and {ending_edits} superscript.")
    print(f"{counts['sure']}/{cipher_words} cipher words sure ({100*counts['sure']/cipher_words:.2f}%). "
          f"{counts['probable']} probable, {counts['restored']} restored, "
          f"{counts['unresolved']} unresolved.")


if __name__ == "__main__":
    main()
