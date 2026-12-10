---
title: PPT, PPTX, PDF and HTML Export
type: docs
weight: 20
url: /jasperreports/ppt-pptx-pdf-and-html-export/
description: "Export a filled JasperReports report using the four exporters in Aspose.Slides for JasperReports 26.6."
---

## Exporters

The Aspose.Slides for JasperReports 26.6 library JAR for JasperReports 6.16.0 provides these four exporters in `com.aspose.slides.jasperreports`.

| Output | Exporter class | One report page becomes |
| --- | --- | --- |
| PPT | `ASPptExporter` | One PowerPoint 97–2003 slide |
| PPTX | `ASPptxExporter` | One PowerPoint slide |
| PDF | `ASPdfExporter` | One PDF page |
| HTML | `ASHtmlExporter` | One inline SVG in the HTML document |

Use `JRExporterParameter.JASPER_PRINT` and `JRExporterParameter.OUTPUT_FILE_NAME` through the legacy `setParameter` API. JasperReports deprecates these parameters, so a compiler deprecation note is expected when building this 26.6 example. Using only `setExporterInput` and `setExporterOutput` leaves the Aspose exporters without an output destination. Other output types, such as XLSX, CSV, or standalone PNG, have no corresponding Aspose exporter in this JAR.

## Export a report to all four formats

[Download the complete Maven project](example.zip). Install the exporter and choose a license mode in [Set up JasperReports examples](/slides/jasperreports/examples/getting-started/).

```java
import com.aspose.slides.jasperreports.ASPptxExporter;
import com.aspose.slides.jasperreports.ASAbstractExporter;
import com.aspose.slides.jasperreports.ASHtmlExporter;
import com.aspose.slides.jasperreports.ASPdfExporter;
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

public class ExportAllFormats {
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
        var design = JasperCompileManager.compileReport("hello.jrxml");
        JasperPrint print = JasperFillManager.fillReport(design, new HashMap<>(), new JREmptyDataSource(1));
        export(new ASPptExporter(), print, output.resolve("report.ppt"));
        export(new ASPptxExporter(), print, output.resolve("report.pptx"));
        export(new ASPdfExporter(), print, output.resolve("report.pdf"));
        export(new ASHtmlExporter(), print, output.resolve("report.html"));
    }

    private static void export(ASAbstractExporter exporter, JasperPrint print, Path file) throws JRException {
        exporter.setParameter(JRExporterParameter.JASPER_PRINT, print);
        exporter.setParameter(JRExporterParameter.OUTPUT_FILE_NAME, file.toString());
        exporter.exportReport();
    }
}
```

From the extracted project directory, run `mvn compile exec:java "-Dexec.mainClass=ExportAllFormats"`. Open `output/report.ppt`, `output/report.pptx`, `output/report.pdf`, and `output/report.html`. Each shows “Hello from JasperReports!” on a single slide or page. The evaluation watermark can extend past the PDF page edges.

![A report exported to a presentation without a license](ppt-pptx-pdf-and-html-export_1.png)

## Map fonts

For PPT and PPTX, pass a map using `ASExporterParameters.PPT_FONT_MAP`. Use the exact report font name, including case, as the key. The target font must be available to the export JVM. See [Export fonts and images to PPTX](/slides/jasperreports/examples/fonts-images/) for a tested mapping and its missing-font cases.

Browse the other [JasperReports examples](/slides/jasperreports/examples/).
