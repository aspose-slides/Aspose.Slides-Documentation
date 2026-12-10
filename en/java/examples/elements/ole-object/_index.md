---
title: OLE Object
type: docs
weight: 210
url: /java/examples/elements/ole-object/
keywords:
- code example
- OLE object
- PowerPoint
- presentation
- Java
- Aspose.Slides
description: "Embed a PDF as an OLE object in PPTX, find or remove its frame, and replace its data with a PNG using Aspose.Slides for Java."
---

This article demonstrates embedding a file as an OLE object and updating its data using **Aspose.Slides for Java**.

[Download the complete Maven project](example.zip) and extract it into a writable folder. Use the JDK and Maven versions in the [Java setup guide](/slides/java/examples/getting-started/).

Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=RunAll"` from the extracted folder to run every example. To run one example, replace `RunAll` with the class name shown in its code. Each program writes its own file under `output/` and checks the saved presentation after reopening it.

The fixture folder contains the PDF and PNG used for the embedded OLE data. The program checks the original bytes because an OLE container can report a generic filename extension after reopening.

## **Add an OLE Object**

Embed a PDF file into the presentation.

```java
import com.aspose.slides.*;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;

public class AddOleObject {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "ole-object-1.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            byte[] pdfData = Files.readAllBytes(Paths.get("fixtures/sample.pdf"));
            IOleEmbeddedDataInfo dataInfo = new OleEmbeddedDataInfo(pdfData, "pdf");
            IOleObjectFrame oleFrame = slide.getShapes().addOleObjectFrame(20, 20, 50, 50, dataInfo);
            verify(presentation);
            presentation.save(output.toString(), SaveFormat.Pptx);
        } finally {
            presentation.dispose();
        }
        Presentation reopened = new Presentation(output.toString());
        try {
            verify(reopened);
        } finally {
            reopened.dispose();
        }
        Files.writeString(Path.of("output", "ole-object-1.json"), "{\"recipe\": \"ole-object-1\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IShapeCollection shapes = deck.getSlides().get_Item(0).getShapes();
        require(shapes.get_Item(0) instanceof IOleObjectFrame item && java.util.Arrays.equals(item.getEmbeddedData().getEmbeddedFileData(), Files.readAllBytes(Path.of("fixtures/sample.pdf"))), "Expected the exact fixture bytes in the OLE frame");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Access an OLE Object**

Retrieve the first OLE object frame on a slide.

```java
import com.aspose.slides.*;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;

public class AccessOleObject {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "ole-object-2.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            byte[] pdfData = Files.readAllBytes(Paths.get("fixtures/sample.pdf"));
            IOleEmbeddedDataInfo dataInfo = new OleEmbeddedDataInfo(pdfData, "pdf");
            IOleObjectFrame oleFrame = slide.getShapes().addOleObjectFrame(20, 20, 50, 50, dataInfo);

            IOleObjectFrame firstOleFrame = null;
            for (IShape shape : slide.getShapes()) {
                if (shape instanceof IOleObjectFrame) {
                    firstOleFrame = (IOleObjectFrame) shape;
                    break;
                }
            }
            require(firstOleFrame != null, "Expected result of ole-object operation");
            verify(presentation);
            presentation.save(output.toString(), SaveFormat.Pptx);
        } finally {
            presentation.dispose();
        }
        Presentation reopened = new Presentation(output.toString());
        try {
            verify(reopened);
        } finally {
            reopened.dispose();
        }
        Files.writeString(Path.of("output", "ole-object-2.json"), "{\"recipe\": \"ole-object-2\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IShapeCollection shapes = deck.getSlides().get_Item(0).getShapes();
        require(shapes.get_Item(0) instanceof IOleObjectFrame item && java.util.Arrays.equals(item.getEmbeddedData().getEmbeddedFileData(), Files.readAllBytes(Path.of("fixtures/sample.pdf"))), "Expected the exact fixture bytes in the OLE frame");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Remove an OLE Object**

Delete an embedded OLE object from the slide.

```java
import com.aspose.slides.*;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;

public class RemoveOleObject {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "ole-object-3.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            byte[] pdfData = Files.readAllBytes(Paths.get("fixtures/sample.pdf"));
            IOleEmbeddedDataInfo dataInfo = new OleEmbeddedDataInfo(pdfData, "pdf");
            IOleObjectFrame oleFrame = slide.getShapes().addOleObjectFrame(20, 20, 50, 50, dataInfo);
            
            slide.getShapes().remove(oleFrame);
            verify(presentation);
            presentation.save(output.toString(), SaveFormat.Pptx);
        } finally {
            presentation.dispose();
        }
        Presentation reopened = new Presentation(output.toString());
        try {
            verify(reopened);
        } finally {
            reopened.dispose();
        }
        Files.writeString(Path.of("output", "ole-object-3.json"), "{\"recipe\": \"ole-object-3\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IShapeCollection shapes = deck.getSlides().get_Item(0).getShapes();
        require(java.util.Arrays.stream(shapes.toArray()).noneMatch(IOleObjectFrame.class::isInstance), "Removed OLE object must be absent");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Update OLE Object Data**

Replace the data embedded in an existing OLE object.

```java
import com.aspose.slides.*;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;

public class UpdateOleObjectData {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "ole-object-4.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);
            
            byte[] pdfData = Files.readAllBytes(Paths.get("fixtures/sample.pdf"));
            OleEmbeddedDataInfo dataInfo = new OleEmbeddedDataInfo(pdfData, "pdf");
            IOleObjectFrame oleFrame = slide.getShapes().addOleObjectFrame(20, 20, 50, 50, dataInfo);

            byte[] newData = Files.readAllBytes(Paths.get("fixtures/picture.png"));
            OleEmbeddedDataInfo newDataInfo = new OleEmbeddedDataInfo(newData, "png");
            oleFrame.setEmbeddedData(newDataInfo);
            verify(presentation);
            presentation.save(output.toString(), SaveFormat.Pptx);
        } finally {
            presentation.dispose();
        }
        Presentation reopened = new Presentation(output.toString());
        try {
            verify(reopened);
        } finally {
            reopened.dispose();
        }
        Files.writeString(Path.of("output", "ole-object-4.json"), "{\"recipe\": \"ole-object-4\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IShapeCollection shapes = deck.getSlides().get_Item(0).getShapes();
        require(shapes.get_Item(0) instanceof IOleObjectFrame item && java.util.Arrays.equals(item.getEmbeddedData().getEmbeddedFileData(), Files.readAllBytes(Path.of("fixtures/picture.png"))), "Expected the exact fixture bytes in the OLE frame");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```
