from pathlib import Path

# Adulthood, Reviewed in One Sentence: one sentence, at most 25 words,
# in the voice of a product review of being an adult.
# R1 replacement (R1 rank 1460/1722): the chore-list angle saturated the
# field, so the angle changes to a body paradox. Three reversals in one
# breath: rest that fails, sitting that hurts, laundry finished yesterday
# already behind. 17 words, 110 characters, one sentence.
line = "Would not recommend: I'm tired after sleeping, sore after sitting, and behind on laundry I finished yesterday."

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line, encoding="utf-8")
