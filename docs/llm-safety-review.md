# Safety review of https://github.com/anthropics/skills/tree/main/skills/pdf

_Model: qwen2.5:3b (local, via Ollama), 2026-12-02. Input: SAFETY-PROMPT.md + vet.py evidence._

### 1. **Code execution**: 0 hit(s)

- **Evidence**: Not verified
- **Verdict**: INSTALL WITH LIMITS (review flagged lines; restrict tools/paths)

### 2. **Network & data exfiltration**: 2 hit(s)

- **Evidence**: 
  - **LICENSE.txt:4**: `http://www.apache.org/licenses/`
  - **LICENSE.txt:196**: `http://www.apache.org/licenses/LICENSE-2.0`
- **Verdict**: INSTALL WITH LIMITS (review flagged lines; restrict tools/paths)

### 3. **Credentials & secrets**: 1 hit(s)

- **Evidence**: 
  - **REFERENCE.md:341**: `qpdf --password=secret123 --decrypt encrypted.pdf decrypted.pdf`
- **Verdict**: INSTALL WITH LIMITS (review flagged lines; restrict tools/paths)

### 4. **File-system scope**: 16 hit(s)

- **Evidence**: 
  - **REFERENCE.md:77**: `fs.writeFileSync('modified.pdf', pdfBytes);`
  - **REFERENCE.md:138**: `fs.writeFileSync('created.pdf', pdfBytes);`
  - **REFERENCE.md:167**: `fs.writeFileSync('merged.pdf', mergedPdfBytes);`
  - **REFERENCE.md:489**: `with open("batch_merged.pdf", "wb") as output:`
  - **REFERENCE.md:501**: `with open(output_file, 'w', encoding='utf-8') as f:`
  - **REFERENCE.md:525**: `with open("cropped.pdf", "wb") as output:`
  - **REFERENCE.md:564**: `with open(f"chunk_{start_idx//chunk_size}.pdf", "wb") as output:`
  - **SKILL.md:42**: `with open("merged.pdf", "wb") as output:`
  - **... 8 more**
- **Verdict**: INSTALL WITH LIMITS (review flagged lines; restrict tools/paths)

### 5. **Prompt-injection & instructions**: 0 hit(s)

- **Evidence**: Not verified
- **Verdict**: INSTALL WITH LIMITS (review flagged lines; restrict tools/paths)

### 6. **Supply chain & maintenance**: 1 hit(s)

- **Evidence**: 
  - **SKILL.md:235**: `# Requires: pip install pytesseract pdf2image`
- **Verdict**: INSTALL WITH LIMITS (review flagged lines; restrict tools/paths)

### Final Verdict: INSTALL WITH LIMITS (review flagged lines; restrict tools/paths)
