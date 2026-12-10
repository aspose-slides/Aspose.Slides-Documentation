---
title: Table
type: docs
weight: 120
url: /php-java/examples/elements/table/
keywords:
- table
- add table
- access table
- remove table
- merge cells
- code examples
- PowerPoint
- OpenDocument
- presentation
- PHP
- Aspose.Slides
description: "Create and format tables in PHP with Aspose.Slides: insert data, merge cells, style borders, align content, and import/export for PPT, PPTX and ODP."
---

Examples for adding tables, accessing them, removing them, and merging cells using **Aspose.Slides for PHP via Java**.

[Download the complete example project](example.zip) and follow its README to [set up the local bridge](/slides/php-java/examples/getting-started/). Run `python bridge.py run-all.php` from the extracted directory or pass an individual PHP filename. Linux users can use `python3`. The PHP files read the bundled fixtures and write their results beside the scripts. Examples that read a slide element print its observed value and save the same result as JSON.

## **Add a Table**

Create a simple table with two rows and two columns.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function addTable() {
    $presentation = new Presentation();
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        $widths = [80, 80];
        $heights = [30, 30];
        $table = $slide->getShapes()->addTable(50, 50, $widths, $heights);

        $presentation->save(__DIR__ . '/table.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

addTable();
```

## **Access a Table**

Retrieve the first table shape on the slide.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;

function accessTable() {
    $presentation = new Presentation(__DIR__ . '/fixtures/table.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Access the first table on the slide.
        $firstTable = null;
        $shapeCount = java_values($slide->getShapes()->size());
        for ($index = 0; $index < $shapeCount; $index++) {
            $shape = $slide->getShapes()->get_Item($index);
            if (java_instanceof($shape, java("com.aspose.slides.Table"))) {
                $firstTable = $shape;
                break;
            }
        }
        $value = java_values($firstTable->getRows()->size());
        echo json_encode($value, JSON_THROW_ON_ERROR) . PHP_EOL;
        file_put_contents(__DIR__ . '/accessTable.json', json_encode(['value' => $value], JSON_THROW_ON_ERROR));
    } finally {
        $presentation->dispose();
    }
}

accessTable();
```

## **Remove a Table**

Delete a table from a slide.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function removeTable() {
    $presentation = new Presentation(__DIR__ . '/fixtures/table.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Assuming the table is the first shape on the slide.
        $table = $slide->getShapes()->get_Item(0);

        $slide->getShapes()->remove($table);

        $presentation->save(__DIR__ . '/table_removed.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

removeTable();
```

## **Merge Table Cells**

Merge adjacent cells of a table into a single cell.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function mergeTableCells() {
    $presentation = new Presentation(__DIR__ . '/fixtures/table.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Assuming the table is the first shape on the slide.
        $table = $slide->getShapes()->get_Item(0);

        $table->mergeCells($table->get_Item(0, 0), $table->get_Item(1, 0), true);

        $presentation->save(__DIR__ . '/cells_merged.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

mergeTableCells();
```
