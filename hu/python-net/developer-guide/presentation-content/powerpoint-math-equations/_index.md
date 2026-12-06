---
title: Matematikai egyenletek hozzáadása PowerPoint prezentációkhoz Pythonban
linktitle: PowerPoint matematikai egyenletek
type: docs
weight: 80
url: /hu/python-net/powerpoint-math-equations/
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
- Python
- Aspose.Slides
description: "Matematikai egyenletek beszúrása és szerkesztése PowerPoint PPT és PPTX fájlokba az Aspose.Slides for Python via .NET segítségével, amely támogatja az OMML-t, a formázási vezérléseket és világos Python kódpéldákat."
---
## **Áttekintés**

A PowerPoint a képleteket Office Math Markup Language (OMML) formátumban tárolja. Az Aspose.Slides for Python via .NET segítségével programozottan hozhat létre ugyanolyan matematikai tartalmakat: törtöket, gyököket, függvényeket, határokat, N‑áris operátorokat, mátrixokat, tömböket és formázott matematikai blokkokat.

A PowerPointban a felhasználók általában a **Insert > Equation**‑ből adnak hozzá képleteket:

![PowerPoint Insert fül a Képletek parancs kiválasztva](powerpoint-math-equations_1.png)

Az eredmény szerkeszthető matematikai szöveg a dián:

![PowerPoint dia szerkeszthető matematikai egyenlettel](powerpoint-math-equations_2.png)

Az Aspose.Slides három fő objektum segítségével építi fel ezt a matematikai szöveget:

- Egy matematikai alakzat, amelyet a [add_math_shape](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_math_shape/) hoz létre, az a forma, amely a képletet tartalmazza.
- A [MathPortion](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathportion/) a matematikai tartalmat tárolja az alakzat szövegdobozában.
- A [MathParagraph](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathparagraph/) egy vagy több [MathBlock](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathblock/) objektumot tartalmaz.

A lenti példák a legtöbb esetben a [MathematicalText](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathematicaltext/) és a [MathElementBase](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/) folyékony metódusait használják a kód rövid és olvasható tartásához.

MathML export esetén lásd a [Export Math Equations from Presentations in Python via .NET](/slides/hu/python-net/exporting-math-equations/) oldalt.

## **Egyenlet létrehozása**

Ez a példa a [add_math_shape](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_math_shape/) segítségével hoz létre egy matematikai alakzatot, és hozzáadja a Pitagorasz-tételt:

![A képlet: c négyzet egyenlő a négyzet + b négyzet](powerpoint-math-equations_3.png)

```py
import aspose.slides as slides
import aspose.slides.mathtext as math

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    math_shape = slide.shapes.add_math_shape(20, 20, 700, 120)
    math_paragraph = math_shape.text_frame.paragraphs[0].portions[0].math_paragraph

    equation = (
        math.MathematicalText("c")
        .set_superscript("2")
        .join("=")
        .join(math.MathematicalText("a").set_superscript("2"))
        .join("+")
        .join(math.MathematicalText("b").set_superscript("2"))
    )

    math_paragraph.add(equation)

    presentation.save("pythagorean-theorem.pptx", slides.export.SaveFormat.PPTX)
```

{{% alert color="info" title="Megjegyzés" %}}

[add_math_shape](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_math_shape/) egy olyan alakzatot hoz létre, amely már tartalmaz egy matematikai bekezdést. Érje el az első [MathPortion](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathportion/)-t, szerezze meg a [math_paragraph](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathportion/math_paragraph/)-t, és adjon hozzá matematikai blokkokat vagy elemeket.

{{% /alert %}}

### **Matematikai blokkok kombinálása**

Ha egy egyenlet részei önálló [MathBlock](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathblock/) objektumokként épülnek fel, használja a [join_block](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathblock/join_block/) metódust a kombináláshoz. A példa a `c² =` kifejezést a bal blokkban, az `a² + b²`‑t a jobb blokkban építi fel. A [set_superscript](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/set_superscript/) minden három hatványhoz szerkeszthető matematikai felső indexet hoz létre.

```py
import aspose.slides as slides
import aspose.slides.mathtext as math

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_math_shape(20, 20, 600, 100)
    math_paragraph = shape.text_frame.paragraphs[0].portions[0].math_paragraph

    left_block = math.MathBlock()
    left_block.add(math.MathematicalText("c").set_superscript("2"))
    left_block.add(math.MathematicalText("="))

    right_block = math.MathBlock()
    right_block.add(math.MathematicalText("a").set_superscript("2"))
    right_block.add(math.MathematicalText("+"))
    right_block.add(math.MathematicalText("b").set_superscript("2"))

    combined_block = left_block.join_block(right_block)
    math_paragraph.add(combined_block)

    presentation.save("equation.pptx", slides.export.SaveFormat.PPTX)
```

[join_block](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathblock/join_block/) visszaadja magát a `left_block`‑ot, amely most már sorrendben mindkét részt tartalmaz, a `right_block` pedig üres marad. A kombinált blokkot csak egyszer adjuk hozzá a [MathParagraph](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathparagraph/)-hoz. Az `equation.pptx` újranyitása után a bekezdés egyetlen blokkot tartalmaz, amely a `c² = a² + b²`‑t reprezentálja, és mindhárom hatvány matematikai felső indexként megmarad.

A [add](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathblock/add/) `left_block.add(right_block)` hívása inkább egy blokk közvetlen egymásba ágyazására próbálkozik, és `RuntimeError`‑t eredményez, amely egy .NET `InvalidOperationException`‑t csomagol.

## **Törtök hozzáadása**

Használja a [divide](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/divide/) módszert tört létrehozásához. A tört stílusát a [MathFractionTypes](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathfractiontypes/) segítségével választhatja ki.

![Döntött matematikai tört, amely egyet oszt el x‑szel](powerpoint-math-equations_4.png)

```py
import aspose.slides as slides
import aspose.slides.mathtext as math

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    math_shape = slide.shapes.add_math_shape(20, 20, 700, 100)
    math_paragraph = math_shape.text_frame.paragraphs[0].portions[0].math_paragraph

    fraction = math.MathematicalText("1").divide("x", math.MathFractionTypes.SKEWED)

    math_paragraph.add(math.MathBlock(fraction))

    presentation.save("fraction.pptx", slides.export.SaveFormat.PPTX)
```

A rétegezett tört esetén használja a [MathFractionTypes.BAR](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathfractiontypes/) értéket:

```py
import aspose.slides.mathtext as math

stacked_fraction = math.MathematicalText("x + 1").divide("y - 1", math.MathFractionTypes.BAR)
```

## **Gyökök hozzáadása**

Használja a [radical](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/radical/) metódust négyzetgyök, köbgyök vagy más gyök létrehozásához. A jelenlegi elem lesz az alap, a paraméter pedig a gyök fokszáma.

![n‑edik gyök kifejezés, ahol x áll a gyökjel alatt](powerpoint-math-equations_5.png)

```py
import aspose.slides as slides
import aspose.slides.mathtext as math

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    math_shape = slide.shapes.add_math_shape(20, 20, 700, 100)
    math_paragraph = math_shape.text_frame.paragraphs[0].portions[0].math_paragraph

    radical = math.MathematicalText("x").radical("n")

    math_paragraph.add(math.MathBlock(radical))

    presentation.save("radical.pptx", slides.export.SaveFormat.PPTX)
```

### **A négyzetgyök fokszámának megjelenítése vagy elrejtése**

A négyzetgyök megjeleníthet egy explicite 2‑t vagy a hagyományos √x jelölést használhatja. A [MathRadical](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathradical/) [hide_degree](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathradical/hide_degree/) tulajdonsága határozza meg, melyik forma jelenik meg. Mindkét forma megőrzi a 2‑es fokszámot és a radikandust (x) a szerkeszthető egyenletben.

![A x négyzetgyöke, bal oldalon a 2 látható, jobb oldalon rejtett](square-root-degree.png)

A példa ugyanazt a négyzetgyököt kétszer menti. A `visible-degree.pptx` fájlban a 2 látható, a `hidden-degree.pptx` fájlban rejtett.

```py
import aspose.slides as slides
import aspose.slides.mathtext as math

with slides.Presentation() as presentation:
    slide = presentation.slides[0]
    
    radical = math.MathematicalText("x").radical("2")

    shape = slide.shapes.add_math_shape(20, 20, 200, 100)
    portion = shape.text_frame.paragraphs[0].portions[0]
    portion.math_paragraph.add(math.MathBlock(radical))

    radical.hide_degree = False
    presentation.save("visible-degree.pptx", slides.export.SaveFormat.PPTX)

    radical.hide_degree = True
    presentation.save("hidden-degree.pptx", slides.export.SaveFormat.PPTX)
```

## **Függvények és határok hozzáadása**

Használja az [as_argument_of_function](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/as_argument_of_function/) vagy a [function](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/function/) metódust olyan függvényekhez, mint `sin(x)`, `log(x)`, vagy egyedi függvénynevek. Határok esetén helyezze a `lim`‑et egy [MathLimit](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathlimit/) objektumba, vagy használja a [set_lower_limit](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/set_lower_limit/) metódust.

![Az x határa, ahogy x a végtelen felé tart](powerpoint-math-equations_8.png)

```py
import aspose.slides as slides
import aspose.slides.mathtext as math

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    math_shape = slide.shapes.add_math_shape(20, 20, 700, 100)
    math_paragraph = math_shape.text_frame.paragraphs[0].portions[0].math_paragraph

    limit = (
        math.MathematicalText("lim")
        .set_lower_limit("x\u2192\u221E")
        .function("x")
    )

    math_paragraph.add(math.MathBlock(limit))

    presentation.save("functions-and-limits.pptx", slides.export.SaveFormat.PPTX)
```

Egy egyedi függvénynév esetén tegye a függvénynevet a jelenlegi elemnek, majd hívja a [function](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/function/) metódust a argumentummal:

```py
import aspose.slides.mathtext as math

custom_function = math.MathematicalText("f").function("x + 1")
```

## **N‑áris operátorok és integrálok hozzáadása**

Használja a [nary](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/nary/) metódust összegekkel, uniókkal, metszetekkel és más nagy operátorokkal. Az [integral](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/integral/) metódus integrálokhoz. Mindkét módszer lehetővé teszi alsó és felső határ beállítását.

![Összegzés alsó és felső határral](powerpoint-math-equations_7.png)

```py
import aspose.slides as slides
import aspose.slides.mathtext as math

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    math_shape = slide.shapes.add_math_shape(20, 20, 700, 120)
    math_paragraph = math_shape.text_frame.paragraphs[0].portions[0].math_paragraph

    summation_base = (
        math.MathematicalText("x")
        .set_superscript("k")
        .join(math.MathematicalText("a").set_superscript("n-k"))
    )

    summation = summation_base.nary(math.MathNaryOperatorTypes.SUMMATION, "k=0", "n")

    math_paragraph.add(math.MathBlock(summation))

    presentation.save("nary-operators.pptx", slides.export.SaveFormat.PPTX)
```

Az N‑áris operátorok nagy operátorok opcionális határral. Egyszerű operátorok, mint `+`, `-`, és `=` általában [MathematicalText](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathematicaltext/) –ként kerülnek hozzáadásra, és az kifejezésbe fűzhetők.

Integrál esetén használja a [integral](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/integral/) metódust:

```py
import aspose.slides.mathtext as math

integral_base = math.MathematicalText("x").join(math.MathematicalText("dx").to_box())
integral = integral_base.integral(math.MathIntegralTypes.SIMPLE, "0", "1")
```

## **Összetett operátor létrehozása**

Az `==` egyetlen operátorként két operandus között való használatához hívja a [to_box](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/to_box/) metódust azon [MathematicalText](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathematicaltext/) objektumon, amely mindkét egyenlőségjelet tartalmazza. Az eredményül kapott [MathBox](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathbox/) objektumban állítsa a [operator_emulator](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathbox/operator_emulator/) értékét **True**‑ra, hogy a csoport matematikai operátorként működjön. Alapértelmezett érték **False**.

A [no_break](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathbox/no_break/) szabályozza a sortöréseket a dobozon belül. A példa kifejezetten **True**‑ra állítja, hogy a két egyenlőségjel együtt maradjon. A képlet többi része továbbra is tördelhető.

```py
import aspose.slides as slides
import aspose.slides.mathtext as math

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    math_shape = slide.shapes.add_math_shape(20, 20, 300, 60)
    math_paragraph = math_shape.text_frame.paragraphs[0].portions[0].math_paragraph

    compound_operator = math.MathematicalText("==").to_box()
    compound_operator.operator_emulator = True
    compound_operator.no_break = True

    equation = math.MathematicalText("a").join(compound_operator).join(math.MathematicalText("b"))
    math_paragraph.add(equation)

    presentation.save("compound-operator.pptx", slides.export.SaveFormat.PPTX)
```

## **Mátrixok hozzáadása**

Használja a [MathMatrix](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathmatrix/) osztályt sorok és oszlopok definiálásához. Alapértelmezésben a mátrixok nem tartalmaznak zárójeleket, ezért ha számológép, szögletes vagy kapcsos zárójelekre van szükség, azokat manuálisan kell körülvenni.

![Két soros matematikai mátrix, egy üres cellával](powerpoint-math-equations_10.png)

```py
import aspose.slides as slides
import aspose.slides.mathtext as math

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    math_shape = slide.shapes.add_math_shape(20, 20, 700, 120)
    math_paragraph = math_shape.text_frame.paragraphs[0].portions[0].math_paragraph

    matrix = math.MathMatrix(2, 3)

    matrix[0, 0] = math.MathematicalText("1")
    matrix[0, 1] = math.MathematicalText("x")
    matrix[1, 0] = math.MathematicalText("x")
    matrix[1, 1] = math.MathematicalText("2")
    matrix[1, 2] = math.MathematicalText("y")
    math_paragraph.add(math.MathBlock(matrix))

    presentation.save("matrix.pptx", slides.export.SaveFormat.PPTX)
```

### **Üres mátrixcellák helykitöltőinek megjelenítése vagy elrejtése**

Alapértelmezésben a [MathMatrix.hide_placeholders](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathmatrix/hide_placeholders/) **False**. A PowerPoint pontozott keretet mutat minden üres cellában szerkesztés közben. Ha **True**‑ra állítja, a keretek el lesznek rejtve.

Az alábbi példa megnyitja a [diagonal-matrix.pptx](diagonal-matrix.pptx) 2 × 2‑es mátrixát, és egy másolatot helyez mellé. Mindkét mátrix átlójában `a` és `b` áll, a többi két cella **None** értéken marad.

```py
import aspose.slides as slides

with slides.Presentation("diagonal-matrix.pptx") as presentation:
    slide = presentation.slides[0]
    original = slide.shapes[0]

    copy = slide.shapes.add_clone(original)
    copy.x = 360

    for shape, hide in ((original, False), (copy, True)):
        portion = shape.text_frame.paragraphs[0].portions[0]
        matrix = portion.math_paragraph[0][0]
        matrix.hide_placeholders = hide

    presentation.save("matrix-placeholders.pptx", slides.export.SaveFormat.PPTX)
```

Nyissa meg a `matrix-placeholders.pptx` fájlt a PowerPoint normál nézetében. Kattintson az egyenlet valamelyik részére a szerkesztéshez, majd kattintson a dia egy üres részére, hogy összehasonlítsa a két mátrixot.

| `hide_placeholders = False` | `hide_placeholders = True` |
|:---:|:---:|
| ![PowerPoint pontozott keretekkel a két üres cellában.](matrix-placeholders-visible.png) | ![PowerPoint csak az átlóban lévő a és b értékeket mutatja.](matrix-placeholders-hidden.png) |

A helykitöltők elrejtése megtartja a sorok és oszlopok integritását. Mindkét mátrix továbbra is 2 × 2 marad, az üres cellák **None** értéken maradnak, nem alakulnak nullává. A pontozott keretek csak szerkesztési segédeszközök a PowerPointban.

### **Meglévő mátrix szerkesztése**

Tegyük fel, hogy egy lineáris algebra óra a `matrix.pptx` fájlban lévő koefficiencsmátrixszal indul, amelyet a **[Add Matrices](#add-matrices)** példában hoztunk létre. A következő feladat során megtartja az első egyenletet, a másodikat két újra cseréli, és a változók halmazát módosítja. A meglévő mátrixot [MathMatrix](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathmatrix/)‑ként érheti el, hogy a még érvényben lévő koefficienseket megőrizze.

![Eredeti két soros koefficiencsmátrix 1, x és egy üres cella az első sorban; x, 2 és y a második sorban](matrix-before-edit.png)

A sor- és oszlopindexek nullától indulnak, és az aktuális állapotra vonatkoznak minden hívásnál. Egy 1‑es index előtti sor beszúrása az eredeti második sort 2‑es indexű sorra helyezi. A 2‑es index utáni beszúrás új sort ad a végére. A 2‑es sor törlése eltávolítja az eredeti második egyenletet, és a beszúrt sort egy pozícióval felfelé mozgatja. Az oszlopok hasonló módon eltolódnak.

```py
import aspose.slides as slides
import aspose.slides.mathtext as math

with slides.Presentation("matrix.pptx") as presentation:
    shape = presentation.slides[0].shapes[0]
    portion = shape.text_frame.paragraphs[0].portions[0]
    matrix = portion.math_paragraph[0][0]

    matrix.insert_row_before(1)
    matrix.insert_row_after(2)
    matrix.delete_row(2)

    matrix.insert_column_before(1)
    matrix.insert_column_after(3)
    matrix.delete_column(3)

    matrix[1, 0] = math.MathematicalText("12")
    matrix[1, 1] = math.MathematicalText("1")
    matrix[2, 2] = math.MathematicalText("10")
    matrix[2, 3] = math.MathematicalText("1")
    for row in range(matrix.row_count):
        for column in range(matrix.column_count):
            if matrix[row, column] is None:
                matrix[row, column] = math.MathematicalText("0")

    matrix.set_column_alignment(0, math.MathHorizontalAlignment.LEFT)
    matrix.set_columns_alignment(1, 3, math.MathHorizontalAlignment.RIGHT)

    presentation.save("updated-matrix.pptx", slides.export.SaveFormat.PPTX)
```

A [set_column_alignment](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathmatrix/set_column_alignment/) a bal oszlopot balra igazítja. A [set_columns_alignment](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathmatrix/set_columns_alignment/) három egymást követő oszlopot jobbra igazít, az 1‑es indextől kezdve. Az `updated-matrix.pptx` fájlban a mátrix három egyenletet és négy változót tartalmaz. Az eredeti első sor koefficiensei `1` és `x` mostantól az első és a harmadik oszlopban jelennek meg.

![Frissített három soros mátrix a sorok 1, 0, x, 0; 12, 1, 0, 0; és 0, 0, 10, 1 megjelenítésével](matrix-after-edit.png)

### **Mátrix sor- és oszloptávolság beállítása**

A példa megnyitja a [fraction-matrix.pptx](fraction-matrix.pptx) 2 × 2‑es törtmátrixát, majd a minimum oszlopszélességet 48 pont, az oszlopköz 12 pont, a sorköz pedig 1,5 sort állít be.

```py
import aspose.slides as slides
import aspose.slides.mathtext as math

with slides.Presentation("fraction-matrix.pptx") as presentation:
    shape = presentation.slides[0].shapes[0]
    portion = shape.text_frame.paragraphs[0].portions[0]
    matrix = portion.math_paragraph[0][0]

    matrix.min_column_width = 960
    matrix.column_gap_rule = math.MathSpacingRules.EXACTLY
    matrix.column_gap = 240
    matrix.row_gap_rule = math.MathSpacingRules.MULTIPLE
    matrix.row_gap = 3

    presentation.save("matrix-spacing.pptx", slides.export.SaveFormat.PPTX)
```

A [min_column_width](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathmatrix/min_column_width/) a minimum oszlopszélességet adja meg twip‑ben (20 twip = 1 pont). A [column_gap](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathmatrix/column_gap/) a szomszédos oszlopok közti távolságot növeli. Mindkettő a két oszlop kezdőpontjainak távolságához járul hozzá.

A [column_gap_rule](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathmatrix/column_gap_rule/) és a [row_gap_rule](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathmatrix/row_gap_rule/) a [MathSpacingRules](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathspacingrules/) értékét választja minden irányra. `EXACTLY` esetén a gap értékek twip‑ben vannak megadva. `MULTIPLE` esetén a `column_gap` egysége 0,5 em, a [row_gap](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathmatrix/row_gap/) egysége pedig fél sor. A többi oszloptávolság‑szabály figyelmen kívül hagyja a `column_gap`‑et.

Ezek a beállítások csak a mátrixon belül érvényesek. A bekezdés távolság a környező szöveg elrendezését szabályozza. Egyenlet-tömb sorok távolságához lásd a **[Configure Row Spacing](#configure-row-spacing)** szekciót.

## **Egyenlet‑tömbök hozzáadása**

Használja a [to_math_array](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/to_math_array/) metódust, ha igazított egyenletekre vagy függőleges kifejezéstömbre van szükség.

![Függőleges egyenlet‑tömb, ahol az x a y felett áll](powerpoint-math-equations_11.png)

```py
import aspose.slides as slides
import aspose.slides.mathtext as math

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    math_shape = slide.shapes.add_math_shape(20, 20, 700, 140)
    math_paragraph = math_shape.text_frame.paragraphs[0].portions[0].math_paragraph

    equation_array = (
        math.MathematicalText("x")
        .join("y")
        .to_math_array()
    )

    math_paragraph.add(math.MathBlock(equation_array))

    presentation.save("equation-array.pptx", slides.export.SaveFormat.PPTX)
```

### **Tömb igazítása a környező elemekhez**

A [MathArray.base_justification](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/matharray/base_justification/) vezérli a tömb függőleges igazítását a mellette lévő matematikai elemekhez képest. A lenti példa összehasonlítja az első sor, a tömb középső sor és az utolsó sor igazítását.

Az alábbi példa három azonos tömböt hoz létre, mindegyik három soros, a szomszédos elemek `A=` és `=B`. Az összes matematikai szöveg Cambria Math, 24 pont. Csak a tömb igazítása változik.

```py
import aspose.slides as slides
import aspose.slides.mathtext as math


def create_text(value):
    text = math.MathematicalText(value)
    text.format.font_height = 24
    text.format.latin_font = slides.FontData("Cambria Math")
    return text


with slides.Presentation() as presentation:
    presentation.slide_size.set_size(780, 200, slides.SlideSizeScaleType.DO_NOT_SCALE)
    slide = presentation.slides[0]
    alignments = [math.MathVerticalAlignment.TOP, math.MathVerticalAlignment.CENTER, math.MathVerticalAlignment.BOTTOM]
    labels = ["Top", "Center", "Bottom"]

    for i, alignment in enumerate(alignments):
        label = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20 + i * 260, 10, 240, 30)
        label.fill_format.fill_type = slides.FillType.NO_FILL
        label.line_format.fill_format.fill_type = slides.FillType.NO_FILL
        label.text_frame.text = labels[i]
        label_format = label.text_frame.paragraphs[0].portions[0].portion_format
        label_format.font_height = 16
        label_format.fill_format.fill_type = slides.FillType.SOLID
        label_format.fill_format.solid_fill_color.color = slides.Color.black

        math_shape = slide.shapes.add_math_shape(20 + i * 260, 60, 240, 130)
        math_shape.text_frame.text_frame_format.anchoring_type = slides.TextAnchorType.TOP
        math_paragraph = math_shape.text_frame.paragraphs[0].portions[0].math_paragraph
        math_paragraph.justification = math.MathJustification.LEFT_JUSTIFIED

        rows = [create_text("x+y=3"), create_text("x-y=1"), create_text("x=2")]
        equation_array = math.MathArray(rows)
        equation_array.base_justification = alignment
        left_text = create_text("A=")
        right_text = create_text("=B")
        equation = math.MathBlock(left_text).join(equation_array).join(right_text)
        math_paragraph.add(equation)

    presentation.save("equation-array-alignment.pptx", slides.export.SaveFormat.PPTX)
```

A következő összehasonlítás mutatja a PowerPointban mentett prezentációt. Figyelje meg az `A=` és `=B` pozícióját minden tömb mellett.

![Egyenlet‑tömbök a PowerPointban felső, középső és alsó igazítással, azonos szomszédos elemekkel](equation-array-alignment.png)

### **Sor‑távolság beállítása**

A [row_spacing_rule](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/matharray/row_spacing_rule/) választja ki a sorok távolságszabályát a tömbön belül. A [row_spacing](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/matharray/row_spacing/) numerikus értékkel explicit távolságot ad, amelyet a preset szabályok figyelmen kívül hagynak.

Pontos távolság esetén az érték pontban van megadva. Arányos távolság esetén fél sorban: a példában a `3` érték 1,5 sort jelent. Mindkét tulajdonságot állítsa be explicit érték esetén; csak a numerikus érték megváltoztatása nem választ szabályt.

Az alábbi példa öt prezentációt ment ugyanazzal az egyenlettel, igazítással és betűtípussal. Az első három presetet használ, az utolsó kettő explicit értékeket mutat.

```py
import aspose.slides as slides
import aspose.slides.mathtext as math


def create_text(value):
    text = math.MathematicalText(value)
    text.format.font_height = 24
    text.format.latin_font = slides.FontData("Cambria Math")
    return text


settings = [
    (math.MathRowSpacingRule.SINGLE_LINE_GAP, 0),
    (math.MathRowSpacingRule.ONE_AND_A_HALF_LINE_GAP, 0),
    (math.MathRowSpacingRule.TWO_LINE_GAP, 0),
    (math.MathRowSpacingRule.EXACTLY, 20),
    (math.MathRowSpacingRule.MULTIPLE, 3)
]

for rule, spacing in settings:
    file_name = f"equation-array-{rule.name}.pptx"
    with slides.Presentation() as presentation:
        math_shape = presentation.slides[0].shapes.add_math_shape(20, 20, 600, 300)
        paragraph = math_shape.text_frame.paragraphs[0]
        paragraph.paragraph_format.space_before = 0
        paragraph.paragraph_format.space_after = 0
        math_paragraph = paragraph.portions[0].math_paragraph
        math_paragraph.justification = math.MathJustification.LEFT_JUSTIFIED

        rows = [create_text("x+y=3"), create_text("x-y=1"), create_text("x=2")]
        equation_array = math.MathArray(rows)
        equation_array.base_justification = math.MathVerticalAlignment.CENTER
        equation_array.row_spacing_rule = rule
        equation_array.row_spacing = spacing
        left_text = create_text("A=")
        right_text = create_text("=B")
        equation = math.MathBlock(left_text).join(equation_array).join(right_text)
        math_paragraph.add(equation)

        presentation.save(file_name, slides.export.SaveFormat.PPTX)
```

A tömb sor‑távolsága különáll a bekezdés távolságától. A [space_before](https://reference.aspose.com/slides/python-net/aspose.slides/paragraphformat/space_before/) és [space_after](https://reference.aspose.com/slides/python-net/aspose.slides/paragraphformat/space_after/) a tartalmazó bekezdés körül ad helyet, nem a tömb sorai között. Hasonlóan a [MathParagraph.justification](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathparagraph/justification/) a teljes matematikai bekezdést igazítja vízszintesen; nem helyettesíti a tömb függőleges igazítását.

### **Az egyenlet‑oszlopok vízszintes elosztása**

Használja a [maximum_distribution](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/matharray/maximum_distribution/) metódust a tömb szélességének kiterjesztéséhez a tároló (pl. szövegdoboz) szélességére. Az [object_distribution](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/matharray/object_distribution/) segítségével a tömb oszlopait a tömb szélénél helyezi el. A környező szöveghez viszonyított függőleges igazításhoz használja a [base_justification](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/matharray/base_justification/)-t. A sorok közötti függőleges távolsághoz alkalmazza a [row_spacing_rule](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/matharray/row_spacing_rule/) és [row_spacing](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/matharray/row_spacing/)-t.

A példa ugyanazt a három sort négy egyenlő méretű keretbe helyezi. Az `x&=1&y&=2` szintaxisban az első és a harmadik `&` az egyenlőségjeleket igazítja a megfelelő oszlopokban, a középső `&` elválasztja az oszlopokat, hogy a PowerPoint szünetet tudjon tenni közöttük. Mind a négy tömb ugyanazt a betűméretet, sor‑távolságot és bekezdésformázást használja.

```py
import aspose.slides as slides
import aspose.slides.mathtext as math


def create_row(expression):
    text = math.MathematicalText(expression)
    text.format.font_height = 20
    return text


with slides.Presentation() as presentation:
    presentation.slide_size.set_size(720, 440, slides.SlideSizeScaleType.DO_NOT_SCALE)
    shapes = presentation.slides[0].shapes

    settings = [
        ("Both off", False, False),
        ("Maximum only", True, False),
        ("Object only", False, True),
        ("Both on", True, True),
    ]

    y = 5
    for label_text, maximum_distribution, object_distribution in settings:
        label = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 5, y, 145, 104)
        label.text_frame.text = label_text
        label.text_frame.paragraphs[0].portions[0].portion_format.font_height = 17

        frame = shapes.add_math_shape(155, y, 550, 104)
        frame.text_frame.text_frame_format.autofit_type = slides.TextAutofitType.NONE

        math_paragraph = frame.text_frame.paragraphs[0].portions[0].math_paragraph
        math_paragraph.justification = math.MathJustification.LEFT_JUSTIFIED

        rows = [create_row("x&=1&y&=2"), create_row("a+b+c&=12&z&=u+v"), create_row("k&=0&t&=3")]
        equation_array = math.MathArray(rows)
        equation_array.maximum_distribution = maximum_distribution
        equation_array.object_distribution = object_distribution

        math_paragraph.add(math.MathBlock(equation_array))
        y += 108

    presentation.save("equation-array-distribution.pptx", slides.export.SaveFormat.PPTX)
```

PowerPointban a **Both off** és **Object only** beállítások egyformák, mert a kompakt tömbnek nincs extra szélessége a szétosztáshoz. **Maximum only** esetén a PowerPoint mindkét oldalra üres helyet hagy a tömb tartalma és az oszlopok között. **Both on** esetén a külső oszlopok a rendelkezésre álló szélesség széléig nyúlnak, a felesleges hely pedig köztük oszlik el.

![PowerPoint összehasonlítás négy elosztási beállítással: kompakt oszlopok, hely a oszlopok körül és között, valamint oszlopok szétosztása a szélre](equation-array-distribution.png)

## **Trigonometrikus függvények hozzáadása**

Használja a [as_argument_of_function](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/as_argument_of_function/) metódust, ha az argumentum a jelenlegi elem, és a függvény neve már ismert.

![A trigonometrikus függvény cos alkalmazva 2x‑re](powerpoint-math-equations_6.png)

```py
import aspose.slides as slides
import aspose.slides.mathtext as math

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    math_shape = slide.shapes.add_math_shape(20, 20, 700, 100)
    math_paragraph = math_shape.text_frame.paragraphs[0].portions[0].math_paragraph

    cosine = math.MathematicalText("2x").as_argument_of_function(
        math.MathFunctionsOfOneArgument.COS
    )

    math_paragraph.add(math.MathBlock(cosine))

    presentation.save("trigonometric-function.pptx", slides.export.SaveFormat.PPTX)
```

## **Alsó és felső indexek hozzáadása**

Használja az alsó‑ és felső‑index segédfüggvényeket indexek és hatványok megadása közben. Ha az indexeknek a bázis bal oldalán kell megjelenniük, használja a [set_sub_superscript_on_the_left](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/set_sub_superscript_on_the_left/) metódust.

![Nagy Y betű baloldali alsó index 1‑el és felső index n‑nel](powerpoint-math-equations_9.png)

```py
import aspose.slides as slides
import aspose.slides.mathtext as math

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    math_shape = slide.shapes.add_math_shape(20, 20, 700, 100)
    math_paragraph = math_shape.text_frame.paragraphs[0].portions[0].math_paragraph

    scripts = math.MathematicalText("Y").set_sub_superscript_on_the_left("1", "n")

    math_paragraph.add(math.MathBlock(scripts))

    presentation.save("subscript-superscript.pptx", slides.export.SaveFormat.PPTX)
```

### **Jobb oldali alsó‑ és felső‑indexek igazítása**

Ha a két index ugyanahhoz a bázishoz tartozik, használja a [MathRightSubSuperscriptElement](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathrightsubsuperscriptelement/)‑et. Az [align_scripts](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathrightsubsuperscriptelement/align_scripts/) tulajdonság szabályozza a horizontális pozíciót: `False` (alapértelmezett) a bázis körvonalához igazítja, `True` a script-eket egymáshoz vízszintesen igazítja.

Ez a példa két példányban helyezi el ugyanazt a szerkeszthető kifejezést egymás mellett. Mindkettő matematikai dőlt f betűt (U+1D453) használ, alsó index 1, felső index 2, Cambria Math 72 pontban. A dőlt bázis miatt a különbség jól látható a PowerPointban. Telepítse a Cambria Math betűkészletet a példa futtatása előtt.

```py
import aspose.slides as slides
import aspose.slides.mathtext as math

with slides.Presentation() as presentation:
    presentation.slide_size.set_size(900, 250, slides.SlideSizeScaleType.DO_NOT_SCALE)
    slide = presentation.slides[0]

    text_format = slides.PortionFormat()
    text_format.font_height = 72
    text_format.latin_font = slides.FontData("Cambria Math")

    for i in range(2):
        left = 40 + i * 440
        shape = slide.shapes.add_math_shape(left, 75, 380, 150)

        base_text = math.MathematicalText("\U0001D453", text_format)
        subscript = math.MathematicalText("1", text_format)
        superscript = math.MathematicalText("2", text_format)
        scripts = math.MathRightSubSuperscriptElement(base_text, subscript, superscript)
        scripts.align_scripts = i == 1

        portion = shape.text_frame.paragraphs[0].portions[0]
        portion.portion_format.font_height = text_format.font_height
        portion.portion_format.latin_font = text_format.latin_font
        portion.math_paragraph.add(math.MathBlock(scripts))

    presentation.save("aligned-scripts.pptx", slides.export.SaveFormat.PPTX)
```

![Két szerkeszthető kifejezés a PowerPointban, bal oldalon align_scripts = False, jobb oldalon True](aligned-scripts.png)

Baloldalon az alsó index balra indul, mint a bázis körvonala; jobboldalon a két script vízszintesen igazodik egymáshoz.

## **Határolójelek hozzáadása**

Használja az [enclose](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/enclose/) metódust a kifejezés határolójelek közé helyezéséhez. Több elemből álló kifejezésekhez elválasztó karaktert is beállíthat.

![Határolójel‑kifejezés, amely x, y és z elemeket függőleges vonalakkal választ el](powerpoint-math-equations_13.png)

```py
import aspose.slides as slides
import aspose.slides.mathtext as math

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    math_shape = slide.shapes.add_math_shape(20, 20, 700, 100)
    math_paragraph = math_shape.text_frame.paragraphs[0].portions[0].math_paragraph

    delimiter = (
        math.MathematicalText("x")
        .join("y")
        .join("z")
        .enclose("<", ">")
    )
    delimiter.separator_character = "|"

    math_paragraph.add(math.MathBlock(delimiter))

    presentation.save("delimiters.pptx", slides.export.SaveFormat.PPTX)
```

### **Határolójelek méretezése és igazítása**

Állítsa a [grow_to_match_operand_height](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathdelimiter/grow_to_match_operand_height/) értékét **True**‑ra, hogy a zárójelek egy magas operandus köré nőjenek, vagy **False**‑ra, hogy normál méretűek maradjanak. A [delimiter_shape](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathdelimiter/delimiter_shape/) a [MathDelimiterShape](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathdelimitershape/) egyik értékét veszi fel. A `CENTERED` a zárójeleket a matematika tengely közepére helyezi (ami az egyenlőségjel közepén halad át). A `MATCH` a tartalomhoz igazítja. Mindkét beállítás csak a határolójelekre vonatkozik; a kifejezés magja változatlan marad.

A példa egy törtet helyez az `x` kitevőjébe, így a kifejezés a baseline fölött magasabb, mint alatta. Mind a négy egyenlet ugyanazokat a zárójeleket és betűtípust használja.

```python
import aspose.slides as slides
import aspose.slides.mathtext as math


def add_expression(slide, left, top, grow, shape):
    fraction = math.MathematicalText("a + b").divide("c + d")
    power = math.MathematicalText("x").set_superscript(fraction)
    delimiter = power.enclose("(", ")")
    delimiter.grow_to_match_operand_height = grow
    delimiter.delimiter_shape = shape

    math_shape = slide.shapes.add_math_shape(left, top, 300, 100)
    portion = math_shape.text_frame.paragraphs[0].portions[0]
    portion.portion_format.font_height = 32
    equation = math.MathematicalText("y = ").join(delimiter)
    portion.math_paragraph.add(equation)


with slides.Presentation() as presentation:
    slide = presentation.slides[0]
    add_expression(slide, 20, 20, True, math.MathDelimiterShape.CENTERED)
    add_expression(slide, 350, 20, True, math.MathDelimiterShape.MATCH)
    add_expression(slide, 20, 140, False, math.MathDelimiterShape.CENTERED)
    add_expression(slide, 350, 140, False, math.MathDelimiterShape.MATCH)

    presentation.save("delimiter-sizing.pptx", slides.export.SaveFormat.PPTX)
```

PowerPointban hasonlítsa össze a sorokat a növekedés hatásának megfigyeléséhez. A felső sorban a zárójelek nőnek, hogy befoglalják a kitevőt, és mindkét forma egységnek tűnik. Az alsó sorban a növekedés ki van kapcsolva. A bal oldali kisebb zárójelek (`CENTERED`) az egyenlőségjellel igazodnak, míg a jobb oldali (`MATCH`) magasabban helyezkednek el a kifejezés körül.

![Négy egyenlet a PowerPointban, a határolójel‑növekedés bekapcsolt és kikapcsolt állapotban, bal oldalon CENTERED, jobb oldalon MATCH](delimiter-sizing.png)

## **Határdoboz hozzáadása**

Hívja a [to_border_box](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/to_border_box/) metódust egy törtön, hogy a teljes kifejezést keretezze. A visszakapott [MathBorderBox](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathborderbox/) alapértelmezésben négy oldalt mutat. Az egyes oldalak eltávolításához használja a [hide_top](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathborderbox/hide_top/), [hide_bottom](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathborderbox/hide_bottom/), [hide_left](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathborderbox/hide_left/) és [hide_right](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathborderbox/hide_right/) metódusokat.

A példa hat másolatot helyez ugyanabból a törtből egy diára. A törlés megmutatásához rejtse el mind a négy oldalt, és állítsa be a [strikethrough_bottom_left_to_top_right](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathborderbox/strikethrough_bottom_left_to_top_right/) metódust egy emelkedő átló (↗) vagy a [strikethrough_top_left_to_bottom_right](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathborderbox/strikethrough_top_left_to_bottom_right/) metódust egy süllyedő átló (↘) létrehozásához. A [strikethrough_horizontal](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathborderbox/strikethrough_horizontal/) vagy a [strikethrough_vertical](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathborderbox/strikethrough_vertical/) kombinálható bármely látható oldallal.

```py
import aspose.slides as slides
import aspose.slides.mathtext as math


def add_fraction(slide, x, y, hide_border=False):
    fraction = math.MathematicalText("x+1").divide("y+2")
    box = fraction.to_border_box()
    box.hide_top = box.hide_bottom = box.hide_left = box.hide_right = hide_border

    shape = slide.shapes.add_math_shape(x, y, 160, 90)
    portion = shape.text_frame.paragraphs[0].portions[0]
    portion.portion_format.font_height = 28
    portion.math_paragraph.add(math.MathBlock(box))
    return box


with slides.Presentation() as presentation:
    presentation.slide_size.set_size(540, 220, slides.SlideSizeScaleType.DO_NOT_SCALE)
    slide = presentation.slides[0]

    add_fraction(slide, 10, 10)

    partial = add_fraction(slide, 190, 10)
    partial.hide_top = True
    partial.hide_right = True

    add_fraction(slide, 370, 10, hide_border=True).strikethrough_bottom_left_to_top_right = True
    add_fraction(slide, 10, 120, hide_border=True).strikethrough_top_left_to_bottom_right = True
    add_fraction(slide, 190, 120, hide_border=True).strikethrough_horizontal = True
    add_fraction(slide, 370, 120).strikethrough_vertical = True

    presentation.save("border-box.pptx", slides.export.SaveFormat.PPTX)
```

![Hat szerkeszthető tört a PowerPointban. Felső sor: teljes keret, alsó és bal oldal, emelkedő átló. Alsó sor: süllyedő átló, vízszintes áthúzás, függőleges áthúzás teljes kerettel.](border-box-fractions.png)

Ezen tört esetén a vízszintes áthúzás átfedi a törtvonalat. A függőleges áthúzás a számlálót és a nevezőt egyaránt átszeli, miközben a környező keret látható marad. Ezek a vonalak a teljes kifejezést díszítik. Az egyszerű szöveges áthúzás csak a szövegkarakterekre vonatkozik. Az előadás újranyitása után a számláló és a nevező továbbra is szerkeszthető marad.

## **Láthatóság és elrendezés vezérlése fantom‑elemekkel**

Tegye a kifejezést egy [MathPhantom](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathphantom/) objektumba, hogy önállóan szabályozza annak láthatóságát és az egyenlethez járuló helyet. Tulajdonságai a következőt befolyásolják:

| Property | Effect |
| --- | --- |
| [show](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathphantom/show/) | **False** értékre állítva elrejti a kifejezést. Mérete továbbra is része az elrendezésnek, hacsak a lenti tulajdonságok nem **True**‑k. |
| [zero_width](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathphantom/zero_width/) | A kifejezés vízszintes szélességét nullának tekinti, lehetővé téve, hogy a szomszédos elemek közelebb kerüljenek. |
| [zero_asc](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathphantom/zero_asc/) | A kifejezés felépülését (a baseline fölötti magasságot) nullának tekinti, csökkentve a fölötti helyet. |
| [zero_desc](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathphantom/zero_desc/) | A kifejezés leereszkedését (a baseline alatti mélységet) nullának tekinti, így a törtvonal vagy más tartalom közelebb kerül a szomszédos elemekhez. |

A baseline az a referencia vonal, amelyen a hagyományos matematikai betűk állnak. A tartalom elrejtése nem távolítja el a méreteket, a méret nullára állítása nem törli a kifejezést. Az alapkifejezés továbbra is elérhető a [base](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathphantom/base/) segítségével. Állítsa a [show](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathphantom/show/)‑t **True**‑ra a visszamegjelenítéshez; a méretbeállítások változatlanok maradnak.

Az alábbi példa öt egymás mellett elhelyezett változatot hoz létre: egy látható tört, egy rejtett tört, amely helyet fenntart, valamint három rejtett tört, ahol egy dimenziót nullának tekintenek. Mindegyik változat ugyanazt a környező kifejezést és Cambria Math 24 pontot használja. Az összes egyenlet alakja ugyanabban a felső pozícióban van, melyet a szürke segédvonal jelöl. A fantom a külső tört számlálójába helyezve könnyebben láthatóvá teszi a függőleges elrendezés változását.

```py
import aspose.slides as slides
import aspose.slides.mathtext as math


def create_text(value):
    text = math.MathematicalText(value)
    text.format.font_height = 24
    text.format.latin_font = slides.FontData("Cambria Math")
    return text


with slides.Presentation() as presentation:
    presentation.slide_size.set_size(1000, 180, slides.SlideSizeScaleType.DO_NOT_SCALE)
    slide = presentation.slides[0]
    labels = ["Visible", "Hidden: reserves space", "Hidden: ZeroWidth", "Hidden: ZeroAsc", "Hidden: ZeroDesc"]

    guide = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 10, 60, 980, 0)
    guide.line_format.fill_format.fill_type = slides.FillType.SOLID
    guide.line_format.fill_format.solid_fill_color.color = slides.Color.light_gray

    for i, label_text in enumerate(labels):
        left = 10 + i * 200
        label = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, left, 10, 190, 30)
        label.fill_format.fill_type = slides.FillType.NO_FILL
        label.line_format.fill_format.fill_type = slides.FillType.NO_FILL
        label.text_frame.text = label_text
        label_format = label.text_frame.paragraphs[0].portions[0].portion_format
        label_format.font_height = 14
        label_format.fill_format.fill_type = slides.FillType.SOLID
        label_format.fill_format.solid_fill_color.color = slides.Color.black

        fraction_numerator = create_text("a+b")
        fraction_denominator = create_text("c+d")
        fraction = math.MathFraction(fraction_numerator, fraction_denominator)
        phantom = math.MathPhantom(fraction)
        phantom.show = i == 0
        phantom.zero_width = i == 2
        phantom.zero_asc = i == 3
        phantom.zero_desc = i == 4

        left_text = create_text("x+")
        right_text = create_text("+y")
        numerator = math.MathBlock(left_text).join(phantom).join(right_text)
        denominator = create_text("z")
        equation = math.MathFraction(numerator, denominator)

        shape = slide.shapes.add_math_shape(left, 60, 190, 100)
        shape.text_frame.text_frame_format.anchoring_type = slides.TextAnchorType.TOP
        math_paragraph = shape.text_frame.paragraphs[0].portions[0].math_paragraph
        math_paragraph.add(math.MathBlock(equation))

    presentation.save("math-phantom.pptx", slides.export.SaveFormat.PPTX)
```

![Öt egyenlet a PowerPointban: egy látható tört, egy helyet fenntartó rejtett tört, valamint rejtett törtok ZeroWidth, ZeroAsc vagy ZeroDesc beállítással](math-phantom.png)

## **Tagok csoportosítása**

Használja a [group](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/group/) metódust, hogy egy csoportosító karaktert helyezzen a kifejezés fölé vagy alá. Adjon hozzá egy határt a csoportosított tagok címkézéséhez.

![A kifejezés x + y csoportosítva, alul címkével: bármilyen szöveg](powerpoint-math-equations_15.png)

```py
import aspose.slides as slides
import aspose.slides.mathtext as math

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    math_shape = slide.shapes.add_math_shape(20, 20, 700, 120)
    math_paragraph = math_shape.text_frame.paragraphs[0].portions[0].math_paragraph

    grouped = (
        math.MathematicalText("x + y")
        .group(chr(0x23DF), math.MathTopBotPositions.BOTTOM, math.MathTopBotPositions.TOP)
        .set_lower_limit("any text")
    )

    math_paragraph.add(math.MathBlock(grouped))

    presentation.save("grouped-terms.pptx", slides.export.SaveFormat.PPTX)
```

## **Matematikai elemek formázása**

Csak akkor használja a formázó segédfüggvényeket, ha azok tisztábbá teszik a képletet. Például a [overbar](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/overbar/) egy sávot helyez a matematikai elem fölé.

![ABC matematikai kifejezés overbar‑ral](powerpoint-math-equations_14.png)

```py
import aspose.slides as slides
import aspose.slides.mathtext as math

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    math_shape = slide.shapes.add_math_shape(20, 20, 700, 100)
    math_paragraph = math_shape.text_frame.paragraphs[0].portions[0].math_paragraph

    overbar = math.MathematicalText("ABC").overbar()

    math_paragraph.add(math.MathBlock(overbar))

    presentation.save("overbar.pptx", slides.export.SaveFormat.PPTX)
```

### **Szimbólum betűtípus használata egyenletben**

Ha egy Wingdings nyilat szeretne elhelyezni két operandus között, hozzon létre egy külön [MathematicalText](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathematicaltext/) elemet a nyíl számára. Állítsa be a [symbol_font](https://reference.aspose.com/slides/python-net/aspose.slides/baseportionformat/symbol_font/) tulajdonságot a [MathematicalText.format](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathematicaltext/format/)-on keresztül. Így csak a nyíl kapja a Wingdings betűtípust, a két operandus formázása változatlan marad.

Válassza ki a karakterkódot és a szimbólum betűtípust együtt. A Wingdings a `U+F0E0` kódot jobb nyílként jeleníti meg. Más betűtípusok más glyph‑et vagy egyáltalán nem jeleníthetnek meg ezen a kódponton.

```py
import aspose.slides as slides
import aspose.slides.mathtext as math

with slides.Presentation() as presentation:
    slide = presentation.slides[0]
    
    math_shape = slide.shapes.add_math_shape(20, 20, 240, 90)
    math_portion = math_shape.text_frame.paragraphs[0].portions[0]

    left = math.MathematicalText("A")
    arrow = math.MathematicalText("\uF0E0")
    right = math.MathematicalText("B")
    arrow.format.symbol_font = slides.FontData("Wingdings")

    block = math.MathBlock()
    block.add(left)
    block.add(arrow)
    block.add(right)
    math_portion.math_paragraph.add(block)

    presentation.save("symbol-font-arrow.pptx", slides.export.SaveFormat.PPTX)
```

A PowerPoint az alábbi módon jeleníti meg a mentett egyenletet. Mindhárom elem szerkeszthető marad.

![Szerkeszthető egyenlet Wingdings jobb nyíllal A és B között](symbol-font-arrow.png)

A [LoadOptions.default_symbol_font](https://reference.aspose.com/slides/python-net/aspose.slides/loadoptions/default_symbol_font/) a betöltéskor alapértelmezett szimbólum betűtípust állítja be. Egy egyedi elemhez rendelt szimbólum betűtípus nem kerül beágyazásra a prezentációba; a Wingdingsnak jelen kell lennie a megjelenítő környezetben.

### **Meglévő egyenlet szövegének formázása**

A teljes egyenlet szövegének formázásához járja be az egyes matematikai blokkok elemfáját. A [MathElementBase.get_children](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/get_children/) csak a közvetlen gyermekeket adja vissza, ezért rekurzív hívással érje el a törtek, indexek, gyökök és egyéb beágyazott struktúrák szövegét. Ellenőrizze a jelenlegi elemet és annak gyermekeit, hogy a kiinduló elem, ha [MathematicalText](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathematicaltext/) típusú, is bele legyen számítva.

Ez a példa feltételezi, hogy az `input.pptx` egy olyan egyenletet tartalmaz, mint `z = xᵢ / ∛y`, ahol a tört számlálója alsó indexet, a nevezője pedig egy gyököt tartalmaz. A csak a blokk felső‑szintű elemeinek feldolgozása kihagyja a törtben lévő szöveget. A példa megtalálja a matematikai részeket a dia szövegdobozokban, a blokkokat a [MathPortion.math_paragraph](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathportion/math_paragraph/)-on keresztül éri el, és a [font_height](https://reference.aspose.com/slides/python-net/aspose.slides/baseportionformat/font_height/) értékét 28 pontra állítja minden szövegelem [format](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathematicaltext/format/)-jában.

```py
import aspose.slides as slides
import aspose.slides.mathtext as math


def format_math_text(element):
    if isinstance(element, math.MathematicalText):
        element.format.font_height = 28

    for child in element.get_children():
        format_math_text(child)


with slides.Presentation("input.pptx") as presentation:
    for slide in presentation.slides:
        for shape in slide.shapes:
            if not isinstance(shape, slides.AutoShape) or shape.text_frame is None:
                continue

            for paragraph in shape.text_frame.paragraphs:
                for portion in paragraph.portions:
                    if isinstance(portion, math.MathPortion):
                        for block in portion.math_paragraph:
                            format_math_text(block)

    presentation.save("formatted-equations.pptx", slides.export.SaveFormat.PPTX)
```

A mentett prezentáció minden szintjén frissített szövegformázást tartalmaz, miközben megőrzi a szövegtartalmat és a matematikai struktúrát.

## **Gyorsreferencia**

| Feladat | Fő API |
| --- | --- |
| Matematikai szöveg létrehozása | [MathematicalText](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathematicaltext/) |
| Elemek kombinálása | [MathElementBase.join](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/join/) |
| Törtek létrehozása | [MathElementBase.divide](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/divide/) |
| Felső vagy alsó index hozzáadása | [set_superscript](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/set_superscript/), [set_subscript](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/set_subscript/) |
| Függvények hozzáadása | [function](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/function/), [as_argument_of_function](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/as_argument_of_function/) |
| Gyökök hozzáadása | [radical](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/radical/) |
| Határok hozzáadása | [set_lower_limit](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/set_lower_limit/), [set_upper_limit](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/set_upper_limit/) |
| Baloldali indexek hozzáadása | [set_sub_superscript_on_the_left](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/set_sub_superscript_on_the_left/) |
| Összegeket és integrálokat hozzáadása | [nary](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/nary/), [integral](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/integral/) |
| Mátrixok hozzáadása | [MathMatrix](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathmatrix/) |
| Egyenlet‑tömbök hozzáadása | [to_math_array](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/to_math_array/) |
| Határolójelek hozzáadása | [enclose](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/enclose/) |
| Áthúzások és keretek hozzáadása | [overbar](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/overbar/), [to_border_box](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/to_border_box/) |
| Tagok csoportosítása | [group](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathelementbase/group/) |

## **GYIK**

**Szerkeszthetek meglévő PowerPoint‑képletet?**

Igen. Nyissa meg a prezentációt, keresse meg azt az alakzatot, amely [MathPortion](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathportion/)‑t tartalmaz, szerezze meg a [math_paragraph](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathportion/math_paragraph/)-t, és frissítse a benne lévő matematikai blokkokat.

**A képletek szerkeszthető PowerPoint‑matematikaként mentődnek?**

Igen. PPTX‑ként mentéskor az Aspose.Slides a képletet szerkeszthető Office‑math tartalomként írja ki.

**Exportálhatom a képleteket LaTeX‑be?**

Igen. Szerezze meg a képlet [MathParagraph](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathparagraph/)-ját a [MathPortion](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathportion/)-ról, és hívja a [MathParagraph.to_latex](https://reference.aspose.com/slides/python-net/aspose.slides.mathtext/mathparagraph/to_latex/) metódust a közvetlen exportáláshoz. Teljes példa a [Export Math Equations from Presentations in Python via .NET](/slides/hu/python-net/exporting-math-equations/#export-math-equations-to-latex) oldalon található.