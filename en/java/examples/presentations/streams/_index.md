---
title: "Work with Presentation Streams"
type: docs
weight: 20
url: /java/examples/presentations/streams/
description: "Load PPTX at a stream offset and save presentation bytes to memory in Java."
---

A transport message may contain a header before its PPTX payload. This example wraps only the payload in a `ByteArrayInputStream` that starts at byte 7. It reads the two ZIP signature bytes, then calls `reset()` to return to byte 7 before constructing `Presentation`. For a file stream, open it at the start of the file before handing it to the SDK.

## Run the example

[Download the complete Maven project](example.zip) and extract it into a writable directory. Follow the [Java setup guide](/slides/java/examples/getting-started/) for Temurin JDK 21.0.10+7, Maven 3.9.14 and Aspose.Slides for Java 26.11 (`jdk8`). The project includes original synthetic input. Run `mvn -f pom.xml compile exec:java "-Dexec.mainClass=PresentationStreams"` from the extracted directory.

## Java code

```java
import com.aspose.slides.*;
import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;

public class PresentationStreams {
    public static void main(String[] args) throws Exception {
        String license = System.getenv("ASPOSE_LICENSE_PATH");
        if (license != null && !license.isBlank()) {
            new License().setLicense(license);
        }
        byte[] bytes = Files.readAllBytes(Path.of("fixtures", "east.pptx"));
        int offset = 7;
        byte[] message = new byte[offset + bytes.length];
        System.arraycopy(bytes, 0, message, offset, bytes.length);

        byte[] saved;
        boolean inputClosed;
        boolean outputClosed;
        try (var input = new TrackedInput(message, offset, bytes.length);
             var output = new TrackedOutput()) {
            // Inspect the ZIP signature, then reset to the start of the PPTX payload.
            if (input.read() != 'P' || input.read() != 'K') {
                throw new IOException("The payload does not start with a ZIP signature");
            }
            input.reset();
            Presentation deck = new Presentation(input);
            try {
                deck.save(output, SaveFormat.Pptx);
            } finally {
                deck.dispose();
            }
            saved = output.toByteArray();
            inputClosed = input.closed;
            outputClosed = output.closed;
        }
        if (inputClosed || outputClosed) {
            throw new IllegalStateException("Aspose.Slides closed a caller-owned stream");
        }

        Path out = Files.createDirectories(Path.of("output"));
        try (var returnedInput = new ByteArrayInputStream(saved)) {
            Presentation reopened = new Presentation(returnedInput);
            try {
                int slides = reopened.getSlides().size();
                if (slides != 3) {
                    throw new IllegalStateException("Expected three slides after reopening the returned bytes");
                }
                Files.write(out.resolve("memory-copy.pptx"), saved);
                Files.writeString(out.resolve("stream-ownership.json"), """
                        {"offset":%d,"slides":%d,"inputClosedBySdk":%b,"outputClosedBySdk":%b}
                        """.formatted(offset, slides, inputClosed, outputClosed));
            } finally {
                reopened.dispose();
            }
        }
    }

    private static final class TrackedInput extends ByteArrayInputStream {
        private boolean closed;

        private TrackedInput(byte[] bytes, int offset, int length) {
            super(bytes, offset, length);
        }

        @Override
        public void close() throws IOException {
            closed = true;
            super.close();
        }
    }

    private static final class TrackedOutput extends ByteArrayOutputStream {
        private boolean closed;

        @Override
        public void close() throws IOException {
            closed = true;
            super.close();
        }
    }
}
```

## Expected output

`output/memory-copy.pptx` comes from the saved byte array, which the program reopens after disposing the original presentation and closing both caller-owned streams. The program records in `output/stream-ownership.json` whether the SDK called `close()` on either in-memory stream. Keep caller-owned streams open through disposal and close them with `try`-with-resources. Use a file or a bounded stream for payloads that are too large to keep in memory.
