import sys
from pypdf import PdfReader
r=PdfReader(sys.argv[1]); out=open(sys.argv[2],'w')
for i,p in enumerate(r.pages):
    try: t=p.extract_text() or ''
    except Exception as e: t=f'[ERR {e}]'
    out.write(f'\n\n=== PAGE {i+1} ===\n'+t)
print(len(r.pages))
