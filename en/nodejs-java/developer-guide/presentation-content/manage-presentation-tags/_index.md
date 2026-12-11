---
title: Read and Write PowerPoint Tags in Node.js
linktitle: Presentation Tags
type: docs
weight: 301
url: /nodejs-java/manage-presentation-tags/
aliases:
- /nodejs-java/managing-tags-and-custom-data/
keywords:
- presentation tags
- slide tags
- shape tags
- key-value metadata
- PowerPoint
- PPTX
- Node.js
- Aspose.Slides
description: "Write and retrieve named PowerPoint tags on presentations, slides, and shapes with Aspose.Slides for Node.js via Java. List or remove tags and understand PDF export limitations."
---

## **Overview**

Tags store named string values on a presentation, slide, or shape. For example, a document catalogue can filter presentations by a `COUNTRY` tag, while an application can use a shape tag to identify a customer record. Each object has its own [tag collection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/customdata/#getTags).

## **Add a Tag to a Presentation**

Use the [set_Item method](https://reference.aspose.com/slides/nodejs-java/aspose.slides/tagcollection/#set_Item) to assign a value to a named tag in the presentation's custom data. The same call updates an existing tag. Save the presentation to keep the value for the next time you open it.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };

const presentation = new aspose.slides.Presentation();
try {
    const tags = presentation.getCustomData().getTags();
    tags.set_Item("COUNTRY", "Canada");

    presentation.save("tagged.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Get Values of Tags**

Open `tagged.pptx` and use [TagCollection.contains](https://reference.aspose.com/slides/nodejs-java/aspose.slides/tagcollection/#contains) to check whether the presentation has a `COUNTRY` tag before reading its value with the [get_Item method](https://reference.aspose.com/slides/nodejs-java/aspose.slides/tagcollection/#get_Item). The example prints `Canada` for the file created above. It also reads [document keywords](https://reference.aspose.com/slides/nodejs-java/aspose.slides/documentproperties/#getKeywords), a separate file-level property that may be empty.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };

const presentation = new aspose.slides.Presentation("tagged.pptx");
try {
    const tags = presentation.getCustomData().getTags();
    if (tags.contains("COUNTRY")) {
        console.log(tags.get_Item("COUNTRY"));
    } else {
        console.log("The presentation has no COUNTRY tag.");
    }

    const keywords = presentation.getDocumentProperties().getKeywords();
    console.log("Document keywords: " + keywords);
} finally {
    presentation.dispose();
}
```

## **Add a Tag to a Slide or Shape**

To classify a slide, use [BaseSlide.getCustomData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/baseslide/#getCustomData) to access the collection returned by [getTags](https://reference.aspose.com/slides/nodejs-java/aspose.slides/customdata/#getTags). This example marks the first slide as a summary.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    slide.getCustomData().getTags().set_Item("ROLE", "Summary");

    presentation.save("tagged_slide.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

To identify an individual shape, use [Shape.getCustomData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getCustomData) to access the collection returned by [getTags](https://reference.aspose.com/slides/nodejs-java/aspose.slides/customdata/#getTags). Here the rectangle displays a label and stores the customer record identifier in a tag that an application can read later.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 10, 10, 100, 50);
    shape.getTextFrame().setText("Customer");
    shape.getCustomData().getTags().set_Item("RECORD_ID", "CRM-4281");

    presentation.save("tagged_shape.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Limitations**

Tags added through the collection returned by [CustomData.getTags](https://reference.aspose.com/slides/nodejs-java/aspose.slides/customdata/#getTags) are stored only in the PowerPoint file. They are **not** transferred to the PDF tag structure when the presentation is exported to PDF. Consequently, a custom identifier assigned as a tag cannot be retrieved from the tagged PDF.

For a shape, you can store a custom identifier in its [alternative text](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#setAlternativeText) (for example, `shape.setAlternativeText("MyId")`). After exporting to PDF, the Alt Text may appear in the PDF tag structure.

## **FAQ**

**Can I remove all tags from a presentation, slide, or shape in one operation?**

Yes. The [tag collection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/tagcollection/) supports a [clear](https://reference.aspose.com/slides/nodejs-java/aspose.slides/tagcollection/#clear) operation that deletes all key-value pairs at once.

**How do I delete a single tag by its name without iterating over the whole collection?**

Use [remove](https://reference.aspose.com/slides/nodejs-java/aspose.slides/tagcollection/#remove) on [TagCollection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/tagcollection/) to delete the tag by its key.

**How can I retrieve the complete list of tag names for analytics or filtering?**

Use [getNamesOfTags](https://reference.aspose.com/slides/nodejs-java/aspose.slides/tagcollection/#getNamesOfTags) on the [tag collection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/tagcollection/); it returns an array of all tag names.
