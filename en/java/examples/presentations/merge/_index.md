---
title: "Merge Presentations"
type: docs
weight: 30
url: /java/examples/presentations/merge/
description: "Merge two PPTX decks or clone selected slides into a destination layout using Java."
---

Clone the slides in source order using `addClone(slide)` to retain their source layouts and master design. Use `addClone(slide, layout)` to apply a layout that belongs to the destination deck. Remove the default slide after appending the clones. Both inputs already use the same size. For decks with different dimensions, choose the destination size and check the placement of the cloned shapes.

## Run the example

[Download the complete Maven project](example.zip) and extract it into a writable directory. Follow the [Java setup guide](/slides/java/examples/getting-started/) for Temurin JDK 21.0.10+7, Maven 3.9.14 and Aspose.Slides for Java 26.11 (`jdk8`). The project includes original synthetic input. Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=MergePresentations"` from the extracted directory.

## Java code

```java
import com.aspose.slides.*;
import java.awt.Color;
import java.awt.Dimension;
import java.nio.file.Files;
import java.nio.file.Path;

public class MergePresentations {
    public static void main(String[] args) throws Exception {
        String license = System.getenv("ASPOSE_LICENSE_PATH");
        if (license != null && !license.isBlank()) {
            new License().setLicense(license);
        }
        Path out = Files.createDirectories(Path.of("output"));
        Presentation east = new Presentation(Path.of("fixtures", "east.pptx").toString());
        try {
            Presentation west = new Presentation(Path.of("fixtures", "west.pptx").toString());
            try {
                mergeWholeDecks(east, west, out.resolve("merged.pptx"));
                mergeSelectedSlides(east, west, out.resolve("selected.pptx"));
            } finally {
                west.dispose();
            }
        } finally {
            east.dispose();
        }
        render(out, "merged.pptx", 6, 0, "merged-east.png");
        render(out, "merged.pptx", 6, 3, "merged-west.png");
        render(out, "selected.pptx", 2, 0, "selected-west.png");
    }

    private static void mergeWholeDecks(Presentation first, Presentation second, Path output) {
        Presentation combined = new Presentation();
        try {
            combined.getSlideSize().setSize(720, 405, SlideSizeScaleType.DoNotScale);
            for (Presentation source : new Presentation[]{first, second}) {
                for (ISlide slide : source.getSlides()) {
                    combined.getSlides().addClone(slide);
                }
            }
            combined.getSlides().removeAt(0);
            combined.save(output.toString(), SaveFormat.Pptx);
        } finally {
            combined.dispose();
        }
    }

    private static void mergeSelectedSlides(Presentation east, Presentation west, Path output) {
        Presentation combined = new Presentation();
        try {
            combined.getSlideSize().setSize(720, 405, SlideSizeScaleType.DoNotScale);
            IMasterSlide master = combined.getMasters().get_Item(0);
            master.getBackground().setType(BackgroundType.OwnBackground);
            master.getBackground().getFillFormat().setFillType(FillType.Solid);
            master.getBackground().getFillFormat().getSolidFillColor().setColor(new Color(230, 241, 222));
            ILayoutSlide layout = master.getLayoutSlides().getByType(SlideLayoutType.Blank);
            combined.getSlides().addClone(west.getSlides().get_Item(2), layout);
            combined.getSlides().addClone(east.getSlides().get_Item(0), layout);
            combined.getSlides().removeAt(0);
            combined.save(output.toString(), SaveFormat.Pptx);
        } finally {
            combined.dispose();
        }
    }

    private static void render(Path out, String file, int count, int index, String png) {
        Presentation saved = new Presentation(out.resolve(file).toString());
        try {
            if (saved.getSlides().size() != count) {
                throw new IllegalStateException("Unexpected saved slide count in " + file);
            }
            IImage image = saved.getSlides().get_Item(index).getImage(new Dimension(720, 405));
            try {
                image.save(out.resolve(png).toString(), ImageFormat.Png);
            } finally {
                image.dispose();
            }
        } finally {
            saved.dispose();
        }
    }
}
```

## Expected output

`output/merged.pptx` contains **East 1–3** followed by **West 1–3**. The preview files `merged-east.png` and `merged-west.png` show the blue East and peach West masters. `output/selected.pptx` contains **West 3** then **East 1** with a shared green master, visible in `selected-west.png`. A destination layout sets the inherited design. Shapes with explicit formatting can retain their own colors and styles.
