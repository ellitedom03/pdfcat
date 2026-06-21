#!/usr/bin/env python3
"""PDFcat — Concatenate PDF files. Author: HamdenTwins Digital. MIT. v1.0.0"""
import sys, argparse
from pathlib import Path
V="1.0.0"

def main():
    p = argparse.ArgumentParser(description=f"PDFcat v{V}")
    p.add_argument("files",nargs="+",help="PDF files to concatenate")
    p.add_argument("-o","--output",default="merged.pdf",help="Output file")
    a = p.parse_args()
    
    try:
        from pypdf import PdfWriter, PdfReader
    except ImportError:
        print("Install pypdf: pip install pypdf", file=sys.stderr); sys.exit(1)
    
    writer = PdfWriter()
    for f in a.files:
        if not Path(f).exists(): print(f"Not found: {f}", file=sys.stderr); sys.exit(1)
        reader = PdfReader(f)
        for page in reader.pages: writer.add_page(page)
        print(f"  + {f} ({len(reader.pages)} pages)")
    
    with open(a.output, "wb") as out: writer.write(out)
    print(f"  → {a.output} ({len(writer.pages)} pages total)")

if __name__=="__main__": main()
