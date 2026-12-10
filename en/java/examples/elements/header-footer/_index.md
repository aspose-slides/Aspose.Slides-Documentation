---
title: Header Footer
type: docs
weight: 220
url: /java/examples/elements/header-footer/
keywords:
- code example
- header
- footer
- PowerPoint
- presentation
- Java
- Aspose.Slides
description: "Set visible footer text and date text in PPTX using Aspose.Slides for Java."
---

This article demonstrates how to add footers and update date and time placeholders using **Aspose.Slides for Java**.

[Download the complete Maven project](example.zip) and extract it into a writable folder. Use the JDK and Maven versions in the [Java setup guide](/slides/java/examples/getting-started/).

Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=RunAll"` from the extracted folder to run every example. To run one example, replace `RunAll` with the class name shown in its code. Each program writes its own file under `output/` and checks the saved presentation after reopening it.

## **Add a Footer**

Add text to the footer area of a slide and make it visible.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.zip.ZipFile;
import javax.xml.XMLConstants;
import javax.xml.parsers.DocumentBuilderFactory;
import org.w3c.dom.Document;
import org.w3c.dom.Element;

public class AddHeaderFooter {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "header-footer-1.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            slide.getHeaderFooterManager().setFooterVisibility(true);
            slide.getHeaderFooterManager().setFooterText("My footer");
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
        Document xml = readSavedPart(output);
        String persisted = savedText(xml);
        require("My footer".equals(persisted), "Unexpected text in the saved XML part");
        Files.writeString(Path.of("output", "header-footer-1.json"), "{\"recipe\": \"header-footer-1\", \"verified\": true, \"savedText\": \"%s\"}\n".formatted(persisted));
    }

    private static void verify(Presentation deck) throws Exception {
        ISlideHeaderFooterManager manager = deck.getSlides().get_Item(0).getHeaderFooterManager();
        require(manager.isFooterVisible(), "Expected a visible footer placeholder");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }

    private static Document readSavedPart(Path output) throws Exception {
        DocumentBuilderFactory factory = DocumentBuilderFactory.newInstance();
        factory.setNamespaceAware(true);
        factory.setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, true);
        factory.setAttribute(XMLConstants.ACCESS_EXTERNAL_DTD, "");
        factory.setAttribute(XMLConstants.ACCESS_EXTERNAL_SCHEMA, "");
        try (ZipFile archive = new ZipFile(output.toFile());
             var input = archive.getInputStream(archive.getEntry("ppt/slides/slide1.xml"))) {
            return factory.newDocumentBuilder().parse(input);
        }
    }

    private static String savedText(Document xml) {
        String presentationNamespace = "http://schemas.openxmlformats.org/presentationml/2006/main";
        var shapes = xml.getElementsByTagNameNS(presentationNamespace, "sp");
        for (int i = 0; i < shapes.getLength(); i++) {
            Element shape = (Element) shapes.item(i);
            var placeholders = shape.getElementsByTagNameNS(presentationNamespace, "ph");
            if (placeholders.getLength() == 1
                    && "ftr".equals(((Element) placeholders.item(0)).getAttribute("type"))) {
                return drawingText(shape);
            }
        }
        throw new IllegalStateException("Expected text is missing from the saved XML part");
    }

    private static String drawingText(Element element) {
        var runs = element.getElementsByTagNameNS("http://schemas.openxmlformats.org/drawingml/2006/main", "t");
        StringBuilder result = new StringBuilder();
        for (int i = 0; i < runs.getLength(); i++) {
            result.append(runs.item(i).getTextContent());
        }
        return result.toString();
    }

}
```

## **Update Date and Time**

Modify the date and time placeholder on a slide.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.zip.ZipFile;
import javax.xml.XMLConstants;
import javax.xml.parsers.DocumentBuilderFactory;
import org.w3c.dom.Document;
import org.w3c.dom.Element;

public class UpdateDateTime {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "header-footer-2.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            slide.getHeaderFooterManager().setDateTimeVisibility(true);
            slide.getHeaderFooterManager().setDateTimeText("01/01/2024");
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
        Document xml = readSavedPart(output);
        String persisted = savedText(xml);
        require("01/01/2024".equals(persisted), "Unexpected text in the saved XML part");
        Files.writeString(Path.of("output", "header-footer-2.json"), "{\"recipe\": \"header-footer-2\", \"verified\": true, \"savedText\": \"%s\"}\n".formatted(persisted));
    }

    private static void verify(Presentation deck) throws Exception {
        ISlideHeaderFooterManager manager = deck.getSlides().get_Item(0).getHeaderFooterManager();
        require(manager.isDateTimeVisible(), "Expected a visible date and time placeholder");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }

    private static Document readSavedPart(Path output) throws Exception {
        DocumentBuilderFactory factory = DocumentBuilderFactory.newInstance();
        factory.setNamespaceAware(true);
        factory.setFeature(XMLConstants.FEATURE_SECURE_PROCESSING, true);
        factory.setAttribute(XMLConstants.ACCESS_EXTERNAL_DTD, "");
        factory.setAttribute(XMLConstants.ACCESS_EXTERNAL_SCHEMA, "");
        try (ZipFile archive = new ZipFile(output.toFile());
             var input = archive.getInputStream(archive.getEntry("ppt/slides/slide1.xml"))) {
            return factory.newDocumentBuilder().parse(input);
        }
    }

    private static String savedText(Document xml) {
        String presentationNamespace = "http://schemas.openxmlformats.org/presentationml/2006/main";
        var shapes = xml.getElementsByTagNameNS(presentationNamespace, "sp");
        for (int i = 0; i < shapes.getLength(); i++) {
            Element shape = (Element) shapes.item(i);
            var placeholders = shape.getElementsByTagNameNS(presentationNamespace, "ph");
            if (placeholders.getLength() == 1
                    && "dt".equals(((Element) placeholders.item(0)).getAttribute("type"))) {
                return drawingText(shape);
            }
        }
        throw new IllegalStateException("Expected text is missing from the saved XML part");
    }

    private static String drawingText(Element element) {
        var runs = element.getElementsByTagNameNS("http://schemas.openxmlformats.org/drawingml/2006/main", "t");
        StringBuilder result = new StringBuilder();
        for (int i = 0; i < runs.getLength(); i++) {
            result.append(runs.item(i).getTextContent());
        }
        return result.toString();
    }

}
```
