---
title: إدارة كائنات OLE في العروض التقديمية باستخدام .NET
linktitle: إدارة OLE
type: docs
weight: 40
url: /ar/net/manage-ole/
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
- .NET
- C#
- Aspose.Slides
description: "تضمين الملفات، ربط دفاتر عمل Excel، تحديث معاينات OLE، واستخراج الملفات المضمَّنة من عروض PowerPoint التقديمية باستخدام Aspose.Slides لـ .NET."
---
## **المقدمة**

يتيح ربط الكائنات وتضمينها (OLE) لشريحة PowerPoint احتواء كائن تم إنشاؤه في تطبيق آخر، مثل مخطط من دفتر عمل Excel. يقوم الكائن المضمن بتخزين بياناته في العرض التقديمي. يشير الكائن المرتبط إلى ملف خارجي.

يمكن لـ PowerPoint عرض الكائن كأيقونة أو إظهار معاينة لمحتوياته. يؤدي النقر المزدوج على الكائن إلى تفعيله للتحرير عندما يكون التطبيق المرتبط متاحًا. [Aspose.Slides لـ .NET](https://products.aspose.com/slides/net/) يمثل كل من الكائنات المضمنة والمرتبطة كـ [OleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/oleobjectframe/).

## **إضافة إطارات OLE إلى الشرائح**

لإدماج دفتر عمل Excel مع مخطط، مرر بايتات دفتر العمل وامتداد `xlsx` إلى [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/). يحدد الامتداد نوع الملف بحيث يمكن لـ PowerPoint اختيار التطبيق المرتبط. في هذا المثال، يقوم [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) بوضع دفتر العمل على الشريحة الأولى وتحديد حجم الإطار لتغطية الشريحة.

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

### **إضافة إطارات OLE المرتبطة**

الإصدار المرتبط من [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) يأخذ معرف فئة OLE والمسار إلى ملف المصدر. هنا، يحدد `Excel.Sheet.12` دفتر عمل Excel. يضع المثال إطارًا بحجم 200 × 150 نقطة على بعد 20 نقطة من حواف الشريحة العلوية واليسرى الأولى. يجب أن يبقى دفتر العمل قابلًا للوصول عند المسار المخزن لكي يتمكن PowerPoint من فتحه.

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

## **الوصول إلى إطارات OLE**

استخدم [EmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/embeddeddata/) لقراءة الملف المخزن في إطار OLE مضمّن. يفحص هذا المثال الشكل الأول على الشريحة الأولى ويطبع امتداد الملف وعدد البايتات عندما تتوفر البيانات المضمنة.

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

### **الوصول إلى خصائص إطار OLE المرتبط**

بالنسبة لإطار مرتبط، تكون القيمة [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) صحيحة و[LinkPathLong](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathlong/) يحدد ملف المصدر. يطبع المثال المسار المخزن للشكل الأول على الشريحة الأولى. يمكن لعرض PPT أيضًا تخزين مسار نسبي في [LinkPathRelative](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathrelative/)، والذي يطبع المثال عندما يكون متاحًا.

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

## **تغيير بيانات كائن OLE**

{{% alert color="info" title="Note" %}}
هذا المثال يستخدم [Aspose.Cells لـ .NET](https://docs.aspose.com/cells/net/) لتعديل دفتر العمل المضمّن.
{{% /alert %}}

يتوقع المثال وجود دفتر عمل XLSX مضمّن في الشكل الأول على الشريحة الأولى. يفتح دفتر العمل من الذاكرة، يكتب تسمية وثلاث قيم في الخلايا E1:E4 في ورقة العمل الأولى، ويحفظ دفتر العمل مرة أخرى في الذاكرة بصيغة XLSX. تستبدل [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) البيانات المخزنة في الإطار حتى تكون الخلايا المُحرَّرة متاحة عند فتح دفتر العمل المضمّن.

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

## **تضمين أنواع ملفات أخرى في الشرائح**

يمكنك أيضًا تضمين مستندات HTML، وملفات PDF، وأرشيفات ZIP. يستخدم هذا المثال [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) لوضع مستند HTML وأرشيف ZIP في إطارات منفصلة على الشريحة الأولى. يضبط [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) إلى `true` لعرض كل ملف كأيقونة يمكن للقارئ النقر المزدوج عليها لفتحها في تطبيق مرتبط.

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

## **ضبط أنواع الملفات للكائنات المضمنة**

يصف الامتداد في [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/) تنسيق البايتات المقدمة. إذا كان الشكل الأول على الشريحة الأولى يحتوي بالفعل على أرشيف ZIP بامتداد غير صحيح، استخدم [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) لتصحيح نوعه. يطبع المثال الامتداد الحالي ويحفظ نفس بايتات الأرشيف بامتداد `zip`.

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

## **ضبط صور الأيقونات والعناوين للكائنات المضمنة**

لتخصيص أيقونة كائن مضمّن، عيّن صورة من مجموعة صور العرض إلى [SubstitutePictureFormat](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepictureformat/) وحدد التسمية التوضيحية باستخدام [SubstitutePictureTitle](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepicturetitle/). يستخدم المثال صورة PNG للشكل الأول على الشريحة الأولى ويُفعِّل [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) لعرض الأيقونة والتسمية.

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

## **منع إطار OLE من تغيير الحجم وإعادة التوطين**

عند تحديث PowerPoint لمعاينة كائن مرتبط، قد يتحرك الإطار أو يتغير حجمه. اضبط [UpdateAutomatic](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/updateautomatic/) إلى `false` لطلب تحديثات يدوية لهذا الارتباط. يطبق المثال هذا الإعداد على الشكل الأول على الشريحة الأولى عندما يكون إطار OLE مرتبطًا.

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

## **استخراج الملفات المضمّنة**

اقرأ [EmbeddedFileData](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfiledata/) لاستخراج البايتات الأصلية و[EmbeddedFileExtension](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfileextension/) لتسمية النتيجة. يقوم هذا المثال بمسح الأشكال المستوى الأعلى على الشريحة الأولى، ويتخطى الكائنات المرتبطة، ويكتب كل ملف مضمّن إلى الدليل الحالي. يميّز فهرس الشكل الملفات ذات الامتداد نفسه.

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

## **قائمة الكائنات OLE المضمّنة والمرتبطة**

خاصية [ObjectProgId](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/objectprogid/) تحدد نوع كائن OLE المرتبط بتطبيق. على سبيل المثال، يحدد `Word.Document.12` مستند Word. امتداد الملف المضمّن هو قيمة منفصلة. لا يمكن لProgID وحده التأكد من تنسيق أو صلاحية البيانات المخزنة.

يقوم المثال بمسح كل شريحة في `sample.pptx` ويتبع [IGroupShape.Shapes](https://reference.aspose.com/slides/net/aspose.slides/igroupshape/shapes/) إلى المجموعات المتداخلة. لكل [IOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/)، يطبع رقم الشريحة، [shape name](https://reference.aspose.com/slides/net/aspose.slides/ishape/name/)، [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/)، وProgID الأصلي. يظهر ProgID غير المألوف كما هو مخزن. يترك ProgID الفارغ العمود الأخير فارغًا. يقرأ المثال البيانات الوصفية فقط، دون استخراج أو فتح أو تفعيل محتوى OLE.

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

## **الأسئلة الشائعة**

**ماذا يظهر عندما أقوم بتصدير كائن OLE إلى PDF أو صورة؟**

يعرض التصدير الأيقونة أو صورة المعاينة الظاهرة على الشريحة. للتحكم في مظهرها، حدد معاينة مخصصة قبل التصدير. لتضمين الملف المضمّن كمرفق PDF، فعّل [PdfOptions.IncludeOleData](https://reference.aspose.com/slides/net/aspose.slides.export/pdfoptions/includeoledata/). هذا الخيار مُعطَّل بشكل افتراضي. راجع [Preserve Embedded OLE Files as PDF Attachments](/slides/ar/net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**كيف يمكنني منع التغييرات العرضية لإطار OLE في PowerPoint؟**

قُم بتطبيق [shape-level locks](/slides/ar/net/applying-protection-to-presentation/) لتقييد الإجراءات مثل نقل الإطار أو تغيير حجمه.

**لماذا يتحرك كائن Excel المرتبط أو يتغير حجمه عند فتح العرض التقديمي؟**

قد يقوم PowerPoint بتحديث المعاينة باستخدام أبعاد نطاق ورقة العمل المرتبطة. للحفاظ على توافق الأبعاد، قم بضبط الإطار ليتناسب مع النطاق أو قم بتحجيم النطاق إلى إطار ثابت وقدم معاينة متطابقة. راجع [Working Solution for Worksheet Resizing](/slides/ar/net/working-solution-for-worksheet-resizing/).

**هل يمكن لعرض PPTX تخزين مسار نسبي لكائن OLE مرتبط؟**

المسار النسبي متاح فقط في تنسيق PPT القديم. بالنسبة إلى PPTX، استخدم مسارًا كاملاً يمكن للمستلمين الوصول إليه أو قم بتضمين الملف في العرض.