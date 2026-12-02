---
title: 在 Python 中向簡報新增線條形狀
linktitle: 線條
type: docs
weight: 50
url: /zh-hant/python-net/line/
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
description: "在 Python 中使用 Aspose.Slides for Python via .NET 為 PowerPoint 投影片新增水平線條與箭頭。自訂線條寬度、虛線樣式、顏色與箭頭。"
---
## **概述**

Aspose.Slides for Python via .NET 讓您在 PowerPoint 投影片上繪製線條，並以 Python 進行格式設定。以下範例使用相同的水平線，示範如何設定其位置與長度，以及其筆劃與箭頭如何改變外觀。

## **建立純線**

使用 [add_auto_shape](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_auto_shape/) 搭配 [ShapeType.LINE](https://reference.aspose.com/slides/python-net/aspose.slides/shapetype/) 在第一張投影片上繪製線條。該線條從左邊緣起算 50 點，從上緣起算 150 點。寬度為 300 點且高度為 0，使其水平向右延伸。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", slides.export.SaveFormat.PPTX)
```

## **建立帶箭頭的線條**

使用 [line_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/line_format/) 來設定線條樣式，並分別設定其端點。在此範例中，左端以短橢圓作標記，右端以長三角形箭頭指向右方。暗紅色筆劃寬度為 10 點，兩條細條之間有一條粗條，且採用重複的虛線點線樣式。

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

## **比較箭頭寬度**

[width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/width/) 設定線條的粗細（單位：點）。在每個端點，箭頭樣式決定形狀，長度設定沿線的大小，寬度則設定橫跨線條的大小。

[begin_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/begin_arrowhead_width/) 與 [end_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/end_arrowhead_width/) 均從 [LineArrowheadWidth](https://reference.aspose.com/slides/python-net/aspose.slides/linearrowheadwidth/) 取得預先定義的相對大小，選項為 `NARROW`、`MEDIUM` 或 `WIDE`。在每個端點選擇要設定的可見箭頭樣式。若設定為 `NONE`，寬度設定在該端不會產生可見效果。

此範例繪製四條 6 點的線條，使用中等長度的三角形箭頭。僅變更箭頭寬度。最後一條線將窄的起始箭頭與寬的結束箭頭結合。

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

從上到下，PowerPoint 依序顯示兩個窄箭頭、兩個中等箭頭、兩個寬箭頭，以及一個左側窄箭頭搭配右側寬箭頭。

![四條等厚度的水平線，起點與終點箭頭寬度不同](arrowhead-widths.png)

## **常見問題**

**如何在形狀移動時使線條保持連接？**

使用 [Connector](https://reference.aspose.com/slides/python-net/aspose.slides/connector/) 並 [attach its endpoints to the shapes](/slides/zh-hant/python-net/connector/)。當形狀移動時，普通線條會保持原位。

**如何讀取 PowerPoint 在線條繼承主題設定時所顯示的線條格式？**

閱讀 [有效屬性](/slides/zh-hant/python-net/shape-effective-properties/)。[ILineFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilineformateffectivedata/) 為您提供解析後的筆劃設定，而 [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilinefillformateffectivedata/) 為您提供解析後的填充設定。

**我可以防止使用者移動或調整線條大小嗎？**

可以。使用 [auto_shape_lock](https://reference.aspose.com/slides/python-net/aspose.slides/autoshape/auto_shape_lock/) 來 [鎖定移動、調整大小或兩者皆鎖定](/slides/zh-hant/python-net/applying-protection-to-presentation/).