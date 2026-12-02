---
title: .NET'te Sunumlarda OLE Nesnelerini Yönetme
linktitle: OLE Yönetimi
type: docs
weight: 40
url: /tr/net/manage-ole/
keywords:
- OLE nesnesi
- Nesne Bağlantısı ve Gömülmesi
- OLE ekle
- OLE göm
- nesne ekle
- nesne göm
- dosya ekle
- dosya göm
- bağlanmış nesne
- bağlanmış dosya
- OLE değiştir
- OLE simgesi
- OLE başlığı
- OLE çıkar
- nesne çıkar
- dosya çıkar
- PowerPoint
- sunum
- .NET
- C#
- Aspose.Slides
description: "Dosyaları göm, Excel çalışma kitaplarını bağla, OLE önizlemelerini güncelle ve PowerPoint sunumlarından gömülü dosyaları Aspose.Slides for .NET ile çıkar."
---
## **Giriş**

Object Linking and Embedding (OLE), bir PowerPoint slaytının başka bir uygulamada oluşturulmuş bir nesneyi (örneğin bir Excel çalışma kitabından bir grafik) içermesini sağlar. Gömülü bir nesne, verilerini sunum içinde saklar. Bağlantılı bir nesne ise harici bir dosyaya referans verir.

PowerPoint nesneyi bir simge olarak gösterebilir veya içeriğinin bir önizlemesini sunabilir. Nesneye çift ​​tıklamak, ilişkili uygulama mevcutsa düzenleme için etkinleştirir. [Aspose.Slides for .NET](https://products.aspose.com/slides/net/) gömülü ve bağlantılı nesneleri bir [OleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/oleobjectframe/) olarak temsil eder.

## **Slaytlara OLE Nesne Çerçeveleri Ekle**

Bir Excel çalışma kitabını bir grafikle gömmek için, çalışma kitabı baytlarını ve `xlsx` uzantısını [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/) arayüzüne gönderin. Uzantı dosya türünü tanımlar, böylece PowerPoint ilgili uygulamayı seçebilir. Bu örnekte, [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) çalışma kitabını ilk slayta yerleştirir ve çerçeveyi slaytı kaplayacak şekilde boyutlandırır.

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

### **Bağlantılı OLE Nesne Çerçeveleri Ekle**

[AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) bağlantılı aşırı yüklemesi bir OLE sınıf tanımlayıcısı ve kaynak dosyanın yolunu alır. Burada, `Excel.Sheet.12` bir Excel çalışma kitabını tanımlar. Örnek, ilk slaytın üst ve sol kenarlarından 20 point uzakta, 200 × 150 point boyutunda bir çerçeve yerleştirir. Çalışma kitabı, PowerPoint’in açabilmesi için kaydedilen yolda erişilebilir olmalıdır.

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

## **OLE Nesne Çerçevelerine Erişme**

Gömülü bir OLE çerçevesinde saklanan dosyayı okumak için [EmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/embeddeddata/) kullanılır. Bu örnek, ilk slayttaki ilk şekli inceler ve gömülü veri mevcut olduğunda dosya uzantısını ve bayt sayısını yazdırır.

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

### **Bağlantılı OLE Nesne Çerçevesi Özelliklerine Erişme**

Bağlantılı bir çerçeve için [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) true döner ve [LinkPathLong](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathlong/) kaynak dosyayı gösterir. Örnek, ilk slayttaki ilk şeklin depolanan yolunu yazdırır. Bir PPT sunumu ayrıca [LinkPathRelative](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathrelative/) içinde bir göreli yol saklayabilir; örnek bu yol mevcut olduğunda görüntüler.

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

## **OLE Nesne Verilerini Değiştirme**

{{% alert color="info" title="Note" %}}

Bu örnek, gömülü çalışma kitabını düzenlemek için [Aspose.Cells for .NET](https://docs.aspose.com/cells/net/) kullanır.

{{% /alert %}}

Örnek, ilk slayttaki ilk şeklin içinde gömülü bir XLSX çalışma kitabı olduğunu varsayar. Çalışma kitabını bellekte açar, ilk çalışma sayfasının E1:E4 hücrelerine bir etiket ve üç değer yazar ve çalışma kitabını tekrar XLSX biçiminde belleğe kaydeder. [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) çerçevede saklanan veriyi değiştirir, böylece düzenlenen hücreler gömülü çalışma kitabı açıldığında kullanılabilir olur.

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

## **Diğer Dosya Türlerini Slaytlara Gömme**

HTML belgeleri, PDF dosyaları ve ZIP arşivleri de gömülebilir. Bu örnek, [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) kullanarak bir HTML belgesini ve bir ZIP arşivini ayrı çerçeveler içinde ilk slayta yerleştirir. [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) özelliği `true` olarak ayarlandığında, her dosya bir simge olarak gösterilir; okuyucu bu simgeye çift tıklayarak ilgili uygulamada açabilir.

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

## **Gömülü Nesneler İçin Dosya Türlerini Ayarlama**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/) içindeki uzantı, sağlanan baytların formatını tanımlar. İlk slayttaki ilk şekil zaten hatalı bir uzantıya sahip bir ZIP arşivi içeriyorsa, [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) kullanarak türünü düzeltebilirsiniz. Örnek, mevcut uzantıyı yazdırır ve aynı arşiv baytlarını `zip` uzantısıyla kaydeder.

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

## **Gömülü Nesneler İçin Simge Görüntülerini ve Başlıklarını Ayarlama**

Gömülü bir nesnenin simgesini özelleştirmek için, sunumun görüntü koleksiyonundan bir resmi [SubstitutePictureFormat](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepictureformat/) alanına atayın ve başlığı [SubstitutePictureTitle](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepicturetitle/) ile belirleyin. Örnek, ilk slayttaki ilk şekil için bir PNG görüntüsü kullanır ve [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) özelliğini etkinleştirerek simge ve başlığı gösterir.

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

## **OLE Nesne Çerçevesinin Yeniden Boyutlandırılmasını ve Yeniden Konumlandırılmasını Önleme**

PowerPoint, bağlantılı bir nesnenin önizlemesini yenilediğinde çerçeve hareket edebilir veya boyutu değişebilir. Bu bağlantı için manuel güncellemeler istemek üzere [UpdateAutomatic](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/updateautomatic/) özelliğini `false` olarak ayarlayın. Örnek, bağlantılı bir OLE çerçevesi olduğu durumda bu ayarı ilk slayttaki ilk şekle uygular.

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

## **Gömülü Dosyaları Çıkarma**

[EmbeddedFileData](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfiledata/) okunarak orijinal baytlar çıkarılır ve [EmbeddedFileExtension](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfileextension/) kullanılarak çıktı dosyasının uzantısı belirlenir. Bu örnek, ilk slayttaki üst‑seviye şekilleri tarar, bağlantılı nesneleri atlar ve her gömülü dosyayı mevcut klasöre yazar. Şekil indeksi, aynı uzantıya sahip dosyaları ayırt eder.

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

## **Gömülü ve Bağlantılı OLE Nesnelerini Listeleme**

[ObjectProgId](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/objectprogid/) özelliği, bir uygulamayla ilişkili OLE nesne türünü tanımlar. Örneğin, `Word.Document.12` bir Word belgesini belirler. Gömülü dosya uzantısı ayrı bir değerdir. ProgID yalnız başına saklanan verinin biçimini veya geçerliliğini doğrulamaz.

Örnek, `sample.pptx` dosyasındaki tüm slaytları tarar ve [IGroupShape.Shapes](https://reference.aspose.com/slides/net/aspose.slides/igroupshape/shapes/) ile iç içe gruplara girer. Her [IOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/) için slayt numarasını, [shape name](https://reference.aspose.com/slides/net/aspose.slides/ishape/name/), [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) ve orijinal ProgID’yi yazdırır. Tanınmayan bir ProgID olduğu gibi gösterilir. Boş bir ProgID son sütunu boş bırakır. Örnek yalnızca meta verileri okur; OLE içeriğini çıkarmaz, açmaz veya etkinleştirmez.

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

## **SSS**

**OLE nesnesini PDF ya da görüntü olarak dışa aktardığımda ne görünür?**

Dışa aktarma, slaytta görünen simgeyi veya önizleme görüntüsünü gösterir. Görünümünü kontrol etmek için dışa aktarmadan önce özel bir önizleme ayarlayın. Gömülü dosyayı PDF eki olarak eklemek için [PdfOptions.IncludeOleData](https://reference.aspose.com/slides/net/aspose.slides.export/pdfoptions/includeoledata/) özelliğini etkinleştirin. Bu seçenek varsayılan olarak kapalıdır. Ayrıntılar için [Preserve Embedded OLE Files as PDF Attachments](/slides/tr/net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments) sayfasına bakın.

**PowerPoint’te bir OLE çerçevesinin kazara değiştirilmesini nasıl önleyebilirim?**

[shape-level locks](/slides/tr/net/applying-protection-to-presentation/) uygulayarak çerçevenin taşınması veya yeniden boyutlandırılması gibi işlemleri kısıtlayabilirsiniz.

**Bağlantılı bir Excel nesnesi, sunumu açtığımda neden hareket ediyor ya da boyutu değişiyor?**

PowerPoint, önizlemeyi bağlantılı çalışma sayfası aralığının boyutlarıyla yenileyebilir. Boyutların tutarlı kalması için çerçeveyi aralığa uydurun veya aralığı sabit bir çerçeveye ölçekleyin ve buna uygun bir önizleme sağlayın. Ayrıntılar için [Working Solution for Worksheet Resizing](/slides/tr/net/working-solution-for-worksheet-resizing/) sayfasına bakın.

**Bir PPTX sunumu, bağlantılı bir OLE nesnesi için göreli bir yol saklayabilir mi?**

Göreli yol yalnızca eski PPT formatında bulunur. PPTX için alıcıların erişebileceği tam bir yol kullanın veya dosyayı sunuma gömün.