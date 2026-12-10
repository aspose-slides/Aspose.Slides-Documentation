---
title: Create a Parameterized Report
type: docs
weight: 20
url: /jasperreports/examples/parameterized-report/
description: "Fill a JasperReports detail table and bar chart from local data, then check the exported slide and page counts."
---

Pass a title parameter and a collection of rows to a JasperReports design. The detail band shows the category and its revenue. A summary band shows a bar chart for nonempty data.

[Download the complete Maven project](example.zip). Install the exporter and choose a license mode in [Set up JasperReports examples](/slides/jasperreports/examples/getting-started/).

The project includes `ParameterizedReport.jrxml` and generates its data in Java. It uses fixed-width columns, a text field that grows to fit a long label, and a dedicated no-data band. It sets the report locale to keep decimal formatting consistent.

```java
import com.aspose.slides.jasperreports.ASAbstractExporter;
import com.aspose.slides.jasperreports.ASPdfExporter;
import com.aspose.slides.jasperreports.ASPptxExporter;
import com.aspose.slides.jasperreports.License;
import java.io.InputStream;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import net.sf.jasperreports.engine.JRException;
import net.sf.jasperreports.engine.JRExporterParameter;
import net.sf.jasperreports.engine.JRParameter;
import net.sf.jasperreports.engine.JasperCompileManager;
import net.sf.jasperreports.engine.JasperFillManager;
import net.sf.jasperreports.engine.JasperPrint;
import net.sf.jasperreports.engine.data.JRMapCollectionDataSource;

public class ParameterizedExport {
    private static final String LONG_CATEGORY = "Long category: Café, Ω and regional revenue details "
            + "repeated to exercise wrapping in a wide report cell without losing the final marker COMPLETE_VALUE.";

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
        var design = JasperCompileManager.compileReport("ParameterizedReport.jrxml");
        Map<String, Integer> cases = Map.of("empty", 0, "populated", 3, "long-values", 3, "multiple-pages", 24);
        for (var entry : cases.entrySet()) {
            String scenario = entry.getKey();
            List<Map<String, ?>> rows = new ArrayList<>();
            for (int row = 1; row <= entry.getValue(); row++) {
                String category = scenario.equals("long-values") && row == 2
                        ? LONG_CATEGORY : String.format(Locale.ROOT, "Item %02d", row);
                rows.add(Map.of("category", category, "amount", row * 12.5));
            }
            Map<String, Object> parameters = new HashMap<>(Map.of(
                    "ReportTitle", "Revenue report: " + scenario,
                    JRParameter.REPORT_LOCALE, Locale.US));
            JasperPrint print = JasperFillManager.fillReport(design, parameters, new JRMapCollectionDataSource(rows));
            export(new ASPptxExporter(), print, output.resolve(scenario + ".pptx"));
            export(new ASPdfExporter(), print, output.resolve(scenario + ".pdf"));
        }
    }

    private static void export(ASAbstractExporter exporter, JasperPrint print, Path file) throws JRException {
        exporter.setParameter(JRExporterParameter.JASPER_PRINT, print);
        exporter.setParameter(JRExporterParameter.OUTPUT_FILE_NAME, file.toString());
        exporter.exportReport();
    }
}
```

From the extracted project directory, run `mvn compile exec:java "-Dexec.mainClass=ParameterizedExport"`. The program writes a PPTX and a PDF for each case under `output/`.

| File base name | Rows | Slides or PDF pages | Expected result |
| --- | ---: | ---: | --- |
| `empty` | 0 | 1 | Report title and a no-data message |
| `populated` | 3 | 2 | Three rows, with a chart on the second page |
| `long-values` | 3 | 2 | A wrapped category containing “Café, Ω” and ending in `COMPLETE_VALUE.` |
| `multiple-pages` | 24 | 4 | Rows continue across slides. The fourth ends at Item 24, with revenue 300.00 and the chart. |

The table uses slide text. JasperReports renders the bar chart to an image, so the PPTX has no editable chart data. The chart axis abbreviates long or crowded category labels. The repeated column headings and page numbers come from the JRXML bands.

Browse the other [JasperReports examples](/slides/jasperreports/examples/).
