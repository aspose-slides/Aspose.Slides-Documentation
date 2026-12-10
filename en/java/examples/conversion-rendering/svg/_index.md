---
title: "Export Slides to SVG"
type: docs
weight: 60
url: /java/examples/conversion-rendering/svg/
description: "Save a selected PowerPoint slide as a scalable SVG with embedded image content."
---

Write the first slide to a caller-owned output stream. Vectorize text to preserve its drawn glyph shapes without requiring the viewer to have the same font files. Any raster image on the slide remains an image inside the SVG.

## Run the example

[Download the complete Maven project](example.zip) and extract it to a writable directory. Follow the [Java setup guide](/slides/java/examples/getting-started/) for Temurin JDK 21.0.10+7, Maven 3.9.14 and Aspose.Slides for Java 26.11 (`jdk8`). Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=ExportSlideSvg"` from the extracted directory.

## Java code

```java
import com.aspose.slides.*;
import java.awt.Dimension;
import java.nio.file.Files;
import java.nio.file.Path;

public class ExportSlideSvg {
    public static void main(String[] args) throws Exception {
        String license = System.getenv("ASPOSE_LICENSE_PATH");
        if (license != null && !license.isBlank()) {
            new License().setLicense(license);
        }
        Path output = Files.createDirectories(Path.of("output"));
        Presentation deck = new Presentation(Path.of("fixtures", "showcase.pptx").toString());
        try {
            ISlide slide = deck.getSlides().get_Item(0);
            SVGOptions options = new SVGOptions();
            options.setVectorizeText(true);
            options.setExternalFontsHandling(SvgExternalFontsHandling.Vectorize);
            try (var destination = Files.newOutputStream(output.resolve("slide.svg"))) {
                slide.writeAsSvg(destination, options);
            }
            IImage reference = slide.getImage(new Dimension(640, 360));
            try {
                reference.save(output.resolve("reference.png").toString(), ImageFormat.Png);
            } finally {
                reference.dispose();
            }
        } finally {
            deck.dispose();
        }
    }
}
```

## Expected output

Open `output/slide.svg` in a browser and compare it with `reference.png`. The SVG has a 640 × 360 view box and the patterned picture is embedded. Vectorized headings are drawn paths, so a browser generally cannot select them as live text.
