---
title: "Export an Animated GIF"
type: docs
weight: 90
url: /java/examples/conversion-rendering/animated-gif/
description: "Export an animated GIF from PowerPoint with a fixed frame size and controlled timing."
---

Use `GifOptions` to set a 320 × 180 canvas, a 1,200 ms default slide delay and a 12 FPS transition setting. The supplied deck includes a Fly entrance, a Fade transition and a hidden slide that the export skips.

## Run the example

[Download the complete Maven project](example.zip) and extract it to a writable directory. Follow the [Java setup guide](/slides/java/examples/getting-started/) for Temurin JDK 21.0.10+7, Maven 3.9.14 and Aspose.Slides for Java 26.11 (`jdk8`). Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=ExportAnimatedGif"` from the extracted directory.

## Java code

```java
import com.aspose.slides.*;
import java.awt.Dimension;
import java.nio.file.Files;
import java.nio.file.Path;
import javax.imageio.ImageIO;

public class ExportAnimatedGif {
    public static void main(String[] args) throws Exception {
        String license = System.getenv("ASPOSE_LICENSE_PATH");
        if (license != null && !license.isBlank()) {
            new License().setLicense(license);
        }
        Path output = Files.createDirectories(Path.of("output"));
        Path gif = output.resolve("slides.gif");
        Presentation deck = new Presentation(Path.of("fixtures", "showcase.pptx").toString());
        try {
            GifOptions options = new GifOptions();
            options.setFrameSize(new Dimension(320, 180));
            options.setDefaultDelay(1200);
            options.setTransitionFps(12);
            options.setExportHiddenSlides(false);
            deck.save(gif.toString(), SaveFormat.Gif, options);
        } finally {
            deck.dispose();
        }
        try (var stream = ImageIO.createImageInputStream(gif.toFile())) {
            var reader = ImageIO.getImageReadersByFormatName("gif").next();
            try {
                reader.setInput(stream);
                int frames = reader.getNumImages(true);
                if (frames < 2 || reader.getWidth(0) != 320 || reader.getHeight(0) != 180) {
                    throw new IllegalStateException("The GIF has unexpected frame dimensions or count");
                }
                Files.writeString(output.resolve("gif-info.json"),
                        "{\"frames\":%d,\"width\":320,\"height\":180}%n".formatted(frames));
            } finally {
                reader.dispose();
            }
        }
    }
}
```

## Expected output

`output/slides.gif` includes changing frames and their delays. `gif-info.json` records the decoded frame count and dimensions. A GIF contains timed image frames. PowerPoint controls, editable shapes and any animations the exporter cannot render require a different output.
