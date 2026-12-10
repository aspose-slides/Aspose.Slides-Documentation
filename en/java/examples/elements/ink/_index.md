---
title: Ink
type: docs
weight: 180
url: /java/examples/elements/ink/
keywords:
- code example
- ink
- PowerPoint
- presentation
- Java
- Aspose.Slides
description: "Read the tag on an existing ink shape and remove the shape from a PPTX presentation using Aspose.Slides for Java."
---

This article provides examples of accessing existing ink shapes and removing them using **Aspose.Slides for Java**.

> ❗ **Note:** Ink shapes represent user input from specialized devices. Aspose.Slides cannot create new ink strokes programmatically, but you can read and modify existing ink.

[Download the complete Maven project](example.zip) and extract it into a writable folder. Use the JDK and Maven versions in the [Java setup guide](/slides/java/examples/getting-started/).

Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=RunAll"` from the extracted folder to run every example. To run one example, replace `RunAll` with the class name shown in its code. Each program writes its own file under `output/` and checks the saved presentation after reopening it.

Keep the bundled tagged ink fixture in the fixtures folder when running either program.

## **Access Ink**

Read the tags from the first ink shape on a slide.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class AccessInk {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "ink-1.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation("fixtures/ink-tagged.pptx");
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            IShape shape = slide.getShapes().get_Item(0);
            if (shape instanceof IInk) {
                IInk inkShape = (IInk) shape;
                ITagCollection tags = inkShape.getCustomData().getTags();
                if (tags.size() > 0) {
                    String tagName = tags.getNameByIndex(0);
                    // Use tagName as needed.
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
        Files.writeString(Path.of("output", "ink-1.json"), "{\"recipe\": \"ink-1\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IShapeCollection shapes = deck.getSlides().get_Item(0).getShapes();
        require(shapes.get_Item(0) instanceof IInk item && item.getTraces().length == 1 && "Example Ink".equals(item.getCustomData().getTags().get_Item("ORIGIN")), "Expected one ink trace and the sample tag");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Remove Ink**

Delete an ink shape from the slide if one exists.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class RemoveInk {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "ink-2.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation("fixtures/ink-tagged.pptx");
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            IInk ink = null;
            for (IShape shape : slide.getShapes()) {
                if (shape instanceof IInk) {
                    ink = (IInk) shape;
                    break;
                }
            }
            if (ink != null) {
                slide.getShapes().remove(ink);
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
        Files.writeString(Path.of("output", "ink-2.json"), "{\"recipe\": \"ink-2\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IShapeCollection shapes = deck.getSlides().get_Item(0).getShapes();
        require(java.util.Arrays.stream(shapes.toArray()).noneMatch(IInk.class::isInstance), "Removed ink must be absent");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```
