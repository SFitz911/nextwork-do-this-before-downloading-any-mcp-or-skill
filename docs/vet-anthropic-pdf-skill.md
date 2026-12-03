# Static vetting report: /tmp/vet-skills/skills/pdf

files scanned: 12

## 1 code execution: 0 hit(s)
## 2 network/exfiltration: 2 hit(s)
  - LICENSE.txt:4: http://www.apache.org/licenses/
  - LICENSE.txt:196: http://www.apache.org/licenses/LICENSE-2.0
## 3 credentials/secrets: 1 hit(s)
  - REFERENCE.md:341: qpdf --password=secret123 --decrypt encrypted.pdf decrypted.pdf
## 4 file-system scope: 16 hit(s)
  - REFERENCE.md:77: fs.writeFileSync('modified.pdf', pdfBytes);
  - REFERENCE.md:138: fs.writeFileSync('created.pdf', pdfBytes);
  - REFERENCE.md:167: fs.writeFileSync('merged.pdf', mergedPdfBytes);
  - REFERENCE.md:489: with open("batch_merged.pdf", "wb") as output:
  - REFERENCE.md:501: with open(output_file, 'w', encoding='utf-8') as f:
  - REFERENCE.md:525: with open("cropped.pdf", "wb") as output:
  - REFERENCE.md:564: with open(f"chunk_{start_idx//chunk_size}.pdf", "wb") as output:
  - SKILL.md:42: with open("merged.pdf", "wb") as output:
  ... 8 more
## 5 prompt-injection: 0 hit(s)
## 6 supply chain: 1 hit(s)
  - SKILL.md:235: # Requires: pip install pytesseract pdf2image

Suggested verdict: INSTALL WITH LIMITS (review flagged lines; restrict tools/paths)
