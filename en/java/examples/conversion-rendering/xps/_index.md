---
title: "Export Presentations to XPS"
type: docs
weight: 100
url: /java/examples/conversion-rendering/xps/
description: "Save PowerPoint slides to an XPS file using a caller-owned output stream."
---

Write the XPS through a file stream that closes even if export fails. Render the first source slide as a PNG for comparison when you open the XPS.

## Run the example

[Download the complete Maven project](example.zip) and extract it to a writable directory. Follow the [Java setup guide](/slides/java/examples/getting-started/) for Temurin JDK 21.0.10+7, Maven 3.9.14 and Aspose.Slides for Java 26.11 (`jdk8`). Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=ExportPresentationXps"` from the extracted directory.

## Java code

```java
import com.aspose.slides.*;
import java.awt.Dimension;
import java.nio.file.Files;
import java.nio.file.Path;

public class ExportPresentationXps {
    public static void main(String[] args) throws Exception {
        String license = System.getenv("ASPOSE_LICENSE_PATH");
        if (license != null && !license.isBlank()) {
            new License().setLicense(license);
        }
        Path output = Files.createDirectories(Path.of("output"));
        Path xps = output.resolve("slides.xps");
        Presentation deck = new Presentation(Path.of("fixtures", "showcase.pptx").toString());
        try {
            try (var stream = Files.newOutputStream(xps)) {
                deck.save(stream, SaveFormat.Xps, new XpsOptions());
            }
            IImage image = deck.getSlides().get_Item(0).getImage(new Dimension(640, 360));
            try {
                image.save(output.resolve("reference.png").toString(), ImageFormat.Png);
            } finally {
                image.dispose();
            }
        } finally {
            deck.dispose();
        }
    }
}
```

## Expected output

`output/slides.xps` contains three fixed pages for the visible slides. Open it in an XPS-capable viewer and compare its first page with `reference.png`. See the [PowerPoint to XPS guide](/slides/java/convert-powerpoint-to-xps/) for additional export options.
