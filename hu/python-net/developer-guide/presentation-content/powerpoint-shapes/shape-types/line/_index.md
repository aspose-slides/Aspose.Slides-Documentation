---
title: Vonal alakzatok hozzáadása prezentációkhoz Pythonban
linktitle: Vonal
type: docs
weight: 50
url: /hu/python-net/line/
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
description: "Vízszintes vonalak és nyilak hozzáadása PowerPoint diákhoz Pythonban az Aspose.Slides for Python via .NET segítségével. Testreszabhatja a vonal vastagságát, szaggatott mintákat, színeket és nyílfejeket."
---
## **Áttekintés**

Aspose.Slides for Python via .NET lehetővé teszi vonalak rajzolását PowerPoint diákra és azok formázását Pythonban. Az alábbi példák ugyanazt a vízszintes vonalat használják annak pozíciójának és hosszának beállítására, valamint a vonal és a nyílfejek megjelenésének módosítására.

## **Egyszerű vonal létrehozása**

Használd az [add_auto_shape](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_auto_shape/) a [ShapeType.LINE](https://reference.aspose.com/slides/python-net/aspose.slides/shapetype/) segítségével, hogy vonalat rajzolj az első dián. A vonal 50 ponttal a bal szélről és 150 ponttal a tetejétől indul. A 300 pont szélesség és nulla magasság miatt vízszintesen nyúlik jobbra.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", slides.export.SaveFormat.PPTX)
```

## **Nyíl alakú vonal létrehozása**

Használd a [line_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/line_format/) a vonal stílusához és a végpontjainak önálló beállításához. Ebben a példában egy rövid ovális jelöli a bal végét, egy hosszú háromszög alakú nyílfej mutat jobbra. A bordó vonal 10 pont széles, egy vastag csíkot tartalmaz két vékony csík között, és ismétlődő szaggatott‑pontozott mintát használ.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    arrow = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)
    line_format = arrow.line_format

    line_format.style = slides.LineStyle.THICK_BETWEEN_THIN
    line_format.width = 10
    line_format.dash_style = slides.LineDashStyle.DASH_DOT
    line_format.fill_format.fill_type = slides.FillType.SOLID
    line_format.fill_format.solid_fill_color.color = "Maroon"

    line_format.begin_arrowhead_style = slides.LineArrowheadStyle.OVAL
    line_format.begin_arrowhead_length = slides.LineArrowheadLength.SHORT
    line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
    line_format.end_arrowhead_length = slides.LineArrowheadLength.LONG

    presentation.save("ArrowLine.pptx", slides.export.SaveFormat.PPTX)
```

## **Nyílfej szélességek összehasonlítása**

[width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/width/) beállítja a vonal vastagságát pontban. Minden végén a nyílfej stílusa határozza meg a formát, a hossz a vonalon való méretét, a szélesség pedig a vonalra merőleges méretét. A [begin_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/begin_arrowhead_width/) és a [end_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/end_arrowhead_width/) mindegyik egy előre meghatározott relatív méretet vesz a [LineArrowheadWidth](https://reference.aspose.com/slides/python-net/aspose.slides/linearrowheadwidth/)-ból: `NARROW`, `MEDIUM` vagy `WIDE`. Válassz egy látható nyílfej stílust minden végén, amelyet formázni szeretnél. A `NONE` esetén a szélesség beállítás nem rendelkezik látható hatással azon a végen.

Ez a példa négy, 6 pont vastag vonalat rajzol közepes hosszú háromszög alakú nyílfejekkel. Csak a nyílfej szélességek változnak. Az utolsó vonal egy keskeny kezdő nyílfejet és egy széles befejező nyílfejet kombinál.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    narrow = slides.LineArrowheadWidth.NARROW
    medium = slides.LineArrowheadWidth.MEDIUM
    wide = slides.LineArrowheadWidth.WIDE
    widths = [(narrow, narrow), (medium, medium), (wide, wide), (narrow, wide)]

    y = 60
    for start_width, end_width in widths:
        line = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, y, 300, 0)
        line_format = line.line_format
        line_format.width = 6
        line_format.begin_arrowhead_style = line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
        line_format.begin_arrowhead_length = line_format.end_arrowhead_length = slides.LineArrowheadLength.MEDIUM
        line_format.begin_arrowhead_width = start_width
        line_format.end_arrowhead_width = end_width
        y += 50

    presentation.save("ArrowheadWidths.pptx", slides.export.SaveFormat.PPTX)
```

Felülről lefelé a PowerPoint két keskeny nyílfejet, két közepes nyílfejet, két széles nyílfejet, valamint egy keskeny bal nyílfejet egy széles jobb nyílfejjel párosítva jeleníti meg.

![Négy egyenlő vastagságú vízszintes vonal különböző kezdő és befejező nyílfej szélességekkel](arrowhead-widths.png)

## **GYIK**

**Hogyan tudom, hogy egy vonal a formákkal maradjon csatlakoztatva, amikor azok mozognak?**

Használj egy [Connector](https://reference.aspose.com/slides/python-net/aspose.slides/connector/) és [csatold a végpontjait a formákhoz](/slides/hu/python-net/connector/). Egy egyszerű vonal a helyén marad, amikor a formák mozognak.

**Hogyan olvashatom ki a vonal formázását, amelyet a PowerPoint jelenít meg, amikor a vonal örökli a téma beállításait?**

Olvasd a [hatékony tulajdonságok](/slides/hu/python-net/shape-effective-properties/). Az [ILineFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilineformateffectivedata/) megadja a feloldott vonalbeállításokat, és az [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilinefillformateffectivedata/) megadja a feloldott kitöltési beállításokat.

**Megakadályozhatom, hogy a felhasználók mozgassák vagy átméretezzék a vonalat?**

Igen. Használd az [auto_shape_lock](https://reference.aspose.com/slides/python-net/aspose.slides/autoshape/auto_shape_lock/) a [zárja a mozgást, átméretezést, vagy mindkettőt](/slides/hu/python-net/applying-protection-to-presentation/) funkcióval.