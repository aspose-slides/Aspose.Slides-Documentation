---
title: Note
type: docs
weight: 240
url: /java/examples/elements/note/
keywords:
- code example
- note
- PowerPoint
- presentation
- Java
- Aspose.Slides
description: "Add, read, remove, and update speaker notes in PPTX using Aspose.Slides for Java."
---

This article demonstrates how to add, read, remove, and update notes slides using **Aspose.Slides for Java**.

[Download the complete Maven project](example.zip) and extract it into a writable folder. Use the JDK and Maven versions in the [Java setup guide](/slides/java/examples/getting-started/).

Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=RunAll"` from the extracted folder to run every example. To run one example, replace `RunAll` with the class name shown in its code. Each program writes its own file under `output/` and checks the saved presentation after reopening it.

## **Add a Notes Slide**

Create a notes slide and assign text to it.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class AddNote {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "note-1.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            INotesSlide notesSlide = slide.getNotesSlideManager().addNotesSlide();
            slide.getNotesSlideManager().getNotesSlide().getNotesTextFrame().setText("My note");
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
        Files.writeString(Path.of("output", "note-1.json"), "{\"recipe\": \"note-1\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        INotesSlide note = deck.getSlides().get_Item(0).getNotesSlideManager().getNotesSlide();
        String text = note.getNotesTextFrame().getText();
        boolean licensed = new License().isLicensed();
        require(licensed ? "My note".equals(text) : text.toLowerCase(java.util.Locale.ROOT).contains("evaluation"), "Expected the note text for the active license mode");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Access a Notes Slide**

Read text from an existing notes slide.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class AccessNote {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "note-2.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            INotesSlide notesSlide = slide.getNotesSlideManager().addNotesSlide();

            notesSlide.getNotesTextFrame().setText("Meeting notes");
            String notes = notesSlide.getNotesTextFrame().getText();
            require(!notes.isBlank(), "Expected result of note operation");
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
        Files.writeString(Path.of("output", "note-2.json"), "{\"recipe\": \"note-2\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        INotesSlide note = deck.getSlides().get_Item(0).getNotesSlideManager().getNotesSlide();
        String text = note.getNotesTextFrame().getText();
        boolean licensed = new License().isLicensed();
        require(licensed ? "Meeting notes".equals(text) : text.toLowerCase(java.util.Locale.ROOT).contains("evaluation"), "Expected the note text for the active license mode");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Remove a Notes Slide**

Remove the notes slide associated with a slide.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class RemoveNote {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "note-3.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            INotesSlide notesSlide = slide.getNotesSlideManager().addNotesSlide();

            slide.getNotesSlideManager().removeNotesSlide();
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
        Files.writeString(Path.of("output", "note-3.json"), "{\"recipe\": \"note-3\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        INotesSlide note = deck.getSlides().get_Item(0).getNotesSlideManager().getNotesSlide();
        require(note == null, "Expected the notes slide to be removed");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Update Notes Text**

Change the text of a notes slide.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class UpdateNoteText {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "note-4.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            INotesSlide notesSlide = slide.getNotesSlideManager().addNotesSlide();

            slide.getNotesSlideManager().getNotesSlide().getNotesTextFrame().setText("Old");
            slide.getNotesSlideManager().getNotesSlide().getNotesTextFrame().setText("Updated");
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
        Files.writeString(Path.of("output", "note-4.json"), "{\"recipe\": \"note-4\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        INotesSlide note = deck.getSlides().get_Item(0).getNotesSlideManager().getNotesSlide();
        String text = note.getNotesTextFrame().getText();
        boolean licensed = new License().isLicensed();
        require(licensed ? "Updated".equals(text) : text.toLowerCase(java.util.Locale.ROOT).contains("evaluation"), "Expected the note text for the active license mode");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```
