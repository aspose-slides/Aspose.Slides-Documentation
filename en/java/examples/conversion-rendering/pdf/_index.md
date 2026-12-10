---
title: "Export Presentations to PDF"
type: docs
weight: 20
url: /java/examples/conversion-rendering/pdf/
description: "Export visible, hidden or selected PowerPoint slides to PDF and choose JPEG quality."
---

Use the default PDF export for visible slides and `setShowHiddenSlides(true)` to include hidden slides. The selected-slide overload takes one-based slide numbers. Pass `3, 1` to export the third slide followed by the first.

## Run the example

[Download the complete Maven project](example.zip) and extract it to a writable directory. Follow the [Java setup guide](/slides/java/examples/getting-started/) for Temurin JDK 21.0.10+7, Maven 3.9.14 and Aspose.Slides for Java 26.11 (`jdk8`). Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=ExportPresentationPdf"` from the extracted directory.

## Java code

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class ExportPresentationPdf {
    public static void main(String[] args) throws Exception {
        String license = System.getenv("ASPOSE_LICENSE_PATH");
        if (license != null && !license.isBlank()) {
            new License().setLicense(license);
        }
        Path out = Files.createDirectories(Path.of("output"));
        Path input = Path.of("fixtures", "showcase.pptx");
        Presentation deck = new Presentation(input.toString());
        try {
            deck.save(out.resolve("visible.pdf").toString(), SaveFormat.Pdf);
            PdfOptions includeHidden = new PdfOptions();
            includeHidden.setShowHiddenSlides(true);
            deck.save(out.resolve("including-hidden.pdf").toString(), SaveFormat.Pdf, includeHidden);
            deck.save(out.resolve("selected.pdf").toString(), new int[]{3, 1}, SaveFormat.Pdf, new PdfOptions());
            deck.save(out.resolve("high-quality.pdf").toString(), SaveFormat.Pdf, quality(95, false));
            deck.save(out.resolve("small-images.pdf").toString(), SaveFormat.Pdf, quality(35, true));
        } finally {
            deck.dispose();
        }
        int visible = countPages(out.resolve("visible.pdf"));
        int all = countPages(out.resolve("including-hidden.pdf"));
        int selected = countPages(out.resolve("selected.pdf"));
        if (visible != 3 || all != 4 || selected != 2) {
            throw new IllegalStateException("Unexpected visible, hidden or selected page counts");
        }
        Files.writeString(out.resolve("page-counts.json"), """
                {"visible":%d,"includingHidden":%d,"selected":%d}
                """.formatted(visible, all, selected));
    }

    private static PdfOptions quality(int jpeg, boolean optimize) {
        PdfOptions options = new PdfOptions();
        options.setJpegQuality((byte) jpeg);
        options.setBestImagesCompressionRatio(optimize);
        return options;
    }

    private static int countPages(Path path) {
        Presentation reading = new Presentation();
        try {
            return reading.getSlides().addFromPdf(path.toString()).length;
        } finally {
            reading.dispose();
        }
    }
}
```

## Expected output

`output/visible.pdf` contains three pages, `including-hidden.pdf` contains four and `selected.pdf` contains **Charlie** then **Alpha**. `high-quality.pdf` uses JPEG quality 95. `small-images.pdf` uses quality 35 with image compression optimization. The lower setting makes this fixture smaller and changes its patterned picture. Compare both files before choosing settings for image-heavy decks.
