---
title: Comment
type: docs
weight: 230
url: /php-java/examples/elements/comment/
keywords:
- comment
- modern comment
- add comment
- access comment
- remove comment
- reply to comment
- code examples
- PowerPoint
- OpenDocument
- presentation
- PHP
- Aspose.Slides
description: "Manage slide comments in PHP with Aspose.Slides: add, read, reply, edit, delete, and work with threaded comments for PowerPoint and OpenDocument."
---

Demonstrates adding, reading, removing, and replying to modern comments using **Aspose.Slides for PHP via Java**.

[Download the complete example project](example.zip) and follow its README to [set up the local bridge](/slides/php-java/examples/getting-started/). Run `python bridge.py run-all.php` from the extracted directory or pass an individual PHP filename. Linux users can use `python3`. The PHP files read the bundled fixtures and write their results beside the scripts. Examples that read a slide element print its observed value and save the same result as JSON.

## **Add a Modern Comment**

Create a comment authored by a user and save the presentation.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function addModernComment() {
    $presentation = new Presentation();
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Add a modern comment.
        $author = $presentation->getCommentAuthors()->addAuthor("User", "U1");
        $author->getComments()->addModernComment("This is a modern comment", $slide, null, new Point2DFloat(100, 100), new Java("java.util.Date"));

        $presentation->save(__DIR__ . '/modern_comment.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

addModernComment();
```

## **Access a Modern Comment**

Read a modern comment from an existing presentation.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;

function accessModernComment() {
    $presentation = new Presentation(__DIR__ . '/fixtures/modern_comment.pptx');
    try {
        $author = $presentation->getCommentAuthors()->get_Item(0);
        $comment = $author->getComments()->get_Item(0);
        $value = java_values($comment->getText());
        echo json_encode($value, JSON_THROW_ON_ERROR) . PHP_EOL;
        file_put_contents(__DIR__ . '/accessModernComment.json', json_encode(['value' => $value], JSON_THROW_ON_ERROR));
    } finally {
        $presentation->dispose();
    }
}

accessModernComment();
```

## **Remove a Modern Comment**

Remove a comment and save the updated file.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function removeModernComment() {
    $presentation = new Presentation(__DIR__ . '/fixtures/modern_comment.pptx');
    try {
        $author = $presentation->getCommentAuthors()->get_Item(0);
        $comment = $author->getComments()->get_Item(0);

        $comment->remove();

        $presentation->save(__DIR__ . '/modern_comment_removed.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

removeModernComment();
```

## **Reply to a Modern Comment**

Add replies to a parent modern comment.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function replyToModernComment() {
    $presentation = new Presentation();
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Add a comment author.
        $author = $presentation->getCommentAuthors()->addAuthor("User", "U1");

        // Add a parent comment and replies.
        $parent = $author->getComments()->addModernComment("Parent comment", $slide, null, new Point2DFloat(100, 100), new Java("java.util.Date"));
        $reply1 = $author->getComments()->addModernComment("Reply 1", $slide, null, new Point2DFloat(110, 100), new Java("java.util.Date"));
        $reply2 = $author->getComments()->addModernComment("Reply 2", $slide, null, new Point2DFloat(120, 100), new Java("java.util.Date"));

        // Set the parent comment for replies.
        $reply1->setParentComment($parent);
        $reply2->setParentComment($parent);

        // Save the presentation with replies.
        $presentation->save(__DIR__ . '/modern_comment_replies.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

replyToModernComment();
```
