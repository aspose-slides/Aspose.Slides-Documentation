---
title: Transform PowerPoint Shapes in Python via Java
linktitle: Shape Transformations
type: docs
weight: 20
url: /python-java/shape-transformations/
keywords:
- shape transformation
- preset shape adjustment
- shape geometry
- align shapes
- flip shape
- mirror shape
- PowerPoint
- OpenDocument
- Python
- Java
- Aspose.Slides
description: "Adjust preset geometry, align shapes, and flip them horizontally or vertically in PowerPoint presentations with Aspose.Slides for Python via Java."
---

## **Overview**

You can change the proportions of a PowerPoint shape without resizing its frame. For example, you can round the corners of a rectangle or widen an arrowhead. This article shows how to adjust preset shapes in Aspose.Slides for Python via Java, align shapes with each other or with the slide, and flip a shape horizontally or vertically.

## **Identify and Modify Preset Shape Adjustments**

Preset geometry shapes can expose adjustment points that control features such as corner size, arrow proportions, or arc angles. Access them through the collection returned by [GeometryShape.getAdjustments](https://reference.aspose.com/slides/python-java/aspose.slides/geometryshape/#getAdjustments). The collection itself is read-only, but each [AdjustValue](https://reference.aspose.com/slides/python-java/aspose.slides/adjustvalue/) contains a value that can be changed.

Do not rely only on a fixed collection index. Iterate through the adjustments and call [getType](https://reference.aspose.com/slides/python-java/aspose.slides/adjustvalue/#getType). The returned [ShapeAdjustmentType](https://reference.aspose.com/slides/python-java/aspose.slides/shapeadjustmenttype/) value describes what the adjustment controls. The [getName](https://reference.aspose.com/slides/python-java/aspose.slides/adjustvalue/#getName) method provides additional identification information and is especially useful when a preset contains more than one adjustment with the same semantic type.

Choose the setter according to the adjustment's purpose.

| Adjustment type | Purpose | Value to change |
|---|---|---|
| [CornerSize](https://reference.aspose.com/slides/python-java/aspose.slides/shapeadjustmenttype/#CornerSize) | Size of rounded corners | [setRawValue](https://reference.aspose.com/slides/python-java/aspose.slides/adjustvalue/#setRawValue) |
| [ArrowTailThickness](https://reference.aspose.com/slides/python-java/aspose.slides/shapeadjustmenttype/#ArrowTailThickness) | Thickness of an arrow tail | [setRawValue](https://reference.aspose.com/slides/python-java/aspose.slides/adjustvalue/#setRawValue) |
| [ArrowheadLength](https://reference.aspose.com/slides/python-java/aspose.slides/shapeadjustmenttype/#ArrowheadLength) | Length of an arrowhead | [setRawValue](https://reference.aspose.com/slides/python-java/aspose.slides/adjustvalue/#setRawValue) |
| [ArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/shapeadjustmenttype/#ArrowheadWidth) | Width of an arrowhead | [setRawValue](https://reference.aspose.com/slides/python-java/aspose.slides/adjustvalue/#setRawValue) |
| [StartAngle](https://reference.aspose.com/slides/python-java/aspose.slides/shapeadjustmenttype/#StartAngle) | Start angle of a pie or arc | [setAngleValue](https://reference.aspose.com/slides/python-java/aspose.slides/adjustvalue/#setAngleValue) |
| [EndAngle](https://reference.aspose.com/slides/python-java/aspose.slides/shapeadjustmenttype/#EndAngle) | End angle of a pie or arc | [setAngleValue](https://reference.aspose.com/slides/python-java/aspose.slides/adjustvalue/#setAngleValue) |

[getType](https://reference.aspose.com/slides/python-java/aspose.slides/adjustvalue/#getType) and [getName](https://reference.aspose.com/slides/python-java/aspose.slides/adjustvalue/#getName) return read-only information. [getRawValue](https://reference.aspose.com/slides/python-java/aspose.slides/adjustvalue/#getRawValue) and [setRawValue](https://reference.aspose.com/slides/python-java/aspose.slides/adjustvalue/#setRawValue) work with an integer in the preset's native geometry units, while [getAngleValue](https://reference.aspose.com/slides/python-java/aspose.slides/adjustvalue/#getAngleValue) and [setAngleValue](https://reference.aspose.com/slides/python-java/aspose.slides/adjustvalue/#setAngleValue) work with an angle in degrees. The number, order, meaning, and valid range of adjustments depend on the preset shape type returned by [getShapeType](https://reference.aspose.com/slides/python-java/aspose.slides/geometryshape/#getShapeType). A value that is valid for one preset may be invalid or have a different effect for another.

When [getType](https://reference.aspose.com/slides/python-java/aspose.slides/adjustvalue/#getType) returns [ShapeAdjustmentType.Custom](https://reference.aspose.com/slides/python-java/aspose.slides/shapeadjustmenttype/#Custom), the API does not recognize a standard semantic meaning. Inspect [getName](https://reference.aspose.com/slides/python-java/aspose.slides/adjustvalue/#getName), the preset type, and the existing value, and leave the adjustment unchanged unless the expected meaning and range are known. Even for recognized types, check whether the same type occurs more than once before selecting a value. The [Connector](/slides/python-java/connector/) article shows this situation with connector bend adjustments.

The example prints the name and type of each adjustment using [getName](https://reference.aspose.com/slides/python-java/aspose.slides/adjustvalue/#getName) and [getType](https://reference.aspose.com/slides/python-java/aspose.slides/adjustvalue/#getType). It changes the rounded rectangle and four-way arrow using [setRawValue](https://reference.aspose.com/slides/python-java/aspose.slides/adjustvalue/#setRawValue) and sets the pie's start and end angles using [setAngleValue](https://reference.aspose.com/slides/python-java/aspose.slides/adjustvalue/#setAngleValue). The saved slide shows the original shapes on the left and the adjusted shapes on the right.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeAdjustmentType, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    # Adds headers for the default and adjusted shape columns.
    default_column_label = slide.getShapes().addAutoShape(ShapeType.Rectangle, 40, 20, 250, 30)
    default_column_label.getTextFrame().setText("Default preset geometry")
    adjusted_column_label = slide.getShapes().addAutoShape(ShapeType.Rectangle, 390, 20, 250, 30)
    adjusted_column_label.getTextFrame().setText("Modified adjustment values")

    slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 80, 70, 160, 70)
    modified_rounded_rectangle = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 430, 70, 160, 70)
    modified_rounded_rectangle.setName("ModifiedRoundedRectangle")

    slide.getShapes().addAutoShape(ShapeType.QuadArrow, 80, 180, 160, 110)
    modified_arrow = slide.getShapes().addAutoShape(ShapeType.QuadArrow, 430, 180, 160, 110)
    modified_arrow.setName("ModifiedQuadArrow")

    slide.getShapes().addAutoShape(ShapeType.Pie, 95, 330, 130, 130)
    modified_pie = slide.getShapes().addAutoShape(ShapeType.Pie, 445, 330, 130, 130)
    modified_pie.setName("ModifiedPie")

    shapes_to_adjust = [modified_rounded_rectangle, modified_arrow, modified_pie]

    for shape in shapes_to_adjust:
        for adjustment_index in range(shape.getAdjustments().size()):
            adjustment = shape.getAdjustments().get_Item(adjustment_index)
            print(f"{shape.getName()} / {adjustment.getName()}: {adjustment.getType()}")

            if adjustment.getType() == ShapeAdjustmentType.CornerSize:
                adjustment.setRawValue(5000)
            elif adjustment.getType() == ShapeAdjustmentType.ArrowTailThickness:
                adjustment.setRawValue(25000)
            elif adjustment.getType() == ShapeAdjustmentType.ArrowheadLength:
                adjustment.setRawValue(30000)
            elif adjustment.getType() == ShapeAdjustmentType.ArrowheadWidth:
                adjustment.setRawValue(40000)
            elif adjustment.getType() == ShapeAdjustmentType.StartAngle:
                adjustment.setAngleValue(30)
            elif adjustment.getType() == ShapeAdjustmentType.EndAngle:
                adjustment.setAngleValue(300)
            elif adjustment.getType() == ShapeAdjustmentType.Custom:
                print(f"Custom adjustment '{adjustment.getName()}' was not changed.")

    presentation.save("preset-shape-adjustments.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Checking the semantic type before changing a value makes the code explicit about its intent and avoids assuming that a particular collection index has the same meaning across different preset shapes.

## **Align Shapes**

The [SlideUtil.alignShapes](https://reference.aspose.com/slides/python-java/aspose.slides/slideutil/#alignShapes) overloads align either all shapes or the shapes at selected collection indexes. [ShapesAlignmentType](https://reference.aspose.com/slides/python-java/aspose.slides/shapesalignmenttype/) specifies the edge, center line, or distribution mode. Set `alignToSlide` to `True` to use the slide edges; set it to `False` to align the selected shapes relative to one another.

The example uses [ShapeCollection.indexOf](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#indexOf) to get the current indexes of three shapes just before calling [SlideUtil.alignShapes](https://reference.aspose.com/slides/python-java/aspose.slides/slideutil/#alignShapes). It passes the indexes as a Java integer array through JPype. With [AlignTop](https://reference.aspose.com/slides/python-java/aspose.slides/shapesalignmenttype/#AlignTop) selected and `alignToSlide` set to `True`, all three shapes line up along the top edge of the slide.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType, ShapesAlignmentType, SlideUtil

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    first_shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 60, 80, 120, 50)
    second_shape = slide.getShapes().addAutoShape(ShapeType.Ellipse, 240, 160, 120, 50)
    third_shape = slide.getShapes().addAutoShape(ShapeType.Triangle, 420, 240, 120, 50)
    first_shape.setName("FirstAlignedShape")
    second_shape.setName("SecondAlignedShape")
    third_shape.setName("ThirdAlignedShape")

    shapes = [first_shape, second_shape, third_shape]
    indexes = [slide.getShapes().indexOf(shape) for shape in shapes]
    shape_indexes = jpype.JArray(jpype.JInt)(indexes)

    SlideUtil.alignShapes(ShapesAlignmentType.AlignTop, True, slide, shape_indexes)
    presentation.save("aligned-shapes.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Alignment changes positions without affecting the z-order. Relative alignment normally needs at least two shapes, while horizontal or vertical distribution needs enough shapes to define spacing. Recompute indexes if you modify the collection before calling the method.

## **Flip a Shape**

The [ShapeFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapeframe/) class stores position, size, horizontal and vertical flip settings, and rotation. The [getFlipH](https://reference.aspose.com/slides/python-java/aspose.slides/shapeframe/#getFlipH) and [getFlipV](https://reference.aspose.com/slides/python-java/aspose.slides/shapeframe/#getFlipV) methods return values from [NullableBool](https://reference.aspose.com/slides/python-java/aspose.slides/nullablebool/): `True_` enables the flip, `False_` disables it, and `NotDefined` preserves the unspecified/default state.

The input presentation `sample.pptx` contains one unflipped shape.

![The shape before flipping](shape_to_be_flipped.png)

Calling [setFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#setFrame) replaces the entire frame. To preserve the shape's position, size, and rotation, the example copies those values from the current frame and passes `NullableBool.True_` for both the horizontal and vertical flip flags when creating the new [ShapeFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapeframe/).

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import NullableBool, Presentation, SaveFormat, ShapeFrame

presentation = Presentation("sample.pptx")
try:
    slide = presentation.getSlides().get_Item(0)

    if slide.getShapes().size() == 0:
        print("Slide 1 does not contain a shape to flip.")
    else:
        shape = slide.getShapes().get_Item(0)
        frame = shape.getFrame()

        print(f"Horizontal flip before change: {frame.getFlipH()}")
        print(f"Vertical flip before change: {frame.getFlipV()}")

        flipped_frame = ShapeFrame(frame.getX(), frame.getY(), frame.getWidth(), frame.getHeight(), NullableBool.True_, NullableBool.True_, frame.getRotation())
        shape.setFrame(flipped_frame)

        presentation.save("flipped-shape.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

The saved shape is mirrored horizontally and vertically while keeping its position, size, and rotation.

![The shape after flipping](flipped_shape.png)

## **FAQ**

**Can I use a fixed index to identify a preset shape adjustment?**

Only after validating the exact preset and collection layout. Prefer iterating through [GeometryShape.getAdjustments](https://reference.aspose.com/slides/python-java/aspose.slides/geometryshape/#getAdjustments) and checking [AdjustValue.getType](https://reference.aspose.com/slides/python-java/aspose.slides/adjustvalue/#getType); use [AdjustValue.getName](https://reference.aspose.com/slides/python-java/aspose.slides/adjustvalue/#getName) as additional information when the same semantic type appears more than once.

**How do I flip a shape along just one axis?**

Set the flip flag for that axis to `NullableBool.True_` and copy the other flag from the current frame. For example, to mirror a shape horizontally, keep the value returned by [getFlipV](https://reference.aspose.com/slides/python-java/aspose.slides/shapeframe/#getFlipV).
