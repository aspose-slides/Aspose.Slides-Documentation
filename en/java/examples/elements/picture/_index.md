---
title: Picture
type: docs
weight: 50
url: /java/examples/elements/picture/
keywords:
- code example
- picture
- PowerPoint
- presentation
- Java
- Aspose.Slides
description: "Create an image in memory, insert it as a picture frame, and retrieve the frame from PPTX using Aspose.Slides for Java."
---

This article demonstrates how to insert and access pictures from in-memory images using **Aspose.Slides for Java**. The examples below create an image in memory, place it on a slide, and then retrieve it.

[Download the complete Maven project](example.zip) and extract it into a writable folder. Use the JDK and Maven versions in the [Java setup guide](/slides/java/examples/getting-started/).

Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=RunAll"` from the extracted folder to run every example. To run one example, replace `RunAll` with the class name shown in its code. Each program writes its own file under `output/` and checks the saved presentation after reopening it.

## **Add a Picture**

This code generates a small bitmap, converts it to a stream, and inserts it as a picture frame on the first slide.

```java
import com.aspose.slides.*;
import java.awt.Color;
import java.awt.Graphics2D;
import java.awt.image.BufferedImage;
import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import javax.imageio.ImageIO;

public class AddPicture {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "picture-1.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            // Create a simple in-memory image.
            BufferedImage bitmap = new BufferedImage(100, 100, BufferedImage.TYPE_INT_ARGB);
            Graphics2D graphics = bitmap.createGraphics();
            try {
                graphics.setPaint(new Color(144, 238, 144));
                graphics.fillRect(0, 0, 100, 100);
            } finally {
                graphics.dispose();
            }

            // Convert the bitmap to a byte array.
            ByteArrayOutputStream bitmapStream = new ByteArrayOutputStream();
            ImageIO.write(bitmap, "png", bitmapStream);
            byte[] pngBytes = bitmapStream.toByteArray();

            // Add the image to the presentation.
            IPPImage image = presentation.getImages().addImage(new ByteArrayInputStream(pngBytes));

            // Insert a picture frame showing the image on the first slide.
            slide.getShapes().addPictureFrame(ShapeType.Rectangle, 50, 50, bitmap.getWidth(), bitmap.getHeight(), image);
            verify(presentation);
            presentation.save(output.toString(), SaveFormat.Pptx);
        } finally {
            presentation.dispose();
        }
        Presentation reopened = new Presentation(output.toString());
        try {
            verify(reopened);
        } finally {
            reopened.dispose();
        }
        Files.writeString(Path.of("output", "picture-1.json"), "{\"recipe\": \"picture-1\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IShapeCollection shapes = deck.getSlides().get_Item(0).getShapes();
        require(shapes.get_Item(0) instanceof IPictureFrame item && item.getPictureFormat().getPicture().getImage().getWidth() == 100 && item.getPictureFormat().getPicture().getImage().getHeight() == 100, "Expected a 100 by 100 picture embedded in the frame");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Access a Picture**

This example ensures a slide contains a picture frame and then accesses the first one it finds.

```java
import com.aspose.slides.*;
import java.awt.image.BufferedImage;
import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import javax.imageio.ImageIO;

public class AccessPicture {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "picture-2.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            BufferedImage bitmap = new BufferedImage(40, 40, BufferedImage.TYPE_INT_ARGB);
            ByteArrayOutputStream bitmapStream = new ByteArrayOutputStream();
            ImageIO.write(bitmap, "png", bitmapStream);
            byte[] pngBytes = bitmapStream.toByteArray();

            IPPImage image = presentation.getImages().addImage(new ByteArrayInputStream(pngBytes));
            slide.getShapes().addPictureFrame(ShapeType.Rectangle, 0, 0, 40, 40, image);

            IPictureFrame pictureFrame = null;
            for (IShape shape : slide.getShapes()) {
                if (shape instanceof IPictureFrame) {
                    pictureFrame = (IPictureFrame) shape;
                    break;
                }
            }
            verify(presentation);
            presentation.save(output.toString(), SaveFormat.Pptx);
        } finally {
            presentation.dispose();
        }
        Presentation reopened = new Presentation(output.toString());
        try {
            verify(reopened);
        } finally {
            reopened.dispose();
        }
        Files.writeString(Path.of("output", "picture-2.json"), "{\"recipe\": \"picture-2\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IShapeCollection shapes = deck.getSlides().get_Item(0).getShapes();
        require(shapes.get_Item(0) instanceof IPictureFrame item && item.getWidth() == 40 && item.getHeight() == 40, "Expected to find the 40 by 40 picture frame");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```
