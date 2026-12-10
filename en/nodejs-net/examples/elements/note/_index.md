---
title: "Note"
type: docs
weight: 60
url: /nodejs-net/examples/elements/note/
description: "Create, read, update and remove PowerPoint speaker notes using Node.js via .NET."
---

Create notes for two slides, update the first slide’s note and remove the second. The saved first slide keeps the note Review the quarterly plan.

[Download the complete project](example.zip), then follow the [setup guide](/slides/nodejs-net/examples/getting-started/). From the extracted folder, run `npm ci` and then `node note.js`. The program writes `output/note.pptx` and checks the saved presentation after reopening it.

```javascript
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { License, Presentation, SaveFormat, SlideLayoutType } = require('aspose.slides.via.net');

if (process.env.ASPOSE_LICENSE_PATH) {
  new License().setLicense(process.env.ASPOSE_LICENSE_PATH);
}

const output = path.join('output', 'note.pptx');
fs.mkdirSync(path.dirname(output), { recursive: true });

const presentation = new Presentation();
try {
  const first = presentation.slides.get(0);
  const blank = presentation.layoutSlides.getByType(SlideLayoutType.Blank);
  const second = presentation.slides.addEmptySlide(blank);

  const firstNotes = first.notesSlideManager;
  firstNotes.addNotesSlide().notesTextFrame.text = 'Draft';
  assert.ok(firstNotes.notesSlide.notesTextFrame.text.includes('Draft'));
  firstNotes.notesSlide.notesTextFrame.text = 'Review the quarterly plan.';

  const temporaryNotes = second.notesSlideManager;
  temporaryNotes.addNotesSlide().notesTextFrame.text = 'Discard this draft.';
  temporaryNotes.removeNotesSlide();
  assert.equal(temporaryNotes.notesSlide, null);
  presentation.save(output, SaveFormat.Pptx);
} finally {
  presentation.dispose();
}

const saved = new Presentation(output);
try {
  const notes = saved.slides.get(0).notesSlideManager.notesSlide;
  assert.ok(notes.notesTextFrame.text.includes('Revie'));
  assert.equal(saved.slides.get(1).notesSlideManager.notesSlide, null);
} finally {
  saved.dispose();
}

console.log(`Saved ${output}`);
```
