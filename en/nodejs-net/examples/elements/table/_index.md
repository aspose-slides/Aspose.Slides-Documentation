---
title: "Table"
type: docs
weight: 100
url: /nodejs-net/examples/elements/table/
description: "Create, access, remove and merge cells in PowerPoint tables using Node.js via .NET."
---

Create a table for East and West sales, join the two header cells under Sales and remove a temporary table.

[Download the complete project](example.zip), then follow the [setup guide](/slides/nodejs-net/examples/getting-started/). From the extracted folder, run `npm ci` and then `node table.js`. The program writes `output/table.pptx` and checks the saved presentation after reopening it.

```javascript
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { License, Presentation, SaveFormat, Table } = require('aspose.slides.via.net');

if (process.env.ASPOSE_LICENSE_PATH) {
  new License().setLicense(process.env.ASPOSE_LICENSE_PATH);
}

const output = path.join('output', 'table.pptx');
fs.mkdirSync(path.dirname(output), { recursive: true });

const presentation = new Presentation();
try {
  const shapes = presentation.slides.get(0).shapes;
  const table = shapes.addTable(40, 40, [160, 160], [45, 45]);
  const sales = shapes.get(0);
  assert.ok(sales instanceof Table);
  sales.getCell(0, 0).textFrame.text = 'Sales';
  sales.getCell(0, 1).textFrame.text = 'East';
  sales.getCell(1, 1).textFrame.text = 'West';

  // Merge the two header cells while keeping the second row split.
  table.mergeCells(sales.getCell(0, 0), sales.getCell(1, 0), false);

  const temporary = shapes.addTable(40, 200, [90], [35]);
  shapes.remove(temporary);
  presentation.save(output, SaveFormat.Pptx);
} finally {
  presentation.dispose();
}

const saved = new Presentation(output);
try {
  const shapes = saved.slides.get(0).shapes;
  const tables = Array.from({ length: shapes.count }, (_, index) => shapes.get(index))
    .filter(shape => shape instanceof Table);
  assert.equal(tables.length, 1);
  const table = tables[0];
  assert.equal(table.rows.count, 2);
  assert.equal(table.columns.count, 2);
  assert.equal(table.getCell(0, 0).textFrame.text, 'Sales');
  assert.equal(table.getCell(1, 1).textFrame.text, 'West');
} finally {
  saved.dispose();
}

console.log(`Saved ${output}`);
```
