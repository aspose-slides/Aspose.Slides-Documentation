---
title: .NET में प्रस्तुतियों में OLE ऑब्जेक्ट्स प्रबंधित करें
linktitle: OLE प्रबंधित करें
type: docs
weight: 40
url: /hi/net/manage-ole/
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
- प्रेज़ेंटेशन
- .NET
- C#
- Aspose.Slides
description: "फ़ाइलों को एम्बेड करें, Excel वर्कबुक को लिंक करें, OLE प्रीव्यू अपडेट करें, और Aspose.Slides for .NET के साथ PowerPoint प्रेज़ेंटेशन से एम्बेडेड फ़ाइलें निकालें।"
---
## **Introduction**

ऑब्जेक्ट लिंकिंग और एम्बेडिंग (OLE) पॉवरपॉइंट स्लाइड को किसी अन्य एप्लिकेशन में बनाए गए ऑब्जेक्ट को सम्मिलित करने की अनुमति देता है, जैसे कि एक्सेल वर्कबुक से एक चार्ट। एम्बेडेड ऑब्जेक्ट अपना डेटा प्रस्तुति में संग्रहीत करता है। एक लिंक्ड ऑब्जेक्ट बाहरी फ़ाइल को संदर्भित करता है।

पॉवरपॉइंट ऑब्जेक्ट को आइकन के रूप में दिखा सकता है या उसकी सामग्री का पूर्वावलोकन प्रदर्शित कर सकता है। ऑब्जेक्ट पर डबल-क्लिक करने से यह संपादन के लिए सक्रिय हो जाता है जब सम्बद्ध एप्लिकेशन उपलब्ध हो। [Aspose.Slides for .NET](https://products.aspose.com/slides/net/) एम्बेडेड और लिंक्ड दोनों ऑब्जेक्ट को एक [OleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/oleobjectframe/) के रूप में दर्शाता है।

## **Add OLE Object Frames to Slides**

एक चार्ट के साथ Excel वर्कबुक को एम्बेड करने के लिए, वर्कबुक बाइट्स और `xlsx` एक्सटेंशन को [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/) को पास करें। एक्सटेंशन फ़ाइल प्रकार को पहचानता है जिससे पॉवरपॉइंट सम्बद्ध एप्लिकेशन चुन सके। इस उदाहरण में, [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) वर्कबुक को पहली स्लाइड पर रखता है और फ्रेम का आकार स्लाइड को कवर करने के लिए सेट करता है।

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

### **लिंक्ड OLE ऑब्जेक्ट फ्रेम जोड़ें**

[AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) का लिंक्ड ओवरलोड एक OLE क्लास आइडेंटिफायर और स्रोत फ़ाइल का पथ लेता है। यहाँ, `Excel.Sheet.12` एक Excel वर्कबुक को पहचानता है। उदाहरण 200 × 150 पॉइंट वाला फ्रेम पहली स्लाइड के शीर्ष और बाएँ किनारे से 20 पॉइंट की दूरी पर रखता है। वर्कबुक को स्टोर किए गए पथ पर सुलभ रहना चाहिए ताकि पॉवरपॉइंट इसे खोल सके।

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

## **OLE ऑब्जेक्ट फ्रेम तक पहुँच**

[EmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/embeddeddata/) का उपयोग करके एम्बेडेड OLE फ्रेम में संग्रहीत फ़ाइल को पढ़ें। यह उदाहरण पहली स्लाइड पर पहले शेप की जांच करता है और जब एम्बेडेड डेटा उपलब्ध हो तो फ़ाइल एक्सटेंशन और बाइट गिनती को प्रिंट करता है।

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

### **लिंक्ड OLE ऑब्जेक्ट फ्रेम गुणों तक पहुँच**

एक लिंक्ड फ्रेम के लिए, [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) सत्य होता है और [LinkPathLong](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathlong/) स्रोत फ़ाइल को पहचानता है। यह उदाहरण पहली स्लाइड पर पहले शेप के लिए संग्रहीत पथ को प्रिंट करता है। PPT प्रस्तुति [LinkPathRelative](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathrelative/) में एक रिलेटिव पाथ भी संग्रहीत कर सकती है, जिसे उपलब्ध होने पर उदाहरण प्रिंट करता है।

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

## **OLE ऑब्जेक्ट डेटा बदलें**

{{% alert color="info" title="Note" %}}
यह उदाहरण एम्बेडेड वर्कबुक को संपादित करने के लिए [Aspose.Cells for .NET](https://docs.aspose.com/cells/net/) का उपयोग करता है।
{{% /alert %}}

उदाहरण पहली स्लाइड पर पहले शेप में एक एम्बेडेड XLSX वर्कबुक की अपेक्षा करता है। यह मेमोरी से वर्कबुक को खोलता है, प्रथम वर्कशीट के सेल E1:E4 में एक लेबल और तीन मान लिखता है, और वर्कबुक को फिर से मेमोरी में XLSX फॉर्मेट में सहेजता है। [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) फ्रेम में संग्रहीत डेटा को बदलता है जिससे संपादित सेल एम्बेडेड वर्कबुक खोलते समय उपलब्ध हों।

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

## **स्लाइड्स में अन्य फ़ाइल प्रकार एम्बेड करें**

आप HTML दस्तावेज़, PDF और ZIP आर्काइव भी एम्बेड कर सकते हैं। यह उदाहरण [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) का उपयोग करके पहले स्लाइड पर अलग-अलग फ्रेम में एक HTML दस्तावेज़ और एक ZIP आर्काइव रखता है। [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) को `true` सेट करने से प्रत्येक फ़ाइल एक आइकन के रूप में प्रदर्शित होती है जिसे पाठक डबल-क्लिक करके सम्बद्ध एप्लिकेशन में खोल सकता है।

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

## **एम्बेडेड ऑब्जेक्ट्स के लिए फ़ाइल प्रकार सेट करें**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/) में एक्सटेंशन प्रदान किए गए बाइट्स के फ़ॉर्मेट को वर्णित करता है। यदि पहली स्लाइड पर पहला शेप पहले से ही एक गलत एक्सटेंशन के साथ ZIP आर्काइव रखता है, तो इस प्रकार को सुधारने के लिए [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) का उपयोग करें। उदाहरण वर्तमान एक्सटेंशन को प्रिंट करता है और उसी आर्काइव बाइट्स को `zip` एक्सटेंशन के साथ सहेजता है।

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

## **एम्बेडेड ऑब्जेक्ट्स के लिए आइकन इमेज़ और शीर्षक सेट करें**

एक एम्बेडेड ऑब्जेक्ट के लिए आइकन को अनुकूलित करने के लिए, प्रस्तुति की इमेज संग्रह से एक इमेज को [SubstitutePictureFormat](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepictureformat/) को असाइन करें और [SubstitutePictureTitle](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepicturetitle/) से कैप्शन सेट करें। उदाहरण पहली स्लाइड पर पहले शेप के लिए एक PNG इमेज का उपयोग करता है और आइकन व कैप्शन दिखाने के लिए [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) को सक्षम करता है।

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

## **OLE ऑब्जेक्ट फ्रेम को आकार बदलने और स्थान बदलने से रोकें**

जब पॉवरपॉइंट लिंक्ड ऑब्जेक्ट का प्रीव्यू रिफ़्रेश करता है, तो फ्रेम स्थानांतरित या आकार बदल सकता है। उस लिंक के लिए मैन्युअल अपडेट का अनुरोध करने हेतु [UpdateAutomatic](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/updateautomatic/) को `false` सेट करें। यह उदाहरण पहली स्लाइड पर पहले शेप पर यह सेटिंग लागू करता है जब वह एक लिंक्ड OLE फ्रेम हो।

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

## **एम्बेडेड फ़ाइलें निकालें**

[EmbeddedFileData](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfiledata/) को पढ़कर मूल बाइट्स निकालें और आउटपुट का नाम देने के लिए [EmbeddedFileExtension](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfileextension/) का उपयोग करें। यह उदाहरण पहली स्लाइड पर शीर्ष-स्तर शेप्स को स्कैन करता है, लिंक्ड ऑब्जेक्ट्स को छोड़ता है, और प्रत्येक एम्बेडेड फ़ाइल को वर्तमान डायरेक्टरी में लिखता है। शेप इंडेक्स समान एक्सटेंशन वाली फ़ाइलों को भेदता है।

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

## **एम्बेडेड और लिंक्ड OLE ऑब्जेक्ट्स की सूची**

[ObjectProgId](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/objectprogid/) प्रॉपर्टी एप्लिकेशन से जुड़े OLE ऑब्जेक्ट प्रकार को पहचानती है। उदाहरण के लिए, `Word.Document.12` एक Word दस्तावेज़ को पहचानता है। एम्बेडेड फ़ाइल एक्सटेंशन एक अलग मान है। केवल ProgID संग्रहीत डेटा के फ़ॉर्मेट या वैधता की पुष्टि नहीं कर सकता।

यह उदाहरण `sample.pptx` में प्रत्येक स्लाइड को स्कैन करता है और नेस्टेड ग्रुप्स में जाने के लिए [IGroupShape.Shapes](https://reference.aspose.com/slides/net/aspose.slides/igroupshape/shapes/) का अनुसरण करता है। प्रत्येक [IOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/) के लिए, यह स्लाइड नंबर, [shape name](https://reference.aspose.com/slides/net/aspose.slides/ishape/name/), [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/), और मूल ProgID को प्रिंट करता है। अपरिचित ProgID जैसा संग्रहीत है वैसा ही दिखता है। खाली ProgID अंतिम कॉलम को खाली छोड़ देता है। यह उदाहरण केवल मेटाडेटा पढ़ता है, OLE कंटेंट को एक्सट्रैक्ट, खोल या सक्रिय किए बिना।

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

## **FAQ**

**OLE ऑब्जेक्ट को PDF या इमेज में एक्सपोर्ट करने पर क्या दिखता है?**

एक्सपोर्ट में स्लाइड पर दिखाए गए आइकन या प्रीव्यू इमेज प्रदर्शित होती है। उसकी उपस्थिति को नियंत्रित करने के लिए, एक्सपोर्ट करने से पहले एक कस्टम प्रीव्यू सेट करें। एम्बेडेड फ़ाइल को PDF अटैचमेंट के रूप में शामिल करने के लिए, [PdfOptions.IncludeOleData](https://reference.aspose.com/slides/net/aspose.slides.export/pdfoptions/includeoledata/) को सक्षम करें। यह विकल्प डिफ़ॉल्ट रूप से निष्क्रिय है। देखें [Preserve Embedded OLE Files as PDF Attachments](/slides/hi/net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments)।

**PowerPoint में OLE फ्रेम में आकस्मिक बदलावों को कैसे रोकें?**

[shape-level locks](/slides/hi/net/applying-protection-to-presentation/) लागू करके फ्रेम को मूव या रिसाइज़ जैसे कार्यों को प्रतिबंधित करें।

**जब मैं प्रस्तुति खोलता हूँ तो लिंक्ड Excel ऑब्जेक्ट क्यों मूव या आकार बदलता है?**

पॉवरपॉइंट लिंक्ड वर्कशीट रेंज के आयामों का उपयोग करके प्रीव्यू को रिफ़्रेश कर सकता है। आयामों को स्थिर रखने के लिए, फ्रेम को रेंज के अनुरूप फिट करें या रेंज को स्थिर फ्रेम में स्केल करें और एक मेल खाता प्रीव्यू प्रदान करें। देखें [Working Solution for Worksheet Resizing](/slides/hi/net/working-solution-for-worksheet-resizing/)।

**क्या PPTX प्रस्तुति लिंक्ड OLE ऑब्जेक्ट के लिए रिलेटिव पाथ स्टोर कर सकती है?**

रिलेटिव पाथ केवल पुराने PPT फॉर्मेट में उपलब्ध है। PPTX के लिए, ऐसा पूर्ण पाथ उपयोग करें जिसे प्राप्तकर्ता एक्सेस कर सके या फ़ाइल को प्रस्तुति में एम्बेड करें।