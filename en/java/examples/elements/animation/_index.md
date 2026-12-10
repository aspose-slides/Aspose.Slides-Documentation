---
title: Animation
type: docs
weight: 100
url: /java/examples/elements/animation/
keywords:
- code example
- animation
- PowerPoint
- presentation
- Java
- Aspose.Slides
description: "Add, find, remove, and order shape animation effects in PPTX using Aspose.Slides for Java."
---

This article demonstrates how to create simple animations and manage their sequence using **Aspose.Slides for Java**.

[Download the complete Maven project](example.zip) and extract it into a writable folder. Use the JDK and Maven versions in the [Java setup guide](/slides/java/examples/getting-started/).

Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=RunAll"` from the extracted folder to run every example. To run one example, replace `RunAll` with the class name shown in its code. Each program writes its own file under `output/` and checks the saved presentation after reopening it.

## **Add an Animation**

Create a rectangle shape and apply a fade effect triggered on click.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class AddAnimation {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "animation-1.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 50, 50, 100, 100);

            // Fade effect.
            slide.getTimeline().getMainSequence().addEffect(
                    shape, EffectType.Fade, EffectSubtype.None, EffectTriggerType.OnClick
            );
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
        Files.writeString(Path.of("output", "animation-1.json"), "{\"recipe\": \"animation-1\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        ISequence effects = deck.getSlides().get_Item(0).getTimeline().getMainSequence();
        require(effects.getCount() == 1 && effects.get_Item(0).getTargetShape() != null, "Expected one effect with a shape target");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Access an Animation**

Retrieve the first animation effect from the slide timeline.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class AccessAnimation {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "animation-2.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 50, 50, 100, 100);
            slide.getTimeline().getMainSequence().addEffect(
                    shape, EffectType.Fade, EffectSubtype.None, EffectTriggerType.OnClick);

            // Access the first animation effect.
            IEffect effect = slide.getTimeline().getMainSequence().get_Item(0);
            require(effect.getTargetShape() != null, "Expected result of animation operation");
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
        Files.writeString(Path.of("output", "animation-2.json"), "{\"recipe\": \"animation-2\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        ISequence effects = deck.getSlides().get_Item(0).getTimeline().getMainSequence();
        require(effects.getCount() == 1 && effects.get_Item(0).getTargetShape() != null, "Expected to find one effect");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Remove an Animation**

Remove an animation effect from the sequence.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class RemoveAnimation {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "animation-3.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 50, 50, 100, 100);
            IEffect effect = slide.getTimeline().getMainSequence().addEffect(
                    shape, EffectType.Fade, EffectSubtype.None, EffectTriggerType.OnClick);

            // Remove the effect.
            slide.getTimeline().getMainSequence().remove(effect);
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
        Files.writeString(Path.of("output", "animation-3.json"), "{\"recipe\": \"animation-3\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        ISequence effects = deck.getSlides().get_Item(0).getTimeline().getMainSequence();
        require(effects.getCount() == 0, "Expected the timeline to be empty");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Sequence Animations**

Add multiple effects and demonstrate the order in which animations occur.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class SequenceAnimations {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "animation-4.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            IAutoShape shape1 = slide.getShapes().addAutoShape(ShapeType.Rectangle, 50, 50, 100, 100);
            IAutoShape shape2 = slide.getShapes().addAutoShape(ShapeType.Ellipse, 200, 50, 100, 100);

            ISequence sequence = slide.getTimeline().getMainSequence();
            sequence.addEffect(shape1, EffectType.Fly, EffectSubtype.Bottom, EffectTriggerType.OnClick);
            sequence.addEffect(shape2, EffectType.Fly, EffectSubtype.Bottom, EffectTriggerType.OnClick);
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
        Files.writeString(Path.of("output", "animation-4.json"), "{\"recipe\": \"animation-4\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        ISequence effects = deck.getSlides().get_Item(0).getTimeline().getMainSequence();
        require(effects.getCount() == 2 && effects.get_Item(0).getTargetShape().getX() == 50 && effects.get_Item(1).getTargetShape().getX() == 200, "Expected animation targets in sequence order");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```
