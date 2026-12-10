---
title: "Import PDF Pages into Slides"
type: docs
weight: 80
url: /java/examples/conversion-rendering/pdf-import/
description: "Import the pages of a PDF as PowerPoint slides and inspect their reconstructed content."
---

Open a caller-owned PDF stream and call `addFromPdf` to append its pages. Once you confirm the import, remove the default slide and save the result as PPTX. The program reopens the saved presentation and makes one preview per imported page.

## Run the example

[Download the complete Maven project](example.zip) and extract it to a writable directory. Follow the [Java setup guide](/slides/java/examples/getting-started/) for Temurin JDK 21.0.10+7, Maven 3.9.14 and Aspose.Slides for Java 26.11 (`jdk8`). Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=ImportPdfPages"` from the extracted directory.

## Java code

```java
import com.aspose.slides.*;
import java.awt.Dimension;
import java.io.InputStream;
import java.nio.file.Files;
import java.nio.file.Path;

public class ImportPdfPages {
    public static void main(String[] args) throws Exception {
        String license = System.getenv("ASPOSE_LICENSE_PATH");
        if (license != null && !license.isBlank()) {
            new License().setLicense(license);
        }
        Path input = Path.of("fixtures", "source-pages.pdf");
        Path output = Files.createDirectories(Path.of("output"));
        Path pptx = output.resolve("imported.pptx");
        try (InputStream stream = Files.newInputStream(input)) {
            Presentation presentation = new Presentation();
            try {
                ISlide[] pages = presentation.getSlides().addFromPdf(stream, new PdfImportOptions());
                if (pages.length != 2) {
                    throw new IllegalStateException("Expected two pages from the sample PDF");
                }
                presentation.getSlides().removeAt(0);
                presentation.save(pptx.toString(), SaveFormat.Pptx);
            } finally {
                presentation.dispose();
            }
        }
        Presentation saved = new Presentation(pptx.toString());
        try {
            if (saved.getSlides().size() != 2) {
                throw new IllegalStateException("Imported slide count changed when reopened");
            }
            for (int i = 0; i < saved.getSlides().size(); i++) {
                IImage image = saved.getSlides().get_Item(i).getImage(new Dimension(640, 360));
                try {
                    image.save(output.resolve("imported-" + (i + 1) + ".png").toString(), ImageFormat.Png);
                } finally {
                    image.dispose();
                }
            }
        } finally {
            saved.dispose();
        }
    }
}
```

## Expected output

`output/imported.pptx` contains **North depot** and **South depot** in source order. Their headings are editable text in this simple vector fixture, and the colored rectangles remain in their original regions in both previews. Scanned pages and complex PDF objects can import differently.
