import os
parts = []
parts.append("I wasn't late once. ")
parts.append("I was early ")
parts.append("43,199 times. ")
parts.append("HR calls that ")
parts.append("a pattern.")
entry = "".join(parts)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(entry)
print(entry)
