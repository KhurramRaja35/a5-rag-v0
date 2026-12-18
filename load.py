import re
import sys
from collections import Counter
from pathlib import Path

from pypdf import PdfReader

from config import DOCS_DIR

SUPPORTED = {".txt", ".md", ".pdf"}

# Icon fonts ke ajeeb characters (jaise \ue092) text mein ghus jaate hain, unhein hata do.
PRIVATE_USE_RE = re.compile("[\ue000-\uf8ff]")


def _shape(line: str) -> str:
    # Line ka "naqsha": saare numbers ko # bana do. "03 / 17" aur "04 / 17" ek jaise ho jaate hain.
    return re.sub(r"\d+", "#", line.strip())


def clean_pages(pages: list[str]) -> list[str]:
    """PDF pages saaf karta hai: icon characters aur har page par dohrane wale header/footer hatata hai."""
    pages = [PRIVATE_USE_RE.sub("", page) for page in pages]
    if len(pages) < 4:
        return pages  # chhoti files mein dohrane ka andaza nahi lagta

    seen_on = Counter()
    for page in pages:
        for shape in {_shape(line) for line in page.splitlines() if line.strip()}:
            seen_on[shape] += 1

    # Jo line kam az kam 40 percent pages par aaye, woh header ya footer hai.
    limit = max(3, 0.4 * len(pages))
    repeated = {shape for shape, count in seen_on.items() if count >= limit}
    return ["\n".join(line for line in page.splitlines() if _shape(line) not in repeated)
            for page in pages]


def read_file(path: Path) -> str:
    if path.suffix.lower() == ".pdf":
        pages = clean_pages([page.extract_text() or "" for page in PdfReader(path).pages])
        # Har page ke upar "--- page N ---", taake citation ka page dhoondna aasan ho.
        parts = [f"--- page {n} ---\n{text.strip()}"
                 for n, text in enumerate(pages, start=1) if text.strip()]
        return "\n\n".join(parts)
    return path.read_text(encoding="utf-8")


def load_documents(folder: Path | None = None) -> list[dict]:
    """Folder ki har file se {"source": file ka naam, "text": poora text} banata hai."""
    folder = Path(folder or DOCS_DIR)
    if not folder.exists():
        raise FileNotFoundError(f"Documents folder not found: {folder}")

    docs = []
    for path in sorted(folder.iterdir()):  # sorted: har baar same tarteeb
        if path.suffix.lower() not in SUPPORTED:
            continue
        text = read_file(path).strip()
        if not text:
            # Scanned PDF ka text khali hota hai. Chup nahi, warning dikhao.
            print(f"WARNING: {path.name} has no readable text, skipped.", file=sys.stderr)
            continue
        docs.append({"source": path.name, "text": text})

    if not docs:
        raise FileNotFoundError(f"No .txt, .md or text .pdf documents found in {folder}")
    return docs