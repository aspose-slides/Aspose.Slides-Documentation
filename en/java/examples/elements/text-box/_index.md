---
title: Text Box
type: docs
weight: 40
url: /java/examples/elements/text-box/
keywords:
- code example
- textbox
- PowerPoint
- presentation
- Java
- Aspose.Slides
description: "Create text boxes and find or remove them by a text prefix in PPTX using Aspose.Slides for Java."
---

In Aspose.Slides, a **text box** is represented by an `AutoShape`. Nearly any shape can contain text, but a typical text box has no fill or border and displays only text.

This guide explains how to add, access, and remove text boxes programmatically.

[Download the complete Maven project](example.zip) and extract it into a writable folder. Use the JDK and Maven versions in the [Java setup guide](/slides/java/examples/getting-started/).

Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=RunAll"` from the extracted folder to run every example. To run one example, replace `RunAll` with the class name shown in its code. Each program writes its own file under `output/` and checks the saved presentation after reopening it.

## **Add a Text Box**

A text box is simply an `AutoShape` with no fill or border and some formatted text. Here's how to create one:

```java
import com.aspose.slides.*;
import java.awt.Color;
import java.nio.file.Files;
import java.nio.file.Path;

public class AddTextBox {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "text-box-1.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            // Create a rectangle shape (defaults to filled with border and no text).
            IAutoShape textBox = slide.getShapes().addAutoShape(ShapeType.Rectangle, 50, 75, 150, 100);

            // Remove fill and border to make it look like a typical text box.
            textBox.getFillFormat().setFillType(FillType.NoFill);
            textBox.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

            // Set text formatting.
            IParagraph paragraph = textBox.getTextFrame().getParagraphs().get_Item(0);
            IPortionFormat textFormat = paragraph.getParagraphFormat().getDefaultPortionFormat();
            textFormat.getFillFormat().setFillType(FillType.Solid);
            textFormat.getFillFormat().getSolidFillColor().setColor(Color.BLACK);

            // Assign the actual text content.
            textBox.getTextFrame().setText("Some text...");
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
        Files.writeString(Path.of("output", "text-box-1.json"), "{\"recipe\": \"text-box-1\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IShapeCollection shapes = deck.getSlides().get_Item(0).getShapes();
        require(shapes.get_Item(0) instanceof IAutoShape item && item.getFillFormat().getFillType() == FillType.NoFill && item.getLineFormat().getFillFormat().getFillType() == FillType.NoFill && !item.getTextFrame().getText().isBlank(), "Expected a text box without border or fill");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

> 💡 **Note:** Any `AutoShape` that contains a non-empty `TextFrame` can function as a text box.

## **Access Text Boxes by Content**

These examples use the short prefix "Sl" so the search can run with evaluation text truncation. Use a valid license when searching for longer text.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class AccessTextBox {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "text-box-2.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);
            IAutoShape target = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 180, 80);
            target.setName("Target box");
            target.getTextFrame().setText("Slide planning note");
            IAutoShape keep = slide.getShapes().addAutoShape(ShapeType.Rectangle, 220, 20, 180, 80);
            keep.setName("Keep box");
            keep.getTextFrame().setText("Quarterly summary");
            int matches = 0;
            for (IShape shape : slide.getShapes()) {
                if (shape instanceof IAutoShape box && box.getTextFrame() != null
                        && box.getTextFrame().getText().startsWith("Sl")) {
                    System.out.println(box.getName());
                    matches++;
                }
            }
            require(matches == 1, "Expected exactly one box with the search prefix");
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
        Files.writeString(Path.of("output", "text-box-2.json"), "{\"recipe\": \"text-box-2\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IShapeCollection shapes = deck.getSlides().get_Item(0).getShapes();
        require(java.util.Arrays.stream(shapes.toArray()).anyMatch(item -> "Target box".equals(item.getName())) && java.util.Arrays.stream(shapes.toArray()).anyMatch(item -> "Keep box".equals(item.getName())), "Expected the match and the untouched box");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Remove Text Boxes by Content**

This example removes the matching text box and keeps the other one.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;

public class RemoveTextBox {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "text-box-3.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);
            IAutoShape target = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 180, 80);
            target.setName("Target box");
            target.getTextFrame().setText("Slide planning note");
            IAutoShape keep = slide.getShapes().addAutoShape(ShapeType.Rectangle, 220, 20, 180, 80);
            keep.setName("Keep box");
            keep.getTextFrame().setText("Quarterly summary");
            List<IShape> matches = new ArrayList<>();
            for (IShape shape : slide.getShapes()) {
                if (shape instanceof IAutoShape box && box.getTextFrame() != null
                        && box.getTextFrame().getText().startsWith("Sl")) {
                    matches.add(box);
                }
            }
            require(matches.size() == 1, "Expected exactly one text box to remove");
            for (IShape shape : matches) {
                slide.getShapes().remove(shape);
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
        Files.writeString(Path.of("output", "text-box-3.json"), "{\"recipe\": \"text-box-3\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IShapeCollection shapes = deck.getSlides().get_Item(0).getShapes();
        require(!(java.util.Arrays.stream(shapes.toArray()).anyMatch(item -> "Target box".equals(item.getName()))) && java.util.Arrays.stream(shapes.toArray()).anyMatch(item -> "Keep box".equals(item.getName())), "Expected the matching box removed and the other preserved");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

> 💡 **Tip:** Always create a copy of the shape collection before modifying it during iteration to avoid collection modification errors.
