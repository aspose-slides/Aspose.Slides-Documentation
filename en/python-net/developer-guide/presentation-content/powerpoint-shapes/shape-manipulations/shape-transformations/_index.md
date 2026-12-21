---
title: Transform PowerPoint Shapes in Python
linktitle: Shape Transformations
type: docs
weight: 20
url: /python-net/shape-transformations/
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
- Aspose.Slides
description: "Adjust preset geometry, align shapes, and flip them horizontally or vertically in PowerPoint presentations with Aspose.Slides for Python via .NET."
---

## **Overview**

You can change the proportions of a PowerPoint shape without resizing its frame. For example, you can round the corners of a rectangle or widen an arrowhead. This article shows how to adjust preset shapes in Aspose.Slides for Python via .NET, align shapes with each other or with the slide, and flip a shape horizontally or vertically.

## **Identify and Modify Preset Shape Adjustments**

Preset geometry shapes can expose adjustment points that control features such as corner size, arrow proportions, or arc angles. Access them through the read-only [GeometryShape.adjustments](https://reference.aspose.com/slides/python-net/aspose.slides/geometryshape/adjustments/) collection. The collection itself is supplied by the shape, but each [AdjustValue](https://reference.aspose.com/slides/python-net/aspose.slides/adjustvalue/) contains a value that can be changed.

Do not rely only on a fixed collection index. Iterate through the adjustments and inspect the read-only [AdjustValue.type](https://reference.aspose.com/slides/python-net/aspose.slides/adjustvalue/type/) property, whose [ShapeAdjustmentType](https://reference.aspose.com/slides/python-net/aspose.slides/shapeadjustmenttype/) value describes what the adjustment controls. The read-only [AdjustValue.name](https://reference.aspose.com/slides/python-net/aspose.slides/adjustvalue/name/) property provides additional identification information and is especially useful when a preset contains more than one adjustment with the same semantic type.

Use the value property that matches the adjustment's meaning:

| Adjustment type | Purpose | Value to change |
|---|---|---|
| `CORNER_SIZE` | Size of rounded corners | [raw_value](https://reference.aspose.com/slides/python-net/aspose.slides/adjustvalue/raw_value/) |
| `ARROW_TAIL_THICKNESS` | Thickness of an arrow tail | `raw_value` |
| `ARROWHEAD_LENGTH` | Length of an arrowhead | `raw_value` |
| `ARROWHEAD_WIDTH` | Width of an arrowhead | `raw_value` |
| `START_ANGLE` | Start angle of a pie or arc | [angle_value](https://reference.aspose.com/slides/python-net/aspose.slides/adjustvalue/angle_value/) |
| `END_ANGLE` | End angle of a pie or arc | `angle_value` |

`type` and `name` cannot be assigned. `raw_value` is a read/write integer in the preset's native geometry units, while `angle_value` is a read/write angle in degrees. The number, order, meaning, and valid range of adjustments depend on the preset [GeometryShape.shape_type](https://reference.aspose.com/slides/python-net/aspose.slides/geometryshape/shape_type/). A value that is valid for one preset may be invalid or have a different effect for another.

When `type` is `ShapeAdjustmentType.CUSTOM`, the API does not recognize a standard semantic meaning. Inspect `name`, the preset type, and the existing value, and leave the adjustment unchanged unless the expected meaning and range are known. Even for recognized types, check whether the same type occurs more than once before selecting a value. The [Connector](/slides/python-net/connector/) article shows this situation with connector bend adjustments.

The example prints the [AdjustValue.name](https://reference.aspose.com/slides/python-net/aspose.slides/adjustvalue/name/) and [AdjustValue.type](https://reference.aspose.com/slides/python-net/aspose.slides/adjustvalue/type/) of each adjustment. It changes the rounded rectangle and four-way arrow using [AdjustValue.raw_value](https://reference.aspose.com/slides/python-net/aspose.slides/adjustvalue/raw_value/) and sets the pie's start and end angles using [AdjustValue.angle_value](https://reference.aspose.com/slides/python-net/aspose.slides/adjustvalue/angle_value/). The saved slide shows the original shapes on the left and the adjusted shapes on the right.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    # Add headers for the default and adjusted shape columns.
    default_column_label = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 40, 20, 250, 30)
    default_column_label.text_frame.text = "Default preset geometry"
    adjusted_column_label = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 390, 20, 250, 30)
    adjusted_column_label.text_frame.text = "Modified adjustment values"

    slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 80, 70, 160, 70)
    modified_rounded_rectangle = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 430, 70, 160, 70)
    modified_rounded_rectangle.name = "ModifiedRoundedRectangle"

    slide.shapes.add_auto_shape(slides.ShapeType.QUAD_ARROW, 80, 180, 160, 110)
    modified_arrow = slide.shapes.add_auto_shape(slides.ShapeType.QUAD_ARROW, 430, 180, 160, 110)
    modified_arrow.name = "ModifiedQuadArrow"

    slide.shapes.add_auto_shape(slides.ShapeType.PIE, 95, 330, 130, 130)
    modified_pie = slide.shapes.add_auto_shape(slides.ShapeType.PIE, 445, 330, 130, 130)
    modified_pie.name = "ModifiedPie"

    shapes_to_adjust = [modified_rounded_rectangle, modified_arrow, modified_pie]

    for shape in shapes_to_adjust:
        for adjustment_index in range(len(shape.adjustments)):
            adjustment = shape.adjustments[adjustment_index]
            print("{} / {}: {}".format(shape.name, adjustment.name, adjustment.type.name))

            if adjustment.type == slides.ShapeAdjustmentType.CORNER_SIZE:
                adjustment.raw_value = 5000
            elif adjustment.type == slides.ShapeAdjustmentType.ARROW_TAIL_THICKNESS:
                adjustment.raw_value = 25000
            elif adjustment.type == slides.ShapeAdjustmentType.ARROWHEAD_LENGTH:
                adjustment.raw_value = 30000
            elif adjustment.type == slides.ShapeAdjustmentType.ARROWHEAD_WIDTH:
                adjustment.raw_value = 40000
            elif adjustment.type == slides.ShapeAdjustmentType.START_ANGLE:
                adjustment.angle_value = 30
            elif adjustment.type == slides.ShapeAdjustmentType.END_ANGLE:
                adjustment.angle_value = 300
            elif adjustment.type == slides.ShapeAdjustmentType.CUSTOM:
                print("Custom adjustment '{}' was not changed.".format(adjustment.name))

    presentation.save("preset-shape-adjustments.pptx", slides.export.SaveFormat.PPTX)
```

Checking the semantic type before changing a value makes the code explicit about its intent and avoids assuming that a particular collection index has the same meaning across different preset shapes.

## **Align Shapes**

The [SlideUtil.align_shapes](https://reference.aspose.com/slides/python-net/aspose.slides.util/slideutil/align_shapes/) overloads align either all shapes or selected collection indexes. [ShapesAlignmentType](https://reference.aspose.com/slides/python-net/aspose.slides/shapesalignmenttype/) specifies the edge, center line, or distribution mode. Set `align_to_slide` to `True` to use the slide edges; set it to `False` to align the selected shapes relative to one another.

The example uses [ShapeCollection.index_of](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/index_of/) to get the current indexes of three shapes just before calling [SlideUtil.align_shapes](https://reference.aspose.com/slides/python-net/aspose.slides.util/slideutil/align_shapes/). With `ALIGN_TOP` selected and `align_to_slide` set to `True`, all three shapes line up along the top edge of the slide.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    first_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 60, 80, 120, 50)
    second_shape = slide.shapes.add_auto_shape(slides.ShapeType.ELLIPSE, 240, 160, 120, 50)
    third_shape = slide.shapes.add_auto_shape(slides.ShapeType.TRIANGLE, 420, 240, 120, 50)
    first_shape.name = "FirstAlignedShape"
    second_shape.name = "SecondAlignedShape"
    third_shape.name = "ThirdAlignedShape"

    shape_indexes = [
        slide.shapes.index_of(first_shape),
        slide.shapes.index_of(second_shape),
        slide.shapes.index_of(third_shape)
    ]

    slides.util.SlideUtil.align_shapes(slides.ShapesAlignmentType.ALIGN_TOP, True, slide, shape_indexes)
    presentation.save("aligned-shapes.pptx", slides.export.SaveFormat.PPTX)
```

Alignment changes positions, not z-order. Relative alignment normally needs at least two shapes, while horizontal or vertical distribution needs enough shapes to define spacing. Recompute indexes if you modify the collection before calling the method.

## **Flip a Shape**

The [ShapeFrame](https://reference.aspose.com/slides/python-net/aspose.slides/shapeframe/) class stores position, size, horizontal and vertical flip settings, and rotation. Its `flip_h` and `flip_v` values use [NullableBool](https://reference.aspose.com/slides/python-net/aspose.slides/nullablebool/): `TRUE` enables the flip, `FALSE` disables it, and `NOT_DEFINED` preserves the unspecified or default state.

The input presentation below contains one unflipped shape.

![The shape before flipping](shape_to_be_flipped.png)

Assigning a new [Shape.frame](https://reference.aspose.com/slides/python-net/aspose.slides/shape/frame/) replaces the entire frame. To preserve the shape's position, size, and rotation, the example copies those values from the current frame and sets both [ShapeFrame.flip_h](https://reference.aspose.com/slides/python-net/aspose.slides/shapeframe/flip_h/) and [ShapeFrame.flip_v](https://reference.aspose.com/slides/python-net/aspose.slides/shapeframe/flip_v/) to `NullableBool.TRUE`.

```python
import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    slide = presentation.slides[0]
    if len(slide.shapes) == 0:
        print("Slide 1 does not contain a shape to flip.")
    else:
        shape = slide.shapes[0]
        frame = shape.frame

        print("Horizontal flip before change:", frame.flip_h)
        print("Vertical flip before change:", frame.flip_v)

        shape.frame = slides.ShapeFrame(frame.x, frame.y, frame.width, frame.height, slides.NullableBool.TRUE, slides.NullableBool.TRUE, frame.rotation)

        presentation.save("flipped-shape.pptx", slides.export.SaveFormat.PPTX)
```

The saved shape is mirrored horizontally and vertically while keeping its position, size, and rotation.

![The shape after flipping](flipped_shape.png)

## **FAQ**

**Can I use a fixed index to identify a preset shape adjustment?**

Only after validating the exact preset and collection layout. Prefer iterating through `GeometryShape.adjustments` and checking `AdjustValue.type`; use `AdjustValue.name` as additional information when the same semantic type appears more than once.

**How do I flip a shape along just one axis?**

Set the flip flag for that axis to `NullableBool.TRUE` and copy the other flag from the current frame. For example, to mirror a shape horizontally, keep the original `flip_v` value.
