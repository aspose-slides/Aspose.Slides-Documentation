---
title: Comment
type: docs
weight: 230
url: /java/examples/elements/comment/
keywords:
- code example
- comment
- PowerPoint
- presentation
- Java
- Aspose.Slides
description: "Add, find, and remove modern comments and add replies in PPTX using Aspose.Slides for Java."
---

This article demonstrates adding, reading, removing, and replying to modern comments using **Aspose.Slides for Java**.

[Download the complete Maven project](example.zip) and extract it into a writable folder. Use the JDK and Maven versions in the [Java setup guide](/slides/java/examples/getting-started/).

Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=RunAll"` from the extracted folder to run every example. To run one example, replace `RunAll` with the class name shown in its code. Each program writes its own file under `output/` and checks the saved presentation after reopening it.

## **Add a Modern Comment**

Create a comment authored by a user and save the presentation.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;
import java.nio.file.Files;
import java.nio.file.Path;

public class AddModernComment {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "comment-1.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            ICommentAuthor author = presentation.getCommentAuthors().addAuthor("User", "U1");
            author.getComments().addModernComment(
                    "This is a modern comment", slide, null, new Point2D.Float(100, 100), new java.util.Date());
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
        Files.writeString(Path.of("output", "comment-1.json"), "{\"recipe\": \"comment-1\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        ICommentAuthorCollection authors = deck.getCommentAuthors();
        require(authors.size() == 1 && "User".equals(authors.get_Item(0).getName()) && authors.get_Item(0).getComments().get_Item(0) instanceof IModernComment, "Expected a modern comment by User");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Access a Modern Comment**

Read a modern comment from an existing presentation.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Date;

public class AccessModernComment {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "comment-2.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);
            ICommentAuthor author = presentation.getCommentAuthors().addAuthor("User", "U1");
            IModernComment comment = author.getComments().addModernComment(
                    "This is a modern comment", slide, null, new Point2D.Float(100, 100), new Date());
            System.out.println(author.getName() + ": " + comment.getText());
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
        Files.writeString(Path.of("output", "comment-2.json"), "{\"recipe\": \"comment-2\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        ICommentAuthorCollection authors = deck.getCommentAuthors();
        require(authors.size() == 1 && authors.get_Item(0).getComments().get_Item(0).getPosition().x == 100, "Expected to find the comment position");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Remove a Modern Comment**

Remove a comment and save the updated file.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Date;

public class RemoveModernComment {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "comment-3.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);
            ICommentAuthor author = presentation.getCommentAuthors().addAuthor("User", "U1");
            IModernComment comment = author.getComments().addModernComment(
                    "This is a modern comment", slide, null, new Point2D.Float(100, 100), new Date());
            comment.remove();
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
        Files.writeString(Path.of("output", "comment-3.json"), "{\"recipe\": \"comment-3\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        ICommentAuthorCollection authors = deck.getCommentAuthors();
        require(authors.size() == 0 || authors.get_Item(0).getComments().size() == 0, "Removed comment must be absent");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Reply to a Modern Comment**

Add replies to a parent modern comment.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;
import java.nio.file.Files;
import java.nio.file.Path;

public class ReplyToModernComment {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "comment-4.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            ICommentAuthor author = presentation.getCommentAuthors().addAuthor("User", "U1");

            IModernComment parentComment = author.getComments().addModernComment(
                    "Parent comment", slide, null, new Point2D.Float(100, 100), new java.util.Date());

            IModernComment reply1 = author.getComments().addModernComment(
                    "Reply 1", slide, null, new Point2D.Float(110, 100), new java.util.Date());

            IModernComment reply2 = author.getComments().addModernComment(
                    "Reply 2", slide, null, new Point2D.Float(120, 100), new java.util.Date());

            reply1.setParentComment(parentComment);
            reply2.setParentComment(parentComment);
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
        Files.writeString(Path.of("output", "comment-4.json"), "{\"recipe\": \"comment-4\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        ICommentAuthorCollection authors = deck.getCommentAuthors();
        require(authors.get_Item(0).getComments().size() == 3 && authors.get_Item(0).getComments().get_Item(1).getParentComment() == authors.get_Item(0).getComments().get_Item(0) && authors.get_Item(0).getComments().get_Item(2).getParentComment() == authors.get_Item(0).getComments().get_Item(0), "Expected one parent comment and two replies to it");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```
