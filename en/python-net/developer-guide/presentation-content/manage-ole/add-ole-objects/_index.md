---
title: Add and Configure OLE Objects in Presentations Using Python
linktitle: Add and Configure OLE Objects
type: docs
weight: 10
url: /python-net/add-ole-objects/
keywords:
- OLE object
- embed file
- link file
- OLE object frame
- OLE icon
- OLE title
- automatic update
- PowerPoint
- presentation
- Python
- Aspose.Slides
description: "Embed files or link Excel workbooks in PowerPoint slides with Aspose.Slides for Python via .NET. Set file types, customize icons and captions, and control link updates."
---

## **Overview**

Object Linking and Embedding (OLE) lets a PowerPoint slide contain an object created in another application, such as a chart from an Excel workbook. An embedded object stores its data in the presentation. A linked object refers to an external file.

PowerPoint can display the object as an icon or show a preview of its contents. Double-clicking the object activates it for editing when the associated application is available. [Aspose.Slides for Python via .NET](https://products.aspose.com/slides/python-net/) represents both embedded and linked objects as an [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/).

To inspect a link, replace embedded data, or extract files, see [Manage Existing OLE Objects](/slides/python-net/manage-existing-ole-objects/).

## **Add OLE Object Frames to Slides**

To embed an Excel workbook with a chart, pass the workbook bytes and the `xlsx` extension to [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/). The extension identifies the file type so PowerPoint can select the associated application. In this example, [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) places the workbook on the first slide and sizes the frame to cover the slide.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]
    slide_size = presentation.slide_size.size

    file_bytes = Path("book.xlsx").read_bytes()
    data = slides.dom.ole.OleEmbeddedDataInfo(file_bytes, "xlsx")
    slide.shapes.add_ole_object_frame(0, 0, slide_size.width, slide_size.height, data)

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

### **Add Linked OLE Object Frames**

The linked overload of [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) takes an OLE class identifier and the path to the source file. Here, `Excel.Sheet.12` identifies an Excel workbook. The example places a 200 × 150-point frame 20 points from the top and left edges of the first slide. The workbook must remain accessible at the stored path for PowerPoint to open it.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    workbook_path = str(Path("book.xlsx").resolve())
    slide.shapes.add_ole_object_frame(20, 20, 200, 150, "Excel.Sheet.12", workbook_path)

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Embed Other File Types in Slides**

You can embed HTML documents, PDFs, and ZIP archives. This example uses [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) to place `sample.html` and `sample.zip` in separate frames on the first slide. Setting [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) to `True` displays each file as an icon that the reader can double-click to open in an associated application.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    html_bytes = Path("sample.html").read_bytes()
    html_data = slides.dom.ole.OleEmbeddedDataInfo(html_bytes, "html")
    html_frame = slide.shapes.add_ole_object_frame(150, 120, 50, 50, html_data)
    html_frame.is_object_icon = True

    zip_bytes = Path("sample.zip").read_bytes()
    zip_data = slides.dom.ole.OleEmbeddedDataInfo(zip_bytes, "zip")
    zip_frame = slide.shapes.add_ole_object_frame(150, 220, 50, 50, zip_data)
    zip_frame.is_object_icon = True

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Set File Types for Embedded Objects**

The extension in [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/) describes the format of the supplied bytes. If the first shape on the first slide of `sample.pptx` already contains a ZIP archive with an incorrect extension, use [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) to correct its type. The example prints the current extension and saves the same archive bytes with the `zip` extension.

```python
import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or frame.is_object_link:
        print("The first shape is not an embedded OLE object.")
    else:
        data = frame.embedded_data
        file_bytes = data.embedded_file_data if data is not None else None
        if not file_bytes:
            print("The frame contains no embedded file data.")
        else:
            print(f"Current embedded file extension: {data.embedded_file_extension}")
            archive_data = slides.dom.ole.OleEmbeddedDataInfo(file_bytes, "zip")
            frame.set_embedded_data(archive_data)

            presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Set Icon Images and Titles for Embedded Objects**

To customize the icon for an embedded object, assign an image from the presentation's image collection to [substitute_picture_format](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_format/) and set the caption with [substitute_picture_title](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_title/). The example uses `image.png` for the first shape on the first slide of `sample.pptx` and enables [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) to display the icon and caption.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or frame.is_object_link:
        print("The first shape is not an embedded OLE object.")
    else:
        image_bytes = Path("image.png").read_bytes()
        icon_image = presentation.images.add_image(image_bytes)
        frame.is_object_icon = True
        frame.substitute_picture_format.picture.image = icon_image
        frame.substitute_picture_title = "Embedded workbook"

        presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Prevent an OLE Object Frame from Being Resized and Repositioned**

When PowerPoint refreshes a linked object's preview, the frame can move or change size. Set [update_automatic](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/update_automatic/) to `False` to request manual updates for that link. The example applies this setting to the first shape on the first slide of `sample.pptx` when it is a linked OLE frame.

```python
import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or not frame.is_object_link:
        print("The first shape is not a linked OLE object.")
    else:
        frame.update_automatic = False

        presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **FAQ**

**What appears when I export an OLE object to PDF or an image?**

The export shows the icon or preview image visible on the slide. To control its appearance, set a custom preview before exporting. To include the embedded file as a PDF attachment, enable [PdfOptions.include_ole_data](https://reference.aspose.com/slides/python-net/aspose.slides.export/pdfoptions/include_ole_data/). This option is disabled by default. See [Preserve Embedded OLE Files as PDF Attachments](/slides/python-net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**How can I prevent accidental changes to an OLE frame in PowerPoint?**

Apply [shape-level locks](/slides/python-net/applying-protection-to-presentation/) to restrict actions such as moving or resizing the frame.

**Why does a linked Excel object move or change size when I open the presentation?**

PowerPoint may refresh the preview using the dimensions of the linked worksheet range. To keep the dimensions consistent, fit the frame to the range or scale the range to a fixed frame and provide a matching preview. See [Working Solution for Worksheet Resizing](/slides/python-net/working-solution-for-worksheet-resizing/).
