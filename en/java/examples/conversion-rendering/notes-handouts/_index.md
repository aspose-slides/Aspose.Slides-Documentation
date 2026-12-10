---
title: "Export Notes and Handouts"
type: docs
weight: 70
url: /java/examples/conversion-rendering/notes-handouts/
description: "Create PDFs with speaker notes or two PowerPoint slides on each handout page."
---

Use `NotesPositions.BottomFull` to retain speaker notes below each slide. Use `HandoutType.Handouts2` in a separate export to put two slides on each page. The default PDF behavior skips the hidden slide in both outputs.

## Run the example

[Download the complete Maven project](example.zip) and extract it to a writable directory. Follow the [Java setup guide](/slides/java/examples/getting-started/) for Temurin JDK 21.0.10+7, Maven 3.9.14 and Aspose.Slides for Java 26.11 (`jdk8`). Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=ExportNotesAndHandouts"` from the extracted directory.

## Java code

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class ExportNotesAndHandouts {
    public static void main(String[] args) throws Exception {
        String license = System.getenv("ASPOSE_LICENSE_PATH");
        if (license != null && !license.isBlank()) {
            new License().setLicense(license);
        }
        Path output = Files.createDirectories(Path.of("output"));
        Path notes = output.resolve("notes.pdf");
        Path handouts = output.resolve("handouts.pdf");
        Presentation deck = new Presentation(Path.of("fixtures", "showcase.pptx").toString());
        try {
            NotesCommentsLayoutingOptions speakerNotes = new NotesCommentsLayoutingOptions();
            speakerNotes.setNotesPosition(NotesPositions.BottomFull);
            PdfOptions notesOptions = new PdfOptions();
            notesOptions.setSlidesLayoutOptions(speakerNotes);
            deck.save(notes.toString(), SaveFormat.Pdf, notesOptions);

            HandoutLayoutingOptions sheet = new HandoutLayoutingOptions();
            sheet.setHandout(HandoutType.Handouts2);
            PdfOptions handoutOptions = new PdfOptions();
            handoutOptions.setSlidesLayoutOptions(sheet);
            deck.save(handouts.toString(), SaveFormat.Pdf, handoutOptions);
        } finally {
            deck.dispose();
        }

        int notesPages = countPages(notes);
        int handoutPages = countPages(handouts);
        if (notesPages != 3 || handoutPages != 2) {
            throw new IllegalStateException("Expected three notes pages and two handout pages");
        }
        Files.writeString(output.resolve("layout-pages.json"),
                "{\"notes\":%d,\"handouts\":%d}%n".formatted(notesPages, handoutPages));
    }

    private static int countPages(Path pdf) {
        Presentation reading = new Presentation();
        try {
            return reading.getSlides().addFromPdf(pdf.toString()).length;
        } finally {
            reading.dispose();
        }
    }
}
```

## Expected output

`output/notes.pdf` has three pages with their speaker notes. `output/handouts.pdf` puts **Alpha** and **Bravo** on page one, then **Charlie** on the final page. The second position on that page is empty.
