---
title: Set Up JasperReports Examples
type: docs
weight: 10
url: /jasperreports/examples/getting-started/
description: "Install the JasperReports exporter and run a standalone Maven project on Windows or Linux."
---

Run the examples with **Aspose.Slides for JasperReports 26.6**, **JasperReports Library 6.16.0**, **Eclipse Temurin JDK 21.0.10+7**, and **Apache Maven 3.9.14**. The example was checked on Windows x64 and Ubuntu 24.04 x64. On Linux, install fontconfig and DejaVu Sans.

[Download the complete Maven project](example.zip).

## Install the exporter

1. Set `JAVA_HOME` to your JDK and add Maven to your PATH. Use `java -version` and `mvn --version` to check the versions.
2. Download `aspose-slides-26.6-jasperreports.zip` from the [Aspose.Slides for JasperReports 26.6 release](https://releases.aspose.com/slides/jasperreport/new-releases/aspose.slides-for-jasperreports-26.6/). Its SHA-256 is `bfbe0e6dfd5c367d17b9a687b74df40f6c961d32da748493dafbed20caf648e7`.
3. Copy `lib/JasperReports 6.5.0 - 6.16.0 (JDK 1.6)/aspose.slides.jasperreports.library-26.6.jar` into the unzipped project. The JAR's SHA-256 is `ea07c1ccb5c3ff3971db21203601b2f696df40454cd9cd383f052ca1463be609`.
4. From the project directory, install the JAR into your local Maven repository. Keep the quotes around each Maven property when you use PowerShell.

`mvn org.apache.maven.plugins:maven-install-plugin:3.1.4:install-file "-Dfile=aspose.slides.jasperreports.library-26.6.jar" "-DgroupId=com.aspose" "-DartifactId=aspose-slides-jasperreports" "-Dversion=26.6" "-Dpackaging=jar"`

The POM pins the exporter, JasperReports and the JasperReports DejaVu font extension. It excludes the patched iText dependency declared by JasperReports 6.16.0 because these examples use the Aspose exporters.

```xml
<project xmlns="http://maven.apache.org/POM/4.0.0">
    <modelVersion>4.0.0</modelVersion>
    <groupId>com.example</groupId>
    <artifactId>jasperreports-getting-started</artifactId>
    <version>1.0</version>

    <properties>
        <maven.compiler.release>11</maven.compiler.release>
        <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
    </properties>

    <dependencies>
        <dependency>
            <groupId>net.sf.jasperreports</groupId>
            <artifactId>jasperreports-fonts</artifactId>
            <version>6.16.0</version>
        </dependency>
        <dependency>
            <groupId>net.sf.jasperreports</groupId>
            <artifactId>jasperreports</artifactId>
            <version>6.16.0</version>
            <exclusions>
                <exclusion>
                    <groupId>com.lowagie</groupId>
                    <artifactId>itext</artifactId>
                </exclusion>
            </exclusions>
        </dependency>
        <dependency>
            <groupId>com.aspose</groupId>
            <artifactId>aspose-slides-jasperreports</artifactId>
            <version>26.6</version>
        </dependency>
    </dependencies>

    <build>
        <plugins>
            <plugin>
                <groupId>org.codehaus.mojo</groupId>
                <artifactId>exec-maven-plugin</artifactId>
                <version>3.8.0</version>
            </plugin>
            <plugin>
                <groupId>org.apache.maven.plugins</groupId>
                <artifactId>maven-compiler-plugin</artifactId>
                <version>3.15.0</version>
            </plugin>
        </plugins>
    </build>
</project>
```

## Export a report

Leave `ASPOSE_LICENSE_PATH` unset for evaluation. For licensed output, set it to the full path to an Aspose.Slides for JasperReports license before running Maven. The Java program loads the license through an input stream and checks that the exporter accepted it.

```java
import com.aspose.slides.jasperreports.ASPptxExporter;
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

public class HelloExport {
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
        ASPptxExporter exporter = new ASPptxExporter();
        exporter.setParameter(JRExporterParameter.JASPER_PRINT, print);
        exporter.setParameter(JRExporterParameter.OUTPUT_FILE_NAME, output.resolve("hello.pptx").toString());
        exporter.exportReport();
    }
}
```

From the extracted project directory, run `mvn compile exec:java "-Dexec.mainClass=HelloExport"`. Open `output/hello.pptx`. It contains one slide with “Hello from JasperReports!” The evaluation version also shows a watermark.

See the [JasperReports examples](/slides/jasperreports/examples/) for complete projects and expected results.
