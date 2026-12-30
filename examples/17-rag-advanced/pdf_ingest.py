from pathlib import Path
import sys,json
from pypdf import PdfReader
from raglib import chunks
path=Path(sys.argv[1])
for i,page in enumerate(PdfReader(path).pages,1):
    text=page.extract_text() or ""
    if not text.strip():
        print(f"Page {i}: no extractable text; review OCR",file=sys.stderr)
        continue
    for j,chunk in enumerate(chunks(text,100,20),1):
        print(json.dumps({"source":path.name,"page":i,"chunk":j,"text":chunk},ensure_ascii=False))
