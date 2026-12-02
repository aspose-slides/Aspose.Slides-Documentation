---
title: مدیریت اشیاء OLE در ارائه‌ها در .NET
linktitle: مدیریت OLE
type: docs
weight: 40
url: /fa/net/manage-ole/
keywords:
- شی OLE
- اتصال و جاسازی شی
- افزودن OLE
- جاسازی OLE
- افزودن شی
- جاسازی شی
- افزودن فایل
- جاسازی فایل
- شی پیوست‌شده
- فایل پیوست‌شده
- تغییر OLE
- نماد OLE
- عنوان OLE
- استخراج OLE
- استخراج شی
- استخراج فایل
- PowerPoint
- ارائه
- .NET
- C#
- Aspose.Slides
description: "فایل‌ها را جاسازی کنید، کتاب‌کارهای Excel را پیوند دهید، پیش‌نمایش‌های OLE را به‌روزرسانی کنید و فایل‌های جاسازی‌شده را از ارائه‌های PowerPoint با Aspose.Slides برای .NET استخراج کنید."
---
## **مقدمه**

Object Linking and Embedding (OLE) به اسلاید PowerPoint اجازه می‌دهد شیئی ایجاد شده در برنامه‌ای دیگر، مانند نمودار از یک کتاب‌کار Excel، را شامل شود. یک شی جاسازی‌شده داده‌های خود را در ارائه ذخیره می‌کند. یک شی پیوست‌شده به یک فایل خارجی ارجاع می‌دهد.

PowerPoint می‌تواند شی را به‌صورت نماد نمایش دهد یا پیش‌نمایش محتویات آن را نشان دهد. دوبار کلیک کردن روی شی آن را برای ویرایش فعال می‌کند هنگامی که برنامه مرتبط در دسترس باشد. [Aspose.Slides for .NET](https://products.aspose.com/slides/net/) شی‌های جاسازی‌شده و پیوست‌شده را به‌صورت [OleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/oleobjectframe/) نمایش می‌دهد.

## **افزودن قاب‌های شی OLE به اسلایدها**

برای جاسازی یک کتاب‌کار Excel با نمودار، بایت‌های کتاب‌کار و پسوند `xlsx` را به [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/) پاس می‌دهید. پسوند نوع فایل را شناسایی می‌کند تا PowerPoint برنامه مرتبط را انتخاب کند. در این مثال، [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) کتاب‌کار را بر روی اولین اسلاید قرار داده و قاب را به‌گونه‌ای اندازه می‌دهد که اسلاید را پوشش دهد.

```csharp
using System.IO;
using Aspose.Slides;
using Aspose.Slides.DOM.Ole;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];
var slideSize = presentation.SlideSize.Size;

var bytes = File.ReadAllBytes("book.xlsx");
var data = new OleEmbeddedDataInfo(bytes, "xlsx");
slide.Shapes.AddOleObjectFrame(0, 0, slideSize.Width, slideSize.Height, data);

presentation.Save("output.pptx", SaveFormat.Pptx);
```

### **افزودن قاب‌های شی OLE پیونددهی شده**

بارگذاری پیوندی [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) یک شناسه کلاس OLE و مسیر فایل منبع را می‌گیرد. در اینجا، `Excel.Sheet.12` یک کتاب‌کار Excel را شناسایی می‌کند. مثال قاب 200 × 150‑نقطه‌ای را 20 نقطه از لبه‌های بالا و چپ اولین اسلاید قرار می‌دهد. کتاب‌کار باید در مسیر ذخیره‌شده در دسترس باشد تا PowerPoint بتواند آن را باز کند.

```csharp
using System.IO;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var workbookPath = Path.GetFullPath("book.xlsx");
slide.Shapes.AddOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", workbookPath);

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **دسترسی به قاب‌های شی OLE**

از [EmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/embeddeddata/) برای خواندن فایلی که در یک قاب OLE جاسازی‌شده ذخیره شده استفاده کنید. این مثال اولین شکل در اولین اسلاید را بررسی می‌کند و پس از دسترس بودن داده‌های جاسازی‌شده، پسوند فایل و تعداد بایت‌ها را چاپ می‌کند.

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not an embedded OLE object.");
    return;
}

var data = frame.EmbeddedData;
if (data?.EmbeddedFileData is not { Length: > 0 } bytes)
{
    Console.WriteLine("The frame contains no embedded file data.");
    return;
}

Console.WriteLine($"Embedded file extension: {data.EmbeddedFileExtension}, size: {bytes.Length} bytes.");
```

### **دسترسی به ویژگی‌های قاب شی OLE پیونددهی شده**

برای یک قاب پیونددهی‌شده، مقدار [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) برابر true است و [LinkPathLong](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathlong/) مسیر منبع را مشخص می‌کند. مثال مسیر ذخیره‌شده را برای اولین شکل در اولین اسلاید نمایش می‌دهد. یک ارائه PPT می‌تواند مسیر نسبی را در [LinkPathRelative](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathrelative/) ذخیره کند که مثال در صورت موجود بودن آن را چاپ می‌کند.

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("sample.ppt");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || !frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not a linked OLE object.");
    return;
}

Console.WriteLine($"Linked file: {frame.LinkPathLong}");
if (!string.IsNullOrEmpty(frame.LinkPathRelative))
{
    Console.WriteLine($"Relative path: {frame.LinkPathRelative}");
}
```

## **تغییر داده‌های شی OLE**

{{% alert color="info" title="Note" %}}
این مثال از [Aspose.Cells for .NET](https://docs.aspose.com/cells/net/) برای ویرایش کتاب‌کار جاسازی‌شده استفاده می‌کند.
{{% /alert %}}

مثال انتظار دارد یک کتاب‌کار XLSX جاسازی‌شده در اولین شکل اولین اسلاید وجود داشته باشد. این کتاب‌کار را از حافظه باز می‌کند، برچسب و سه مقدار را در سلول‌های E1:E4 شیت اول می‌نویسد و کتاب‌کار را دوباره به‌صورت فرمت XLSX در حافظه ذخیره می‌کند. [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) داده‌های ذخیره‌شده در قاب را جایگزین می‌کند تا سلول‌های ویرایش‌شده هنگام باز کردن کتاب‌کار جاسازی‌شده در دسترس باشند.

```csharp
using System;
using System.IO;
using Aspose.Slides;
using Aspose.Slides.DOM.Ole;
using Aspose.Slides.Export;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not an embedded OLE object.");
    return;
}

var data = frame.EmbeddedData;
if (data?.EmbeddedFileData is not { Length: > 0 } bytes)
{
    Console.WriteLine("The frame contains no embedded file data.");
    return;
}

if (!string.Equals(data.EmbeddedFileExtension?.TrimStart('.'), "xlsx", StringComparison.OrdinalIgnoreCase))
{
    Console.WriteLine("The embedded file is not an XLSX workbook.");
    return;
}

using var input = new MemoryStream(bytes);
using var workbook = new Aspose.Cells.Workbook(input);
var cells = workbook.Worksheets[0].Cells;
cells["E1"].PutValue("E");
cells["E2"].PutValue(12);
cells["E3"].PutValue(14);
cells["E4"].PutValue(15);

using var output = new MemoryStream();
workbook.Save(output, Aspose.Cells.SaveFormat.Xlsx);
var updatedBytes = output.ToArray();
var updatedData = new OleEmbeddedDataInfo(updatedBytes, "xlsx");
frame.SetEmbeddedData(updatedData);

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **جاسازی انواع دیگر فایل‌ها در اسلایدها**

شما می‌توانید اسناد HTML، PDF و آرشیوهای ZIP را نیز جاسازی کنید. این مثال از [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) برای قرار دادن یک سند HTML و یک آرشیو ZIP در قاب‌های جداگانه بر روی اولین اسلاید استفاده می‌کند. تنظیم [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) به `true` هر فایل را به‌صورت نماد نمایش می‌دهد که خواننده می‌تواند با دوبار کلیک آن را در برنامه مرتبط باز کند.

```csharp
using System.IO;
using Aspose.Slides;
using Aspose.Slides.DOM.Ole;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var htmlBytes = File.ReadAllBytes("sample.html");
var htmlData = new OleEmbeddedDataInfo(htmlBytes, "html");
var htmlFrame = slide.Shapes.AddOleObjectFrame(150, 120, 50, 50, htmlData);
htmlFrame.IsObjectIcon = true;

var zipBytes = File.ReadAllBytes("sample.zip");
var zipData = new OleEmbeddedDataInfo(zipBytes, "zip");
var zipFrame = slide.Shapes.AddOleObjectFrame(150, 220, 50, 50, zipData);
zipFrame.IsObjectIcon = true;

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **تنظیم نوع فایل برای اشیاء جاسازی‌شده**

پسوند در [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/) قالب بایت‌های ارائه‌شده را توصیف می‌کند. اگر اولین شکل در اولین اسلاید قبلاً یک آرشیو ZIP با پسوند نادرست داشته باشد، از [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) برای اصلاح نوع آن استفاده کنید. مثال پسوند فعلی را چاپ می‌کند و همان بایت‌های آرشیو را با پسوند `zip` ذخیره می‌نماید.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.DOM.Ole;
using Aspose.Slides.Export;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not an embedded OLE object.");
    return;
}

var data = frame.EmbeddedData;
if (data?.EmbeddedFileData is not { Length: > 0 } bytes)
{
    Console.WriteLine("The frame contains no embedded file data.");
    return;
}

Console.WriteLine($"Current embedded file extension: {data.EmbeddedFileExtension}");
var archiveData = new OleEmbeddedDataInfo(bytes, "zip");
frame.SetEmbeddedData(archiveData);

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **تنظیم تصاویر نماد و عناوین برای اشیاء جاسازی‌شده**

برای سفارشی‌سازی نماد یک شی جاسازی‌شده، یک تصویر از مجموعه تصاویر ارائه به [SubstitutePictureFormat](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepictureformat/) اختصاص داده و عنوان را با [SubstitutePictureTitle](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepicturetitle/) تنظیم کنید. مثال از یک تصویر PNG برای اولین شکل اولین اسلاید استفاده می‌کند و [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) را فعال می‌سازد تا نماد و عنوان نمایش داده شوند.

```csharp
using System;
using System.IO;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not an embedded OLE object.");
    return;
}

var imageBytes = File.ReadAllBytes("image.png");
var iconImage = presentation.Images.AddImage(imageBytes);
frame.IsObjectIcon = true;
frame.SubstitutePictureFormat.Picture.Image = iconImage;
frame.SubstitutePictureTitle = "Embedded workbook";

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **پیشگیری از تغییر اندازه و جابجایی قاب شی OLE**

زمانی که PowerPoint پیش‌نمایش یک شی پیوست‌شده را تازه می‌کند، قاب می‌تواند جابه‌جا یا اندازه‌اش تغییر کند. تنظیم [UpdateAutomatic](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/updateautomatic/) به `false` برای آن لینک درخواست به‌روزرسانی دستی می‌کند. مثال این تنظیم را برای اولین شکل در اولین اسلاید که یک قاب OLE پیوست‌شده است اعمال می‌کند.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || !frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not a linked OLE object.");
    return;
}

frame.UpdateAutomatic = false;

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **استخراج فایل‌های جاسازی‌شده**

از [EmbeddedFileData](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfiledata/) برای استخراج بایت‌های اصلی و از [EmbeddedFileExtension](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfileextension/) برای نام‌گذاری خروجی استفاده کنید. این مثال شکل‌های سطح بالای اولین اسلاید را اسکن می‌کند، اشیاء پیوست‌شده را نادیده می‌گیرد و هر فایل جاسازی‌شده را در پوشه فعلی می‌نویسد. شاخص شکل فایل‌های با همان پسوند را متمایز می‌کند.

```csharp
using System;
using System.IO;
using Aspose.Slides;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

var extracted = 0;
for (var index = 0; index < shapes.Count; index++)
{
    if (shapes[index] is not IOleObjectFrame frame || frame.IsObjectLink)
        continue;

    var data = frame.EmbeddedData;
    if (data?.EmbeddedFileData is not { Length: > 0 } bytes)
    {
        Console.WriteLine($"Shape {index} contains no embedded file data.");
        continue;
    }

    var extension = data.EmbeddedFileExtension?.TrimStart('.');
    var path = Path.ChangeExtension($"OLE_object_{index}", extension);
    File.WriteAllBytes(path, bytes);
    extracted++;
}

Console.WriteLine($"Extracted {extracted} embedded files.");
```

## **لیست اشیاء OLE جاسازی‌شده و پیوست‌شده**

ویژگی [ObjectProgId](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/objectprogid/) نوع شی OLE را که با برنامه‌ای مرتبط است شناسایی می‌کند. برای مثال، `Word.Document.12` یک سند Word را مشخص می‌کند. پسوند فایل جاسازی‌شده مقدار جداگانه‌ای است. فقط ProgID نمی‌تواند فرمت یا اعتبار داده‌های ذخیره‌شده را تأیید کند.

مثال هر اسلاید در `sample.pptx` را اسکن می‌کند و از طریق [IGroupShape.Shapes](https://reference.aspose.com/slides/net/aspose.slides/igroupshape/shapes/) به گروه‌های تو در تو می‌پردازد. برای هر [IOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/) شماره اسلاید، [shape name](https://reference.aspose.com/slides/net/aspose.slides/ishape/name/)، [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) و ProgID اصلی را چاپ می‌کند. یک ProgID نا‌آشنا همانطور که ذخیره شده نشان داده می‌شود. ProgID خالی باعث می‌شود ستون آخر خالی بماند. مثال فقط متاداده‌ها را می‌خواند و هیچ‌گونه استخراج، بازکردن یا فعال‌سازی محتوای OLE انجام نمی‌دهد.

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("sample.pptx");

Console.WriteLine("Slide | Shape | IsObjectLink | ObjectProgId");
foreach (var slide in presentation.Slides)
{
    ReportObjects(slide.Shapes, slide.SlideNumber);
}

static void ReportObjects(IShapeCollection shapes, int slideNumber)
{
    foreach (var shape in shapes)
    {
        if (shape is IOleObjectFrame frame)
        {
            Console.WriteLine($"{slideNumber} | {shape.Name} | {frame.IsObjectLink} | {frame.ObjectProgId}");
        }
        else if (shape is IGroupShape group)
        {
            ReportObjects(group.Shapes, slideNumber);
        }
    }
}
```

## **سوالات متداول**

**چه چیزی هنگام خروجی‌گیری یک شی OLE به PDF یا تصویر ظاهر می‌شود؟**  
خروجی نماد یا تصویر پیش‌نمایشی که بر روی اسلاید قابل مشاهده است را نشان می‌دهد. برای کنترل ظاهر آن، پیش‌نمایش سفارشی را قبل از خروجی‌گیری تنظیم کنید. برای گنجاندن فایل جاسازی‌شده به‌عنوان پیوست PDF، [PdfOptions.IncludeOleData](https://reference.aspose.com/slides/net/aspose.slides.export/pdfoptions/includeoledata/) را فعال کنید. این گزینه به‌صورت پیش‌فرض غیرفعال است. برای اطلاعات بیشتر به [Preserve Embedded OLE Files as PDF Attachments](/slides/fa/net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments) مراجعه کنید.

**چگونه می‌توان از تغییرات ناخواسته در یک قاب OLE در PowerPoint جلوگیری کرد؟**  
از [shape-level locks](/slides/fa/net/applying-protection-to-presentation/) برای محدود کردن اقداماتی مانند جابه‌جایی یا تغییر اندازه قاب استفاده کنید.

**چرا یک شی Excel پیوست‌شده هنگام باز کردن ارائه جابه‌جا یا اندازه‌اش تغییر می‌کند؟**  
PowerPoint ممکن است پیش‌نمایش را با استفاده از ابعاد محدوده کاربرگ پیوست‌شده تازه‌سازی کند. برای حفظ ثبات ابعاد، قاب را به محدوده سازگار کنید یا محدوده را به یک قاب ثابت مقیاس‌بندی کنید و پیش‌نمایشی هم‌خوان ارائه دهید. برای راه‌حل کامل به [Working Solution for Worksheet Resizing](/slides/fa/net/working-solution-for-worksheet-resizing/) مراجعه کنید.

**آیا یک ارائه PPTX می‌تواند مسیر نسبی برای یک شی OLE پیوست‌شده ذخیره کند؟**  
مسیر نسبی فقط در قالب قدیمی PPT در دسترس است. برای PPTX از مسیر کامل استفاده کنید که دریافت‌کنندگان می‌توانند به آن دسترسی داشته باشند یا فایل را در ارائه جاسازی کنید.