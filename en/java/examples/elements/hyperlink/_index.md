---
title: Hyperlink
type: docs
weight: 130
url: /java/examples/elements/hyperlink/
keywords:
- code example
- hyperlink
- PowerPoint
- presentation
- Java
- Aspose.Slides
description: "Add, find, remove, and update text hyperlinks in PPTX using Aspose.Slides for Java."
---

This article demonstrates adding, accessing, removing, and updating hyperlinks on shapes using **Aspose.Slides for Java**.

[Download the complete Maven project](example.zip) and extract it into a writable folder. Use the JDK and Maven versions in the [Java setup guide](/slides/java/examples/getting-started/).

Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=RunAll"` from the extracted folder to run every example. To run one example, replace `RunAll` with the class name shown in its code. Each program writes its own file under `output/` and checks the saved presentation after reopening it.

## **Add a Hyperlink**

Create a rectangle shape with a hyperlink pointing to an external website.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class AddHyperlink {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "hyperlink-1.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 50, 50, 150, 50);
            shape.getTextFrame().setText("Aspose");

            IParagraph paragraph = shape.getTextFrame().getParagraphs().get_Item(0);
            IPortion textPortion = paragraph.getPortions().get_Item(0);
            textPortion.getPortionFormat().setHyperlinkClick(new Hyperlink("https://www.aspose.com"));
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
        Files.writeString(Path.of("output", "hyperlink-1.json"), "{\"recipe\": \"hyperlink-1\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IAutoShape shape = (IAutoShape) deck.getSlides().get_Item(0).getShapes().get_Item(0);
        IHyperlink link = shape.getTextFrame().getParagraphs().get_Item(0).getPortions()
                .get_Item(0).getPortionFormat().getHyperlinkClick();
        require(link != null && "https://www.aspose.com".equals(link.getExternalUrl()), "Expected saved hyperlink state");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Access a Hyperlink**

Read hyperlink information from a shape's text portion.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class AccessHyperlink {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "hyperlink-2.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 50, 50, 150, 50);
            shape.getTextFrame().setText("Aspose");

            IParagraph paragraph = shape.getTextFrame().getParagraphs().get_Item(0);
            IPortion textPortion = paragraph.getPortions().get_Item(0);
            textPortion.getPortionFormat().setHyperlinkClick(new Hyperlink("https://www.aspose.com"));

            IHyperlink hyperlink = textPortion.getPortionFormat().getHyperlinkClick();
            require(hyperlink != null, "Expected result of hyperlink operation");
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
        Files.writeString(Path.of("output", "hyperlink-2.json"), "{\"recipe\": \"hyperlink-2\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IAutoShape shape = (IAutoShape) deck.getSlides().get_Item(0).getShapes().get_Item(0);
        IHyperlink link = shape.getTextFrame().getParagraphs().get_Item(0).getPortions()
                .get_Item(0).getPortionFormat().getHyperlinkClick();
        require(link != null && "https://www.aspose.com".equals(link.getExternalUrl()), "Expected saved hyperlink state");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Remove a Hyperlink**

Clear the hyperlink from a shape's text.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class RemoveHyperlink {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "hyperlink-3.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 50, 50, 150, 50);
            shape.getTextFrame().setText("Aspose");

            IParagraph paragraph = shape.getTextFrame().getParagraphs().get_Item(0);
            IPortion textPortion = paragraph.getPortions().get_Item(0);
            textPortion.getPortionFormat().setHyperlinkClick(new Hyperlink("https://www.aspose.com"));

            textPortion.getPortionFormat().setHyperlinkClick(null);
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
        Files.writeString(Path.of("output", "hyperlink-3.json"), "{\"recipe\": \"hyperlink-3\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IAutoShape shape = (IAutoShape) deck.getSlides().get_Item(0).getShapes().get_Item(0);
        IHyperlink link = shape.getTextFrame().getParagraphs().get_Item(0).getPortions()
                .get_Item(0).getPortionFormat().getHyperlinkClick();
        require(link == null, "Expected saved hyperlink state");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Update a Hyperlink**

Change the target of an existing hyperlink. Use `HyperlinkManager` to modify text that already contains a hyperlink, which mimics how PowerPoint updates hyperlinks safely.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class UpdateHyperlink {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "hyperlink-4.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 50, 50, 150, 50);
            shape.getTextFrame().setText("Aspose");

            IParagraph paragraph = shape.getTextFrame().getParagraphs().get_Item(0);
            IPortion textPortion = paragraph.getPortions().get_Item(0);
            textPortion.getPortionFormat().setHyperlinkClick(new Hyperlink("https://old.example.com"));

            // Changing a hyperlink inside existing text should be done via
            // HyperlinkManager rather than setting the property directly.
            // This mimics how PowerPoint safely updates hyperlinks.
            textPortion.getPortionFormat().getHyperlinkManager().setExternalHyperlinkClick("https://new.example.com");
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
        Files.writeString(Path.of("output", "hyperlink-4.json"), "{\"recipe\": \"hyperlink-4\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IAutoShape shape = (IAutoShape) deck.getSlides().get_Item(0).getShapes().get_Item(0);
        IHyperlink link = shape.getTextFrame().getParagraphs().get_Item(0).getPortions()
                .get_Item(0).getPortionFormat().getHyperlinkClick();
        require(link != null && "https://new.example.com".equals(link.getExternalUrl()), "Expected saved hyperlink state");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```
