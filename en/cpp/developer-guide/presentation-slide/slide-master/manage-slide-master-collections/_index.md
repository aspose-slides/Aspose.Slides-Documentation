---
title: Manage PowerPoint Slide Master Collections in C++
linktitle: Manage Slide Master Collections
type: docs
weight: 20
url: /cpp/manage-slide-master-collections/
keywords:
- slide master
- master slide
- multiple slide masters
- clone slide master
- compare slide masters
- remove unused slide masters
- PowerPoint
- C++
- Aspose.Slides
description: "Use Aspose.Slides for C++ to clone PowerPoint slide masters across presentations, add masters for new sections, compare designs, and remove unused masters."
---

## **Overview**

A presentation can use several slide masters, each with its own [theme](/slides/cpp/presentation-theme/) and [layouts](/slides/cpp/slide-layout/). A slide uses a master through its layout. To give a new section a different design, add a master and choose a layout from that master for the new slides. To edit a shared design, see [Customize Slide Masters](/slides/cpp/customize-slide-masters/).

## **Access Slide Masters**

Use [Presentation::get_Masters](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/get_masters/) to access the [IMasterSlideCollection](https://reference.aspose.com/slides/cpp/aspose.slides/imasterslidecollection/) for a presentation. The examples use [Presentation::get_Master](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/get_master/) with index `0` for the first master. To identify the master used by a particular slide, call [ISlide::get_LayoutSlide](https://reference.aspose.com/slides/cpp/aspose.slides/islide/get_layoutslide/) and then [ILayoutSlide::get_MasterSlide](https://reference.aspose.com/slides/cpp/aspose.slides/ilayoutslide/get_masterslide/).

## **Clone a Slide Master to Another Presentation**

Use [IMasterSlideCollection::AddClone](https://reference.aspose.com/slides/cpp/aspose.slides/imasterslidecollection/addclone/) to copy a master slide into another presentation. This example copies the first master from `source.pptx` into an existing `destination.pptx`. Existing slides keep their original layouts.

```cpp
#include <DOM/IMasterSlideCollection.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;

auto sourcePresentation = MakeObject<Presentation>(u"source.pptx");
auto destinationPresentation = MakeObject<Presentation>(u"destination.pptx");

auto sourceMasterSlide = sourcePresentation->get_Master(0);
auto clonedMasterSlide = destinationPresentation->get_Masters()->AddClone(sourceMasterSlide);

destinationPresentation->Save(u"destination-with-master.pptx", SaveFormat::Pptx);
destinationPresentation->Dispose();
sourcePresentation->Dispose();
```

If you need to clone normal slides together with their master, see [Clone Slides](/slides/cpp/clone-slides/).

## **Add Multiple Slide Masters**

A presentation can contain multiple master slides. This is useful when different sections require different branding, page structure, or theme settings.

![PowerPoint commands for inserting and managing master slides](slide-master_9.jpg)

The following example clones the first master in `presentation.pptx`, gives the clone a different background, and adds a slide that uses the new design. It copies the blank layout to the new master, falling back to the first layout if the original master has no blank layout.

```cpp
#include <DOM/BackgroundType.h>
#include <DOM/FillType.h>
#include <DOM/IBackground.h>
#include <DOM/IColorFormat.h>
#include <DOM/IFillFormat.h>
#include <DOM/IMasterLayoutSlideCollection.h>
#include <DOM/IMasterSlide.h>
#include <DOM/IMasterSlideCollection.h>
#include <DOM/ISlideCollection.h>
#include <DOM/Presentation.h>
#include <DOM/SlideLayoutType.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::Drawing;

auto presentation = MakeObject<Presentation>(u"presentation.pptx");

auto defaultMasterSlide = presentation->get_Master(0);
auto sectionMasterSlide = presentation->get_Masters()->AddClone(defaultMasterSlide);

sectionMasterSlide->get_Background()->set_Type(BackgroundType::OwnBackground);
sectionMasterSlide->get_Background()->get_FillFormat()->set_FillType(FillType::Solid);
sectionMasterSlide->get_Background()->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_LightSteelBlue());

auto sourceBlankLayout = defaultMasterSlide->get_LayoutSlides()->GetByType(SlideLayoutType::Blank);

if (sourceBlankLayout == nullptr)
{
    sourceBlankLayout = defaultMasterSlide->get_LayoutSlide(0);
}

auto sectionBlankLayout = sectionMasterSlide->get_LayoutSlides()->AddClone(sourceBlankLayout);

presentation->get_Slides()->AddEmptySlide(sectionBlankLayout);
presentation->Save(u"presentation-with-multiple-masters.pptx", SaveFormat::Pptx);
presentation->Dispose();
```

## **Compare Slide Masters**

Master slides can be compared with the [Equals](https://reference.aspose.com/slides/cpp/aspose.slides/ibaseslide/equals/) method inherited from [IBaseSlide](https://reference.aspose.com/slides/cpp/aspose.slides/ibaseslide/). The comparison checks structure and static content, such as shapes, text, formatting, animations, and other slide settings. It does not compare unique identifiers, such as slide IDs, or dynamic placeholder values, such as the current date.

The example compares every master in `first.pptx` with every master in `second.pptx`. It prints the zero-based indices of each matching pair. If no masters match, it prints nothing.

```cpp
#include <DOM/IMasterSlide.h>
#include <DOM/IMasterSlideCollection.h>
#include <DOM/Presentation.h>
#include <system/console.h>

using namespace Aspose::Slides;
using namespace System;

auto firstPresentation = MakeObject<Presentation>(u"first.pptx");
auto secondPresentation = MakeObject<Presentation>(u"second.pptx");

auto firstPresentationMasterCount = firstPresentation->get_Masters()->get_Count();
auto secondPresentationMasterCount = secondPresentation->get_Masters()->get_Count();

for (auto firstMasterIndex = 0; firstMasterIndex < firstPresentationMasterCount; firstMasterIndex++)
{
    for (auto secondMasterIndex = 0; secondMasterIndex < secondPresentationMasterCount; secondMasterIndex++)
    {
        auto firstMasterSlide = firstPresentation->get_Master(firstMasterIndex);
        auto secondMasterSlide = secondPresentation->get_Master(secondMasterIndex);
        auto areMasterSlidesEqual = firstMasterSlide->Equals(secondMasterSlide);

        if (areMasterSlidesEqual)
        {
            Console::WriteLine(u"first.pptx master #{0} equals second.pptx master #{1}", firstMasterIndex, secondMasterIndex);
        }
    }
}

secondPresentation->Dispose();
firstPresentation->Dispose();
```

For more information, see [Compare Presentation Slides](/slides/cpp/compare-slides/).

## **Remove Unused Master Slides**

Presentations sometimes contain master slides that are no longer used by any normal slides. Removing unused masters can reduce file size and simplify template maintenance.

Use [MasterSlideCollection::RemoveUnused](https://reference.aspose.com/slides/cpp/aspose.slides/masterslidecollection/removeunused/) to remove unused masters from `presentation.pptx`. Passing `true` for `ignorePreserveField` also removes unused masters marked for preservation. Pass `false` to keep those masters.

```cpp
#include <DOM/IMasterSlideCollection.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>(u"presentation.pptx");

presentation->get_Masters()->RemoveUnused(true);
presentation->Save(u"presentation-clean.pptx", SaveFormat::Pptx);
presentation->Dispose();
```

Alternatively, save a cleaned copy with the low-code [Compress::RemoveUnusedMasterSlides](https://reference.aspose.com/slides/cpp/aspose.slides.lowcode/compress/removeunusedmasterslides/) method.

```cpp
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <LowCode/Compress.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace Aspose::Slides::LowCode;
using namespace System;

auto presentation = MakeObject<Presentation>(u"presentation.pptx");

Compress::RemoveUnusedMasterSlides(presentation);
presentation->Save(u"presentation-clean.pptx", SaveFormat::Pptx);
presentation->Dispose();
```

## **FAQ**

**Can one presentation contain several slide masters?**

Yes. A presentation can contain several slide masters. Use multiple masters when different sections need different designs or branding.

**Can I delete a master slide that is still used?**

No. A master slide that has dependent slides cannot be safely removed directly. First move those slides to layouts under another master, or use an unused-master cleanup method that removes only masters that are not in use.
