"""AI Coworker One-Liner Sprint entry: one tight 110-character line."""
import os

line = "My AI coworker never sleeps, never eats, and still somehow takes credit for the meeting notes it hallucinated."
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(line)
print(line)
