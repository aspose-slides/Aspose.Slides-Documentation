---
title: Convert PowerPoint to HTML and Configure Export Options in C++
linktitle: HTML Conversion and Export Options
type: docs
weight: 10
url: /cpp/html-export-options/
keywords:
- PowerPoint to HTML
- PPT to HTML
- PPTX to HTML
- HTML export options
- selected slides
- responsive HTML
- SVG
- speaker notes
- comments
- image quality
- PowerPoint
- presentation
- C++
- Aspose.Slides
description: "Convert PowerPoint presentations or selected slides to HTML in C++. Configure responsive layouts, SVG, speaker notes, comments, image quality, and cropping."
---

## **Overview**

Aspose.Slides for C++ can save PowerPoint presentations as HTML without Microsoft PowerPoint. Load the file into a [Presentation](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/) object and call [Save](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/save/) with [SaveFormat::Html](https://reference.aspose.com/slides/cpp/aspose.slides.export/saveformat/). Use [HtmlOptions](https://reference.aspose.com/slides/cpp/aspose.slides.export/htmloptions/) when you need to control the exported layout, fonts, images, notes, comments, SVG output, or linked resources.

This guide covers the following tasks.

- Export a whole presentation or selected slides.
- Generate fixed-layout, responsive, or SVG-based HTML.
- Include speaker notes and comments.
- Control image quality and cropped image data.

To customize CSS, embed fonts, or save images and media separately, see [Manage HTML Export Resources in C++](/slides/cpp/html-export-resources/).

## **Convert a Presentation to HTML**

To export a presentation to HTML, load it with [Presentation](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/) and save it with [SaveFormat::Html](https://reference.aspose.com/slides/cpp/aspose.slides.export/saveformat/).

```cpp
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>(u"presentation.pptx");

presentation->Save(u"presentation.html", SaveFormat::Html);

presentation->Dispose();
```

This example writes one HTML file. Calling [Dispose](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/dispose/) releases the presentation’s file handles and rendering resources after export.

## **Use HtmlOptions**

[HtmlOptions](https://reference.aspose.com/slides/cpp/aspose.slides.export/htmloptions/) is the main configuration class for HTML export. Common settings include:

- [set_SlidesLayoutOptions](https://reference.aspose.com/slides/cpp/aspose.slides.export/htmloptions/set_slideslayoutoptions/): adds notes, comments, handouts, or other layout information.
- [set_HtmlFormatter](https://reference.aspose.com/slides/cpp/aspose.slides.export/htmloptions/set_htmlformatter/): changes the HTML document structure or delegates formatting to a controller.
- [set_SlideImageFormat](https://reference.aspose.com/slides/cpp/aspose.slides.export/htmloptions/set_slideimageformat/): changes how slides are represented, for example as SVG.
- [set_PicturesCompression](https://reference.aspose.com/slides/cpp/aspose.slides.export/htmloptions/set_picturescompression/): controls image DPI and output size.
- [set_DeletePicturesCroppedAreas](https://reference.aspose.com/slides/cpp/aspose.slides.export/htmloptions/set_deletepicturescroppedareas/): keeps or removes cropped image data.
- [set_SvgResponsiveLayout](https://reference.aspose.com/slides/cpp/aspose.slides.export/htmloptions/set_svgresponsivelayout/): makes exported SVG content adapt to its container.
- [set_ShowHiddenSlides](https://reference.aspose.com/slides/cpp/aspose.slides.export/htmloptions/set_showhiddenslides/): includes hidden slides when required.

You can combine these settings in a single HTML export.

## **Convert Selected Slides to HTML**

The [Presentation::Save](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/save/) overload accepts slide numbers starting at 1. The loop adds 1 to each zero-based index and saves each slide to a separate HTML file.

```cpp
#include <DOM/ISlideCollection.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>(u"presentation.pptx");

auto slideCount = presentation->get_Slides()->get_Count();

for (auto slideIndex = 0; slideIndex < slideCount; slideIndex++)
{
    auto slideNumber = slideIndex + 1;
    auto slideNumbers = System::MakeArray<int>({ slideNumber });
    auto htmlFileName = System::String::Format(u"slide-{0}.html", slideNumber);

    presentation->Save(htmlFileName, slideNumbers, SaveFormat::Html);
}

presentation->Dispose();
```

Use this pattern when a website or application needs one HTML page per slide. If each slide should have the same layout, create one [HtmlOptions](https://reference.aspose.com/slides/cpp/aspose.slides.export/htmloptions/) instance and pass it to each [Save](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/save/) call.

## **Create Responsive HTML**

[ResponsiveHtmlController](https://reference.aspose.com/slides/cpp/aspose.slides.export/responsivehtmlcontroller/) works with [HtmlFormatter](https://reference.aspose.com/slides/cpp/aspose.slides.export/htmlformatter/) to make the exported page adapt to the width of the browser window.

```cpp
#include <DOM/Presentation.h>
#include <Export/HtmlFormatter.h>
#include <Export/HtmlOptions.h>
#include <Export/ResponsiveHtmlController.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>(u"presentation.pptx");

auto controller = System::MakeObject<ResponsiveHtmlController>();
auto formatter = HtmlFormatter::CreateCustomFormatter(controller);

auto htmlOptions = System::MakeObject<HtmlOptions>();
htmlOptions->set_HtmlFormatter(formatter);

presentation->Save(u"presentation-responsive.html", SaveFormat::Html, htmlOptions);

presentation->Dispose();
```

To make SVG slide content scale with its container, call [set_SvgResponsiveLayout](https://reference.aspose.com/slides/cpp/aspose.slides.export/htmloptions/set_svgresponsivelayout/) with `true` on [HtmlOptions](https://reference.aspose.com/slides/cpp/aspose.slides.export/htmloptions/).

```cpp
#include <DOM/Presentation.h>
#include <Export/HtmlOptions.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>(u"presentation.pptx");

auto htmlOptions = System::MakeObject<HtmlOptions>();
htmlOptions->set_SvgResponsiveLayout(true);

presentation->Save(u"presentation-svg-responsive.html", SaveFormat::Html, htmlOptions);

presentation->Dispose();
```

## **Include Speaker Notes and Comments**

Use [NotesCommentsLayoutingOptions](https://reference.aspose.com/slides/cpp/aspose.slides.export/notescommentslayoutingoptions/) through [set_SlidesLayoutOptions](https://reference.aspose.com/slides/cpp/aspose.slides.export/htmloptions/set_slideslayoutoptions/) to include speaker notes or comments. Notes and comments are hidden by default unless you choose their positions.

The source slide has speaker notes.

![Slide with speaker notes in PowerPoint](slide_with_notes.png)

Calling [set_NotesPosition](https://reference.aspose.com/slides/cpp/aspose.slides.export/notescommentslayoutingoptions/set_notesposition/) with [NotesPositions::BottomFull](https://reference.aspose.com/slides/cpp/aspose.slides.export/notespositions/) places the full speaker notes below each slide.

```cpp
#include <DOM/Presentation.h>
#include <Export/HtmlOptions.h>
#include <Export/NotesCommentsLayoutingOptions.h>
#include <Export/NotesPositions.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>(u"presentation.pptx");

auto layoutOptions = System::MakeObject<NotesCommentsLayoutingOptions>();
layoutOptions->set_NotesPosition(NotesPositions::BottomFull);

auto htmlOptions = System::MakeObject<HtmlOptions>();
htmlOptions->set_SlidesLayoutOptions(layoutOptions);

presentation->Save(u"presentation-with-notes.html", SaveFormat::Html, htmlOptions);

presentation->Dispose();
```

The notes appear beneath the slide in the exported HTML.

![HTML output with the slide and speaker notes](HTML_with_notes.png)

To export comments, call [set_CommentsPosition](https://reference.aspose.com/slides/cpp/aspose.slides.export/notescommentslayoutingoptions/set_commentsposition/), for example with [CommentsPositions::Right](https://reference.aspose.com/slides/cpp/aspose.slides.export/commentspositions/) or [CommentsPositions::Bottom](https://reference.aspose.com/slides/cpp/aspose.slides.export/commentspositions/). If you need only comments, omit [set_NotesPosition](https://reference.aspose.com/slides/cpp/aspose.slides.export/notescommentslayoutingoptions/set_notesposition/). If you need both notes and comments, call both methods.

## **Control Image Quality and Cropped Areas**

HTML export can compress slide images to reduce output size. Call [set_PicturesCompression](https://reference.aspose.com/slides/cpp/aspose.slides.export/htmloptions/set_picturescompression/) with a value from [PicturesCompression](https://reference.aspose.com/slides/cpp/aspose.slides.export/picturescompression/) when you need higher image quality.

```cpp
#include <DOM/Presentation.h>
#include <Export/HtmlOptions.h>
#include <Export/PicturesCompression.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>(u"presentation.pptx");

auto htmlOptions = System::MakeObject<HtmlOptions>();
htmlOptions->set_PicturesCompression(PicturesCompression::Dpi150);

presentation->Save(u"presentation-dpi-150.html", SaveFormat::Html, htmlOptions);

presentation->Dispose();
```

HTML export may discard the cropped portions of images. Call [set_DeletePicturesCroppedAreas](https://reference.aspose.com/slides/cpp/aspose.slides.export/htmloptions/set_deletepicturescroppedareas/) with `false` to retain them if users need to inspect or recover them later. Retaining this data can increase the file size.

```cpp
#include <DOM/Presentation.h>
#include <Export/HtmlOptions.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>(u"presentation.pptx");

auto htmlOptions = System::MakeObject<HtmlOptions>();
htmlOptions->set_DeletePicturesCroppedAreas(false);

presentation->Save(u"presentation-with-cropped-areas.html", SaveFormat::Html, htmlOptions);

presentation->Dispose();
```

## **FAQ**

**Are hyperlinks preserved in HTML output?**

Yes. Presentation hyperlinks are exported to HTML and remain clickable when the target URL is valid.

**Can I convert presentations to HTML in parallel?**

Yes. Use a separate [Presentation](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/) instance for each thread. Give each conversion its own streams and output directory. See the [multithreading guidance](/slides/cpp/multithreading/) for details.

**Is a Presentation object thread-safe?**

No. A single [Presentation](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/) instance should be loaded, modified, saved, and disposed on one thread. For parallel work, create an independent instance per thread or process.

**Can I include hidden slides?**

Yes. Call [set_ShowHiddenSlides](https://reference.aspose.com/slides/cpp/aspose.slides.export/htmloptions/set_showhiddenslides/) with `true` on [HtmlOptions](https://reference.aspose.com/slides/cpp/aspose.slides.export/htmloptions/) when hidden slides must be exported.
