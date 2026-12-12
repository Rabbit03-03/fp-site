"""note の見出し画像（1280×670）を作る。
12/12：これまでは毎回同じ写真を右に合成していたが、どの記事も同じ見た目になるので、
自己紹介（intro）だけ写真を残し、ほかは記事の内容に合った図にした（図は eyecatch.py と共通）。

python3 scripts/gen_note_header.py <出力先.jpg> <テーマ>[:<図>] <タイトル1行目> <2行目> [<3行目>]
テーマ: shacho（社長の退職金）/ staff（従業員）/ hoken（法人保険）/ souzoku（相続）/ keiei（経営のお金）
        / sonae（社長の万一への備え）/ nenkin（社長の年金）/ zei（相続税対策）/ intro（自己紹介・写真あり）
図を省くと、タイトルのことばから自動で選ぶ（議事録→書類と印、保険→傘、相続→家 など）。
指定できる図は、引数なしで実行すると一覧が出る。"""
import sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import eyecatch  # noqa: E402

THEMES = {
    "intro": ("自己紹介", "自己紹介"),
    "shacho": ("社長の退職金", "社長の退職金"),
    "staff": ("従業員の退職金", "従業員の退職金"),
    "hoken": ("法人保険", "法人保険"),
    "souzoku": ("相続・事業承継", "相続・事業承継"),
    "keiei": ("経営のお金", "経営のお金"),
    "sonae": ("事業保障", "社長の万一への備え"),
    "nenkin": ("社長の年金", "社長の年金"),
    "zei": ("相続税対策", "相続税対策"),
}


def make(dest, theme, lines):
    theme, _, icon = theme.partition(":")
    cat, label = THEMES[theme]
    photo = ROOT / "src/assets/img/daihyo.jpg" if theme == "intro" else None
    if icon:
        eyecatch.SLUG_ICON["_note"] = icon
    im = eyecatch.draw(cat, title="".join(lines), lines=lines, slug="_note" if icon else None,
                       byline="独立系FP 五十嵐大輔（株式会社DSK）", photo=photo, size=(1280, 670), label=label)
    im.save(dest, quality=90)


if __name__ == "__main__":
    if len(sys.argv) < 4:
        print(__doc__); print("図: " + " / ".join(sorted(eyecatch.ICONS))); sys.exit(1)
    make(sys.argv[1], sys.argv[2], sys.argv[3:])
