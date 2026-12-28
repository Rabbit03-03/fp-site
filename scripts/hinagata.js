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
  center("役員退職金の議事録 ひな形", 36),
  p("株式会社DSK（独立系FP 五十嵐大輔）", { alignment: AlignmentType.CENTER }),
  h("このひな形の使い方"),
  p("このファイルには、役員退職金を支給するときの議事録のひな形を3種類入れています。会社の決め方に合うものを選び、〇の部分を実際の内容に書き換えてお使いください。"),
  ind("ひな形1　株主総会で支給額まで決める場合（株主総会議事録）"),
  ind("ひな形2　株主総会で取締役会に一任し、取締役会で金額を決める場合（株主総会議事録＋取締役会議事録）"),
  ind("ひな形3　株主全員の同意で株主総会を開かずに決める場合（書面決議の議事録）"),
  p("最後に、分割で支給するときに差し替える文例を付けています。"),
  h("書き換える前に確認すること"),
  ind("・定款に役員の報酬等の定めがないか（定めがなければ株主総会で決めます。会社法361条）"),
  ind("・取締役会を置いている会社か（置いていない会社は、ひな形2の取締役会の部分を使えません）"),
  ind("・取締役会に一任するなら、根拠となる役員退職金規程があるか"),
  ind("・決議の日がどの事業年度に入るか（会社が損金にする年度に関わります）"),
  ind("・退任する役員から「退職所得の受給に関する申告書」を受け取る段取り"),
  h("ご注意"),
  note("このひな形は一般的な書き方の例です。定款や機関設計、株主構成によって書き方は変わります。議事録の作成や登記は司法書士、損金算入の時期や源泉徴収は顧問税理士にご確認のうえお使いください。株主総会議事録・取締役会議事録は、それぞれ10年間本店に備え置きます（会社法318条・371条）。内容は2026年12月時点のものです。"),
  note("解説記事：役員退職金の議事録の書き方（株式会社DSK コラム）　https://shacho.dsk-real.co.jp/column/yakuin-taishokukin-gijiroku.html"),
  new Paragraph({ spacing: { before: 240, after: 80 }, border: { top: { style: BorderStyle.SINGLE, size: 6, color: "E26A2C", space: 6 }, bottom: { style: BorderStyle.SINGLE, size: 6, color: "E26A2C", space: 6 } }, children: [new TextRun({ text: "退任の時期、決議の日、支給の時期を1枚の表に並べ、決算と資金繰りに合うかを一緒に確認します。初回はオンライン30分・無料です。　無料相談のご予約 → ", font: "Yu Gothic", size: 19, color: "333333" }), new ExternalHyperlink({ link: "https://shacho.dsk-real.co.jp/yoyaku.html?utm_source=hinagata&utm_medium=gijiroku-p1", children: [new TextRun({ text: "shacho.dsk-real.co.jp/yoyaku.html", font: "Yu Gothic", size: 19, color: "1D4F91", underline: {} })] })] }),
  br(),
];

const t1 = [
  center("臨時株主総会議事録"),
  p("1．日時　　令和〇年〇月〇日（〇曜日）午前〇時〇分から午前〇時〇分まで"),
  p("2．場所　　東京都〇〇区〇〇〇丁目〇番〇号　当会社本店会議室"),
  p("3．株主の総数　　〇名"),
  p("　　発行済株式の総数　　〇〇〇株"),
  p("　　議決権を行使することができる株主の総数　　〇名"),
  p("　　議決権を行使することができる株主の議決権の数　　〇〇〇個"),
  p("　　出席株主数（委任状による者を含む）　　〇名"),
  p("　　出席株主の議決権の数　　〇〇〇個"),
  p("4．出席役員　　代表取締役 〇〇〇〇、取締役 〇〇〇〇、監査役 〇〇〇〇"),
  p("5．議長　　代表取締役 〇〇〇〇"),
  p("6．議事録の作成に係る職務を行った取締役　　代表取締役 〇〇〇〇"),
  p("7．議事の経過の要領及びその結果"),
  ind("定刻、代表取締役〇〇〇〇は定款の規定により議長となり、開会を宣し、上記のとおり定足数を満たす株主の出席があったので、本総会は適法に成立した旨を述べ、議案の審議に入った。"),
  ind("第1号議案　退任取締役に対する退職慰労金贈呈の件"),
  ind("議長は、令和〇年〇月〇日をもって取締役を退任した〇〇〇〇氏に対し、在任中の功労に報いるため、次のとおり退職慰労金を贈呈したい旨を述べ、その理由を説明した。"),
  ind("（1）支給額　　金〇〇,〇〇〇,〇〇〇円"),
  ind("（2）支給時期　　令和〇年〇月〇日"),
  ind("（3）支給方法　　一括して、同氏の指定する金融機関の口座に振り込む"),
  ind("議長がその賛否を諮ったところ、出席株主の議決権の過半数の賛成をもって、原案どおり承認可決された。"),
  ind("以上をもって本日の議事を終了したので、議長は午前〇時〇分閉会を宣した。"),
  p("上記の決議を明確にするため、この議事録を作成する。"),
  ...sign(["令和〇年〇月〇日", "株式会社〇〇〇〇　臨時株主総会", "議長 代表取締役　〇〇〇〇　　印"]),
  br(),
];

const t2 = [
  center("臨時株主総会議事録"),
  p("1．日時　　令和〇年〇月〇日（〇曜日）午前〇時〇分から午前〇時〇分まで"),
  p("2．場所　　当会社本店会議室"),
  p("3．株主の総数・議決権の数・出席株主数・出席株主の議決権の数　　（ひな形1と同じ書き方）"),
  p("4．出席役員　　代表取締役 〇〇〇〇、取締役 〇〇〇〇、監査役 〇〇〇〇"),
  p("5．議長　　代表取締役 〇〇〇〇"),
  p("6．議事録の作成に係る職務を行った取締役　　代表取締役 〇〇〇〇"),
  p("7．議事の経過の要領及びその結果"),
  ind("第1号議案　退任取締役に対する退職慰労金贈呈の件"),
  ind("議長は、令和〇年〇月〇日をもって取締役を退任した〇〇〇〇氏に対し、当会社の役員退職慰労金規程に基づき相当額の範囲内において退職慰労金を贈呈すること、及びその具体的な金額、贈呈の時期及び方法は取締役会に一任することにつき賛否を諮ったところ、出席株主の議決権の過半数の賛成をもって、原案どおり承認可決された。"),
  p("上記の決議を明確にするため、この議事録を作成する。"),
  ...sign(["令和〇年〇月〇日", "株式会社〇〇〇〇　臨時株主総会", "議長 代表取締役　〇〇〇〇　　印"]),
  new Paragraph({ spacing: { after: 360 }, border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: "999999", space: 4 } }, children: [] }),
  center("取締役会議事録"),
  p("1．日時　　令和〇年〇月〇日（〇曜日）午前〇時〇分から午前〇時〇分まで"),
  p("2．場所　　当会社本店会議室"),
  p("3．取締役の総数　〇名　　出席取締役数　〇名"),
  p("　　監査役の総数　〇名　　出席監査役数　〇名"),
  p("4．出席した取締役・監査役　　代表取締役 〇〇〇〇、取締役 〇〇〇〇、監査役 〇〇〇〇"),
  p("5．議長　　代表取締役 〇〇〇〇"),
  p("6．議事の経過の要領及びその結果"),
  ind("第1号議案　退任取締役〇〇〇〇氏に対する退職慰労金の額等決定の件"),
  ind("議長は、令和〇年〇月〇日開催の臨時株主総会の決議による一任を受け、役員退職慰労金規程第〇条に基づき、次のとおり支給したい旨を述べ、審議のうえ、出席取締役全員の賛成をもって承認可決された。"),
  ind("（1）算定　　最終報酬月額 金〇〇〇万円 × 役員在任年数 〇年 × 功績倍率 〇.〇"),
  ind("（2）支給額　　金〇〇,〇〇〇,〇〇〇円"),
  ind("（3）支給時期　　令和〇年〇月〇日"),
  ind("（4）支給方法　　一括して、同氏の指定する金融機関の口座に振り込む"),
  p("7．特別の利害関係を有する取締役　　（いる場合はその氏名。いなければ「なし」）"),
  p("上記の決議を明確にするため、この議事録を作成し、出席した取締役及び監査役が記名押印する。"),
  ...sign(["令和〇年〇月〇日", "株式会社〇〇〇〇　取締役会", "議長 代表取締役　〇〇〇〇　　印", "取締役　〇〇〇〇　　印", "監査役　〇〇〇〇　　印"]),
  br(),
];

const t3 = [
  center("臨時株主総会議事録（書面決議）"),
  p("会社法第319条第1項に基づき、株主総会の決議があったものとみなされた事項等は、次のとおりである。"),
  p("1．株主総会の決議があったものとみなされた事項の内容"),
  ind("退任取締役〇〇〇〇氏に対し、次のとおり退職慰労金を贈呈すること。"),
  ind("（1）支給額　　金〇〇,〇〇〇,〇〇〇円"),
  ind("（2）支給時期　　令和〇年〇月〇日"),
  ind("（3）支給方法　　一括して、同氏の指定する金融機関の口座に振り込む"),
  p("2．上記事項の提案をした者　　代表取締役 〇〇〇〇"),
  p("3．株主総会の決議があったものとみなされた日　　令和〇年〇月〇日"),
  ind("（提案に対し、議決権を行使することができる株主の全員から書面により同意の意思表示があった日）"),
  p("4．議事録の作成に係る職務を行った取締役　　代表取締役 〇〇〇〇"),
  p("上記のとおり株主総会の決議があったものとみなされたので、これを証するため、この議事録を作成する。"),
  ...sign(["令和〇年〇月〇日", "株式会社〇〇〇〇", "議事録作成者 代表取締役　〇〇〇〇　　印"]),
  note("株主全員の同意書（書面または電磁的記録）は、決議があったとみなされた日から10年間、本店に備え置きます（会社法319条2項）。"),
  br(),
];

const t4 = [
  h("差し替え文例：分割で支給する場合"),
  p("ひな形1〜3の「支給額」「支給時期」「支給方法」を、次のように書き換えます。"),
  ind("（1）支給総額　　金〇〇,〇〇〇,〇〇〇円"),
  ind("（2）支給方法　　次のとおり2回に分割して、同氏の指定する金融機関の口座に振り込む。"),
  ind("　　第1回　令和〇年〇月〇日　金〇〇,〇〇〇,〇〇〇円"),
  ind("　　第2回　令和〇年〇月〇日　金〇〇,〇〇〇,〇〇〇円"),
  note("国税庁の質疑応答事例では、総額を決めて分割で払う場合、総額で源泉徴収税額を計算し、各回の支給額の割合で分けるとしています。会社の損金は、決議した年度に総額を計上する方法と、払うたびに損金経理する方法があります。くわしくは顧問税理士にご確認ください。"),
  h("ご相談について"),
  p("退任の時期、決議の日、支給の時期を1枚の表に並べ、決算と資金繰りに合うかを一緒に確認します。初回はオンライン30分・無料です。"),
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
    children: [...cover,
      new Paragraph({ children: [new TextRun({ text: "ひな形1　株主総会で支給額まで決める場合", font: "Yu Gothic", size: 20, color: "0D4A87", bold: true })] }), ...t1,
      new Paragraph({ children: [new TextRun({ text: "ひな形2　取締役会に一任する場合（株主総会＋取締役会）", font: "Yu Gothic", size: 20, color: "0D4A87", bold: true })] }), ...t2,
      new Paragraph({ children: [new TextRun({ text: "ひな形3　株主総会を開かずに決める場合（書面決議）", font: "Yu Gothic", size: 20, color: "0D4A87", bold: true })] }), ...t3,
      ...t4],
  }],
});
Packer.toBuffer(doc).then(b => fs.writeFileSync(process.argv[2], b));
