from pathlib import Path

# Adulthood, Reviewed in One Sentence: one sentence, at most 25 words,
# in the voice of a product review of being an adult.
# Duel winner: 20 words, 125 characters, one sentence. The contraction
# keeps the closing twist spoken and quotable.
line = "Returns refused: I book the dentist, remember every password, and decide dinner nightly, yet somehow I'm the adult in charge."

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line, encoding="utf-8")
