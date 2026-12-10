---
title: Video
type: docs
weight: 80
url: /php-java/examples/elements/video/
keywords:
- video
- video frame
- add video
- access video
- remove video
- video playback
- code examples
- PowerPoint
- OpenDocument
- presentation
- PHP
- Aspose.Slides
description: "Work with video in PHP using Aspose.Slides: insert, replace, trim, set poster frames and playback options, and export presentations for PPT, PPTX and ODP."
---

Shows how to embed video frames and set playback options using **Aspose.Slides for PHP via Java**.

[Download the complete example project](example.zip) and follow its README to [set up the local bridge](/slides/php-java/examples/getting-started/). Run `python bridge.py run-all.php` from the extracted directory or pass an individual PHP filename. Linux users can use `python3`. The PHP files read the bundled fixtures and write their results beside the scripts. Examples that read a slide element print its observed value and save the same result as JSON.

## **Add a Video Frame**

Insert a video frame into a slide.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function addVideo() {
    $presentation = new Presentation();
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Add a video frame.
        $videoFrame = $slide->getShapes()->addVideoFrame(50, 50, 320, 240, __DIR__ . '/video.mp4');

        $presentation->save(__DIR__ . '/video.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

addVideo();
```

## **Access a Video Frame**

Retrieve the first video frame added to a slide.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;

function accessVideo() {
    $presentation = new Presentation(__DIR__ . '/fixtures/video.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Access the first video frame on the slide.
        $firstVideoFrame = null;
        $shapeCount = java_values($slide->getShapes()->size());
        for ($index = 0; $index < $shapeCount; $index++) {
            $shape = $slide->getShapes()->get_Item($index);
            if (java_instanceof($shape, java("com.aspose.slides.VideoFrame"))) {
                $firstVideoFrame = $shape;
                break;
            }
        }
        $value = java_values($firstVideoFrame->getEmbeddedVideo()->getContentType());
        echo json_encode($value, JSON_THROW_ON_ERROR) . PHP_EOL;
        file_put_contents(__DIR__ . '/accessVideo.json', json_encode(['value' => $value], JSON_THROW_ON_ERROR));
    } finally {
        $presentation->dispose();
    }
}

accessVideo();
```

## **Remove a Video Frame**

Delete a video frame from the slide.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function removeVideo() {
    $presentation = new Presentation(__DIR__ . '/fixtures/video.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Assuming the first shape on the slide is the video frame.
        $videoFrame = $slide->getShapes()->get_Item(0);

        // Remove the video frame.
        $slide->getShapes()->remove($videoFrame);

        $presentation->save(__DIR__ . '/video_removed.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

removeVideo();
```

## **Set Video Playback**

Configure the video to play automatically when the slide is displayed.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\VideoPlayModePreset;

function setVideoPlayback() {
    $presentation = new Presentation(__DIR__ . '/fixtures/video.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Assuming the first shape on the slide is the video frame.
        $videoFrame = $slide->getShapes()->get_Item(0);

        // Configure the video to play automatically.
        $videoFrame->setPlayMode(VideoPlayModePreset::Auto);

        $presentation->save(__DIR__ . '/video_playback.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

setVideoPlayback();
```
