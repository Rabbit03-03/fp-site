"""Instagram カルーセル（1080x1350）2本
1) 小規模企業共済の掛金は増額・減額できる（12/16投稿）→ insta/2026-12-kyousai-1..5.jpg
2) 退職金の源泉徴収票 令和8年から従業員分も税務署へ（12/19投稿）→ insta/2026-12-gensen-1..5.jpg
数字・日付は記事（shoukibo-kyousai-kakekin-henkou / taishoku-gensen-choushuuhyou）にあるものだけを使う。
python3 scripts/gen_insta_1216_1219.py"""
import pathlib
from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "insta"; OUT.mkdir(exist_ok=True)
B = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
R = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
W, H = 1080, 1350
NAVY, DEEP, ORANGE, INK, GRAY, PAPER = (13, 74, 135), (7, 42, 79), (226, 106, 44), (28, 36, 48), (96, 106, 120), (247, 249, 252)
GOLD, PALE = (246, 196, 120), (214, 226, 240)
N = 5


def f(path, size): return ImageFont.truetype(path, size, index=0)


def text_c(d, y, s, font, fill):
    w = d.textlength(s, font=font); d.text(((W - w) / 2, y), s, font=font, fill=fill)


def base(page, dark=False):
    im = Image.new("RGB", (W, H), DEEP if dark else PAPER); d = ImageDraw.Draw(im)
    if dark:
        for y in range(H):
            k = y / H; d.line([(0, y), (W, y)], fill=tuple(int(a + (b - a) * k) for a, b in zip(NAVY, DEEP)))
    d.rectangle([0, H - 16, W, H], fill=ORANGE)
    foot = f(R, 30); c = (200, 212, 228) if dark else GRAY
    d.text((70, H - 80), "株式会社DSK｜独立系FP 五十嵐大輔", font=foot, fill=c)
    pg = f"{page}/{N}"; d.text((W - 70 - d.textlength(pg, font=foot), H - 80), pg, font=foot, fill=c)
    return im, d


def card(d, y, h): d.rounded_rectangle([70, y, W - 70, y + h], 28, fill="white", outline=(214, 222, 232), width=3)


def lines(d, x, y, arr, font, fill, step):
    for s in arr: d.text((x, y), s, font=font, fill=fill); y += step
    return y


def cover(page, kicker, title, sub):
    im, d = base(page, dark=True)
    d.text((70, 150), kicker, font=f(B, 44), fill=GOLD)
    y = lines(d, 70, 260, title, f(B, 88), "white", 120)
    lines(d, 70, y + 50, sub, f(R, 42), PALE, 64)
    d.text((70, H - 220), "→ めくって確認", font=f(B, 46), fill=GOLD)
    return im


def cta(page, head, body, save):
    im, d = base(page, dark=True)
    y = lines(d, 70, 170, head, f(B, 80), "white", 115)
    lines(d, 70, y + 40, body, f(R, 44), PALE, 72)
    d.rounded_rectangle([70, 820, W - 70, 1090], 30, fill="white")
    text_c(d, 870, "初回30分・無料でご相談", f(B, 58), NAVY)
    text_c(d, 965, "プロフィールのリンクから", f(R, 46), INK)
    text_c(d, 1135, save, f(R, 36), GOLD)
    return im


# ---- 1) 小規模企業共済 ----
def k1(): return cover(1, "社長の退職金", ["小規模企業共済、", "掛金は", "あとから変えられる？"], ["増やす・減らすの手続きと", "決める前に考えたいこと"])


def k2():
    im, d = base(2)
    d.text((70, 120), "掛金は加入後も変えられます", font=f(B, 60), fill=INK)
    card(d, 260, 420)
    text_c(d, 300, "掛金月額の範囲", f(R, 44), GRAY)
    text_c(d, 380, "1,000円〜7万円", f(B, 112), NAVY)
    text_c(d, 550, "500円単位で増額・減額できます", f(R, 44), INK)
    y = lines(d, 70, 760, ["手続きは「掛金月額変更（増額・減額）", "申込書」か、マイナンバーカードを", "使ったオンライン手続きで。"], f(R, 46), INK, 76)
    d.text((70, H - 150), "出典：中小機構「小規模企業共済の掛金」", font=f(R, 30), fill=GRAY)
    return im


def k3():
    im, d = base(3)
    d.text((70, 120), "増額すると、控除も増える", font=f(B, 62), fill=INK)
    card(d, 260, 470)
    text_c(d, 300, "中小機構の試算", f(R, 42), GRAY)
    text_c(d, 370, "課税される所得400万円の人が", f(R, 44), INK)
    text_c(d, 440, "掛金月額を1万円にすると", f(R, 44), INK)
    text_c(d, 540, "節税額 年36,500円", f(B, 92), ORANGE)
    lines(d, 70, 800, ["増やした分だけ所得控除が増えます。", "その年の控除に入れたいときは、", "手続きの締切に注意します。"], f(R, 46), INK, 76)
    d.text((70, H - 150), "※試算は中小機構によるもの。実際の額は人により異なります", font=f(R, 30), fill=GRAY)
    return im


def k4():
    im, d = base(4)
    d.text((70, 120), "苦しい年は「解約」より「減額」", font=f(B, 58), fill=INK)
    rows = [("増額を考えたいとき", ["役員報酬が上がり、税負担が増えた", "受け取りまで続けられる", "会社の退職金だけでは足りない"]),
            ("減額を考えたいとき", ["掛金が家計を圧迫している", "資金繰りで報酬を一時的に下げた", "解約より、少額でも続けたい"])]
    y = 250
    for head, items in rows:
        card(d, y, 400)
        d.text((110, y + 36), head, font=f(B, 50), fill=NAVY)
        lines(d, 110, y + 130, ["・" + s for s in items], f(R, 40), INK, 78)
        y += 430
    lines(d, 70, y + 10, ["加入期間が短いうちに解約すると、", "掛金の合計を下回ることがあります。"], f(R, 38), INK, 60)
    return im


def k5(): return cta(5, ["役員報酬と", "セットで決める"], ["掛金の額は、役員報酬や退任の時期と", "あわせて考えると決めやすくなります。"], "保存しておくと、見直しのときに便利です")


# ---- 2) 退職所得の源泉徴収票 ----
def g1(): return cover(1, "経理・総務の方へ", ["退職金の", "源泉徴収票、", "2026年から変わります"], ["従業員の分も、", "税務署への提出が必要に"])


def g2():
    im, d = base(2)
    d.text((70, 120), "税務署に出すのは誰の分？", font=f(B, 62), fill=INK)
    rows = [("2025年12月31日以前に\n支払うべき退職金", "法人の役員の分だけ", NAVY), ("2026年1月1日以後に\n支払うべき退職金", "従業員も含めて全員", ORANGE)]
    y = 270
    for head, val, col in rows:
        card(d, y, 360)
        d.multiline_text((110, y + 40), head, font=f(R, 44), fill=GRAY, spacing=14)
        d.text((110, y + 200), val, font=f(B, 76), fill=col)
        y += 400
    lines(d, 70, y + 10, ["本人に渡すのは、これまでどおり全員です。"], f(R, 44), INK, 70)
    d.text((70, H - 150), "出典：国税庁 タックスアンサーNo.7421", font=f(R, 30), fill=GRAY)
    return im


def g3():
    im, d = base(3)
    d.text((70, 120), "いつまでに、どこへ", font=f(B, 64), fill=INK)
    rows = [("退職した本人", "退職後1か月以内"), ("税務署", "退職後1か月以内\n（その年の分をまとめて翌年1月31日までも可）"), ("市区町村", "2026年1月1日以後に支払う分は\n当分の間、提出を省略できる")]
    y = 250
    for who, when in rows:
        card(d, y, 260)
        d.text((110, y + 36), who, font=f(B, 52), fill=NAVY)
        d.multiline_text((110, y + 115), when, font=f(R, 40), fill=INK, spacing=12)
        y += 290
    d.text((70, y + 10), "出典：国税庁 令和8年分 法定調書の作成と提出の手引", font=f(R, 30), fill=GRAY)
    return im


def g4():
    im, d = base(4)
    d.text((70, 120), "年明けの法定調書の時期に", font=f(B, 62), fill=INK)
    card(d, 260, 420)
    text_c(d, 300, "2026年中に退職した人の分をまとめて出すなら", f(R, 38), GRAY)
    text_c(d, 380, "2027年1月31日", f(B, 108), ORANGE)
    text_c(d, 540, "が期限の目安（この日は日曜日）", f(R, 42), INK)
    lines(d, 70, 760, ["給与の源泉徴収票などと一緒に準備すると", "漏れが減ります。今年退職金を払った人を", "いまのうちに一覧にしておきましょう。"], f(R, 44), INK, 74)
    d.text((70, H - 150), "※日曜日の期限の扱いは、税務署・顧問税理士にご確認ください", font=f(R, 30), fill=GRAY)
    return im


def g5(): return cta(5, ["退職金の決め方も", "あわせて確認を"], ["役員・従業員の退職金の額や", "準備のしかたも、ご相談いただけます。"], "経理・総務のご担当者さまからのご相談もどうぞ")


for name, fns in [("kyousai", [k1, k2, k3, k4, k5]), ("gensen", [g1, g2, g3, g4, g5])]:
    for i, fn in enumerate(fns, 1):
        fn().save(OUT / f"2026-12-{name}-{i}.jpg", quality=92)
print("ok")
