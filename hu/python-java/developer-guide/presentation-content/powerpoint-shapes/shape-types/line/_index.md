---
title: Vonalak hozzáadása prezentációkhoz Pythonon keresztül Java-val
linktitle: Vonal
type: docs
weight: 50
url: /hu/python-java/line/
keywords:
- vonal
- vonal létrehozása
- vonal hozzáadása
- egyszerű vonal
- vonal konfigurálása
- vonal testreszabása
- szaggatott stílus
- nyílfej
- PowerPoint
- prezentáció
- Python
- Aspose.Slides
description: "Vízszintes vonalakat és nyilakat adjon hozzá a PowerPoint diákhoz Pythonban az Aspose.Slides for Python via Java segítségével. Testreszabhatja a vonal vastagságát, a szaggatott mintákat, a színeket és a nyílfejeket."
---
## **Áttekintés**

Az Aspose.Slides for Python via Java lehetővé teszi, hogy vonalakat rajzoljunk a PowerPoint diákra, és formázzuk őket Pythonban. Az alábbi példák ugyanazt a vízszintes vonalat használják, hogy bemutassák, hogyan állítható be a pozíciója és hossza, valamint hogyan változtatja meg a vonal és a nyílfejek megjelenését.

## **Egyszerű vonal létrehozása**

Használja a [addAutoShape](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAutoShape) a [ShapeType.Line](https://reference.aspose.com/slides/python-java/aspose.slides/shapetype/#Line) segítségével, hogy vonalat rajzoljon az első diára. A vonal 50 ponttal balra a bal szegélytől és 150 ponttal felülről indul. Egy 300 pontos szélesség és nulla magasság teszi lehetővé, hogy vízszintesen jobbra nyúljon.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **Nyíl alakú vonal létrehozása**

Használja a [getLineFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getLineFormat) a vonal stílusához, és állítsa be a végpontjait külön‑külön. Ebben a példában egy rövid ovális jelöli a bal végét, és egy hosszú háromszög alakú nyílfej mutat jobbra. A bordó színű vonal 10 pont széles, egy vastag csíkot tartalmaz két vékony csík között, és ismétlődő vonal‑pont mintát.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, LineArrowheadLength, LineArrowheadStyle, LineDashStyle, LineStyle, Presentation, PresetColor, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    arrow = slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0)
    line_format = arrow.getLineFormat()

    line_format.setStyle(LineStyle.ThickBetweenThin)
    line_format.setWidth(10)
    line_format.setDashStyle(LineDashStyle.DashDot)
    line_format.getFillFormat().setFillType(FillType.Solid)
    line_format.getFillFormat().getSolidFillColor().setPresetColor(PresetColor.Maroon)

    line_format.setBeginArrowheadStyle(LineArrowheadStyle.Oval)
    line_format.setBeginArrowheadLength(LineArrowheadLength.Short)
    line_format.setEndArrowheadStyle(LineArrowheadStyle.Triangle)
    line_format.setEndArrowheadLength(LineArrowheadLength.Long)

    presentation.save("ArrowLine.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **Nyílfej szélességek összehasonlítása**

A [setWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setWidth) beállítja a vonal vastagságát pontban. Minden végén a nyílfej stílusa határozza meg a formát, a hossz határozza meg a vonalon való méretét, a szélesség pedig a keresztirányú méretét. A [setBeginArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setBeginArrowheadWidth) és a [setEndArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setEndArrowheadWidth) egy előre meghatározott relatív méretet vesznek a [LineArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` vagy `Wide`. Válasszon látható nyílfej stílust minden végén, amelyet formázni szeretne. A `None` esetén a szélesség beállítás nem okoz látható hatást azon a végén.

Ez a példa négy 6 pontos vonalat rajzol közepes hosszúságú háromszög alakú nyílfejekkel. Csak a nyílfej szélessége változik. Az utolsó vonal egy keskeny kezdő nyílfejet kombinál egy széles befejező nyílfejjel.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import LineArrowheadLength, LineArrowheadStyle, LineArrowheadWidth, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    narrow = LineArrowheadWidth.Narrow
    medium = LineArrowheadWidth.Medium
    wide = LineArrowheadWidth.Wide
    widths = [(narrow, narrow), (medium, medium), (wide, wide), (narrow, wide)]

    y = 60
    for begin_width, end_width in widths:
        line = slide.getShapes().addAutoShape(ShapeType.Line, 50, y, 300, 0)
        line_format = line.getLineFormat()
        line_format.setWidth(6)
        line_format.setBeginArrowheadStyle(LineArrowheadStyle.Triangle)
        line_format.setEndArrowheadStyle(LineArrowheadStyle.Triangle)
        line_format.setBeginArrowheadLength(LineArrowheadLength.Medium)
        line_format.setEndArrowheadLength(LineArrowheadLength.Medium)
        line_format.setBeginArrowheadWidth(begin_width)
        line_format.setEndArrowheadWidth(end_width)
        y += 50

    presentation.save("ArrowheadWidths.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Felülről lefelé a PowerPoint két keskeny nyílfejet, két közepes nyílfejet, két széles nyílfejet, valamint egy keskeny bal nyílfejet, amely egy széles jobb nyílfejhez van párosítva jelenít meg.

![Négy egyenlő vastagságú vízszintes vonal eltérő kezdő és befejező nyílfej szélességekkel](arrowhead-widths.png)

## **GYIK**

**Hogyan lehet úgy, hogy a vonal a formákhoz legyen rögzítve, amikor azok mozognak?**

Használjon egy [Connector](https://reference.aspose.com/slides/python-java/aspose.slides/connector/) és [csatolja a végpontjait a formákhoz](/slides/hu/python-java/connector/). Egy egyszerű vonal a formák mozgatásakor is a helyén marad.

**Hogyan olvashatom el a vonal formázását, amelyet a PowerPoint jelenít meg, amikor a vonal örökli a téma beállításait?**

Olvassa el a [hatékony tulajdonságok](/slides/hu/python-java/shape-effective-properties/). A [LineFormat.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#getEffective) visszaadja a feloldott vonalbeállításokat, beleértve a tényleges kitöltési beállításokat.

**Megakadályozhatom, hogy a felhasználók áthelyezzék vagy átméretezzék a vonalat?**

Igen. Használja a [getAutoShapeLock](https://reference.aspose.com/slides/python-java/aspose.slides/autoshape/#getAutoShapeLock) a [a mozgás, átméretezés vagy mindkettő zárolása](/slides/hu/python-java/applying-protection-to-presentation/).