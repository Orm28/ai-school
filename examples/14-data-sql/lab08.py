import csv,io
rows=list(csv.DictReader(io.StringIO("id,title\n1,Moon\n1,Moon\n2,\n3,Star")))
clean={r["id"]:r for r in rows if r["title"].strip()}
print(list(clean.values()))
