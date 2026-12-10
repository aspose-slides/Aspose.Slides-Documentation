---
title: "Run the Java Examples"
type: docs
weight: 1
url: /java/examples/getting-started/
description: "Install Aspose.Slides for Java, run complete Maven examples, and check PPTX, PDF and PNG output."
---

[Download the starter Maven project](example.zip) and extract it into a writable folder. The [Elements examples](/slides/java/examples/elements/) use the same setup.

## Install and run

The examples were tested with **Temurin JDK 21.0.10+7**, **Apache Maven 3.9.14**, and **Aspose.Slides for Java 26.11** on Windows x64 and Ubuntu 24.04 x64. On Linux, install fontconfig, FreeType and a font such as DejaVu Sans. Windows uses Arial for the starter. Run `java -version` and `mvn --version` to confirm that Maven sees the same JDK.

From the extracted project directory, run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=FirstPresentation"`. The bundled POM resolves `com.aspose:aspose-slides:26.11` from the official Aspose release repository. Its classifier is `jdk8`. The file `aspose-slides-26.11-jdk8.jar` has SHA-256 `8c24fd1d161fb314ae1c189c4ed154ce99c6f4c17a8cf2af7e4b91dbb249d7d5`. Check the repository URL and classifier if Maven cannot resolve the dependency.

For evaluation, leave `ASPOSE_LICENSE_PATH` unset. Evaluation adds watermarks and truncates text returned by the API, while the text written to the file remains complete. To run with a license, set `ASPOSE_LICENSE_PATH` to the full path of your own license file before starting Maven. The project includes no product license. [Java licensing](/slides/java/licensing/)

## Check the files

The program writes `output/starter.pptx`, `output/starter.pdf`, `output/starter.png`, and a JSON check record. The deck and PDF have one page each. The PNG is 720 × 405. If output is blank or fonts are substituted, check the installed fonts and try again from a writable folder. AI examples that call a provider require a separate provider account and credentials. This starter makes no AI requests.

## Complete program

```java
import com.aspose.slides.*;
import java.awt.Color;
import java.awt.Dimension;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Locale;
import javax.imageio.ImageIO;

public class FirstPresentation {
    private static final String TITLE = "Aspose.Slides Java starter";

    public static void main(String[] args) throws Exception {
        String licensePath = System.getenv("ASPOSE_LICENSE_PATH");
        boolean licensed = licensePath != null && !licensePath.isBlank();
        if (licensed) {
            License license = new License();
            license.setLicense(licensePath);
            require(license.isLicensed(), "The license did not apply");
        }
        Path out = Files.createDirectories(Path.of("output"));
        Path pptx = out.resolve("starter.pptx");
        Path pdf = out.resolve("starter.pdf");
        Path png = out.resolve("starter.png");
        Presentation deck = new Presentation();
        try {
            deck.getSlideSize().setSize(720, 405, SlideSizeScaleType.DoNotScale);
            IAutoShape textBox = deck.getSlides().get_Item(0).getShapes()
                    .addAutoShape(ShapeType.Rectangle, 60, 120, 540, 70);
            textBox.getFillFormat().setFillType(FillType.NoFill);
            textBox.getLineFormat().getFillFormat().setFillType(FillType.NoFill);
            IPortionFormat text = textBox.addTextFrame(TITLE).getParagraphs()
                    .get_Item(0).getPortions().get_Item(0).getPortionFormat();
            text.setFontHeight(24);
            text.setLatinFont(new FontData(System.getProperty("os.name").startsWith("Windows")
                    ? "Arial" : "DejaVu Sans"));
            text.getFillFormat().setFillType(FillType.Solid);
            text.getFillFormat().getSolidFillColor().setColor(Color.BLACK);
            deck.save(pptx.toString(), SaveFormat.Pptx);
        } finally {
            deck.dispose();
        }
        Presentation reopened = new Presentation(pptx.toString());
        try {
            require(reopened.getSlides().size() == 1, "Expected one slide");
            ISlide slide = reopened.getSlides().get_Item(0);
            String text = ((IAutoShape) slide.getShapes().get_Item(0)).getTextFrame().getText();
            require(licensed ? TITLE.equals(text) : text.toLowerCase(Locale.ROOT).contains("evaluation"),
                    "Unexpected text for license mode");
            reopened.save(pdf.toString(), SaveFormat.Pdf);
            IImage image = slide.getImage(new Dimension(720, 405));
            try {
                image.save(png.toString(), ImageFormat.Png);
            } finally {
                image.dispose();
            }
        } finally {
            reopened.dispose();
        }
        Presentation imported = new Presentation();
        try {
            ISlide[] pages = imported.getSlides().addFromPdf(pdf.toString());
            require(pages.length == 1 && pages[0].getShapes().size() > 0, "Expected one nonempty PDF page");
        } finally {
            imported.dispose();
        }
        var preview = ImageIO.read(png.toFile());
        require(preview != null && preview.getWidth() == 720 && preview.getHeight() == 405,
                "Unexpected PNG dimensions");
        Files.writeString(out.resolve("getting-started.json"),
                "{\"recipe\":\"getting-started\",\"verified\":true,\"slides\":1,\"pdfPages\":1,"
                        + "\"licensed\":" + licensed + "}\n");
    }

    private static void require(boolean condition, String message) {
        if (!condition) {
            throw new IllegalStateException(message);
        }
    }
}
```
