---
title: 在 Python via Java 中將線條形狀新增至簡報
linktitle: 線條
type: docs
weight: 50
url: /zh-hant/python-java/line/
keywords:
- 線條
- 建立線條
- 新增線條
- 純線條
- 設定線條
- 自訂線條
- 虛線樣式
- 箭頭
- PowerPoint
- 簡報
- Python
- Aspose.Slides
description: "在 Python via Java 使用 Aspose.Slides for Python，為 PowerPoint 投影片新增水平線條與箭頭。自訂線條寬度、虛線樣式、顏色與箭頭。"
---
## **概述**

Aspose.Slides for Python via Java 讓您在 PowerPoint 投影片上繪製線條，並以 Python 進行格式設定。以下範例使用相同的水平線，展示如何設定其位置與長度，以及其筆劃與箭頭如何改變外觀。

## **建立純線條**

使用 [addAutoShape](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAutoShape) 搭配 [ShapeType.Line](https://reference.aspose.com/slides/python-java/aspose.slides/shapetype/#Line) 在第一張投影片上繪製線條。該線條從左邊緣起算 50 點，從頂部起算 150 點。寬度為 300 點且高度為 0，使其水平向右延伸。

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

## **建立箭頭形狀的線條**

使用 [getLineFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getLineFormat) 來設定線條樣式，並獨立設定其端點。在此範例中，左端以短橢圓標示，右端以長三角形箭頭指向右方。暗紅色筆劃寬度為 10 點，兩條細條之間有一條粗條，且使用重複的點劃線（dash‑dot）圖案。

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

## **比較箭頭寬度**

[setWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setWidth) 設定線條的粗細（以點為單位）。在每個端點，箭頭樣式決定形狀，長度決定沿線的大小，寬度決定橫向的大小。[setBeginArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setBeginArrowheadWidth) 與 [setEndArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setEndArrowheadWidth) 均從 [LineArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/linearrowheadwidth/) 中取得預先定義的相對尺寸：`Narrow`、`Medium` 或 `Wide`。在每個端點選取要設定的可見箭頭樣式。若設定為 `None`，寬度設定在該端將不會產生可見效果。

此範例繪製四條 6 點的線條，均使用中等長度的三角形箭頭。僅改變箭頭寬度。最後一條線將窄的起始箭頭與寬的結束箭頭結合。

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

從上至下，PowerPoint 顯示兩個窄箭頭、兩個中等箭頭、兩個寬箭頭，以及左側窄箭頭與右側寬箭頭的組合。

![四條水平線，粗細相同，但起始與結束箭頭寬度不同](arrowhead-widths.png)

## **常見問題**

**如何讓線條在形狀移動時保持連接？**

使用 [Connector](https://reference.aspose.com/slides/python-java/aspose.slides/connector/) 並 [將其端點附加到形狀](/slides/zh-hant/python-java/connector/)。純線條在形狀移動時仍保持位置不變。

**如何讀取 PowerPoint 在線條繼承主題設定時顯示的線條格式？**

閱讀 [有效屬性](/slides/zh-hant/python-java/shape-effective-properties/)。[LineFormat.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#getEffective) 會回傳解析後的筆劃設定，包含有效的填色設定。

**我可以防止使用者移動或調整線條大小嗎？**

是的。使用 [getAutoShapeLock](https://reference.aspose.com/slides/python-java/aspose.slides/autoshape/#getAutoShapeLock) 來 [鎖定移動、調整大小或兩者](/slides/zh-hant/python-java/applying-protection-to-presentation/)。