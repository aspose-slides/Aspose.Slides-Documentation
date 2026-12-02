---
title: 在 Android 上向簡報新增線條形狀
linktitle: 線條
type: docs
weight: 50
url: /zh-hant/androidjava/line/
aliases:
  - /zh-hant/androidjava/Line/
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
- Android
- Java
- Aspose.Slides
description: "在 Android 上使用 Aspose.Slides for Android via Java 向 PowerPoint 投影片新增水平線條和箭頭。自訂線條寬度、虛線樣式、顏色及箭頭。"
---
## **概述**

Aspose.Slides for Android via Java 允許您在 PowerPoint 投影片上繪製線條並以 Java 進行格式設定。以下範例使用相同的水平線來說明如何設定其位置與長度，以及其筆劃和箭頭頭端如何改變外觀。

## **建立純線**

使用 [addAutoShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) 與 [ShapeType.Line](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shapetype/#Line) 在第一張投影片上繪製線條。線條從左邊緣起 50 點、從頂部起 150 點。寬度 300 點且高度為零，使其水平向右延伸。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0);

    presentation.save("PlainLine.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **建立帶箭頭形狀的線條**

使用 [getLineFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shape/#getLineFormat--) 來設定線條樣式並獨立設定其端點。在此範例中，左端以短橢圓標示，右端則以長三角形箭頭指向右側。暗紅色筆劃寬度為 10 點，兩條細條之間有一條粗條，且使用重複的虛線點線樣式。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape arrow = slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0);
    ILineFormat lineFormat = arrow.getLineFormat();

    lineFormat.setStyle(LineStyle.ThickBetweenThin);
    lineFormat.setWidth(10);
    lineFormat.setDashStyle(LineDashStyle.DashDot);
    lineFormat.getFillFormat().setFillType(FillType.Solid);
    lineFormat.getFillFormat().getSolidFillColor().setPresetColor(PresetColor.Maroon);

    lineFormat.setBeginArrowheadStyle(LineArrowheadStyle.Oval);
    lineFormat.setBeginArrowheadLength(LineArrowheadLength.Short);
    lineFormat.setEndArrowheadStyle(LineArrowheadStyle.Triangle);
    lineFormat.setEndArrowheadLength(LineArrowheadLength.Long);

    presentation.save("ArrowLine.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **比較箭頭寬度**

[setWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setWidth-double-) 設定線條的粗細（單位為點）。在每個端點，箭頭樣式決定形狀，長度決定沿線的大小，寬度決定垂直於線的大小。[setBeginArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) 與 [setEndArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) 各自從 [LineArrowheadWidth](https://reference.aspose.com/slides/androidjava/com.aspose.slides/linearrowheadwidth/) 取得預先定義的相對大小：`Narrow`（窄）、`Medium`（中）或 `Wide`（寬）。選取您想格式化的每個端點的可見箭頭樣式。若使用 `None`，寬度設定在該端無任何可見效果。

此範例繪製四條寬度為 6 點、具中等長度三角形箭頭的線條。僅更改箭頭寬度。最後一條線結合了窄的起始箭頭與寬的結束箭頭。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    byte narrow = LineArrowheadWidth.Narrow;
    byte medium = LineArrowheadWidth.Medium;
    byte wide = LineArrowheadWidth.Wide;
    byte[][] widths = { { narrow, narrow }, { medium, medium }, { wide, wide }, { narrow, wide } };

    int y = 60;
    for (byte[] pair : widths) {
        IAutoShape line = slide.getShapes().addAutoShape(ShapeType.Line, 50, y, 300, 0);
        ILineFormat format = line.getLineFormat();
        format.setWidth(6);
        format.setBeginArrowheadStyle(LineArrowheadStyle.Triangle);
        format.setEndArrowheadStyle(LineArrowheadStyle.Triangle);
        format.setBeginArrowheadLength(LineArrowheadLength.Medium);
        format.setEndArrowheadLength(LineArrowheadLength.Medium);
        format.setBeginArrowheadWidth(pair[0]);
        format.setEndArrowheadWidth(pair[1]);
        y += 50;
    }

    presentation.save("ArrowheadWidths.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

從上到下，PowerPoint 會顯示兩個窄箭頭、兩個中等箭頭、兩個寬箭頭，以及一個左側窄箭頭與右側寬箭頭的組合。

![四條等粗細的水平線，起始與結束箭頭寬度不同](arrowhead-widths.png)

## **常見問題**

**如何在形狀移動時使線條保持附著？**

使用 [Connector](https://reference.aspose.com/slides/androidjava/com.aspose.slides/connector/) 並 [將其端點附加到形狀](/slides/zh-hant/androidjava/connector/)。純線在形狀移動時會保持位置不變。

**如何讀取當線條繼承主題設定時 PowerPoint 所顯示的線條格式？**

閱讀 [effective properties](/slides/zh-hant/androidjava/shape-effective-properties/)。[ILineFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilineformateffectivedata/) 提供已解析的筆劃設定，而 [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilinefillformateffectivedata/) 提供已解析的填充設定。

**我可以防止使用者移動或調整線條大小嗎？**

可以。使用 [getAutoShapeLock](https://reference.aspose.com/slides/androidjava/com.aspose.slides/autoshape/#getAutoShapeLock--) 來 [鎖定移動、調整大小或兩者](/slides/zh-hant/androidjava/applying-protection-to-presentation/).