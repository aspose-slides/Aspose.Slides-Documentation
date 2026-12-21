---
title: Manage PowerPoint Slide Master Collections on Android
linktitle: Manage Slide Master Collections
type: docs
weight: 20
url: /androidjava/manage-slide-master-collections/
keywords:
- slide master
- master slide
- multiple slide masters
- clone slide master
- compare slide masters
- remove unused slide masters
- PowerPoint
- Android
- Java
- Aspose.Slides
description: "Use Aspose.Slides for Android via Java to clone PowerPoint slide masters across presentations, add masters for new sections, compare designs, and remove unused masters."
---

## **Overview**

A presentation can use several slide masters, each with its own [theme](/slides/androidjava/presentation-theme/) and [layouts](/slides/androidjava/slide-layout/). A slide uses a master through its layout. To give a new section a different design, add a master and choose a layout from that master for the new slides. To edit a shared design, see [Customize Slide Masters](/slides/androidjava/customize-slide-masters/).

## **Access Slide Masters**

Use [Presentation.getMasters](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presentation/#getMasters--) to access the [IMasterSlideCollection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imasterslidecollection/) for a presentation. The examples use `getMasters().get_Item(0)` for the first master. To identify the master used by a particular slide, call [getLayoutSlide](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islide/#getLayoutSlide--) on the slide and [getMasterSlide](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ilayoutslide/#getMasterSlide--) on its layout.

## **Clone a Slide Master to Another Presentation**

Use [IMasterSlideCollection.addClone](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imasterslidecollection/#addClone-com.aspose.slides.IMasterSlide-) to copy a master slide into another presentation. This example copies the first master from `source.pptx` into an existing `destination.pptx`. Existing slides keep their original layouts.

```java
import com.aspose.slides.*;

Presentation sourcePresentation = new Presentation("source.pptx");
Presentation destinationPresentation = null;
try {
    destinationPresentation = new Presentation("destination.pptx");

    IMasterSlide sourceMasterSlide = sourcePresentation.getMasters().get_Item(0);
    IMasterSlide clonedMasterSlide = destinationPresentation.getMasters().addClone(sourceMasterSlide);

    destinationPresentation.save("destination-with-master.pptx", SaveFormat.Pptx);
} finally {
    sourcePresentation.dispose();
    if (destinationPresentation != null) {
        destinationPresentation.dispose();
    }
}
```

If you need to clone normal slides together with their master, see [Clone Slides](/slides/androidjava/clone-slides/).

## **Add Multiple Slide Masters**

A presentation can contain multiple master slides. This is useful when different sections require different branding, page structure, or theme settings.

![PowerPoint commands for inserting and managing master slides](slide-master_9.jpg)

The following example clones the first master in `presentation.pptx`, gives the clone a different background, and adds a slide that uses the new design. It copies the blank layout to the new master, falling back to the first layout if the original master has no blank layout.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation("presentation.pptx");
try {
    IMasterSlide defaultMasterSlide = presentation.getMasters().get_Item(0);
    IMasterSlide sectionMasterSlide = presentation.getMasters().addClone(defaultMasterSlide);
    int sectionMasterBackgroundColor = Color.rgb(176, 196, 222);

    sectionMasterSlide.getBackground().setType(BackgroundType.OwnBackground);
    sectionMasterSlide.getBackground().getFillFormat().setFillType(FillType.Solid);
    sectionMasterSlide.getBackground().getFillFormat().getSolidFillColor().setColor(sectionMasterBackgroundColor);

    ILayoutSlide sourceBlankLayout = defaultMasterSlide.getLayoutSlides().getByType(SlideLayoutType.Blank);
    if (sourceBlankLayout == null) {
        sourceBlankLayout = defaultMasterSlide.getLayoutSlides().get_Item(0);
    }

    ILayoutSlide sectionBlankLayout = sectionMasterSlide.getLayoutSlides().addClone(sourceBlankLayout);

    presentation.getSlides().addEmptySlide(sectionBlankLayout);
    presentation.save("presentation-with-multiple-masters.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Compare Slide Masters**

Master slides can be compared with the [equals](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibaseslide/#equals-com.aspose.slides.IBaseSlide-) method inherited from [IBaseSlide](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibaseslide/). The comparison checks structure and static content, such as shapes, text, formatting, animations, and other slide settings. It does not compare unique identifiers, such as slide IDs, or dynamic placeholder values, such as the current date.

The example compares every master in `first.pptx` with every master in `second.pptx`. It prints the zero-based indices of each matching pair. If no masters match, it prints nothing.

```java
import com.aspose.slides.*;

Presentation firstPresentation = new Presentation("first.pptx");
Presentation secondPresentation = null;
try {
    secondPresentation = new Presentation("second.pptx");

    int firstPresentationMasterCount = firstPresentation.getMasters().size();
    int secondPresentationMasterCount = secondPresentation.getMasters().size();

    for (int firstMasterIndex = 0; firstMasterIndex < firstPresentationMasterCount; firstMasterIndex++) {
        for (int secondMasterIndex = 0; secondMasterIndex < secondPresentationMasterCount; secondMasterIndex++) {
            IMasterSlide firstMasterSlide = firstPresentation.getMasters().get_Item(firstMasterIndex);
            IMasterSlide secondMasterSlide = secondPresentation.getMasters().get_Item(secondMasterIndex);
            boolean areMasterSlidesEqual = firstMasterSlide.equals(secondMasterSlide);

            if (areMasterSlidesEqual) {
                System.out.printf("first.pptx master #%d equals second.pptx master #%d%n", firstMasterIndex, secondMasterIndex);
            }
        }
    }
} finally {
    firstPresentation.dispose();
    if (secondPresentation != null) {
        secondPresentation.dispose();
    }
}
```

For more information, see [Compare Presentation Slides](/slides/androidjava/compare-slides/).

## **Remove Unused Master Slides**

Presentations sometimes contain master slides that are no longer used by any normal slides. Removing unused masters can reduce file size and simplify template maintenance.

Use [MasterSlideCollection.removeUnused](https://reference.aspose.com/slides/androidjava/com.aspose.slides/masterslidecollection/#removeUnused-boolean-) to remove unused masters from `presentation.pptx`. Setting `ignorePreserveField` to `true` also removes unused masters marked for preservation. Set it to `false` to keep those masters.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("presentation.pptx");
try {
    presentation.getMasters().removeUnused(true);
    presentation.save("presentation-clean.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Alternatively, save a cleaned copy with the low-code [Compress.removeUnusedMasterSlides](https://reference.aspose.com/slides/androidjava/com.aspose.slides/compress/#removeUnusedMasterSlides-com.aspose.slides.Presentation-) method:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("presentation.pptx");
try {
    Compress.removeUnusedMasterSlides(presentation);
    presentation.save("presentation-clean.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **FAQ**

**Can one presentation contain several slide masters?**

Yes. A presentation can contain several slide masters. Use multiple masters when different sections need different designs or branding.

**Can I delete a master slide that is still used?**

No. A master slide that has dependent slides cannot be safely removed directly. First move those slides to layouts under another master, or use an unused-master cleanup method that removes only masters that are not in use.
