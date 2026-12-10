---
title: Demos Setup
type: docs
weight: 70
url: /jasperreports/demos-setup/
description: "Build the JasperReports Shapes demo and export the filled report to PPT and PPTX."
---

## What the demos are

The Aspose.Slides for JasperReports distribution includes eight JasperReports samples adapted to export to PowerPoint. Start with **Shapes**. It draws lines, rectangles, and ellipses and labels them on one page.

[Download the complete Maven project](example.zip). It contains the Shapes design, a Java exporter program, a Maven build, and the report license notices. The project adapts the [JasperReports 6.16.0 Shapes design](https://github.com/Jaspersoft/jasperreports/blob/7338836d793ef4f43d97cc2cfeb98b2115b731d1/jasperreports/demo/samples/shapes/reports/ShapesReport.jrxml) to use DejaVu Sans 8 pt so its longer labels fit in the tested exports on both operating systems.

## Build a demo

Install the exporter and choose a license mode in [Set up JasperReports examples](/slides/jasperreports/examples/getting-started/). The report design supplies the shapes and labels. A `JREmptyDataSource(1)` provides its single record, with no external data source.

```java
import com.aspose.slides.jasperreports.ASPptxExporter;
import com.aspose.slides.jasperreports.ASAbstractExporter;
import com.aspose.slides.jasperreports.ASPptExporter;
import net.sf.jasperreports.engine.JRException;
import com.aspose.slides.jasperreports.License;
import java.io.InputStream;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.HashMap;
import net.sf.jasperreports.engine.JREmptyDataSource;
import net.sf.jasperreports.engine.JRExporterParameter;
import net.sf.jasperreports.engine.JasperCompileManager;
import net.sf.jasperreports.engine.JasperFillManager;
import net.sf.jasperreports.engine.JasperPrint;

public class ShapesExport {
    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        License license = new License();
        if (licensePath != null) {
            try (InputStream input = Files.newInputStream(Path.of(licensePath))) {
                license.setLicense(input);
            }
        }
        if (license.isLicensed() != (licensePath != null)) {
            throw new IllegalStateException("The exporter did not enter the requested license mode.");
        }

        Path output = Files.createDirectories(Path.of("output"));
        var design = JasperCompileManager.compileReport("ShapesReport.jrxml");
        JasperPrint print = JasperFillManager.fillReport(design, new HashMap<>(), new JREmptyDataSource(1));
        export(new ASPptExporter(), print, output.resolve("shapes.ppt"));
        export(new ASPptxExporter(), print, output.resolve("shapes.pptx"));
    }

    private static void export(ASAbstractExporter exporter, JasperPrint print, Path file) throws JRException {
        exporter.setParameter(JRExporterParameter.JASPER_PRINT, print);
        exporter.setParameter(JRExporterParameter.OUTPUT_FILE_NAME, file.toString());
        exporter.exportReport();
    }
}
```

From the extracted project directory, run `mvn compile exec:java "-Dexec.mainClass=ShapesExport"`. Open `output/shapes.ppt` and `output/shapes.pptx`. Each contains one slide with all 13 labels, four lines, and two ellipses. The Shapes geometry remains editable. The evaluation watermark can overlap shapes and labels.

## Change the exporter class before you build

Some older demo sources still call `com.aspose.slides.jasperreports.JRPptExporter`. Use `ASPptExporter` for PPT and `ASPptxExporter` for PPTX with version 26.6. The original Ant projects expect the JasperReports source tree and some expect the JasperReports demo database. The Maven project above runs the Shapes workflow in a standalone directory.

Browse the other [JasperReports examples](/slides/jasperreports/examples/).
