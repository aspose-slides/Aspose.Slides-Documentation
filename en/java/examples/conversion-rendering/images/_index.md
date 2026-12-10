---
title: "Render Slides as Images"
type: docs
weight: 50
url: /java/examples/conversion-rendering/images/
description: "Render each slide to PNG, JPEG and thumbnails, and crop a square image without stretching."
---

Match the 16:9 source aspect ratio when you request pixel dimensions from `getImage`. For a square preview, center-crop the rendered slide and resize the cropped area with Java ImageIO and Java2D.

## Run the example

[Download the complete Maven project](example.zip) and extract it to a writable directory. Follow the [Java setup guide](/slides/java/examples/getting-started/) for Temurin JDK 21.0.10+7, Maven 3.9.14 and Aspose.Slides for Java 26.11 (`jdk8`). Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=RenderPresentationImages"` from the extracted directory.

## Java code

```java
import com.aspose.slides.*;
import java.awt.Dimension;
import java.awt.Graphics2D;
import java.awt.RenderingHints;
import java.awt.image.BufferedImage;
import java.nio.file.Files;
import java.nio.file.Path;
import javax.imageio.ImageIO;

public class RenderPresentationImages {
    public static void main(String[] args) throws Exception {
        String license = System.getenv("ASPOSE_LICENSE_PATH");
        if (license != null && !license.isBlank()) {
            new License().setLicense(license);
        }
        Path out = Files.createDirectories(Path.of("output"));
        Presentation deck = new Presentation(Path.of("fixtures", "showcase.pptx").toString());
        try {
            for (int i = 0; i < deck.getSlides().size(); i++) {
                ISlide slide = deck.getSlides().get_Item(i);
                int number = i + 1;
                IImage full = slide.getImage(new Dimension(640, 360));
                try {
                    full.save(out.resolve("slide-" + number + ".png").toString(), ImageFormat.Png);
                    full.save(out.resolve("slide-" + number + ".jpg").toString(), ImageFormat.Jpeg);
                } finally {
                    full.dispose();
                }
                IImage thumbnail = slide.getImage(new Dimension(160, 90));
                try {
                    thumbnail.save(out.resolve("thumbnail-" + number + ".png").toString(), ImageFormat.Png);
                } finally {
                    thumbnail.dispose();
                }
            }
        } finally {
            deck.dispose();
        }
        BufferedImage slide = ImageIO.read(out.resolve("slide-1.png").toFile());
        int side = Math.min(slide.getWidth(), slide.getHeight());
        int left = (slide.getWidth() - side) / 2;
        int top = (slide.getHeight() - side) / 2;
        BufferedImage crop = slide.getSubimage(left, top, side, side);
        BufferedImage square = new BufferedImage(180, 180, BufferedImage.TYPE_INT_RGB);
        Graphics2D graphics = square.createGraphics();
        try {
            graphics.setRenderingHint(RenderingHints.KEY_INTERPOLATION, RenderingHints.VALUE_INTERPOLATION_BICUBIC);
            graphics.drawImage(crop, 0, 0, 180, 180, null);
        } finally {
            graphics.dispose();
        }
        ImageIO.write(square, "png", out.resolve("cropped.png").toFile());
    }
}
```

## Expected output

`output/` contains four 640 × 360 PNGs, four JPEGs at the same size, and four 160 × 90 thumbnails. `cropped.png` is 180 × 180 and cuts off the red and teal edge bars from the first slide. The loop renders each slide by index, including the hidden fourth slide.
