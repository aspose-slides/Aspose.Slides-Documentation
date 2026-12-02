---
title: Presentations में OLE ऑब्जेक्ट्स को Python से प्रबंधित करें
linktitle: OLE प्रबंधन
type: docs
weight: 40
url: /hi/python-net/manage-ole/
keywords:
- OLE ऑब्जेक्ट
- ऑब्जेक्ट लिंकिंग और एम्बेडिंग
- OLE जोड़ें
- OLE एम्बेड करें
- ऑब्जेक्ट जोड़ें
- ऑब्जेक्ट एम्बेड करें
- फ़ाइल जोड़ें
- फ़ाइल एम्बेड करें
- लिंक्ड ऑब्जेक्ट
- लिंक्ड फ़ाइल
- OLE बदलें
- OLE आइकन
- OLE शीर्षक
- OLE निकालें
- ऑब्जेक्ट निकालें
- फ़ाइल निकालें
- PowerPoint
- प्रेजेंटेशन
- Python
- Aspose.Slides
description: "फ़ाइलें एम्बेड करें, Excel वर्कबुक को लिंक करें, OLE प्रीव्यू अपडेट करें, और Aspose.Slides for Python via .NET के साथ PowerPoint प्रेजेंटेशन से एम्बेडेड फ़ाइलें निकालें।"
---
## **परिचय**

Object Linking and Embedding (OLE) PowerPoint स्लाइड को किसी अन्य एप्लिकेशन में बनाए गए ऑब्जेक्ट को रखने की अनुमति देता है, जैसे कि Excel वर्कबुक से एक चार्ट। एम्बेड किया गया ऑब्जेक्ट अपने डेटा को प्रस्तुति में संग्रहीत करता है। लिंक किया गया ऑब्जेक्ट बाहरी फ़ाइल को संदर्भित करता है।

PowerPoint ऑब्जेक्ट को एक आइकन के रूप में प्रदर्शित कर सकता है या इसकी सामग्री का पूर्वावलोकन दिखा सकता है। ऑब्जेक्ट पर डबल‑क्लिक करने से वह संपादन के लिए सक्रिय हो जाता है जब सम्बंधित एप्लिकेशन उपलब्ध हो। [Aspose.Slides for Python via .NET](https://products.aspose.com/slides/python-net/) एम्बेडेड और लिंक्ड दोनों ऑब्जेक्ट्स को एक [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/) के रूप में प्रस्तुत करता है।

## **स्लाइड्स में OLE ऑब्जेक्ट फ्रेम जोड़ें**

एक चार्ट के साथ Excel वर्कबुक को एम्बेड करने के लिए, वर्कबुक बाइट्स और `xlsx` एक्सटेंशन को [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/) में पास करें। एक्सटेंशन फ़ाइल प्रकार को पहचानता है जिससे PowerPoint सम्बंधित एप्लिकेशन का चयन कर सकता है। इस उदाहरण में, [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) वर्कबुक को पहली स्लाइड पर रखता है और फ्रेम का आकार स्लाइड को कवर करने के लिए सेट करता है।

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

### **लिंक्ड OLE ऑब्जेक्ट फ्रेम जोड़ें**

लिंक्ड ओवरलोड [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) एक OLE क्लास आइडेंटिफायर और स्रोत फ़ाइल का पथ लेता है। यहाँ, `Excel.Sheet.12` एक Excel वर्कबुक को पहचानता है। उदाहरण 200 × 150‑पॉइंट का फ्रेम स्लाइड के शीर्ष और बाएँ किनारे से 20 पॉइंट की दूरी पर पहली स्लाइड पर रखता है। वर्कबुक को वह पथ उपलब्ध रहना चाहिए जिससे PowerPoint उसे खोल सके।

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    workbook_path = str(Path("book.xlsx").resolve())
    slide.shapes.add_ole_object_frame(20, 20, 200, 150, "Excel.Sheet.12", workbook_path)

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **OLE ऑब्जेक्ट फ्रेम तक पहुँचें**

[embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/embedded_data/) का उपयोग करके एम्बेडेड OLE फ्रेम में संग्रहीत फ़ाइल को पढ़ें। यह उदाहरण पहली स्लाइड पर पहले शेप की जांच करता है और जब एम्बेडेड डेटा उपलब्ध हो तो फ़ाइल एक्सटेंशन और बाइट काउंट प्रदर्शित करता है।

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
            print(f"Embedded file extension: {data.embedded_file_extension}, size: {len(file_bytes)} bytes.")
```

### **लिंक्ड OLE ऑब्जेक्ट फ्रेम गुणों तक पहुँचें**

लिंक्ड फ्रेम के लिये, [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/) `True` है और [link_path_long](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_long/) स्रोत फ़ाइल को पहचानता है। उदाहरण पहली स्लाइड पर पहले शेप के लिए संग्रहीत पथ को प्रदर्शित करता है। एक PPT प्रस्तुति [link_path_relative](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_relative/) में भी रिलेटिव पथ संग्रहीत कर सकती है, जिसे उदाहरण उपलब्ध होने पर प्रदर्शित करता है।

```python
import aspose.slides as slides

with slides.Presentation("sample.ppt") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or not frame.is_object_link:
        print("The first shape is not a linked OLE object.")
    else:
        print(f"Linked file: {frame.link_path_long}")
        if frame.link_path_relative:
            print(f"Relative path: {frame.link_path_relative}")
```

## **OLE ऑब्जेक्ट डेटा बदलें**

{{% alert color="info" title="Note" %}}
यह उदाहरण एम्बेडेड वर्कबुक को संपादित करने के लिए [Aspose.Cells for Python via .NET](https://docs.aspose.com/cells/python-net/) का उपयोग करता है।
{{% /alert %}}

उदाहरण पहली स्लाइड पर पहले शेप में एंबेडेड XLSX वर्कबुक की अपेक्षा करता है। यह वर्कबुक को मेमोरी से खोलता है, पहले वर्कशीट में कोशिकाएँ E1:E4 में एक लेबल और तीन मान लिखता है, और वर्कबुक को फिर से मेमोरी में XLSX स्वरूप में सहेजता है। [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) फ्रेम में संग्रहीत डेटा को बदलता है ताकि संपादित कोशिकाएँ एम्बेडेड वर्कबुक खोलने पर उपलब्ध हों।

```python
from io import BytesIO

import aspose.cells as cells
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
        elif (data.embedded_file_extension or "").lstrip(".").lower() != "xlsx":
            print("The embedded file is not an XLSX workbook.")
        else:
            workbook = cells.Workbook(BytesIO(file_bytes))
            worksheet_cells = workbook.worksheets[0].cells
            worksheet_cells.get("E1").put_value("E")
            worksheet_cells.get("E2").put_value(12)
            worksheet_cells.get("E3").put_value(14)
            worksheet_cells.get("E4").put_value(15)

            output = BytesIO()
            workbook.save(output, cells.SaveFormat.XLSX)
            updated_bytes = output.getvalue()
            updated_data = slides.dom.ole.OleEmbeddedDataInfo(updated_bytes, "xlsx")
            frame.set_embedded_data(updated_data)

            presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **स्लाइड्स में अन्य फ़ाइल प्रकार एम्बेड करें**

आप HTML दस्तावेज़, PDFs और ZIP आर्काइव भी एम्बेड कर सकते हैं। यह उदाहरण [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) का उपयोग करके पहली स्लाइड पर अलग‑अलग फ्रेम में एक HTML दस्तावेज़ और एक ZIP आर्काइव रखता है। [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) को `True` सेट करने से प्रत्येक फ़ाइल एक आइकन के रूप में दिखती है जिसे पाठक डबल‑क्लिक करके सम्बंधित एप्लिकेशन में खोल सकता है।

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

## **एम्बेडेड ऑब्जेक्ट्स के लिए फ़ाइल प्रकार सेट करें**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/) में एक्सटेंशन प्रदान किए गए बाइट्स के स्वरूप का वर्णन करता है। यदि पहली स्लाइड पर पहला शेप पहले से ही एक गलत एक्सटेंशन वाला ZIP आर्काइव रखता है, तो [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) का उपयोग करके उसके प्रकार को सही करें। उदाहरण वर्तमान एक्सटेंशन को प्रदर्शित करता है और वही आर्काइव बाइट्स `zip` एक्सटेंशन के साथ सहेजता है।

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

## **एम्बेडेड ऑब्जेक्ट्स के लिए आइकन चित्र और शीर्षक सेट करें**

एक एम्बेडेड ऑब्जेक्ट के आइकन को अनुकूलित करने के लिये, प्रस्तुति की इमेज कलेक्शन से एक चित्र को [substitute_picture_format](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_format/) को असाइन करें और कैप्शन को [substitute_picture_title](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_title/) से सेट करें। यह उदाहरण पहली स्लाइड पर पहले शेप के लिये एक PNG इमेज उपयोग करता है और आइकन तथा कैप्शन दिखाने के लिये [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) को सक्षम करता है।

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

## **OLE ऑब्जेक्ट फ्रेम को आकार बदलने और स्थान बदलने से रोकें**

जब PowerPoint लिंक्ड ऑब्जेक्ट का प्रीव्यू रिफ्रेश करता है, तो फ्रेम स्थान बदल सकता है या आकार बदल सकता है। इस लिंक के लिये मैनुअल अपडेट का अनुरोध करने हेतु [update_automatic](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/update_automatic/) को `False` सेट करें। उदाहरण यह सेटिंग पहली स्लाइड पर पहले शेप पर लागू करता है जब वह लिंक्ड OLE फ्रेम हो।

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

## **एम्बेडेड फ़ाइलें निकालें**

[embedded_file_data](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_data/) को पढ़कर मूल बाइट्स निकालें और [embedded_file_extension](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_extension/) को पढ़कर आउटपुट फ़ाइल का नाम निर्धारण करें। यह उदाहरण पहली स्लाइड पर शीर्ष‑स्तरीय शेप्स को स्कैन करता है, लिंक्ड ऑब्जेक्ट्स को छोड़ता है, और प्रत्येक एम्बेडेड फ़ाइल को वर्तमान डायरेक्टरी में लिखता है। शेप इंडेक्स समान एक्सटेंशन वाली फ़ाइलों को अलग‑अलग पहचानता है।

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes

    extracted = 0
    for index, frame in enumerate(shapes):
        if not isinstance(frame, slides.OleObjectFrame) or frame.is_object_link:
            continue

        data = frame.embedded_data
        file_bytes = data.embedded_file_data if data is not None else None
        if not file_bytes:
            print(f"Shape {index} contains no embedded file data.")
            continue

        extension = (data.embedded_file_extension or "").lstrip(".")
        filename = f"OLE_object_{index}.{extension}" if extension else f"OLE_object_{index}"
        Path(filename).write_bytes(file_bytes)
        extracted += 1

    print(f"Extracted {extracted} embedded files.")
```

## **एम्बेडेड और लिंक्ड OLE ऑब्जेक्ट्स की सूची**

[object_prog_id](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/object_prog_id/) प्रॉपर्टी OLE ऑब्जेक्ट के प्रकार को पहचानती है जो किसी एप्लिकेशन से सम्बंधित है। उदाहरण के लिये, `Word.Document.12` एक Word दस्तावेज़ को पहचानता है। एम्बेडेड फ़ाइल एक्सटेंशन एक अलग मान होता है। केवल ProgID से संग्रहीत डेटा के स्वरूप या वैधता की पुष्टि नहीं की जा सकती।

उदाहरण `sample.pptx` की प्रत्येक स्लाइड को स्कैन करता है और [GroupShape.shapes](https://reference.aspose.com/slides/python-net/aspose.slides/groupshape/shapes/) का उपयोग करके नेस्टेड ग्रुप्स में जाता है। प्रत्येक [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/) के लिये, यह स्लाइड नंबर, [shape name](https://reference.aspose.com/slides/python-net/aspose.slides/shape/name/), [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/), और मूल ProgID को प्रदर्शित करता है। अपरिचित ProgID जैसा ही दिखता है। खाली ProgID होने पर अंतिम कॉलम खाली रहता है। यह उदाहरण केवल मेटाडाटा पढ़ता है, बिना OLE सामग्री को निकालें, खोलें या सक्रिय करें।

```python
import aspose.slides as slides


def report_objects(shapes, slide_number):
    for shape in shapes:
        if isinstance(shape, slides.OleObjectFrame):
            print(f"{slide_number} | {shape.name} | {shape.is_object_link} | {shape.object_prog_id or ''}")
        elif isinstance(shape, slides.GroupShape):
            report_objects(shape.shapes, slide_number)


with slides.Presentation("sample.pptx") as presentation:
    print("Slide | Shape | is_object_link | object_prog_id")
    for slide in presentation.slides:
        report_objects(slide.shapes, slide.slide_number)
```

## **अक्सर पूछे जाने वाले प्रश्न**

**जब मैं OLE ऑब्जेक्ट को PDF या इमेज में एक्सपोर्ट करता हूँ तो क्या दिखता है?**  
एक्सपोर्ट में स्लाइड पर दिखाई देने वाला आइकन या प्रीव्यू चित्र दिखाया जाता है। उसकी उपस्थिति को नियंत्रित करने के लिये एक्सपोर्ट करने से पहले एक कस्टम प्रीव्यू सेट करें। एन्बेडेड फ़ाइल को PDF अटैचमेंट के रूप में शामिल करने के लिये [PdfOptions.include_ole_data](https://reference.aspose.com/slides/python-net/aspose.slides.export/pdfoptions/include_ole_data/) को सक्षम करें। यह विकल्प डिफ़ॉल्ट रूप से अक्षम है। देखें [Preserve Embedded OLE Files as PDF Attachments](/slides/hi/python-net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments)।

**PowerPoint में OLE फ्रेम में आकस्मिक बदलावों को कैसे रोकूँ?**  
[shape-level locks](/slides/hi/python-net/applying-protection-to-presentation/) लागू करके फ्रेम को ले जाने या आकार बदलने जैसी क्रियाओं को प्रतिबंधित करें।

**जब मैं प्रस्तुति खोलता हूँ तो लिंक्ड Excel ऑब्जेक्ट क्यों स्थान बदलता या आकार बदलता है?**  
PowerPoint प्रीव्यू को लिंक्ड वर्कशीट रेंज के आयामों के आधार पर रिफ्रेश कर सकता है। आयामों को स्थिर रखने के लिये फ्रेम को रेंज के अनुसार फिट करें या रेंज को एक निश्चित फ्रेम में स्केल करें और मिलते‑जुले प्रीव्यू प्रदान करें। देखें [Working Solution for Worksheet Resizing](/slides/hi/python-net/working-solution-for-worksheet-resizing/)।

**क्या PPTX प्रस्तुति लिंक्ड OLE ऑब्जेक्ट के लिये रिलेटिव पथ संग्रहीत कर सकती है?**  
रिलेटिव पथ केवल पुराने PPT स्वरूप में उपलब्ध है। PPTX के लिये पूर्ण पथ का उपयोग करें जिसे प्राप्तकर्ता एक्सेस कर सके या फ़ाइल को प्रस्तुति में एम्बेड करें।