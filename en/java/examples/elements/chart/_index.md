---
title: Chart
type: docs
weight: 60
url: /java/examples/elements/chart/
keywords:
- code example
- chart
- PowerPoint
- presentation
- Java
- Aspose.Slides
description: "Add, find, and remove charts, and update a chart title and data point in PPTX using Aspose.Slides for Java."
---

Examples for adding, accessing, removing, and updating different chart types with **Aspose.Slides for Java**. The snippets below demonstrate basic chart operations.

[Download the complete Maven project](example.zip) and extract it into a writable folder. Use the JDK and Maven versions in the [Java setup guide](/slides/java/examples/getting-started/).

Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=RunAll"` from the extracted folder to run every example. To run one example, replace `RunAll` with the class name shown in its code. Each program writes its own file under `output/` and checks the saved presentation after reopening it.

## **Add a Chart**

This method adds a simple area chart to the first slide.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class AddChart {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "chart-1.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            // Add a simple area chart to the first slide.
            IChart chart = slide.getShapes().addChart(ChartType.Area, 50, 50, 400, 300);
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
        Files.writeString(Path.of("output", "chart-1.json"), "{\"recipe\": \"chart-1\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        require(deck.getSlides().get_Item(0).getShapes().get_Item(0) instanceof IChart chart && chart.getType() == ChartType.Area && chart.getChartData().getSeries().size() > 0, "Expected an area chart with sample data");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Access a Chart**

After creating a chart, you can retrieve it through the shape collection.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class AccessChart {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "chart-2.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            IChart chart = slide.getShapes().addChart(ChartType.Line, 50, 50, 400, 300);

            // Access the first chart on the slide.
            IChart firstChart = null;
            for (IShape shape : slide.getShapes()) {
                if (shape instanceof IChart) {
                    firstChart = (IChart) shape;
                    break;
                }
            }
            require(firstChart != null && firstChart.getType() == ChartType.Line, "Expected result of chart operation");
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
        Files.writeString(Path.of("output", "chart-2.json"), "{\"recipe\": \"chart-2\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        require(deck.getSlides().get_Item(0).getShapes().get_Item(0) instanceof IChart chart && chart.getType() == ChartType.Line, "Expected to find the line chart");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Remove a Chart**

The following code removes a chart from a slide.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;

public class RemoveChart {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "chart-3.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            IChart chart = slide.getShapes().addChart(ChartType.Pie, 50, 50, 400, 300);

            // Remove the chart.
            slide.getShapes().remove(chart);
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
        Files.writeString(Path.of("output", "chart-3.json"), "{\"recipe\": \"chart-3\", \"verified\": true}\n");
    }

    private static void verify(Presentation deck) throws Exception {
        require(java.util.Arrays.stream(deck.getSlides().get_Item(0).getShapes().toArray()).noneMatch(IChart.class::isInstance), "Removed pie chart must be absent");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```

## **Update Chart Data**

Set a visible chart title and update the first data point to 125.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.zip.ZipFile;
import javax.xml.XMLConstants;
import javax.xml.parsers.DocumentBuilderFactory;
import org.w3c.dom.Document;
import org.w3c.dom.Element;

public class UpdateChartData {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        if (licensePath != null && !licensePath.isBlank()) {
            new License().setLicense(licensePath);
        }
        Path output = Path.of("output", "chart-4.pptx");
        Files.createDirectories(output.getParent());
        Presentation presentation = new Presentation();
        try {
            ISlide slide = presentation.getSlides().get_Item(0);

            IChart chart = slide.getShapes().addChart(ChartType.Column3D, 50, 50, 400, 300);

            // Change the chart title.
            chart.setTitle(true);
            chart.getChartTitle().addTextFrameForOverriding("Sales Report");
            chart.getChartData().getSeries().get_Item(0).getDataPoints().get_Item(0)
                    .getValue().getAsCell().setValue(125.0d);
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
        require("Sales Report".equals(persisted), "Unexpected text in the saved XML part");
        double firstPoint = savedFirstPoint(xml);
        require(firstPoint == 125.0, "Expected 125 as the first saved chart value");
        Files.writeString(Path.of("output", "chart-4.json"), "{\"recipe\": \"chart-4\", \"verified\": true, \"savedText\": \"%s\", \"pointValue\": %s}\n".formatted(persisted, firstPoint));
    }

    private static void verify(Presentation deck) throws Exception {
        require(deck.getSlides().get_Item(0).getShapes().get_Item(0) instanceof IChart chart && chart.hasTitle() && ((Number) chart.getChartData().getSeries().get_Item(0).getDataPoints().get_Item(0).getValue().getAsCell().getValue()).doubleValue() == 125.0, "Expected a visible chart title and a first series value of 125");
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
             var input = archive.getInputStream(archive.getEntry("ppt/charts/chart1.xml"))) {
            return factory.newDocumentBuilder().parse(input);
        }
    }

    private static String savedText(Document xml) {
        var titles = xml.getElementsByTagNameNS("http://schemas.openxmlformats.org/drawingml/2006/chart", "title");
        for (int i = 0; i < titles.getLength(); i++) {
            Element title = (Element) titles.item(i);
            if ("chart".equals(title.getParentNode().getLocalName())) {
                return drawingText(title);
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

    private static double savedFirstPoint(Document xml) {
        String chartNamespace = "http://schemas.openxmlformats.org/drawingml/2006/chart";
        Element series = (Element) xml.getElementsByTagNameNS(chartNamespace, "ser").item(0);
        Element values = (Element) series.getElementsByTagNameNS(chartNamespace, "val").item(0);
        var points = values.getElementsByTagNameNS(chartNamespace, "pt");
        for (int i = 0; i < points.getLength(); i++) {
            Element point = (Element) points.item(i);
            if ("0".equals(point.getAttribute("idx"))) {
                return Double.parseDouble(point.getElementsByTagNameNS(chartNamespace, "v").item(0).getTextContent());
            }
        }
        throw new IllegalStateException("Expected the first saved chart point");
    }

}
```
