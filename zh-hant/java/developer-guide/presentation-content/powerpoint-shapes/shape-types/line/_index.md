---
title: 在 Java 中向簡報新增線條形狀
linktitle: 線條
type: docs
weight: 50
url: /zh-hant/java/line/
aliases:
  - /zh-hant/java/Line/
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
- Java
- Aspose.Slides
description: "在 Java 使用 Aspose.Slides for Java 為 PowerPoint 投影片新增水平線條與箭頭。自訂線寬、虛線樣式、顏色與箭頭。"
---
## **概觀**

Aspose.Slides for Java 讓您在 PowerPoint 投影片上繪製線條並在 Java 中設定格式。以下範例使用相同的水平線來說明如何設定其位置與長度，以及其筆畫與箭頭如何改變外觀。

## **建立純線**

使用 [addAutoShape](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) 搭配 [ShapeType.Line](https://reference.aspose.com/slides/java/com.aspose.slides/shapetype/#Line) 在第一張投影片上繪製線條。該線條從左邊緣起算 50 點、從上緣起算 150 點。寬度為 300 點且高度為 0，因而水平向右延伸。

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

## **建立箭頭形狀的線條**

使用 [getLineFormat](https://reference.aspose.com/slides/java/com.aspose.slides/shape/#getLineFormat--) 來設定線條樣式並獨立設定其端點。在此範例中，左端以短橢圓標示，右端則以長三角形箭頭指向右側。暗紅色筆畫寬度為 10 點，兩條細條之間有一條粗條，且呈現重複的虛線點線圖案。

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

[setWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setWidth-double-) 設定線條的粗細（以點為單位）。在每個端點，箭頭樣式決定形狀，長度決定沿線的大小，寬度決定橫跨線條的大小。[setBeginArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) 與 [setEndArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) 均從 [LineArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/linearrowheadwidth/) 取得預定義的相對大小：`Narrow`、`Medium` 或 `Wide`。選取每個端點要格式化的可見箭頭樣式。若設定為 `None`，則寬度設定在該端不會產生可見效果。

此範例繪製四條寬度為 6 點、具中等長度三角形箭頭的線條。僅改變箭頭寬度。最後一條線結合了窄的起始箭頭與寬的結束箭頭。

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

從上到下，PowerPoint 分別顯示兩個窄箭頭、兩個中等箭頭、兩個寬箭頭，以及左側窄箭頭與右側寬箭頭的組合。

![四條等粗的水平線，具有不同的起始與結束箭頭寬度](arrowhead-widths.png)

## **常見問題**

**如何在形狀移動時保持線條與形狀相連？**

使用 [Connector](https://reference.aspose.com/slides/java/com.aspose.slides/connector/) 並將其端點[將其端點附加至形狀](/slides/zh-hant/java/connector/)。當形狀移動時，純線會保持在原位。

**當線條繼承佈景主題設定時，如何讀取 PowerPoint 顯示的線條格式？**

請閱讀[有效屬性](/slides/zh-hant/java/shape-effective-properties/)。[ILineFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformateffectivedata/) 為您提供已解析的筆畫設定，而 [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilinefillformateffectivedata/) 為您提供已解析的填充設定。

**我可以防止使用者移動或調整線條大小嗎？**

可以。使用 [getAutoShapeLock](https://reference.aspose.com/slides/java/com.aspose.slides/autoshape/#getAutoShapeLock--) 來[鎖定移動、調整大小或兩者](/slides/zh-hant/java/applying-protection-to-presentation/)。