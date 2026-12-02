---
title: Přidat tvary čar do prezentací v Pythonu
linktitle: Čára
type: docs
weight: 50
url: /cs/python-net/line/
keywords:
- čára
- vytvořit čáru
- přidat čáru
- jednoduchá čára
- nastavit čáru
- přizpůsobit čáru
- styl čárkování
- šipka
- PowerPoint
- prezentace
- Python
- Aspose.Slides
description: "Přidat vodorovné čáry a šipky do snímků PowerPoint v Pythonu pomocí Aspose.Slides pro Python přes .NET. Přizpůsobte šířku čáry, vzory čárek, barvy a šipky."
---
## **Přehled**

Aspose.Slides pro Python pomocí .NET vám umožňuje kreslit čáry v prezentacích PowerPoint a formátovat je v Pythonu. Níže uvedené příklady používají stejnou horizontální čáru k ukázce, jak se nastavuje její pozice a délka a jak její tah a šipky mění vzhled.

## **Vytvořit jednoduchou čáru**

Použijte [add_auto_shape](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_auto_shape/) s [ShapeType.LINE](https://reference.aspose.com/slides/python-net/aspose.slides/shapetype/) k nakreslení čáry na první snímek. Čára začíná 50 bodů od levého okraje a 150 bodů od horního okraje. Šířka 300 bodů a výška nula ji rozšiřují vodorovně doprava.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", slides.export.SaveFormat.PPTX)
```

## **Vytvořit čáru ve tvaru šipky**

Použijte [line_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/line_format/) k nastylování čáry a nezávislému nastavení jejích koncových bodů. V tomto příkladu krátké oválové označení označuje levý konec a dlouhá trojúhelníková šipka ukazuje doprava. Mahagonový tah je široký 10 bodů, s tlustým pruhem mezi dvěma tenkými pruhy a opakujícím se vzorem čerch‑tečka.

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

## **Porovnat šířky špiček šipek**

[width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/width/) nastavuje tloušťku čáry v bodech. Na každém konci určuje styl šipky tvar, délka nastavuje její velikost podél čáry a šířka její velikost napříč čárou. [begin_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/begin_arrowhead_width/) a [end_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/end_arrowhead_width/) přijímají předdefinovanou relativní velikost z [LineArrowheadWidth](https://reference.aspose.com/slides/python-net/aspose.slides/linearrowheadwidth/): `NARROW`, `MEDIUM` nebo `WIDE`. Vyberte viditelný styl šipky na každém konci, který chcete formátovat. S `NONE` nemá nastavení šířky na tomto konci žádný viditelný efekt.

Tento příklad vykresluje čtyři 6‑bodové čáry s trojúhelníkovými šipkami střední délky. Mění se pouze šířky šípů. Poslední čára kombinuje úzkou počáteční šipku s širokou koncovou šipkou.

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

Shora dolů PowerPoint zobrazuje dvě úzké šipky, dvě střední šipky, dvě široké šipky a úzkou levou šipku spárovanou se širokou pravou šipkou.

![Čtyři vodorovné čáry stejné tloušťky s různými šířkami počátečních a koncových šípek](arrowhead-widths.png)

## **Často kladené otázky**

**Jak mohu zajistit, aby čára zůstala připojena k objektům, když se pohybují?**

Použijte [Connector](https://reference.aspose.com/slides/python-net/aspose.slides/connector/) a [připojte jeho koncové body k objektům](/slides/cs/python-net/connector/). Jednoduchá čára zůstane na místě, když se objekty pohybují.

**Jak mohu přečíst formátování čáry, které PowerPoint zobrazuje, když čára dědí nastavení motivu?**

Přečtěte si [effective properties](/slides/cs/python-net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilineformateffectivedata/) poskytuje vyřešená nastavení tahu a [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilinefillformateffectivedata/) poskytuje vyřešená nastavení výplně.

**Mohu zabránit uživatelům v přesouvání nebo změně velikosti čáry?**

Ano. Použijte [auto_shape_lock](https://reference.aspose.com/slides/python-net/aspose.slides/autoshape/auto_shape_lock/) k [uzamčení přesunu, změny velikosti nebo obojího](/slides/cs/python-net/applying-protection-to-presentation/).