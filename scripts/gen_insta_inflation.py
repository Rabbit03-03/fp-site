"""Instagram カルーセル（1080x1350）：退職金3,000万円は20年後も3,000万円の価値があるか
python3 scripts/gen_insta_inflation.py  → insta/2026-12-inflation-1..5.jpg"""
import pathlib
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "insta"; OUT.mkdir(exist_ok=True)
B = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
R = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
W, H = 1080, 1350
NAVY, DEEP, ORANGE, INK, GRAY, PAPER = (13, 74, 135), (7, 42, 79), (226, 106, 44), (28, 36, 48), (96, 106, 120), (247, 249, 252)


def f(path, size): return ImageFont.truetype(path, size, index=0)


def text_c(d, y, s, font, fill):
    w = d.textlength(s, font=font); d.text(((W - w) / 2, y), s, font=font, fill=fill)


def base(page, dark=False):
    im = Image.new("RGB", (W, H), DEEP if dark else PAPER); d = ImageDraw.Draw(im)
    if dark:
        for y in range(H):
            k = y / H; d.line([(0, y), (W, y)], fill=tuple(int(a + (b - a) * k) for a, b in zip(NAVY, DEEP)))
    d.rectangle([0, H - 16, W, H], fill=ORANGE)
    foot = f(R, 30)
    d.text((70, H - 80), "株式会社DSK｜独立系FP 五十嵐大輔", font=foot, fill=(200, 212, 228) if dark else GRAY)
    pg = f"{page}/5"; d.text((W - 70 - d.textlength(pg, font=foot), H - 80), pg, font=foot, fill=(200, 212, 228) if dark else GRAY)
    return im, d


def s1():
    im, d = base(1, dark=True)
    d.text((70, 150), "社長の退職金", font=f(B, 44), fill=(246, 196, 120))
    y = 260
    for line in ["退職金3,000万円、", "20年後も", "3,000万円の価値", "がありますか？"]:
        d.text((70, y), line, font=f(B, 92), fill="white"); y += 125
    d.text((70, y + 60), "物価が上がる時代の、退職金の考え方", font=f(R, 42), fill=(214, 226, 240))
    d.text((70, H - 220), "→ めくって確認", font=f(B, 46), fill=(246, 196, 120))
    return im


def s2():
    im, d = base(2)
    d.text((70, 120), "物価は、実際に上がっています", font=f(B, 62), fill=INK)
    d.rounded_rectangle([70, 260, W - 70, 700], 28, fill="white", outline=(214, 222, 232), width=3)
    text_c(d, 300, "消費者物価指数（2025年平均）", f(R, 42), GRAY)
    text_c(d, 380, "前年比 +3.2%", f(B, 120), NAVY)
    text_c(d, 560, "2026年9月分も 前年同月比 +2.1%", f(R, 42), INK)
    y = 790
    for line in ["「物価は上がるもの」という前提で、", "老後のお金を考える必要が", "出てきています。"]:
        d.text((70, y), line, font=f(R, 48), fill=INK); y += 78
    d.text((70, H - 150), "出典：総務省 消費者物価指数", font=f(R, 30), fill=GRAY)
    return im


def s3():
    im, d = base(3)
    d.text((70, 120), "年2%の上昇が20年続くと", font=f(B, 64), fill=INK)
    d.text((70, 210), "※将来の予想ではなく、計算例です", font=f(R, 36), fill=GRAY)
    boxes = [("今の3,000万円で買えるもの", "約2,019万円分"), ("今と同じものを買うには", "約4,458万円")]
    y = 320
    for cap, val in boxes:
        d.rounded_rectangle([70, y, W - 70, y + 330], 28, fill="white", outline=(214, 222, 232), width=3)
        text_c(d, y + 50, "20年後、" + cap, f(R, 44), GRAY)
        text_c(d, y + 140, val, f(B, 110), ORANGE if "2,019" in val else NAVY)
        y += 380
    d.text((70, y + 20), "準備する期間と使う期間、", font=f(R, 46), fill=INK)
    d.text((70, y + 95), "その両方に物価の影響がかかります。", font=f(R, 46), fill=INK)
    return im


def s4():
    im, d = base(4)
    d.text((70, 120), "準備の手段は「性質」で分ける", font=f(B, 62), fill=INK)
    rows = [("受け取る額が\nおおむね決まっているもの", "現預金・共済・円建てで\n戻り額が決まる保険など", "計画は立てやすい。\n物価が上がると買える物は減る"),
            ("運用の結果で\n上下するもの", "iDeCoで投資信託を\n選ぶ場合など", "物価以上に増えることも、\n減ることもある")]
    y = 270
    for head, ex, note in rows:
        d.rounded_rectangle([70, y, W - 70, y + 430], 28, fill="white", outline=(214, 222, 232), width=3)
        d.multiline_text((110, y + 40), head, font=f(B, 50), fill=NAVY, spacing=14)
        d.multiline_text((110, y + 185), ex, font=f(R, 40), fill=INK, spacing=12)
        d.multiline_text((110, y + 315), note, font=f(R, 36), fill=GRAY, spacing=10)
        y += 460
    d.text((70, y + 10), "どちらが優れている、ではなく「偏り」を知ることが大切です。", font=f(R, 34), fill=INK)
    return im


def s5():
    im, d = base(5, dark=True)
    d.text((70, 170), "退任の時期から", font=f(B, 84), fill="white")
    d.text((70, 290), "逆算して見直す", font=f(B, 84), fill="white")
    y = 470
    for line in ["退職金の額は、退任の時期・役員報酬・", "準備の手段と一緒に決まっていきます。", "数年おきの見直しがおすすめです。"]:
        d.text((70, y), line, font=f(R, 44), fill=(214, 226, 240)); y += 72
    d.rounded_rectangle([70, 800, W - 70, 1080], 30, fill="white")
    text_c(d, 850, "初回30分・無料でご相談", f(B, 58), NAVY)
    text_c(d, 950, "プロフィールのリンクから", f(R, 46), INK)
    text_c(d, 1130, "保存しておくと、見直しのときに便利です", f(R, 36), (246, 196, 120))
    return im


for i, fn in enumerate([s1, s2, s3, s4, s5], 1):
    fn().save(OUT / f"2026-12-inflation-{i}.jpg", quality=92)
print("ok")
