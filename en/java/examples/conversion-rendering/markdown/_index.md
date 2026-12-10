---
title: "Export Presentations to Markdown"
type: docs
weight: 40
url: /java/examples/conversion-rendering/markdown/
description: "Export PowerPoint headings, lists, table cells and image links to Markdown."
---

Remove hidden slides from the opened copy before exporting. Use `MarkdownExportType.Visual` and set the asset directory to `assets`. The input deck stays in `fixtures/` and the Markdown and its images travel together.

## Run the example

[Download the complete Maven project](example.zip) and extract it to a writable directory. Follow the [Java setup guide](/slides/java/examples/getting-started/) for Temurin JDK 21.0.10+7, Maven 3.9.14 and Aspose.Slides for Java 26.11 (`jdk8`). Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=ExportPresentationMarkdown"` from the extracted directory.

## Java code

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class ExportPresentationMarkdown {
    public static void main(String[] args) throws Exception {
        String license = System.getenv("ASPOSE_LICENSE_PATH");
        if (license != null && !license.isBlank()) {
            new License().setLicense(license);
        }
        Path directory = Files.createDirectories(Path.of("output"));
        Path markdown = directory.resolve("slides.md");
        Presentation deck = new Presentation(Path.of("fixtures", "showcase.pptx").toString());
        try {
            for (int i = deck.getSlides().size() - 1; i >= 0; i--) {
                if (deck.getSlides().get_Item(i).getHidden()) {
                    deck.getSlides().removeAt(i);
                }
            }
            MarkdownSaveOptions options = new MarkdownSaveOptions();
            options.setBasePath(directory.toAbsolutePath().toString());
            options.setImagesSaveFolderName("assets");
            options.setExportType(MarkdownExportType.Visual);
            options.setShowSlideNumber(true);
            deck.save(markdown.toString(), SaveFormat.Md, options);
        } finally {
            deck.dispose();
        }
        long images;
        try (var files = Files.list(directory.resolve("assets"))) {
            images = files.filter(Files::isRegularFile).count();
        }
        if (images == 0) {
            throw new IllegalStateException("Expected at least one visual asset beside the Markdown");
        }
        Files.writeString(directory.resolve("markdown-assets.json"), "{\"images\":%d}%n".formatted(images));
    }
}
```

## Expected output

`output/slides.md` has numbered slide headings. The licensed output also includes the full bullets **First point** and **Second point**, and the row showing **Pens** and **12**. The four local image links resolve under `output/assets/`. Evaluation can truncate the exported text and adds a notice where it does.
