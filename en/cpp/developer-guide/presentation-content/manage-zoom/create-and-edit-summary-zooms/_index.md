---
title: Create and Edit Summary Zooms in C++
linktitle: Summary Zooms
type: docs
weight: 30
url: /cpp/create-and-edit-summary-zooms/
keywords:
- summary zoom
- summary zoom frame
- PowerPoint navigation
- summary zoom entry
- C++
- Aspose.Slides
description: "Create a summary zoom, add or remove entries, find an entry by target section, and format its preview with Aspose.Slides for C++."
---

## **Overview**

A summary zoom provides an overview of presentation sections. During a slide show, you can use it to jump to a section, skip ahead, or revisit a topic without following the slide order.

![Selecting sections for a summary zoom](sumzoomsel.png)

For summary zoom objects, Aspose.Slides provides the [ISummaryZoomFrame](https://reference.aspose.com/slides/cpp/aspose.slides/isummaryzoomframe/), [ISummaryZoomSection](https://reference.aspose.com/slides/cpp/aspose.slides/isummaryzoomsection/), and [ISummaryZoomSectionCollection](https://reference.aspose.com/slides/cpp/aspose.slides/isummaryzoomsectioncollection/) interfaces and methods on the [IShapeCollection](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/) interface.

## **Create a Summary Zoom**

Use [IShapeCollection::AddSummaryZoomFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addsummaryzoomframe/) to create an overview of the presentation's sections. This example creates four sections with distinct slide backgrounds and adds a summary zoom to the first slide. The frame's position and dimensions are specified in points, and the resulting overview is saved in a PPTX presentation.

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
#include <DOM/Zoom/ISummaryZoomFrame.h>
#include <DOM/Zoom/ISummaryZoomSection.h>
#include <DOM/Zoom/ISummaryZoomSectionCollection.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
auto overviewSlide = presentation->get_Slide(0);

auto slide = presentation->get_Slides()->AddEmptySlide(overviewSlide->get_LayoutSlide());
slide->get_Background()->get_FillFormat()->set_FillType(FillType::Solid);
slide->get_Background()->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_Brown());
slide->get_Background()->set_Type(BackgroundType::OwnBackground);

presentation->get_Sections()->AddSection(u"Section 1", slide);

slide = presentation->get_Slides()->AddEmptySlide(overviewSlide->get_LayoutSlide());
slide->get_Background()->get_FillFormat()->set_FillType(FillType::Solid);
slide->get_Background()->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_Aqua());
slide->get_Background()->set_Type(BackgroundType::OwnBackground);

presentation->get_Sections()->AddSection(u"Section 2", slide);

slide = presentation->get_Slides()->AddEmptySlide(overviewSlide->get_LayoutSlide());
slide->get_Background()->get_FillFormat()->set_FillType(FillType::Solid);
slide->get_Background()->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_Chartreuse());
slide->get_Background()->set_Type(BackgroundType::OwnBackground);

presentation->get_Sections()->AddSection(u"Section 3", slide);

slide = presentation->get_Slides()->AddEmptySlide(overviewSlide->get_LayoutSlide());
slide->get_Background()->get_FillFormat()->set_FillType(FillType::Solid);
slide->get_Background()->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_DarkGreen());
slide->get_Background()->set_Type(BackgroundType::OwnBackground);

presentation->get_Sections()->AddSection(u"Section 4", slide);

auto summaryZoomFrame = overviewSlide->get_Shapes()->AddSummaryZoomFrame(150, 50, 300, 200);

presentation->Save(u"presentation.pptx", SaveFormat::Pptx);
```

## **Add and Remove a Summary Zoom Section**

A summary zoom stores its [ISummaryZoomSection](https://reference.aspose.com/slides/cpp/aspose.slides/isummaryzoomsection/) objects in [ISummaryZoomFrame::get_SummaryZoomCollection](https://reference.aspose.com/slides/cpp/aspose.slides/isummaryzoomframe/get_summaryzoomcollection/). This example creates an overview of two sections, adds a third section using [ISummaryZoomSectionCollection::AddSummaryZoomSection](https://reference.aspose.com/slides/cpp/aspose.slides/isummaryzoomsectioncollection/addsummaryzoomsection/), and removes the first section's entry using [ISummaryZoomSectionCollection::RemoveSummaryZoomSection](https://reference.aspose.com/slides/cpp/aspose.slides/isummaryzoomsectioncollection/removesummaryzoomsection/). Removing the entry leaves the presentation section and its slides intact.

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
#include <DOM/Zoom/ISummaryZoomFrame.h>
#include <DOM/Zoom/ISummaryZoomSection.h>
#include <DOM/Zoom/ISummaryZoomSectionCollection.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
auto overviewSlide = presentation->get_Slide(0);

auto slide = presentation->get_Slides()->AddEmptySlide(overviewSlide->get_LayoutSlide());
slide->get_Background()->get_FillFormat()->set_FillType(FillType::Solid);
slide->get_Background()->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_Brown());
slide->get_Background()->set_Type(BackgroundType::OwnBackground);

auto firstSection = presentation->get_Sections()->AddSection(u"Section 1", slide);

slide = presentation->get_Slides()->AddEmptySlide(overviewSlide->get_LayoutSlide());
slide->get_Background()->get_FillFormat()->set_FillType(FillType::Solid);
slide->get_Background()->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_Aqua());
slide->get_Background()->set_Type(BackgroundType::OwnBackground);

presentation->get_Sections()->AddSection(u"Section 2", slide);

auto summaryZoomFrame = overviewSlide->get_Shapes()->AddSummaryZoomFrame(150, 50, 300, 200);

slide = presentation->get_Slides()->AddEmptySlide(overviewSlide->get_LayoutSlide());
slide->get_Background()->get_FillFormat()->set_FillType(FillType::Solid);
slide->get_Background()->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_Chartreuse());
slide->get_Background()->set_Type(BackgroundType::OwnBackground);

auto thirdSection = presentation->get_Sections()->AddSection(u"Section 3", slide);

summaryZoomFrame->get_SummaryZoomCollection()->AddSummaryZoomSection(thirdSection);

summaryZoomFrame->get_SummaryZoomCollection()->RemoveSummaryZoomSection(firstSection);

presentation->Save(u"presentation.pptx", SaveFormat::Pptx);
```

## **Find a Summary Zoom Entry by Target Section**

This example opens `input.pptx`, a presentation with several sections and one summary zoom on the first slide. It finds the section whose [ISection::get_Name](https://reference.aspose.com/slides/cpp/aspose.slides/isection/get_name/) is “Results” and checks that the name is unique. It then gives that section's preview a red, 4-point border and saves the presentation as `updated.pptx`.

[ISummaryZoomSectionCollection::GetSummarySection](https://reference.aspose.com/slides/cpp/aspose.slides/isummaryzoomsectioncollection/getsummarysection/) matches the target by its [ISection::get_SectionId](https://reference.aspose.com/slides/cpp/aspose.slides/isection/get_sectionid/) regardless of its position in either collection. A section can exist in the presentation but have no entry in the selected summary zoom. In that case, the method returns `nullptr` and leaves the collection unchanged.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISection.h>
#include <DOM/ISectionCollection.h>
#include <DOM/Zoom/ISummaryZoomFrame.h>
#include <DOM/Zoom/ISummaryZoomSectionCollection.h>
#include <DOM/Zoom/ISummaryZoomSection.h>
#include <DOM/ILineFormat.h>
#include <DOM/ILineFillFormat.h>
#include <DOM/IColorFormat.h>
#include <DOM/FillType.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>
#include <system/console.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>(u"input.pptx");

System::SharedPtr<ISection> targetSection;
auto sectionCount = 0;
for (auto section : presentation->get_Sections())
{
    if (section->get_Name() == u"Results")
    {
        targetSection = section;
        ++sectionCount;
    }
}
if (sectionCount != 1)
{
    System::Console::WriteLine(u"Expected one section named 'Results'. Found {0}.", sectionCount);
    return;
}

System::SharedPtr<ISummaryZoomFrame> summaryFrame;
auto frameCount = 0;
for (auto shape : presentation->get_Slide(0)->get_Shapes())
{
    auto frame = System::DynamicCast<ISummaryZoomFrame>(shape);
    if (frame)
    {
        summaryFrame = frame;
        ++frameCount;
    }
}
if (frameCount != 1)
{
    System::Console::WriteLine(u"Expected one summary zoom on the first slide. Found {0}.", frameCount);
    return;
}

auto entry = summaryFrame->get_SummaryZoomCollection()->GetSummarySection(targetSection);
if (!entry)
{
    System::Console::WriteLine(u"The 'Results' section is missing from this summary zoom.");
    return;
}

auto lineFormat = entry->get_LineFormat();
lineFormat->get_FillFormat()->set_FillType(FillType::Solid);
lineFormat->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_Red());
lineFormat->set_Width(4);

presentation->Save(u"updated.pptx", SaveFormat::Pptx);
```

## **Format Summary Zoom Sections**

This example formats the first entry in [ISummaryZoomFrame::get_SummaryZoomCollection](https://reference.aspose.com/slides/cpp/aspose.slides/isummaryzoomframe/get_summaryzoomcollection/), using the zero-based index `0`. It requires a local image for [IZoomObject::set_ZoomImage](https://reference.aspose.com/slides/cpp/aspose.slides/izoomobject/set_zoomimage/), applies a 1.5-point, dash-dot black border, and sets [IZoomObject::set_TransitionDuration](https://reference.aspose.com/slides/cpp/aspose.slides/izoomobject/set_transitionduration/) to 1.5 seconds. Setting [IZoomObject::set_ReturnToParent](https://reference.aspose.com/slides/cpp/aspose.slides/izoomobject/set_returntoparent/) to `false` disables the automatic return to the summary slide for this entry.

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
#include <DOM/ILineFormat.h>
#include <DOM/ILineFillFormat.h>
#include <DOM/LineDashStyle.h>
#include <DOM/Zoom/ISummaryZoomFrame.h>
#include <DOM/Zoom/ISummaryZoomSection.h>
#include <DOM/Zoom/ISummaryZoomSectionCollection.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
auto overviewSlide = presentation->get_Slide(0);

auto slide = presentation->get_Slides()->AddEmptySlide(overviewSlide->get_LayoutSlide());
slide->get_Background()->get_FillFormat()->set_FillType(FillType::Solid);
slide->get_Background()->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_Brown());
slide->get_Background()->set_Type(BackgroundType::OwnBackground);

presentation->get_Sections()->AddSection(u"Section 1", slide);

slide = presentation->get_Slides()->AddEmptySlide(overviewSlide->get_LayoutSlide());
slide->get_Background()->get_FillFormat()->set_FillType(FillType::Solid);
slide->get_Background()->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_Aqua());
slide->get_Background()->set_Type(BackgroundType::OwnBackground);

presentation->get_Sections()->AddSection(u"Section 2", slide);

auto summaryZoomFrame = overviewSlide->get_Shapes()->AddSummaryZoomFrame(150, 50, 300, 200);

auto summarySection = summaryZoomFrame->get_SummaryZoomCollection()->idx_get(0);

auto image = Images::FromFile(u"image.png");
auto previewImage = presentation->get_Images()->AddImage(image);
image->Dispose();

summarySection->set_ZoomImage(previewImage);
summarySection->set_ReturnToParent(false);

summarySection->get_LineFormat()->get_FillFormat()->set_FillType(FillType::Solid);
summarySection->get_LineFormat()->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_Black());
summarySection->get_LineFormat()->set_DashStyle(LineDashStyle::DashDot);
summarySection->get_LineFormat()->set_Width(1.5f);

summarySection->set_TransitionDuration(1.5f);

presentation->Save(u"presentation.pptx", SaveFormat::Pptx);
```
## **FAQ**

**How do I return to the summary slide after presenting a section?**

Set [IZoomObject::set_ReturnToParent](https://reference.aspose.com/slides/cpp/aspose.slides/izoomobject/set_returntoparent/) to `true` to return to the originating slide after the target content is shown.

**How do I change the transition duration?**

Set [IZoomObject::set_TransitionDuration](https://reference.aspose.com/slides/cpp/aspose.slides/izoomobject/set_transitionduration/) to control the transition duration in seconds.

**Are there limits on how many zoom objects a presentation can contain?**

There is no hard API limit documented. Practical limits depend on overall presentation complexity and the viewer's performance. You can add many zoom frames, but consider file size and rendering time.
