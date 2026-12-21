"""社長共有PDFに押せるリンクを重ねる（文言・数字は変えない）。
python3 scripts/add_pdf_links.py → src/assets/dl/*.pdf を上書き（元のファイルは /tmp/pdfwork に退避）"""
import shutil, warnings
from pathlib import Path
warnings.filterwarnings("ignore")
import pymupdf as fitz

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://shacho.dsk-real.co.jp/"
LINE = "https://line.me/R/ti/p/@934yeqps"

def u(path, medium):
    return f"{SITE}{path}?utm_source=pdf&utm_medium={medium}"

# (検索する文字, リンク先パス or 完全URL)
RULES = {
    "shacho-checksheet.pdf": ("checksheet", [
        ("無料相談を予約する", "yoyaku.html"), ("yoyaku.html", "yoyaku.html"), ("1. 予約", "yoyaku.html"),
        ("LINEで気軽に質問", LINE), ("友だち追加だけでもOK", LINE),
        ("計算ツール・コラム", ""), ("退職金・相続税の試算", "")]),
    "shacho-houkoku-taishokukin.pdf": ("houkoku", [
        ("予約：", "yoyaku.html"), ("yoyaku.html", "yoyaku.html"), ("無料診断（オンライン30分）", "yoyaku.html"),
        ("解説記事", "column/yakuin-taishokukin-guide.html"), ("guide.html", "column/yakuin-taishokukin-guide.html")]),
    "yakuin-taishokukin-roadmap.pdf": ("roadmap", [
        ("tool/taishokukin.html", "tool/taishokukin.html"), ("kyousai-hikaku.html", "column/kyousai-hikaku.html"),
        ("社長の退職金準備の3つの方法", "column/kyousai-hikaku.html"),
        ("gijiroku.html", "column/yakuin-taishokukin-gijiroku.html"), ("議事録のひな形", "column/yakuin-taishokukin-gijiroku.html"),
        ("ご予約：", "yoyaku.html"), ("yoyaku.html", "yoyaku.html")]),
}

for name, (medium, rules) in RULES.items():
    src = ROOT / "src/assets/dl" / name
    bak = Path("/tmp/pdfwork") / name
    if not bak.exists(): shutil.copy(src, bak)
    doc = fitz.open(bak); n = 0
    for page in doc:
        for text, target in rules:
            url = target if target.startswith("http") else u(target, medium)
            for r in page.search_for(text):
                page.insert_link({"kind": fitz.LINK_URI, "from": r, "uri": url}); n += 1
    doc.save(src, garbage=3, deflate=True)
    print(name, "links:", n)
