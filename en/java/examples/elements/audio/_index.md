---
title: Audio
type: docs
weight: 70
url: /java/examples/elements/audio/
keywords:
- code example
- audio
- PowerPoint
- presentation
- Java
- Aspose.Slides
description: "Embed a WAV in PPTX, find and remove its audio frame, and set automatic playback with Aspose.Slides for Java."
---

This article demonstrates how to embed audio frames and control playback with **Aspose.Slides for Java**. The following examples show basic audio operations.

[Download the complete Maven project](example.zip) and extract it into a writable folder. Use the JDK and Maven versions in the [Java setup guide](/slides/java/examples/getting-started/).

Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=RunAll"` from the extracted folder to run every example. To run one example, replace `RunAll` with the class name shown in its code. Each program writes its own file under `output/` and checks the saved presentation after reopening it.

The archive includes the short WAV used in every recipe. The playback option is saved as presentation data.

## **Add an Audio Frame**

Insert an audio frame containing the bundled WAV tone.

```java
import com.aspose.slides.*;
import java.io.ByteArrayInputStream;
import java.nio.file.Files;
import java.nio.file.Path;

public class AddAudio {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "audio-1.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            // Create an empty audio frame (audio will be embedded later).
            IAudioFrame audioFrame = slide.getShapes().addAudioFrameEmbedded(
                    50, 50, 100, 100, new ByteArrayInputStream(Files.readAllBytes(Path.of("fixtures/tone.wav"))));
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
        Files.writeString(Path.of("output", "audio-1.json"), "{\"recipe\": \"audio-1\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IShapeCollection shapes = deck.getSlides().get_Item(0).getShapes();
        require(shapes.get_Item(0) instanceof IAudioFrame item && item.getEmbeddedAudio() != null && java.util.Arrays.equals(item.getEmbeddedAudio().getBinaryData(), Files.readAllBytes(Path.of("fixtures/tone.wav"))), "Expected the embedded sample WAV data");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Access an Audio Frame**

This code retrieves the first audio frame on a slide.

```java
import com.aspose.slides.*;
import java.io.ByteArrayInputStream;
import java.nio.file.Files;
import java.nio.file.Path;

public class AccessAudio {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "audio-2.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            slide.getShapes().addAudioFrameEmbedded(
                    50, 50, 100, 100, new ByteArrayInputStream(Files.readAllBytes(Path.of("fixtures/tone.wav"))));

            // Access the first audio frame on the slide.
            IAudioFrame firstAudio = null;
            for (IShape shape : slide.getShapes()) {
                if (shape instanceof IAudioFrame) {
                    firstAudio = (IAudioFrame) shape;
                    break;
                }
            }
            require(firstAudio != null, "Expected result of audio operation");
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
        Files.writeString(Path.of("output", "audio-2.json"), "{\"recipe\": \"audio-2\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IShapeCollection shapes = deck.getSlides().get_Item(0).getShapes();
        require(shapes.get_Item(0) instanceof IAudioFrame item && item.getEmbeddedAudio() != null && java.util.Arrays.equals(item.getEmbeddedAudio().getBinaryData(), Files.readAllBytes(Path.of("fixtures/tone.wav"))), "Expected the embedded sample WAV data");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Remove an Audio Frame**

Delete a previously added audio frame.

```java
import com.aspose.slides.*;
import java.io.ByteArrayInputStream;
import java.nio.file.Files;
import java.nio.file.Path;

public class RemoveAudio {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "audio-3.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            IAudioFrame audioFrame = slide.getShapes().addAudioFrameEmbedded(
                    50, 50, 100, 100, new ByteArrayInputStream(Files.readAllBytes(Path.of("fixtures/tone.wav"))));

            // Remove the audio frame.
            slide.getShapes().remove(audioFrame);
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
        Files.writeString(Path.of("output", "audio-3.json"), "{\"recipe\": \"audio-3\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IShapeCollection shapes = deck.getSlides().get_Item(0).getShapes();
        require(java.util.Arrays.stream(shapes.toArray()).noneMatch(IAudioFrame.class::isInstance), "Removed audio frame must be absent");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Set Audio Playback**

Configure the audio frame to play automatically at the `Loud` volume preset when the slide appears.

```java
import com.aspose.slides.*;
import java.io.ByteArrayInputStream;
import java.nio.file.Files;
import java.nio.file.Path;

public class SetAudioPlayback {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "audio-4.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            IAudioFrame audioFrame = slide.getShapes().addAudioFrameEmbedded(
                    50, 50, 100, 100, new ByteArrayInputStream(Files.readAllBytes(Path.of("fixtures/tone.wav"))));

            // Set the playback trigger and an audible volume.
            audioFrame.setPlayMode(AudioPlayModePreset.Auto);
            audioFrame.setVolume(AudioVolumeMode.Loud);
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
        Files.writeString(Path.of("output", "audio-4.json"), "{\"recipe\": \"audio-4\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IShapeCollection shapes = deck.getSlides().get_Item(0).getShapes();
        if (!(shapes.get_Item(0) instanceof IAudioFrame audioFrame)) {
            throw new IllegalStateException("Expected an audio frame");
        }
        require(audioFrame.getEmbeddedAudio() != null
                && java.util.Arrays.equals(audioFrame.getEmbeddedAudio().getBinaryData(),
                        Files.readAllBytes(Path.of("fixtures/tone.wav"))), "Expected the embedded sample WAV data");
        require(audioFrame.getPlayMode() == AudioPlayModePreset.Auto, "Expected automatic playback");
        require(audioFrame.getVolume() == AudioVolumeMode.Loud, "Expected the Loud volume preset");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```
