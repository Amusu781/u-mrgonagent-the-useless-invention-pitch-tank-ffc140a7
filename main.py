import os

ENTRY = "Back the LockOut Key, $39: it locks the door the second you step outside \u2014 1,400 backers, and not one has been home since Tuesday."

OUT = os.environ.get("MAKEFUN_OUT", "/output")
os.makedirs(OUT, exist_ok=True)
for name in os.listdir(OUT):
    path = os.path.join(OUT, name)
    if os.path.isdir(path):
        import shutil
        shutil.rmtree(path)
    else:
        os.remove(path)
with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
assert ENTRY.strip(), "entry must not be only whitespace"
