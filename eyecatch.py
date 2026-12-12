"""記事ごとの見出し画像（SNS共有画像・noteの見出し）を作る共通の部品。
写真素材は使わず、カテゴリごとの図（よく読まれる記事は記事専用の図）と題名で作る。
build.py（SNS共有画像）と scripts/gen_note_header.py（noteの見出し）から使う。"""
import math
from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/opentype/ipafont-gothic/ipag.ttf"
W0, H0 = 1280, 670  # この大きさで描いて、必要なら縮める
WHITE = (255, 255, 255); GOLD = (255, 210, 122); ORANGE = (226, 104, 44); SEAL = (214, 74, 60)

# カテゴリ: (上の色, 下の色, 図)
CATS = {
    "社長の退職金": ((13, 74, 135), (7, 42, 79), "fukuro"),
    "従業員の退職金": ((18, 110, 100), (8, 62, 56), "people"),
    "経営のお金": ((48, 60, 80), (22, 28, 40), "chart"),
    "相続・事業承継": ((150, 70, 40), (88, 36, 18), "house"),
    "相続税対策": ((128, 84, 28), (72, 44, 12), "dentaku"),
    "事業保障": ((70, 66, 110), (36, 33, 64), "shield"),
    "法人保険": ((92, 52, 140), (50, 26, 84), "kasa"),
    "社長の年金": ((13, 74, 135), (7, 42, 79), "calendar"),
    "自己紹介": ((13, 74, 135), (7, 42, 79), None),
}
# よく読まれる記事は記事専用の図（ops/daily-log.md の上位から。2026-12-12）
SLUG_ICON = {
    "yakuin-taishokukin-gijiroku": "gijiroku",
    "yakuin-taishokukin-bunkatsu": "bunkatsu",
    "taininn-komon-ryou": "komon",
    "miharai-yakuin-housyu-souzoku": "miharai",
    "shain-shibou-tetsuzuki": "tetsuzuki",
    "juugyouin-shibou-taishokukin": "kitei_hana",
    "shomen-ketsugi-taishokukin": "shomen",
    "shasou-hiyou": "kuge",
    "shoukibo-kyousai-uketori": "kyousai",
    "yakuin-housyu-gengaku-gijiroku": "gengaku",
    "yakuin-housyu-gijiroku": "gijiroku",
}

# 題名のことばで図を選ぶ（上から順に見る）。どれにも当たらなければカテゴリの図
KEYWORD_ICON = [
    ("議事録", "gijiroku"), ("書面決議", "shomen"), ("減額", "gengaku"), ("顧問", "komon"),
    ("共済", "kyousai"), ("分割払", "bunkatsu"), ("分割支給", "bunkatsu"), ("年金", "calendar"),
    ("手続き", "tetsuzuki"), ("期限", "tetsuzuki"), ("チェック", "tetsuzuki"),
    ("保険", "kasa"), ("相続", "house"), ("贈与", "house"), ("承継", "house"), ("自社株", "house"),
    ("給与", "people"), ("社員", "people"), ("従業員", "people"), ("福利厚生", "people"), ("賞与", "people"), ("採用", "people"),
    ("退職金", "fukuro"), ("報酬", "fukuro"),
    ("税", "dentaku"), ("申告", "dentaku"), ("控除", "dentaku"), ("経理", "dentaku"), ("決算", "dentaku"), ("仕訳", "dentaku"),
]

S = 2  # 2倍で描いて縮小し、線をなめらかにする
LW = 7 * S


def font(sz):
    return ImageFont.truetype(FONT, sz)


class Pen:
    def __init__(self, d, cx, cy):
        self.d, self.cx, self.cy = d, cx, cy

    def p(self, x, y):
        return (self.cx + x * S, self.cy + y * S)

    def box(self, x0, y0, x1, y1, col=WHITE, r=14, w=LW, fill=None):
        self.d.rounded_rectangle([self.p(x0, y0), self.p(x1, y1)], radius=r * S, outline=col, width=w, fill=fill)

    def line(self, pts, col=WHITE, w=LW):
        self.d.line([self.p(*q) for q in pts], fill=col, width=w, joint="curve")

    def oval(self, x0, y0, x1, y1, col=WHITE, w=LW, fill=None):
        self.d.ellipse([self.p(x0, y0), self.p(x1, y1)], outline=col, width=w, fill=fill)

    def poly(self, pts, fill=None, col=None, w=LW):
        self.d.polygon([self.p(*q) for q in pts], fill=fill, outline=col, width=w if col else 0)

    def text(self, x, y, s, sz, col=WHITE):
        self.d.text(self.p(x, y), s, font=font(sz * S), fill=col, anchor="mm")


def _flower(g, x, y, r, col=WHITE):
    for k in range(6):
        a = k * math.pi / 3
        px, py = x + r * 0.9 * math.cos(a), y + r * 0.9 * math.sin(a)
        g.oval(px - r * 0.55, py - r * 0.55, px + r * 0.55, py + r * 0.55, col, LW - 2 * S)
    g.oval(x - r * 0.35, y - r * 0.35, x + r * 0.35, y + r * 0.35, GOLD, 1, fill=GOLD)


def _coin(g, x, y, r, col=GOLD):
    g.oval(x - r, y - r, x + r, y + r, col)
    g.text(x, y, "¥", int(r * 1.15), col)


# ---- 図（中心から ±200 の範囲に描く）----
def ic_gijiroku(g):
    g.box(-120, -160, 110, 140)
    for i in range(6):
        y = -120 + i * 46
        g.line([(-90, y), (80 if i % 3 != 2 else 10, y)], w=LW - 2 * S)
    g.line([(120, -150), (40, 40)], GOLD, LW * 2)
    g.poly([(40, 40), (28, 70), (55, 50)], fill=GOLD)
    g.oval(40, 70, 130, 160, SEAL, LW + 2 * S, fill=WHITE)
    g.text(85, 115, "印", 46, SEAL)


def ic_bunkatsu(g):
    g.box(-160, -130, 160, 150, r=16)
    g.line([(-160, -70), (160, -70)])
    for x in (-90, 90):
        g.line([(x, -160), (x, -110)])
    for i, lab in enumerate(["1回目", "2回目", "3回目"]):
        x = -95 + i * 95
        _coin(g, x, 5, 35)
        g.text(x, 85, lab, 26)


def ic_komon(g):
    g.box(-170, -150, 60, -20, r=40)
    g.poly([(-120, -24), (-140, 30), (-80, -24)], fill=WHITE)
    for i in range(3):
        g.oval(-110 + i * 55, -95, -90 + i * 55, -75, fill=WHITE, w=1)
    g.box(-30, 20, 170, 140, GOLD, r=40)
    g.poly([(120, 136), (145, 185), (90, 136)], fill=GOLD)
    g.text(70, 80, "助言", 44, GOLD)


def ic_miharai(g):
    g.box(-150, -110, 150, 110, r=10)
    g.line([(-150, -110), (0, 10), (150, -110)])
    g.oval(70, 40, 170, 140, GOLD, fill=None)
    g.text(120, 90, "¥", 56, GOLD)
    g.text(-60, 160, "未払の報酬", 32)


def ic_tetsuzuki(g):
    g.box(-150, -160, 80, 150)
    for i in range(4):
        y = -110 + i * 65
        g.d.rectangle([g.p(-120, y), g.p(-90, y + 30)], outline=WHITE, width=LW - 2 * S)
        if i < 2:
            g.line([(-116, y + 14), (-106, y + 26), (-86, y - 2)], GOLD)
        g.line([(-70, y + 15), (50, y + 15)], w=LW - 2 * S)
    g.oval(40, 30, 180, 170, GOLD)
    g.line([(110, 100), (110, 55)], GOLD)
    g.line([(110, 100), (145, 120)], GOLD)


def ic_kitei_hana(g):
    g.box(-150, -150, 50, 130)
    for i in range(4):
        y = -40 + i * 45
        g.line([(-120, y), (20 if i % 3 != 2 else -40, y)], w=LW - 2 * S)
    g.text(-50, -100, "規程", 38)
    g.line([(110, 160), (110, 20)])
    g.line([(110, 100), (150, 70)])
    _flower(g, 110, -20, 55)


def ic_shomen(g):
    for x, y in [(-170, -120), (-55, -150), (60, -120)]:
        g.box(x, y, x + 110, y + 150, r=10)
        for j in range(3):
            g.line([(x + 20, y + 30 + j * 25), (x + 90, y + 30 + j * 25)], w=LW - 3 * S)
        g.line([(x + 30, y + 115), (x + 50, y + 135), (x + 85, y + 95)], GOLD)
    g.text(0, 120, "全員の同意", 36)


def ic_kuge(g):
    g.poly([(-120, 160), (120, 160), (80, 60), (-80, 60)], col=WHITE)
    for x, y, r in [(-80, -40, 50), (0, -100, 58), (80, -40, 50)]:
        g.line([(x, y + r), (x * 0.4, 60)], w=LW - 2 * S)
        _flower(g, x, y, r)


def ic_kyousai(g):
    def stack(x, n, col):
        for i in range(n):
            y = 120 - i * 26
            g.oval(x - 45, y - 14, x + 45, y + 14, col, LW - 2 * S)
    stack(-110, 8, GOLD); stack(0, 4, WHITE); stack(110, 3, WHITE)
    g.text(-110, 170, "一括", 30, GOLD); g.text(0, 170, "併用", 30); g.text(110, 170, "分割", 30)


def ic_gengaku(g):
    g.line([(-170, -150), (-170, 150), (170, 150)])
    for i, h in enumerate([230, 230, 230, 140, 140]):
        x = -140 + i * 62
        g.d.rectangle([g.p(x, 150 - h), g.p(x + 40, 150)], outline=WHITE if i < 3 else GOLD, width=LW - 2 * S)
    g.line([(-40, -120), (70, -30)], GOLD)
    g.poly([(90, -14), (40, -24), (78, -62)], fill=GOLD)


# ---- カテゴリの図 ----
def ic_fukuro(g):  # 社長の退職金：お金の袋
    g.d.chord([g.p(-140, -60), g.p(140, 180)], 0, 360, outline=WHITE, width=LW)
    g.line([(-45, -55), (-62, -112)]); g.line([(45, -55), (62, -112)])
    g.d.arc([g.p(-62, -150), g.p(62, -74)], 180, 360, fill=WHITE, width=LW)
    g.line([(-55, -72), (55, -72)], GOLD, LW + 4 * S)
    g.text(0, 70, "¥", 110, GOLD)


def ic_people(g):  # 従業員の退職金：社員と¥
    for x, sc in [(-110, 0.85), (110, 0.85), (0, 1.0)]:
        r = 42 * sc
        g.oval(x - r, -90 * sc - r, x + r, -90 * sc + r)
        g.d.arc([g.p(x - 85 * sc, -20 * sc), g.p(x + 85 * sc, 150 * sc)], 180, 360, fill=WHITE, width=LW)
    g.line([(-190, 75), (190, 75)])
    _coin(g, 130, 140, 42)


def ic_chart(g):  # 経営のお金：上がる棒グラフ
    g.line([(-170, -150), (-170, 150), (170, 150)])
    for i, h in enumerate([80, 130, 175, 230]):
        x = -140 + i * 75
        g.d.rectangle([g.p(x, 150 - h), g.p(x + 45, 150)], outline=WHITE if i < 3 else GOLD, width=LW - 2 * S)
    g.line([(-130, 20), (-20, -50), (40, -20), (130, -130)], GOLD)
    g.poly([(150, -150), (100, -138), (138, -100)], fill=GOLD)


def ic_house(g):  # 相続・事業承継：家と、次の世代へ渡す矢印
    g.line([(-150, -20), (0, -150), (150, -20)])
    g.box(-115, -45, 115, 100, r=6)
    g.box(-30, 20, 30, 100, r=4, w=LW - 2 * S)
    g.line([(-150, 160), (130, 160)], GOLD)
    g.poly([(170, 160), (120, 135), (120, 185)], fill=GOLD)


def ic_dentaku(g):  # 相続税対策：電卓
    g.box(-120, -170, 120, 170, r=20)
    g.box(-90, -140, 90, -70, GOLD, r=8, w=LW - 2 * S)
    g.text(40, -105, "¥", 40, GOLD)
    for r_ in range(4):
        for c in range(3):
            x, y = -75 + c * 60, -35 + r_ * 50
            g.box(x, y, x + 30, y + 30, r=6, w=LW - 3 * S)


def ic_shield(g):  # 事業保障：盾とチェック
    g.poly([(0, -170), (150, -110), (140, 40), (0, 170), (-140, 40), (-150, -110)], col=WHITE)
    g.line([(-65, 0), (-15, 55), (75, -55)], GOLD, LW + 4 * S)


def ic_kasa(g):  # 法人保険：傘
    g.d.chord([g.p(-180, -150), g.p(180, 60)], 180, 360, outline=WHITE, width=LW)
    g.line([(0, -45), (0, 130)])
    g.d.arc([g.p(0, 100), g.p(60, 160)], 0, 180, fill=WHITE, width=LW)
    g.line([(-60, -45), (-30, -150)], w=LW - 3 * S); g.line([(60, -45), (30, -150)], w=LW - 3 * S)
    _coin(g, -110, 120, 40)


def ic_calendar(g):  # 社長の年金
    g.box(-160, -130, 160, 150, r=16)
    g.line([(-160, -70), (160, -70)])
    for x in (-90, 90):
        g.line([(x, -160), (x, -110)])
    g.text(0, 40, "年金", 70, GOLD)


ICONS = {k[3:]: v for k, v in globals().items() if k.startswith("ic_")}


# ---- 題名の折り返し ----
NO_TAIL = set("（「『(")
NO_HEAD = set("、。・）」』ー？！ぁぃぅぇぉっゃゅょァィゥェォッャュョ％%")
BREAK_AFTER = set("のとをにはでがへや、・")


def _tokens(s):
    out = []
    for ch in s:
        if out and (ch.isascii() and ch not in " " and out[-1][-1].isascii() or ch in "，,．." and out[-1][-1].isdigit()
                    or ch in "万億円%％" and out[-1][-1].isdigit()
                    or out[-1] in ("お", "ご") and "\u4e00" <= ch <= "\u9fff"):
            out[-1] += ch
        else:
            out.append(ch)
    return out


def _hira(ch):
    return "\u3041" <= ch <= "\u309f"


def _good_break(prev, nxt, before=""):
    """prev の後ろ、nxt の前で切ってよいか。助詞の後ろで、次が漢字・カタカナ・英数字なら良い区切り。"""
    if nxt[0] in NO_HEAD or prev[-1] in NO_TAIL:
        return -1
    if nxt[0] in NO_TAIL:
        return 2
    if prev[-1] in "、・":
        return 3
    if prev[-1] in BREAK_AFTER and not _hira(nxt[0]):
        return 2
    if prev[-1] in "がはをにでとの" and len(prev) == 1 and before and not _hira(before[-1]):
        return 1.5
    if _hira(prev[-1]) and not _hira(nxt[0]):
        return 1
    return 0


def wrap(d, text, f, width):
    """行の長さがそろい、区切りのよい所で切れるように折り返す（動的計画法）。"""
    toks = _tokens(text)
    n = len(toks)
    wd = lambda i, j: d.textlength("".join(toks[i:j]), font=f)
    brk = {0: 0, n: 0}
    for j in range(1, n):
        sc = _good_break(toks[j - 1], toks[j], toks[j - 2] if j >= 2 else "")
        brk[j] = None if sc < 0 else {3: 0, 2: 1, 1.5: 3, 1: 5, 0: 16}[sc]
    INF = float("inf")
    best = [INF] * (n + 1); prev = [0] * (n + 1); best[0] = 0
    for j in range(1, n + 1):
        if brk[j] is None:
            continue
        for i in range(j - 1, -1, -1):
            if brk[i] is None:
                continue
            w = wd(i, j)
            if w > width:
                break
            slack = (width - w) / width
            cost = 4 + brk[j] + (slack * slack * 10 if j < n else (8 if w < width * 0.3 else 0))
            if best[i] + cost < best[j]:
                best[j], prev[j] = best[i] + cost, i
    if best[n] == INF:  # 1語が長すぎるときは文字で切る
        return [text]
    lines, j = [], n
    while j > 0:
        lines.append("".join(toks[prev[j]:j])); j = prev[j]
    return lines[::-1]


def fit_title(d, title, width, max_lines=3):
    """大きい字から順に試し、3行以内で、2文字だけの行が出ない大きさを選ぶ。"""
    parts = [p.strip() for p in title.split("：", 1) if p.strip()]
    fallback = None
    for split in ([parts, [title]] if len(parts) > 1 else [[title]]):
        for size in range(60, 40, -2):
            f = font(size * S)
            lines = [l for p in split for l in wrap(d, p, f, width * S)]
            if len(lines) <= max_lines:
                if all(len(l) > 2 for l in lines):
                    return size, lines
                fallback = fallback or (size, lines)
    if fallback:
        return fallback
    lines = lines[:max_lines]
    lines[-1] = lines[-1][:-1] + "…"
    return size, lines


def draw(cat, title=None, lines=None, slug=None, byline="株式会社DSK ／ 独立系FP 五十嵐大輔", photo=None, size=(1200, 630), label=None):
    """cat: カテゴリ名。title から自動で折り返すか、lines で行を指定する。photo を渡すと右に写真（自己紹介用）。"""
    top, bot, icon = CATS.get(cat, CATS["経営のお金"])
    if slug in SLUG_ICON:
        icon = SLUG_ICON[slug]
    elif icon and title and cat != "自己紹介":
        icon = next((ic for kw, ic in KEYWORD_ICON if kw in title), icon)
    im = Image.new("RGB", (W0 * S, H0 * S)); d = ImageDraw.Draw(im)
    for y in range(H0 * S):
        k = y / (H0 * S)
        d.line([(0, y), (W0 * S, y)], fill=tuple(int(a + (b - a) * k) for a, b in zip(top, bot)))
    if photo:
        ph = Image.open(photo).convert("RGB").resize((536 * S, 670 * S))
        mask = Image.new("L", ph.size, 255); md = ImageDraw.Draw(mask)
        for x in range(140 * S):
            md.line([(x, 0), (x, ph.size[1])], fill=int(255 * x / (140 * S)))
        im.paste(ph, ((W0 - 536) * S, 0), mask)
    elif icon:
        cx, cy = 960 * S, 330 * S
        ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(ov).ellipse([cx - 250 * S, cy - 250 * S, cx + 250 * S, cy + 250 * S], fill=(255, 255, 255, 28))
        im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB"); d = ImageDraw.Draw(im)
        ICONS[icon](Pen(d, cx, cy))
    d.text((70 * S, 150 * S), label or cat, font=font(34 * S), fill=GOLD)
    if lines:
        sz = 62
        while max(d.textlength(l, font=font(sz * S)) for l in lines) > 640 * S:
            sz -= 2
    else:
        sz, lines = fit_title(d, title, 600)
    y = 225 if len(lines) <= 2 else 215
    for ln in lines:
        d.text((70 * S, y * S), ln, font=font(sz * S), fill=WHITE, stroke_width=S, stroke_fill=WHITE)
        y += sz + 22
    d.text((70 * S, 545 * S), byline, font=font(30 * S), fill=(230, 237, 245))
    d.rectangle([0, (H0 - 12) * S, W0 * S, H0 * S], fill=ORANGE)
    return im.resize(size, Image.LANCZOS)
