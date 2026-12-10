---
title: Slide
type: docs
weight: 10
url: /java/examples/elements/slide/
keywords:
- code example
- slide
- PowerPoint
- presentation
- Java
- Aspose.Slides
description: "Add, access, clone, reorder, and remove slides in PPTX using Aspose.Slides for Java."
---

This article provides a series of examples that demonstrate how to work with slides using **Aspose.Slides for Java**. You’ll learn how to add, access, clone, reorder, and remove slides using the `Presentation` class.

Each example below includes a brief explanation followed by a code snippet in Java.

[Download the complete Maven project](example.zip) and extract it into a writable folder. Use the JDK and Maven versions in the [Java setup guide](/slides/java/examples/getting-started/).

Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=RunAll"` from the extracted folder to run every example. To run one example, replace `RunAll` with the class name shown in its code. Each program writes its own file under `output/` and checks the saved presentation after reopening it.

## **Add a Slide**

To add a new slide, you must first select a layout. In this example, we use the `Blank` layout and add an empty slide to the presentation.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class AddSlide {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "slide-1.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ILayoutSlide blankLayout = presentation.getLayoutSlides().getByType(SlideLayoutType.Blank);

            presentation.getSlides().addEmptySlide(blankLayout);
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
        Files.writeString(Path.of("output", "slide-1.json"), "{\"recipe\": \"slide-1\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        require(deck.getSlides().size() == 2 && deck.getSlides().get_Item(1).getLayoutSlide().getLayoutType() == SlideLayoutType.Blank, "Expected a second slide with the Blank layout");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

> 💡 **Note:** Each slide layout is derived from a master slide, which defines the overall design and placeholder structure. The image below illustrates how master slides and their associated layouts are organized in PowerPoint.

![Master and Layout Relationship](master-layout-slide.png)

## **Access Slides by Index**

You can access slides using their index, or find a slide’s index based on a reference. This is useful for iterating through or modifying specific slides.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class AccessSlide {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "slide-2.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            // Add another empty slide.
            ILayoutSlide blankLayout = presentation.getLayoutSlides().getByType(SlideLayoutType.Blank);
            presentation.getSlides().addEmptySlide(blankLayout);

            // Access slides by index.
            ISlide firstSlide = presentation.getSlides().get_Item(0);
            ISlide secondSlide = presentation.getSlides().get_Item(1);

            // Get slide index from a reference, then access it by index.
            int secondSlideIndex = presentation.getSlides().indexOf(secondSlide);
            ISlide secondSlideByIndex = presentation.getSlides().get_Item(secondSlideIndex);
            require(firstSlide != secondSlide && secondSlideIndex == 1 && secondSlideByIndex == secondSlide, "Expected result of slide operation");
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
        Files.writeString(Path.of("output", "slide-2.json"), "{\"recipe\": \"slide-2\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        require(deck.getSlides().get_Item(0).getSlideNumber() == 1 && deck.getSlides().get_Item(1).getSlideNumber() == 2, "Expected two slides in the original order");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Clone a Slide**

This example demonstrates how to clone an existing slide. The cloned slide is automatically added to the end of the slide collection.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class CloneSlide {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "slide-3.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide firstSlide = presentation.getSlides().get_Item(0);

            firstSlide.getShapes().addAutoShape(ShapeType.Ellipse, 20, 20, 100, 70);
            ISlide clonedSlide = presentation.getSlides().addClone(firstSlide);

            int clonedSlideIndex = presentation.getSlides().indexOf(clonedSlide);
            require(clonedSlideIndex == 1, "Expected result of slide operation");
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
        Files.writeString(Path.of("output", "slide-3.json"), "{\"recipe\": \"slide-3\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        require(deck.getSlides().size() == 2 && deck.getSlides().get_Item(0).getShapes().get_Item(0) instanceof IAutoShape original && original.getShapeType() == ShapeType.Ellipse && deck.getSlides().get_Item(1).getShapes().get_Item(0) instanceof IAutoShape clone && clone.getShapeType() == ShapeType.Ellipse, "Expected the original slide and its cloned ellipse");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Reorder Slides**

You can change the order of slides by moving one to a new index. In this case, we move a cloned slide to the first position.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class ReorderSlide {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "slide-4.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide firstSlide = presentation.getSlides().get_Item(0);

            ISlide clonedSlide = presentation.getSlides().addClone(firstSlide);

            clonedSlide.getShapes().addAutoShape(ShapeType.Rectangle, 30, 30, 100, 70).setName("Clone marker");
            presentation.getSlides().reorder(0, clonedSlide);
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
        Files.writeString(Path.of("output", "slide-4.json"), "{\"recipe\": \"slide-4\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        require(deck.getSlides().size() == 2 && java.util.Arrays.stream(deck.getSlides().get_Item(0).getShapes().toArray()).anyMatch(shape -> "Clone marker".equals(shape.getName())) && java.util.Arrays.stream(deck.getSlides().get_Item(1).getShapes().toArray()).noneMatch(shape -> "Clone marker".equals(shape.getName())), "Expected the marked clone to precede the original");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Remove a Slide**

To remove a slide, simply reference it and call `remove`. This example adds a second slide and then removes the original, leaving only the new one.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class RemoveSlide {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "slide-5.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ILayoutSlide blankLayout = presentation.getLayoutSlides().getByType(SlideLayoutType.Blank);
            ISlide secondSlide = presentation.getSlides().addEmptySlide(blankLayout);

            secondSlide.getShapes().addAutoShape(ShapeType.Ellipse, 20, 20, 100, 70);
            ISlide firstSlide = presentation.getSlides().get_Item(0);
            presentation.getSlides().remove(firstSlide);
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
        Files.writeString(Path.of("output", "slide-5.json"), "{\"recipe\": \"slide-5\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        require(deck.getSlides().size() == 1 && deck.getSlides().get_Item(0).getShapes().get_Item(0) instanceof IAutoShape marker && marker.getShapeType() == ShapeType.Ellipse, "Expected only the second slide to remain");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```
