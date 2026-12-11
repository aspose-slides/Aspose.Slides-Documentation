---
title: Read and Write PowerPoint Tags in C++
linktitle: Presentation Tags
type: docs
weight: 301
url: /cpp/manage-presentation-tags/
aliases:
- /cpp/managing-tags-and-custom-data/
keywords:
- presentation tags
- slide tags
- shape tags
- key-value metadata
- PowerPoint
- PPTX
- C++
- Aspose.Slides
description: "Write and retrieve named PowerPoint tags on presentations, slides, and shapes with Aspose.Slides for C++. List or remove tags and understand PDF export limitations."
---

## **Overview**

Tags store named string values on a presentation, slide, or shape. For example, a document catalogue can filter presentations by a `COUNTRY` tag, while an application can use a shape tag to identify a customer record. Each object has its own [tag collection](https://reference.aspose.com/slides/cpp/aspose.slides/icustomdata/get_tags/).

## **Add a Tag to a Presentation**

Use the [tag collection setter](https://reference.aspose.com/slides/cpp/aspose.slides/itagcollection/idx_set/) to assign a value to a named tag in the presentation's custom data. The same assignment updates an existing tag. Save the presentation to keep the value for the next time you open it.

```cpp
#include <DOM/ICustomData.h>
#include <DOM/ITagCollection.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();

auto tags = presentation->get_CustomData()->get_Tags();
tags->idx_set(u"COUNTRY", u"Canada");

presentation->Save(u"tagged.pptx", SaveFormat::Pptx);
```

## **Get Values of Tags**

Open `tagged.pptx` and use [ITagCollection::Contains](https://reference.aspose.com/slides/cpp/aspose.slides/itagcollection/contains/) to check whether the presentation has a `COUNTRY` tag before reading its value with the [getter](https://reference.aspose.com/slides/cpp/aspose.slides/itagcollection/idx_get/). The example prints `Canada` for the file created above. It also reads [document keywords](https://reference.aspose.com/slides/cpp/aspose.slides/idocumentproperties/get_keywords/), a separate file-level property that may be empty.

```cpp
#include <DOM/IDocumentProperties.h>
#include <DOM/Presentation.h>
#include <DOM/ICustomData.h>
#include <DOM/ITagCollection.h>
#include <system/console.h>

using namespace Aspose::Slides;

auto presentation = System::MakeObject<Presentation>(u"tagged.pptx");

auto tags = presentation->get_CustomData()->get_Tags();
if (tags->Contains(u"COUNTRY"))
{
    System::Console::WriteLine(tags->idx_get(u"COUNTRY"));
}
else
{
    System::Console::WriteLine(u"The presentation has no COUNTRY tag.");
}

auto keywords = presentation->get_DocumentProperties()->get_Keywords();
System::Console::WriteLine(System::String(u"Document keywords: ") + keywords);
```

## **Add a Tag to a Slide or Shape**

To classify a slide, use [IBaseSlide::get_CustomData](https://reference.aspose.com/slides/cpp/aspose.slides/ibaseslide/get_customdata/) to access its [tag collection](https://reference.aspose.com/slides/cpp/aspose.slides/icustomdata/get_tags/). This example marks the first slide as a summary.

```cpp
#include <DOM/ICustomData.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ITagCollection.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

slide->get_CustomData()->get_Tags()->idx_set(u"ROLE", u"Summary");

presentation->Save(u"tagged_slide.pptx", SaveFormat::Pptx);
```

To identify an individual shape, use [IShape::get_CustomData](https://reference.aspose.com/slides/cpp/aspose.slides/ishape/get_customdata/) to access its [tag collection](https://reference.aspose.com/slides/cpp/aspose.slides/icustomdata/get_tags/). Here the rectangle displays a label and stores the customer record identifier in a tag that an application can read later.

```cpp
#include <DOM/IAutoShape.h>
#include <DOM/ICustomData.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ITagCollection.h>
#include <DOM/ITextFrame.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 10.0f, 10.0f, 100.0f, 50.0f);
shape->get_TextFrame()->set_Text(u"Customer");
shape->get_CustomData()->get_Tags()->idx_set(u"RECORD_ID", u"CRM-4281");

presentation->Save(u"tagged_shape.pptx", SaveFormat::Pptx);
```

## **Limitations**

Tags added through the collection returned by [ICustomData::get_Tags](https://reference.aspose.com/slides/cpp/aspose.slides/icustomdata/get_tags/) are stored only in the PowerPoint file. They are **not** transferred to the PDF tag structure when the presentation is exported to PDF. Consequently, a custom identifier assigned as a tag cannot be retrieved from the tagged PDF.

For a shape, you can store a custom identifier in its [alternative text](https://reference.aspose.com/slides/cpp/aspose.slides/shape/set_alternativetext/) (for example, `shape->set_AlternativeText(u"MyId")`). After exporting to PDF, the Alt Text may appear in the PDF tag structure.

## **FAQ**

**Can I remove all tags from a presentation, slide, or shape in one operation?**

Yes. The [tag collection](https://reference.aspose.com/slides/cpp/aspose.slides/tagcollection/) supports a [Clear](https://reference.aspose.com/slides/cpp/aspose.slides/tagcollection/clear/) operation that deletes all key-value pairs at once.

**How do I delete a single tag by its name without iterating over the whole collection?**

Use [Remove](https://reference.aspose.com/slides/cpp/aspose.slides/tagcollection/remove/) on [TagCollection](https://reference.aspose.com/slides/cpp/aspose.slides/tagcollection/) to delete the tag by its key.

**How can I retrieve the complete list of tag names for analytics or filtering?**

Use [GetNamesOfTags](https://reference.aspose.com/slides/cpp/aspose.slides/tagcollection/getnamesoftags/) on the [tag collection](https://reference.aspose.com/slides/cpp/aspose.slides/tagcollection/); it returns an array of all tag names.
