---
title: Transform PowerPoint Shapes in .NET
linktitle: Shape Transformations
type: docs
weight: 20
url: /net/shape-transformations/
keywords:
- shape transformation
- preset shape adjustment
- shape geometry
- align shapes
- flip shape
- mirror shape
- PowerPoint
- OpenDocument
- .NET
- C#
- Aspose.Slides
description: "Adjust preset geometry, align shapes, and flip them horizontally or vertically in PowerPoint presentations with Aspose.Slides for .NET."
---

## **Overview**

You can change the proportions of a PowerPoint shape without resizing its frame. For example, you can round the corners of a rectangle or widen an arrowhead. This article shows how to adjust preset shapes in Aspose.Slides for .NET, align shapes with each other or with the slide, and flip a shape horizontally or vertically.

## **Identify and Modify Preset Shape Adjustments**

Preset geometry shapes can expose adjustment points that control features such as corner size, arrow proportions, or arc angles. Access them through the read-only [IGeometryShape.Adjustments](https://reference.aspose.com/slides/net/aspose.slides/igeometryshape/adjustments/) collection. The collection itself is supplied by the shape, but each [IAdjustValue](https://reference.aspose.com/slides/net/aspose.slides/iadjustvalue/) contains a value that can be changed.

Do not rely only on a fixed collection index. Iterate through the adjustments and inspect the read-only [Type](https://reference.aspose.com/slides/net/aspose.slides/adjustvalue/type/) property, whose [ShapeAdjustmentType](https://reference.aspose.com/slides/net/aspose.slides/shapeadjustmenttype/) value describes what the adjustment controls. The read-only [Name](https://reference.aspose.com/slides/net/aspose.slides/adjustvalue/name/) property provides additional identification information and is especially useful when a preset contains more than one adjustment with the same semantic type.

Use the value property that matches the adjustment's meaning:

| Adjustment type | Purpose | Value to change |
|---|---|---|
| `CornerSize` | Size of rounded corners | [RawValue](https://reference.aspose.com/slides/net/aspose.slides/adjustvalue/rawvalue/) |
| `ArrowTailThickness` | Thickness of an arrow tail | `RawValue` |
| `ArrowheadLength` | Length of an arrowhead | `RawValue` |
| `ArrowheadWidth` | Width of an arrowhead | `RawValue` |
| `StartAngle` | Start angle of a pie or arc | [AngleValue](https://reference.aspose.com/slides/net/aspose.slides/adjustvalue/anglevalue/) |
| `EndAngle` | End angle of a pie or arc | `AngleValue` |

`Type` and `Name` cannot be assigned. `RawValue` is a read/write integer in the preset's native geometry units, while `AngleValue` is a read/write angle in degrees. The number, order, meaning, and valid range of adjustments depend on the preset [ShapeType](https://reference.aspose.com/slides/net/aspose.slides/igeometryshape/shapetype/). A value that is valid for one preset may be invalid or have a different effect for another.

When `Type` is `ShapeAdjustmentType.Custom`, the API does not recognize a standard semantic meaning. Inspect `Name`, the preset type, and the existing value, and leave the adjustment unchanged unless the expected meaning and range are known. Even for recognized types, check whether the same type occurs more than once before selecting a value. The [Connector](/slides/net/connector/) article shows this situation with connector bend adjustments.

The example prints the [Name](https://reference.aspose.com/slides/net/aspose.slides/adjustvalue/name/) and [Type](https://reference.aspose.com/slides/net/aspose.slides/adjustvalue/type/) of each adjustment. It changes the rounded rectangle and four-way arrow using [RawValue](https://reference.aspose.com/slides/net/aspose.slides/adjustvalue/rawvalue/) and sets the pie's start and end angles using [AngleValue](https://reference.aspose.com/slides/net/aspose.slides/adjustvalue/anglevalue/). The saved slide shows the original shapes on the left and the adjusted shapes on the right.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

// Adds headers for the default and adjusted shape columns.
var defaultColumnLabel = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 40, 20, 250, 30);
defaultColumnLabel.TextFrame.Text = "Default preset geometry";
var adjustedColumnLabel = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 390, 20, 250, 30);
adjustedColumnLabel.TextFrame.Text = "Modified adjustment values";

slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 80, 70, 160, 70);
var modifiedRoundedRectangle = slide.Shapes.AddAutoShape(ShapeType.RoundCornerRectangle, 430, 70, 160, 70);
modifiedRoundedRectangle.Name = "ModifiedRoundedRectangle";

slide.Shapes.AddAutoShape(ShapeType.QuadArrow, 80, 180, 160, 110);
var modifiedArrow = slide.Shapes.AddAutoShape(ShapeType.QuadArrow, 430, 180, 160, 110);
modifiedArrow.Name = "ModifiedQuadArrow";

slide.Shapes.AddAutoShape(ShapeType.Pie, 95, 330, 130, 130);
var modifiedPie = slide.Shapes.AddAutoShape(ShapeType.Pie, 445, 330, 130, 130);
modifiedPie.Name = "ModifiedPie";

var shapesToAdjust = new IGeometryShape[]
{
    modifiedRoundedRectangle,
    modifiedArrow,
    modifiedPie
};

foreach (var shape in shapesToAdjust)
{
    for (var adjustmentIndex = 0; adjustmentIndex < shape.Adjustments.Count; adjustmentIndex++)
    {
        var adjustment = shape.Adjustments[adjustmentIndex];
        Console.WriteLine($"{shape.Name} / {adjustment.Name}: {adjustment.Type}");

        switch (adjustment.Type)
        {
            case ShapeAdjustmentType.CornerSize:
                adjustment.RawValue = 5000;
                break;
            case ShapeAdjustmentType.ArrowTailThickness:
                adjustment.RawValue = 25000;
                break;
            case ShapeAdjustmentType.ArrowheadLength:
                adjustment.RawValue = 30000;
                break;
            case ShapeAdjustmentType.ArrowheadWidth:
                adjustment.RawValue = 40000;
                break;
            case ShapeAdjustmentType.StartAngle:
                adjustment.AngleValue = 30;
                break;
            case ShapeAdjustmentType.EndAngle:
                adjustment.AngleValue = 300;
                break;
            case ShapeAdjustmentType.Custom:
                Console.WriteLine($"Custom adjustment '{adjustment.Name}' was not changed.");
                break;
        }
    }
}

presentation.Save("preset-shape-adjustments.pptx", SaveFormat.Pptx);
```

Checking the semantic type before changing a value makes the code explicit about its intent and avoids assuming that a particular collection index has the same meaning across different preset shapes.

## **Align Shapes**

The [SlideUtil.AlignShapes](https://reference.aspose.com/slides/net/aspose.slides.util/slideutil/alignshapes/) overloads align either all shapes or selected collection indexes. [ShapesAlignmentType](https://reference.aspose.com/slides/net/aspose.slides/shapesalignmenttype/) specifies the edge, center line, or distribution mode. Set `alignToSlide` to `true` to use the slide edges; set it to `false` to align the selected shapes relative to one another.

The example uses [IShapeCollection.IndexOf](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/indexof/) to get the current indexes of three shapes just before calling [SlideUtil.AlignShapes](https://reference.aspose.com/slides/net/aspose.slides.util/slideutil/alignshapes/). With `AlignTop` selected and `alignToSlide` set to `true`, all three shapes line up along the top edge of the slide.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.Util;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var firstShape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 60, 80, 120, 50);
var secondShape = slide.Shapes.AddAutoShape(ShapeType.Ellipse, 240, 160, 120, 50);
var thirdShape = slide.Shapes.AddAutoShape(ShapeType.Triangle, 420, 240, 120, 50);
firstShape.Name = "FirstAlignedShape";
secondShape.Name = "SecondAlignedShape";
thirdShape.Name = "ThirdAlignedShape";

var shapeIndexes = new[]
{
    slide.Shapes.IndexOf(firstShape),
    slide.Shapes.IndexOf(secondShape),
    slide.Shapes.IndexOf(thirdShape)
};

SlideUtil.AlignShapes(ShapesAlignmentType.AlignTop, true, slide, shapeIndexes);
presentation.Save("aligned-shapes.pptx", SaveFormat.Pptx);
```

Alignment changes positions, not z-order. Relative alignment normally needs at least two shapes, while horizontal or vertical distribution needs enough shapes to define spacing. Recompute indexes if you modify the collection before calling the method.

## **Flip a Shape**

The [ShapeFrame](https://reference.aspose.com/slides/net/aspose.slides/shapeframe/) class stores position, size, horizontal and vertical flip settings, and rotation. Its `FlipH` and `FlipV` values use [NullableBool](https://reference.aspose.com/slides/net/aspose.slides/nullablebool/): `True` enables the flip, `False` disables it, and `NotDefined` preserves the unspecified/default state.

The input presentation below contains one unflipped shape.

![The shape before flipping](shape_to_be_flipped.png)

Assigning a new [Frame](https://reference.aspose.com/slides/net/aspose.slides/ishape/frame/) replaces the entire frame. To preserve the shape's position, size, and rotation, the example copies those values from the current frame and sets both [FlipH](https://reference.aspose.com/slides/net/aspose.slides/shapeframe/fliph/) and [FlipV](https://reference.aspose.com/slides/net/aspose.slides/shapeframe/flipv/) to `NullableBool.True`.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("sample.pptx");
var slide = presentation.Slides[0];
if (slide.Shapes.Count == 0)
{
    Console.WriteLine("Slide 1 does not contain a shape to flip.");
    return;
}

var shape = slide.Shapes[0];
var frame = shape.Frame;

Console.WriteLine($"Horizontal flip before change: {frame.FlipH}");
Console.WriteLine($"Vertical flip before change: {frame.FlipV}");

shape.Frame = new ShapeFrame(frame.X, frame.Y, frame.Width, frame.Height, NullableBool.True, NullableBool.True, frame.Rotation);

presentation.Save("flipped-shape.pptx", SaveFormat.Pptx);
```

The saved shape is mirrored horizontally and vertically while keeping its position, size, and rotation.

![The shape after flipping](flipped_shape.png)

## **FAQ**

**Can I use a fixed index to identify a preset shape adjustment?**

Only after validating the exact preset and collection layout. Prefer iterating through `IGeometryShape.Adjustments` and checking `IAdjustValue.Type`; use `IAdjustValue.Name` as additional information when the same semantic type appears more than once.

**How do I flip a shape along just one axis?**

Set the flip flag for that axis to `NullableBool.True` and copy the other flag from the current frame. For example, to mirror a shape horizontally, keep the original `FlipV` value.
