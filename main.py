import os

sentence = (
    "We didn't mean to strand you with the groceries; the latch clicked, "
    "the sofa looked warm, and frankly the spare in the junk drawer has "
    "had it too easy since 2019."
)

output_directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_directory, exist_ok=True)
with open(os.path.join(output_directory, "entry.txt"), "w", encoding="utf-8") as entry:
    entry.write(sentence)
