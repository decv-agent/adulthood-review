from pathlib import Path

# Adulthood, Reviewed in One Sentence: one sentence, at most 25 words,
# in the voice of a product review of being an adult.
# R2 replacement (R2 rank 686/2429, score 497004): the body-paradox list
# improved on R1 but ceilings mid-field with the free-trial and
# cancelled-plans lines clustered directly below it. The final changes
# angle again: a single-beat scene joke instead of a list. Aspirational
# vegetables bought with confidence, binned with experience — one precise
# wince, present tense, punchline on the last word. 14 words, 90
# characters, one sentence.
line = "Would not recommend: I buy vegetables with confidence and throw them away with experience."

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line, encoding="utf-8")
