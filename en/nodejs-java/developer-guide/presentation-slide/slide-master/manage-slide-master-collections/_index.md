---
title: Manage PowerPoint Slide Master Collections in JavaScript
linktitle: Manage Slide Master Collections
type: docs
weight: 20
url: /nodejs-java/manage-slide-master-collections/
keywords:
- slide master
- master slide
- multiple slide masters
- clone slide master
- compare slide masters
- remove unused slide masters
- PowerPoint
- Node.js
- JavaScript
- Aspose.Slides
description: "Use Aspose.Slides for Node.js via Java to clone PowerPoint slide masters across presentations, add masters for new sections, compare designs, and remove unused masters."
---

## **Overview**

A presentation can use several slide masters, each with its own [theme](/slides/nodejs-java/presentation-theme/) and [layouts](/slides/nodejs-java/slide-layout/). A slide uses a master through its layout. To give a new section a different design, add a master and choose a layout from that master for the new slides. To edit a shared design, see [Customize Slide Masters](/slides/nodejs-java/customize-slide-masters/).

## **Access Slide Masters**

Use [Presentation.getMasters](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presentation/#getMasters) to access the [MasterSlideCollection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/masterslidecollection/) for a presentation. The examples use `getMasters().get_Item(0)` for the first master. To identify the master used by a particular slide, call [getLayoutSlide](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slide/#getLayoutSlide) on the slide and [getMasterSlide](https://reference.aspose.com/slides/nodejs-java/aspose.slides/layoutslide/#getMasterSlide) on its layout.

## **Clone a Slide Master to Another Presentation**

Use [MasterSlideCollection.addClone](https://reference.aspose.com/slides/nodejs-java/aspose.slides/masterslidecollection/#addClone) to copy a master slide into another presentation. This example copies the first master from `source.pptx` into an existing `destination.pptx`. Existing slides keep their original layouts.

```javascript
var aspose = aspose || {};
aspose.slides = require("aspose.slides.via.java");

let sourcePresentation = new aspose.slides.Presentation("source.pptx");
let destinationPresentation = null;
try {
    destinationPresentation = new aspose.slides.Presentation("destination.pptx");

    let sourceMasterSlide = sourcePresentation.getMasters().get_Item(0);
    let clonedMasterSlide = destinationPresentation.getMasters().addClone(sourceMasterSlide);

    destinationPresentation.save("destination-with-master.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    sourcePresentation.dispose();
    if (destinationPresentation !== null) {
        destinationPresentation.dispose();
    }
}
```

If you need to clone normal slides together with their master, see [Clone Slides](/slides/nodejs-java/clone-slides/).

## **Add Multiple Slide Masters**

A presentation can contain multiple master slides. This is useful when different sections require different branding, page structure, or theme settings.

![PowerPoint commands for inserting and managing master slides](slide-master_9.jpg)

The following example clones the first master in `presentation.pptx`, gives the clone a different background, and adds a slide that uses the new design. It copies the blank layout to the new master, falling back to the first layout if the original master has no blank layout.

```javascript
var aspose = aspose || {};
aspose.slides = require("aspose.slides.via.java");
const java = require("java");

let presentation = new aspose.slides.Presentation("presentation.pptx");
try {
    let defaultMasterSlide = presentation.getMasters().get_Item(0);
    let sectionMasterSlide = presentation.getMasters().addClone(defaultMasterSlide);
    let ownBackgroundType = java.newByte(aspose.slides.BackgroundType.OwnBackground);
    let solidFillType = java.newByte(aspose.slides.FillType.Solid);
    let sectionMasterBackgroundColor = java.newInstanceSync("java.awt.Color", 176, 196, 222);

    sectionMasterSlide.getBackground().setType(ownBackgroundType);
    sectionMasterSlide.getBackground().getFillFormat().setFillType(solidFillType);
    sectionMasterSlide.getBackground().getFillFormat().getSolidFillColor().setColor(sectionMasterBackgroundColor);

    let blankLayoutType = java.newByte(aspose.slides.SlideLayoutType.Blank);
    let sourceBlankLayout = defaultMasterSlide.getLayoutSlides().getByType(blankLayoutType);
    if (sourceBlankLayout === null) {
        sourceBlankLayout = defaultMasterSlide.getLayoutSlides().get_Item(0);
    }

    let sectionBlankLayout = sectionMasterSlide.getLayoutSlides().addClone(sourceBlankLayout);

    presentation.getSlides().addEmptySlide(sectionBlankLayout);
    presentation.save("presentation-with-multiple-masters.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Compare Slide Masters**

Master slides can be compared with the [equals](https://reference.aspose.com/slides/nodejs-java/aspose.slides/baseslide/#equals) method inherited from [BaseSlide](https://reference.aspose.com/slides/nodejs-java/aspose.slides/baseslide/). The comparison checks structure and static content, such as shapes, text, formatting, animations, and other slide settings. It does not compare unique identifiers, such as slide IDs, or dynamic placeholder values, such as the current date.

The example compares every master in `first.pptx` with every master in `second.pptx`. It prints the zero-based indices of each matching pair. If no masters match, it prints nothing.

```javascript
var aspose = aspose || {};
aspose.slides = require("aspose.slides.via.java");

let firstPresentation = new aspose.slides.Presentation("first.pptx");
let secondPresentation = null;
try {
    secondPresentation = new aspose.slides.Presentation("second.pptx");

    let firstPresentationMasterCount = firstPresentation.getMasters().size();
    let secondPresentationMasterCount = secondPresentation.getMasters().size();

    for (let firstMasterIndex = 0; firstMasterIndex < firstPresentationMasterCount; firstMasterIndex++) {
        for (let secondMasterIndex = 0; secondMasterIndex < secondPresentationMasterCount; secondMasterIndex++) {
            let firstMasterSlide = firstPresentation.getMasters().get_Item(firstMasterIndex);
            let secondMasterSlide = secondPresentation.getMasters().get_Item(secondMasterIndex);
            let areMasterSlidesEqual = firstMasterSlide.equals(secondMasterSlide);

            if (areMasterSlidesEqual) {
                console.log(`first.pptx master #${firstMasterIndex} equals second.pptx master #${secondMasterIndex}`);
            }
        }
    }
} finally {
    firstPresentation.dispose();
    if (secondPresentation !== null) {
        secondPresentation.dispose();
    }
}
```

For more information, see [Compare Presentation Slides](/slides/nodejs-java/compare-slides/).

## **Remove Unused Master Slides**

Presentations sometimes contain master slides that are no longer used by any normal slides. Removing unused masters can reduce file size and simplify template maintenance.

Use [MasterSlideCollection.removeUnused](https://reference.aspose.com/slides/nodejs-java/aspose.slides/masterslidecollection/#removeUnused) to remove unused masters from `presentation.pptx`. Setting `ignorePreserveField` to `true` also removes unused masters marked for preservation. Set it to `false` to keep those masters.

```javascript
var aspose = aspose || {};
aspose.slides = require("aspose.slides.via.java");

let presentation = new aspose.slides.Presentation("presentation.pptx");
try {
    presentation.getMasters().removeUnused(true);
    presentation.save("presentation-clean.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Alternatively, save a cleaned copy with the low-code [Compress.removeUnusedMasterSlides](https://reference.aspose.com/slides/nodejs-java/aspose.slides/compress/#removeUnusedMasterSlides) method:

```javascript
var aspose = aspose || {};
aspose.slides = require("aspose.slides.via.java");

let presentation = new aspose.slides.Presentation("presentation.pptx");
try {
    aspose.slides.Compress.removeUnusedMasterSlides(presentation);
    presentation.save("presentation-clean.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **FAQ**

**Can one presentation contain several slide masters?**

Yes. A presentation can contain several slide masters. Use multiple masters when different sections need different designs or branding.

**Can I delete a master slide that is still used?**

No. A master slide that has dependent slides cannot be safely removed directly. First move those slides to layouts under another master, or use an unused-master cleanup method that removes only masters that are not in use.
