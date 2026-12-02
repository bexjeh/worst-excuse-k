import os

TEXT = "I rewrote your three paragraphs as a haiku, but sixteen syllables eloped to Vegas, so k is the whole poem."

# Angle: the k itself becomes the poem that ran away — haiku, sixteen syllables, Vegas, then the punchline lands on "k is the whole poem".

# Gate is 1..280 chars; self-check so a bad edit fails loudly before submit.
assert 1 <= len(TEXT) <= 280

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
