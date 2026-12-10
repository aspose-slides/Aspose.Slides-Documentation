---
title: "Comment"
type: docs
weight: 140
url: /nodejs-net/examples/elements/comment/
description: "Create, access, reply to and remove modern PowerPoint comments in Node.js via .NET."
---

Add a modern comment to a shape, retrieve it and attach two replies. Remove a temporary comment so the saved presentation contains one thread.

[Download the complete project](example.zip), then follow the [setup guide](/slides/nodejs-net/examples/getting-started/). From the extracted folder, run `npm ci` and then `node comment.js`. The program writes `output/comment.pptx` and checks the saved presentation after reopening it.

```javascript
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { License, Presentation, SaveFormat, ShapeType } = require('aspose.slides.via.net');

if (process.env.ASPOSE_LICENSE_PATH) {
  new License().setLicense(process.env.ASPOSE_LICENSE_PATH);
}

const output = path.join('output', 'comment.pptx');
fs.mkdirSync(path.dirname(output), { recursive: true });

const presentation = new Presentation();
try {
  const slide = presentation.slides.get(0);
  const anchor = slide.shapes.addAutoShape(ShapeType.Rectangle, 20, 60, 220, 80);
  anchor.addTextFrame('Project update');
  const comments = presentation.commentAuthors.addAuthor('Reviewer', 'RV').comments;
  const position = { x: 20, y: 60 };
  const date = new Date('2024-04-01T12:00:00Z');

  const parent = comments.addModernComment('Review the title', slide, anchor, position, date);
  assert.equal(comments.get(0).text, 'Review the title');
  const reply = comments.addModernComment('Updated', slide, anchor, position, date);
  const followUp = comments.addModernComment('Looks good', slide, anchor, position, date);
  reply.parentComment = parent.asComment;
  followUp.parentComment = parent.asComment;

  const temporary = comments.addModernComment('Temporary', slide, anchor, position, date);
  temporary.remove();
  presentation.save(output, SaveFormat.Pptx);
} finally {
  presentation.dispose();
}

const saved = new Presentation(output);
try {
  const comments = saved.commentAuthors.get(0).comments;
  assert.equal(comments.count, 3);
  assert.deepEqual([comments.get(0).text, comments.get(1).text, comments.get(2).text],
    ['Review the title', 'Updated', 'Looks good']);
  assert.equal(comments.get(1).parentComment.text, 'Review the title');
  assert.equal(comments.get(2).parentComment.text, 'Review the title');
} finally {
  saved.dispose();
}

console.log(`Saved ${output}`);
```
