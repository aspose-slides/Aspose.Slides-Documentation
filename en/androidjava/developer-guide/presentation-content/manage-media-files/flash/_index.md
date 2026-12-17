---
title: Extract Flash Objects from Presentations on Android
linktitle: Flash
type: docs
weight: 10
url: /androidjava/flash/
keywords:
- extract flash
- flash object
- PowerPoint
- OpenDocument
- presentation
- Android
- Java
- Aspose.Slides
description: "Learn how to extract Flash objects from PowerPoint and OpenDocument slides in Java with Aspose.Slides for Android, complete code samples and best practices."
---

## **Overview**

This article explains how to extract Flash objects from presentations by using Aspose.Slides. It shows how to find a Flash control by name in a slide’s controls collection and work with the embedded SWF object data.

## **Extract Flash Objects from Presentations**

Aspose.Slides for Android via Java provides a facility for extracting flash objects from a presentation. You can access the flash control by name and extract it from the presentation and including store SWF object data.

```java
import com.aspose.slides.*;

// Instantiate Presentation class that represents the PPTX
Presentation pres = new Presentation();
try {
    IControlCollection controls = pres.getSlides().get_Item(0).getControls();
    Control flashControl = null;
    for (IControl control : controls)
    {
        if (control.getName() == "ShockwaveFlash1")
        {
            flashControl = (Control)control;
        }
    }
} finally {
    if (pres != null) pres.dispose();
}
```

## **FAQ**

### What presentation formats are supported when extracting Flash content?

[Aspose.Slides supports](/slides/androidjava/supported-file-formats/) the main PowerPoint formats such as PPT and PPTX, since it can load these containers and access their controls, including Flash-related ActiveX elements.

### Can I convert a presentation with Flash to HTML5 and preserve Flash interactivity?

No. Aspose.Slides does not execute SWF content or convert its interactivity. While export to [HTML](/slides/androidjava/html-export-options/)/[HTML5](/slides/androidjava/export-to-html5/) is supported, Flash will not play in modern browsers due to end of support. The recommended path is to replace Flash with alternatives such as video or HTML5 animations before export.

### From a security perspective, does Aspose.Slides execute SWF files while reading a presentation?

No. Aspose.Slides treats Flash as binary data embedded in the file and does not execute SWF content during processing.

### How should I handle presentations that include Flash along with other embedded files via OLE?

Aspose.Slides supports [extracting embedded OLE objects](/slides/androidjava/manage-existing-ole-objects/#extract-embedded-files), so you can process all related embedded content in one pass, handling Flash controls and other OLE-embedded documents together.
