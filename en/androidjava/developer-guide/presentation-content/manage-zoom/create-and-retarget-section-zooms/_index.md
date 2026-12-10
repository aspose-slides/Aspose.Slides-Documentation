---
title: Create and Retarget Section Zooms on Android
linktitle: Section Zooms
type: docs
weight: 20
url: /androidjava/create-and-retarget-section-zooms/
keywords:
- section zoom
- section zoom frame
- PowerPoint navigation
- target section
- Android
- Java
- Aspose.Slides
description: "Create section zooms, change their target sections, and customize previews, borders, and transitions with Aspose.Slides for Android via Java."
---

## **Overview**

A section zoom links to a section in your presentation. Use it to revisit a topic or show how different parts of the presentation connect.

![Selecting a section for a section zoom](seczoomsel.png)

For section zoom objects, Aspose.Slides provides the [ISectionZoomFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/isectionzoomframe/) interface and methods on the [IShapeCollection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/) interface.

## **Create Section Zoom Frames**

Create a section with [ISectionCollection.addSection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/isectioncollection/#addSection-java.lang.String-com.aspose.slides.ISlide-), then pass the returned section to [IShapeCollection.addSectionZoomFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addSectionZoomFrame-float-float-float-float-com.aspose.slides.ISection-). This example places a section zoom on the first slide and links it to a section beginning with a colored slide. The frame's position and dimensions are specified in points, and the presentation is saved as PPTX.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide overviewSlide = presentation.getSlides().get_Item(0);

    ISlide slide = presentation.getSlides().addEmptySlide(overviewSlide.getLayoutSlide());
    slide.getBackground().getFillFormat().setFillType(FillType.Solid);
    slide.getBackground().getFillFormat().getSolidFillColor().setColor(Color.rgb(154, 205, 50));
    slide.getBackground().setType(BackgroundType.OwnBackground);

    ISection section = presentation.getSections().addSection("Section 1", slide);
    ISectionZoomFrame sectionZoomFrame = overviewSlide.getShapes().addSectionZoomFrame(20, 20, 300, 200, section);

    presentation.save("presentation.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Create Section Zoom Frames with Custom Images**

The image overload of [IShapeCollection.addSectionZoomFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addSectionZoomFrame-float-float-float-float-com.aspose.slides.ISection-com.aspose.slides.IPPImage-) lets you display a custom preview without changing the destination section. This example requires a local image, which is loaded with [Images.fromFile](https://reference.aspose.com/slides/androidjava/com.aspose.slides/images/#fromFile-java.lang.String-) and added through [IImageCollection.addImage](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iimagecollection/#addImage-com.aspose.slides.IImage-). The saved presentation contains a section zoom on the first slide linked to the newly created section.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide overviewSlide = presentation.getSlides().get_Item(0);

    ISlide slide = presentation.getSlides().addEmptySlide(overviewSlide.getLayoutSlide());
    slide.getBackground().getFillFormat().setFillType(FillType.Solid);
    slide.getBackground().getFillFormat().getSolidFillColor().setColor(Color.rgb(154, 205, 50));
    slide.getBackground().setType(BackgroundType.OwnBackground);

    IPPImage previewImage;
    IImage image = Images.fromFile("image.png");
    try {
        previewImage = presentation.getImages().addImage(image);
    } finally {
        image.dispose();
    }

    ISection section = presentation.getSections().addSection("Section 1", slide);
    ISectionZoomFrame sectionZoomFrame = overviewSlide.getShapes().addSectionZoomFrame(20, 20, 300, 200, section, previewImage);

    presentation.save("presentation.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Change a Section Zoom's Target Section**

Use [ISectionZoomFrame.setTargetSection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/isectionzoomframe/#setTargetSection-com.aspose.slides.ISection-) to redirect an existing section zoom without recreating it. Choose a populated section from the same presentation's [Presentation.getSections](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presentation/#getSections--) collection. Assigning an empty section leaves the current target unchanged, so check [ISection.getSlidesListOfSection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/isection/#getSlidesListOfSection--) before assigning it. See [Manage Slide Sections](/slides/androidjava/slide-section/) for more about sections.

The following example loads a presentation file, which must contain multiple populated sections, an existing section zoom named `Section navigation`, and a section with the unique name `Results`. It searches all slides for the zoom and finds the destination by name rather than by a collection index that can change when sections are reordered. If names are not unique, use [ISection.getSectionId](https://reference.aspose.com/slides/androidjava/com.aspose.slides/isection/#getSectionId--) to identify the destination instead.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("section-zoom.pptx");
try {
    ISectionZoomFrame zoom = null;
    for (ISlide slide : presentation.getSlides()) {
        for (IShape shape : slide.getShapes()) {
            if (shape instanceof ISectionZoomFrame && "Section navigation".equals(shape.getName())) {
                zoom = (ISectionZoomFrame) shape;
                break;
            }
        }
        if (zoom != null) {
            break;
        }
    }

    ISection targetSection = null;
    for (ISection section : presentation.getSections()) {
        if ("Results".equals(section.getName())) {
            targetSection = section;
            break;
        }
    }

    if (zoom == null || targetSection == null) {
        System.out.println("The section zoom or destination section was not found.");
    } else if (targetSection.getSlidesListOfSection().size() == 0) {
        System.out.println("The destination section is empty.");
    } else {
        ISection currentSection = zoom.getTargetSection();
        System.out.println("Current section: " + (currentSection == null ? "" : currentSection.getName()));
        zoom.setTargetSection(targetSection);
        presentation.save("section-zoom-updated.pptx", SaveFormat.Pptx);
    }
} finally {
    presentation.dispose();
}
```

## **Format Section Zoom Frames**

This example moves and resizes a section zoom to 100 by 75 points, assigns a local image through [IZoomObject.setZoomImage](https://reference.aspose.com/slides/androidjava/com.aspose.slides/izoomobject/#setZoomImage-com.aspose.slides.IPPImage-), and applies a 2.5-point, dash-dot brown border. It enables [IZoomObject.setReturnToParent](https://reference.aspose.com/slides/androidjava/com.aspose.slides/izoomobject/#setReturnToParent-boolean-) to return to the originating slide after the section, disables [IZoomObject.setShowBackground](https://reference.aspose.com/slides/androidjava/com.aspose.slides/izoomobject/#setShowBackground-boolean-), and sets [IZoomObject.setTransitionDuration](https://reference.aspose.com/slides/androidjava/com.aspose.slides/izoomobject/#setTransitionDuration-float-) to 1.5 seconds. A local image is required for the custom preview.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide overviewSlide = presentation.getSlides().get_Item(0);

    ISlide slide = presentation.getSlides().addEmptySlide(overviewSlide.getLayoutSlide());
    slide.getBackground().getFillFormat().setFillType(FillType.Solid);
    slide.getBackground().getFillFormat().getSolidFillColor().setColor(Color.rgb(154, 205, 50));
    slide.getBackground().setType(BackgroundType.OwnBackground);

    ISection section = presentation.getSections().addSection("Section 1", slide);

    ISectionZoomFrame sectionZoomFrame = overviewSlide.getShapes().addSectionZoomFrame(20, 20, 300, 200, section);
    sectionZoomFrame.setX(100);
    sectionZoomFrame.setY(300);
    sectionZoomFrame.setWidth(100);
    sectionZoomFrame.setHeight(75);

    IPPImage previewImage;
    IImage image = Images.fromFile("image.png");
    try {
        previewImage = presentation.getImages().addImage(image);
    } finally {
        image.dispose();
    }

    sectionZoomFrame.setZoomImage(previewImage);

    sectionZoomFrame.setReturnToParent(true);
    sectionZoomFrame.setShowBackground(false);

    sectionZoomFrame.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    sectionZoomFrame.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color.rgb(165, 42, 42));
    sectionZoomFrame.getLineFormat().setDashStyle(LineDashStyle.DashDot);
    sectionZoomFrame.getLineFormat().setWidth(2.5f);

    sectionZoomFrame.setTransitionDuration(1.5f);

    presentation.save("presentation.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **FAQ**

**How do I return to the original slide after presenting a section?**

Call [IZoomObject.setReturnToParent](https://reference.aspose.com/slides/androidjava/com.aspose.slides/izoomobject/#setReturnToParent-boolean-) with `true` to return to the originating slide after the target content is shown.

**How do I change the transition duration?**

Use [IZoomObject.setTransitionDuration](https://reference.aspose.com/slides/androidjava/com.aspose.slides/izoomobject/#setTransitionDuration-float-) to control the transition duration in seconds.

**Are there limits on how many zoom objects a presentation can contain?**

There is no hard API limit documented. Practical limits depend on overall presentation complexity and the viewer's performance. You can add many zoom frames, but consider file size and rendering time.
