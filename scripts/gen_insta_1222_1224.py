"""Instagram カルーセル（1080x1350）2本
1) 賞与支払届（12/22投稿）→ insta/2026-12-shouyo-1..5.jpg
2) 事前確定届出給与の届出（12/24投稿）→ insta/2026-12-jizen-1..5.jpg
数字・日付は記事（shouyo-shiharai-todoke-kakikata / jizen-kakutei-todokede-kakikata）にあるものだけを使う。
python3 scripts/gen_insta_1222_1224.py"""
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



# ---- 1) 賞与支払届 ----
def s1(): return cover(1, "経理・総務の方へ", ["ボーナスを払ったら", "5日以内に", "出す届出"], ["健康保険・厚生年金保険", "被保険者賞与支払届"])


def s2():
    im, d = base(2)
    d.text((70, 120), "期限は支払日から5日以内", font=f(B, 62), fill=INK)
    card(d, 260, 420)
    text_c(d, 300, "提出期限", f(R, 44), GRAY)
    text_c(d, 380, "支払日から5日以内", f(B, 96), ORANGE)
    text_c(d, 540, "提出先は日本年金機構", f(R, 44), INK)
    lines(d, 70, 760, ["年4回以上払う賞与は対象外。", "予定月に誰にも払わなかったときは", "「賞与不支給報告書」を出します。"], f(R, 46), INK, 76)
    d.text((70, H - 150), "出典：日本年金機構「従業員に賞与を支給したときの手続き」", font=f(R, 30), fill=GRAY)
    return im


def s3():
    im, d = base(3)
    d.text((70, 120), "書く金額は「税引き前」", font=f(B, 62), fill=INK)
    card(d, 260, 440)
    text_c(d, 300, "総支給額から1,000円未満を切り捨て", f(R, 42), GRAY)
    text_c(d, 380, "301,500円", f(B, 80), INK)
    text_c(d, 480, "↓", f(B, 60), GRAY)
    text_c(d, 560, "301,000円", f(B, 96), ORANGE)
    lines(d, 70, 780, ["これが「標準賞与額」。", "保険料と将来の年金の計算に使われ、", "保険料は会社と社員が半分ずつ負担します。"], f(R, 44), INK, 74)
    return im


def s4():
    im, d = base(4)
    d.text((70, 120), "標準賞与額の上限", font=f(B, 64), fill=INK)
    rows = [("健康保険", "年度の累計で573万円", "4月1日〜翌年3月31日"), ("厚生年金保険", "1か月あたり150万円", "同じ月に2回払ったら合算")]
    y = 260
    for head, val, note in rows:
        card(d, y, 340)
        d.text((110, y + 36), head, font=f(R, 46), fill=GRAY)
        d.text((110, y + 120), val, font=f(B, 70), fill=NAVY)
        d.text((110, y + 230), note, font=f(R, 40), fill=INK)
        y += 380
    d.text((70, H - 150), "出典：日本年金機構「従業員に賞与を支給したときの手続き」", font=f(R, 30), fill=GRAY)
    return im


def s5(): return cta(5, ["賞与の出し方も", "一緒に整理"], ["社員の賞与と社会保険料、", "社長の役員賞与や退職金とのバランスも", "ご相談いただけます。"], "経理・総務のご担当者さまからのご相談もどうぞ")


# ---- 2) 事前確定届出給与 ----
def j1(): return cover(1, "社長の賞与", ["役員賞与を", "経費にするには", "事前の届出が必要"], ["事前確定届出給与に関する", "届出書の期限と書くこと"])


def j2():
    im, d = base(2)
    d.text((70, 120), "届け出ないとどうなる？", font=f(B, 62), fill=INK)
    card(d, 260, 380)
    text_c(d, 320, "社長や役員に払う賞与は、", f(R, 46), INK)
    text_c(d, 400, "事前に届け出ていないと", f(R, 46), INK)
    text_c(d, 500, "会社の損金になりません", f(B, 66), ORANGE)
    lines(d, 70, 720, ["株主総会などで「いつ・いくら払うか」を決め、", "届出書と付表1を所轄の税務署へ出します。", "届け出たとおりの日・額で払うのが条件です。"], f(R, 42), INK, 72)
    return im


def j3():
    im, d = base(3)
    d.text((70, 120), "提出期限", font=f(B, 64), fill=INK)
    rows = [("通常", "決議の日から1か月を経過する日", "会計期間開始から4か月の日が早ければその日"), ("新設法人", "設立の日以後2か月を経過する日", "")]
    y = 250
    for head, val, note in rows:
        card(d, y, 330)
        d.text((110, y + 36), head, font=f(R, 46), fill=GRAY)
        d.text((110, y + 120), val, font=f(B, 54), fill=NAVY)
        if note: d.text((110, y + 230), note, font=f(R, 36), fill=INK)
        y += 370
    d.text((70, H - 150), "出典：国税庁「事前確定届出給与に関する届出」（法人税法施行令69条4項）", font=f(R, 28), fill=GRAY)
    return im


def j4():
    im, d = base(4)
    d.text((70, 120), "付表1に書くこと", font=f(B, 64), fill=INK)
    items = ["対象の役員の氏名（役職名）", "職務執行期間", "支給時期（年月日）", "支給額（円）", "毎月の報酬（定期同額給与）"]
    card(d, 250, 620)
    lines(d, 120, 300, ["・" + s for s in items], f(R, 50), INK, 110)
    lines(d, 70, 920, ["議事録の支給日・支給額と", "付表1の内容は同じにします。"], f(B, 46), NAVY, 74)
    return im


def j5(): return cta(5, ["賞与と報酬の", "バランスを相談"], ["役員賞与と毎月の報酬、", "社長の退職金をあわせた考え方を", "一緒に整理します。"], "保存して、届出の前に見返してください")


for name, fns in [("shouyo", [s1, s2, s3, s4, s5]), ("jizen", [j1, j2, j3, j4, j5])]:
    for i, fn in enumerate(fns, 1):
        fn().save(OUT / f"2026-12-{name}-{i}.jpg", quality=92)
print("ok")
