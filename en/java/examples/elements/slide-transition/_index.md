---
title: Slide Transition
type: docs
weight: 110
url: /java/examples/elements/slide-transition/
keywords:
- code example
- slide transition
- PowerPoint
- presentation
- Java
- Aspose.Slides
description: "Add, find, and remove slide transitions, and set a timed advance in PPTX using Aspose.Slides for Java."
---

This article demonstrates applying slide transition effects and timings with **Aspose.Slides for Java**.

[Download the complete Maven project](example.zip) and extract it into a writable folder. Use the JDK and Maven versions in the [Java setup guide](/slides/java/examples/getting-started/).

Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=RunAll"` from the extracted folder to run every example. To run one example, replace `RunAll` with the class name shown in its code. Each program writes its own file under `output/` and checks the saved presentation after reopening it.

## **Add a Slide Transition**

Apply a fade transition effect to the first slide.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class AddSlideTransition {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "slide-transition-1.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            // Apply a fade transition.
            slide.getSlideShowTransition().setType(TransitionType.Fade);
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
        Files.writeString(Path.of("output", "slide-transition-1.json"), "{\"recipe\": \"slide-transition-1\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        ISlideShowTransition transition = deck.getSlides().get_Item(0).getSlideShowTransition();
        require(transition.getType() == TransitionType.Fade, "Expected Fade");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Access a Slide Transition**

Read the transition type currently assigned to a slide.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class AccessSlideTransition {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "slide-transition-2.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            slide.getSlideShowTransition().setType(TransitionType.Push);

            // Access the transition type.
            int type = slide.getSlideShowTransition().getType();
            require(type == TransitionType.Push, "Expected result of slide-transition operation");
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
        Files.writeString(Path.of("output", "slide-transition-2.json"), "{\"recipe\": \"slide-transition-2\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        ISlideShowTransition transition = deck.getSlides().get_Item(0).getSlideShowTransition();
        require(transition.getType() == TransitionType.Push, "Expected Push");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Remove a Slide Transition**

Clear any transition effect by setting the type to `None`.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class RemoveSlideTransition {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "slide-transition-3.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            slide.getSlideShowTransition().setType(TransitionType.Fade);

            // Remove transition by setting none.
            slide.getSlideShowTransition().setType(TransitionType.None);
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
        Files.writeString(Path.of("output", "slide-transition-3.json"), "{\"recipe\": \"slide-transition-3\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        ISlideShowTransition transition = deck.getSlides().get_Item(0).getSlideShowTransition();
        require(transition.getType() == TransitionType.None, "Expected no transition");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Set Transition Duration**

Specify how long the slide is displayed before advancing automatically.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class SetTransitionDuration {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "slide-transition-4.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            slide.getSlideShowTransition().setAdvanceOnClick(true);
            slide.getSlideShowTransition().setAdvanceAfter(true);
            slide.getSlideShowTransition().setAdvanceAfterTime(2000); // in milliseconds.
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
        Files.writeString(Path.of("output", "slide-transition-4.json"), "{\"recipe\": \"slide-transition-4\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        ISlideShowTransition transition = deck.getSlides().get_Item(0).getSlideShowTransition();
        require(transition.getAdvanceOnClick() && transition.getAdvanceAfterTime() == 2000, "Expected a two-second advance");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```
