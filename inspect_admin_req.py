p = r"DIRE_PRO_MAX\app.py"
lines = open(p, encoding="utf-8").readlines()
for i in range(97, min(115, len(lines))):
    print(f"{i+1}: {lines[i]}", end="")
