"""Repeat the Latin trigram comparison against shuffled letters on both pre-key passes."""
import csv
import hashlib
import io
import math
import random
import re
from collections import Counter
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
CORPORA = {
    "Perseus": "4e832260a8483a320e38ce18f179de4e9cb3d1910c8fdab21d3b26d9bc6cafb8",
    "PROIEL": "ebdb468c2218f9378ec00e2a8ff61acbda03b336971286f5c9cd28f25330f228",
}
REPLACEMENTS = {c: s for s, chars in [
    ("ae", "æ"), ("oe", "œ"), ("e", "ęéèê"), ("a", "áàâäåã"),
    ("i", "íìîïj"), ("y", "ÿ"), ("o", "óòôö"), ("u", "úùûüũv"),
    ("n", "ñ"), ("c", "ç"), ("uu", "w"),
] for c in chars}
TABLE = str.maketrans(REPLACEMENTS)


def normalize(s):
    return re.sub("[^a-z]", "", s.lower().translate(TABLE))


def latin_model():
    triples, pairs = Counter(), Counter()
    symbols = set()
    for corpus, digest in CORPORA.items():
        url = (f"https://raw.githubusercontent.com/UniversalDependencies/UD_Latin-{corpus}"
               f"/r2.16/la_{corpus.lower()}-ud-train.conllu")
        with urlopen(url, timeout=30) as response:
            data = response.read()
        if hashlib.sha256(data).hexdigest() != digest:
            raise ValueError(f"Corpus digest differs for {corpus}")
        for line in io.StringIO(data.decode("utf-8")):
            fields = line.split("\t")
            if len(fields) < 4 or not fields[0].isdigit():
                continue
            word = normalize(fields[1])
            if word:
                padded = "^^" + word + "$"
                symbols.update(word + "$")
                for i in range(len(padded) - 2):
                    triples[padded[i:i+3]] += 1
                    pairs[padded[i:i+2]] += 1
    return triples, pairs, len(symbols)


def alphabet_runs(rows, column, key):
    runs = []
    current = ""
    for row in rows:
        letter = key.get(row[column])
        excluded = row["catalogue_example"] == "1"
        if row["clear_before"] == "1" or excluded or letter is None:
            runs.append(current)
            current = ""
        if letter and not excluded:
            current += normalize(letter)
        if row["clear_after"] == "1":
            runs.append(current)
            current = ""
    return [s for s in runs + [current] if len(s) >= 3]


def compare(runs, model):
    triples, pairs, size = model
    chars = list("".join(runs))
    indices = []
    offset = 0
    for run in runs:
        indices.extend(range(offset, offset + len(run) - 2))
        offset += len(run)
    scores = {}
    def score():
        text = "".join(chars)
        total = 0.0
        for i in indices:
            t = text[i:i+3]
            if t not in scores:
                scores[t] = math.log((triples[t] + 0.5) / (pairs[t[:2]] + 0.5 * size))
            total += scores[t]
        return total / len(indices)

    observed = score()
    rng = random.Random(20261206)
    exceedances = 0
    for _ in range(1999):
        rng.shuffle(chars)
        exceedances += score() >= observed
    return round(observed, 6), exceedances


def main():
    model = latin_model()
    with (ROOT / "alphabet_for_test.tsv").open() as f:
        key = {r["sign"]: r["letter"] for r in csv.DictReader(f, delimiter="\t")}
    with (ROOT / "transcription_passes.tsv").open() as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    for column, expected in [("first_sign", -2.916423), ("second_sign", -2.882139)]:
        observed, exceedances = compare(alphabet_runs(rows, column, key), model)
        if (observed, exceedances) != (expected, 0):
            raise ValueError(f"{column}: score {observed}, {exceedances} exceedances")
        print(f"{column}: {observed:.6f} nats per scored letter. {exceedances}/1999 shuffles reached it.")


if __name__ == "__main__":
    main()
