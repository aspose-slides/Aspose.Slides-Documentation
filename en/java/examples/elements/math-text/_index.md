---
title: Math Text
type: docs
weight: 160
url: /java/examples/elements/math-text/
keywords:
- code example
- mathematical text
- PowerPoint
- presentation
- Java
- Aspose.Slides
description: "Create, find, remove, and format equations in PPTX using Aspose.Slides for Java."
---

This article demonstrates working with mathematical text shapes and formatting equations using **Aspose.Slides for Java**.

[Download the complete Maven project](example.zip) and extract it into a writable folder. Use the JDK and Maven versions in the [Java setup guide](/slides/java/examples/getting-started/).

Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=RunAll"` from the extracted folder to run every example. To run one example, replace `RunAll` with the class name shown in its code. Each program writes its own file under `output/` and checks the saved presentation after reopening it.

## **Add Math Text**

Create a math shape containing a fraction and the Pythagorean formula.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class AddMathText {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "math-text-1.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            // Add a Math shape to the slide.
            IAutoShape mathShape = slide.getShapes().addMathShape(0, 0, 720, 150);

            // Access the math paragraph.
            IParagraph paragraph = mathShape.getTextFrame().getParagraphs().get_Item(0);
            IPortion textPortion = paragraph.getPortions().get_Item(0);
            IMathParagraph mathParagraph = ((MathPortion) textPortion).getMathParagraph();

            // Add a simple fraction: x / y.
            IMathElement fraction = new MathematicalText("x").divide("y");
            mathParagraph.add(new MathBlock(fraction));

            // Add equation: c² = a² + b².
            IMathBlock mathBlock = new MathematicalText("c")
                    .setSuperscript("2")
                    .join("=")
                    .join(new MathematicalText("a").setSuperscript("2"))
                    .join("+")
                    .join(new MathematicalText("b").setSuperscript("2"));
            mathParagraph.add(mathBlock);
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
        Files.writeString(Path.of("output", "math-text-1.json"), "{\"recipe\": \"math-text-1\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IAutoShape shape = (IAutoShape) deck.getSlides().get_Item(0).getShapes().get_Item(0);
        MathPortion math = (MathPortion) shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
        require(math.getMathParagraph().getCount() == 2, "Expected a fraction and a second equation block");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Access Math Text**

Locate a shape that contains a math paragraph on the slide.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class AccessMathText {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "math-text-2.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);
            IAutoShape shape = slide.getShapes().addMathShape(20, 20, 300, 60);
            MathPortion input = (MathPortion) shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
            input.getMathParagraph().add(new MathBlock(new MathematicalText("x").divide("y")));
            MathPortion found = null;
            for (IShape candidate : slide.getShapes()) {
                if (candidate instanceof IAutoShape auto && auto.getTextFrame() != null) {
                    for (IParagraph paragraph : auto.getTextFrame().getParagraphs()) {
                        for (IPortion portion : paragraph.getPortions()) {
                            if (portion instanceof MathPortion mathPortion) {
                                found = mathPortion;
                            }
                        }
                    }
                }
            }
            require(found != null && found.getMathParagraph().getCount() == 1, "Expected to find one math block");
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
        Files.writeString(Path.of("output", "math-text-2.json"), "{\"recipe\": \"math-text-2\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IAutoShape shape = (IAutoShape) deck.getSlides().get_Item(0).getShapes().get_Item(0);
        MathPortion math = (MathPortion) shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
        require(math.getMathParagraph().getCount() == 1 && math.getMathParagraph().get_Item(0).get_Item(0) instanceof IMathFraction, "Expected to find a fraction inside a math block");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Remove Math Text**

Delete a math shape from the slide.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class RemoveMathText {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "math-text-3.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            IAutoShape mathShape = slide.getShapes().addMathShape(50, 50, 100, 50);

            IParagraph paragraph = mathShape.getTextFrame().getParagraphs().get_Item(0);
            IPortion textPortion = paragraph.getPortions().get_Item(0);
            IMathParagraph mathParagraph = ((MathPortion) textPortion).getMathParagraph();
            IMathElement fraction = new MathematicalText("x").divide("y");
            mathParagraph.add(new MathBlock(fraction));

            // Remove the math shape.
            slide.getShapes().remove(mathShape);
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
        Files.writeString(Path.of("output", "math-text-3.json"), "{\"recipe\": \"math-text-3\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IShapeCollection shapes = deck.getSlides().get_Item(0).getShapes();
        require(java.util.Arrays.stream(shapes.toArray()).noneMatch(item -> item instanceof IAutoShape auto && auto.getTextFrame() != null && auto.getTextFrame().getParagraphs().get_Item(0).getPortions().getCount() > 0 && auto.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0) instanceof MathPortion), "Expected the math shape to be removed");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Format Math Text**

Set font properties for a math portion.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class FormatMathText {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "math-text-4.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            IAutoShape mathShape = slide.getShapes().addMathShape(50, 50, 100, 50);
            IParagraph paragraph = mathShape.getTextFrame().getParagraphs().get_Item(0);
            IPortion textPortion = paragraph.getPortions().get_Item(0);
            IMathParagraph mathParagraph = ((MathPortion) textPortion).getMathParagraph();
            IMathElement fraction = new MathematicalText("x").divide("y");
            mathParagraph.add(new MathBlock(fraction));

            paragraph.getParagraphFormat().getDefaultPortionFormat().setFontHeight(20);
            textPortion.getPortionFormat().setFontHeight(20);
            require(textPortion.getPortionFormat().getFontHeight() == 20, "Expected result of math-text operation");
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
        Files.writeString(Path.of("output", "math-text-4.json"), "{\"recipe\": \"math-text-4\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IAutoShape shape = (IAutoShape) deck.getSlides().get_Item(0).getShapes().get_Item(0);
        MathPortion math = (MathPortion) shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
        require(math.getMathParagraph().getCount() == 1 && shape.getTextFrame().getParagraphs().get_Item(0).getParagraphFormat().getDefaultPortionFormat().getFontHeight() == 20, "Expected a math block with a 20-point paragraph default");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```
