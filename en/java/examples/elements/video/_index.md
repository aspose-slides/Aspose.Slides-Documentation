---
title: Video
type: docs
weight: 80
url: /java/examples/elements/video/
keywords:
- code example
- video
- PowerPoint
- presentation
- Java
- Aspose.Slides
description: "Embed an MP4 in PPTX, find and remove its video frame, and set automatic playback with Aspose.Slides for Java."
---

This article demonstrates how to embed video frames and set playback options using **Aspose.Slides for Java**.

[Download the complete Maven project](example.zip) and extract it into a writable folder. Use the JDK and Maven versions in the [Java setup guide](/slides/java/examples/getting-started/).

Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=RunAll"` from the extracted folder to run every example. To run one example, replace `RunAll` with the class name shown in its code. Each program writes its own file under `output/` and checks the saved presentation after reopening it.

The archive includes a one-second MP4. The video is embedded in the saved deck. Playback depends on the viewer.

## **Add a Video Frame**

Embed the bundled video in a slide.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class AddVideo {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "video-1.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            // Add a video.
            IVideoFrame videoFrame = slide.getShapes().addVideoFrame(50, 50, 320, 240, presentation.getVideos().addVideo(Files.readAllBytes(Path.of("fixtures/video.mp4"))));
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
        Files.writeString(Path.of("output", "video-1.json"), "{\"recipe\": \"video-1\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IShapeCollection shapes = deck.getSlides().get_Item(0).getShapes();
        require(shapes.get_Item(0) instanceof IVideoFrame item && item.getEmbeddedVideo() != null && java.util.Arrays.equals(item.getEmbeddedVideo().getBinaryData(), Files.readAllBytes(Path.of("fixtures/video.mp4"))), "Expected the embedded MP4 data");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Access a Video Frame**

Retrieve the first video frame added to a slide.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class AccessVideo {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "video-2.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            IVideoFrame videoFrame = slide.getShapes().addVideoFrame(50, 50, 320, 240, presentation.getVideos().addVideo(Files.readAllBytes(Path.of("fixtures/video.mp4"))));

            // Access the first video frame on the slide.
            IVideoFrame firstVideo = null;
            for (IShape shape : slide.getShapes()) {
                if (shape instanceof IVideoFrame) {
                    firstVideo = (IVideoFrame) shape;
                    break;
                }
            }
            require(firstVideo != null, "Expected result of video operation");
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
        Files.writeString(Path.of("output", "video-2.json"), "{\"recipe\": \"video-2\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IShapeCollection shapes = deck.getSlides().get_Item(0).getShapes();
        require(shapes.get_Item(0) instanceof IVideoFrame item && item.getEmbeddedVideo() != null && java.util.Arrays.equals(item.getEmbeddedVideo().getBinaryData(), Files.readAllBytes(Path.of("fixtures/video.mp4"))), "Expected the embedded MP4 data");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Remove a Video Frame**

Delete a video frame from the slide.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class RemoveVideo {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "video-3.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            IVideoFrame videoFrame = slide.getShapes().addVideoFrame(50, 50, 320, 240, presentation.getVideos().addVideo(Files.readAllBytes(Path.of("fixtures/video.mp4"))));

            // Remove the video frame.
            slide.getShapes().remove(videoFrame);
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
        Files.writeString(Path.of("output", "video-3.json"), "{\"recipe\": \"video-3\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IShapeCollection shapes = deck.getSlides().get_Item(0).getShapes();
        require(java.util.Arrays.stream(shapes.toArray()).noneMatch(IVideoFrame.class::isInstance), "Removed video frame must be absent");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Set Video Playback**

Configure the video to play automatically when the slide is displayed.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class SetVideoPlayback {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "video-4.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            IVideoFrame videoFrame = slide.getShapes().addVideoFrame(50, 50, 320, 240, presentation.getVideos().addVideo(Files.readAllBytes(Path.of("fixtures/video.mp4"))));

            // Configure the video to play automatically.
            videoFrame.setPlayMode(VideoPlayModePreset.Auto);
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
        Files.writeString(Path.of("output", "video-4.json"), "{\"recipe\": \"video-4\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IShapeCollection shapes = deck.getSlides().get_Item(0).getShapes();
        require(shapes.get_Item(0) instanceof IVideoFrame item && item.getEmbeddedVideo() != null && java.util.Arrays.equals(item.getEmbeddedVideo().getBinaryData(), Files.readAllBytes(Path.of("fixtures/video.mp4"))) && item.getPlayMode() == VideoPlayModePreset.Auto, "Expected the embedded MP4 data");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```
