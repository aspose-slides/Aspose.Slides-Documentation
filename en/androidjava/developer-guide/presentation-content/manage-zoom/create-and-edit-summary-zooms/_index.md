---
title: Create and Edit Summary Zooms on Android
linktitle: Summary Zooms
type: docs
weight: 30
url: /androidjava/create-and-edit-summary-zooms/
keywords:
- summary zoom
- summary zoom frame
- PowerPoint navigation
- summary zoom entry
- Android
- Java
- Aspose.Slides
description: "Create a summary zoom, add or remove entries, find an entry by target section, and format its preview with Aspose.Slides for Android via Java."
---

## **Overview**

A summary zoom provides an overview of presentation sections. During a slide show, you can use it to jump to a section, skip ahead, or revisit a topic without following the slide order.

![Selecting sections for a summary zoom](sumzoomsel.png)

For summary zoom objects, Aspose.Slides provides the [ISummaryZoomFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/isummaryzoomframe/), [ISummaryZoomSection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/isummaryzoomsection/), and [ISummaryZoomSectionCollection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/isummaryzoomsectioncollection/) interfaces and methods on the [IShapeCollection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/) interface.

## **Create a Summary Zoom**

Use [IShapeCollection.addSummaryZoomFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addSummaryZoomFrame-float-float-float-float-) to create an overview of the presentation's sections. This example creates four sections with distinct slide backgrounds and adds a summary zoom to the first slide. The frame's position and dimensions are specified in points, and the resulting overview is saved in a PPTX presentation.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide overviewSlide = presentation.getSlides().get_Item(0);

    ISlide slide = presentation.getSlides().addEmptySlide(overviewSlide.getLayoutSlide());
    slide.getBackground().getFillFormat().setFillType(FillType.Solid);
    slide.getBackground().getFillFormat().getSolidFillColor().setColor(Color.rgb(165, 42, 42));
    slide.getBackground().setType(BackgroundType.OwnBackground);

    presentation.getSections().addSection("Section 1", slide);

    slide = presentation.getSlides().addEmptySlide(overviewSlide.getLayoutSlide());
    slide.getBackground().getFillFormat().setFillType(FillType.Solid);
    slide.getBackground().getFillFormat().getSolidFillColor().setColor(Color.CYAN);
    slide.getBackground().setType(BackgroundType.OwnBackground);

    presentation.getSections().addSection("Section 2", slide);

    slide = presentation.getSlides().addEmptySlide(overviewSlide.getLayoutSlide());
    slide.getBackground().getFillFormat().setFillType(FillType.Solid);
    slide.getBackground().getFillFormat().getSolidFillColor().setColor(Color.rgb(127, 255, 0));
    slide.getBackground().setType(BackgroundType.OwnBackground);

    presentation.getSections().addSection("Section 3", slide);

    slide = presentation.getSlides().addEmptySlide(overviewSlide.getLayoutSlide());
    slide.getBackground().getFillFormat().setFillType(FillType.Solid);
    slide.getBackground().getFillFormat().getSolidFillColor().setColor(Color.rgb(0, 100, 0));
    slide.getBackground().setType(BackgroundType.OwnBackground);

    presentation.getSections().addSection("Section 4", slide);

    ISummaryZoomFrame summaryZoomFrame = overviewSlide.getShapes().addSummaryZoomFrame(150, 50, 300, 200);

    presentation.save("presentation.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Add and Remove a Summary Zoom Section**

A summary zoom stores its [ISummaryZoomSection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/isummaryzoomsection/) objects in [ISummaryZoomFrame.getSummaryZoomCollection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/isummaryzoomframe/#getSummaryZoomCollection--). This example creates an overview of two sections, adds a third section using [ISummaryZoomSectionCollection.addSummaryZoomSection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/isummaryzoomsectioncollection/#addSummaryZoomSection-com.aspose.slides.ISection-), and removes the first section's entry using [ISummaryZoomSectionCollection.removeSummaryZoomSection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/isummaryzoomsectioncollection/#removeSummaryZoomSection-com.aspose.slides.ISection-). Removing the entry leaves the presentation section and its slides intact.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide overviewSlide = presentation.getSlides().get_Item(0);

    ISlide slide = presentation.getSlides().addEmptySlide(overviewSlide.getLayoutSlide());
    slide.getBackground().getFillFormat().setFillType(FillType.Solid);
    slide.getBackground().getFillFormat().getSolidFillColor().setColor(Color.rgb(165, 42, 42));
    slide.getBackground().setType(BackgroundType.OwnBackground);

    ISection firstSection = presentation.getSections().addSection("Section 1", slide);

    slide = presentation.getSlides().addEmptySlide(overviewSlide.getLayoutSlide());
    slide.getBackground().getFillFormat().setFillType(FillType.Solid);
    slide.getBackground().getFillFormat().getSolidFillColor().setColor(Color.CYAN);
    slide.getBackground().setType(BackgroundType.OwnBackground);

    presentation.getSections().addSection("Section 2", slide);

    ISummaryZoomFrame summaryZoomFrame = overviewSlide.getShapes().addSummaryZoomFrame(150, 50, 300, 200);

    slide = presentation.getSlides().addEmptySlide(overviewSlide.getLayoutSlide());
    slide.getBackground().getFillFormat().setFillType(FillType.Solid);
    slide.getBackground().getFillFormat().getSolidFillColor().setColor(Color.rgb(127, 255, 0));
    slide.getBackground().setType(BackgroundType.OwnBackground);

    ISection thirdSection = presentation.getSections().addSection("Section 3", slide);

    summaryZoomFrame.getSummaryZoomCollection().addSummaryZoomSection(thirdSection);

    summaryZoomFrame.getSummaryZoomCollection().removeSummaryZoomSection(firstSection);

    presentation.save("presentation.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Find a Summary Zoom Entry by Target Section**

This example opens `input.pptx`, a presentation with several sections and one summary zoom on the first slide. It finds the section whose [ISection.getName](https://reference.aspose.com/slides/androidjava/com.aspose.slides/isection/#getName--) is “Results” and checks that the name is unique. It then gives that section's preview a red, 4-point border and saves the presentation as `updated.pptx`.

[ISummaryZoomSectionCollection.getSummarySection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/isummaryzoomsectioncollection/#getSummarySection-com.aspose.slides.ISection-) matches the target by its [ISection.getSectionId](https://reference.aspose.com/slides/androidjava/com.aspose.slides/isection/#getSectionId--) regardless of its position in either collection. A section can exist in the presentation but have no entry in the selected summary zoom. In that case, the method returns `null` and leaves the collection unchanged.

```java
import com.aspose.slides.*;
import android.graphics.Color;
import java.util.ArrayList;
import java.util.List;

Presentation presentation = new Presentation("input.pptx");
try {
    List<ISection> sections = new ArrayList<>();
    for (ISection section : presentation.getSections()) {
        if ("Results".equals(section.getName())) {
            sections.add(section);
        }
    }
    if (sections.size() != 1) {
        System.out.println("Expected one section named 'Results'. Found " + sections.size() + ".");
        return;
    }

    List<ISummaryZoomFrame> frames = new ArrayList<>();
    for (IShape shape : presentation.getSlides().get_Item(0).getShapes()) {
        if (shape instanceof ISummaryZoomFrame) {
            frames.add((ISummaryZoomFrame) shape);
        }
    }
    if (frames.size() != 1) {
        System.out.println("Expected one summary zoom on the first slide. Found " + frames.size() + ".");
        return;
    }

    ISummaryZoomSection entry = frames.get(0).getSummaryZoomCollection().getSummarySection(sections.get(0));
    if (entry == null) {
        System.out.println("The 'Results' section is missing from this summary zoom.");
        return;
    }

    entry.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    entry.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color.RED);
    entry.getLineFormat().setWidth(4);

    presentation.save("updated.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Format Summary Zoom Sections**

This example formats the first entry in [ISummaryZoomFrame.getSummaryZoomCollection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/isummaryzoomframe/#getSummaryZoomCollection--), using the zero-based index `0`. It requires a local image for [IZoomObject.setZoomImage](https://reference.aspose.com/slides/androidjava/com.aspose.slides/izoomobject/#setZoomImage-com.aspose.slides.IPPImage-), applies a 1.5-point, dash-dot black border, and sets [IZoomObject.setTransitionDuration](https://reference.aspose.com/slides/androidjava/com.aspose.slides/izoomobject/#setTransitionDuration-float-) to 1.5 seconds. Passing `false` to [IZoomObject.setReturnToParent](https://reference.aspose.com/slides/androidjava/com.aspose.slides/izoomobject/#setReturnToParent-boolean-) disables the automatic return to the summary slide for this entry.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide overviewSlide = presentation.getSlides().get_Item(0);

    ISlide slide = presentation.getSlides().addEmptySlide(overviewSlide.getLayoutSlide());
    slide.getBackground().getFillFormat().setFillType(FillType.Solid);
    slide.getBackground().getFillFormat().getSolidFillColor().setColor(Color.rgb(165, 42, 42));
    slide.getBackground().setType(BackgroundType.OwnBackground);

    presentation.getSections().addSection("Section 1", slide);

    slide = presentation.getSlides().addEmptySlide(overviewSlide.getLayoutSlide());
    slide.getBackground().getFillFormat().setFillType(FillType.Solid);
    slide.getBackground().getFillFormat().getSolidFillColor().setColor(Color.CYAN);
    slide.getBackground().setType(BackgroundType.OwnBackground);

    presentation.getSections().addSection("Section 2", slide);

    ISummaryZoomFrame summaryZoomFrame = overviewSlide.getShapes().addSummaryZoomFrame(150, 50, 300, 200);

    ISummaryZoomSection summarySection = summaryZoomFrame.getSummaryZoomCollection().get_Item(0);

    IPPImage previewImage;
    IImage image = Images.fromFile("image.png");
    try {
        previewImage = presentation.getImages().addImage(image);
    } finally {
        image.dispose();
    }

    summarySection.setZoomImage(previewImage);
    summarySection.setReturnToParent(false);

    summarySection.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    summarySection.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color.BLACK);
    summarySection.getLineFormat().setDashStyle(LineDashStyle.DashDot);
    summarySection.getLineFormat().setWidth(1.5f);

    summarySection.setTransitionDuration(1.5f);

    presentation.save("presentation.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **FAQ**

**How do I return to the summary slide after presenting a section?**

Call [IZoomObject.setReturnToParent](https://reference.aspose.com/slides/androidjava/com.aspose.slides/izoomobject/#setReturnToParent-boolean-) with `true` to return to the originating slide after the target content is shown.

**How do I change the transition duration?**

Use [IZoomObject.setTransitionDuration](https://reference.aspose.com/slides/androidjava/com.aspose.slides/izoomobject/#setTransitionDuration-float-) to control the transition duration in seconds.

**Are there limits on how many zoom objects a presentation can contain?**

There is no hard API limit documented. Practical limits depend on overall presentation complexity and the viewer's performance. You can add many zoom frames, but consider file size and rendering time.
