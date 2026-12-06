---
title: Matematika egyenletek hozzáadása PowerPoint prezentációkhoz .NET-ben
linktitle: PowerPoint Matematika Egyenletek
type: docs
weight: 80
url: /hu/net/powerpoint-math-equations/
keywords:
- matematikai egyenlet
- matematikai szimbólum
- matematikai képlet
- matematikai szöveg
- matematikai egyenlet hozzáadása
- matematikai szimbólum hozzáadása
- matematikai képlet hozzáadása
- matematikai szöveg hozzáadása
- PowerPoint
- prezentáció
- .NET
- C#
- Aspose.Slides
description: "Matematikai egyenletek beszúrása és szerkesztése PowerPoint PPT és PPTX fájlokban az Aspose.Slides for .NET segítségével, OMML támogatással, formázási vezérlésekkel és áttekinthető C# kódrészletekkel."
---
## **Áttekintés**

A PowerPoint egyenleteket az Office Math Markup Language (OMML) formátumban tárolja. Az Aspose.Slides for .NET segítségével programkódból ugyanilyen matematikai tartalmakat hozhatunk létre: törtek, gyökök, függvények, határok, N-áris operátorok, mátrixok, tömbök és formázott matematikai blokkok.

PowerPointban a felhasználók általában a **Insert > Equation** menüpontból szúrják be az egyenleteket:

![PowerPoint beszúrási lapfül az Egyenlet parancs kiválasztásával](powerpoint-math-equations_1.png)

Az eredmény szerkeszthető matematikai szöveg a dián:

![PowerPoint dia szerkeszthető matematikai egyenlettel](powerpoint-math-equations_2.png)

Az Aspose.Slides három fő objektumon keresztül építi fel ezt a matematikai szöveget:

- Egy matematikai alakzat, amelyet a [AddMathShape](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addmathshape/) hoz létre, az az alakzat, amely tartalmazza az egyenletet.
- A [MathPortion](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathportion/) a matematikai tartalmat a alakzat szövegdobozában tárolja.
- A [MathParagraph](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathparagraph/) egy vagy több [MathBlock](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathblock/) objektumot tartalmaz.

Az alábbi példák többsége a [MathematicalText](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathematicaltext/) és az [IMathElement](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/) folyékony metódusait használja a kód rövid és olvasható tartásához.

MathML export esetén lásd a [Export Math Equations from Presentations in .NET](/slides/hu/net/exporting-math-equations/) oldalt.

## **Egyenlet létrehozása**

Ez a példa a [AddMathShape](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addmathshape/) segítségével hoz létre egy matematikai alakzatot, és hozzáadja a Pitagorasz‑tételt:

![Az egyenlet c² = a² + b²](powerpoint-math-equations_3.png)

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var mathShape = slide.Shapes.AddMathShape(20, 20, 700, 120);
var mathParagraph = ((MathPortion)mathShape.TextFrame.Paragraphs[0].Portions[0]).MathParagraph;

var equation = new MathematicalText("c")
    .SetSuperscript("2")
    .Join("=")
    .Join(new MathematicalText("a").SetSuperscript("2"))
    .Join("+")
    .Join(new MathematicalText("b").SetSuperscript("2"));

mathParagraph.Add(equation);

presentation.Save("pythagorean-theorem.pptx", SaveFormat.Pptx);
```

{{% alert color="info" title="Note" %}}
[AddMathShape](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addmathshape/) egy olyan alakzatot hoz létre, amely már egy matematikai bekezdést tartalmaz. Az első [MathPortion](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathportion/) lekérésével, annak [MathParagraph](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathportion/mathparagraph/) elérésével, hozzáadhatunk matematikai blokkokat vagy elemeket.
{{% /alert %}}

### **Matematikai blokkok egyesítése**

Ha egy egyenlet részei önállóan [IMathBlock](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathblock/) objektumokként épülnek fel, a [JoinBlock](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathblock/joinblock/) segítségével egyesíthetők. A példa a bal blokkban építi fel a `c² =` részt, a jobb blokkban pedig az `a² + b²` részt. A [SetSuperscript](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/setsuperscript/) szerkeszthető matematikai felső indexeket hoz létre mindhárom hatványhoz.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddMathShape(20, 20, 600, 100);
var mathParagraph = ((IMathPortion)shape.TextFrame.Paragraphs[0].Portions[0]).MathParagraph;

var leftBlock = new MathBlock();
leftBlock.Add(new MathematicalText("c").SetSuperscript("2"));
leftBlock.Add(new MathematicalText("="));

var rightBlock = new MathBlock();
rightBlock.Add(new MathematicalText("a").SetSuperscript("2"));
rightBlock.Add(new MathematicalText("+"));
rightBlock.Add(new MathematicalText("b").SetSuperscript("2"));

var combinedBlock = leftBlock.JoinBlock(rightBlock);
mathParagraph.Add(combinedBlock);

presentation.Save("equation.pptx", SaveFormat.Pptx);
```

A [JoinBlock](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathblock/joinblock/) visszaadja a `leftBlock`‑ot, amely most már sorrendben tartalmazza mindkét részt, a `rightBlock` pedig üres marad. A kombinált blokkot csak egyszer adjuk hozzá az [IMathParagraph](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathparagraph/)‑hoz. A `equation.pptx` újranyitása után a bekezdés egy blokkot tartalmaz, amely a `c² = a² + b²` egyenletet képviseli, a három hatvány matematikai felső indexként megmarad.

A [Add](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelementcollection/add/) hívása `leftBlock.Add(rightBlock)`‑ként egy blokkot közvetlenül egy másikba ágyazni próbál, és `InvalidOperationException`-t dob.

## **Törtek hozzáadása**

A [Divide](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/divide/) segítségével hozhatunk létre törteket. A töret típusa a [MathFractionTypes](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathfractiontypes/) segítségével választható.

![Ferde törtes ábra, ahol egyet osztjuk x‑szel](powerpoint-math-equations_4.png)

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var mathShape = slide.Shapes.AddMathShape(20, 20, 700, 100);
var mathParagraph = ((MathPortion)mathShape.TextFrame.Paragraphs[0].Portions[0]).MathParagraph;

var fraction = new MathematicalText("1")
    .Divide("x", MathFractionTypes.Skewed);

mathParagraph.Add(new MathBlock(fraction));

presentation.Save("fraction.pptx", SaveFormat.Pptx);
```

Halmozott tört esetén a [MathFractionTypes.Bar](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathfractiontypes/) használható:

```csharp
using Aspose.Slides.MathText;

var stackedFraction = new MathematicalText("x + 1").Divide("y - 1", MathFractionTypes.Bar);
```

## **Gyökök hozzáadása**

A [Radical](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/radical/) segítségével hozhatunk létre négyzetgyököt, köbgyököt vagy egyéb gyököt. A jelenlegi elem lesz az alappont, a paraméter pedig a gyök fokszámát jelöli.

![n‑edik gyök kifejezés, ahol x áll a gyökjel alatt](powerpoint-math-equations_5.png)

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var mathShape = slide.Shapes.AddMathShape(20, 20, 700, 100);
var mathParagraph = ((MathPortion)mathShape.TextFrame.Paragraphs[0].Portions[0]).MathParagraph;

var radical = new MathematicalText("x")
    .Radical("n");

mathParagraph.Add(new MathBlock(radical));

presentation.Save("radical.pptx", SaveFormat.Pptx);
```

### **A négyzetgyök fokszámának megjelenítése vagy elrejtése**

A négyzetgyök megjeleníthet egy explicite 2‑t vagy a hagyományos √x jelölést használhatja. Az [IMathRadical](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathradical/) [HideDegree](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathradical/hidedegree/) tulajdonsága határozza meg, melyik forma jelenik meg. Mindkét forma megtartja a 2‑es fokszámot és az x‑et a szerkeszthető egyenletben.

![Ugyanaz a négyzetgyök, bal oldalon HideDegree false, jobb oldalon true](square-root-degree.png)

A példa ugyanazt a négyzetgyököt kétszer menti. A `visible-degree.pptx` fájlban a 2 látható, a `hidden-degree.pptx` fájlban pedig rejtett.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var radical = new MathematicalText("x").Radical("2");

var shape = slide.Shapes.AddMathShape(20, 20, 200, 100);
var portion = (IMathPortion)shape.TextFrame.Paragraphs[0].Portions[0];
portion.MathParagraph.Add(new MathBlock(radical));

radical.HideDegree = false;
presentation.Save("visible-degree.pptx", SaveFormat.Pptx);

radical.HideDegree = true;
presentation.Save("hidden-degree.pptx", SaveFormat.Pptx);
```

## **Függvények és határok hozzáadása**

A [AsArgumentOfFunction](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/asargumentoffunction/) vagy a [Function](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/function/) használható olyan függvényekhez, mint `sin(x)`, `log(x)` vagy egyedi függvénynevek. Határok esetén a `lim` elemet egy [MathLimit](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathlimit/)‑be helyezzük, vagy a [SetLowerLimit](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/setlowerlimit/)‑et használjuk.

![Az x határa, amely x → ∞ felé tart](powerpoint-math-equations_8.png)

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var mathShape = slide.Shapes.AddMathShape(20, 20, 700, 100);
var mathParagraph = ((MathPortion)mathShape.TextFrame.Paragraphs[0].Portions[0]).MathParagraph;

var limit = new MathematicalText("lim")
    .SetLowerLimit("x→∞")
    .Function("x");

mathParagraph.Add(new MathBlock(limit));

presentation.Save("functions-and-limits.pptx", SaveFormat.Pptx);
```

Egy egyedi függvénynévhez a függvénynevet a jelenlegi elemként állítjuk be, majd a [Function](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/function/)‑t hívjuk az argumentummal:

```csharp
using Aspose.Slides.MathText;

var customFunction = new MathematicalText("f").Function("x + 1");
```

## **N‑áris operátorok és integrálok hozzáadása**

Az [Nary](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/nary/) összegeket, uniókat, metszeteket és más nagy operátorokat kezel. Az [Integral](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/integral/) integrálokhoz. Mindkét metódus lehetővé teszi a felső és alsó határ beállítását.

![Összegzés alsó és felső határral](powerpoint-math-equations_7.png)

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var mathShape = slide.Shapes.AddMathShape(20, 20, 700, 120);
var mathParagraph = ((MathPortion)mathShape.TextFrame.Paragraphs[0].Portions[0]).MathParagraph;

var summationBase = new MathematicalText("x")
    .SetSuperscript("k")
    .Join(new MathematicalText("a").SetSuperscript("n-k"));

var summation = summationBase.Nary(MathNaryOperatorTypes.Summation, "k=0", "n");

mathParagraph.Add(new MathBlock(summation));

presentation.Save("nary-operators.pptx", SaveFormat.Pptx);
```

Az N‑áris operátorok nagy operátorok, opcionális határokkal. Egyszerű operátorok, mint a `+`, `-` és `=` általában a [MathematicalText](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathematicaltext/)‑vel kerülnek beillesztésre, majd a kifejezésbe fűzve.

Integrálhoz használjuk az [Integral](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/integral/)‑t:

```csharp
using Aspose.Slides.MathText;

var integralBase = new MathematicalText("x").Join(new MathematicalText("dx").ToBox());
var integral = integralBase.Integral(MathIntegralTypes.Simple, "0", "1");
```

## **Összetett operátor létrehozása**

Az `==` egyetlen operátorként való használatához hívjuk a [ToBox](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/tobox/)‑t a mindkét egyenlőségjelet tartalmazó [MathematicalText](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathematicaltext/)‑re. Az eredményül kapott [IMathBox](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathbox/) esetén állítsuk a [OperatorEmulator](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathbox/operatoremulator/) értékét `true`‑ra, hogy a csoport matematikai operátorként viselkedjen. Alapértelmezés szerint `false`.

A [NoBreak](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathbox/nobreak/) szabályozza a sortöréseket a dobozon belül. A példa kifeexplicit módon `true`‑ra állítja az alapértelmezett értéket, hogy a két egyenlőségjel együtt maradjon. A többi egyenlet szabadon törhet.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddMathShape(20, 20, 300, 60);
var portion = (IMathPortion)shape.TextFrame.Paragraphs[0].Portions[0];

IMathBox compoundOperator = new MathematicalText("==").ToBox();
compoundOperator.OperatorEmulator = true;
compoundOperator.NoBreak = true;

var equation = new MathematicalText("a").Join(compoundOperator).Join(new MathematicalText("b"));
portion.MathParagraph.Add(equation);

presentation.Save("compound-operator.pptx", SaveFormat.Pptx);
```

## **Mátrixok hozzáadása**

A [MathMatrix](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathmatrix/) használható sorok és oszlopok definiálására. A mátrixok alapértelmezés szerint nem tartalmaznak zárójeleket, ezért ha szükség van zárójelekre, kapcsos-, szögletes- vagy kerek zárójelekre, a mátrixot kell körülvenni.

![Két soros matematikai mátrix egy üres cellával](powerpoint-math-equations_10.png)

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var mathShape = slide.Shapes.AddMathShape(20, 20, 700, 120);
var mathParagraph = ((MathPortion)mathShape.TextFrame.Paragraphs[0].Portions[0]).MathParagraph;

var matrix = new MathMatrix(2, 3);
matrix[0, 0] = new MathematicalText("1");
matrix[0, 1] = new MathematicalText("x");
matrix[1, 0] = new MathematicalText("x");
matrix[1, 1] = new MathematicalText("2");
matrix[1, 2] = new MathematicalText("y");

mathParagraph.Add(new MathBlock(matrix));

presentation.Save("matrix.pptx", SaveFormat.Pptx);
```

### **Üres mátrixcellák helykitöltőinek megjelenítése vagy elrejtése**

Alapértelmezés szerint a [IMathMatrix.HidePlaceholders](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathmatrix/hideplaceholders/) értéke `false`. A PowerPoint pontozott keretet jelenít meg minden üres cellában a szerkesztés közben. A tulajdonság `true`‑ra állításával elrejthetők ezek a keretek.

Az alábbi példa két 2 × 2‑es mátrixot helyez el egymás mellett. Mindkettő átlón `a` és `b` szerepel, a többi cella `null`.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

foreach (bool hide in new[] { false, true })
{
    IMathMatrix matrix = new MathMatrix(2, 2);
    matrix[0, 0] = new MathematicalText("a");
    matrix[1, 1] = new MathematicalText("b");
    matrix.HidePlaceholders = hide;

    var shape = slide.Shapes.AddMathShape(hide ? 360 : 80, 150, 220, 120);
    var portion = (IMathPortion)shape.TextFrame.Paragraphs[0].Portions[0];
    portion.MathParagraph.Add(new MathBlock(matrix));
}

presentation.Save("matrix-placeholders.pptx", SaveFormat.Pptx);
```

Nyissa meg a `matrix-placeholders.pptx`‑et a PowerPoint Normál nézetben. Kattintson bármelyik egyenlet belsejébe a szerkesztéshez, majd kattintson egy üres területre a két mátrix összehasonlításához.

| `HidePlaceholders = false` | `HidePlaceholders = true` |
|:---:|:---:|
| ![PowerPoint pontozott keretekkel az üres cellákban.](matrix-placeholders-visible.png) | ![PowerPoint csak az átlóelemeket, a‑t és b‑t mutatja.](matrix-placeholders-hidden.png) |

A helykitöltők elrejtése megőrzi minden sor és oszlop integritását. Mindkét mátrix 2 × 2 marad, az üres cellák `null` értéket tartalmaznak, nem kapnak nullát. A pontozott keretek csak a PowerPoint szerkesztési segédeszközei.

### **Létező mátrix szerkesztése**

Tegyük fel, hogy egy lineáris algebra óra a `matrix.pptx`‑ben lévő koefficiensmátrixszal kezdődik, amelyet az előző példa mentett. A következő feladatnál az első egyenletet megtartjuk, a másodikat két új egyenlettel helyettesítjük, és a változók halmazát módosítjuk. Nyissa meg a meglévő mátrixot az [IMathMatrix](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathmatrix/) segítségével, hogy megőrizze a még érvényes koefficienseket.

![Eredeti két soros koefficiensmátrix 1, x és egy üres cella az első sorban, x, 2, y a második sorban](matrix-before-edit.png)

A sor- és oszlopindexek nullától indulnak, és az adott hívás pillanatában a mátrix állapotára vonatkoznak. Sor beszúrása az 1‑es index előtt a második sor eredeti helyét az index 2‑re toli. Beszúrás index 2 után új sorral bővül. Sor 2 törlése eltávolítja az eredeti második egyenletet, és a felvett sor egy hellyel feljebb kerül. Az oszlopok hasonló módon eltolódnak.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation("matrix.pptx");

var shape = (IAutoShape)presentation.Slides[0].Shapes[0];
var portion = (IMathPortion)shape.TextFrame.Paragraphs[0].Portions[0];
var matrix = (IMathMatrix)portion.MathParagraph[0][0];

matrix.InsertRowBefore(1);
matrix.InsertRowAfter(2);
matrix.DeleteRow(2);

matrix.InsertColumnBefore(1);
matrix.InsertColumnAfter(3);
matrix.DeleteColumn(3);

// Az új cellák kezdetben null értékűek. Először állítsa be a nem nulla együtthatókat.
matrix[1, 0] = new MathematicalText("12");
matrix[1, 1] = new MathematicalText("1");
matrix[2, 2] = new MathematicalText("10");
matrix[2, 3] = new MathematicalText("1");
for (var row = 0; row < matrix.RowCount; row++)
{
    for (var column = 0; column < matrix.ColumnCount; column++)
    {
        matrix[row, column] ??= new MathematicalText("0");
    }
}

matrix.SetColumnAlignment(0, MathHorizontalAlignment.Left);
matrix.SetColumnsAlignment(1, 3, MathHorizontalAlignment.Right);

presentation.Save("updated-matrix.pptx", SaveFormat.Pptx);
```

A [SetColumnAlignment](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathmatrix/setcolumnalignment/) az első oszlopot balra igazítja. A [SetColumnsAlignment](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathmatrix/setcolumnsalignment/) három egymást követő oszlopot jobbra igazít a 1‑es indextől kezdve. A `updated-matrix.pptx`‑ben a mátrix három egyenletet és négy változót tartalmaz. Az eredeti első sor koefficiensei (`1` és `x`) most az első és a harmadik oszlopban jelennek meg.

![Frissített három soros mátrix, sorok: 1, 0, x, 0; 12, 1, 0, 0; 0, 0, 10, 1](matrix-after-edit.png)

### **Mátrix sor és oszlop távolságának beállítása**

A példa egy 2 × 2‑es törttömböt hoz létre minimum 48 pont oszlopszélességgel, 12 pont oszloptávolsággal és 1,5 sor távolsággal.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddMathShape(20, 40, 300, 180);
var portion = (IMathPortion)shape.TextFrame.Paragraphs[0].Portions[0];

var matrix = new MathMatrix(2, 2);
matrix[0, 0] = new MathematicalText("1").Divide("2");
matrix[0, 1] = new MathematicalText("1").Divide("3");
matrix[1, 0] = new MathematicalText("2").Divide("3");
matrix[1, 1] = new MathematicalText("3").Divide("4");

matrix.MinColumnWidth = 960;
matrix.ColumnGapRule = MathSpacingRules.Exactly;
matrix.ColumnGap = 240;
matrix.RowGapRule = MathSpacingRules.Multiple;
matrix.RowGap = 3;

portion.MathParagraph.Add(new MathBlock(matrix));

presentation.Save("matrix-spacing.pptx", SaveFormat.Pptx);
```

A [MinColumnWidth](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathmatrix/mincolumnwidth/) a each oszlop minimum szélességét állítja twipben (20 twip = 1 pont). A [ColumnGap](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathmatrix/columngap/) szomszédos oszlopok közötti helyet ad. Mindkettő a egyes oszlopok kezdőpontjainak távolságára hatással van.

A [ColumnGapRule](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathmatrix/columngaprule/) és [RowGapRule](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathmatrix/rowgaprule/) a [MathSpacingRules](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathspacingrules/) értékét választja ki az egyes irányokhoz. `Exactly` esetén a gap érték twipben van megadva. `Multiple` esetén a `ColumnGap` egysége 0,5 em, a [RowGap](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathmatrix/rowgap/) egysége pedig fél sor. A többi oszloptávolság‑szabály figyelmen kívül hagyja a `ColumnGap`‑et.

Ezek a beállítások csak a mátrixon belül érvényesek. A bekezdéstérköz a környező szöveg elrendezését szabályozza. Az egyenlet‑tömbök sorának távolságához lásd a [Configure Row Spacing](#configure-row-spacing) részt.

## **Egyenlet‑tömbök hozzáadása**

Használja a [ToMathArray](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/tomatharray/)‑t, ha igazított egyenletekre vagy függőlegesen egymásra halmozott kifejezésekre van szükség.

![Függőleges egyenlet‑tömb, ahol x felül, y alul](powerpoint-math-equations_11.png)

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var mathShape = slide.Shapes.AddMathShape(20, 20, 700, 140);
var mathParagraph = ((MathPortion)mathShape.TextFrame.Paragraphs[0].Portions[0]).MathParagraph;

var equationArray = new MathematicalText("x")
    .Join("y")
    .ToMathArray();

mathParagraph.Add(new MathBlock(equationArray));

presentation.Save("equation-array.pptx", SaveFormat.Pptx);
```

### **Tömb igazítása a környező elemekhez**

Az [IMathArray.BaseJustification](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imatharray/basejustification/) szabályozza a tömb függőleges igazítását a mellette lévő matematikai elemekhez képest. Az alábbi példa az első sor, a tömb középpontja és az utolsó sor szerint történő igazítást mutatja be.

Az alábbi példa három azonos tömböt hoz létre, mindegyik három sorral és a szomszédos `A=` és `=B` elemekkel. Minden matematikai szöveg Cambria Math 24 pont méretben van. Csak a tömb igazítása változik.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
presentation.SlideSize.SetSize(780, 200, SlideSizeScaleType.DoNotScale);
var slide = presentation.Slides[0];

var alignments = new[] { MathVerticalAlignment.Top, MathVerticalAlignment.Center, MathVerticalAlignment.Bottom };

for (int i = 0; i < alignments.Length; i++)
{
    var label = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20 + i * 260, 10, 240, 30);
    label.FillFormat.FillType = FillType.NoFill;
    label.LineFormat.FillFormat.FillType = FillType.NoFill;
    label.TextFrame.Text = alignments[i].ToString();
    var labelFormat = label.TextFrame.Paragraphs[0].Portions[0].PortionFormat;
    labelFormat.FontHeight = 16;
    labelFormat.FillFormat.FillType = FillType.Solid;
    labelFormat.FillFormat.SolidFillColor.Color = System.Drawing.Color.Black;

    var mathShape = slide.Shapes.AddMathShape(20 + i * 260, 60, 240, 130);
    mathShape.TextFrame.TextFrameFormat.AnchoringType = TextAnchorType.Top;
    var mathParagraph = ((IMathPortion)mathShape.TextFrame.Paragraphs[0].Portions[0]).MathParagraph;
    mathParagraph.Justification = MathJustification.LeftJustified;

    var rows = new IMathElement[] { CreateText("x+y=3"), CreateText("x-y=1"), CreateText("x=2") };
    var equationArray = new MathArray(rows);
    equationArray.BaseJustification = alignments[i];
    var equation = new MathBlock(CreateText("A=")).Join(equationArray).Join(CreateText("=B"));
    mathParagraph.Add(equation);
}

presentation.Save("equation-array-alignment.pptx", SaveFormat.Pptx);

MathematicalText CreateText(string value)
{
    var text = new MathematicalText(value);
    text.Format.FontHeight = 24;
    text.Format.LatinFont = new FontData("Cambria Math");
    return text;
}
```

Az alábbi összehasonlítás a PowerPoint‑ban mentett prezentációt mutatja. Figyelje meg az `A=` és `=B` pozícióját minden tömb mellett.

![Egyenlet‑tömbök PowerPointban felső, középső és alsó igazítással, azonos szomszédos elemekkel](equation-array-alignment.png)

### **Sor távolság beállítása**

A [RowSpacingRule](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imatharray/rowspacingrule/) választja ki a sorok távolságának szabályát a tömbön belül. A [RowSpacing](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imatharray/rowspacing/) egy numerikus értéket ad egy explicit távolság szabálynak, és a preset szabályok figyelmen kívül hagyják.

Pontos távolság esetén az érték pontban van megadva. Arányos távolság esetén fél sorban: a példában a `3` érték 1,5 sort jelent. Mindkét tulajdonságot meg kell adni explicit érték megadásakor; csak a numerikus érték megváltoztatása nem választ szabályt.

Az alábbi példa öt prezentációt ment ugyanazzal az egyenlettel, igazítással és betűtípussal. Az első három presetet használ; az utolsó kettő explicit értékeket mutat.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

var settings = new (MathRowSpacingRule Rule, uint Spacing)[]
{
    (MathRowSpacingRule.SingleLineGap, 0),
    (MathRowSpacingRule.OneAndAHalfLineGap, 0),
    (MathRowSpacingRule.TwoLineGap, 0),
    (MathRowSpacingRule.Exactly, 20),
    (MathRowSpacingRule.Multiple, 3)
};

foreach (var setting in settings)
{
    var fileName = $"equation-array-{setting.Rule}.pptx";
    using (var presentation = new Presentation())
    {
        var mathShape = presentation.Slides[0].Shapes.AddMathShape(20, 20, 600, 300);
        var paragraph = mathShape.TextFrame.Paragraphs[0];
        paragraph.ParagraphFormat.SpaceBefore = 0;
        paragraph.ParagraphFormat.SpaceAfter = 0;
        var mathParagraph = ((IMathPortion)paragraph.Portions[0]).MathParagraph;
        mathParagraph.Justification = MathJustification.LeftJustified;

        var rows = new IMathElement[] { CreateText("x+y=3"), CreateText("x-y=1"), CreateText("x=2") };
        var equationArray = new MathArray(rows);
        equationArray.BaseJustification = MathVerticalAlignment.Center;
        equationArray.RowSpacingRule = setting.Rule;
        equationArray.RowSpacing = setting.Spacing;
        var equation = new MathBlock(CreateText("A=")).Join(equationArray).Join(CreateText("=B"));
        mathParagraph.Add(equation);

        presentation.Save(fileName, SaveFormat.Pptx);
    }

}

MathematicalText CreateText(string value)
{
    var text = new MathematicalText(value);
    text.Format.FontHeight = 24;
    text.Format.LatinFont = new FontData("Cambria Math");
    return text;
}
```

A tömb sor távolsága különáll a bekezdés távolságtól. A [SpaceBefore](https://reference.aspose.com/slides/net/aspose.slides/iparagraphformat/spacebefore/) és [SpaceAfter](https://reference.aspose.com/slides/net/aspose.slides/iparagraphformat/spaceafter/) a környező bekezdés körül ad helyet, nem a tömb sorai között. Hasonlóképpen az [IMathParagraph.Justification](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathparagraph/justification/) a teljes matematikai bekezdést vízszintesen pozicionálja, nem pedig a tömb függőleges igazítását helyettesíti.

### **Egyenlet‑oszlopok vízszintes elosztása**

Használja a [MaximumDistribution](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imatharray/maximumdistribution/)‑t, hogy egyenlet‑tömböt a tárolója (pl. szövegdoboz) szélességéhez nyújtson. A [ObjectDistribution](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imatharray/objectdistribution/) eloszlatja az egyenlet‑oszlopokat a tömb határain belül. Függőleges igazításhoz a [BaseJustification](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imatharray/basejustification/) használható. Függőleges sor távolsághoz a [RowSpacingRule](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imatharray/rowspacingrule/) és a [RowSpacing](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imatharray/rowspacing/).

A példa ugyanazt a három sort négy egyenlő méretű keretbe helyezi. Az `x&=1&y&=2`‑ben az első és harmadik `&` az egyenlőség jeleket igazítja az adott oszlopokban. A középső `&` elválasztja az oszlopokat, így a PowerPoint helyet tud szúrni közöttük. Mind a négy tömb ugyanazzal a betűmérettel, sor távolsággal és bekezdés formázással rendelkezik.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
presentation.SlideSize.SetSize(720, 440, SlideSizeScaleType.DoNotScale);
var shapes = presentation.Slides[0].Shapes;

var settings = new (string Label, bool Maximum, bool Object)[] {
    ("Both off", false, false),
    ("Maximum only", true, false),
    ("Object only", false, true),
    ("Both on", true, true)
};

int y = 5;
foreach (var setting in settings)
{
    var label = shapes.AddAutoShape(ShapeType.Rectangle, 5, y, 145, 104);
    label.TextFrame.Text = setting.Label;
    label.TextFrame.Paragraphs[0].Portions[0].PortionFormat.FontHeight = 17;

    var frame = shapes.AddMathShape(155, y, 550, 104);
    frame.TextFrame.TextFrameFormat.AutofitType = TextAutofitType.None;

    var portion = (IMathPortion)frame.TextFrame.Paragraphs[0].Portions[0];
    portion.MathParagraph.Justification = MathJustification.LeftJustified;

    var rows = new[] { Row("x&=1&y&=2"), Row("a+b+c&=12&z&=u+v"), Row("k&=0&t&=3") };
    var array = new MathArray(rows);
    array.MaximumDistribution = setting.Maximum;
    array.ObjectDistribution = setting.Object;

    portion.MathParagraph.Add(new MathBlock(array));
    y += 108;
}
presentation.Save("equation-array-distribution.pptx", SaveFormat.Pptx);

MathematicalText Row(string expression)
{
    var text = new MathematicalText(expression);
    text.Format.FontHeight = 20;
    return text;
}
```

PowerPointban a **Both off** és **Object only** ugyanúgy néz ki, mert a kompakt tömbnek nincs extra szélessége az elosztáshoz. **Maximum only** esetén a PowerPoint a tartalom mindkét oldalán és az oszlopok között helyet hagy. **Both on** esetén a külső oszlopok elérik a rendelkezésre álló szélesség szélét, a plusz hely pedig közöttük marad.

![PowerPoint négy elosztási beállítás összehasonlítása: kompakt oszlopok, hely a és közöttük, oszlopok szélei közötti elosztás](equation-array-distribution.png)

## **Trigonometrikus függvények hozzáadása**

Használja a [AsArgumentOfFunction](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/asargumentoffunction/)‑t, amikor az argumentum a jelenlegi elem és a függvény neve ismert.

![A trigonometrikus függvény cos alkalmazva 2x‑re](powerpoint-math-equations_6.png)

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var mathShape = slide.Shapes.AddMathShape(20, 20, 700, 100);
var mathParagraph = ((MathPortion)mathShape.TextFrame.Paragraphs[0].Portions[0]).MathParagraph;

var cosine = new MathematicalText("2x")
    .AsArgumentOfFunction(MathFunctionsOfOneArgument.Cos);

mathParagraph.Add(new MathBlock(cosine));

presentation.Save("trigonometric-function.pptx", SaveFormat.Pptx);
```

## **Alsó‑ és felső indexek hozzáadása**

Használja az alsó‑ és felső index segédfüggvényeket indexekhez és hatványokhoz. Ha az indexeknek a bázis bal oldalán kell megjelenniük, alkalmazza a [SetSubSuperscriptOnTheLeft](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/setsubsuperscriptontheleft/)‑t.

![Nagy Y betű baloldali alsó indexszel 1 és felső indexszel n](powerpoint-math-equations_9.png)

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var mathShape = slide.Shapes.AddMathShape(20, 20, 700, 100);
var mathParagraph = ((MathPortion)mathShape.TextFrame.Paragraphs[0].Portions[0]).MathParagraph;

var scripts = new MathematicalText("Y")
    .SetSubSuperscriptOnTheLeft("1", "n");

mathParagraph.Add(new MathBlock(scripts));

presentation.Save("subscript-superscript.pptx", SaveFormat.Pptx);
```

### **Jobb‑oldali alsó‑ és felső indexek igazítása**

Ha mindkét index ugyanahhoz a bázishoz tartozik, használja a [MathRightSubSuperscriptElement](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathrightsubsuperscriptelement/)-et. Ennek [AlignScripts](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathrightsubsuperscriptelement/alignscripts/) tulajdonsága szabályozza a vízszintes pozíciókat: `false` (alapértelmezett) a bázis kontúráját követi, `true` pedig vízszintesen igazítja a scriptet egymáshoz.

Ez a példa két példányban helyezi el ugyanazt a szerkeszthető kifejezést egymás mellett. Mindkét esetben a matematikai dőlt f betű (U+1D453), alsó index 1, felső index 2, Cambria Math 72 pont mérettel. A lejtő bázis a különbséget láthatóvá teszi PowerPointban. Telepítse a Cambria Math betűtípust a példa futtatása előtt.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
presentation.SlideSize.SetSize(900, 250, SlideSizeScaleType.DoNotScale);
var slide = presentation.Slides[0];

var format = new PortionFormat
{
    FontHeight = 72,
    LatinFont = new FontData("Cambria Math")
};

for (var i = 0; i < 2; i++)
{
    var left = 40 + i * 440;
    var shape = slide.Shapes.AddMathShape(left, 75, 380, 150);

    var baseText = new MathematicalText("\U0001D453", format);
    var subscript = new MathematicalText("1", format);
    var superscript = new MathematicalText("2", format);
    var scripts = new MathRightSubSuperscriptElement(baseText, subscript, superscript);
    scripts.AlignScripts = i == 1;

    var portion = (MathPortion)shape.TextFrame.Paragraphs[0].Portions[0];
    portion.PortionFormat.FontHeight = format.FontHeight;
    portion.PortionFormat.LatinFont = format.LatinFont;
    portion.MathParagraph.Add(new MathBlock(scripts));
}

presentation.Save("aligned-scripts.pptx", SaveFormat.Pptx);
```

![Két szerkeszthető kifejezés PowerPointban, balra AlignScripts false, jobbra true](aligned-scripts.png)

Balra az alsó index balra indul, mint a bázis kontúrja; jobbra a két index vízszintesen egymáshoz igazodik.

## **Határolók hozzáadása**

Használja az [Enclose](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/enclose/)‑t, hogy egy kifejezést határolók közé helyezzen. Több elemet tartalmazó határoló kifejezéseknél egy elválasztó karaktert is beállíthat.

![Határoló kifejezés, amely x‑et, y‑t és z‑t tartalmaz, függőleges vonalakkal elválasztva](powerpoint-math-equations_13.png)

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var mathShape = slide.Shapes.AddMathShape(20, 20, 700, 100);
var mathParagraph = ((MathPortion)mathShape.TextFrame.Paragraphs[0].Portions[0]).MathParagraph;

var delimiter = new MathematicalText("x")
    .Join("y")
    .Join("z")
    .Enclose('<', '>');
delimiter.SeparatorCharacter = '|';

mathParagraph.Add(new MathBlock(delimiter));

presentation.Save("delimiters.pptx", SaveFormat.Pptx);
```

### **Határolók méretezése és igazítása**

A [GrowToMatchOperandHeight](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathdelimiter/growtomatchoperandheight/) `true`‑ra állítása lehetővé teszi, hogy a zárójelek egy magas operandus köré nőjenek, `false`‑ra állításuk a normál méretüknél tartja őket. A [DelimiterShape](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathdelimiter/delimitershape/) a [MathDelimiterShape](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathdelimitershape/) két értékének egyiket veszi fel. A `Centered` a zárójeleket a matematikai tengely közepére helyezi, amely a „=” jel közepén halad. A `Match` a zárójeleket a tartalomhoz igazítja. Mindkét beállítás csak a határolókat érinti; a kifejezés magja változatlan.

A példa egy törtet helyez az `x` kitevőjébe, így a kifejezés a baseline‑tól feljebb nyúlik, mint alulra. Mind a négy egyenlet ugyanazokat a zárójeleket és betűbeállításokat használja.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

void AddExpression(float left, float top, bool grow, MathDelimiterShape shape)
{
    var fraction = new MathematicalText("a + b").Divide("c + d");
    var power = new MathematicalText("x").SetSuperscript(fraction);
    var delimiter = power.Enclose('(', ')');
    delimiter.GrowToMatchOperandHeight = grow;
    delimiter.DelimiterShape = shape;

    var mathShape = slide.Shapes.AddMathShape(left, top, 300, 100);
    var portion = (MathPortion)mathShape.TextFrame.Paragraphs[0].Portions[0];
    portion.PortionFormat.FontHeight = 32;
    var equation = new MathematicalText("y = ").Join(delimiter);
    portion.MathParagraph.Add(equation);
}

AddExpression(20, 20, true, MathDelimiterShape.Centered);
AddExpression(350, 20, true, MathDelimiterShape.Match);
AddExpression(20, 140, false, MathDelimiterShape.Centered);
AddExpression(350, 140, false, MathDelimiterShape.Match);

presentation.Save("delimiter-sizing.pptx", SaveFormat.Pptx);
```

PowerPointban hasonlítsa össze a sorokat a növekedés hatását szemléltetve. A felső sorban a zárójelek növekednek a kitevő körül, mindkét alakzat hasonló. Az alsó sorban a növekedés ki van kapcsolva. A kisebb baloldali zárójelek (`Centered`) a „=” jelhez vannak igazítva, míg a jobb oldali (`Match`) magasabban helyezkednek a kifejezés körül.

![Négy egyenlet PowerPointban, zárójel növekedés engedélyezve felül és letiltva alul, bal oldalon Centered, jobb oldalon Match](delimiter-sizing.png)

## **Keretdoboz hozzáadása**

Hívja a [ToBorderBox](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/toborderbox/)‑t egy törtön, hogy a teljes kifejezést keretbe vonja. Az eredményül kapott [IMathBorderBox](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathborderbox/) alapértelmezés szerint négy oldalt mutat. A [HideTop](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathborderbox/hidetop/), [HideBottom](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathborderbox/hidebottom/), [HideLeft](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathborderbox/hideleft/) és [HideRight](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathborderbox/hideright/) egyes oldalak eltüntetésére szolgál.

A példa hat példányban helyezi el ugyanazt a törtet egy dián. A törlés demonstrálásához minden oldalt elrejt, és beállítja a [StrikethroughBottomLeftToTopRight](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathborderbox/strikethroughbottomlefttotopright/)‑et egy emelkedő átlóhoz (↗) vagy a [StrikethroughTopLeftToBottomRight](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathborderbox/strikethroughtoplefttobottomright/)‑et egy csökkenő átlóhoz (↘). Használható továbbá a [StrikethroughHorizontal](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathborderbox/strikethroughhorizontal/) vagy a [StrikethroughVertical](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathborderbox/strikethroughvertical/) bármilyen kombinációban a látható oldalakkal.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
presentation.SlideSize.SetSize(540, 220, SlideSizeScaleType.DoNotScale);
var slide = presentation.Slides[0];

IMathBorderBox AddFraction(float x, float y, bool hideBorder = false)
{
    var fraction = new MathematicalText("x+1").Divide("y+2");
    var box = fraction.ToBorderBox();
    box.HideTop = box.HideBottom = box.HideLeft = box.HideRight = hideBorder;

    var shape = slide.Shapes.AddMathShape(x, y, 160, 90);
    var portion = (MathPortion)shape.TextFrame.Paragraphs[0].Portions[0];
    portion.PortionFormat.FontHeight = 28;
    portion.MathParagraph.Add(new MathBlock(box));
    return box;
}

AddFraction(10, 10);

var partial = AddFraction(190, 10);
partial.HideTop = true;
partial.HideRight = true;

AddFraction(370, 10, hideBorder: true).StrikethroughBottomLeftToTopRight = true;
AddFraction(10, 120, hideBorder: true).StrikethroughTopLeftToBottomRight = true;
AddFraction(190, 120, hideBorder: true).StrikethroughHorizontal = true;
AddFraction(370, 120).StrikethroughVertical = true;

presentation.Save("border-box.pptx", SaveFormat.Pptx);
```

![Hat szerkeszthető tört PowerPointban. Felső sor: teljes keret, alul és bal oldal, emelkedő átló. Alsó sor: csökkenő átló, vízszintes vonal, függőleges vonal teljes kerettel.](border-box-fractions.png)

Ezen tört esetén a vízszintes átló átfedi a törtvonalat. A függőleges átló a számlálót és a nevezőt is átszeli, miközben a körülötte lévő keret látható marad. Ezek a vonalak a teljes kifejezést díszítik. A szokásos szövegszakaszos áthúzás karakterekre vonatkozik. A prezentáció újbóli megnyitása után a számláló és a nevező továbbra is szerkeszthető marad.

## **Láthatóság és elrendezés vezérlése fantom elemekkel**

A [MathPhantom](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathphantom/) segítségével egy kifejezést úgy tehetünk láthatóvá vagy láthatatlanná, hogy közben a kifejezés a képlet elrendezéséhez hozzájáruló helyet továbbra is foglalja. Az [IMathPhantom](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathphantom/) tulajdonságai:

| Property | Effect |
| --- | --- |
| [Show](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathphantom/show/) | `false` beállítva elrejti a kifejezést. Méretei továbbra is részt vesznek az elrendezésben, hacsak a lenti tulajdonságok nem `true`. |
| [ZeroWidth](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathphantom/zerowidth/) | A kifejezés vízszintes szélességét nullának tekinti, így a szomszédos elemek közelebb kerülhetnek. |
| [ZeroAsc](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathphantom/zeroasc/) | A kifejezés felemelkedését (a baseline fölötti magasságot) nullának tekinti, csökkentve a fölötte lévő helyet. |
| [ZeroDesc](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathphantom/zerodesc/) | A kifejezés leereszkedését (a baseline alatti mélységet) nullának tekinti, így például egy törtvonal vagy más tartalom közelebb kerülhet a szomszédos elemekhez. |

A baseline az a referencia vonal, amelyen a szokásos matematikai betűk ülnek. A tartalom elrejtése nem szünteti meg a méreteket, a méret nullává tétele pedig nem távolítja el a kifejezést. Az alap kifejezés továbbra is elérhető a [Base](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathphantom/base/)‑on keresztül. A [Show](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathphantom/show/) visszaállítása `true`‑ra újra megjeleníti, a méret beállítások változatlanok maradnak.

Az alábbi példa öt egymás mellett elhelyezett változatot hoz létre: egy látható tört, egy rejtett tört, amely helyet foglal, és három rejtett tört, amelynél egy dimenziót nullának tekintenek. Mindegyik változat ugyanazt a környező kifejezést és Cambria Math 24 pont betűt használ. Az összes egyenlet‑alakzat ugyanazzal a felső pozícióval rendelkezik, amelyet a szürke segédvonal jelöl. A fantom elhelyezése egy külső tört számlálójában megkönnyíti a függőleges elrendezés változásának észlelését.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
presentation.SlideSize.SetSize(1000, 180, SlideSizeScaleType.DoNotScale);
var slide = presentation.Slides[0];

var labels = new[] { "Visible", "Hidden: reserves space", "Hidden: ZeroWidth", "Hidden: ZeroAsc", "Hidden: ZeroDesc" };

var guide = slide.Shapes.AddAutoShape(ShapeType.Line, 10, 60, 980, 0);
guide.LineFormat.FillFormat.FillType = FillType.Solid;
guide.LineFormat.FillFormat.SolidFillColor.Color = System.Drawing.Color.LightGray;

for (var i = 0; i < labels.Length; i++)
{
    var left = 10 + i * 200;
    
    var label = slide.Shapes.AddAutoShape(ShapeType.Rectangle, left, 10, 190, 30);
    label.FillFormat.FillType = FillType.NoFill;
    label.LineFormat.FillFormat.FillType = FillType.NoFill;
    label.TextFrame.Text = labels[i];

    var labelFormat = label.TextFrame.Paragraphs[0].Portions[0].PortionFormat;
    labelFormat.FontHeight = 14;
    labelFormat.FillFormat.FillType = FillType.Solid;
    labelFormat.FillFormat.SolidFillColor.Color = System.Drawing.Color.Black;

    var fraction = new MathFraction(CreateText("a+b"), CreateText("c+d"));
    var phantom = new MathPhantom(fraction);
    phantom.Show = i == 0;
    phantom.ZeroWidth = i == 2;
    phantom.ZeroAsc = i == 3;
    phantom.ZeroDesc = i == 4;

    var numerator = new MathBlock(CreateText("x+")).Join(phantom).Join(CreateText("+y"));
    var equation = new MathFraction(numerator, CreateText("z"));

    var shape = slide.Shapes.AddMathShape(left, 60, 190, 100);
    shape.TextFrame.TextFrameFormat.AnchoringType = TextAnchorType.Top;

    var mathParagraph = ((IMathPortion)shape.TextFrame.Paragraphs[0].Portions[0]).MathParagraph;
    mathParagraph.Add(new MathBlock(equation));
}

presentation.Save("math-phantom.pptx", SaveFormat.Pptx);

MathematicalText CreateText(string value)
{
    var text = new MathematicalText(value);
    text.Format.FontHeight = 24;
    text.Format.LatinFont = new FontData("Cambria Math");
    return text;
}
```

![Öt egyenlet PowerPointban, összehasonlítva egy látható törtet, egy rejtett, de helyet foglaló törtet, valamint három rejtett törtet ZeroWidth, ZeroAsc vagy ZeroDesc beállítással](math-phantom.png)

## **Csoportosítás**

Használja a [Group](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/group/)‑t, hogy egy csoportosító karaktert helyezzen egy kifejezés fölé vagy alá. Hozzáadhat határt a csoportosított tagok címkézéséhez.

![x + y kifejezés csoportosítva, alatta a „any text” felirat](powerpoint-math-equations_15.png)

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var mathShape = slide.Shapes.AddMathShape(20, 20, 700, 120);
var mathParagraph = ((MathPortion)mathShape.TextFrame.Paragraphs[0].Portions[0]).MathParagraph;

var grouped = new MathematicalText("x + y")
    .Group('\u23DF', MathTopBotPositions.Bottom, MathTopBotPositions.Top)
    .SetLowerLimit("any text");

mathParagraph.Add(new MathBlock(grouped));

presentation.Save("grouped-terms.pptx", SaveFormat.Pptx);
```

## **Matematikai elemek formázása**

Formázó segédfüggvényeket csak akkor használja, ha a képlet tisztaságát növelik. Például a [Overbar](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/overbar/) egy vonalat helyez egy matematikai elem fölé.

![ABC matematikai kifejezés overbar‑ral](powerpoint-math-equations_14.png)

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var mathShape = slide.Shapes.AddMathShape(20, 20, 700, 100);
var mathParagraph = ((MathPortion)mathShape.TextFrame.Paragraphs[0].Portions[0]).MathParagraph;

var overbar = new MathematicalText("ABC").Overbar();

mathParagraph.Add(new MathBlock(overbar));

presentation.Save("overbar.pptx", SaveFormat.Pptx);
```

### **Szimbólum betűkészlet használata egyenletben**

Egy Wingdings nyilat két operándus között úgy illeszthet be, hogy egy külön [MathematicalText](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathematicaltext/) elemet hoz létre a nyílnak. A [SymbolFont](https://reference.aspose.com/slides/net/aspose.slides/ibaseportionformat/symbolfont/) beállítása a [MathematicalText.Format](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathematicaltext/format/)‑on keresztül csak a nyílnál használja a Wingdings betűkészletet, a két operandus formázását változatlanul hagyva.

Válassza ki a karakterkódot és a szimbólum betűkészletet együtt. A Wingdings a `U+F0E0`‑t jobb nyílnak jeleníti meg. Más betűkészlet másik glifet vagy egyáltalán nem jeleníti meg azt a kódpontot.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddMathShape(20, 20, 240, 90);
var mathPortion = (IMathPortion)shape.TextFrame.Paragraphs[0].Portions[0];

var left = new MathematicalText("A");
var arrow = new MathematicalText("\uF0E0");
var right = new MathematicalText("B");
arrow.Format.SymbolFont = new FontData("Wingdings");

var block = new MathBlock();
block.Add(left);
block.Add(arrow);
block.Add(right);
mathPortion.MathParagraph.Add(block);

presentation.Save("symbol-font-arrow.pptx", SaveFormat.Pptx);
```

A PowerPoint a mentett egyenletet az alábbi módon jeleníti meg. Mindhárom elem szerkeszthető marad.

![Szerkeszthető egyenlet Wingdings jobb nyíllal A és B között](symbol-font-arrow.png)

A [LoadOptions.DefaultSymbolFont](https://reference.aspose.com/slides/net/aspose.slides/loadoptions/defaultsymbolfont/) konfigurálja az alapértelmezett szimbólum betűkészletet a prezentáció betöltésekor. Egy szimbólum betűkészlet egyedi elemhez való hozzárendelése nem ágyazza be a betűkészletet a prezentációba. A Wingdings betűkészletnek elérhetőnek kell lennie a megjelenítő környezetben.

### **Meglévő egyenlet szövegének formázása**

Egy létező egyenlet szövegének formázásához járja be az egyes matematikai blokkok elemtömbjét. Az [IMathElement.GetChildren](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/getchildren/) csak a közvetlen gyermekeket adja vissza, így rekurzívan kell hívni, hogy a törtek, script‑ek, gyökök és egyéb beágyazott struktúrák szövegéhez is eljusson. Ellenőrizze a jelenlegi elemet és annak gyermekeit is, hogy a kiinduló elem, ha [MathematicalText](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathematicaltext/), szintén bekerüljön.

Ez a példa egy prezentációt feltételez, amely például a `z = xᵢ / ∛y` egyenletet tartalmazza, ahol a tört számlálóban egy alsó index, a nevezőben egy gyök szerepel. Ha csak a blokk felső szintű elemeit dolgozná fel, a tört belsejében lévő szöveg kimaradna. A példa megtalálja a matematikai részeket a dia szövegdobozokban, a blokkokat a [IMathPortion.MathParagraph](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathportion/mathparagraph/)‑on keresztül érheti el, és minden szövegelemen a [Format](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathematicaltext/format/) tulajdonságon keresztül a [FontHeight](https://reference.aspose.com/slides/net/aspose.slides/baseportionformat/fontheight/) 28 pontra állítja.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.MathText;

using var presentation = new Presentation("input.pptx");

foreach (var slide in presentation.Slides)
{
    foreach (var shape in slide.Shapes)
    {
        if (shape is not IAutoShape autoShape || autoShape.TextFrame == null)
            continue;

        foreach (var paragraph in autoShape.TextFrame.Paragraphs)
        {
            foreach (var portion in paragraph.Portions)
            {
                if (portion is IMathPortion mathPortion)
                {
                    foreach (var block in mathPortion.MathParagraph)
                        FormatMathText(block);
                }
            }
        }
    }
}

presentation.Save("formatted-equations.pptx", SaveFormat.Pptx);

void FormatMathText(IMathElement element)
{
    if (element is MathematicalText text)
        text.Format.FontHeight = 28;

    foreach (var child in element.GetChildren())
        FormatMathText(child);
}
```

A mentett prezentáció minden szinten frissített szövegformázással tartalmazza a feldolgozott egyenleteket, miközben a szövegtartalmát és a matematikai struktúráját megőrzi.

## **Gyors referencia**

| Feladat | Fő API |
| --- | --- |
| Matematikai szöveg létrehozása | [MathematicalText](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathematicaltext/) |
| Elek kombinálása | [IMathElement.Join](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/join/) |
| Törtek létrehozása | [IMathElement.Divide](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/divide/) |
| Felső‑ vagy alsó index hozzáadása | [SetSuperscript](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/setsuperscript/), [SetSubscript](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/setsubscript/) |
| Függvények hozzáadása | [Function](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/function/), [AsArgumentOfFunction](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/asargumentoffunction/) |
| Gyökök hozzáadása | [IMathElement.Radical](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/radical/) |
| Határok hozzáadása | [SetLowerLimit](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/setlowerlimit/), [SetUpperLimit](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/setupperlimit/) |
| Bal‑oldali indexek hozzáadása | [SetSubSuperscriptOnTheLeft](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/setsubsuperscriptontheleft/) |
| Összegeket és integrálokat hozzáadása | [Nary](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/nary/), [Integral](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/integral/) |
| Mátrixok hozzáadása | [MathMatrix](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathmatrix/) |
| Egyenlet‑tömbök hozzáadása | [ToMathArray](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/tomatharray/) |
| Határolók hozzáadása | [Enclose](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/enclose/) |
| Vízszintes vonalak és keretek | [Overbar](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/overbar/), [ToBorderBox](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/toborderbox/) |
| Tagok csoportosítása | [Group](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathelement/group/) |

## **GYIK**

**Szerkeszthetem a meglévő PowerPoint egyenletet?**

Igen. Nyissa meg a prezentációt, keresse meg azt az alakzatot, amely [MathPortion](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathportion/)‑t tartalmaz, szerezze be annak [MathParagraph](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathportion/mathparagraph/)‑ját, és frissítse a bekezdésben lévő matematikai blokkokat.

**Az egyenletek szerkeszthető PowerPoint‑matematikaként vannak mentve?**

Igen. PPTX formátumba mentéskor az Aspose.Slides az egyenletet szerkeszthető Office‑math tartalomként írja ki.

**Exportálhatok egyenleteket LaTeX‑be?**

Igen. Szerezze be az egyenlet [IMathParagraph](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathparagraph/)-ját a [MathPortion](https://reference.aspose.com/slides/net/aspose.slides.mathtext/mathportion/)-ról, és hívja a [IMathParagraph.ToLatex](https://reference.aspose.com/slides/net/aspose.slides.mathtext/imathparagraph/tolatex/)‑et a közvetlen exportáláshoz. Egy teljes példáért lásd a [Export Math Equations from Presentations in .NET](/slides/hu/net/exporting-math-equations/#export-math-equations-to-latex) oldalt.