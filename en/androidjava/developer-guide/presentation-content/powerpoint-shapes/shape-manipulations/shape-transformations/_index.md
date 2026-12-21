---
title: Transform PowerPoint Shapes on Android
linktitle: Shape Transformations
type: docs
weight: 20
url: /androidjava/shape-transformations/
keywords:
- shape transformation
- preset shape adjustment
- shape geometry
- align shapes
- flip shape
- mirror shape
- PowerPoint
- OpenDocument
- Android
- Java
- Aspose.Slides
description: "Adjust preset geometry, align shapes, and flip them horizontally or vertically in PowerPoint presentations with Aspose.Slides for Android via Java."
---

## **Overview**

You can change the proportions of a PowerPoint shape without resizing its frame. For example, you can round the corners of a rectangle or widen an arrowhead. This article shows how to adjust preset shapes in Aspose.Slides for Android via Java, align shapes with each other or with the slide, and flip a shape horizontally or vertically.

## **Identify and Modify Preset Shape Adjustments**

Preset geometry shapes can expose adjustment points that control features such as corner size, arrow proportions, or arc angles. Access them through the collection returned by [IGeometryShape.getAdjustments](https://reference.aspose.com/slides/androidjava/com.aspose.slides/igeometryshape/#getAdjustments--). The collection itself is read-only, but each [IAdjustValue](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iadjustvalue/) contains a value that can be changed.

Do not rely only on a fixed collection index. Iterate through the adjustments and call [getType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iadjustvalue/#getType--). The returned [ShapeAdjustmentType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shapeadjustmenttype/) value describes what the adjustment controls. The [getName](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iadjustvalue/#getName--) method provides additional identification information and is especially useful when a preset contains more than one adjustment with the same semantic type.

Choose the setter according to the adjustment's purpose.

| Adjustment type | Purpose | Value to change |
|---|---|---|
| `CornerSize` | Size of rounded corners | [setRawValue](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iadjustvalue/#setRawValue-long-) |
| `ArrowTailThickness` | Thickness of an arrow tail | `setRawValue` |
| `ArrowheadLength` | Length of an arrowhead | `setRawValue` |
| `ArrowheadWidth` | Width of an arrowhead | `setRawValue` |
| `StartAngle` | Start angle of a pie or arc | [setAngleValue](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iadjustvalue/#setAngleValue-float-) |
| `EndAngle` | End angle of a pie or arc | `setAngleValue` |

`getType` and `getName` return read-only information. [getRawValue](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iadjustvalue/#getRawValue--) and `setRawValue` work with an integer in the preset's native geometry units, while [getAngleValue](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iadjustvalue/#getAngleValue--) and `setAngleValue` work with an angle in degrees. The number, order, meaning, and valid range of adjustments depend on the preset shape type returned by [getShapeType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/igeometryshape/#getShapeType--). A value that is valid for one preset may be invalid or have a different effect for another.

When `getType` returns `ShapeAdjustmentType.Custom`, the API does not recognize a standard semantic meaning. Inspect `getName`, the preset type, and the existing value, and leave the adjustment unchanged unless the expected meaning and range are known. Even for recognized types, check whether the same type occurs more than once before selecting a value. The [Connector](/slides/androidjava/connector/) article shows this situation with connector bend adjustments.

The example prints the name and type of each adjustment using [getName](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iadjustvalue/#getName--) and [getType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iadjustvalue/#getType--). It changes the rounded rectangle and four-way arrow using [setRawValue](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iadjustvalue/#setRawValue-long-) and sets the pie's start and end angles using [setAngleValue](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iadjustvalue/#setAngleValue-float-). The saved slide shows the original shapes on the left and the adjusted shapes on the right.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    // Adds headers for the default and adjusted shape columns.
    IAutoShape defaultColumnLabel = slide.getShapes().addAutoShape(ShapeType.Rectangle, 40, 20, 250, 30);
    defaultColumnLabel.getTextFrame().setText("Default preset geometry");
    IAutoShape adjustedColumnLabel = slide.getShapes().addAutoShape(ShapeType.Rectangle, 390, 20, 250, 30);
    adjustedColumnLabel.getTextFrame().setText("Modified adjustment values");

    slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 80, 70, 160, 70);
    IGeometryShape modifiedRoundedRectangle = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 430, 70, 160, 70);
    modifiedRoundedRectangle.setName("ModifiedRoundedRectangle");

    slide.getShapes().addAutoShape(ShapeType.QuadArrow, 80, 180, 160, 110);
    IGeometryShape modifiedArrow = slide.getShapes().addAutoShape(ShapeType.QuadArrow, 430, 180, 160, 110);
    modifiedArrow.setName("ModifiedQuadArrow");

    slide.getShapes().addAutoShape(ShapeType.Pie, 95, 330, 130, 130);
    IGeometryShape modifiedPie = slide.getShapes().addAutoShape(ShapeType.Pie, 445, 330, 130, 130);
    modifiedPie.setName("ModifiedPie");

    IGeometryShape[] shapesToAdjust = {
        modifiedRoundedRectangle,
        modifiedArrow,
        modifiedPie
    };

    for (IGeometryShape shape : shapesToAdjust) {
        for (int adjustmentIndex = 0; adjustmentIndex < shape.getAdjustments().size(); adjustmentIndex++) {
            IAdjustValue adjustment = shape.getAdjustments().get_Item(adjustmentIndex);
            System.out.println(shape.getName() + " / " + adjustment.getName() + ": " + adjustment.getType());

            switch (adjustment.getType()) {
                case ShapeAdjustmentType.CornerSize:
                    adjustment.setRawValue(5000);
                    break;
                case ShapeAdjustmentType.ArrowTailThickness:
                    adjustment.setRawValue(25000);
                    break;
                case ShapeAdjustmentType.ArrowheadLength:
                    adjustment.setRawValue(30000);
                    break;
                case ShapeAdjustmentType.ArrowheadWidth:
                    adjustment.setRawValue(40000);
                    break;
                case ShapeAdjustmentType.StartAngle:
                    adjustment.setAngleValue(30);
                    break;
                case ShapeAdjustmentType.EndAngle:
                    adjustment.setAngleValue(300);
                    break;
                case ShapeAdjustmentType.Custom:
                    System.out.println("Custom adjustment '" + adjustment.getName() + "' was not changed.");
                    break;
            }
        }
    }

    presentation.save("preset-shape-adjustments.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Checking the semantic type before changing a value makes the code explicit about its intent and avoids assuming that a particular collection index has the same meaning across different preset shapes.

## **Align Shapes**

The [SlideUtil.alignShapes](https://reference.aspose.com/slides/androidjava/com.aspose.slides/slideutil/#alignShapes-int-boolean-com.aspose.slides.IBaseSlide-int---) overloads align either all shapes or selected collection indexes. [ShapesAlignmentType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shapesalignmenttype/) specifies the edge, center line, or distribution mode. Set `alignToSlide` to `true` to use the slide edges; set it to `false` to align the selected shapes relative to one another.

The example uses [IShapeCollection.indexOf](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#indexOf-com.aspose.slides.IShape-) to get the current indexes of three shapes just before calling [SlideUtil.alignShapes](https://reference.aspose.com/slides/androidjava/com.aspose.slides/slideutil/#alignShapes-int-boolean-com.aspose.slides.IBaseSlide-int---). With `AlignTop` selected and `alignToSlide` set to `true`, all three shapes line up along the top edge of the slide.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape firstShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 60, 80, 120, 50);
    IAutoShape secondShape = slide.getShapes().addAutoShape(ShapeType.Ellipse, 240, 160, 120, 50);
    IAutoShape thirdShape = slide.getShapes().addAutoShape(ShapeType.Triangle, 420, 240, 120, 50);
    firstShape.setName("FirstAlignedShape");
    secondShape.setName("SecondAlignedShape");
    thirdShape.setName("ThirdAlignedShape");

    int[] shapeIndexes = {slide.getShapes().indexOf(firstShape), slide.getShapes().indexOf(secondShape), slide.getShapes().indexOf(thirdShape)};

    SlideUtil.alignShapes(ShapesAlignmentType.AlignTop, true, slide, shapeIndexes);
    presentation.save("aligned-shapes.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Alignment changes positions, not z-order. Relative alignment normally needs at least two shapes, while horizontal or vertical distribution needs enough shapes to define spacing. Recompute indexes if you modify the collection before calling the method.

## **Flip a Shape**

The [ShapeFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shapeframe/) class stores position, size, horizontal and vertical flip settings, and rotation. The [getFlipH](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapeframe/#getFlipH--) and [getFlipV](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapeframe/#getFlipV--) methods return values from [NullableBool](https://reference.aspose.com/slides/androidjava/com.aspose.slides/nullablebool/): `True` enables the flip, `False` disables it, and `NotDefined` preserves the unspecified/default state.

The input presentation `sample.pptx` contains one unflipped shape.

![The shape before flipping](shape_to_be_flipped.png)

Calling [setFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishape/#setFrame-com.aspose.slides.IShapeFrame-) replaces the entire frame. To preserve the shape's position, size, and rotation, the example copies those values from the current frame and passes `NullableBool.True` for both the horizontal and vertical flip flags when creating the new [ShapeFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/shapeframe/).

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.pptx");
try {
    ISlide slide = presentation.getSlides().get_Item(0);
    if (slide.getShapes().size() == 0) {
        System.out.println("Slide 1 does not contain a shape to flip.");
        return;
    }

    IShape shape = slide.getShapes().get_Item(0);
    IShapeFrame frame = shape.getFrame();

    System.out.println("Horizontal flip before change: " + frame.getFlipH());
    System.out.println("Vertical flip before change: " + frame.getFlipV());

    shape.setFrame(new ShapeFrame(frame.getX(), frame.getY(), frame.getWidth(), frame.getHeight(), NullableBool.True, NullableBool.True, frame.getRotation()));

    presentation.save("flipped-shape.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

The saved shape is mirrored horizontally and vertically while keeping its position, size, and rotation.

![The shape after flipping](flipped_shape.png)

## **FAQ**

**Can I use a fixed index to identify a preset shape adjustment?**

Only after validating the exact preset and collection layout. Prefer iterating through `IGeometryShape.getAdjustments` and checking `IAdjustValue.getType`; use `IAdjustValue.getName` as additional information when the same semantic type appears more than once.

**How do I flip a shape along just one axis?**

Set the flip flag for that axis to `NullableBool.True` and copy the other flag from the current frame. For example, to mirror a shape horizontally, keep the value returned by `getFlipV`.
