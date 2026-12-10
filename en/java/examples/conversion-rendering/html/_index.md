---
title: "Export Presentations to HTML"
type: docs
weight: 30
url: /java/examples/conversion-rendering/html/
description: "Export a responsive classic HTML preview and an HTML5 slide player from PowerPoint."
---

Export classic HTML with responsive SVG sizing for a static preview. For HTML5, enable the picture entrance and slide transitions and write images to an adjacent folder. Keep the generated HTML5 folder together so its CSS, images and navigation scripts load.

## Run the example

[Download the complete Maven project](example.zip) and extract it to a writable directory. Follow the [Java setup guide](/slides/java/examples/getting-started/) for Temurin JDK 21.0.10+7, Maven 3.9.14 and Aspose.Slides for Java 26.11 (`jdk8`). Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=ExportPresentationHtml"` from the extracted directory.

## Java code

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class ExportPresentationHtml {
    public static void main(String[] args) throws Exception {
        String license = System.getenv("ASPOSE_LICENSE_PATH");
        if (license != null && !license.isBlank()) {
            new License().setLicense(license);
        }
        Path output = Files.createDirectories(Path.of("output"));
        Path html5Root = Files.createDirectories(output.resolve("html5"));
        Presentation deck = new Presentation(Path.of("fixtures", "showcase.pptx").toString());
        try {
            HtmlOptions html = new HtmlOptions();
            html.setShowHiddenSlides(false);
            html.setSvgResponsiveLayout(true);
            deck.save(output.resolve("classic.html").toString(), SaveFormat.Html, html);

            Html5Options interactive = new Html5Options();
            interactive.setAnimateShapes(true);
            interactive.setAnimateTransitions(true);
            interactive.setEmbedImages(false);
            interactive.setOutputPath(html5Root.toAbsolutePath().toString());
            deck.save(html5Root.resolve("index.html").toString(), SaveFormat.Html5, interactive);
        } finally {
            deck.dispose();
        }
        long scripts;
        long styles;
        try (var files = Files.walk(html5Root)) {
            scripts = files.filter(path -> path.toString().endsWith(".js")).count();
        }
        try (var files = Files.walk(html5Root)) {
            styles = files.filter(path -> path.toString().endsWith(".css")).count();
        }
        if (scripts == 0 || styles == 0) {
            throw new IllegalStateException("Expected separate HTML5 scripts and stylesheets");
        }
        Files.writeString(output.resolve("html-assets.json"),
                "{\"scripts\":%d,\"styles\":%d}%n".formatted(scripts, styles));
    }
}
```

## Expected output

Open `output/classic.html` for a document that fits the browser width. From the `output` directory, run `jwebserver -b 127.0.0.1 -p 8000` and open `http://127.0.0.1:8000/html5/index.html` to try the animated view. The HTML5 canvas has a fixed size and can extend beyond a phone viewport. It uses the generated CSS and JavaScript plus jQuery 3.6.0 and Anime.js 3.2.1 from the URLs in the page. The tested effects are the first slide’s Fly picture entrance and the second slide’s Fade transition.
