---
title: "Create, Open, and Save Presentations"
type: docs
weight: 10
url: /java/examples/presentations/create-open-save/
description: "Create a PPTX, add a slide to a saved deck, and preserve the input file."
---

A new `Presentation` already contains one slide. Add content to it, then save the deck as PPTX. Open the supplied `east.pptx` separately, append a slide and save to a different path. Dispose both presentation instances in `finally` blocks, including when a save fails.

## Run the example

[Download the complete Maven project](example.zip) and extract it into a writable directory. Follow the [Java setup guide](/slides/java/examples/getting-started/) for Temurin JDK 21.0.10+7, Maven 3.9.14 and Aspose.Slides for Java 26.11 (`jdk8`). The project includes original synthetic input. Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=CreateOpenSave"` from the extracted directory.

## Java code

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;
import java.security.MessageDigest;

public class CreateOpenSave {
    public static void main(String[] args) throws Exception {
        String license = System.getenv("ASPOSE_LICENSE_PATH");
        if (license != null && !license.isBlank()) {
            new License().setLicense(license);
        }
        Path input = Path.of("fixtures", "east.pptx");
        Path output = Files.createDirectories(Path.of("output"));
        Path created = output.resolve("created.pptx");
        Path edited = output.resolve("edited.pptx");
        byte[] before = digest(input);

        Presentation presentation = new Presentation();
        try {
            addTitle(presentation.getSlides().get_Item(0), "Quarterly update");
            presentation.save(created.toString(), SaveFormat.Pptx);
        } finally {
            presentation.dispose();
        }

        Presentation copy = new Presentation(input.toString());
        try {
            ILayoutSlide blank = copy.getLayoutSlides().getByType(SlideLayoutType.Blank);
            addTitle(copy.getSlides().addEmptySlide(blank), "Next steps");
            copy.save(edited.toString(), SaveFormat.Pptx);
        } finally {
            copy.dispose();
        }

        verify(created, 1, "Quarterly update", license);
        verify(edited, 4, "Next steps", license);
        if (!MessageDigest.isEqual(before, digest(input))) {
            throw new IllegalStateException("The input presentation changed");
        }
    }

    private static void addTitle(ISlide slide, String text) {
        IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 65, 80, 430, 64);
        shape.setName("Example heading");
        shape.addTextFrame(text);
    }

    private static void verify(Path file, int count, String title, String license) {
        Presentation reopened = new Presentation(file.toString());
        try {
            if (reopened.getSlides().size() != count) {
                throw new IllegalStateException("Unexpected saved slide count in " + file);
            }
            ISlide slide = reopened.getSlides().get_Item(count - 1);
            for (IShape shape : slide.getShapes()) {
                if (shape instanceof IAutoShape box && "Example heading".equals(shape.getName())) {
                    if (license != null && !license.isBlank() && !title.equals(box.getTextFrame().getText())) {
                        throw new IllegalStateException("Unexpected saved heading in " + file);
                    }
                    return;
                }
            }
            throw new IllegalStateException("Missing heading in " + file);
        } finally {
            reopened.dispose();
        }
    }

    private static byte[] digest(Path path) throws Exception {
        return MessageDigest.getInstance("SHA-256").digest(Files.readAllBytes(path));
    }
}
```

## Expected output

Open `output/created.pptx` to see **Quarterly update** on a single slide. `output/edited.pptx` contains the three input slides followed by **Next steps**. The program checks the input SHA-256 after reopening the two outputs. Evaluation can change what `getText()` returns, so the example checks exact text through the API in licensed mode. The headings are present in the saved slide XML in both modes.
