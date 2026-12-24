# Name: Krish Lalwani
# Roll Number: 10696
# Unit: 4
# Question Number: 4.2

import csv,json,statistics,html
import xml.etree.ElementTree as ET
from pathlib import Path
folder=Path(__file__).resolve().parent
fields=["ID","Name","Branch","Score","Status"]
source=folder/"students.csv"
if not source.exists():
    with source.open("w",newline="") as f:
        w=csv.writer(f); w.writerow(fields)
        for i,name in enumerate(["Asha","Ravi","Neha","Aman","Diya","Kiran","Meera","Raj","Isha","Dev","Tara","Om"]):
            score=35+i*5; w.writerow([i+1,name,["CSE","IT","ECE"][i%3],score,"Pass" if score>=40 else "Fail"])
with source.open() as f: rows=list(csv.DictReader(f))
for row in rows: row["Score"]=float(row["Score"])
summary={}
for branch in sorted({r["Branch"] for r in rows}):
    scores=[r["Score"] for r in rows if r["Branch"]==branch]
    summary[branch]=dict(mean=statistics.mean(scores),min=min(scores),max=max(scores),count=len(scores))
clean=[r for r in rows if r["Score"]>=60]
(folder/"cleaned.json").write_text(json.dumps({"summary":summary,"records":clean},indent=4))
root=ET.Element("students")
for row in clean:
    node=ET.SubElement(root,"student")
    for k,v in row.items(): ET.SubElement(node,k).text=str(v)
ET.indent(root); ET.ElementTree(root).write(folder/"cleaned.xml",encoding="utf-8",xml_declaration=True)
head="".join(f"<th>{k}</th>" for k in fields)
body="".join("<tr>"+"".join(f"<td>{html.escape(str(r[k]))}</td>" for k in fields)+"</tr>" for r in clean)
(folder/"report.html").write_text(f"<!doctype html><html><meta charset='utf-8'><title>Student report</title><style>body{{font-family:Arial}}table{{border-collapse:collapse}}td,th{{padding:10px;border:1px solid #aaa}}th{{background:#dbeafe}}</style><h1>Students scoring 60 or above</h1><table><tr>{head}</tr>{body}</table></html>")
print(summary); print("Exported",len(clean),"records")
