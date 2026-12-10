---
title: "Read and Update Presentation Properties"
type: docs
weight: 50
url: /java/examples/presentations/properties/
description: "Inspect file information and update built-in and typed custom PPTX properties using Java."
---

Use `getPresentationInfo` to read the input format, encryption state and title. Open the deck to change the title and add custom values of type string, integer, Boolean and `Date`. This example uses UTC while writing and reading the custom date. In 26.11, the default JVM timezone can affect the date written in the PPTX. Run this example in its own JVM because its temporary timezone change is process-wide.

## Run the example

[Download the complete Maven project](example.zip) and extract it into a writable directory. Follow the [Java setup guide](/slides/java/examples/getting-started/) for Temurin JDK 21.0.10+7, Maven 3.9.14 and Aspose.Slides for Java 26.11 (`jdk8`). The project includes original synthetic input. Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=PresentationProperties"` from the extracted directory.

## Java code

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;
import java.time.Instant;
import java.util.Date;
import java.util.TimeZone;

public class PresentationProperties {
    public static void main(String[] args) throws Exception {
        String license = System.getenv("ASPOSE_LICENSE_PATH");
        if (license != null && !license.isBlank()) {
            new License().setLicense(license);
        }
        // Keep the sample's persisted date in UTC on hosts with different default zones.
        TimeZone previous = TimeZone.getDefault();
        try {
            TimeZone.setDefault(TimeZone.getTimeZone("UTC"));
            updateProperties();
        } finally {
            TimeZone.setDefault(previous);
        }
    }

    private static void updateProperties() throws Exception {
        Path input = Path.of("fixtures", "east.pptx");
        Path out = Files.createDirectories(Path.of("output")).resolve("updated-properties.pptx");
        IPresentationInfo info = PresentationFactory.getInstance().getPresentationInfo(input.toString());
        if (info.getLoadFormat() != LoadFormat.Pptx || info.isEncrypted()) {
            throw new IllegalArgumentException("Expected an unencrypted PPTX");
        }
        System.out.println("Input format: PPTX; encrypted: false; title: " + info.readDocumentProperties().getTitle());

        Date reviewDate = Date.from(Instant.parse("2023-11-14T22:13:20Z"));
        Presentation source = new Presentation(input.toString());
        try {
            IDocumentProperties properties = source.getDocumentProperties();
            properties.setTitle("Revised East briefing");
            properties.setCustomPropertyValue("Department", "Operations");
            properties.setCustomPropertyValue("Revision", 7);
            properties.setCustomPropertyValue("Approved", true);
            properties.setCustomPropertyValue("ReviewDate", reviewDate);
            source.save(out.toString(), SaveFormat.Pptx);
        } finally {
            source.dispose();
        }

        Presentation saved = new Presentation(out.toString());
        try {
            IDocumentProperties properties = saved.getDocumentProperties();
            String[] department = new String[1];
            int[] revision = new int[1];
            boolean[] approved = new boolean[1];
            Date[] date = new Date[1];
            String[] retained = new String[1];
            properties.getCustomPropertyValue("Department", department);
            properties.getCustomPropertyValue("Revision", revision);
            properties.getCustomPropertyValue("Approved", approved);
            properties.getCustomPropertyValue("ReviewDate", date);
            properties.getCustomPropertyValue("Retained", retained);
            if (!"Revised East briefing".equals(properties.getTitle()) || !"Operations".equals(department[0])
                    || revision[0] != 7 || !approved[0] || !reviewDate.equals(date[0])
                    || !"original-only".equals(retained[0])) {
                throw new IllegalStateException("Unexpected saved properties");
            }
        } finally {
            saved.dispose();
        }
    }
}
```

## Expected output

`output/updated-properties.pptx` retains the slides, author, subject and unrelated custom property. The new title is **Revised East briefing**. The custom properties are **Operations**, **7**, **true** and **2023-11-14T22:13:20Z**. The program reopens the file and reads the typed values into the appropriate arrays.
