---
title: Export Fonts and Images to PPTX
type: docs
weight: 30
url: /jasperreports/examples/fonts-images/
description: "Map a report font, export a local picture, and check which PowerPoint objects stay editable."
---

Export a page with DejaVu Sans text, a rectangle, and a local PNG. The project uses the DejaVu font extension from JasperReports and registers DejaVu Sans Mono in the current Java process for the font-map test.

[Download the complete Maven project](example.zip). Install the exporter and choose a license mode in [Set up JasperReports examples](/slides/jasperreports/examples/getting-started/).

```java
import com.aspose.slides.jasperreports.ASExporterParameters;
import com.aspose.slides.jasperreports.ASPptxExporter;
import com.aspose.slides.jasperreports.License;
import java.awt.Font;
import java.awt.GraphicsEnvironment;
import java.io.InputStream;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.HashMap;
import java.util.Map;
import java.util.Objects;
import net.sf.jasperreports.engine.JREmptyDataSource;
import net.sf.jasperreports.engine.JRException;
import net.sf.jasperreports.engine.JRExporterParameter;
import net.sf.jasperreports.engine.JasperCompileManager;
import net.sf.jasperreports.engine.JasperFillManager;
import net.sf.jasperreports.engine.JasperPrint;
import net.sf.jasperreports.engine.design.JasperDesign;
import net.sf.jasperreports.engine.util.JRFontNotFoundException;
import net.sf.jasperreports.engine.xml.JRXmlLoader;

public class ExportFontsAndImages {
    private static final String SOURCE_FONT = "DejaVu Sans";
    private static final String MAPPING_FONT = "DejaVu Sans Mono";
    private static final String MISSING_FONT = "Demo Font That Does Not Exist 391";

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
        String fontPath = "/net/sf/jasperreports/fonts/dejavu/DejaVuSansMono.ttf";
        try (InputStream input = Objects.requireNonNull(ExportFontsAndImages.class.getResourceAsStream(fontPath))) {
            // Register the mapping font for this JVM only.
            GraphicsEnvironment.getLocalGraphicsEnvironment().registerFont(Font.createFont(Font.TRUETYPE_FONT, input));
        }

        Map<String, Object> parameters = Map.of("ImagePath", Path.of("swatch.png").toAbsolutePath().toString());
        JasperDesign design = JRXmlLoader.load("FontsAndImages.jrxml");
        JasperPrint print = fill(design, parameters);
        export(print, MAPPING_FONT, output.resolve("mapped.pptx"));
        export(print, MISSING_FONT, output.resolve("fallback.pptx"));

        design.getStyles()[0].setFontName(MISSING_FONT);
        try {
            fill(design, parameters);
            throw new IllegalStateException("The missing font should have failed during JasperReports fill.");
        } catch (JRFontNotFoundException expected) {
            // No report was filled for this case, so there is nothing to export.
            Files.writeString(output.resolve("missing-font.txt"), expected.getClass().getName() + System.lineSeparator());
        }
    }

    private static JasperPrint fill(JasperDesign design, Map<String, Object> parameters) throws JRException {
        return JasperFillManager.fillReport(JasperCompileManager.compileReport(design),
                new HashMap<>(parameters), new JREmptyDataSource(1));
    }

    private static void export(JasperPrint print, String targetFont, Path file) throws JRException {
        ASPptxExporter exporter = new ASPptxExporter();
        exporter.setParameter(JRExporterParameter.JASPER_PRINT, print);
        exporter.setParameter(JRExporterParameter.OUTPUT_FILE_NAME, file.toString());
        exporter.setParameter(ASExporterParameters.PPT_FONT_MAP, Map.of(SOURCE_FONT, targetFont));
        exporter.exportReport();
    }
}
```

From the extracted project directory, run `mvn compile exec:java "-Dexec.mainClass=ExportFontsAndImages"`. Check these files in `output/`.

| Output | What to check |
| --- | --- |
| `mapped.pptx` | The editable text names DejaVu Sans Mono, and the accent and Ω are preserved. |
| `fallback.pptx` | The unavailable mapping target is ignored. The text keeps the DejaVu Sans font name. |
| `missing-font.txt` | JasperReports rejects a missing font specified by the report design during fill. This case writes no deck. |

The text and rectangle are editable PowerPoint shapes. The colored image is a separate picture you can move, resize, or replace. Its pixels remain raster data. PowerPoint needs the named font on the viewing machine because these decks do not embed fonts.

Browse the other [JasperReports examples](/slides/jasperreports/examples/).
