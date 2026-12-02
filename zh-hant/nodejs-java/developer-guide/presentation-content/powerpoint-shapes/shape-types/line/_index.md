---
title: 在 JavaScript 中為簡報新增線條形狀
linktitle: 線條
type: docs
weight: 50
url: /zh-hant/nodejs-java/line/
keywords:
- 線條
- 建立線條
- 新增線條
- 普通線條
- 配置線條
- 自訂線條
- 虛線樣式
- 箭頭
- PowerPoint
- 簡報
- Node.js
- JavaScript
- Aspose.Slides
description: "使用 Aspose.Slides for Node.js via Java，在 JavaScript 中為 PowerPoint 投影片新增水平線條與箭頭。自訂線條寬度、虛線樣式、顏色與箭頭。"
---
## **概觀**

Aspose.Slides for Node.js via Java 允許您在 PowerPoint 投影片上繪製線條並以 JavaScript 進行格式設定。以下範例使用相同的水平線來說明如何設定其位置與長度，以及其筆劃與箭頭如何改變外觀。

## **建立普通線條**

使用 [addAutoShape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addAutoShape) 搭配 [ShapeType.Line](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapetype/#Line) 在第一張投影片上繪製線條。該線條從左邊緣起算 50 點，從頂部起算 150 點。寬度為 300 點且高度為零，使其水平向右延伸。

```javascript
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, 150, 300, 0);

    presentation.save("PlainLine.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **建立箭頭形狀的線條**

使用 [getLineFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getLineFormat) 來設定線條樣式，並獨立設定其兩端點。在此範例中，左端以短橢圓標示，右端則以長三角形箭頭指向右側。栗色筆劃寬度為 10 點，兩條細條之間有一條粗條，且使用重複的虛線‑點線樣式。

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const arrow = slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, 150, 300, 0);
    const lineFormat = arrow.getLineFormat();

    lineFormat.setStyle(java.newByte(slides.LineStyle.ThickBetweenThin));
    lineFormat.setWidth(10);
    lineFormat.setDashStyle(java.newByte(slides.LineDashStyle.DashDot));
    lineFormat.getFillFormat().setFillType(java.newByte(slides.FillType.Solid));
    lineFormat.getFillFormat().getSolidFillColor().setPresetColor(java.newByte(slides.PresetColor.Maroon));

    lineFormat.setBeginArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Oval));
    lineFormat.setBeginArrowheadLength(java.newByte(slides.LineArrowheadLength.Short));
    lineFormat.setEndArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
    lineFormat.setEndArrowheadLength(java.newByte(slides.LineArrowheadLength.Long));

    presentation.save("ArrowLine.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **比較箭頭寬度**

[setWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setWidth) 設定線條的點數粗細。於每一端，箭頭樣式決定形狀，長度設定沿線的大小，寬度設定垂直於線的大小。[setBeginArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setBeginArrowheadWidth) 與 [setEndArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setEndArrowheadWidth) 皆從 [LineArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/linearrowheadwidth/) 取得預先定義的相對尺寸：`Narrow`、`Medium` 或 `Wide`。在每個端點選取要格式化的可見箭頭樣式。若使用 `None`，寬度設定在該端不產生可見效果。

此範例繪製四條 6 點的線條，搭配中等長度的三角形箭頭。僅變更箭頭寬度。最後一條線結合了窄的起始箭頭與寬的結束箭頭。

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const narrow = slides.LineArrowheadWidth.Narrow;
    const medium = slides.LineArrowheadWidth.Medium;
    const wide = slides.LineArrowheadWidth.Wide;
    const widths = [[narrow, narrow], [medium, medium], [wide, wide], [narrow, wide]];

    let y = 60;
    for (const pair of widths) {
        const line = slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, y, 300, 0);
        const format = line.getLineFormat();
        format.setWidth(6);
        format.setBeginArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
        format.setEndArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
        format.setBeginArrowheadLength(java.newByte(slides.LineArrowheadLength.Medium));
        format.setEndArrowheadLength(java.newByte(slides.LineArrowheadLength.Medium));
        format.setBeginArrowheadWidth(java.newByte(pair[0]));
        format.setEndArrowheadWidth(java.newByte(pair[1]));
        y += 50;
    }

    presentation.save("ArrowheadWidths.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

從上到下，PowerPoint 依序顯示兩個窄箭頭、兩個中等箭頭、兩個寬箭頭，以及左側窄箭頭與右側寬箭頭的組合。

![四條等厚度的水平線，起始與結束箭頭寬度不同](arrowhead-widths.png)

## **常見問題**

**如何讓線條在形狀移動時保持附著？**

使用 [Connector](https://reference.aspose.com/slides/nodejs-java/aspose.slides/connector/) 並 [將其端點附加至形狀](/slides/zh-hant/nodejs-java/connector/)。純線條在形狀移動時仍保持原位。

**如何讀取 PowerPoint 在線條繼承主題設定時所顯示的線條格式？**

請參閱 [effective properties](/slides/zh-hant/nodejs-java/shape-effective-properties/)。[LineFormatEffectiveData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#getEffective) 會提供已解析的筆劃設定，而 `LineFillFormatEffectiveData` 則提供已解析的填充設定。

**我能防止使用者移動或調整線條大小嗎？**

可以。使用 [getAutoShapeLock](https://reference.aspose.com/slides/nodejs-java/aspose.slides/autoshape/#getAutoShapeLock) 來 [鎖定移動、調整大小或兩者同時](/slides/zh-hant/nodejs-java/applying-protection-to-presentation/)。