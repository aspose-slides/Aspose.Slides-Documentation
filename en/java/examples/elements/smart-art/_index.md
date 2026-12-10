---
title: SmartArt
type: docs
weight: 140
url: /java/examples/elements/smart-art/
keywords:
- code example
- SmartArt
- PowerPoint
- presentation
- Java
- Aspose.Slides
description: "Add, find, and remove SmartArt and change the diagram layout in PPTX using Aspose.Slides for Java."
---

This article demonstrates how to add SmartArt graphics, access them, remove them, and change layouts using **Aspose.Slides for Java**.

[Download the complete Maven project](example.zip) and extract it into a writable folder. Use the JDK and Maven versions in the [Java setup guide](/slides/java/examples/getting-started/).

Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=RunAll"` from the extracted folder to run every example. To run one example, replace `RunAll` with the class name shown in its code. Each program writes its own file under `output/` and checks the saved presentation after reopening it.

## **Add SmartArt**

Insert a SmartArt graphic using one of the built-in layouts.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class AddSmartArt {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "smart-art-1.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            ISmartArt smartArt = slide.getShapes().addSmartArt(50, 50, 400, 300, SmartArtLayoutType.BasicProcess);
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
        Files.writeString(Path.of("output", "smart-art-1.json"), "{\"recipe\": \"smart-art-1\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IShapeCollection shapes = deck.getSlides().get_Item(0).getShapes();
        require(shapes.get_Item(0) instanceof ISmartArt item && item.getLayout() == SmartArtLayoutType.BasicProcess && item.getAllNodes().size() > 0, "Expected Basic Process nodes");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Access SmartArt**

Retrieve the first SmartArt object on a slide.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class AccessSmartArt {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "smart-art-2.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            ISmartArt smartArt = slide.getShapes().addSmartArt(50, 50, 400, 300, SmartArtLayoutType.BasicProcess);

            ISmartArt firstSmartArt = null;
            for (IShape shape : slide.getShapes()) {
                if (shape instanceof ISmartArt) {
                    firstSmartArt = (ISmartArt) shape;
                    break;
                }
            }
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
        Files.writeString(Path.of("output", "smart-art-2.json"), "{\"recipe\": \"smart-art-2\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IShapeCollection shapes = deck.getSlides().get_Item(0).getShapes();
        require(shapes.get_Item(0) instanceof ISmartArt item && item.getLayout() == SmartArtLayoutType.BasicProcess, "Expected to find the SmartArt");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Remove SmartArt**

Delete a SmartArt shape from the slide.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class RemoveSmartArt {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "smart-art-3.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            ISmartArt smartArt = slide.getShapes().addSmartArt(50, 50, 400, 300, SmartArtLayoutType.BasicProcess);

            slide.getShapes().remove(smartArt);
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
        Files.writeString(Path.of("output", "smart-art-3.json"), "{\"recipe\": \"smart-art-3\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IShapeCollection shapes = deck.getSlides().get_Item(0).getShapes();
        require(java.util.Arrays.stream(shapes.toArray()).noneMatch(ISmartArt.class::isInstance), "Removed SmartArt must be absent");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Change SmartArt Layout**

Update the layout type of an existing SmartArt graphic.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class ChangeSmartArtLayout {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "smart-art-4.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            ISmartArt smartArt = slide.getShapes().addSmartArt(50, 50, 400, 300, SmartArtLayoutType.BasicBlockList);
            smartArt.setLayout(SmartArtLayoutType.VerticalPictureList);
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
        Files.writeString(Path.of("output", "smart-art-4.json"), "{\"recipe\": \"smart-art-4\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IShapeCollection shapes = deck.getSlides().get_Item(0).getShapes();
        require(shapes.get_Item(0) instanceof ISmartArt item && item.getLayout() == SmartArtLayoutType.VerticalPictureList, "Expected the new layout");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```
