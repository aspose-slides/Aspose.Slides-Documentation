---
title: "Convert Presentation Formats"
type: docs
weight: 10
url: /java/examples/conversion-rendering/presentation-formats/
description: "Convert a PPTX file to PPT or ODP, then reopen each result and save it as PPTX."
---

Open the supplied PPTX and save it in the two fallback formats. Reopen each converted file before converting it back to PPTX. Use the preview to inspect native rendering and compare the rebuilt decks with the original.

## Run the example

[Download the complete Maven project](example.zip) and extract it to a writable directory. Follow the [Java setup guide](/slides/java/examples/getting-started/) for Temurin JDK 21.0.10+7, Maven 3.9.14 and Aspose.Slides for Java 26.11 (`jdk8`). Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=ConvertPresentationFormats"` from the extracted directory.

## Java code

```java
import com.aspose.slides.*;
import java.awt.Dimension;
import java.nio.file.Files;
import java.nio.file.Path;

public class ConvertPresentationFormats {
    public static void main(String[] args) throws Exception {
        String license = System.getenv("ASPOSE_LICENSE_PATH");
        if (license != null && !license.isBlank()) {
            new License().setLicense(license);
        }
        Path input = Path.of("fixtures", "showcase.pptx");
        Path out = Files.createDirectories(Path.of("output"));
        Path ppt = out.resolve("converted.ppt");
        Path odp = out.resolve("converted.odp");
        Presentation source = new Presentation(input.toString());
        int count;
        try {
            count = source.getSlides().size();
            source.save(ppt.toString(), SaveFormat.Ppt);
            source.save(odp.toString(), SaveFormat.Odp);
        } finally {
            source.dispose();
        }
        convertBack(ppt, out, "ppt", count);
        convertBack(odp, out, "odp", count);
    }

    private static void convertBack(Path converted, Path out, String extension, int count) {
        Presentation reopened = new Presentation(converted.toString());
        try {
            if (reopened.getSlides().size() != count) {
                throw new IllegalStateException("Slide count changed in " + converted);
            }
            reopened.save(out.resolve("from-" + extension + ".pptx").toString(), SaveFormat.Pptx);
            IImage preview = reopened.getSlides().get_Item(0).getImage(new Dimension(640, 360));
            try {
                preview.save(out.resolve("preview-" + extension + ".png").toString(), ImageFormat.Png);
            } finally {
                preview.dispose();
            }
        } finally {
            reopened.dispose();
        }
    }
}
```

## Expected output

`output/converted.ppt` and `output/converted.odp` are the two converted presentations. `from-ppt.pptx` and `from-odp.pptx` preserve the four slide labels, the sample table text and the list text. The two preview PNGs show the first slide from each converted file. Animation, charts and layout can change across formats. Check those elements individually when they matter to your deck.
