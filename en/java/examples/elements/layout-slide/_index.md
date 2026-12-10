---
title: Layout Slide
type: docs
weight: 20
url: /java/examples/elements/layout-slide/
keywords:
- code example
- layout slide
- PowerPoint
- presentation
- Java
- Aspose.Slides
description: "Create, find, remove, and clone slide layouts in PPTX using Aspose.Slides for Java."
---

This article demonstrates how to work with **Layout Slides** in Aspose.Slides for Java. A layout slide defines the design and formatting inherited by normal slides. You can add, access, clone, and remove layout slides, as well as clean up unused ones to reduce presentation size.

[Download the complete Maven project](example.zip) and extract it into a writable folder. Use the JDK and Maven versions in the [Java setup guide](/slides/java/examples/getting-started/).

Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=RunAll"` from the extracted folder to run every example. To run one example, replace `RunAll` with the class name shown in its code. Each program writes its own file under `output/` and checks the saved presentation after reopening it.

## **Add a Layout Slide**

You can create a custom layout slide to define reusable formatting. For example, you might add a text box that appears on all slides using this layout.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class AddLayoutSlide {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "layout-slide-1.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            IMasterSlide masterSlide = presentation.getMasters().get_Item(0);

            // Create a layout slide with a blank layout type and a custom name.
            ILayoutSlide layoutSlide = presentation.getLayoutSlides().add(masterSlide, SlideLayoutType.Blank, "Main layout");

            // Add a text box to the layout slide.
            IAutoShape layoutTextBox = layoutSlide.getShapes().addAutoShape(ShapeType.Rectangle, 75, 75, 150, 150);
            layoutTextBox.getTextFrame().setText("Layout Slide Text");

            // Add two slides using this layout; both will inherit the text from the layout.
            presentation.getSlides().addEmptySlide(layoutSlide);
            presentation.getSlides().addEmptySlide(layoutSlide);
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
        Files.writeString(Path.of("output", "layout-slide-1.json"), "{\"recipe\": \"layout-slide-1\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        require(deck.getSlides().size() == 3 && "Main layout".equals(deck.getSlides().get_Item(1).getLayoutSlide().getName()) && "Main layout".equals(deck.getSlides().get_Item(2).getLayoutSlide().getName()), "Expected two slides based on the new layout");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

> 💡 **Note 1:** Layout slides act as templates for individual slides. You can define common elements once and reuse them across many slides.

> 💡 **Note 2:** When you add shapes or text to a layout slide, all slides based on that layout will display this shared content automatically.
> The screenshot below shows two slides, each inheriting a text box from the same layout slide.

![Slides Inheriting Layout Content](layout-slide-result.png)

## **Access a Layout Slide**

Layout slides can be accessed by index or by layout type (e.g., `Blank`, `Title`, `SectionHeader`, etc.).

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class AccessLayoutSlide {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "layout-slide-2.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            // Access a layout slide by index.
            ILayoutSlide firstLayoutSlide = presentation.getLayoutSlides().get_Item(0);

            // Access a layout slide by type.
            ILayoutSlide blankLayoutSlide = presentation.getLayoutSlides().getByType(SlideLayoutType.Blank);
            require(firstLayoutSlide != null && blankLayoutSlide != null, "Expected result of layout-slide operation");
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
        Files.writeString(Path.of("output", "layout-slide-2.json"), "{\"recipe\": \"layout-slide-2\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IGlobalLayoutSlideCollection layouts = deck.getLayoutSlides();
        require(layouts.get_Item(0) != null && layouts.getByType(SlideLayoutType.Blank) != null, "Expected both layout lookups to succeed");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Remove a Layout Slide**

You can remove a specific layout slide if it's no longer needed.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class RemoveLayoutSlide {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "layout-slide-3.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            IMasterSlide master = presentation.getMasters().get_Item(0);
            ILayoutSlide temporary = presentation.getLayoutSlides().add(master, SlideLayoutType.Custom, "Temporary layout");
            presentation.getLayoutSlides().remove(temporary);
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
        Files.writeString(Path.of("output", "layout-slide-3.json"), "{\"recipe\": \"layout-slide-3\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IGlobalLayoutSlideCollection layouts = deck.getLayoutSlides();
        require(java.util.stream.IntStream.range(0, layouts.size()).mapToObj(layouts::get_Item).noneMatch(layout -> "Temporary layout".equals(layout.getName())), "Removed layout must be absent");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Remove Unused Layout Slides**

To reduce the presentation size, you may want to remove layout slides that are not used by any normal slides.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class RemoveUnusedLayoutSlides {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "layout-slide-4.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            // Automatically removes all layout slides not referenced by any slide.
            IMasterSlide master = presentation.getMasters().get_Item(0);
            presentation.getLayoutSlides().add(master, SlideLayoutType.Custom, "Unused layout");
            presentation.getLayoutSlides().removeUnused();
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
        Files.writeString(Path.of("output", "layout-slide-4.json"), "{\"recipe\": \"layout-slide-4\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IGlobalLayoutSlideCollection layouts = deck.getLayoutSlides();
        require(java.util.stream.IntStream.range(0, layouts.size()).mapToObj(layouts::get_Item).noneMatch(layout -> "Unused layout".equals(layout.getName())) && deck.getSlides().get_Item(0).getLayoutSlide() != null, "Unused layout must be removed and the active layout must remain");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Clone a Layout Slide**

You can duplicate a layout slide using the `addClone` method.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class CloneLayoutSlides {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "layout-slide-5.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            // Get an existing layout slide by type.
            ILayoutSlide blankLayoutSlide = presentation.getLayoutSlides().getByType(SlideLayoutType.Blank);

            // Clone the layout slide to the end of the layout slide collection.
            ILayoutSlide clonedLayoutSlide = presentation.getLayoutSlides().addClone(blankLayoutSlide);
            clonedLayoutSlide.setName("Cloned layout");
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
        Files.writeString(Path.of("output", "layout-slide-5.json"), "{\"recipe\": \"layout-slide-5\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IGlobalLayoutSlideCollection layouts = deck.getLayoutSlides();
        require(java.util.stream.IntStream.range(0, layouts.size()).mapToObj(layouts::get_Item).anyMatch(layout -> "Cloned layout".equals(layout.getName()) && layout.getLayoutType() == SlideLayoutType.Blank), "Expected the named Blank clone");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

> ✅ **Summary:** Layout slides are powerful tools for managing consistent formatting across slides. Aspose.Slides allows full control over creating, managing, and optimizing layout slides.
