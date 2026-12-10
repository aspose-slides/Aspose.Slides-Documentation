---
title: Getting Started with PHP Examples
type: docs
weight: 10
url: /php-java/examples/getting-started/
description: "Set up a local PHP and Java bridge and run a complete Aspose.Slides project on Windows or Linux."
---

[Download the starter project](example.zip) and extract it into a clean directory.

## Requirements

Use PHP **8.3.37** (64-bit CLI with XML), Eclipse Temurin **21.0.13.1+2** (64-bit JDK), and Python **3.11 or newer**. The launcher acquires Apache Tomcat **9.0.125**, PHP/Java Bridge **7.2.1**, and Aspose.Slides for PHP via Java **26.9** from the vendor URLs in `dependencies.json` and checks their SHA-256 digests.

- **Windows x64:** Extract the [PHP 8.3.37 NTS ZIP](https://windows.php.net/downloads/releases/archives/php-8.3.37-nts-Win32-vs16-x64.zip) and the [Temurin JDK ZIP](https://github.com/adoptium/temurin21-binaries/releases/download/jdk-21.0.13.1%2B2/OpenJDK21U-jdk_x64_windows_hotspot_21.0.13.1_2.zip). PHP requires the Microsoft Visual C++ x64 runtime. Use the system's installed fonts.
- **Linux x64:** Use PHP **8.3.37** with XML, as supplied by the [official PHP CLI image](https://hub.docker.com/_/php) at `php:8.3.37-cli-bookworm@sha256:ab657f49471efd8ec265ce14ee20a855e19aee3f3ed3c55910528dab9fa3ffd8`. Extract the [Temurin JDK tarball](https://github.com/adoptium/temurin21-binaries/releases/download/jdk-21.0.13.1%2B2/OpenJDK21U-jdk_x64_linux_hotspot_21.0.13.1_2.tar.gz). The tested Debian 12 environment includes `fontconfig`, `fonts-dejavu-core`, and `libharfbuzz0b`.

Put `php` and `java` on `PATH` or pass their absolute paths using `--php` and `--java`. The Windows PHP archive SHA-256 is `38808a798485e1c0938dfcce7e942131415fc6c7834f83a5a85a4c4edb5539d6`. The Temurin ZIP SHA-256 is `bbebea1469996b276683c9299c227b294f85c847039c82633218186a4ad4fbf2`, and the Linux archive SHA-256 is `bb8a93f9ae6e7a693b2b721e85dbeff26ae1a77447985a8d7afcdd9c7cf6222e`.

Leave `ASPOSE_LICENSE_PATH` unset to run the evaluation version. Evaluation output can contain watermarks, and reading an existing presentation can truncate text. To run licensed, set `ASPOSE_LICENSE_PATH` to the absolute path of an authorized license for Aspose.Slides for PHP via Java. The project never embeds the license in its download or output. These examples don't require a provider account or key.

The launcher starts its own Tomcat JVM on an available `127.0.0.1` HTTP port and disables the bridge's separate redirect listener. It uses the product's local PHP 8 bridge client and stops the JVM when PHP exits. It does not enable `allow_url_include`. After the first run, the cached archives can be used with `--offline`, optionally using `--cache DIRECTORY`. `bridge.log` records Tomcat startup errors. The CLI keeps PHP errors enabled and filters deprecation notices from the vendor PHP 8 bridge client. See the [installation guide](/slides/php-java/installation/) for the product's general setup instructions.

## Create and export a presentation

Run `python bridge.py starter.php` on Windows or `python3 bridge.py starter.php` on Linux. The script creates `hello.pptx`, reopens it, and writes `hello.pdf` and `hello.png`. The PNG is 360 × 270 pixels. The saved slide contains “Hello from PHP via Java.”

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\ImageFormat;
use aspose\slides\License;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);
    $box = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 40, 40, 300, 100);
    $box->addTextFrame('Hello from PHP via Java');
    $presentation->save(__DIR__ . '/hello.pptx', SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}

$reopened = new Presentation(__DIR__ . '/hello.pptx');
try {
    $slide = $reopened->getSlides()->get_Item(0);
    $actual = java_values($slide->getShapes()->get_Item(0)->getTextFrame()->getText());
    $licensed = java_values((new License())->isLicensed());
    $expected = $licensed ? 'Hello from PHP via Java'
        : 'Hello... text has been truncated due to evaluation version limitation.';
    if ($actual !== $expected || java_values($reopened->getSlides()->size()) !== 1) {
        throw new RuntimeException('The reopened presentation does not contain the expected slide.');
    }
    $reopened->save(__DIR__ . '/hello.pdf', SaveFormat::Pdf);
    $image = $slide->getImage(0.5, 0.5);
    try {
        $image->save(__DIR__ . '/hello.png', ImageFormat::Png);
    } finally {
        $image->dispose();
    }
} finally {
    $reopened->dispose();
}
```

Continue with the [Elements examples](/slides/php-java/examples/elements/).
