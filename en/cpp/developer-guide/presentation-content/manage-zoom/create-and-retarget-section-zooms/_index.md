---
title: Create and Retarget Section Zooms in C++
linktitle: Section Zooms
type: docs
weight: 20
url: /cpp/create-and-retarget-section-zooms/
keywords:
- section zoom
- section zoom frame
- PowerPoint navigation
- target section
- C++
- Aspose.Slides
description: "Create section zooms, change their target sections, and customize previews, borders, and transitions with Aspose.Slides for C++."
---

## **Overview**

A section zoom links to a section in your presentation. Use it to revisit a topic or show how different parts of the presentation connect.

![Selecting a section for a section zoom](seczoomsel.png)

For section zoom objects, Aspose.Slides provides the [ISectionZoomFrame](https://reference.aspose.com/slides/cpp/aspose.slides/isectionzoomframe/) interface and methods on the [IShapeCollection](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/) interface.

## **Create Section Zoom Frames**

Create a section with [ISectionCollection::AddSection](https://reference.aspose.com/slides/cpp/aspose.slides/isectioncollection/addsection/), then pass the returned section to [IShapeCollection::AddSectionZoomFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addsectionzoomframe/). This example places a section zoom on the first slide and links it to a section beginning with a colored slide. The frame's position and dimensions are specified in points, and the presentation is saved as PPTX.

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
#include <DOM/ISection.h>
#include <DOM/ISectionCollection.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
auto overviewSlide = presentation->get_Slide(0);

auto slide = presentation->get_Slides()->AddEmptySlide(overviewSlide->get_LayoutSlide());
slide->get_Background()->get_FillFormat()->set_FillType(FillType::Solid);
slide->get_Background()->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_YellowGreen());
slide->get_Background()->set_Type(BackgroundType::OwnBackground);

auto section = presentation->get_Sections()->AddSection(u"Section 1", slide);
auto sectionZoomFrame = overviewSlide->get_Shapes()->AddSectionZoomFrame(20, 20, 300, 200, section);

presentation->Save(u"presentation.pptx", SaveFormat::Pptx);
```

## **Create Section Zoom Frames with Custom Images**

The image overload of [IShapeCollection::AddSectionZoomFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addsectionzoomframe/) lets you display a custom preview without changing the destination section. This example requires a local image, which is loaded with [Images::FromFile](https://reference.aspose.com/slides/cpp/aspose.slides/images/fromfile/) and added through [IImageCollection::AddImage](https://reference.aspose.com/slides/cpp/aspose.slides/iimagecollection/addimage/). The saved presentation contains a section zoom on the first slide linked to the newly created section.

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
#include <DOM/ISection.h>
#include <DOM/ISectionCollection.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
auto overviewSlide = presentation->get_Slide(0);

auto slide = presentation->get_Slides()->AddEmptySlide(overviewSlide->get_LayoutSlide());
slide->get_Background()->get_FillFormat()->set_FillType(FillType::Solid);
slide->get_Background()->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_YellowGreen());
slide->get_Background()->set_Type(BackgroundType::OwnBackground);

auto image = Images::FromFile(u"image.png");
auto previewImage = presentation->get_Images()->AddImage(image);
image->Dispose();

auto section = presentation->get_Sections()->AddSection(u"Section 1", slide);
auto sectionZoomFrame = overviewSlide->get_Shapes()->AddSectionZoomFrame(20, 20, 300, 200, section, previewImage);

presentation->Save(u"presentation.pptx", SaveFormat::Pptx);
```

## **Change a Section Zoom's Target Section**

Use [ISectionZoomFrame::set_TargetSection](https://reference.aspose.com/slides/cpp/aspose.slides/isectionzoomframe/set_targetsection/) to redirect an existing section zoom without recreating it. Choose a populated section from the same presentation's [get_Sections](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/get_sections/) collection. Assigning an empty section leaves the current target unchanged, so check [ISection::GetSlidesListOfSection](https://reference.aspose.com/slides/cpp/aspose.slides/isection/getslideslistofsection/) before assigning it. See [Manage Slide Sections](/slides/cpp/slide-section/) for more about sections.

The following example loads `section-zoom.pptx`, which must contain multiple populated sections, an existing section zoom named `Section navigation`, and a section with the unique name `Results`. It searches all slides for the zoom and finds the destination by name rather than by a collection index that can change when sections are reordered. If names are not unique, use [ISection::get_SectionId](https://reference.aspose.com/slides/cpp/aspose.slides/isection/get_sectionid/) to identify the destination instead.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/IShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISection.h>
#include <DOM/ISectionCollection.h>
#include <Export/SaveFormat.h>
#include <DOM/Zoom/ISectionZoomFrame.h>
#include <system/console.h>
#include <DOM/ISectionSlideCollection.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>(u"section-zoom.pptx");

System::SharedPtr<ISectionZoomFrame> zoom;
for (auto slideIndex = 0; slideIndex < presentation->get_Slides()->get_Count() && !zoom; ++slideIndex)
{
    auto slide = presentation->get_Slide(slideIndex);
    for (auto shapeIndex = 0; shapeIndex < slide->get_Shapes()->get_Count(); ++shapeIndex)
    {
        auto candidate = System::DynamicCast<ISectionZoomFrame>(slide->get_Shape(shapeIndex));
        if (candidate && candidate->get_Name() == u"Section navigation")
        {
            zoom = candidate;
            break;
        }
    }
}

System::SharedPtr<ISection> targetSection;
for (auto sectionIndex = 0; sectionIndex < presentation->get_Sections()->get_Count(); ++sectionIndex)
{
    auto section = presentation->get_Sections()->idx_get(sectionIndex);
    if (section->get_Name() == u"Results")
    {
        targetSection = section;
        break;
    }
}

if (!zoom || !targetSection)
{
    System::Console::WriteLine(u"The section zoom or destination section was not found.");
}
else if (targetSection->GetSlidesListOfSection()->get_Count() == 0)
{
    System::Console::WriteLine(u"The destination section is empty.");
}
else
{
    auto currentSection = zoom->get_TargetSection();
    if (currentSection)
    {
        System::Console::WriteLine(u"Current section: " + currentSection->get_Name());
    }
    zoom->set_TargetSection(targetSection);
    presentation->Save(u"section-zoom-updated.pptx", SaveFormat::Pptx);
}

```

## **Format Section Zoom Frames**

This example moves and resizes a section zoom to 100 by 75 points, assigns a local image through [IZoomObject::set_ZoomImage](https://reference.aspose.com/slides/cpp/aspose.slides/izoomobject/set_zoomimage/), and applies a 2.5-point, dash-dot brown border. It enables [IZoomObject::set_ReturnToParent](https://reference.aspose.com/slides/cpp/aspose.slides/izoomobject/set_returntoparent/) to return to the originating slide after the section, disables [IZoomObject::set_ShowBackground](https://reference.aspose.com/slides/cpp/aspose.slides/izoomobject/set_showbackground/), and sets [IZoomObject::set_TransitionDuration](https://reference.aspose.com/slides/cpp/aspose.slides/izoomobject/set_transitionduration/) to 1.5 seconds. A local image is required for the custom preview.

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
#include <DOM/ISection.h>
#include <DOM/ISectionCollection.h>
#include <DOM/Zoom/ISectionZoomFrame.h>
#include <DOM/ILineFormat.h>
#include <DOM/ILineFillFormat.h>
#include <DOM/LineDashStyle.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
auto overviewSlide = presentation->get_Slide(0);

auto slide = presentation->get_Slides()->AddEmptySlide(overviewSlide->get_LayoutSlide());
slide->get_Background()->get_FillFormat()->set_FillType(FillType::Solid);
slide->get_Background()->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_YellowGreen());
slide->get_Background()->set_Type(BackgroundType::OwnBackground);

auto section = presentation->get_Sections()->AddSection(u"Section 1", slide);

auto sectionZoomFrame = overviewSlide->get_Shapes()->AddSectionZoomFrame(20, 20, 300, 200, section);
sectionZoomFrame->set_X(100);
sectionZoomFrame->set_Y(300);
sectionZoomFrame->set_Width(100);
sectionZoomFrame->set_Height(75);

auto image = Images::FromFile(u"image.png");
auto previewImage = presentation->get_Images()->AddImage(image);
image->Dispose();

sectionZoomFrame->set_ZoomImage(previewImage);

sectionZoomFrame->set_ReturnToParent(true);
sectionZoomFrame->set_ShowBackground(false);

sectionZoomFrame->get_LineFormat()->get_FillFormat()->set_FillType(FillType::Solid);
sectionZoomFrame->get_LineFormat()->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_Brown());
sectionZoomFrame->get_LineFormat()->set_DashStyle(LineDashStyle::DashDot);
sectionZoomFrame->get_LineFormat()->set_Width(2.5f);

sectionZoomFrame->set_TransitionDuration(1.5f);

presentation->Save(u"presentation.pptx", SaveFormat::Pptx);
```
## **FAQ**

**How do I return to the original slide after presenting a section?**

Set [IZoomObject::set_ReturnToParent](https://reference.aspose.com/slides/cpp/aspose.slides/izoomobject/set_returntoparent/) to `true` to return to the originating slide after the target content is shown.

**How do I change the transition duration?**

Set [IZoomObject::set_TransitionDuration](https://reference.aspose.com/slides/cpp/aspose.slides/izoomobject/set_transitionduration/) to control the transition duration in seconds.

**Are there limits on how many zoom objects a presentation can contain?**

There is no hard API limit documented. Practical limits depend on overall presentation complexity and the viewer's performance. You can add many zoom frames, but consider file size and rendering time.
