---
title: إدارة كائنات OLE في العروض التقديمية باستخدام Python
linktitle: إدارة OLE
type: docs
weight: 40
url: /ar/python-net/manage-ole/
keywords:
- كائن OLE
- ربط وتضمين الكائنات
- إضافة OLE
- تضمين OLE
- إضافة كائن
- تضمين كائن
- إضافة ملف
- تضمين ملف
- كائن مرتبط
- ملف مرتبط
- تعديل OLE
- أيقونة OLE
- عنوان OLE
- استخراج OLE
- استخراج كائن
- استخراج ملف
- PowerPoint
- عرض تقديمي
- Python
- Aspose.Slides
description: "تضمين الملفات، ربط مصنفات Excel، تحديث معاينات OLE، واستخراج الملفات المضمنة من عروض PowerPoint التقديمية باستخدام Aspose.Slides للـ Python عبر .NET."
---
## **المقدمة**

Object Linking and Embedding (OLE) يتيح لشفرة PowerPoint أن تحتوي على كائن تم إنشاؤه في تطبيق آخر، مثل مخطط من مصنف Excel. الكائن المضمن يخزن بياناته في العرض التقديمي. الكائن المرتبط يشير إلى ملف خارجي.

يمكن لـ PowerPoint عرض الكائن كأيقونة أو إظهار معاينة لمحتوياته. النقر المزدوج على الكائن يُفعّله للتعديل عندما يكون التطبيق المرتبط متاحًا. يمثّل [Aspose.Slides for Python via .NET](https://products.aspose.com/slides/python-net/) كلًا من الكائنات المضمنة والمرتبطة كـ [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/).

## **إضافة إطارات كائن OLE إلى الشرائح**

لإدراج مصنف Excel يحتوي على مخطط، مرّر بايتات المصنف والامتداد `xlsx` إلى [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/). يحدد الامتداد نوع الملف بحيث يمكن لـ PowerPoint اختيار التطبيق المرتبط. في هذا المثال، تقوم [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) بوضع المصنف على الشريحة الأولى وتحديد حجم الإطار لتغطية الشريحة.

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

### **إضافة إطارات كائن OLE المرتبطة**

الإصدار المرتبط من [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) يأخذ معرف فئة OLE ومسار ملف المصدر. هنا، يحدد `Excel.Sheet.12` مصنف Excel. يضع المثال إطارًا بحجم 200 × 150 نقطة على بعد 20 نقطة من الحواف العلوية واليسرى للشريحة الأولى. يجب أن يبقى المصنف متاحًا في المسار المخزن حتى يتمكن PowerPoint من فتحه.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    workbook_path = str(Path("book.xlsx").resolve())
    slide.shapes.add_ole_object_frame(20, 20, 200, 150, "Excel.Sheet.12", workbook_path)

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **الوصول إلى إطارات كائن OLE**

استخدم [embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/embedded_data/) لقراءة الملف المخزن في إطار OLE مضمّن. يقوم هذا المثال بفحص الشكل الأول على الشريحة الأولى ويطبع امتداد الملف وعدد البايتات عندما تكون البيانات المضمّنة متاحة.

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

### **الوصول إلى خصائص إطار كائن OLE المرتبط**

بالنسبة لإطار مرتبط، تكون [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/) `True` و[link_path_long](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_long/) تحدد ملف المصدر. يطبع المثال المسار المخزن للشكل الأول على الشريحة الأولى. يمكن للعرض التقديمي PPT أيضًا تخزين مسار نسبي في [link_path_relative](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_relative/)، والذي يطبع المثال عندما يكون متاحًا.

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

## **تغيير بيانات كائن OLE**

{{% alert color="info" title="Note" %}}
يستخدم هذا المثال [Aspose.Cells for Python via .NET](https://docs.aspose.com/cells/python-net/) لتحرير المصنف المضمّن.
{{% /alert %}}

يتوقع المثال وجود مصنف XLSX مضمّن في الشكل الأول على الشريحة الأولى. يفتح المصنف من الذاكرة، يكتب تسمية وثلاث قيم في الخلايا E1:E4 في الورقة الأولى، ويحفظ المصنف مرة أخرى في الذاكرة بصيغة XLSX. تقوم [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) باستبدال البيانات المخزنة في الإطار بحيث تكون الخلايا التي تم تعديلها متاحة عند فتح المصنف المضمّن.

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

## **إدراج أنواع ملفات أخرى في الشرائح**

يمكنك أيضًا إدراج مستندات HTML وملفات PDF وأرشيفات ZIP. يستخدم هذا المثال [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) لوضع مستند HTML وأرشيف ZIP في إطارات منفصلة على الشريحة الأولى. ضبط [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) إلى `True` يعرض كل ملف كأيقونة يمكن للقارئ النقر مزدوجًا عليها لفتحها في تطبيق مرتبط.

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

## **تعيين أنواع الملفات للكائنات المضمّنة**

يصف الامتداد في [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/) تنسيق البايتات المقدمة. إذا كان الشكل الأول على الشريحة الأولى يحتوي بالفعل على أرشيف ZIP بامتداد غير صحيح، استخدم [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) لتصحيح نوعه. يطبع المثال الامتداد الحالي ويحفظ نفس بايتات الأرشيف بامتداد `zip`.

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

## **تعيين صور الأيقونات والعناوين للكائنات المضمّنة**

لتخصيص الأيقونة لكائن مضمّن، عيّن صورة من مجموعة صور العرض التقديمي إلى [substitute_picture_format](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_format/) واضبط التسمية التوضيحية باستخدام [substitute_picture_title](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_title/). يستخدم المثال صورة PNG للشكل الأول على الشريحة الأولى ويفعل [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) لعرض الأيقونة والعنوان.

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

## **منع إطار كائن OLE من تغيير الحجم وإعادة الموضع**

عند تحديث PowerPoint لمعاينة كائن مرتبط، قد يتحرك الإطار أو يتغير حجمه. اضبط [update_automatic](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/update_automatic/) إلى `False` لطلب تحديثات يدوية لهذا الارتباط. يطبق المثال هذا الإعداد على الشكل الأول على الشريحة الأولى عندما يكون إطار OLE مرتبط.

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

## **استخراج الملفات المضمّنة**

اقرأ [embedded_file_data](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_data/) لاستخراج البايتات الأصلية و[embedded_file_extension](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_extension/) لتسمية الإخراج. يقوم هذا المثال بمسح الأشكال ذات المستوى الأعلى على الشريحة الأولى، يتجنب الكائنات المرتبطة، ويكتب كل ملف مضمّن إلى الدليل الحالي. يميز مؤشر الشكل الملفات التي لها نفس الامتداد.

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

## **قائمة الكائنات OLE المضمّنة والمرتبطة**

تُحدِّد خاصية [object_prog_id](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/object_prog_id/) نوع كائن OLE المرتبط بتطبيق. على سبيل المثال، يحدد `Word.Document.12` مستند Word. امتداد الملف المضمّن قيمة منفصلة. لا يمكن لـ ProgID وحده تأكيد تنسيق أو صلاحية البيانات المخزنة.

يُجري المثال مسحًا لكل شريحة في `sample.pptx` ويتبع [GroupShape.shapes](https://reference.aspose.com/slides/python-net/aspose.slides/groupshape/shapes/) إلى المجموعات المتداخلة. لكل [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/)، يطبع رقم الشريحة، [shape name](https://reference.aspose.com/slides/python-net/aspose.slides/shape/name/)، [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/)، وProgID الأصلي. يظهر ProgID غير المألوف كما هو مخزن. يترك ProgID الفارغ العمود الأخير فارغًا. يقرأ المثال البيانات الوصفية فقط، دون استخراج أو فتح أو تنشيط محتوى OLE.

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

## **الأسئلة المتكررة**

**ماذا يظهر عندما أقوم بتصدير كائن OLE إلى PDF أو صورة؟**

يعرض التصدير الأيقونة أو صورة المعاينة الظاهرة على الشريحة. للتحكم في مظهرها، قم بتعيين معاينة مخصصة قبل التصدير. لتضمين الملف المضمّن كمرفق PDF، فعل [PdfOptions.include_ole_data](https://reference.aspose.com/slides/python-net/aspose.slides.export/pdfoptions/include_ole_data/). هذا الخيار معطل بشكل افتراضي. راجع [حفظ ملفات OLE المضمّنة كمرفقات PDF](/slides/ar/python-net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**كيف يمكنني منع التغييرات غير المقصودة لإطار OLE في PowerPoint؟**

طبق [أقفال مستوى الشكل](/slides/ar/python-net/applying-protection-to-presentation/) لتقييد الإجراءات مثل نقل الإطار أو تغيير حجمه.

**لماذا يتحرك كائن Excel المرتبط أو يتغير حجمه عندما أفتح العرض التقديمي؟**

قد يقوم PowerPoint بتحديث المعاينة باستخدام أبعاد نطاق ورقة العمل المرتبطة. للحفاظ على الأبعاد ثابتة، ضبط الإطار ليتناسب مع النطاق أو تحجيم النطاق إلى إطار ثابت وتوفير معاينة مطابقة. راجع [حل عملي لإعادة ضبط حجم ورقة العمل](/slides/ar/python-net/working-solution-for-worksheet-resizing/).

**هل يمكن للعرض التقديمي PPTX تخزين مسار نسبي لكائن OLE مرتبط؟**

المسار النسبي متاح فقط في تنسيق PPT القديم. بالنسبة لـ PPTX، استخدم مسارًا كاملاً يمكن للمستلمين الوصول إليه أو قم بدمج الملف في العرض التقديمي.