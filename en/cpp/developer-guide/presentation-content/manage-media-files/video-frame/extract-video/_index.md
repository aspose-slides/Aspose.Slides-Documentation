---
title: Extract Videos from Presentations Using C++
linktitle: Extract Videos
type: docs
weight: 40
url: /cpp/extract-video/
keywords:
- extract video
- embedded video
- linked video
- MIME type
- video frame
- PowerPoint
- OpenDocument
- presentation
- C++
- Aspose.Slides
description: "Find video frames in PowerPoint presentations, save embedded video files, and identify linked videos with Aspose.Slides for C++."
---

## **Overview**

When you [embed a video](/slides/cpp/manage-video/), the presentation stores the media bytes. A linked frame stores a reference to an external source and may include a thumbnail. The thumbnail alone cannot be used to recover the video.

Aspose.Slides for C++ exposes the embedded data through [IVideoFrame::get_EmbeddedVideo](https://reference.aspose.com/slides/cpp/aspose.slides/ivideoframe/get_embeddedvideo/). If this method returns `nullptr`, you need access to the original source to obtain the video.

## **Extract Video from a Slide**

This example extracts embedded videos from top-level video frames on every slide in `presentation_with_videos.pptx` into separate, numbered binary files. Linked videos are skipped because they have no embedded data. The console prints each video’s MIME type and the total count. Output uses the generic `.bin` extension. Change it to match the reported media type when needed.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IVideoFrame.h>
#include <DOM/ISlideCollection.h>
#include <DOM/IVideo.h>
#include <system/io/file.h>
#include <system/enumerator_adapter.h>
#include <system/object_ext.h>
#include <system/console.h>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace System;
using namespace System::IO;

auto presentation = MakeObject<Presentation>(u"presentation_with_videos.pptx");

auto videoCount = 0;
for (auto&& slide : IterateOver(presentation->get_Slides()))
{
    for (auto&& shape : IterateOver(slide->get_Shapes()))
    {
        if (ObjectExt::Is<IVideoFrame>(shape))
        {
            auto videoFrame = ExplicitCast<IVideoFrame>(shape);
            auto video = videoFrame->get_EmbeddedVideo();
            if (video == nullptr)
            {
                Console::WriteLine(u"Skipped a linked video: no embedded data is available.");
                continue;
            }

            videoCount++;
            auto outputPath = String::Format(u"extracted_video_{0}.bin", videoCount);
            File::WriteAllBytes(outputPath, video->get_BinaryData());
            Console::WriteLine(String::Format(u"Video {0}: {1}", videoCount, video->get_ContentType()));
        }
    }
}

Console::WriteLine(String::Format(u"Embedded videos extracted: {0}", videoCount));

presentation->Dispose();
```

## **FAQ**

**Can the content type (MIME) of an embedded video be determined?**

Yes. An embedded video has a [content type](https://reference.aspose.com/slides/cpp/aspose.slides/video/get_contenttype/) that you can read and use, for example when saving it to disk.

**Does extraction preserve the playback trim settings?**

The saved file contains the original video bytes. [Trim settings](/slides/cpp/configure-video-playback/#trim-a-video-frame) apply only when the presentation plays the video.
