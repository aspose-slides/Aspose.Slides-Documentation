---
title: VBA Macro
type: docs
weight: 150
url: /java/examples/elements/vba-macro/
keywords:
- code example
- VBA
- macro
- PowerPoint
- presentation
- Java
- Aspose.Slides
description: "Add, read, and remove VBA modules in PPTM presentations using Aspose.Slides for Java."
---

This article demonstrates how to add, access, and remove VBA macros using **Aspose.Slides for Java**.

[Download the complete Maven project](example.zip) and extract it into a writable folder. Use the JDK and Maven versions in the [Java setup guide](/slides/java/examples/getting-started/).

Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=RunAll"` from the extracted folder to run every example. To run one example, replace `RunAll` with the class name shown in its code. Each program writes its own file under `output/` and checks the saved presentation after reopening it.

The programs inspect or edit VBA project data. Macro code is never executed.

## **Add a VBA Macro**

Create a presentation with a VBA project and a simple macro module.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class AddVbaMacro {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "vba-macro-1.pptm");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            presentation.setVbaProject(new VbaProject());

            IVbaModule module = presentation.getVbaProject().getModules().addEmptyModule("Module");
            module.setSourceCode("Sub Test()\n MsgBox \"Hi\" \nEnd Sub");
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
        Files.writeString(Path.of("output", "vba-macro-1.json"), "{\"recipe\": \"vba-macro-1\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        require(deck.getVbaProject().getModules().size() == 1 && deck.getVbaProject().getModules().get_Item(0).getSourceCode().contains("MsgBox"), "Expected one VBA module and its source");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Access a VBA Macro**

Retrieve the first module from the VBA project.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class AccessVbaMacro {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "vba-macro-2.pptm");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            presentation.setVbaProject(new VbaProject());

            IVbaModule module = presentation.getVbaProject().getModules().addEmptyModule("Module");
            module.setSourceCode("Sub Test()\n MsgBox \"Hi\" \nEnd Sub");

            IVbaModule firstModule = presentation.getVbaProject().getModules().get_Item(0);
            require("Module".equals(firstModule.getName()), "Expected result of vba-macro operation");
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
        Files.writeString(Path.of("output", "vba-macro-2.json"), "{\"recipe\": \"vba-macro-2\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        require(deck.getVbaProject().getModules().size() == 1 && "Module".equals(deck.getVbaProject().getModules().get_Item(0).getName()), "Expected to find the named VBA module");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Remove a VBA Macro**

Delete a module from the VBA project.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class RemoveVbaMacro {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "vba-macro-3.pptm");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            presentation.setVbaProject(new VbaProject());

            IVbaModule module = presentation.getVbaProject().getModules().addEmptyModule("Module");
            module.setSourceCode("Sub Test()\n MsgBox \"Hi\" \nEnd Sub");

            presentation.getVbaProject().getModules().remove(module);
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
        Files.writeString(Path.of("output", "vba-macro-3.json"), "{\"recipe\": \"vba-macro-3\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        require(deck.getVbaProject() == null || deck.getVbaProject().getModules().size() == 0, "Removed VBA module must be absent");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```
