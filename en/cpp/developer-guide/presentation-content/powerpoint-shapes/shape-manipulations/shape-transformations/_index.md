---
title: Transform PowerPoint Shapes in C++
linktitle: Shape Transformations
type: docs
weight: 20
url: /cpp/shape-transformations/
keywords:
- shape transformation
- preset shape adjustment
- shape geometry
- align shapes
- flip shape
- mirror shape
- PowerPoint
- OpenDocument
- C++
- Aspose.Slides
description: "Adjust preset geometry, align shapes, and flip them horizontally or vertically in PowerPoint presentations with Aspose.Slides for C++."
---

## **Overview**

You can change the proportions of a PowerPoint shape without resizing its frame. For example, you can round the corners of a rectangle or widen an arrowhead. This article shows how to adjust preset shapes in Aspose.Slides for C++, align shapes with each other or with the slide, and flip a shape horizontally or vertically.

## **Identify and Modify Preset Shape Adjustments**

Preset geometry shapes can expose adjustment points that control features such as corner size, arrow proportions, or arc angles. Access them through the read-only [IGeometryShape::get_Adjustments](https://reference.aspose.com/slides/cpp/aspose.slides/igeometryshape/get_adjustments/) collection. The collection itself is supplied by the shape, but each [IAdjustValue](https://reference.aspose.com/slides/cpp/aspose.slides/iadjustvalue/) contains a value that can be changed.

Do not rely only on a fixed collection index. Iterate through the adjustments and inspect the read-only [IAdjustValue::get_Type](https://reference.aspose.com/slides/cpp/aspose.slides/iadjustvalue/get_type/) property, whose [ShapeAdjustmentType](https://reference.aspose.com/slides/cpp/aspose.slides/shapeadjustmenttype/) value describes what the adjustment controls. The read-only [IAdjustValue::get_Name](https://reference.aspose.com/slides/cpp/aspose.slides/iadjustvalue/get_name/) property provides additional identification information and is especially useful when a preset contains more than one adjustment with the same semantic type.

Use the value property that matches the adjustment's meaning:

| Adjustment type | Purpose | Value to change |
|---|---|---|
| `CornerSize` | Size of rounded corners | [RawValue](https://reference.aspose.com/slides/cpp/aspose.slides/iadjustvalue/set_rawvalue/) |
| `ArrowTailThickness` | Thickness of an arrow tail | `RawValue` |
| `ArrowheadLength` | Length of an arrowhead | `RawValue` |
| `ArrowheadWidth` | Width of an arrowhead | `RawValue` |
| `StartAngle` | Start angle of a pie or arc | [AngleValue](https://reference.aspose.com/slides/cpp/aspose.slides/iadjustvalue/set_anglevalue/) |
| `EndAngle` | End angle of a pie or arc | `AngleValue` |

`Type` and `Name` cannot be assigned. `RawValue` is a read/write integer in the preset's native geometry units, while `AngleValue` is a read/write angle in degrees. The number, order, meaning, and valid range of adjustments depend on the preset [ShapeType](https://reference.aspose.com/slides/cpp/aspose.slides/igeometryshape/get_shapetype/). A value that is valid for one preset may be invalid or have a different effect for another.

When `Type` is `ShapeAdjustmentType::Custom`, the API does not recognize a standard semantic meaning. Inspect `Name`, the preset type, and the existing value, and leave the adjustment unchanged unless the expected meaning and range are known. Even for recognized types, check whether the same type occurs more than once before selecting a value. The [Connector](/slides/cpp/connector/) article shows this situation with connector bend adjustments.

The example prints the [Name](https://reference.aspose.com/slides/cpp/aspose.slides/iadjustvalue/get_name/) and [Type](https://reference.aspose.com/slides/cpp/aspose.slides/iadjustvalue/get_type/) of each adjustment. It changes the rounded rectangle and four-way arrow using [RawValue](https://reference.aspose.com/slides/cpp/aspose.slides/iadjustvalue/set_rawvalue/) and sets the pie's start and end angles using [AngleValue](https://reference.aspose.com/slides/cpp/aspose.slides/iadjustvalue/set_anglevalue/). The saved slide shows the original shapes on the left and the adjusted shapes on the right.

```cpp
#include <DOM/IAdjustValue.h>
#include <DOM/IAdjustValueCollection.h>
#include <DOM/IAutoShape.h>
#include <DOM/IGeometryShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ITextFrame.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeAdjustmentType.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <system/array.h>
#include <system/console.h>
#include <system/object_ext.h>
#include <system/string.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

// Adds headers for the default and adjusted shape columns.
auto defaultColumnLabel = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 40, 20, 250, 30);
defaultColumnLabel->get_TextFrame()->set_Text(u"Default preset geometry");
auto adjustedColumnLabel = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 390, 20, 250, 30);
adjustedColumnLabel->get_TextFrame()->set_Text(u"Modified adjustment values");

slide->get_Shapes()->AddAutoShape(ShapeType::RoundCornerRectangle, 80, 70, 160, 70);
auto modifiedRoundedRectangle = slide->get_Shapes()->AddAutoShape(ShapeType::RoundCornerRectangle, 430, 70, 160, 70);
modifiedRoundedRectangle->set_Name(u"ModifiedRoundedRectangle");

slide->get_Shapes()->AddAutoShape(ShapeType::QuadArrow, 80, 180, 160, 110);
auto modifiedArrow = slide->get_Shapes()->AddAutoShape(ShapeType::QuadArrow, 430, 180, 160, 110);
modifiedArrow->set_Name(u"ModifiedQuadArrow");

slide->get_Shapes()->AddAutoShape(ShapeType::Pie, 95, 330, 130, 130);
auto modifiedPie = slide->get_Shapes()->AddAutoShape(ShapeType::Pie, 445, 330, 130, 130);
modifiedPie->set_Name(u"ModifiedPie");

auto shapesToAdjust = MakeArray<SharedPtr<IGeometryShape>>({modifiedRoundedRectangle, modifiedArrow, modifiedPie});

for (auto shape : shapesToAdjust)
{
    auto adjustments = shape->get_Adjustments();
    for (auto adjustmentIndex = 0; adjustmentIndex < adjustments->get_Count(); ++adjustmentIndex)
    {
        auto adjustment = adjustments->idx_get(adjustmentIndex);
        Console::WriteLine(shape->get_Name() + u" / " + adjustment->get_Name() + u": " + ObjectExt::ToString(adjustment->get_Type()));

        switch (adjustment->get_Type())
        {
            case ShapeAdjustmentType::CornerSize:
                adjustment->set_RawValue(5000);
                break;
            case ShapeAdjustmentType::ArrowTailThickness:
                adjustment->set_RawValue(25000);
                break;
            case ShapeAdjustmentType::ArrowheadLength:
                adjustment->set_RawValue(30000);
                break;
            case ShapeAdjustmentType::ArrowheadWidth:
                adjustment->set_RawValue(40000);
                break;
            case ShapeAdjustmentType::StartAngle:
                adjustment->set_AngleValue(30);
                break;
            case ShapeAdjustmentType::EndAngle:
                adjustment->set_AngleValue(300);
                break;
            case ShapeAdjustmentType::Custom:
                Console::WriteLine(u"Custom adjustment '" + adjustment->get_Name() + u"' was not changed.");
                break;
        }
    }
}

presentation->Save(u"preset-shape-adjustments.pptx", SaveFormat::Pptx);
presentation->Dispose();
```

Checking the semantic type before changing a value makes the code explicit about its intent and avoids assuming that a particular collection index has the same meaning across different preset shapes.

## **Align Shapes**

The [SlideUtil::AlignShapes](https://reference.aspose.com/slides/cpp/aspose.slides.util/slideutil/alignshapes/) overloads align either all shapes or selected collection indexes. [ShapesAlignmentType](https://reference.aspose.com/slides/cpp/aspose.slides/shapesalignmenttype/) specifies the edge, center line, or distribution mode. Set `alignToSlide` to `true` to use the slide edges; set it to `false` to align the selected shapes relative to one another.

The example uses [IShapeCollection::IndexOf](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/indexof/) to get the current indexes of three shapes just before calling [SlideUtil::AlignShapes](https://reference.aspose.com/slides/cpp/aspose.slides.util/slideutil/alignshapes/). With `AlignTop` selected and `alignToSlide` set to `true`, all three shapes line up along the top edge of the slide.

```cpp
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <DOM/ShapesAlignmentType.h>
#include <Export/SaveFormat.h>
#include <Util/SlideUtil.h>
#include <system/array.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace Aspose::Slides::Util;
using namespace System;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto firstShape = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 60, 80, 120, 50);
auto secondShape = slide->get_Shapes()->AddAutoShape(ShapeType::Ellipse, 240, 160, 120, 50);
auto thirdShape = slide->get_Shapes()->AddAutoShape(ShapeType::Triangle, 420, 240, 120, 50);
firstShape->set_Name(u"FirstAlignedShape");
secondShape->set_Name(u"SecondAlignedShape");
thirdShape->set_Name(u"ThirdAlignedShape");

auto shapeIndexes = MakeArray<int32_t>({slide->get_Shapes()->IndexOf(firstShape), slide->get_Shapes()->IndexOf(secondShape), slide->get_Shapes()->IndexOf(thirdShape)});

SlideUtil::AlignShapes(ShapesAlignmentType::AlignTop, true, slide, shapeIndexes);
presentation->Save(u"aligned-shapes.pptx", SaveFormat::Pptx);
presentation->Dispose();
```

Alignment changes positions, not z-order. Relative alignment normally needs at least two shapes, while horizontal or vertical distribution needs enough shapes to define spacing. Recompute indexes if you modify the collection before calling the method.

## **Flip a Shape**

The [ShapeFrame](https://reference.aspose.com/slides/cpp/aspose.slides/shapeframe/) class stores position, size, horizontal and vertical flip settings, and rotation. Its `FlipH` and `FlipV` values use [NullableBool](https://reference.aspose.com/slides/cpp/aspose.slides/nullablebool/): `True` enables the flip, `False` disables it, and `NotDefined` preserves the unspecified/default state.

The input presentation below contains one unflipped shape.

![The shape before flipping](shape_to_be_flipped.png)

Assigning a new [Frame](https://reference.aspose.com/slides/cpp/aspose.slides/ishape/set_frame/) replaces the entire frame. To preserve the shape's position, size, and rotation, the example copies those values from the current frame and sets both [FlipH](https://reference.aspose.com/slides/cpp/aspose.slides/ishapeframe/get_fliph/) and [FlipV](https://reference.aspose.com/slides/cpp/aspose.slides/ishapeframe/get_flipv/) to `NullableBool::True`.

```cpp
#include <DOM/IShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/NullableBool.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeFrame.h>
#include <Export/SaveFormat.h>
#include <system/console.h>
#include <system/string.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>(u"sample.pptx");
auto slide = presentation->get_Slide(0);
if (slide->get_Shapes()->get_Count() == 0)
{
    Console::WriteLine(u"Slide 1 does not contain a shape to flip.");
    presentation->Dispose();
    return;
}

auto shape = slide->get_Shape(0);
auto frame = shape->get_Frame();

Console::WriteLine(String::Format(u"Horizontal flip before change: {0}", frame->get_FlipH()));
Console::WriteLine(String::Format(u"Vertical flip before change: {0}", frame->get_FlipV()));

shape->set_Frame(MakeObject<ShapeFrame>(frame->get_X(), frame->get_Y(), frame->get_Width(), frame->get_Height(), NullableBool::True, NullableBool::True, frame->get_Rotation()));

presentation->Save(u"flipped-shape.pptx", SaveFormat::Pptx);
presentation->Dispose();
```

The saved shape is mirrored horizontally and vertically while keeping its position, size, and rotation.

![The shape after flipping](flipped_shape.png)

## **FAQ**

**Can I use a fixed index to identify a preset shape adjustment?**

Only after validating the exact preset and collection layout. Prefer iterating through `IGeometryShape::get_Adjustments` and checking `IAdjustValue::get_Type`; use `IAdjustValue::get_Name` as additional information when the same semantic type appears more than once.

**How do I flip a shape along just one axis?**

Set the flip flag for that axis to `NullableBool::True` and copy the other flag from the current frame. For example, to mirror a shape horizontally, keep the original `get_FlipV` value.
