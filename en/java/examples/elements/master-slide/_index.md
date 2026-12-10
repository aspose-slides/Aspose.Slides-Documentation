---
title: Master Slide
type: docs
weight: 30
url: /java/examples/elements/master-slide/
keywords:
- code example
- master slide
- PowerPoint
- presentation
- Java
- Aspose.Slides
description: "Add and inspect slide masters, and remove unused masters in PPTX using Aspose.Slides for Java."
---

Master slides form the top level of the slide inheritance hierarchy in PowerPoint. A **master slide** defines common design elements such as backgrounds, logos, and text formatting. **Layout slides** inherit from master slides, and **normal slides** inherit from layout slides.

This article demonstrates how to create, modify, and manage master slides using Aspose.Slides for Java.

[Download the complete Maven project](example.zip) and extract it into a writable folder. Use the JDK and Maven versions in the [Java setup guide](/slides/java/examples/getting-started/).

Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=RunAll"` from the extracted folder to run every example. To run one example, replace `RunAll` with the class name shown in its code. Each program writes its own file under `output/` and checks the saved presentation after reopening it.

## **Add a Master Slide**

This example shows how to create a new master slide by cloning the default one. It then adds a company name banner to all slides through layout inheritance.

```java
import com.aspose.slides.*;
import java.awt.Color;
import java.nio.file.Files;
import java.nio.file.Path;

public class AddMasterSlide {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "master-slide-1.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            // Clone the default master slide.
            IMasterSlide defaultMasterSlide = presentation.getMasters().get_Item(0);
            IMasterSlide newMasterSlide = presentation.getMasters().addClone(defaultMasterSlide);
            newMasterSlide.setName("Company master");

            // Add a banner with company name to the top of the master slide.
            IAutoShape textBox = newMasterSlide.getShapes().addAutoShape(ShapeType.Rectangle, 0, 0, 720, 25);
            textBox.getTextFrame().setText("Company Name");
            IParagraph paragraph = textBox.getTextFrame().getParagraphs().get_Item(0);
            paragraph.getParagraphFormat().getDefaultPortionFormat().getFillFormat().setFillType(FillType.Solid);
            paragraph.getParagraphFormat().getDefaultPortionFormat().getFillFormat().getSolidFillColor().setColor(Color.BLACK);
            textBox.getFillFormat().setFillType(FillType.NoFill);

            // Assign the new master slide to a layout slide.
            ILayoutSlide layoutSlide = presentation.getLayoutSlides().get_Item(0);
            layoutSlide.setMasterSlide(newMasterSlide);

            // Assign the layout slide to the first slide in the presentation.
            presentation.getSlides().get_Item(0).setLayoutSlide(layoutSlide);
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
        Files.writeString(Path.of("output", "master-slide-1.json"), "{\"recipe\": \"master-slide-1\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        require(deck.getMasters().size() == 2 && "Company master".equals(deck.getSlides().get_Item(0).getLayoutSlide().getMasterSlide().getName()), "Expected the slide to use the customized master");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

> 💡 **Note 1:** Master slides provide a way to apply consistent branding or shared design elements across all slides. Any changes made to the master will automatically reflect on dependent layout and normal slides.

> 💡 **Note 2:** Any shapes or formatting added to a master slide are inherited by layout slides and, in turn, all normal slides using those layouts.
> The image below illustrates how a text box added on a master slide is automatically rendered on the final slide.

![Master Inheritance Example](master-slide-banner.png)

## **Access a Master Slide**

You can access master slides using the presentation master collection. Here’s how to retrieve and work with them:

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class AccessMasterSlide {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "master-slide-2.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            IMasterSlide firstMasterSlide = presentation.getMasters().get_Item(0);

            // Change the background type.
            firstMasterSlide.getBackground().setType(BackgroundType.OwnBackground);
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
        Files.writeString(Path.of("output", "master-slide-2.json"), "{\"recipe\": \"master-slide-2\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        require(deck.getMasters().get_Item(0).getBackground().getType() == BackgroundType.OwnBackground, "Expected the accessed master to retain its own background");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Remove a Master Slide**

Create two unused masters, remove one by index and the other by reference, and verify that the slide retains its master. Removing a master that is in use raises an error.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class RemoveMasterSlide {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "master-slide-3.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            IMasterSlide active = presentation.getMasters().get_Item(0);
            presentation.getMasters().addClone(active);
            IMasterSlide other = presentation.getMasters().addClone(active);
            presentation.getMasters().removeAt(1);
            presentation.getMasters().remove(other);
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
        Files.writeString(Path.of("output", "master-slide-3.json"), "{\"recipe\": \"master-slide-3\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        require(deck.getMasters().size() == 1 && deck.getSlides().get_Item(0).getLayoutSlide().getMasterSlide() == deck.getMasters().get_Item(0), "Only the in-use master must remain");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Remove Unused Master Slides**

Some presentations contain master slides that are not in use. Removing these slides can help reduce file size.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class RemoveUnusedMasterSlide {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "master-slide-4.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            // Remove all unused master slides (even those marked as Preserve).
            presentation.getMasters().addClone(presentation.getMasters().get_Item(0));
            presentation.getMasters().removeUnused(true);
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
        Files.writeString(Path.of("output", "master-slide-4.json"), "{\"recipe\": \"master-slide-4\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        require(deck.getMasters().size() == 1 && deck.getSlides().get_Item(0).getLayoutSlide().getMasterSlide() != null, "Expected only the master still used by the slide");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```
