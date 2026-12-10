---
title: Chart
type: docs
weight: 60
url: /php-java/examples/elements/chart/
keywords:
- chart
- add chart
- access chart
- remove chart
- update chart
- code examples
- PowerPoint
- OpenDocument
- presentation
- PHP
- Aspose.Slides
description: "Create and customize charts in PHP with Aspose.Slides: add data, format series, axes and labels, change types, and export—works with PPT, PPTX and ODP."
---

Examples for adding, accessing, removing, and updating different chart types with **Aspose.Slides for PHP via Java**. The snippets below demonstrate basic chart operations.

[Download the complete example project](example.zip) and follow its README to [set up the local bridge](/slides/php-java/examples/getting-started/). Run `python bridge.py run-all.php` from the extracted directory or pass an individual PHP filename. Linux users can use `python3`. The PHP files read the bundled fixtures and write their results beside the scripts. Examples that read a slide element print its observed value and save the same result as JSON.

## **Add a Chart**

This method adds a simple area chart to the first slide.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\ChartType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function addChart() {
    $presentation = new Presentation();
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Add a simple column chart to the slide.
        $chart = $slide->getShapes()->addChart(ChartType::Area, 50, 50, 400, 300);

        $presentation->save(__DIR__ . '/chart.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

addChart();
```

## **Access a Chart**

Retrieve the chart from the shape collection.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;

function accessChart() {
    $presentation = new Presentation(__DIR__ . '/fixtures/chart.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Access the first chart on the slide.
        $firstChart = null;
        $shapeCount = java_values($slide->getShapes()->size());
        for ($index = 0; $index < $shapeCount; $index++) {
            $shape = $slide->getShapes()->get_Item($index);
            if (java_instanceof($shape, java("com.aspose.slides.Chart"))) {
                $firstChart = $shape;
                break;
            }
        }
        $value = java_values($firstChart->getType());
        echo json_encode($value, JSON_THROW_ON_ERROR) . PHP_EOL;
        file_put_contents(__DIR__ . '/accessChart.json', json_encode(['value' => $value], JSON_THROW_ON_ERROR));
    } finally {
        $presentation->dispose();
    }
}

accessChart();
```

## **Remove a Chart**

The following code removes a chart from a slide.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function removeChart() {
    $presentation = new Presentation(__DIR__ . '/fixtures/chart.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Assuming the first shape on the slide is the chart.
        $chart = $slide->getShapes()->get_Item(0);

        // Remove the chart.
        $slide->getShapes()->remove($chart);

        $presentation->save(__DIR__ . '/chart_removed.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

removeChart();
```

## **Update Chart Data**

Make the chart title visible and change its first workbook value.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function updateChartData() {
    $presentation = new Presentation(__DIR__ . '/fixtures/chart.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Assuming the first shape on the slide is the chart.
        $chart = $slide->getShapes()->get_Item(0);

        // Change the chart title.
        $chart->setTitle(true);
        $chart->getChartTitle()->addTextFrameForOverriding("Sales Report");
        $chart->getChartData()->getSeries()->get_Item(0)->getDataPoints()->get_Item(0)
            ->getValue()->getAsCell()->setValue(125.0);

        $presentation->save(__DIR__ . '/chart_updated.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

updateChartData();
```
