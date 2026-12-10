---
title: Note
type: docs
weight: 240
url: /php-java/examples/elements/note/
keywords:
- note
- add notes slide
- access notes slide
- remove notes slide
- update notes text
- code examples
- PowerPoint
- OpenDocument
- presentation
- PHP
- Aspose.Slides
description: "Add, read, edit, and export speaker notes in PHP with Aspose.Slides: format text, manage notes per slide, and control visibility in PowerPoint and OpenDocument."
---

Shows how to add, read, remove, and update notes slides using **Aspose.Slides for PHP via Java**.

[Download the complete example project](example.zip) and follow its README to [set up the local bridge](/slides/php-java/examples/getting-started/). Run `python bridge.py run-all.php` from the extracted directory or pass an individual PHP filename. Linux users can use `python3`. The PHP files read the bundled fixtures and write their results beside the scripts. Examples that read a slide element print its observed value and save the same result as JSON.

## **Add a Notes Slide**

Create a notes slide and assign text to it.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function addNote() {
    $presentation = new Presentation();
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        $notesSlide = $slide->getNotesSlideManager()->addNotesSlide();
        $notesSlide->getNotesTextFrame()->setText("My note");

        $presentation->save(__DIR__ . '/note.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

addNote();
```

## **Access a Notes Slide**

Read text from an existing notes slide.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;

function accessNote() {
    $presentation = new Presentation(__DIR__ . '/fixtures/note.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        $notesSlide = $slide->getNotesSlideManager()->getNotesSlide();
        $notes = $notesSlide->getNotesTextFrame()->getText();
        $value = java_values($notes);
        echo json_encode($value, JSON_THROW_ON_ERROR) . PHP_EOL;
        file_put_contents(__DIR__ . '/accessNote.json', json_encode(['value' => $value], JSON_THROW_ON_ERROR));
    } finally {
        $presentation->dispose();
    }
}

accessNote();
```

## **Remove a Notes Slide**

Remove the notes slide associated with a slide.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function removeNote() {
    $presentation = new Presentation(__DIR__ . '/fixtures/note.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        $slide->getNotesSlideManager()->removeNotesSlide();

        $presentation->save(__DIR__ . '/note_removed.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

removeNote();
```

## **Update Notes Text**

Change the text of a notes slide.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function updateNoteText() {
    $presentation = new Presentation(__DIR__ . '/fixtures/note.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        $notesSlide = $slide->getNotesSlideManager()->getNotesSlide();
        $notesSlide->getNotesTextFrame()->setText("Updated");

        $presentation->save(__DIR__ . '/note_updated.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

updateNoteText();
```
