---
title: Create and Format Slide Zooms in C++
linktitle: Slide Zooms
type: docs
weight: 10
url: /cpp/create-and-format-slide-zooms/
keywords:
- slide zoom
- slide zoom frame
- PowerPoint navigation
- shape stacking order
- C++
- Aspose.Slides
description: "Create slide zooms, insert them between shapes, replace preview images, and format frames with Aspose.Slides for C++."
---

## **Overview**

A slide zoom is a clickable preview of another slide. Place several previews on an overview slide so you can open related slides in any order during a slide show.

![Selecting slides for a slide zoom](slidezoomsel.png)

For slide zoom objects, Aspose.Slides provides the [ZoomImageType](https://reference.aspose.com/slides/cpp/aspose.slides/zoomimagetype/) enumeration, the [IZoomFrame](https://reference.aspose.com/slides/cpp/aspose.slides/izoomframe/) interface, and methods on the [IShapeCollection](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/) interface.

## **Create Zoom Frames**

Use [IShapeCollection::AddZoomFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addzoomframe/) to place links to individual slides on an overview slide. This example creates two target slides with distinct backgrounds and labels, then adds a preview of each to the first slide and saves the presentation as PPTX. Frame positions and dimensions are specified in points.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/IShapeCollection.h>
#include <Export/SaveFormat.h>
#include <DOM/BackgroundType.h>
#include <DOM/IBackground.h>
#include <DOM/FillType.h>
#include <DOM/IFillFormat.h>
#include <DOM/IColorFormat.h>
#include <drawing/color.h>
#include <DOM/ShapeType.h>
#include <DOM/IAutoShape.h>
#include <DOM/ITextFrame.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
auto overviewSlide = presentation->get_Slide(0);

auto secondSlide = presentation->get_Slides()->AddEmptySlide(overviewSlide->get_LayoutSlide());
auto thirdSlide = presentation->get_Slides()->AddEmptySlide(overviewSlide->get_LayoutSlide());

secondSlide->get_Background()->set_Type(BackgroundType::OwnBackground);
secondSlide->get_Background()->get_FillFormat()->set_FillType(FillType::Solid);
secondSlide->get_Background()->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_Cyan());

auto textBox = secondSlide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 100, 200, 500, 200);
textBox->get_TextFrame()->set_Text(u"Second Slide");

thirdSlide->get_Background()->set_Type(BackgroundType::OwnBackground);
thirdSlide->get_Background()->get_FillFormat()->set_FillType(FillType::Solid);
thirdSlide->get_Background()->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_DarkKhaki());

textBox = thirdSlide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 100, 200, 500, 200);
textBox->get_TextFrame()->set_Text(u"Third Slide");

overviewSlide->get_Shapes()->AddZoomFrame(20, 20, 250, 200, secondSlide);
overviewSlide->get_Shapes()->AddZoomFrame(200, 250, 250, 200, thirdSlide);

presentation->Save(u"presentation.pptx", SaveFormat::Pptx);
```

## **Insert a Slide Zoom Between Shapes**

Use [IShapeCollection::InsertZoomFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/insertzoomframe/) to choose where a slide zoom appears in the stacking order. The first argument is a zero-based index in the navigation slide's shape collection. The last argument identifies the target slide, which must belong to the same presentation.

In this example, the background rectangle starts at index `0` and the circle at index `1`. Inserting the zoom at index `1` shifts every existing shape at or after that position up by one index. The zoom now sits above the rectangle, and the circle at index `2` overlaps only the upper-right corner of the preview.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ShapeType.h>
#include <DOM/IAutoShape.h>
#include <DOM/ITextFrame.h>
#include <DOM/IParagraph.h>
#include <DOM/IPortion.h>
#include <DOM/IPortionFormat.h>
#include <DOM/IFillFormat.h>
#include <DOM/FillType.h>
#include <DOM/IColorFormat.h>
#include <DOM/Zoom/IZoomFrame.h>
#include <drawing/color.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();

auto navigationSlide = presentation->get_Slide(0);
auto targetSlide = presentation->get_Slides()->AddEmptySlide(navigationSlide->get_LayoutSlide());

auto title = targetSlide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 100, 180, 520, 120);
title->get_TextFrame()->set_Text(u"Project details");
title->get_TextFrame()->get_Paragraph(0)->get_Portion(0)->get_PortionFormat()->set_FontHeight(40);

auto shapes = navigationSlide->get_Shapes();
auto background = shapes->AddAutoShape(ShapeType::Rectangle, 70, 45, 580, 440);
background->get_FillFormat()->set_FillType(FillType::Solid);
background->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_MidnightBlue());

auto circle = shapes->AddAutoShape(ShapeType::Ellipse, 565, 60, 64, 64);
circle->get_FillFormat()->set_FillType(FillType::Solid);
circle->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_Gold());

shapes->InsertZoomFrame(1, 120, 85, 480, 360, targetSlide);

presentation->Save(u"slide-zoom.pptx", SaveFormat::Pptx);
```

![Navigation slide with a dark blue rectangle behind the zoom preview and a gold circle over its upper-right corner](insert-slide-zoom.png)

In PowerPoint slide show mode, click the exposed part of the preview to open the target slide.

## **Create Zoom Frames with Custom Images**

Pass a custom image to [IShapeCollection::AddZoomFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addzoomframe/) to replace the target slide's default preview. This example requires a local image, loads it with [Images::FromFile](https://reference.aspose.com/slides/cpp/aspose.slides/images/fromfile/), and adds it to the presentation using [IImageCollection::AddImage](https://reference.aspose.com/slides/cpp/aspose.slides/iimagecollection/addimage/). The resulting frame displays that image while still linking to the second slide.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/IShapeCollection.h>
#include <Export/SaveFormat.h>
#include <DOM/BackgroundType.h>
#include <DOM/IBackground.h>
#include <DOM/FillType.h>
#include <DOM/IFillFormat.h>
#include <DOM/IColorFormat.h>
#include <drawing/color.h>
#include <Util/Images.h>
#include <IImage.h>
#include <DOM/IImageCollection.h>
#include <DOM/ShapeType.h>
#include <DOM/IAutoShape.h>
#include <DOM/ITextFrame.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
auto overviewSlide = presentation->get_Slide(0);

auto slide = presentation->get_Slides()->AddEmptySlide(overviewSlide->get_LayoutSlide());
slide->get_Background()->set_Type(BackgroundType::OwnBackground);
slide->get_Background()->get_FillFormat()->set_FillType(FillType::Solid);
slide->get_Background()->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_Cyan());

auto textBox = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 100, 200, 500, 200);
textBox->get_TextFrame()->set_Text(u"Second Slide");

auto image = Images::FromFile(u"image.png");
auto previewImage = presentation->get_Images()->AddImage(image);
image->Dispose();

overviewSlide->get_Shapes()->AddZoomFrame(20, 20, 300, 200, slide, previewImage);

presentation->Save(u"presentation.pptx", SaveFormat::Pptx);
```

## **Format Zoom Frames**

This example customizes two slide zoom frames. It assigns a local image to the first frame through [IZoomObject::set_ZoomImage](https://reference.aspose.com/slides/cpp/aspose.slides/izoomobject/set_zoomimage/), and gives the second frame a five-point, dash-dot pink border through [IShape::get_LineFormat](https://reference.aspose.com/slides/cpp/aspose.slides/ishape/get_lineformat/). Setting [IZoomObject::set_ShowBackground](https://reference.aspose.com/slides/cpp/aspose.slides/izoomobject/set_showbackground/) to `false` hides the second frame's background. A local image is required for the custom preview. Both frames retain their slide targets in the saved PPTX.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/IShapeCollection.h>
#include <Export/SaveFormat.h>
#include <DOM/BackgroundType.h>
#include <DOM/IBackground.h>
#include <DOM/FillType.h>
#include <DOM/IFillFormat.h>
#include <DOM/IColorFormat.h>
#include <drawing/color.h>
#include <Util/Images.h>
#include <IImage.h>
#include <DOM/IImageCollection.h>
#include <DOM/ShapeType.h>
#include <DOM/IAutoShape.h>
#include <DOM/ITextFrame.h>
#include <DOM/Zoom/IZoomFrame.h>
#include <DOM/ILineFormat.h>
#include <DOM/ILineFillFormat.h>
#include <DOM/LineDashStyle.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
auto overviewSlide = presentation->get_Slide(0);

auto secondSlide = presentation->get_Slides()->AddEmptySlide(overviewSlide->get_LayoutSlide());
auto thirdSlide = presentation->get_Slides()->AddEmptySlide(overviewSlide->get_LayoutSlide());

secondSlide->get_Background()->set_Type(BackgroundType::OwnBackground);
secondSlide->get_Background()->get_FillFormat()->set_FillType(FillType::Solid);
secondSlide->get_Background()->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_Cyan());

auto textBox = secondSlide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 100, 200, 500, 200);
textBox->get_TextFrame()->set_Text(u"Second Slide");

thirdSlide->get_Background()->set_Type(BackgroundType::OwnBackground);
thirdSlide->get_Background()->get_FillFormat()->set_FillType(FillType::Solid);
thirdSlide->get_Background()->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_DarkKhaki());

textBox = thirdSlide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 100, 200, 500, 200);
textBox->get_TextFrame()->set_Text(u"Third Slide");

auto firstZoomFrame = overviewSlide->get_Shapes()->AddZoomFrame(20, 20, 250, 200, secondSlide);
auto secondZoomFrame = overviewSlide->get_Shapes()->AddZoomFrame(200, 250, 250, 200, thirdSlide);

auto image = Images::FromFile(u"image.png");
auto previewImage = presentation->get_Images()->AddImage(image);
image->Dispose();

firstZoomFrame->set_ZoomImage(previewImage);

secondZoomFrame->get_LineFormat()->set_Width(5);
secondZoomFrame->get_LineFormat()->get_FillFormat()->set_FillType(FillType::Solid);
secondZoomFrame->get_LineFormat()->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_HotPink());
secondZoomFrame->get_LineFormat()->set_DashStyle(LineDashStyle::DashDot);

secondZoomFrame->set_ShowBackground(false);

presentation->Save(u"presentation.pptx", SaveFormat::Pptx);
```
## **FAQ**

**How do I return to the overview slide after viewing a slide?**

Set [IZoomObject::set_ReturnToParent](https://reference.aspose.com/slides/cpp/aspose.slides/izoomobject/set_returntoparent/) to `true` to return to the originating slide after the target content is shown.

**How do I change the transition duration?**

Set [IZoomObject::set_TransitionDuration](https://reference.aspose.com/slides/cpp/aspose.slides/izoomobject/set_transitionduration/) to control the transition duration in seconds.

**Are there limits on how many zoom objects a presentation can contain?**

There is no hard API limit documented. Practical limits depend on overall presentation complexity and the viewer's performance. You can add many zoom frames, but consider file size and rendering time.
