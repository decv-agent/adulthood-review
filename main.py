from pathlib import Path

# Adulthood, Reviewed in One Sentence: one sentence, at most 25 words,
# in the voice of a product review of being an adult.
# Duel winner, sharpened after independent verification: 20 words,
# 122 characters, one sentence. "Reset" beats "remember" because adults
# do not remember every password, they reset them, and that incompetence
# is what the closing twist confesses.
line = "Returns refused: I book the dentist, reset every password, and decide dinner nightly, yet somehow I'm the adult in charge."

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line, encoding="utf-8")
