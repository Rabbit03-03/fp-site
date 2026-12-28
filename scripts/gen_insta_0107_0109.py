"""Instagram カルーセル（1080x1350）2本
1) 不動産の使用料等の支払調書（1/7投稿）→ insta/2027-01-shiyouryou-1..5.jpg
2) 月額変更届（1/9投稿）→ insta/2027-01-getsuhen-1..5.jpg
数字・日付は記事（fudousan-shiyouryou-shiharaichousho / getsugaku-henkou-todoke）にあるものだけを使う。
python3 scripts/gen_insta_0107_0109.py"""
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



# ---- 1) 不動産の使用料等の支払調書 ----
def a1(): return cover(1, "社長から事務所を借りている会社へ", ["家賃の", "支払調書、", "出していますか？"], ["不動産の使用料等の支払調書", "1月の法定調書で出し忘れやすい1枚"])


def a2():
    im, d = base(2)
    d.text((70, 120), "出す基準は「年15万円超」", font=f(B, 62), fill=INK)
    card(d, 260, 420)
    text_c(d, 300, "同じ人への1年間の支払の合計が", f(R, 44), GRAY)
    text_c(d, 390, "15万円を超える", f(B, 96), ORANGE)
    text_c(d, 540, "家賃・地代・権利金・更新料など", f(R, 42), INK)
    lines(d, 70, 760, ["出すのは家賃などを払った法人と、", "不動産業者である個人。", "法定調書合計表とあわせて税務署へ。"], f(R, 46), INK, 76)
    d.text((70, H - 150), "出典：国税庁 No.7441 不動産の使用料等の支払調書", font=f(R, 30), fill=GRAY)
    return im


def a3():
    im, d = base(3)
    d.text((70, 120), "大家さんが法人か個人か", font=f(B, 62), fill=INK)
    rows = [("大家さんが個人", "家賃・地代も権利金・更新料も対象", "管理会社経由でも持ち主が個人なら対象"), ("大家さんが法人", "家賃・地代だけなら不要", "権利金・更新料などは対象")]
    y = 260
    for h, v, n in rows:
        card(d, y, 340)
        d.text((110, y + 36), h, font=f(R, 46), fill=GRAY)
        d.text((110, y + 120), v, font=f(B, 52), fill=NAVY)
        d.text((110, y + 230), n, font=f(R, 38), fill=INK)
        y += 380
    return im


def a4():
    im, d = base(4)
    d.text((70, 120), "社長個人から借りているなら", font=f(B, 60), fill=INK)
    card(d, 260, 420)
    text_c(d, 310, "月1万2,500円を超える家賃なら", f(R, 46), INK)
    text_c(d, 400, "1年で15万円超", f(B, 92), ORANGE)
    text_c(d, 540, "社長あての支払調書が必要です", f(R, 46), INK)
    lines(d, 70, 760, ["社長のマイナンバーも書きます。", "令和8年分の期限は", "令和9年2月1日（月）です。"], f(B, 46), NAVY, 76)
    return im


def a5(): return cta(5, ["社長の不動産と", "会社の関係を整理"], ["家賃の決め方、会社に移すかどうか、", "相続までをあわせて", "一緒に考えます。"], "保存して、1月の法定調書の前に見返してください")


# ---- 2) 月額変更届 ----
def g1(): return cover(1, "昇給・役員報酬を変えたら", ["月額変更届、", "必要？", "不要？"], ["健康保険・厚生年金保険", "被保険者報酬月額変更届"])


def g2():
    im, d = base(2)
    d.text((70, 120), "必要になる3つの条件", font=f(B, 62), fill=INK)
    items = [("1", "固定的賃金が変わった", "昇給・降給、手当の新設・廃止など"), ("2", "標準報酬月額が2等級以上変わった", "変わった月から3か月の報酬の平均で判定"), ("3", "3か月とも支払基礎日数17日以上", "特定適用事業所の短時間労働者は11日以上")]
    y = 250
    for n, h, s in items:
        card(d, y, 250)
        d.text((110, y + 40), n, font=f(B, 90), fill=ORANGE)
        d.text((210, y + 50), h, font=f(B, 46), fill=NAVY)
        d.text((210, y + 140), s, font=f(R, 36), fill=INK)
        y += 280
    d.text((70, H - 150), "出典：日本年金機構「随時改定（月額変更届）」", font=f(R, 30), fill=GRAY)
    return im


def g3():
    im, d = base(3)
    d.text((70, 120), "保険料が変わるのは4か月目", font=f(B, 60), fill=INK)
    card(d, 260, 440)
    text_c(d, 300, "4月支給分から給与が変わったら", f(R, 44), GRAY)
    text_c(d, 380, "4・5・6月の平均で判定", f(B, 60), INK)
    text_c(d, 470, "↓", f(B, 60), GRAY)
    text_c(d, 550, "7月から改定", f(B, 96), ORANGE)
    lines(d, 70, 780, ["条件を満たしたら、", "事業主が速やかに届け出ます。"], f(R, 46), INK, 76)
    return im


def g4():
    im, d = base(4)
    d.text((70, 120), "条件を満たしても不要な例", font=f(B, 62), fill=INK)
    card(d, 250, 600)
    lines(d, 120, 300, ["・昇給したのに、3か月平均の", "　標準報酬月額が下がった", "・減給したのに、3か月平均の", "　標準報酬月額が上がった", "・残業代だけが増えた・減った"], f(R, 48), INK, 100)
    lines(d, 70, 900, ["上限・下限をまたぐときは、", "1等級差でも対象になります。"], f(B, 46), NAVY, 74)
    return im


def g5(): return cta(5, ["役員報酬の", "決め方を相談"], ["会社の利益、社長の手取り、", "社会保険料と退職金を", "あわせて一緒に試算します。"], "経理・総務のご担当者さまからのご相談もどうぞ")


for name, fns in [("shiyouryou", [a1, a2, a3, a4, a5]), ("getsuhen", [g1, g2, g3, g4, g5])]:
    for i, fn in enumerate(fns, 1):
        fn().save(OUT / f"2027-01-{name}-{i}.jpg", quality=92)
print("ok")
