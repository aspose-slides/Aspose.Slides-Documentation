---
title: مدیریت اشیاء OLE در ارائه‌ها با پایتون
linktitle: مدیریت OLE
type: docs
weight: 40
url: /fa/python-java/manage-ole/
keywords:
- شیء OLE
- پیوند و جاسازی اشیاء
- افزودن OLE
- جاسازی OLE
- افزودن شیء
- جاسازی شیء
- افزودن فایل
- جاسازی فایل
- شیء پیوندی
- فایل پیوندی
- تغییر OLE
- نماد OLE
- عنوان OLE
- استخراج OLE
- استخراج شیء
- استخراج فایل
- PowerPoint
- ارائه
- Python
- Java
- Aspose.Slides
description: "فایل‌ها را جاسازی کنید، کتاب‌های کار Excel را پیوند دهید، پیش‌نمایش‌های OLE را به‌روز کنید و فایل‌های جاسازی‌شده را از ارائه‌های PowerPoint با Aspose.Slides برای پایتون از طریق جاوا استخراج کنید."
---
## **مقدمه**

ارتباط و جاسازی شیء (OLE) به یک اسلاید PowerPoint اجازه می‌دهد شیئی که در برنامه‌ای دیگر ایجاد شده است، مانند نمودار از یک کتاب کار Excel، را در خود داشته باشد. یک شیء جاسازی‌شده داده‌های خود را در ارائه ذخیره می‌کند. یک شیء پیوندی به یک فایل خارجی اشاره می‌کند.

PowerPoint می‌تواند شیء را به‌صورت یک نماد نمایش دهد یا پیش‌نمایشی از محتویات آن نشان دهد. دو بار کلیک کردن روی شیء آن را برای ویرایش فعال می‌کند هنگامی که برنامه مرتبط در دسترس باشد. [Aspose.Slides برای Python از طریق Java](https://products.aspose.com/slides/python-java/) هر دو شیء جاسازی‌شده و پیوندی را به عنوان یک [قاب‌شیءOLE](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/) نمایش می‌دهد.

## **افزودن قاب‌های شیء OLE به اسلایدها**

برای جاسازی یک دفتر کار Excel همراه با یک نمودار، بایت‌های دفتر کار و پسوند `xlsx` را به [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/) منتقل کنید. پسوند نوع فایل را شناسایی می‌کند تا PowerPoint بتواند برنامه مرتبط را انتخاب کند. در این مثال، [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) دفتر کار را بر روی اولین اسلاید قرار می‌دهد و اندازه قاب را به‌گونه‌ای تنظیم می‌کند که اسلاید را پوشش دهد.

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

### **افزودن قاب‌های شیء OLE پیوندی**

بارگذاری پیوندی [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) یک شناسه کلاس OLE و مسیر فایل منبع را می‌گیرد. در اینجا، `Excel.Sheet.12` یک دفتر کار Excel را شناسایی می‌کند. مثال یک قاب 200 × 150‑نقطه‌ای را 20 نقطه از لبه‌های بالا و چپ اولین اسلاید قرار می‌دهد. دفتر کار باید در مسیر ذخیره‌شده قابل دسترس بماند تا PowerPoint بتواند آن را باز کند.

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

## **دسترسی به قاب‌های شیء OLE**

از [getEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getEmbeddedData) برای خواندن فایل ذخیره‌شده در یک قاب OLE جاسازی‌شده استفاده کنید. این مثال اولین شکل را در اولین اسلاید بررسی می‌کند و پسوند فایل و تعداد بایت‌ها را وقتی داده‌های جاسازی‌شده موجود باشد چاپ می‌کند.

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

### **دسترسی به ویژگی‌های قاب شیء OLE پیوندی**

برای یک قاب پیوندی، [isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink) مقدار true برمی‌گرداند و [getLinkPathLong](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathLong) مسیر منبع را شناسایی می‌کند. مثال مسیر ذخیره‌شده را برای اولین شکل در اولین اسلاید چاپ می‌کند. یک ارائه PPT می‌تواند مسیر نسبی را نیز ذخیره کند، که مثال آن را با [getLinkPathRelative](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathRelative) می‌خواند و وقتی موجود باشد چاپ می‌کند.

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

## **تغییر داده‌های شیء OLE**

{{% alert color="info" title="Note" %}}
این مثال از [Aspose.Cells برای Python از طریق Java](https://docs.aspose.com/cells/python-java/) برای ویرایش دفتر کار جاسازی‌شده استفاده می‌کند.
{{% /alert %}}

مثال انتظار دارد یک دفتر کار XLSX جاسازی‌شده در اولین شکل اولین اسلاید وجود داشته باشد. این دفتر کار را از حافظه باز می‌کند، یک برچسب و سه مقدار را در سلول‌های E1:E4 شیت اول می‌نویسد و دفتر کار را دوباره به حافظه به فرمت XLSX ذخیره می‌کند. [setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData) داده‌های ذخیره‌شده در قاب را جایگزین می‌کند تا سلول‌های ویرایش‌شده هنگام باز کردن دفتر کار جاسازی‌شده در دسترس باشند.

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

## **جاسازی انواع دیگر فایل در اسلایدها**

شما می‌توانید اسناد HTML، PDFها و آرشیوهای ZIP را نیز جاسازی کنید. این مثال از [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) برای قرار دادن یک سند HTML و یک آرشیو ZIP در قاب‌های جداگانه در اولین اسلاید استفاده می‌کند. فراخوانی [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon) با مقدار `True` هر فایل را به‌صورت یک نماد نمایش می‌دهد که خواننده می‌تواند دو بار کلیک کند تا در برنامه مرتبط باز شود.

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

## **تنظیم انواع فایل برای اشیاء جاسازی‌شده**

پسوند در [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/) قالب بایت‌های ارائه‌شده را توصیف می‌کند. اگر اولین شکل در اولین اسلاید قبلاً یک آرشیو ZIP با پسوند نادرست داشته باشد، از [setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData) برای اصلاح نوع آن استفاده کنید. مثال پسوند فعلی را چاپ می‌کند و همان بایت‌های آرشیو را با پسوند `zip` ذخیره می‌نماید.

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

## **تنظیم تصاویر آیکون و عناوین برای اشیاء جاسازی‌شده**

برای سفارشی‌سازی نماد یک شیء جاسازی‌شده، یک تصویر از مجموعه تصاویر ارائه از طریق فرمت تصویر بازگردانده‌شده توسط [getSubstitutePictureFormat](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) اختصاص دهید و عنوان را با [setSubstitutePictureTitle](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle) تنظیم کنید. مثال از یک تصویر PNG برای اولین شکل اولین اسلاید استفاده می‌کند و با فراخوانی [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon) با مقدار `True` نماد و عنوان را نمایش می‌دهد.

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

## **جلوگیری از تغییر اندازه و جابجایی قاب شیء OLE**

زمانی که PowerPoint پیش‌نمایش یک شیء پیوندی را تازه می‌کند، قاب می‌تواند حرکت کند یا اندازه‌اش تغییر یابد. با فراخوانی [setUpdateAutomatic](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) با مقدار `False` درخواست به‌روزرسانی‌های دستی برای آن لینک کنید. مثال این تنظیم را برای اولین شکل در اولین اسلاید اعمال می‌کند وقتی که یک قاب OLE پیوندی باشد.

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

## **استخراج فایل‌های جاسازی‌شده**

از [getEmbeddedFileData](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) برای استخراج بایت‌های اصلی و از [getEmbeddedFileExtension](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) برای نام‌گذاری خروجی استفاده کنید. این مثال شکل‌های سطح بالای اولین اسلاید را اسکن می‌کند، اشیاء پیوندی را نادیده می‌گیرد و هر فایل جاسازی‌شده را در پوشهٔ جاری می‌نویسد. اندیس شکل، فایل‌های دارای همان پسوند را متمایز می‌کند.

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

## **فهرست اشیاء OLE جاسازی‌شده و پیوندی**

متد [getObjectProgId](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getObjectProgId) نوع شیء OLE مرتبط با یک برنامه را شناسایی می‌کند. برای مثال، `Word.Document.12` یک سند Word را مشخص می‌کند. پسوند فایل جاسازی‌شده مقدار جداگانه‌ای است. تنها ProgID نمی‌تواند قالب یا اعتبار داده‌های ذخیره‌شده را تأیید کند.

مثال هر اسلاید در `sample.pptx` را اسکن می‌کند و با استفاده از [GroupShape.getShapes](https://reference.aspose.com/slides/python-java/aspose.slides/groupshape/#getShapes) به گروه‌های تو در تو می‌رسد. برای هر [OleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/) شماره اسلاید، [shape name](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getName)، [isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink) و ProgID اصلی را چاپ می‌کند. یک ProgID ناآشنا همان‌گونه که ذخیره شده ظاهر می‌شود. یک ProgID خالی ستون آخر را خالی می‌گذارد. مثال تنها متادیتا را می‌خواند، بدون استخراج، باز کردن یا فعال‌سازی محتوای OLE.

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

## **پرسش‌های متداول**

**چه چیزی هنگام صادرات یک شیء OLE به PDF یا تصویر نمایش داده می‌شود؟**  
خروجی نماد یا تصویر پیش‌نمایشی که در اسلاید قابل مشاهده است را نشان می‌دهد. برای کنترل ظاهر آن، پیش‌نمایش سفارشی را قبل از صادرات تنظیم کنید. برای شامل کردن فایل جاسازی‌شده به‌عنوان پیوست PDF، [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/python-java/aspose.slides/pdfoptions/#setIncludeOleData) را با مقدار `True` فراخوانی کنید. این گزینه به‌صورت پیش‌فرض غیرفعال است. برای جزئیات بیشتر به [Preserve Embedded OLE Files as PDF Attachments](/slides/fa/python-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments) مراجعه کنید.

**چگونه می‌توان از تغییرات ناخواسته در یک قاب OLE در PowerPoint جلوگیری کرد؟**  
[shape-level locks](/slides/fa/python-java/applying-protection-to-presentation/) را اعمال کنید تا اقداماتی مانند جابجایی یا تغییر اندازهٔ قاب محدود شوند.

**چرا یک شیء Excel پیوندی هنگام باز کردن ارائه حرکت می‌کند یا اندازه‌اش تغییر می‌یابد؟**  
PowerPoint ممکن است پیش‌نمایش را با استفاده از ابعاد محدودهٔ کاربرگ پیوندی تازه کند. برای حفظ سازگاری ابعاد، قاب را به محدوده بسط دهید یا محدوده را به یک قاب ثابت مقیاس کنید و پیش‌نمایش متطابقی فراهم کنید. برای راه‌حل کامل به [Working Solution for Worksheet Resizing](/slides/fa/python-java/working-solution-for-worksheet-resizing/) نگاه کنید.

**آیا یک ارائه PPTX می‌تواند مسیر نسبی برای یک شیء OLE پیوندی ذخیره کند؟**  
مسیر نسبی فقط در قالب قدیمی PPT در دسترس است. برای PPTX باید از مسیر کامل استفاده کنید که دریافت‌کنندگان بتوانند به آن دسترسی داشته باشند یا فایل را در ارائه جاسازی کنید.