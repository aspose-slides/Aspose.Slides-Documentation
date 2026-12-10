---
title: Create and Format Slide Zooms on Android
linktitle: Slide Zooms
type: docs
weight: 10
url: /androidjava/create-and-format-slide-zooms/
keywords:
- slide zoom
- slide zoom frame
- PowerPoint navigation
- shape stacking order
- Android
- Java
- Aspose.Slides
description: "Create slide zooms, insert them between shapes, replace preview images, and format frames with Aspose.Slides for Android via Java."
---

## **Overview**

A slide zoom is a clickable preview of another slide. Place several previews on an overview slide so you can open related slides in any order during a slide show.

![Selecting slides for a slide zoom](slidezoomsel.png)

For slide zoom objects, Aspose.Slides provides the [ZoomImageType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/zoomimagetype/) enumeration, the [IZoomFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/izoomframe/) interface, and methods on the [IShapeCollection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/) interface.

## **Create Zoom Frames**

Use [IShapeCollection.addZoomFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addZoomFrame-float-float-float-float-com.aspose.slides.ISlide-) to place links to individual slides on an overview slide. This example creates two target slides with distinct backgrounds and labels, then adds a preview of each to the first slide and saves the presentation as PPTX. Frame positions and dimensions are specified in points.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide overviewSlide = presentation.getSlides().get_Item(0);

    ISlide secondSlide = presentation.getSlides().addEmptySlide(overviewSlide.getLayoutSlide());
    ISlide thirdSlide = presentation.getSlides().addEmptySlide(overviewSlide.getLayoutSlide());

    secondSlide.getBackground().setType(BackgroundType.OwnBackground);
    secondSlide.getBackground().getFillFormat().setFillType(FillType.Solid);
    secondSlide.getBackground().getFillFormat().getSolidFillColor().setColor(Color.CYAN);

    IAutoShape textBox = secondSlide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 200, 500, 200);
    textBox.getTextFrame().setText("Second Slide");

    thirdSlide.getBackground().setType(BackgroundType.OwnBackground);
    thirdSlide.getBackground().getFillFormat().setFillType(FillType.Solid);
    thirdSlide.getBackground().getFillFormat().getSolidFillColor().setColor(Color.rgb(189, 183, 107));

    textBox = thirdSlide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 200, 500, 200);
    textBox.getTextFrame().setText("Third Slide");

    overviewSlide.getShapes().addZoomFrame(20, 20, 250, 200, secondSlide);
    overviewSlide.getShapes().addZoomFrame(200, 250, 250, 200, thirdSlide);

    presentation.save("presentation.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Insert a Slide Zoom Between Shapes**

Use [IShapeCollection.insertZoomFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#insertZoomFrame-int-float-float-float-float-com.aspose.slides.ISlide-) to choose where a slide zoom appears in the stacking order. The first argument is a zero-based index in the navigation slide's shape collection. The last argument identifies the target slide, which must belong to the same presentation.

In this example, the background rectangle starts at index `0` and the circle at index `1`. Inserting the zoom at index `1` shifts every existing shape at or after that position up by one index. The zoom now sits above the rectangle, and the circle at index `2` overlaps only the upper-right corner of the preview.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide navigationSlide = presentation.getSlides().get_Item(0);
    ISlide targetSlide = presentation.getSlides().addEmptySlide(navigationSlide.getLayoutSlide());

    IAutoShape title = targetSlide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 180, 520, 120);
    title.getTextFrame().setText("Project details");
    title.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0).getPortionFormat().setFontHeight(40);

    IShapeCollection shapes = navigationSlide.getShapes();
    IAutoShape background = shapes.addAutoShape(ShapeType.Rectangle, 70, 45, 580, 440);
    background.getFillFormat().setFillType(FillType.Solid);
    background.getFillFormat().getSolidFillColor().setColor(Color.rgb(25, 25, 112));

    IAutoShape circle = shapes.addAutoShape(ShapeType.Ellipse, 565, 60, 64, 64);
    circle.getFillFormat().setFillType(FillType.Solid);
    circle.getFillFormat().getSolidFillColor().setColor(Color.rgb(255, 215, 0));

    shapes.insertZoomFrame(1, 120, 85, 480, 360, targetSlide);

    presentation.save("slide-zoom.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Navigation slide with a dark blue rectangle behind the zoom preview and a gold circle over its upper-right corner](insert-slide-zoom.png)

In PowerPoint slide show mode, click the exposed part of the preview to open the target slide.

## **Create Zoom Frames with Custom Images**

Pass a custom image to [IShapeCollection.addZoomFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addZoomFrame-float-float-float-float-com.aspose.slides.ISlide-com.aspose.slides.IPPImage-) to replace the target slide's default preview. This example requires a local image, loads it with [Images.fromFile](https://reference.aspose.com/slides/androidjava/com.aspose.slides/images/#fromFile-java.lang.String-), and adds it to the presentation using [IImageCollection.addImage](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iimagecollection/#addImage-com.aspose.slides.IImage-). The resulting frame displays that image while still linking to the second slide.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide overviewSlide = presentation.getSlides().get_Item(0);

    ISlide slide = presentation.getSlides().addEmptySlide(overviewSlide.getLayoutSlide());
    slide.getBackground().setType(BackgroundType.OwnBackground);
    slide.getBackground().getFillFormat().setFillType(FillType.Solid);
    slide.getBackground().getFillFormat().getSolidFillColor().setColor(Color.CYAN);

    IAutoShape textBox = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 200, 500, 200);
    textBox.getTextFrame().setText("Second Slide");

    IPPImage previewImage;
    IImage image = Images.fromFile("image.png");
    try {
        previewImage = presentation.getImages().addImage(image);
    } finally {
        image.dispose();
    }

    overviewSlide.getShapes().addZoomFrame(20, 20, 300, 200, slide, previewImage);

    presentation.save("presentation.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Format Zoom Frames**

This example customizes two slide zoom frames. It assigns a local image to the first frame through [IZoomObject.setZoomImage](https://reference.aspose.com/slides/androidjava/com.aspose.slides/izoomobject/#setZoomImage-com.aspose.slides.IPPImage-), and gives the second frame a five-point, dash-dot pink border through [IShape.getLineFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishape/#getLineFormat--). Passing `false` to [IZoomObject.setShowBackground](https://reference.aspose.com/slides/androidjava/com.aspose.slides/izoomobject/#setShowBackground-boolean-) hides the second frame's background. A local image is required for the custom preview; both frames retain their slide targets in the saved PPTX.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide overviewSlide = presentation.getSlides().get_Item(0);

    ISlide secondSlide = presentation.getSlides().addEmptySlide(overviewSlide.getLayoutSlide());
    ISlide thirdSlide = presentation.getSlides().addEmptySlide(overviewSlide.getLayoutSlide());

    secondSlide.getBackground().setType(BackgroundType.OwnBackground);
    secondSlide.getBackground().getFillFormat().setFillType(FillType.Solid);
    secondSlide.getBackground().getFillFormat().getSolidFillColor().setColor(Color.CYAN);

    IAutoShape textBox = secondSlide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 200, 500, 200);
    textBox.getTextFrame().setText("Second Slide");

    thirdSlide.getBackground().setType(BackgroundType.OwnBackground);
    thirdSlide.getBackground().getFillFormat().setFillType(FillType.Solid);
    thirdSlide.getBackground().getFillFormat().getSolidFillColor().setColor(Color.rgb(189, 183, 107));

    textBox = thirdSlide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 200, 500, 200);
    textBox.getTextFrame().setText("Third Slide");

    IZoomFrame firstZoomFrame = overviewSlide.getShapes().addZoomFrame(20, 20, 250, 200, secondSlide);
    IZoomFrame secondZoomFrame = overviewSlide.getShapes().addZoomFrame(200, 250, 250, 200, thirdSlide);

    IPPImage previewImage;
    IImage image = Images.fromFile("image.png");
    try {
        previewImage = presentation.getImages().addImage(image);
    } finally {
        image.dispose();
    }

    firstZoomFrame.setZoomImage(previewImage);

    secondZoomFrame.getLineFormat().setWidth(5);
    secondZoomFrame.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    secondZoomFrame.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color.rgb(255, 105, 180));
    secondZoomFrame.getLineFormat().setDashStyle(LineDashStyle.DashDot);

    secondZoomFrame.setShowBackground(false);

    presentation.save("presentation.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **FAQ**

**How do I return to the overview slide after viewing a slide?**

Call [IZoomObject.setReturnToParent](https://reference.aspose.com/slides/androidjava/com.aspose.slides/izoomobject/#setReturnToParent-boolean-) with `true` to return to the originating slide after the target content is shown.

**How do I change the transition duration?**

Use [IZoomObject.setTransitionDuration](https://reference.aspose.com/slides/androidjava/com.aspose.slides/izoomobject/#setTransitionDuration-float-) to control the transition duration in seconds.

**Are there limits on how many zoom objects a presentation can contain?**

There is no hard API limit documented. Practical limits depend on overall presentation complexity and the viewer's performance. You can add many zoom frames, but consider file size and rendering time.
