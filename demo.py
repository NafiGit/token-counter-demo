"""Toy BPE-style tokenizer: learn merges from a sample, then count tokens."""
from collections import Counter

SAMPLE = "low low low lower lowest newer newer wider"
END = "_"  # end-of-word marker


def merge(symbols, pair):
    out, i = [], 0
    while i < len(symbols):
        if tuple(symbols[i:i + 2]) == pair:
            out.append(symbols[i] + symbols[i + 1])
            i += 2
        else:
            out.append(symbols[i])
            i += 1
    return out


def train(text, num_merges):
    words = [list(w) + [END] for w in text.split()]
    merges = []
    for _ in range(num_merges):
        pairs = Counter(p for w in words for p in zip(w, w[1:]))
        if not pairs:
            break
        # Most frequent pair; ties break alphabetically so runs are repeatable.
        best = min(pairs, key=lambda p: (-pairs[p], p))
        merges.append(best)
        words = [merge(w, best) for w in words]
    return merges


def tokenize(text, merges):
    tokens = []
    for word in text.split():
        symbols = list(word) + [END]
        for pair in merges:
            symbols = merge(symbols, pair)
        tokens.extend(symbols)
    return tokens


def main():
    merges = train(SAMPLE, 10)
    print("merges:", " ".join("+".join(p) for p in merges))
    for text in ("low lower", "newest widest", "zebra"):
        tokens = tokenize(text, merges)
        print(f"{text!r}: chars={len(text)} tokens={len(tokens)} {tokens}")


if __name__ == "__main__":
    main()
