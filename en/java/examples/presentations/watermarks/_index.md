---
title: "Add Presentation Watermarks"
type: docs
weight: 60
url: /java/examples/presentations/watermarks/
description: "Add a text watermark to each slide, then remove only the shapes tagged by the example."
---

Apply the watermark at slide level so the same marker appears on slides with different layouts. Set an application-specific name and alternative-text tag for each marker. When removing markers, check both tags and iterate over an array copy to avoid changing a collection during traversal.

## Run the example

[Download the complete Maven project](example.zip) and extract it into a writable directory. Follow the [Java setup guide](/slides/java/examples/getting-started/) for Temurin JDK 21.0.10+7, Maven 3.9.14 and Aspose.Slides for Java 26.11 (`jdk8`). The project includes original synthetic input. Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=PresentationWatermarks"` from the extracted directory.

## Java code

```java
import com.aspose.slides.*;
import java.awt.Color;
import java.awt.Dimension;
import java.nio.file.Files;
import java.nio.file.Path;

public class PresentationWatermarks {
    private static final String MARKER = "example:watermark:v1";

    public static void main(String[] args) throws Exception {
        String license = System.getenv("ASPOSE_LICENSE_PATH");
        if (license != null && !license.isBlank()) {
            new License().setLicense(license);
        }
        Path input = Path.of("fixtures", "east.pptx");
        Path out = Files.createDirectories(Path.of("output"));
        Path marked = out.resolve("watermarked.pptx");
        Path cleaned = out.resolve("cleaned.pptx");
        Presentation deck = new Presentation(input.toString());
        try {
            previews(deck, out, "original");
            for (ISlide slide : deck.getSlides()) {
                addWatermark(slide);
            }
            deck.save(marked.toString(), SaveFormat.Pptx);
        } finally {
            deck.dispose();
        }

        Presentation withMarks = new Presentation(marked.toString());
        try {
            previews(withMarks, out, "marked");
            for (ISlide slide : withMarks.getSlides()) {
                for (IShape shape : slide.getShapes().toArray()) {
                    if (isWatermark(shape)) {
                        slide.getShapes().remove(shape);
                    }
                }
            }
            withMarks.save(cleaned.toString(), SaveFormat.Pptx);
        } finally {
            withMarks.dispose();
        }
        Presentation saved = new Presentation(cleaned.toString());
        try {
            previews(saved, out, "cleaned");
        } finally {
            saved.dispose();
        }
    }

    private static void addWatermark(ISlide slide) {
        for (IShape shape : slide.getShapes()) {
            if (isWatermark(shape)) {
                throw new IllegalArgumentException("This slide already contains the example watermark");
            }
        }
        IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 255, 190, 210, 75);
        shape.setName(MARKER);
        shape.setAlternativeText(MARKER);
        shape.getFillFormat().setFillType(FillType.NoFill);
        shape.getLineFormat().getFillFormat().setFillType(FillType.NoFill);
        var paragraph = shape.addTextFrame("DRAFT").getParagraphs().get_Item(0);
        paragraph.getParagraphFormat().setAlignment(TextAlignment.Center);
        IPortionFormat format = paragraph.getPortions().get_Item(0).getPortionFormat();
        format.setFontHeight(40);
        format.getFillFormat().setFillType(FillType.Solid);
        format.getFillFormat().getSolidFillColor().setColor(new Color(140, 74, 74));
    }

    private static boolean isWatermark(IShape shape) {
        return MARKER.equals(shape.getName()) && MARKER.equals(shape.getAlternativeText());
    }

    private static void previews(Presentation deck, Path output, String prefix) {
        for (int i = 0; i < 2; i++) {
            IImage image = deck.getSlides().get_Item(i).getImage(new Dimension(720, 405));
            try {
                image.save(output.resolve(prefix + "-" + (i + 1) + ".png").toString(), ImageFormat.Png);
            } finally {
                image.dispose();
            }
        }
    }
}
```

## Expected output

`output/watermarked.pptx` adds **DRAFT** to all three slides. `output/cleaned.pptx` removes those shapes. Open the `original-*`, `marked-*` and `cleaned-*` PNG files to compare the first two slide layouts. Watermarks are visible slide content that editors can remove. Evaluation output can also contain SDK watermarks.
