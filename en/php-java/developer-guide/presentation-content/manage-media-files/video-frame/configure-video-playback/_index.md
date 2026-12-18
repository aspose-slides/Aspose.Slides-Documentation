---
title: Configure Video Playback in Presentations Using PHP
linktitle: Video Playback
type: docs
weight: 20
url: /php-java/configure-video-playback/
keywords:
- video playback
- volume
- full screen
- rewind
- trim video
- loop video
- video frame
- PowerPoint
- OpenDocument
- presentation
- PHP
- Aspose.Slides
description: "Set video volume, enable full-screen playback, rewind videos, and adjust trim times in PowerPoint with Aspose.Slides for PHP via Java."
---

## **Overview**

After you [add a video to a slide](/slides/php-java/manage-video/), you can set the volume, choose whether playback starts automatically or on click, and enable full-screen playback. Aspose.Slides for PHP via Java stores these settings on the video frame, so you can also change them in an existing presentation.

For a live demonstration, you might want the video to rewind when it ends so the presenter can replay it on demand. For an unattended presentation, you can loop the video so it repeats automatically. If only part of the recording is relevant, set trim times to skip the beginning or end while keeping the original video intact.

## **Set Video Volume Precisely**

[VideoFrame::setVolumeValue](https://reference.aspose.com/slides/php-java/aspose.slides/videoframe/#setVolumeValue) sets the volume as a floating-point percentage from 0 to 100. Use it when the presets available through [setVolume](https://reference.aspose.com/slides/php-java/aspose.slides/videoframe/#setVolume) are too coarse. For example, `75.5` requests 75.5% volume.

This example embeds `video.mp4`, enables automatic playback, saves the presentation, and reads the stored percentage back.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\VideoPlayModePreset;

$volume = 75.5;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $videoFile = new Java("java.io.File", "video.mp4");
    $videoPath = $videoFile->toPath();
    $videoData = java("java.nio.file.Files")->readAllBytes($videoPath);
    $video = $presentation->getVideos()->addVideo($videoData);

    $videoFrame = $slide->getShapes()->addVideoFrame(50, 50, 320, 180, $video);
    $videoFrame->setPlayMode(VideoPlayModePreset::Auto);
    $videoFrame->setVolumeValue($volume);

    $presentation->save("video-volume.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}

$saved = new Presentation("video-volume.pptx");
try {
    $slide = $saved->getSlides()->get_Item(0);
    $shapeCount = java_values($slide->getShapes()->size());
    for ($shapeIndex = 0; $shapeIndex < $shapeCount; $shapeIndex++) {
        $shape = $slide->getShapes()->get_Item($shapeIndex);
        if (java_instanceof($shape, new JavaClass("com.aspose.slides.VideoFrame"))) {
            echo java_values($shape->getVolumeValue()) . "\n";
            return;
        }
    }

    echo "No video frame found on the first slide.\n";
} finally {
    $saved->dispose();
}
```

Validate the input before assigning it because the setter may accept values outside the documented range. The Low, Medium, and Loud presets correspond to 20%, 50%, and 80%, respectively. Setting a preset can replace an earlier percentage, so assign the percentage last when you need an exact value. Use [AudioVolumeMode::Mute](https://reference.aspose.com/slides/php-java/aspose.slides/audiovolumemode/) to mute the video explicitly. Setting the volume to zero does not select the mute preset.

Explicitly call [setPlayMode](https://reference.aspose.com/slides/php-java/aspose.slides/videoframe/#setPlayMode) when configuring a linked video too, and keep its media file available to the viewer. Saving and reopening verifies the stored setting. Actual playback and loudness depend on the presentation player and its audio settings.

## **Play a Video in Full-Screen Mode**

In a training presentation, you can play a software demonstration in full-screen mode so the audience can see the details. Call [setFullScreenMode](https://reference.aspose.com/slides/php-java/aspose.slides/videoframe/#setFullScreenMode) with `true` to enable this behavior during playback.

This example opens a presentation, finds the first [VideoFrame](https://reference.aspose.com/slides/php-java/aspose.slides/videoframe/) on the first slide, and enables full-screen playback. The input presentation must contain at least one slide with an existing video frame on the first slide.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("training.pptx");
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $videoFrame = null;
    $shapeCount = java_values($slide->getShapes()->size());
    for ($shapeIndex = 0; $shapeIndex < $shapeCount; $shapeIndex++) {
        $shape = $slide->getShapes()->get_Item($shapeIndex);
        if (java_instanceof($shape, new JavaClass("com.aspose.slides.VideoFrame"))) {
            $videoFrame = $shape;
            break;
        }
    }
    if ($videoFrame === null) {
        echo "No video frame found on the first slide.\n";
        return;
    }

    $videoFrame->setFullScreenMode(true);

    $presentation->save("full_screen_video.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Full-screen playback controls how the video is displayed. Independently, [setPlayMode](https://reference.aspose.com/slides/php-java/aspose.slides/videoframe/#setPlayMode) controls whether it starts automatically or on click, and [setPlayLoopMode](https://reference.aspose.com/slides/php-java/aspose.slides/videoframe/#setPlayLoopMode) controls whether it repeats. To choose the start behavior, set the playback mode to [VideoPlayModePreset::Auto or VideoPlayModePreset::OnClick](https://reference.aspose.com/slides/php-java/aspose.slides/videoplaymodepreset/). The example preserves the existing start and loop settings.

## **Rewind a Video After Playback**

In a training presentation, returning a demonstration video to its beginning makes it ready for the presenter to play again. Call [setRewindVideo](https://reference.aspose.com/slides/php-java/aspose.slides/videoframe/#setRewindVideo) with `true` to return the video to the beginning after playback finishes.

This example opens a presentation, finds the first [VideoFrame](https://reference.aspose.com/slides/php-java/aspose.slides/videoframe/) on the first slide, and enables rewinding. It disables looping so playback can finish and sets playback to start on click. The input presentation must contain at least one slide with an existing video frame on the first slide.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\VideoPlayModePreset;

$presentation = new Presentation("training.pptx");
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $videoFrame = null;
    $shapeCount = java_values($slide->getShapes()->size());
    for ($shapeIndex = 0; $shapeIndex < $shapeCount; $shapeIndex++) {
        $shape = $slide->getShapes()->get_Item($shapeIndex);
        if (java_instanceof($shape, new JavaClass("com.aspose.slides.VideoFrame"))) {
            $videoFrame = $shape;
            break;
        }
    }
    if ($videoFrame === null) {
        echo "No video frame found on the first slide.\n";
        return;
    }

    $videoFrame->setRewindVideo(true);
    $videoFrame->setPlayLoopMode(false);
    $videoFrame->setPlayMode(VideoPlayModePreset::OnClick);

    $presentation->save("rewind_video.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Rewinding returns the video to its beginning without starting it again. In contrast, calling [setPlayLoopMode](https://reference.aspose.com/slides/php-java/aspose.slides/videoframe/#setPlayLoopMode) with `true` repeats playback automatically. Keep looping disabled when you want the video to finish and remain ready to replay. [setPlayMode](https://reference.aspose.com/slides/php-java/aspose.slides/videoframe/#setPlayMode) independently controls automatic or on-click startup. This example uses [VideoPlayModePreset::OnClick](https://reference.aspose.com/slides/php-java/aspose.slides/videoplaymodepreset/) so the presenter controls when playback starts. Set the playback mode after the loop setting, as shown in the example. Rewinding works independently of [setFullScreenMode](https://reference.aspose.com/slides/php-java/aspose.slides/videoframe/#setFullScreenMode).

## **Trim a Video Frame**

Use [VideoFrame::setTrimFromStart](https://reference.aspose.com/slides/php-java/aspose.slides/videoframe/#setTrimFromStart) and [VideoFrame::setTrimFromEnd](https://reference.aspose.com/slides/php-java/aspose.slides/videoframe/#setTrimFromEnd) to skip part of the beginning or end of a video during playback. Both values are in milliseconds. Trimming changes playback settings without modifying the embedded video data.

### **Set Trim Settings**

This example embeds a local video and skips the first 2.5 seconds and the last second during playback. Use a video longer than 3.5 seconds so a playable segment remains.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $videoFile = new Java("java.io.File", "video.mp4");
    $videoPath = $videoFile->toPath();
    $videoData = java("java.nio.file.Files")->readAllBytes($videoPath);
    $video = $presentation->getVideos()->addVideo($videoData);

    $videoFrame = $slide->getShapes()->addVideoFrame(50, 50, 640, 360, $video);
    $videoFrame->setTrimFromStart(2500);
    $videoFrame->setTrimFromEnd(1000);

    $presentation->save("video_with_trim.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **Read Trim Settings**

This example prints the trim values of the first video frame on the first slide in milliseconds. The presentation must contain at least one slide. If that slide has no video frame, the example prints a diagnostic message. The preceding example produces values of 2500 and 1000.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("video_with_trim.pptx");
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shapeCount = java_values($slide->getShapes()->size());
    for ($shapeIndex = 0; $shapeIndex < $shapeCount; $shapeIndex++) {
        $shape = $slide->getShapes()->get_Item($shapeIndex);
        if (java_instanceof($shape, new JavaClass("com.aspose.slides.VideoFrame"))) {
            $videoFrame = $shape;
            echo "Trim from start: " . java_values($videoFrame->getTrimFromStart()) . " ms\n";
            echo "Trim from end: " . java_values($videoFrame->getTrimFromEnd()) . " ms\n";
            return;
        }
    }

    echo "No video frame found on the first slide.\n";
} finally {
    $presentation->dispose();
}
```

## **FAQ**

**Which video playback parameters can be changed for a video frame?**

You can control the [playback mode](https://reference.aspose.com/slides/php-java/aspose.slides/videoframe/#setPlayMode) (auto or on click) and [looping](https://reference.aspose.com/slides/php-java/aspose.slides/videoframe/#setPlayLoopMode). These options are available via the [VideoFrame](https://reference.aspose.com/slides/php-java/aspose.slides/videoframe/) object's methods.
