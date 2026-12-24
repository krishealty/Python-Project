# Name: Krish Lalwani
# Roll Number: 10696
# Unit: 4
# Question Number: 4.1

from pathlib import Path
from collections import Counter
from datetime import datetime,timedelta
import re
folder=Path(__file__).resolve().parent
with (folder/"server.log").open("w") as f:
    for i in range(24):
        level,message=[("INFO","Server request completed"),("WARNING","Server request delayed"),("ERROR","Database request failed")][i%3]
        f.write(f"{datetime(2026,12,1,9)+timedelta(minutes=i):%Y-%m-%d %H:%M:%S} {level} {message}\n")
with (folder/"server.log").open("r") as f: text=f.read()
lines=text.splitlines(); words=text.split(); counts=Counter(line.split()[2] for line in lines)
frequent=Counter(re.findall(r"[A-Za-z]+",text.lower())).most_common(5)
report=f"Lines: {len(lines)}\nWords: {len(words)}\nCharacters: {len(text)}\n"+"\n".join(f"{k}: {counts[k]}" for k in ("INFO","WARNING","ERROR"))+"\nTop five words:\n"+"\n".join(f"{w}: {n}" for w,n in frequent)
with (folder/"report.txt").open("w") as f: f.write(report+"\n")
with (folder/"audit.txt").open("a") as f: f.write(f"{datetime.now().isoformat()} Analysis completed\n")
print(report)
