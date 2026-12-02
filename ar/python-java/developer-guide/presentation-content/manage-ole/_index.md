---
title: إدارة كائنات OLE في العروض التقديمية باستخدام Python
linktitle: إدارة OLE
type: docs
weight: 40
url: /ar/python-java/manage-ole/
keywords:
- كائن OLE
- ربط الكائنات وتضمينها
- إضافة OLE
- تضمين OLE
- إضافة كائن
- تضمين كائن
- إضافة ملف
- تضمين ملف
- كائن مرتبط
- ملف مرتبط
- تغيير OLE
- أيقونة OLE
- عنوان OLE
- استخراج OLE
- استخراج كائن
- استخراج ملف
- PowerPoint
- عرض تقديمي
- Python
- Java
- Aspose.Slides
description: "تضمين الملفات، ربط مصنفات Excel، تحديث معاينات OLE، واستخراج الملفات المضمَّنة من عروض PowerPoint التقديمية باستخدام Aspose.Slides للغة Python عبر Java."
---
## **مقدمة**

يتيح الربط والتضمين للكائنات (OLE) أن يحتوي شريحة PowerPoint على كائن تم إنشاؤه في تطبيق آخر، مثل مخطط من مصنف Excel. يخزن الكائن المضمّن بياناته في العرض التقديمي. يشير الكائن المرتبط إلى ملف خارجي.

يمكن لـ PowerPoint عرض الكائن كأيقونة أو إظهار معاينة لمحتوياته. النقر المزدوج على الكائن ينشط تحريره عندما يكون التطبيق المرتبط متاحًا. [Aspose.Slides for Python via Java](https://products.aspose.com/slides/python-java/) يمثل كلًا من الكائنات المضمنة والمرتبطة كـ[OleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/).

## **إضافة إطارات كائن OLE إلى الشرائح**

لضمّ مصنف Excel يحتوي على مخطط، مرّر بايتات المصنف والامتداد `xlsx` إلى [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/). يحدد الامتداد نوع الملف حتى يتمكن PowerPoint من اختيار التطبيق المرتبط. في هذا المثال، يضع [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) المصنف على الشريحة الأولى ويضبط حجم الإطار ليغطي الشريحة.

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

### **إضافة إطارات كائن OLE مرتبطة**

النسخة المرتبطة من [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) تأخذ معرف فئة OLE والمسار إلى ملف المصدر. هنا، يحدد `Excel.Sheet.12` مصنف Excel. يضع المثال إطارًا بأبعاد 200 × 150 نقطة على بعد 20 نقطة من حواف الأعلى واليسار في الشريحة الأولى. يجب أن يظل المصنف متاحًا في المسار المخزن لكي يتمكن PowerPoint من فتحه.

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

## **الوصول إلى إطارات كائن OLE**

استخدم [getEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getEmbeddedData) لقراءة الملف المخزن في إطار OLE مضمّن. يفحص هذا المثال الشكل الأول في الشريحة الأولى ويطبع امتداد الملف وعدد البايتات عندما تكون البيانات المضمنة متوفرة.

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

### **الوصول إلى خصائص إطار OLE المرتبط**

بالنسبة لإطار مرتبط، تُعيد [isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink) القيمة true وتُحدد [getLinkPathLong](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathLong) ملف المصدر. يطبع المثال المسار المخزن للشكل الأول في الشريحة الأولى. يمكن أن يخزن عرض PPT مسارًا نسبيًا، وهو ما يقرأه المثال باستخدام [getLinkPathRelative](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathRelative) ويطبعه عندما يكون متوفرًا.

```python
import jpype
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

## **تغيير بيانات كائن OLE**

{{% alert color="info" title="ملاحظة" %}}

يستخدم هذا المثال [Aspose.Cells for Python via Java](https://docs.aspose.com/cells/python-java/) لتحرير المصنف المضمّن.

{{% /alert %}}

يتوقع المثال وجود مصنف XLSX مضمّن في الشكل الأول على الشريحة الأولى. يفتح المصنف من الذاكرة، يكتب تسمية وثلاث قيم في الخلايا E1:E4 في ورقة العمل الأولى، ثم يحفظ المصنف مرة أخرى في الذاكرة بصيغة XLSX. [setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData) يستبدل البيانات المخزنة في الإطار بحيث تكون الخلايا المعدلة متاحة عند فتح المصنف المضمّن.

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

## **ضم أنواع ملفات أخرى في الشرائح**

يمكنك أيضًا تضمين مستندات HTML وملفات PDF وأرشيفات ZIP. يستخدم هذا المثال [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) لوضع مستند HTML وأرشيف ZIP في إطارات منفصلة على الشريحة الأولى. يؤدي استدعاء [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon) مع `True` إلى عرض كل ملف كأيقونة يمكن للقارئ النقر مزدوجًا عليها لفتحها في التطبيق المرتبط.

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

## **تعيين أنواع الملفات للكائنات المضمنة**

يوضح الامتداد في [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/) تنسيق البايتات المقدَّمة. إذا كان الشكل الأول على الشريحة الأولى يحتوي بالفعل على أرشيف ZIP بامتداد غير صحيح، استخدم [setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData) لتصحيح نوعه. يطبع المثال الامتداد الحالي ويحفظ نفس بايتات الأرشيف بامتداد `zip`.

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

## **تعيين صور الأيقونات والعناوين للكائنات المضمنة**

لتخصيص أيقونة كائن مضمّن، عيّن صورة من مجموعة صور العرض التقديمي عبر تنسيق الصورة الذي تُعيده [getSubstitutePictureFormat](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) وعين التسمية باستخدام [setSubstitutePictureTitle](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle). يستخدم المثال صورة PNG للشكل الأول على الشريحة الأولى ويستدعي [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon) مع `True` لعرض الأيقونة والعنوان.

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

## **منع تغيير حجم وإعادة وضع إطار كائن OLE**

عند تحديث PowerPoint لمعاينة كائن مرتبط، قد يتحرك الإطار أو يتغير حجمه. استدعِ [setUpdateAutomatic](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) مع `False` لطلب تحديثات يدوية لهذا الارتباط. يطبق المثال هذا الإعداد على الشكل الأول في الشريحة الأولى عندما يكون إطار OLE مرتبطًا.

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

## **استخراج الملفات المضمنة**

اقرأ [getEmbeddedFileData](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) لاستخراج البايتات الأصلية و[gitEmbeddedFileExtension](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) لتسمية الإخراج. يمسح هذا المثال الأشكال ذات المستوى العلوي على الشريحة الأولى، يتخطى الكائنات المرتبطة، ويكتب كل ملف مضمن إلى الدليل الحالي. يميز فهرس الشكل بين الملفات ذات الامتداد نفسه.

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

## **قائمة الكائنات OLE المضمنة والمرتبطة**

تُحدد طريقة [getObjectProgId](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getObjectProgId) نوع كائن OLE المرتبط بتطبيق معين. على سبيل المثال، يحدد `Word.Document.12` مستند Word. امتداد الملف المضمّن هو قيمة منفصلة. لا يمكن لـ ProgID وحده تأكيد تنسيق أو صحة البيانات المخزنة.

يمسح المثال كل شريحة في `sample.pptx` ويتبع [GroupShape.getShapes](https://reference.aspose.com/slides/python-java/aspose.slides/groupshape/#getShapes) إلى المجموعات المتداخلة. لكل [OleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/)، يُطبع رقم الشريحة و[اسم الشكل](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getName) و[isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink) وProgID الأصلي. يظهر ProgID غير المألوف كما هو مخزن. يترك ProgID الفارغ العمود الأخير فارغًا. يقرأ المثال البيانات الوصفية فقط، دون استخراج أو فتح أو تنشيط محتوى OLE.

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

## **الأسئلة المتكررة**

**ماذا يظهر عندما أقوم بتصدير كائن OLE إلى PDF أو صورة؟**

يعرض التصدير الأيقونة أو صورة المعاينة المرئية على الشريحة. للتحكم في مظهرها، اضبط معاينة مخصصة قبل التصدير. لتضمين الملف المضمّن كمرفق PDF، استدعِ [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/python-java/aspose.slides/pdfoptions/#setIncludeOleData) مع `True`. هذا الخيار معطَّل افتراضيًا. راجع [Preserve Embedded OLE Files as PDF Attachments](/slides/ar/python-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**كيف يمكنني منع التغييرات غير المقصودة على إطار OLE في PowerPoint؟**

طبق [قفل على مستوى الشكل](/slides/ar/python-java/applying-protection-to-presentation/) لتقييد الإجراءات مثل نقل الإطار أو تغيير حجمه.

**لماذا يتحرك الكائن Excel المرتبط أو يتغير حجمه عندما أفتح العرض التقديمي؟**

قد يقوم PowerPoint بتحديث المعاينة باستخدام أبعاد نطاق ورقة العمل المرتبطة. للحفاظ على الأبعاد ثابتة، اضبط الإطار ليتناسب مع النطاق أو قم بتحجيم النطاق إلى إطار ثابت وقدم معاينة مطابقة. راجع [Working Solution for Worksheet Resizing](/slides/ar/python-java/working-solution-for-worksheet-resizing/).

**هل يمكن لعرض PPTX تخزين مسار نسبي لكائن OLE مرتبط؟**

المسار النسبي متاح فقط في صيغ PPT القديمة. بالنسبة لـ PPTX، استخدم مسارًا كاملاً يمكن للمستلمين الوصول إليه أو ضع الملف داخل العرض التقديمي.