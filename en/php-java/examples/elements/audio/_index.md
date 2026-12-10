---
title: Audio
type: docs
weight: 70
url: /php-java/examples/elements/audio/
keywords:
- audio
- audio frame
- add audio
- access audio
- remove audio
- audio playback
- code examples
- PowerPoint
- OpenDocument
- presentation
- PHP
- Aspose.Slides
description: "Work with audio in PHP using Aspose.Slides: add, replace, extract, and trim sounds, set volume and playback for slides and shapes in PowerPoint and OpenDocument."
---

Illustrates how to embed audio frames and control playback with **Aspose.Slides for PHP via Java**. The following examples show basic audio operations.

[Download the complete example project](example.zip) and follow its README to [set up the local bridge](/slides/php-java/examples/getting-started/). Run `python bridge.py run-all.php` from the extracted directory or pass an individual PHP filename. Linux users can use `python3`. The PHP files read the bundled fixtures and write their results beside the scripts. Examples that read a slide element print its observed value and save the same result as JSON.

## **Add an Audio Frame**

Insert an audio frame and set its volume before saving the presentation for the first time.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\AudioVolumeMode;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function addAudio() {
    $presentation = new Presentation();
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Create an audio frame.
        $audioStream = new Java("java.io.FileInputStream", new Java("java.io.File", __DIR__ . '/audio.wav'));
        try {
            $audioFrame = $slide->getShapes()->addAudioFrameEmbedded(50, 50, 100, 100, $audioStream);
        } finally {
            $audioStream->close();
        }

        $audioFrame->setVolume(AudioVolumeMode::Loud);
        $presentation->save(__DIR__ . '/audio.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

addAudio();
```

## **Access an Audio Frame**

This code retrieves the first audio frame on a slide.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;

function accessAudio() {
    $presentation = new Presentation(__DIR__ . '/fixtures/audio.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Access the first audio frame on the slide.
        $firstAudioFrame = null;
        $shapeCount = java_values($slide->getShapes()->size());
        for ($index = 0; $index < $shapeCount; $index++) {
            $shape = $slide->getShapes()->get_Item($index);
            if (java_instanceof($shape, java("com.aspose.slides.AudioFrame"))) {
                $firstAudioFrame = $shape;
                break;
            }
        }
        $value = java_values($firstAudioFrame->getEmbeddedAudio()->getContentType());
        echo json_encode($value, JSON_THROW_ON_ERROR) . PHP_EOL;
        file_put_contents(__DIR__ . '/accessAudio.json', json_encode(['value' => $value], JSON_THROW_ON_ERROR));
    } finally {
        $presentation->dispose();
    }
}

accessAudio();
```

## **Remove an Audio Frame**

Delete a previously added audio frame.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function removeAudio() {
    $presentation = new Presentation(__DIR__ . '/fixtures/audio.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Assuming the first shape on the slide is an audio frame.
        $audioFrame = $slide->getShapes()->get_Item(0);

        // Remove the audio frame.
        $slide->getShapes()->remove($audioFrame);

        $presentation->save(__DIR__ . '/audio_removed.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

removeAudio();
```

## **Set Audio Playback**

Play the unmuted audio frame in the supplied presentation automatically when the slide appears. The tested Aspose.Slides 26.9 release preserves an existing mute setting when you change the volume.

```php
<?php

declare(strict_types=1);

require_once __DIR__ . '/bootstrap.php';

use aspose\slides\AudioPlayModePreset;
use aspose\slides\AudioVolumeMode;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

function setAudioPlayback() {
    $presentation = new Presentation(__DIR__ . '/fixtures/audio.pptx');
    try {
        $slide = $presentation->getSlides()->get_Item(0);

        // Assuming the first shape on the slide is an audio frame.
        $audioFrame = $slide->getShapes()->get_Item(0);

        // Play automatically when the slide appears.
        $audioFrame->setPlayMode(AudioPlayModePreset::Auto);
        $audioFrame->setVolume(AudioVolumeMode::Loud);

        $presentation->save(__DIR__ . '/audio_playback.pptx', SaveFormat::Pptx);
    } finally {
        $presentation->dispose();
    }
}

setAudioPlayback();
```
