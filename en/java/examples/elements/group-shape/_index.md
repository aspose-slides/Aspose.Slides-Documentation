---
title: Group Shape
type: docs
weight: 170
url: /java/examples/elements/group-shape/
keywords:
- code example
- group shape
- PowerPoint
- presentation
- Java
- Aspose.Slides
description: "Group and ungroup shapes, find a group, and remove a group in PPTX using Aspose.Slides for Java."
---

Examples for creating groups of shapes, accessing them, ungrouping, and removal using **Aspose.Slides for Java**.

[Download the complete Maven project](example.zip) and extract it into a writable folder. Use the JDK and Maven versions in the [Java setup guide](/slides/java/examples/getting-started/).

Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=RunAll"` from the extracted folder to run every example. To run one example, replace `RunAll` with the class name shown in its code. Each program writes its own file under `output/` and checks the saved presentation after reopening it.

## **Add a Group Shape**

Create a group containing two basic shapes.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class AddGroupShape {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "group-shape-1.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            IGroupShape group = slide.getShapes().addGroupShape();
            group.getShapes().addAutoShape(ShapeType.Rectangle, 0, 0, 50, 50);
            group.getShapes().addAutoShape(ShapeType.Ellipse, 60, 0, 50, 50);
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
        Files.writeString(Path.of("output", "group-shape-1.json"), "{\"recipe\": \"group-shape-1\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IShapeCollection shapes = deck.getSlides().get_Item(0).getShapes();
        require(shapes.get_Item(0) instanceof IGroupShape item && item.getShapes().size() == 2, "Expected two shapes in the group");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Access a Group Shape**

Retrieve the first group shape from a slide.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class AccessGroupShape {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "group-shape-2.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            IGroupShape group = slide.getShapes().addGroupShape();
            group.getShapes().addAutoShape(ShapeType.Rectangle, 0, 0, 50, 50);

            IGroupShape firstGroup = null;
            for (IShape shape : slide.getShapes()) {
                if (shape instanceof IGroupShape) {
                    firstGroup = (IGroupShape) shape;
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
        Files.writeString(Path.of("output", "group-shape-2.json"), "{\"recipe\": \"group-shape-2\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IShapeCollection shapes = deck.getSlides().get_Item(0).getShapes();
        require(shapes.get_Item(0) instanceof IGroupShape item && item.getShapes().size() == 1, "Expected to find a one-child group");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Remove a Group Shape**

Delete a group shape from the slide.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class RemoveGroupShape {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "group-shape-3.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            IGroupShape group = slide.getShapes().addGroupShape();

            slide.getShapes().remove(group);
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
        Files.writeString(Path.of("output", "group-shape-3.json"), "{\"recipe\": \"group-shape-3\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IShapeCollection shapes = deck.getSlides().get_Item(0).getShapes();
        require(java.util.Arrays.stream(shapes.toArray()).noneMatch(IGroupShape.class::isInstance), "Removed group must be absent");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Ungroup Shapes**

Move shapes out of a group container.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class UngroupShapes {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "group-shape-4.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            IGroupShape group = slide.getShapes().addGroupShape();
            IAutoShape rect = group.getShapes().addAutoShape(ShapeType.Rectangle, 0, 0, 50, 50);

            // Move shape out of the group.
            slide.getShapes().addClone(rect);
            group.getShapes().remove(rect);
            slide.getShapes().remove(group);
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
        Files.writeString(Path.of("output", "group-shape-4.json"), "{\"recipe\": \"group-shape-4\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IShapeCollection shapes = deck.getSlides().get_Item(0).getShapes();
        require(shapes.get_Item(0) instanceof IAutoShape item && item.getShapeType() == ShapeType.Rectangle && java.util.Arrays.stream(shapes.toArray()).noneMatch(IGroupShape.class::isInstance), "Expected the former group child at the slide level");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```
