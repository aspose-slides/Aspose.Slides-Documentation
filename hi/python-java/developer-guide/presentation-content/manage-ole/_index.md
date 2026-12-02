---
title: Python में प्रस्तुतियों में OLE ऑब्जेक्ट्स का प्रबंधन
linktitle: OLE प्रबंधित करें
type: docs
weight: 40
url: /hi/python-java/manage-ole/
keywords:
- OLE ऑब्जेक्ट
- ऑब्जेक्ट लिंकिंग एवं एम्बेडिंग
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
- प्रस्तुति
- Python
- Java
- Aspose.Slides
description: "Aspose.Slides for Python via Java के साथ PowerPoint प्रस्तुतियों से फ़ाइलें एम्बेड करें, Excel वर्कबुक लिंक करें, OLE पूर्वावलोकनों को अपडेट करें, और एम्बेडेड फ़ाइलें निकालें।"
---
## **परिचय**

Object Linking and Embedding (OLE) PowerPoint स्लाइड को किसी अन्य एप्लीकेशन में निर्मित ऑब्जेक्ट रखने की अनुमति देता है, जैसे कि Excel वर्कबुक का चार्ट। एक एम्बेडेड ऑब्जेक्ट अपना डेटा प्रस्तुति में संग्रहीत करता है। एक लिंक्ड ऑब्जेक्ट बाहरी फ़ाइल को संदर्भित करता है।

PowerPoint ऑब्जेक्ट को आइकन के रूप में दिखा सकता है या उसकी सामग्री का पूर्वावलोकन प्रदर्शित कर सकता है। ऑब्जेक्ट पर डबल‑क्लिक करने से वह संपादन के लिए सक्रिय हो जाता है जब संबद्ध एप्लीकेशन उपलब्ध हो। [Aspose.Slides for Python via Java](https://products.aspose.com/slides/python-java/) represents both embedded and linked objects as an [OleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/).

## **स्लाइड्स में OLE ऑब्जेक्ट फ्रेम जोड़ें**

किसी चार्ट के साथ Excel वर्कबुक को एम्बेड करने के लिए, वर्कबुक बाइट्स और `xlsx` एक्स्टेंशन को [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/) में पास करें। एक्स्टेंशन फ़ाइल प्रकार को पहचानता है जिससे PowerPoint संबंधित एप्लीकेशन चुन सकता है। इस उदाहरण में, [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) वर्कबुक को पहली स्लाइड पर रखता है और फ्रेम का आकार स्लाइड को कवर करने के लिए सेट करता है।

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleEmbeddedDataInfo, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)
    slide_size = presentation.getSlideSize().getSize()

    file_data = Path("book.xlsx").read_bytes()
    file_data = jpype.JArray(jpype.JByte)(file_data)
    data_info = OleEmbeddedDataInfo(file_data, "xlsx")
    frame_width = jpype.JFloat(slide_size.getWidth())
    frame_height = jpype.JFloat(slide_size.getHeight())
    slide.getShapes().addOleObjectFrame(0, 0, frame_width, frame_height, data_info)

    presentation.save("output.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **लिंक्ड OLE ऑब्जेक्ट फ्रेम जोड़ें**

[addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) का लिंक्ड ओवरलोड OLE क्लास पहचानकर्ता और स्रोत फ़ाइल का पथ लेता है। यहाँ, `Excel.Sheet.12` एक Excel वर्कबुक को पहचानता है। उदाहरण 200 × 150‑पॉइंट फ्रेम को पहली स्लाइड के शीर्ष और बाएँ किनारों से 20 पॉइंट की दूरी पर रखता है। PowerPoint को खोलने के लिए वर्कबुक को संग्रहीत पथ पर सुलभ होना चाहिए।

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    workbook_path = str(Path("book.xlsx").resolve())
    slide.getShapes().addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", workbook_path)

    presentation.save("output.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **OLE ऑब्जेक्ट फ्रेम तक पहुंच**

[ getEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getEmbeddedData) का उपयोग करके एम्बेडेड OLE फ्रेम में संग्रहीत फ़ाइल को पढ़ा जा सकता है। यह उदाहरण पहली स्लाइड पर पहले आकार (shape) का निरीक्षण करता है और जब एम्बेडेड डेटा उपलब्ध हो तो फ़ाइल एक्स्टेंशन और बाइट गिनती को प्रदर्शित करता है।

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation


def describe_embedded_file(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
        print("The first shape is not an embedded OLE object.")
        return

    data = frame.getEmbeddedData()
    file_data = data.getEmbeddedFileData() if data is not None else None
    if file_data is None or len(file_data) == 0:
        print("The frame contains no embedded file data.")
        return

    print(f"Embedded file extension: {data.getEmbeddedFileExtension()}, size: {len(file_data)} bytes.")


presentation = Presentation("sample.pptx")
try:
    describe_embedded_file(presentation)
finally:
    presentation.dispose()
```

### **लिंक्ड OLE ऑब्जेक्ट फ्रेम गुणों तक पहुंच**

लिंक्ड फ्रेम के लिए, [isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink) true लौटाता है और [getLinkPathLong](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathLong) स्रोत फ़ाइल को पहचानता है। उदाहरण पहली स्लाइड पर पहले आकार के लिए संग्रहीत पथ को प्रदर्शित करता है। PPT प्रस्तुति सापेक्ष पथ भी संग्रहीत कर सकती है, जिसे उदाहरण [getLinkPathRelative](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathRelative) के साथ पढ़ता है और उपलब्ध होने पर प्रदर्शित करता है।

```python
import jpime
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation


def print_link_paths(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or not frame.isObjectLink():
        print("The first shape is not a linked OLE object.")
        return

    print(f"Linked file: {frame.getLinkPathLong()}")
    relative_path = frame.getLinkPathRelative()
    if relative_path:
        print(f"Relative path: {relative_path}")


presentation = Presentation("sample.ppt")
try:
    print_link_paths(presentation)
finally:
    presentation.dispose()
```

## **OLE ऑब्जेक्ट डेटा बदलें**

{{% alert color="info" title="Note" %}}
यह उदाहरण एम्बेडेड वर्कबुक को संपादित करने के लिए [Aspose.Cells for Python via Java](https://docs.aspose.com/cells/python-java/) का उपयोग करता है।
{{% /alert %}}

उदाहरण पहली स्लाइड पर पहले आकार में एम्बेडेड XLSX वर्कबुक की अपेक्षा करता है। यह वर्कबुक को मेमोरी से खोलता है, पहला लेबल और तीन मान E1:E4 सेल्स में पहले कार्यपत्र पर लिखता है, और फिर वर्कबुक को फिर से मेमोरी में XLSX स्वरूप में सहेजता है। [setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData) फ्रेम में संग्रहीत डेटा को बदल देता है जिससे संपादित सेल्स एम्बेडेड वर्कबुक के खोलने पर उपलब्ध होते हैं।

```python
import jpype
import asposeslides
import asposecells

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleEmbeddedDataInfo, OleObjectFrame, Presentation, SaveFormat
from asposecells.api import Workbook
from asposecells.api import SaveFormat as CellsSaveFormat
from java.io import ByteArrayInputStream, ByteArrayOutputStream


def update_workbook(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
        print("The first shape is not an embedded OLE object.")
        return

    data = frame.getEmbeddedData()
    file_data = data.getEmbeddedFileData() if data is not None else None
    if file_data is None or len(file_data) == 0:
        print("The frame contains no embedded file data.")
        return

    extension = data.getEmbeddedFileExtension()
    if str(extension).lower() not in ("xlsx", ".xlsx"):
        print("The embedded file is not an XLSX workbook.")
        return

    input_stream = ByteArrayInputStream(file_data)
    workbook = Workbook(input_stream)
    try:
        cells = workbook.getWorksheets().get(0).getCells()
        cells.get("E1").putValue("E")
        cells.get("E2").putValue(jpype.JInt(12))
        cells.get("E3").putValue(jpype.JInt(14))
        cells.get("E4").putValue(jpype.JInt(15))

        output_stream = ByteArrayOutputStream()
        workbook.save(output_stream, CellsSaveFormat.XLSX)
        updated_bytes = output_stream.toByteArray()
        updated_data = OleEmbeddedDataInfo(updated_bytes, "xlsx")
        frame.setEmbeddedData(updated_data)
    finally:
        workbook.dispose()

    presentation.save("output.pptx", SaveFormat.Pptx)


presentation = Presentation("sample.pptx")
try:
    update_workbook(presentation)
finally:
    presentation.dispose()
```

## **स्लाइड्स में अन्य फ़ाइल प्रकार एम्बेड करें**

आप HTML दस्तावेज़, PDF और ZIP अभिलेख भी एम्बेड कर सकते हैं। यह उदाहरण [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) का उपयोग करके HTML दस्तावेज़ और ZIP अभिलेख को पहली स्लाइड पर अलग‑अलग फ्रेम में रखता है। `True` के साथ [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon) को कॉल करने से प्रत्येक फ़ाइल को आइकन के रूप में दर्शाया जाता है, जिसे पाठक डबल‑क्लिक करके संबंधित एप्लीकेशन में खोल सकता है।

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleEmbeddedDataInfo, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    html_data = Path("sample.html").read_bytes()
    html_data = jpype.JArray(jpype.JByte)(html_data)
    html_data_info = OleEmbeddedDataInfo(html_data, "html")
    html_frame = slide.getShapes().addOleObjectFrame(150, 120, 50, 50, html_data_info)
    html_frame.setObjectIcon(True)

    zip_data = Path("sample.zip").read_bytes()
    zip_data = jpype.JArray(jpype.JByte)(zip_data)
    zip_data_info = OleEmbeddedDataInfo(zip_data, "zip")
    zip_frame = slide.getShapes().addOleObjectFrame(150, 220, 50, 50, zip_data_info)
    zip_frame.setObjectIcon(True)

    presentation.save("output.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **एम्बेडेड ऑब्जेक्ट्स के लिए फ़ाइल प्रकार सेट करें**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/) में एक्स्टेंशन प्रदान किए गए बाइट्स के स्वरूप का वर्णन करता है। यदि पहली स्लाइड पर पहला आकार पहले से ही गलत एक्स्टेंशन वाले ZIP अभिलेख को रखता है, तो उसके प्रकार को सुधारने के लिए [setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData) का उपयोग करें। उदाहरण वर्तमान एक्स्टेंशन को प्रदर्शित करता है और वही अभिलेख बाइट्स को `zip` एक्स्टेंशन के साथ सहेजता है।

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleEmbeddedDataInfo, OleObjectFrame, Presentation, SaveFormat


def correct_archive_extension(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
        print("The first shape is not an embedded OLE object.")
        return

    data = frame.getEmbeddedData()
    file_data = data.getEmbeddedFileData() if data is not None else None
    if file_data is None or len(file_data) == 0:
        print("The frame contains no embedded file data.")
        return

    print(f"Current embedded file extension: {data.getEmbeddedFileExtension()}")
    archive_data = OleEmbeddedDataInfo(file_data, "zip")
    frame.setEmbeddedData(archive_data)

    presentation.save("output.pptx", SaveFormat.Pptx)


presentation = Presentation("sample.pptx")
try:
    correct_archive_extension(presentation)
finally:
    presentation.dispose()
```

## **एम्बेडेड ऑब्जेक्ट्स के लिए आइकन चित्र और शीर्षक सेट करें**

एक एम्बेडेड ऑब्जेक्ट के आइकन को अनुकूलित करने के लिए, प्रस्तुति की इमेज कलेक्शन से एक चित्र को [getSubstitutePictureFormat](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) द्वारा लौटाए गए चित्र स्वरूप के माध्यम से असाइन करें और [setSubstitutePictureTitle](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle) के साथ शीर्षक सेट करें। उदाहरण पहली स्लाइड पर पहले आकार के लिए PNG चित्र का उपयोग करता है और `True` के साथ [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon) को कॉल करके आइकन और शीर्षक को प्रदर्शित करता है।

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation, SaveFormat


def set_workbook_icon(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
        print("The first shape is not an embedded OLE object.")
        return

    image_data = Path("image.png").read_bytes()
    image_bytes = jpype.JArray(jpype.JByte)(image_data)
    icon_image = presentation.getImages().addImage(image_bytes)
    frame.setObjectIcon(True)
    frame.getSubstitutePictureFormat().getPicture().setImage(icon_image)
    frame.setSubstitutePictureTitle("Embedded workbook")

    presentation.save("output.pptx", SaveFormat.Pptx)


presentation = Presentation("sample.pptx")
try:
    set_workbook_icon(presentation)
finally:
    presentation.dispose()
```

## **OLE ऑब्जेक्ट फ्रेम को आकार बदलने और स्थान बदलने से रोकें**

जब PowerPoint लिंक्ड ऑब्जेक्ट का पूर्वावलोकन ताज़ा करता है, तो फ्रेम स्थान बदल सकता है या आकार बदल सकता है। उस लिंक के लिए मैन्युअल अपडेट का अनुरोध करने हेतु [setUpdateAutomatic](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) को `False` के साथ कॉल करें। यह उदाहरण पहली स्लाइड पर पहले आकार पर यह सेटिंग लागू करता है जब वह एक लिंक्ड OLE फ्रेम होता है।

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation, SaveFormat


def set_manual_updates(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or not frame.isObjectLink():
        print("The first shape is not a linked OLE object.")
        return

    frame.setUpdateAutomatic(False)

    presentation.save("output.pptx", SaveFormat.Pptx)


presentation = Presentation("sample.pptx")
try:
    set_manual_updates(presentation)
finally:
    presentation.dispose()
```

## **एम्बेडेड फ़ाइलें निकालें**

[ getEmbeddedFileData](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) को पढ़कर मूल बाइट्स निकाले जा सकते हैं और [getEmbeddedFileExtension](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) से आउटपुट का नाम निर्धारित किया जा सकता है। यह उदाहरण पहली स्लाइड पर शीर्ष‑स्तरीय आकारों को स्कैन करता है, लिंक्ड ऑब्जेक्ट्स को छोड़ता है, और प्रत्येक एम्बेडेड फ़ाइल को वर्तमान निर्देशिका में लिखता है। आकार (shape) सूचकांक समान एक्स्टेंशन वाली फ़ाइलों को अलग करता है।

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation

presentation = Presentation("sample.pptx")
try:
    shapes = presentation.getSlides().get_Item(0).getShapes()

    extracted = 0
    for index in range(shapes.size()):
        frame = shapes.get_Item(index)
        if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
            continue

        data = frame.getEmbeddedData()
        file_data = data.getEmbeddedFileData() if data is not None else None
        if file_data is None or len(file_data) == 0:
            print(f"Shape {index} contains no embedded file data.")
            continue

        extension = data.getEmbeddedFileExtension()
        suffix = str(extension or "").lstrip(".")
        file_name = f"OLE_object_{index}" + (f".{suffix}" if suffix else "")
        Path(file_name).write_bytes(bytes(file_data))
        extracted += 1

    print(f"Extracted {extracted} embedded files.")
finally:
    presentation.dispose()
```

## **एम्बेडेड और लिंक्ड OLE ऑब्जेक्ट्स की सूची**

[ getObjectProgId](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getObjectProgId) मेथड एप्लीकेशन से संबद्ध OLE ऑब्जेक्ट प्रकार को पहचानता है। उदाहरण के तौर पर, `Word.Document.12` एक Word दस्तावेज़ को पहचानता है। एम्बेडेड फ़ाइल एक्स्टेंशन एक अलग मान है। केवल ProgID संग्रहित डेटा के स्वरूप या वैधता की पुष्टि नहीं कर सकता।

उदाहरण `sample.pptx` की प्रत्येक स्लाइड को स्कैन करता है और नेस्टेड ग्रुप्स में जाने के लिए [GroupShape.getShapes](https://reference.aspose.com/slides/python-java/aspose.slides/groupshape/#getShapes) को फॉलो करता है। प्रत्येक [OleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/) के लिए यह स्लाइड नंबर, [shape name](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink) और मूल ProgID को प्रदर्शित करता है। अपरिचित ProgID जैसा संग्रहीत है वैसा ही दिखता है। खाली ProgID अंतिम कॉलम को खाली छोड़ देता है। उदाहरण केवल मेटाडेटा पढ़ता है, बिना OLE सामग्री को निकालें, खोलें या सक्रिय करें।

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import GroupShape, OleObjectFrame, Presentation


def report_objects(shapes, slide_number):
    for shape in shapes:
        if isinstance(shape, OleObjectFrame):
            prog_id = shape.getObjectProgId()
            print(f"{slide_number} | {shape.getName()} | {shape.isObjectLink()} | {prog_id or ''}")
        elif isinstance(shape, GroupShape):
            report_objects(shape.getShapes(), slide_number)


presentation = Presentation("sample.pptx")
try:
    print("Slide | Shape | IsObjectLink | ObjectProgId")
    for slide in presentation.getSlides():
        report_objects(slide.getShapes(), slide.getSlideNumber())
finally:
    presentation.dispose()
```

## **अक्सर पूछे जाने वाले प्रश्न**

**जब मैं OLE ऑब्जेक्ट को PDF या इमेज में निर्यात करता हूँ तो क्या दिखता है?**

निर्यात स्लाइड पर दिखाई देने वाले आइकन या पूर्वावलोकन छवि को दर्शाता है। उसकी उपस्थिति को नियंत्रित करने के लिए निर्यात से पहले एक कस्टम पूर्वावलोकन सेट करें। एम्बेडेड फ़ाइल को PDF संलग्नक के रूप में शामिल करने के लिए [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/python-java/aspose.slides/pdfoptions/#setIncludeOleData) को `True` के साथ कॉल करें। यह विकल्प डिफ़ॉल्ट रूप से बंद होता है। देखें [Preserve Embedded OLE Files as PDF Attachments](/slides/hi/python-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments)।

**PowerPoint में OLE फ्रेम में आकस्मिक बदलावों को कैसे रोकूँ?**

फ़्रेम को स्थानांतरित या आकार बदलने जैसी क्रियाओं को प्रतिबंधित करने के लिए [shape-level locks](/slides/hi/python-java/applying-protection-to-presentation/) लागू करें।

**जब मैं प्रस्तुति खोलता हूँ तो लिंक्ड Excel ऑब्जेक्ट क्यों स्थानांतरित या आकार बदलता है?**

PowerPoint लिंक्ड वर्कशीट रेंज के आयामों का उपयोग करके पूर्वावलोकन को ताज़ा कर सकता है। आयामों को लगातार रखने के लिए फ्रेम को रेंज के अनुसार फिट करें या रेंज को एक स्थिर फ्रेम में स्केल करें और एक मेल खाता पूर्वावलोकन प्रदान करें। देखें [Working Solution for Worksheet Resizing](/slides/hi/python-java/working-solution-for-worksheet-resizing/)।

**क्या PPTX प्रस्तुति लिंक्ड OLE ऑब्जेक्ट के लिए सापेक्ष पथ संग्रहीत कर सकती है?**

सापेक्ष पथ केवल पुराने PPT स्वरूप में उपलब्ध है। PPTX के लिए पूर्ण पथ उपयोग करें जिसे प्राप्तकर्ता एक्सेस कर सके या फ़ाइल को प्रस्तुति में एम्बेड करें।