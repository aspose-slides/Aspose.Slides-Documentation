---
title: Chart
type: docs
weight: 60
url: /nodejs-java/examples/elements/chart/
keywords:
- code example
- chart
- PowerPoint
- OpenDocument
- presentation
- Node.js
- JavaScript
- Aspose.Slides
description: "Master charts with Aspose.Slides for Node.js via Java: create, format, bind data, and export charts in PPT, PPTX, and ODP with JavaScript examples."
---

Examples for adding, accessing, removing, and updating different chart types with **Aspose.Slides for Node.js via Java**. The snippets below demonstrate basic chart operations.

[Download the complete project](example.zip) and extract it into a writable folder. Follow the [Node.js via Java setup guide](/slides/nodejs-java/examples/getting-started/), then run `npm ci` and `npm start`. Run `node filename.js` for any individual program. Results are written to `output/`.

## **Add a Chart**

This method adds a simple area chart to the first slide.

```js
const fs = require("node:fs");
const path = require("node:path");
const java = require("java");
java.options.push("-Djava.awt.headless=true");
const slides = require("aspose.slides.via.java");

if (process.env.ASPOSE_LICENSE_PATH) {
    try {
        new slides.License().setLicense(process.env.ASPOSE_LICENSE_PATH);
    } catch {
        throw new Error("Aspose.Slides rejected the configured license.");
    }
}

const output = path.join(__dirname, "output");
fs.mkdirSync(output, { recursive: true });

const presentation = new slides.Presentation();
try {
    let slide = presentation.getSlides().get_Item(0);

    // Add a simple area chart to the first slide.
    let chart = slide.getShapes().addChart(slides.ChartType.Area, 50, 50, 400, 300);

    presentation.save(path.join(output, "add-a-chart.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Access a Chart**

After creating a chart, you can retrieve it through the shape collection.

```js
const fs = require("node:fs");
const path = require("node:path");
const java = require("java");
java.options.push("-Djava.awt.headless=true");
const slides = require("aspose.slides.via.java");

if (process.env.ASPOSE_LICENSE_PATH) {
    try {
        new slides.License().setLicense(process.env.ASPOSE_LICENSE_PATH);
    } catch {
        throw new Error("Aspose.Slides rejected the configured license.");
    }
}

const output = path.join(__dirname, "output");
fs.mkdirSync(output, { recursive: true });

let observed;
const presentation = new slides.Presentation();
try {
    // Create the sample input for this operation.
    {
        let slide = presentation.getSlides().get_Item(0);

        // Add a simple area chart to the first slide.
        let chart = slide.getShapes().addChart(slides.ChartType.Area, 50, 50, 400, 300);
    }

    let slide = presentation.getSlides().get_Item(0);

    // Access the first chart on the slide.
    let firstChart = null;
    for (let i = 0; i < slide.getShapes().size(); i++) {
        let shape = slide.getShapes().get_Item(i);
        if (java.instanceOf(shape, "com.aspose.slides.IChart")) {
            firstChart = shape;
            break;
        }
    }
    observed = [firstChart.getType() === slides.ChartType.Area, firstChart.getChartData().getSeries().size() > 0];

    presentation.save(path.join(output, "access-a-chart.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

console.log(observed);
fs.writeFileSync(path.join(output, "access-a-chart.json"), JSON.stringify({ observed }) + "\n");

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Remove a Chart**

The following code removes the chart from the slide.

```js
const fs = require("node:fs");
const path = require("node:path");
const java = require("java");
java.options.push("-Djava.awt.headless=true");
const slides = require("aspose.slides.via.java");

if (process.env.ASPOSE_LICENSE_PATH) {
    try {
        new slides.License().setLicense(process.env.ASPOSE_LICENSE_PATH);
    } catch {
        throw new Error("Aspose.Slides rejected the configured license.");
    }
}

const output = path.join(__dirname, "output");
fs.mkdirSync(output, { recursive: true });

const presentation = new slides.Presentation();
try {
    // Create the sample input for this operation.
    {
        let slide = presentation.getSlides().get_Item(0);

        // Add a simple area chart to the first slide.
        let chart = slide.getShapes().addChart(slides.ChartType.Area, 50, 50, 400, 300);
    }

    let slide = presentation.getSlides().get_Item(0);

    // Remove the chart.
    slide.getShapes().removeAt(0);

    presentation.save(path.join(output, "remove-a-chart.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```

## **Update Chart Data**

Set a visible chart title and change the first data point to 125.

```js
const fs = require("node:fs");
const path = require("node:path");
const java = require("java");
java.options.push("-Djava.awt.headless=true");
const slides = require("aspose.slides.via.java");

if (process.env.ASPOSE_LICENSE_PATH) {
    try {
        new slides.License().setLicense(process.env.ASPOSE_LICENSE_PATH);
    } catch {
        throw new Error("Aspose.Slides rejected the configured license.");
    }
}

const output = path.join(__dirname, "output");
fs.mkdirSync(output, { recursive: true });

const presentation = new slides.Presentation();
try {
    // Create the sample input for this operation.
    {
        let slide = presentation.getSlides().get_Item(0);

        // Add a simple area chart to the first slide.
        let chart = slide.getShapes().addChart(slides.ChartType.Area, 50, 50, 400, 300);
    }

    let slide = presentation.getSlides().get_Item(0);
    let chart = slide.getShapes().get_Item(0);

    // Change the chart title. The title must be turned on, otherwise
    // its text is dropped when the presentation is saved.
    chart.setTitle(true);
    chart.getChartTitle().addTextFrameForOverriding("Sales Report");
    const point = chart.getChartData().getSeries().get_Item(0).getDataPoints().get_Item(0);
    point.getValue().getAsCell().setValue(java.newDouble(125));

    presentation.save(path.join(output, "update-chart-data.pptx"), slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

// The native Java bridge keeps the event loop alive after synchronous work.
if (require.main === module) process.exit(0);
```
