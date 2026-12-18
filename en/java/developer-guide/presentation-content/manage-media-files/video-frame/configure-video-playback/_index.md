---
title: Configure Video Playback in Presentations Using Java
linktitle: Video Playback
type: docs
weight: 20
url: /java/configure-video-playback/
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
- Java
- Aspose.Slides
description: "Set video volume, enable full-screen playback, rewind videos, and adjust trim times in PowerPoint with Aspose.Slides for Java."
---

## **Overview**

After you [add a video to a slide](/slides/java/manage-video/), you can set the volume, choose whether playback starts automatically or on click, and enable full-screen playback. Aspose.Slides for Java stores these settings on the video frame, so you can also change them in an existing presentation.

For a live demonstration, you might want the video to rewind when it ends so the presenter can replay it on demand. For an unattended presentation, you can loop the video so it repeats automatically. If only part of the recording is relevant, set trim times to skip the beginning or end while keeping the original video intact.

## **Set Video Volume Precisely**

[IVideoFrame.setVolumeValue](https://reference.aspose.com/slides/java/com.aspose.slides/ivideoframe/#setVolumeValue-float-) sets the volume as a floating-point percentage from 0 to 100. Use it when the presets available through [setVolume](https://reference.aspose.com/slides/java/com.aspose.slides/ivideoframe/#setVolume-int-) are too coarse. For example, `75.5f` requests 75.5% volume.

This example embeds `video.mp4`, enables automatic playback, saves the presentation, and reads the stored percentage back.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;

float volume = 75.5f;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    Path videoPath = Paths.get("video.mp4");
    byte[] videoBytes = Files.readAllBytes(videoPath);
    IVideo video = presentation.getVideos().addVideo(videoBytes);

    IVideoFrame frame = slide.getShapes().addVideoFrame(50, 50, 320, 180, video);
    frame.setPlayMode(VideoPlayModePreset.Auto);
    frame.setVolumeValue(volume);

    presentation.save("video-volume.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

Presentation saved = new Presentation("video-volume.pptx");
try {
    for (IShape shape : saved.getSlides().get_Item(0).getShapes()) {
        if (shape instanceof IVideoFrame) {
            IVideoFrame savedFrame = (IVideoFrame) shape;
            System.out.println(savedFrame.getVolumeValue());
            return;
        }
    }

    System.out.println("No video frame found on the first slide.");
} finally {
    saved.dispose();
}
```

Validate the input before assigning it because the setter may accept values outside the documented range. The Low, Medium, and Loud presets correspond to 20%, 50%, and 80%, respectively. Setting a preset can replace an earlier percentage, so assign the percentage last when you need an exact value. Use [AudioVolumeMode.Mute](https://reference.aspose.com/slides/java/com.aspose.slides/audiovolumemode/) to mute the video explicitly. Setting the volume to zero does not select the mute preset.

Explicitly call [setPlayMode](https://reference.aspose.com/slides/java/com.aspose.slides/ivideoframe/#setPlayMode-int-) when configuring a linked video too, and keep its media file available to the viewer. Saving and reopening verifies the stored setting. Actual playback and loudness depend on the presentation player and its audio settings.

## **Play a Video in Full-Screen Mode**

In a training presentation, you can play a software demonstration in full-screen mode so the audience can see the details. Call [setFullScreenMode](https://reference.aspose.com/slides/java/com.aspose.slides/videoframe/#setFullScreenMode-boolean-) with `true` to enable this behavior during playback.

This example opens a presentation, finds the first [IVideoFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ivideoframe/) on the first slide, and enables full-screen playback. The input presentation must contain at least one slide with an existing video frame on the first slide.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("training.pptx");
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IVideoFrame videoFrame = null;
    for (IShape shape : slide.getShapes()) {
        if (shape instanceof IVideoFrame) {
            videoFrame = (IVideoFrame) shape;
            break;
        }
    }
    if (videoFrame == null) {
        System.out.println("No video frame found on the first slide.");
        return;
    }

    videoFrame.setFullScreenMode(true);

    presentation.save("full_screen_video.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Full-screen playback controls how the video is displayed. Independently, [setPlayMode](https://reference.aspose.com/slides/java/com.aspose.slides/videoframe/#setPlayMode-int-) controls whether it starts automatically or on click, and [setPlayLoopMode](https://reference.aspose.com/slides/java/com.aspose.slides/videoframe/#setPlayLoopMode-boolean-) controls whether it repeats. To choose the start behavior, set the playback mode to [VideoPlayModePreset.Auto or VideoPlayModePreset.OnClick](https://reference.aspose.com/slides/java/com.aspose.slides/videoplaymodepreset/). The example preserves the existing start and loop settings.

## **Rewind a Video After Playback**

In a training presentation, returning a demonstration video to its beginning makes it ready for the presenter to play again. Call [setRewindVideo](https://reference.aspose.com/slides/java/com.aspose.slides/videoframe/#setRewindVideo-boolean-) with `true` to return the video to the beginning after playback finishes.

This example opens a presentation, finds the first [IVideoFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ivideoframe/) on the first slide, and enables rewinding. It disables looping so playback can finish and sets playback to start on click. The input presentation must contain at least one slide with an existing video frame on the first slide.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("training.pptx");
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IVideoFrame videoFrame = null;
    for (IShape shape : slide.getShapes()) {
        if (shape instanceof IVideoFrame) {
            videoFrame = (IVideoFrame) shape;
            break;
        }
    }
    if (videoFrame == null) {
        System.out.println("No video frame found on the first slide.");
        return;
    }

    videoFrame.setRewindVideo(true);
    videoFrame.setPlayLoopMode(false);
    videoFrame.setPlayMode(VideoPlayModePreset.OnClick);

    presentation.save("rewind_video.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Rewinding returns the video to its beginning without starting it again. In contrast, calling [setPlayLoopMode](https://reference.aspose.com/slides/java/com.aspose.slides/videoframe/#setPlayLoopMode-boolean-) with `true` repeats playback automatically. Keep looping disabled when you want the video to finish and remain ready to replay. [setPlayMode](https://reference.aspose.com/slides/java/com.aspose.slides/videoframe/#setPlayMode-int-) independently controls automatic or on-click startup. This example uses [VideoPlayModePreset.OnClick](https://reference.aspose.com/slides/java/com.aspose.slides/videoplaymodepreset/) so the presenter controls when playback starts. Set the playback mode after the loop setting, as shown in the example. Rewinding works independently of [setFullScreenMode](https://reference.aspose.com/slides/java/com.aspose.slides/videoframe/#setFullScreenMode-boolean-).

## **Trim a Video Frame**

Use [IVideoFrame.setTrimFromStart](https://reference.aspose.com/slides/java/com.aspose.slides/ivideoframe/#setTrimFromStart-float-) and [IVideoFrame.setTrimFromEnd](https://reference.aspose.com/slides/java/com.aspose.slides/ivideoframe/#setTrimFromEnd-float-) to skip part of the beginning or end of a video during playback. Both values are in milliseconds. Trimming changes playback settings without modifying the embedded video data.

### **Set Trim Settings**

This example embeds a local video and skips the first 2.5 seconds and the last second during playback. Use a video longer than 3.5 seconds so a playable segment remains.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    Path videoPath = Paths.get("video.mp4");
    byte[] videoData = Files.readAllBytes(videoPath);
    IVideo video = presentation.getVideos().addVideo(videoData);

    IVideoFrame videoFrame = slide.getShapes().addVideoFrame(50, 50, 640, 360, video);
    videoFrame.setTrimFromStart(2500f);
    videoFrame.setTrimFromEnd(1000f);

    presentation.save("video_with_trim.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Read Trim Settings**

This example prints the trim values of the first video frame on the first slide in milliseconds. The presentation must contain at least one slide. If that slide has no video frame, the example prints a diagnostic message. The preceding example produces values of 2500 and 1000.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("video_with_trim.pptx");
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    for (IShape shape : slide.getShapes()) {
        if (shape instanceof IVideoFrame) {
            IVideoFrame videoFrame = (IVideoFrame) shape;
            System.out.println("Trim from start: " + videoFrame.getTrimFromStart() + " ms");
            System.out.println("Trim from end: " + videoFrame.getTrimFromEnd() + " ms");
            return;
        }
    }

    System.out.println("No video frame found on the first slide.");
} finally {
    presentation.dispose();
}
```

## **FAQ**

**Which video playback parameters can be changed for a video frame?**

You can control the [playback mode](https://reference.aspose.com/slides/java/com.aspose.slides/videoframe/#setPlayMode-int-) (auto or on click) and [looping](https://reference.aspose.com/slides/java/com.aspose.slides/videoframe/#setPlayLoopMode-boolean-). These options are available via the [VideoFrame](https://reference.aspose.com/slides/java/com.aspose.slides/videoframe/) object's methods.
