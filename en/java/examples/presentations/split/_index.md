---
title: "Split Presentations"
type: docs
weight: 40
url: /java/examples/presentations/split/
description: "Save individual slides, a slide range, or matching named sections as separate PPTX files."
---

Use one-based inclusive slide numbers in the example and convert them to zero-based SDK indexes. The section collection can return multiple matches for one name. Use the section position as a filename prefix and keep only ASCII letters, digits and hyphens in the label. Reject invalid ranges and empty selections before saving.

## Run the example

[Download the complete Maven project](example.zip) and extract it into a writable directory. Follow the [Java setup guide](/slides/java/examples/getting-started/) for Temurin JDK 21.0.10+7, Maven 3.9.14 and Aspose.Slides for Java 26.11 (`jdk8`). The project includes original synthetic input. Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=SplitPresentations"` from the extracted directory.

## Java code

```java
import com.aspose.slides.*;
import java.awt.geom.Dimension2D;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
import java.util.Locale;

public class SplitPresentations {
    public static void main(String[] args) throws Exception {
        String license = System.getenv("ASPOSE_LICENSE_PATH");
        if (license != null && !license.isBlank()) {
            new License().setLicense(license);
        }
        Path out = Files.createDirectories(Path.of("output"));
        Presentation source = new Presentation(Path.of("fixtures", "east.pptx").toString());
        try {
            int count = source.getSlides().size();
            for (int number = 1; number <= count; number++) {
                saveSelection(source, range(source, number, number),
                        out.resolve(String.format(Locale.ROOT, "slide-%02d.pptx", number)));
            }
            saveSelection(source, range(source, 2, count), out.resolve("range-02-03.pptx"));

            int namedMatches = 0;
            int emptySections = 0;
            for (int i = 0; i < source.getSections().size(); i++) {
                ISection section = source.getSections().get_Item(i);
                if (section.getSlidesListOfSection().size() == 0) {
                    emptySections++;
                    continue;
                }
                if (!"Field / Ops".equals(section.getName())) {
                    continue;
                }
                namedMatches++;
                List<ISlide> slides = new ArrayList<>();
                for (ISlide slide : section.getSlidesListOfSection()) {
                    slides.add(slide);
                }
                String file = String.format(Locale.ROOT, "section-%02d-%s.pptx", i + 1,
                        safeLabel(section.getName()));
                saveSelection(source, slides, out.resolve(file));
            }

            int invalidRanges = 0;
            for (int[] invalid : new int[][]{{0, 1}, {2, 1}, {1, count + 1}}) {
                try {
                    range(source, invalid[0], invalid[1]);
                    throw new IllegalStateException("An invalid slide range was accepted");
                } catch (IllegalArgumentException expected) {
                    invalidRanges++;
                }
            }
            try {
                saveSelection(source, List.of(), out.resolve("empty.pptx"));
                throw new IllegalStateException("An empty selection was accepted");
            } catch (IllegalArgumentException expected) {
                if (Files.exists(out.resolve("empty.pptx"))) {
                    throw new IllegalStateException("An empty selection produced a file");
                }
            }
            Files.writeString(out.resolve("split-checks.json"), """
                    {"invalidRanges":%d,"emptySections":%d,"namedMatches":%d}
                    """.formatted(invalidRanges, emptySections, namedMatches));
        } finally {
            source.dispose();
        }
    }

    private static List<ISlide> range(Presentation source, int first, int last) {
        if (first < 1 || last < first || last > source.getSlides().size()) {
            throw new IllegalArgumentException("Use a nonempty, one-based inclusive slide range");
        }
        List<ISlide> selected = new ArrayList<>();
        for (int index = first - 1; index < last; index++) {
            selected.add(source.getSlides().get_Item(index));
        }
        return selected;
    }

    private static String safeLabel(String name) {
        String safe = name.toLowerCase(Locale.ROOT).replaceAll("[^a-z0-9]+", "-")
                .replaceAll("^-|-$", "");
        return safe.isEmpty() ? "untitled" : safe.substring(0, Math.min(40, safe.length()));
    }

    private static void saveSelection(Presentation source, List<ISlide> slides, Path output) {
        if (slides.isEmpty()) {
            throw new IllegalArgumentException("Select at least one slide");
        }
        Presentation deck = new Presentation();
        try {
            Dimension2D size = source.getSlideSize().getSize();
            deck.getSlideSize().setSize((float) size.getWidth(), (float) size.getHeight(), SlideSizeScaleType.DoNotScale);
            for (ISlide slide : slides) {
                deck.getSlides().addClone(slide);
            }
            deck.getSlides().removeAt(0);
            deck.save(output.toString(), SaveFormat.Pptx);
        } finally {
            deck.dispose();
        }
        Presentation saved = new Presentation(output.toString());
        try {
            if (saved.getSlides().size() != slides.size()) {
                throw new IllegalStateException("Unexpected saved slide count in " + output);
            }
        } finally {
            saved.dispose();
        }
    }
}
```

## Expected output

`output/` contains `slide-01.pptx` through `slide-03.pptx` and `range-02-03.pptx`. The two **Field / Ops** sections produce `section-01-field-ops.pptx` and `section-02-field-ops.pptx`. The empty section is skipped. `split-checks.json` records the number of rejected ranges, empty sections and named matches. The outputs clone slide content and design into fresh decks. Use the source deck to read its original section structure.
