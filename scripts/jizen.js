const fs = require('fs');
const { Document, Packer, Paragraph, TextRun, AlignmentType, HeadingLevel, PageBreak, Footer, PageNumber, ExternalHyperlink, BorderStyle } = require('docx');
const F = "Yu Mincho";
const p = (t, o = {}) => new Paragraph({ spacing: { after: 120, line: 360 }, ...o, children: [new TextRun({ text: t, font: F, size: 22, ...(o.run || {}) })] });
const center = (t, size = 28) => new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 240 }, children: [new TextRun({ text: t, font: F, size, bold: true })] });
const right = (t) => new Paragraph({ alignment: AlignmentType.RIGHT, spacing: { after: 120 }, children: [new TextRun({ text: t, font: F, size: 22 })] });
const h = (t) => new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun({ text: t })] });
const note = (t) => new Paragraph({ spacing: { after: 80 }, children: [new TextRun({ text: t, font: "Yu Gothic", size: 19, color: "555555" })] });
const ind = (t) => p(t, { indent: { left: 440 } });
const br = () => new Paragraph({ children: [new PageBreak()] });
const sign = (lines) => lines.map(right);

const cover = [
  center("役員賞与（事前確定届出給与）を決める議事録 ひな形", 32),
  p("株式会社DSK（独立系FP 五十嵐大輔）", { alignment: AlignmentType.CENTER }),
  h("このひな形の使い方"),
  p("社長や役員に賞与を払う前に、株主総会で支給時期と額を決めるときの議事録のひな形です。〇の部分を実際の内容に書き換えてお使いください。"),
  h("書き換える前に確認すること"),
  ind("・議事録の支給日・支給額と、税務署に出す付表1の支給時期・支給額は、同じ内容にします"),
  ind("・届出の期限は、原則として決議の日から1か月を経過する日です。ただし、会計期間開始の日から4か月を経過する日のほうが早ければ、その日です"),
  ind("・新しく設立した会社は、設立の日以後2か月を経過する日が期限です"),
  ind("・届け出たとおりの日・額で払うのが条件です"),
  h("ご注意"),
  note("このひな形は一般的な書き方の例です。定款や機関設計、株主構成によって書き方は変わります。議事録の作成は司法書士、届出書の作成・提出や損金算入は顧問税理士にご確認のうえお使いください。内容は2026年12月時点のものです。"),
  note("解説記事：事前確定届出給与に関する届出書の書き方（株式会社DSK コラム）　https://shacho.dsk-real.co.jp/column/jizen-kakutei-todokede-kakikata.html"),
  br(),
];

const t1 = [
  center("株主総会議事録"),
  p("1．日時　　令和〇年〇月〇日（〇曜日）午前〇時〇分から午前〇時〇分まで"),
  p("2．場所　　東京都〇〇区〇〇〇丁目〇番〇号　当会社本店会議室"),
  p("3．株主の総数　　〇名"),
  p("　　発行済株式の総数　　〇〇〇株"),
  p("　　議決権を行使することができる株主の総数　　〇名"),
  p("　　議決権を行使することができる株主の議決権の数　　〇〇〇個"),
  p("　　出席株主数（委任状による者を含む）　　〇名"),
  p("　　出席株主の議決権の数　　〇〇〇個"),
  p("4．出席役員　　代表取締役 〇〇〇〇、取締役 〇〇〇〇"),
  p("5．議長　　代表取締役 〇〇〇〇"),
  p("6．議事録の作成に係る職務を行った取締役　　代表取締役 〇〇〇〇"),
  p("7．議事の経過の要領及びその結果"),
  ind("定刻、代表取締役〇〇〇〇は定款の規定により議長となり、開会を宣し、上記のとおり定足数を満たす株主の出席があったので、本総会は適法に成立した旨を述べ、議案の審議に入った。"),
  ind("第〇号議案　取締役の事前確定届出給与（賞与）支給の件"),
  ind("議長は、取締役〇〇〇〇に対し、職務執行期間（令和〇年〇月〇日から令和〇年〇月〇日まで）に係る賞与として、次のとおり支給したい旨を述べ、その可否を議場に諮ったところ、出席株主の議決権の過半数の賛成をもって原案どおり承認可決された。"),
  ind("1　支給日　令和〇年〇月〇日　支給額　金〇〇〇万円"),
  ind("2　支給日　令和〇年〇月〇日　支給額　金〇〇〇万円"),
  ind("以上をもって本日の議事を終了したので、議長は午前〇時〇分閉会を宣した。"),
  p("上記の決議を明確にするため、この議事録を作成する。"),
  ...sign(["令和〇年〇月〇日", "株式会社〇〇〇〇　株主総会", "議長 代表取締役　〇〇〇〇　　印"]),
  h("ご相談について"),
  p("役員賞与と毎月の報酬のバランス、社長の退職金とあわせた考え方を一緒に整理します。初回はオンライン30分・無料です。"),
  p("無料相談のご予約：https://shacho.dsk-real.co.jp/yoyaku.html"),
];

const doc = new Document({
  styles: {
    default: { document: { run: { font: F, size: 22 } } },
    paragraphStyles: [{ id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true,
      run: { font: "Yu Gothic", size: 26, bold: true, color: "0D4A87" }, paragraph: { spacing: { before: 280, after: 120 }, keepNext: true, outlineLevel: 0 } }],
  },
  sections: [{
    properties: { page: { margin: { top: 1300, bottom: 1300, left: 1300, right: 1300 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 40 }, children: [new TextRun({ text: "このひな形の作成：株式会社DSK（独立系FP）　記入や金額の決め方の無料相談（初回30分）→ ", font: "Yu Gothic", size: 16, color: "777777" }), new ExternalHyperlink({ link: "https://shacho.dsk-real.co.jp/yoyaku.html?utm_source=hinagata", children: [new TextRun({ text: "shacho.dsk-real.co.jp", font: "Yu Gothic", size: 16, color: "1D4F91", underline: {} })] })] }), new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: [PageNumber.CURRENT], size: 18 })] })] }) },
    children: [...cover, ...t1],
  }],
});
Packer.toBuffer(doc).then(b => fs.writeFileSync(process.argv[2], b));
