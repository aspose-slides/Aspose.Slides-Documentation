---
title: 在 .NET 中將線條形狀新增至簡報
linktitle: 線條
type: docs
weight: 50
url: /zh-hant/net/line/
aliases:
  - /zh-hant/net/Line/
keywords:
- 線條
- 建立線條
- 新增線條
- 普通線條
- 設定線條
- 自訂線條
- 虛線樣式
- 箭頭
- PowerPoint
- 簡報
- .NET
- C#
- Aspose.Slides
description: "在 C# 中使用 Aspose.Slides for .NET 為 PowerPoint 投影片新增水平線條與箭頭。自訂線條寬度、虛線樣式、顏色與箭頭。"
---
## **概觀**

Aspose.Slides for .NET 讓您能在 PowerPoint 投影片上繪製線條並以 C# 進行格式設定。以下範例使用相同的水平線，示範如何設定其位置與長度，以及筆畫和箭頭頭端如何改變外觀。

## **建立普通線條**

使用 [AddAutoShape](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addautoshape/) 搭配 [ShapeType.Line](https://reference.aspose.com/slides/net/aspose.slides/shapetype/) 在第一張投影片上繪製線條。該線條從左邊緣起 50 點、從上緣起 150 點。寬度為 300 點且高度為 0，使其水平向右延伸。

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);

presentation.Save("PlainLine.pptx", SaveFormat.Pptx);
```

## **建立帶箭頭的線條**

使用 [LineFormat](https://reference.aspose.com/slides/net/aspose.slides/shape/lineformat/) 為線條設定樣式，並獨立設定其端點。在此範例中，左端以短橢圓標示，右端則以長三角形箭頭指向右側。深紅色筆畫寬度為 10 點，呈現兩條細條之間的粗條，且以重複的虛線點模式顯示。

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var arrow = slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);
var lineFormat = arrow.LineFormat;

lineFormat.Style = LineStyle.ThickBetweenThin;
lineFormat.Width = 10;
lineFormat.DashStyle = LineDashStyle.DashDot;
lineFormat.FillFormat.FillType = FillType.Solid;
lineFormat.FillFormat.SolidFillColor.Color = Color.Maroon;

lineFormat.BeginArrowheadStyle = LineArrowheadStyle.Oval;
lineFormat.BeginArrowheadLength = LineArrowheadLength.Short;
lineFormat.EndArrowheadStyle = LineArrowheadStyle.Triangle;
lineFormat.EndArrowheadLength = LineArrowheadLength.Long;

presentation.Save("ArrowLine.pptx", SaveFormat.Pptx);
```

## **比較箭頭寬度**

[Width](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/width/) 設定線條的粗細（單位為點）。在每個端點，箭頭樣式決定形狀，長度設定其沿線的大小，寬度設定其橫向的大小。[BeginArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/beginarrowheadwidth/) 與 [EndArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/endarrowheadwidth/) 各自從 [LineArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/linearrowheadwidth/) 取得預定義的相對尺寸：`Narrow`、`Medium` 或 `Wide`。在每個欲格式化的端點選擇可見的箭頭樣式。若設定為 `None`，寬度設定在該端不會產生可見效果。

此範例繪製四條 6 點線條，使用中等長度的三角形箭頭。僅改變箭頭寬度。最後一條線結合了窄的起始箭頭與寬的結束箭頭。

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var narrow = LineArrowheadWidth.Narrow;
var medium = LineArrowheadWidth.Medium;
var wide = LineArrowheadWidth.Wide;
var widths = new[] { (narrow, narrow), (medium, medium), (wide, wide), (narrow, wide) };

var y = 60;
foreach (var (startWidth, endWidth) in widths)
{
    var line = slide.Shapes.AddAutoShape(ShapeType.Line, 50, y, 300, 0);
    var format = line.LineFormat;
    format.Width = 6;
    format.BeginArrowheadStyle = format.EndArrowheadStyle = LineArrowheadStyle.Triangle;
    format.BeginArrowheadLength = format.EndArrowheadLength = LineArrowheadLength.Medium;
    format.BeginArrowheadWidth = startWidth;
    format.EndArrowheadWidth = endWidth;
    y += 50;
}

presentation.Save("ArrowheadWidths.pptx", SaveFormat.Pptx);
```

從上而下，PowerPoint 顯示兩個窄箭頭、兩個中等箭頭、兩個寬箭頭，以及左側窄箭頭與右側寬箭頭的組合。

![四條等粗細水平線，具有不同的起始與結束箭頭寬度](arrowhead-widths.png)

## **常見問題**

**如何讓線條在形狀移動時仍保持連接？**

使用 [Connector](https://reference.aspose.com/slides/net/aspose.slides/connector/) 並將其端點[附加到形狀](/slides/zh-hant/net/connector/)。普通線條在形狀移動時仍保持原位。

**如何讀取 PowerPoint 在線條繼承佈景主題設定時顯示的線條格式？**

閱讀[有效屬性](/slides/zh-hant/net/shape-effective-properties/)。[ILineFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilineformateffectivedata/) 為您提供解析後的筆畫設定，且 [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilinefillformateffectivedata/) 為您提供解析後的填充設定。

**我可以防止使用者移動或調整線條大小嗎？**

可以。使用 [AutoShapeLock](https://reference.aspose.com/slides/net/aspose.slides/autoshape/autoshapelock/) 來[鎖定移動、調整大小或兩者皆是](/slides/zh-hant/net/applying-protection-to-presentation/).