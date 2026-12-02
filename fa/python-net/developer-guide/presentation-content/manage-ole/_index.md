---
title: "مدیریت اشیاء OLE در ارائه‌ها با استفاده از Python"
linktitle: "مدیریت OLE"
type: docs
weight: 40
url: /fa/python-net/manage-ole/
keywords:
- "شیء OLE"
- "پیوند و جاسازی شیء"
- "افزودن OLE"
- "جاسازی OLE"
- "افزودن شیء"
- "جاسازی شیء"
- "افزودن فایل"
- "جاسازی فایل"
- "شیء پیوند شده"
- "فایل پیوند شده"
- "تغییر OLE"
- "نماد OLE"
- "عنوان OLE"
- "استخراج OLE"
- "استخراج شیء"
- "استخراج فایل"
- "پاورپوینت"
- "ارائه"
- "پایتون"
- "Aspose.Slides"
description: "فایل‌ها را جاسازی کنید، کتاب‌های کار Excel را پیوند دهید، پیش‌نمایش‌های OLE را به‌روز کنید و فایل‌های جاسازی‌شده را از ارائه‌های PowerPoint با Aspose.Slides برای Python از طریق .NET استخراج نمایید."
---
## **مقدمه**

Object Linking and Embedding (OLE) به یک اسلاید PowerPoint امکان می‌دهد شیئی را که در برنامه‌ای دیگر ساخته شده است، مانند نمودار از یک کتاب کار Excel، در خود نگه دارد. یک شیء جاسازی‌شده داده‌های خود را در ارائه ذخیره می‌کند. یک شیء پیوند شده به یک فایل خارجی ارجاع می‌دهد.

PowerPoint می‌تواند شیء را به‌صورت نماد نمایش دهد یا پیش‌نمایشی از محتویات آن نشان دهد. دوبار کلیک کردن روی شیء آن را برای ویرایش فعال می‌کند وقتی برنامهٔ مرتبط در دسترس باشد. [Aspose.Slides for Python via .NET](https://products.aspose.com/slides/python-net/) هر دو شیء جاسازی‌شده و پیوند شده را به عنوان یک [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/) نشان می‌دهد.

## **افزودن فریم‌های شیء OLE به اسلایدها**

برای جاسازی یک کتاب کار Excel با نمودار، بایت‌های کتاب کار و پسوند `xlsx` را به [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/) پاس دهید. پسوند نوع فایل را شناسایی می‌کند تا PowerPoint بتواند برنامهٔ مرتبط را انتخاب کند. در این مثال، [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) کتاب کار را بر روی اولین اسلاید قرار می‌دهد و اندازهٔ فریم را طوری تنظیم می‌کند که اسلاید را پوشش دهد.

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

### **افزودن فریم‌های شیء OLE پیوند شده**

بارگزاری پیوند شدهٔ [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) یک شناسهٔ کلاس OLE و مسیر فایل منبع را می‌گیرد. در اینجا، `Excel.Sheet.12` یک کتاب کار Excel را شناسایی می‌کند. مثال یک فریم 200 × 150 پوینت را 20 پوینت از لبه‌های بالا و چپ اولین اسلاید قرار می‌دهد. کتاب کار باید در مسیر ذخیره‌شده در دسترس باقی بماند تا PowerPoint بتواند آن را باز کند.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    workbook_path = str(Path("book.xlsx").resolve())
    slide.shapes.add_ole_object_frame(20, 20, 200, 150, "Excel.Sheet.12", workbook_path)

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **دسترسی به فریم‌های شیء OLE**

از [embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/embedded_data/) برای خواندن فایلی که در یک فریم OLE جاسازی‌شده ذخیره شده است استفاده کنید. این مثال اولین شکل را در اولین اسلاید بررسی می‌کند و هنگامی که دادهٔ جاسازی‌شده موجود باشد، پسوند فایل و تعداد بایت‌ها را چاپ می‌کند.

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

### **دسترسی به ویژگی‌های فریم شیء OLE پیوند شده**

برای یک فریم پیوند شده، [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/) مقدار `True` است و [link_path_long](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_long/) فایل منبع را شناسایی می‌کند. مثال مسیر ذخیره‌شده را برای اولین شکل در اولین اسلاید چاپ می‌کند. یک ارائهٔ PPT همچنین می‌تواند مسیر نسبی را در [link_path_relative](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_relative/) ذخیره کند، که مثال آن را هنگام موجود بودن چاپ می‌کند.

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

## **تغییر داده‌های شیء OLE**

{{% alert color="info" title="Note" %}}
این مثال از [Aspose.Cells for Python via .NET](https://docs.aspose.com/cells/python-net/) برای ویرایش کتاب کار جاسازی‌شده استفاده می‌کند.
{{% /alert %}}

مثال یک کتاب کار XLSX جاسازی‌شده را در اولین شکل اولین اسلاید انتظار دارد. کتاب کار را از حافظه باز می‌کند، یک برچسب و سه مقدار را در سلول‌های E1:E4 شیت اول می‌نویسد و کتاب کار را به‌صورت فرمت XLSX به حافظه ذخیره می‌کند. [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) داده‌های ذخیره‌شده در فریم را جایگزین می‌کند تا سلول‌های ویرایش‌شده هنگام باز شدن کتاب کار جاسازی‌شده در دسترس باشند.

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

## **جاسازی انواع دیگر فایل‌ها در اسلایدها**

همچنین می‌توانید اسناد HTML، فایل‌های PDF و بایگانی‌های ZIP را جاسازی کنید. این مثال از [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) برای قرار دادن یک سند HTML و یک بایگانی ZIP در فریم‌های جداگانه بر روی اولین اسلاید استفاده می‌کند. تنظیم [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) به `True` هر فایل را به‌صورت نماد نمایش می‌دهد که خواننده می‌تواند با دوبار کلیک آن را در برنامهٔ مرتبط باز کند.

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

## **تنظیم انواع فایل برای اشیاء جاسازی‌شده**

پسوند در [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/) قالب بایت‌های ارائه‌شده را توصیف می‌کند. اگر اولین شکل در اولین اسلاید قبلاً شامل یک بایگانی ZIP با پسوند نادرست باشد، از [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) برای اصلاح نوع آن استفاده کنید. مثال پسوند فعلی را چاپ می‌کند و بایت‌های همان بایگانی را با پسوند `zip` ذخیره می‌نماید.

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

## **تنظیم تصاویر نماد و عناوین برای اشیاء جاسازی‌شده**

برای سفارشی‌سازی نماد یک شیء جاسازی‌شده، تصویری از مجموعهٔ تصاویری ارائه به [substitute_picture_format](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_format/) اختصاص دهید و عنوان را با [substitute_picture_title](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_title/) تنظیم کنید. مثال از یک تصویر PNG برای اولین شکل در اولین اسلاید استفاده می‌کند و [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) را فعال می‌سازد تا نماد و عنوان نمایش داده شوند.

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

## **جلوگیری از تغییر اندازه و مکان فریم شیء OLE**

وقتی PowerPoint پیش‌نمایش یک شیء پیوند شده را تازه می‌کند، فریم ممکن است جابه‌جا شود یا اندازه‌اش تغییر کند. [update_automatic](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/update_automatic/) را به `False` تنظیم کنید تا به‌روزرسانی‌های دستی برای آن پیوند درخواست شود. مثال این تنظیم را بر روی اولین شکل در اولین اسلاید اعمال می‌کند وقتی که یک فریم OLE پیوند شده باشد.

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

## **استخراج فایل‌های جاسازی‌شده**

با خواندن [embedded_file_data](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_data/) بایت‌های اصلی را استخراج کنید و با [embedded_file_extension](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_extension/) نام خروجی را تعیین کنید. این مثال اشکال سطح بالای اولین اسلاید را اسکن می‌کند، اشیاء پیوند شده را عبور می‌دهد و هر فایل جاسازی‌شده را در پوشهٔ جاری می‌نویسد. شاخص شکل فایل‌های با پسوند یکسان را متمایز می‌کند.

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

## **فهرست اشیاء OLE جاسازی‌شده و پیوند شده**

ویژگی [object_prog_id](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/object_prog_id/) نوع شیء OLE مرتبط با یک برنامه را شناسایی می‌کند. برای مثال، `Word.Document.12` یک سند Word را شناسایی می‌کند. پسوند فایل جاسازی‌شده مقدار جداگانه‌ای است. صرفاً ProgID نمی‌تواند قالب یا صحت دادهٔ ذخیره‌شده را تأیید کند.

مثال هر اسلاید در `sample.pptx` را اسکن می‌کند و با استفاده از [GroupShape.shapes](https://reference.aspose.com/slides/python-net/aspose.slides/groupshape/shapes/) به گروه‌های تو در تو می‌پردازد. برای هر [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/) شمارهٔ اسلاید، [نام شکل](https://reference.aspose.com/slides/python-net/aspose.slides/shape/name/)، [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/) و ProgID اصلی را چاپ می‌کند. یک ProgID نا‌آشنا به همان شکل ذخیره می‌شود. یک ProgID خالی ستون آخر را خالی می‌گذارد. مثال فقط متاداده‌ها را می‌خواند، بدون استخراج، باز کردن یا فعال‌سازی محتویات OLE.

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

## **سوالات متداول**

**چه چیزی هنگام صادرات یک شیء OLE به PDF یا تصویر ظاهر می‌شود؟**

صادر کردن نماد یا تصویر پیش‌نمایش قابل مشاهده بر روی اسلاید را نشان می‌دهد. برای کنترل ظاهر آن، پیش‌نمایشی سفارشی پیش از صادرات تنظیم کنید. برای گنجاندن فایل جاسازی‌شده به‌عنوان پیوست PDF، [PdfOptions.include_ole_data](https://reference.aspose.com/slides/python-net/aspose.slides.export/pdfoptions/include_ole_data/) را فعال کنید. این گزینه به‌طور پیش‌فرض غیرفعال است. برای جزئیات بیشتر به [Preserve Embedded OLE Files as PDF Attachments](/slides/fa/python-net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments) مراجعه کنید.

**چگونه می‌توانم از تغییرات تصادفی فریم OLE در PowerPoint جلوگیری کنم؟**

برای محدود کردن اقداماتی مانند جابه‌جایی یا تغییر اندازه فریم، [shape-level locks](/slides/fa/python-net/applying-protection-to-presentation/) را اعمال کنید.

**چرا یک شیء Excel پیوند شده هنگام باز کردن ارائه جابه‌جا یا اندازه‌اش تغییر می‌کند؟**

PowerPoint ممکن است پیش‌نمایش را با استفاده از ابعاد بازهٔ کاربرگ پیوند شده تازه کند. برای حفظ سازگاری ابعاد، فریم را با بازه متناسب کنید یا بازه را به یک فریم ثابت مقیاس دهید و پیش‌نمایش مطابقت‌شده‌ای فراهم کنید. برای اطلاعات بیشتر به [Working Solution for Worksheet Resizing](/slides/fa/python-net/working-solution-for-worksheet-resizing/) مراجعه کنید.

**آیا یک ارائه PPTX می‌تواند مسیر نسبی برای یک شیء OLE پیوند شده ذخیره کند؟**

مسیر نسبی فقط در قالب قدیمی PPT در دسترس است. برای PPTX، از مسیر کامل استفاده کنید که دریافت‌کنندگان بتوانند به آن دسترسی داشته باشند یا فایل را در ارائه جاسازی کنید.