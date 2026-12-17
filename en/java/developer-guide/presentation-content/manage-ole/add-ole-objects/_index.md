---
title: Add and Configure OLE Objects in Presentations in Java
linktitle: Add and Configure OLE Objects
type: docs
weight: 10
url: /java/add-ole-objects/
keywords:
- OLE object
- embed file
- link file
- OLE object frame
- OLE icon
- OLE title
- automatic update
- PowerPoint
- presentation
- Java
- Aspose.Slides
description: "Embed files or link Excel workbooks in PowerPoint slides with Aspose.Slides for Java. Set file types, customize icons and captions, and control link updates."
---

## **Overview**

Object Linking and Embedding (OLE) lets a PowerPoint slide contain an object created in another application, such as a chart from an Excel workbook. An embedded object stores its data in the presentation. A linked object refers to an external file.

PowerPoint can display the object as an icon or show a preview of its contents. Double-clicking the object activates it for editing when the associated application is available. [Aspose.Slides for Java](https://products.aspose.com/slides/java/) represents both embedded and linked objects as an [OleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/oleobjectframe/).

To inspect a link, replace embedded data, or extract files, see [Manage Existing OLE Objects](/slides/java/manage-existing-ole-objects/).

## **Add OLE Object Frames to Slides**

To embed an Excel workbook with a chart, pass the workbook bytes and the `xlsx` extension to [OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/). The extension identifies the file type so PowerPoint can select the associated application. In this example, [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) places the workbook on the first slide and sizes the frame to cover the slide.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.awt.geom.Dimension2D;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);
    Dimension2D slideSize = presentation.getSlideSize().getSize();

    byte[] bytes = Files.readAllBytes(Paths.get("book.xlsx"));
    OleEmbeddedDataInfo data = new OleEmbeddedDataInfo(bytes, "xlsx");
    slide.getShapes().addOleObjectFrame(0, 0, (float) slideSize.getWidth(), (float) slideSize.getHeight(), data);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Add Linked OLE Object Frames**

The linked overload of [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-java.lang.String-java.lang.String-) takes an OLE class identifier and the path to the source file. Here, `Excel.Sheet.12` identifies an Excel workbook. The example places a 200 × 150-point frame 20 points from the top and left edges of the first slide. The workbook must remain accessible at the stored path for PowerPoint to open it.

```java
import com.aspose.slides.*;
import java.nio.file.Paths;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    String workbookPath = Paths.get("book.xlsx").toAbsolutePath().normalize().toString();
    slide.getShapes().addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", workbookPath);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Embed Other File Types in Slides**

You can embed HTML documents, PDFs, and ZIP archives. This example uses [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) to place `sample.html` and `sample.zip` in separate frames on the first slide. Calling [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) with `true` displays each file as an icon that the reader can double-click to open in an associated application.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Paths;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    byte[] htmlBytes = Files.readAllBytes(Paths.get("sample.html"));
    OleEmbeddedDataInfo htmlData = new OleEmbeddedDataInfo(htmlBytes, "html");
    IOleObjectFrame htmlFrame = slide.getShapes().addOleObjectFrame(150, 120, 50, 50, htmlData);
    htmlFrame.setObjectIcon(true);

    byte[] zipBytes = Files.readAllBytes(Paths.get("sample.zip"));
    OleEmbeddedDataInfo zipData = new OleEmbeddedDataInfo(zipBytes, "zip");
    IOleObjectFrame zipFrame = slide.getShapes().addOleObjectFrame(150, 220, 50, 50, zipData);
    zipFrame.setObjectIcon(true);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Set File Types for Embedded Objects**

The extension in [OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/) describes the format of the supplied bytes. If the first shape on the first slide of `sample.pptx` already contains a ZIP archive with an incorrect extension, use [setEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) to correct its type. The example prints the current extension and saves the same archive bytes with the `zip` extension.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (frame.isObjectLink()) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }

    IOleEmbeddedDataInfo data = frame.getEmbeddedData();
    byte[] bytes = data == null ? null : data.getEmbeddedFileData();
    if (bytes == null || bytes.length == 0) {
        System.out.println("The frame contains no embedded file data.");
        return;
    }

    System.out.println("Current embedded file extension: " + data.getEmbeddedFileExtension());
    OleEmbeddedDataInfo archiveData = new OleEmbeddedDataInfo(bytes, "zip");
    frame.setEmbeddedData(archiveData);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Set Icon Images and Titles for Embedded Objects**

To customize the icon for an embedded object, assign an image from the presentation's image collection through the picture format returned by [getSubstitutePictureFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getSubstitutePictureFormat--) and set the caption with [setSubstitutePictureTitle](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setSubstitutePictureTitle-java.lang.String-). The example uses `image.png` for the first shape on the first slide of `sample.pptx` and calls [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) with `true` to display the icon and caption.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Paths;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (frame.isObjectLink()) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }

    byte[] imageBytes = Files.readAllBytes(Paths.get("image.png"));
    IPPImage iconImage = presentation.getImages().addImage(imageBytes);
    frame.setObjectIcon(true);
    frame.getSubstitutePictureFormat().getPicture().setImage(iconImage);
    frame.setSubstitutePictureTitle("Embedded workbook");

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Prevent an OLE Object Frame from Being Resized and Repositioned**

When PowerPoint refreshes a linked object's preview, the frame can move or change size. Call [setUpdateAutomatic](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setUpdateAutomatic-boolean-) with `false` to request manual updates for that link. The example applies this setting to the first shape on the first slide of `sample.pptx` when it is a linked OLE frame.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not a linked OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (!frame.isObjectLink()) {
        System.out.println("The first shape is not a linked OLE object.");
        return;
    }

    frame.setUpdateAutomatic(false);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **FAQ**

**What appears when I export an OLE object to PDF or an image?**

The export shows the icon or preview image visible on the slide. To control its appearance, set a custom preview before exporting. To include the embedded file as a PDF attachment, call [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/java/com.aspose.slides/pdfoptions/#setIncludeOleData-boolean-) with `true`. This option is disabled by default. See [Preserve Embedded OLE Files as PDF Attachments](/slides/java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**How can I prevent accidental changes to an OLE frame in PowerPoint?**

Apply [shape-level locks](/slides/java/applying-protection-to-presentation/) to restrict actions such as moving or resizing the frame.

**Why does a linked Excel object move or change size when I open the presentation?**

PowerPoint may refresh the preview using the dimensions of the linked worksheet range. To keep the dimensions consistent, fit the frame to the range or scale the range to a fixed frame and provide a matching preview. See [Working Solution for Worksheet Resizing](/slides/java/working-solution-for-worksheet-resizing/).
