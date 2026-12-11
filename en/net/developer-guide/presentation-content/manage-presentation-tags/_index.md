---
title: Read and Write PowerPoint Tags in .NET
linktitle: Presentation Tags
type: docs
weight: 301
url: /net/manage-presentation-tags/
aliases:
- /net/managing-tags-and-custom-data/
keywords:
- presentation tags
- slide tags
- shape tags
- key-value metadata
- PowerPoint
- PPTX
- .NET
- C#
- Aspose.Slides
description: "Write and retrieve named PowerPoint tags on presentations, slides, and shapes with Aspose.Slides for .NET. List or remove tags and understand PDF export limitations."
---

## **Overview**

Tags store named string values on a presentation, slide, or shape. For example, a document catalogue can filter presentations by a `COUNTRY` tag, while an application can use a shape tag to identify a customer record. Each object has its own [tag collection](https://reference.aspose.com/slides/net/aspose.slides/icustomdata/tags/).

## **Add a Tag to a Presentation**

Use the [tag collection indexer](https://reference.aspose.com/slides/net/aspose.slides/itagcollection/item/) to assign a value to a named tag in the presentation's custom data. The same assignment updates an existing tag. Save the presentation to keep the value for the next time you open it.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();

var tags = presentation.CustomData.Tags;
tags["COUNTRY"] = "Canada";

presentation.Save("tagged.pptx", SaveFormat.Pptx);
```

## **Get Values of Tags**

Open `tagged.pptx` and use [ITagCollection.Contains](https://reference.aspose.com/slides/net/aspose.slides/itagcollection/contains/) to check whether the presentation has a `COUNTRY` tag before reading its value with the [indexer](https://reference.aspose.com/slides/net/aspose.slides/itagcollection/item/). The example prints `Canada` for the file created above. It also reads [document keywords](https://reference.aspose.com/slides/net/aspose.slides/idocumentproperties/keywords/), a separate file-level property that may be empty.

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("tagged.pptx");

var tags = presentation.CustomData.Tags;
if (tags.Contains("COUNTRY"))
{
    Console.WriteLine(tags["COUNTRY"]);
}
else
{
    Console.WriteLine("The presentation has no COUNTRY tag.");
}

var keywords = presentation.DocumentProperties.Keywords;
Console.WriteLine("Document keywords: " + keywords);
```

## **Add a Tag to a Slide or Shape**

To classify a slide, use [IBaseSlide.CustomData](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/customdata/) to access its [Tags](https://reference.aspose.com/slides/net/aspose.slides/icustomdata/tags/) collection. This example marks the first slide as a summary.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

slide.CustomData.Tags["ROLE"] = "Summary";

presentation.Save("tagged_slide.pptx", SaveFormat.Pptx);
```

To identify an individual shape, use [IShape.CustomData](https://reference.aspose.com/slides/net/aspose.slides/ishape/customdata/) to access its [Tags](https://reference.aspose.com/slides/net/aspose.slides/icustomdata/tags/) collection. Here the rectangle displays a label and stores the customer record identifier in a tag that an application can read later.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 10, 10, 100, 50);
shape.TextFrame.Text = "Customer";
shape.CustomData.Tags["RECORD_ID"] = "CRM-4281";

presentation.Save("tagged_shape.pptx", SaveFormat.Pptx);
```

## **Limitations**

Tags added through the [ICustomData.Tags](https://reference.aspose.com/slides/net/aspose.slides/icustomdata/tags/) collection are stored only in the PowerPoint file. They are **not** transferred to the PDF tag structure when the presentation is exported to PDF. Consequently, a custom identifier assigned as a tag cannot be retrieved from the tagged PDF.

For a shape, you can store a custom identifier in its [alternative text](https://reference.aspose.com/slides/net/aspose.slides/shape/alternativetext/) (for example, `shape.AlternativeText = "MyId"`). After exporting to PDF, the Alt Text may appear in the PDF tag structure.

## **FAQ**

**Can I remove all tags from a presentation, slide, or shape in one operation?**

Yes. The [tag collection](https://reference.aspose.com/slides/net/aspose.slides/tagcollection/) supports a [Clear](https://reference.aspose.com/slides/net/aspose.slides/tagcollection/clear/) operation that deletes all key-value pairs at once.

**How do I delete a single tag by its name without iterating over the whole collection?**

Use [Remove](https://reference.aspose.com/slides/net/aspose.slides/tagcollection/remove/) on [TagCollection](https://reference.aspose.com/slides/net/aspose.slides/tagcollection/) to delete the tag by its key.

**How can I retrieve the complete list of tag names for analytics or filtering?**

Use [GetNamesOfTags](https://reference.aspose.com/slides/net/aspose.slides/tagcollection/getnamesoftags/) on the [tag collection](https://reference.aspose.com/slides/net/aspose.slides/tagcollection/); it returns an array of all tag names.
