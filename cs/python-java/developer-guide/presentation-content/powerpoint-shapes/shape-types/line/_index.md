---
title: Přidání tvarů čar do prezentací v Pythonu přes Java
linktitle: Čára
type: docs
weight: 50
url: /cs/python-java/line/
keywords:
- čára
- vytvořit čáru
- přidat čáru
- jednoduchá čára
- nastavit čáru
- upravit čáru
- styl čerchovaní
- šipka
- PowerPoint
- prezentace
- Python
- Aspose.Slides
description: "Přidejte vodorovné čáry a šipky do snímků PowerPointu v Pythonu pomocí Aspose.Slides pro Python přes Java. Přizpůsobte šířku čáry, vzory čerchování, barvy a šipky."
---
## **Přehled**

Aspose.Slides for Python via Java vám umožňuje kreslit čáry na snímcích PowerPointu a formátovat je v Pythonu. Níže uvedené příklady používají stejnou vodorovnou čáru k demonstraci nastavení její polohy a délky a toho, jak se její styl a šipky mění její vzhled.

## **Vytvoření jednoduché čáry**

Pomocí [addAutoShape](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAutoShape) s [ShapeType.Line](https://reference.aspose.com/slides/python-java/aspose.slides/shapetype/#Line) nakreslete čáru na první snímek. Čára začíná 50 bodů od levého okraje a 150 bodů od horního. Šířka 300 bodů a výška nula ji rozšíří vodorovně doprava.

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

## **Vytvoření čáry se šipkou**

Pomocí [getLineFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getLineFormat) upravte styl čáry a nastavení jejích koncových bodů nezávisle. V tomto příkladu krátké oválové označení značí levý konec a dlouhá trojúhelníková šipka směřuje doprava. Šedá (maroon) čára má šířku 10 bodů, s tlustým pruhom mezi dvěma tenkými pruhy a opakujícím se vzorem čerchovaná-tečková čára.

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

## **Porovnání šířek šípek**

[setWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setWidth) nastavuje tloušťku čáry v bodech. Na každém konci určuje styl šípky její tvar, délka nastavuje velikost podél čáry a šířka velikost napříč čárou. [setBeginArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setBeginArrowheadWidth) a [setEndArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setEndArrowheadWidth) přijímají předdefinovanou relativní velikost z [LineArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` nebo `Wide`. Vyberte viditelný styl šípky na každém konci, který chcete formátovat. S `None` nastavení šířky nemá na daném konci žádný viditelný efekt.

Tento příklad nakreslí čtyři čáry o tloušťce 6 bodů s trojúhelníkovými šípky střední délky. Pouze šířky šípek se mění. Poslední čára kombinuje úzkou počáteční šipku s širokou koncovou šipkou.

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

Z vrchu dolů PowerPoint zobrazuje dvě úzké šipky, dvě střední šipky, dvě široké šipky a úzkou levou šipku spojenou se širokou pravou šipkou.

![Čtyři vodorovné čáry stejné tloušťky s odlišnými šířkami počátečních a koncových šípek](arrowhead-widths.png)

## **Často kladené otázky**

**Jak mohu zajistit, že se čára při pohybu tvarů přichytí k těmto tvarům?**

Použijte [Connector](https://reference.aspose.com/slides/python-java/aspose.slides/connector/) a [attach its endpoints to the shapes](/slides/cs/python-java/connector/). Jednoduchá čára zůstane na místě, když se tvary pohybují.

**Jak mohu přečíst formátování čáry, které PowerPoint zobrazuje, když čára dědí nastavení motivu?**

Přečtěte [effective properties](/slides/cs/python-java/shape-effective-properties/). [LineFormat.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#getEffective) vrací vyřešené nastavení čáry, včetně efektivních nastavení výplně.

**Mohu zabránit uživatelům v přesouvání nebo změně velikosti čáry?**

Ano. Použijte [getAutoShapeLock](https://reference.aspose.com/slides/python-java/aspose.slides/autoshape/#getAutoShapeLock) k [lock movement, resizing, or both](/slides/cs/python-java/applying-protection-to-presentation/).