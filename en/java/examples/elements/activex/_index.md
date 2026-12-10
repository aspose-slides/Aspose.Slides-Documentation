---
title: ActiveX
type: docs
weight: 200
url: /java/examples/elements/activex/
keywords:
- code example
- ActiveX
- PowerPoint
- presentation
- Java
- Aspose.Slides
description: "Add, inspect, remove, and configure ActiveX control data in PPTM presentations using Aspose.Slides for Java."
---

This article demonstrates how to add, access, remove, and configure ActiveX controls in a presentation using **Aspose.Slides for Java**.

[Download the complete Maven project](example.zip) and extract it into a writable folder. Use the JDK and Maven versions in the [Java setup guide](/slides/java/examples/getting-started/).

Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=RunAll"` from the extracted folder to run every example. To run one example, replace `RunAll` with the class name shown in its code. Each program writes its own file under `output/` and checks the saved presentation after reopening it.

These programs inspect ActiveX data in PPTM. Playing the embedded control requires a compatible PowerPoint environment.

## **Add an ActiveX Control**

Insert a new ActiveX control and optionally set its properties.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class AddActiveX {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "activex-1.pptm");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            // Add a new ActiveX control.
            IControl control = slide.getControls().addControl(ControlType.WindowsMediaPlayer, 50, 50, 100, 50);

            // Optionally set some properties.
            control.getProperties().add("Value", "Default text");
            verify(presentation);
            presentation.save(output.toString(), SaveFormat.Pptm);
        } finally {
            presentation.dispose();
        }
        Presentation reopened = new Presentation(output.toString());
        try {
            verify(reopened);
        } finally {
            reopened.dispose();
        }
        Files.writeString(Path.of("output", "activex-1.json"), "{\"recipe\": \"activex-1\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IControlCollection controls = deck.getSlides().get_Item(0).getControls();
        require(controls.size() == 1 && "Default text".equals(controls.get_Item(0).getProperties().get_Item("Value")), "Expected a control carrying its example value");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Access an ActiveX Control**

Read information from the first ActiveX control on the slide.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class AccessActiveX {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "activex-2.pptm");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);
            IControl control = slide.getControls().addControl(ControlType.WindowsMediaPlayer, 50, 50, 100, 50);
            control.getProperties().add("Value", "Default text");
            IControl first = slide.getControls().get_Item(0);
            System.out.println(first.getName() + ": " + first.getProperties().get_Item("Value"));
            verify(presentation);
            presentation.save(output.toString(), SaveFormat.Pptm);
        } finally {
            presentation.dispose();
        }
        Presentation reopened = new Presentation(output.toString());
        try {
            verify(reopened);
        } finally {
            reopened.dispose();
        }
        Files.writeString(Path.of("output", "activex-2.json"), "{\"recipe\": \"activex-2\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IControlCollection controls = deck.getSlides().get_Item(0).getControls();
        require(controls.size() == 1 && "WindowsMediaPlayer".equals(controls.get_Item(0).getName()), "Expected to find the media control");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Remove an ActiveX Control**

Delete an existing ActiveX control from the slide.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class RemoveActiveX {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "activex-3.pptm");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);
            IControl control = slide.getControls().addControl(ControlType.WindowsMediaPlayer, 50, 50, 100, 50);
            control.getProperties().add("Value", "Default text");
            slide.getControls().removeAt(0);
            verify(presentation);
            presentation.save(output.toString(), SaveFormat.Pptm);
        } finally {
            presentation.dispose();
        }
        Presentation reopened = new Presentation(output.toString());
        try {
            verify(reopened);
        } finally {
            reopened.dispose();
        }
        Files.writeString(Path.of("output", "activex-3.json"), "{\"recipe\": \"activex-3\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IControlCollection controls = deck.getSlides().get_Item(0).getControls();
        require(controls.size() == 0, "Removed control must be absent");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Set ActiveX Properties**

Add a control and configure several ActiveX properties.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class SetActiveXProperties {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "activex-4.pptm");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            // Add a Windows Media Player control and configure properties.
            IControl control = slide.getControls().addControl(ControlType.WindowsMediaPlayer, 50, 50, 150, 50);
            control.getProperties().set_Item("Caption", "Click Me");
            control.getProperties().set_Item("Enabled", "true");
            verify(presentation);
            presentation.save(output.toString(), SaveFormat.Pptm);
        } finally {
            presentation.dispose();
        }
        Presentation reopened = new Presentation(output.toString());
        try {
            verify(reopened);
        } finally {
            reopened.dispose();
        }
        Files.writeString(Path.of("output", "activex-4.json"), "{\"recipe\": \"activex-4\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        IControlCollection controls = deck.getSlides().get_Item(0).getControls();
        require(controls.size() == 1 && "Click Me".equals(controls.get_Item(0).getProperties().get_Item("Caption")) && "true".equals(controls.get_Item(0).getProperties().get_Item("Enabled")), "Expected the configured control properties");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```
