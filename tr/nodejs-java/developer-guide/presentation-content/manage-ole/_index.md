---
title: JavaScript Kullanarak Sunumlarda OLE Nesnelerini Yönetme
linktitle: OLE'yi Yönet
type: docs
weight: 40
url: /tr/nodejs-java/manage-ole/
keywords:
  - OLE nesnesi
  - Nesne Bağlama ve Gömme
  - OLE ekle
  - OLE göm
  - nesne ekle
  - nesne göm
  - dosya ekle
  - dosya göm
  - bağlı nesne
  - bağlı dosya
  - OLE değiştir
  - OLE simgesi
  - OLE başlığı
  - OLE çıkar
  - nesne çıkar
  - dosya çıkar
  - PowerPoint
  - sunum
  - Node.js
  - JavaScript
  - Aspose.Slides
description: "Dosyaları göm, Excel çalışma kitaplarını bağla, OLE önizlemelerini güncelle ve Aspose.Slides for Node.js via Java ile PowerPoint sunumlarından gömülü dosyaları çıkar."
---
## **Giriş**

Object Linking and Embedding (OLE), bir PowerPoint slaytının başka bir uygulamada oluşturulmuş bir nesneyi, örneğin bir Excel çalışma kitabındaki grafiği, içermesini sağlar. Gömülü bir nesne verilerini sunumda depolar. Bağlı bir nesne ise harici bir dosyaya başvurur.

PowerPoint, nesneyi bir simge olarak görüntüleyebilir veya içeriğinin önizlemesini gösterebilir. Nesneye çift tıklamak, ilişkili uygulama mevcutsa düzenleme için etkinleştirir. [Aspose.Slides for Node.js via Java](https://products.aspose.com/slides/nodejs-java/) gömülü ve bağlı nesneleri bir [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/) olarak temsil eder.

## **Slaytlara OLE Nesne Çerçeveleri Ekleme**

Bir grafik içeren bir Excel çalışma kitabını gömmek için, çalışma kitabının baytlarını ve `xlsx` uzantısını [OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/) yöntemine iletin. Uzantı, dosya türünü belirler ve PowerPoint'in ilgili uygulamayı seçmesini sağlar. Bu örnekte, [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) çalışma kitabını ilk slayta yerleştirir ve çerçeveyi slaytı kaplayacak şekilde boyutlandırır.

```javascript
const slides = require("aspose.slides.via.java");
const fs = require("fs");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);
    const slideSize = presentation.getSlideSize().getSize();

    const workbookBuffer = fs.readFileSync("book.xlsx");
    const workbookBytes = java.newArray("byte", Array.from(new Int8Array(workbookBuffer)));
    const data = new slides.OleEmbeddedDataInfo(workbookBytes, "xlsx");
    slide.getShapes().addOleObjectFrame(0, 0, slideSize.getWidth(), slideSize.getHeight(), data);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Bağlı OLE Nesne Çerçeveleri Ekleme**

[addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) yönteminin bağlı aşırı yüklemesi bir OLE sınıf tanımlayıcısı ve kaynak dosyanın yolunu alır. Burada, `Excel.Sheet.12` bir Excel çalışma kitabını tanımlar. Örnek, ilk slaytın üst ve sol kenarlarından 20 nokta uzaklıkta 200 × 150 puan bir çerçeve yerleştirir. Çalışma kitabının PowerPoint'in açabilmesi için depolanan yolda erişilebilir olması gerekir.

```javascript
const slides = require("aspose.slides.via.java");
const path = require("path");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const workbookPath = path.resolve("book.xlsx");
    slide.getShapes().addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", workbookPath);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **OLE Nesne Çerçevelerine Erişim**

Gömülü bir OLE çerçevesinde depolanmış dosyayı okumak için [getEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getEmbeddedData) metodunu kullanın. Bu örnek, ilk slayttaki ilk şekli inceler ve gömülü veri mevcut olduğunda dosya uzantısını ve bayt sayısını yazdırır.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || frame.isObjectLink()) {
        console.log("The first shape is not an embedded OLE object.");
        return;
    }

    const data = frame.getEmbeddedData();
    const bytes = data && data.getEmbeddedFileData();
    if (!bytes || bytes.length === 0) {
        console.log("The frame contains no embedded file data.");
        return;
    }

    console.log(`Embedded file extension: ${data.getEmbeddedFileExtension()}, size: ${bytes.length} bytes.`);
} finally {
    presentation.dispose();
}
```

### **Bağlı OLE Nesne Çerçevesi Özelliklerine Erişim**

Bağlı bir çerçeve için, [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink) true döndürür ve [getLinkPathLong](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathLong) kaynak dosyayı tanımlar. Örnek, ilk slayttaki ilk şeklin saklanan yolunu yazdırır. Bir PPT sunumu ayrıca göreceli bir yol depolayabilir; bu yol, örnek tarafından [getLinkPathRelative](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathRelative) ile okunur ve mevcut olduğunda yazdırılır.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation("sample.ppt");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || !frame.isObjectLink()) {
        console.log("The first shape is not a linked OLE object.");
        return;
    }

    console.log("Linked file:", frame.getLinkPathLong());
    const relativePath = frame.getLinkPathRelative();
    if (relativePath) {
        console.log("Relative path:", relativePath);
    }
} finally {
    presentation.dispose();
}
```

## **OLE Nesne Verisini Değiştirme**

{{% alert color="info" title="Note" %}}
Bu örnek, gömülü çalışma kitabını düzenlemek için [Aspose.Cells for Java](https://docs.aspose.com/cells/java/) kullanır. Aspose.Cells JAR dosyasını çalışma dizinine `aspose-cells.jar` adıyla koyun; böylece örnek, Aspose.Slides'i yüklemeden önce sınıf yoluna ekleyebilir.
{{% /alert %}}

Örnek, ilk slayttaki ilk şeklin içinde gömülü bir XLSX çalışma kitabı bekler. Çalışma kitabını bellekten açar, ilk çalışma sayfasındaki E1:E4 hücrelerine bir etiket ve üç değer yazar ve çalışma kitabını XLSX formatında belleğe geri kaydeder. [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) çerçevede depolanan verileri değiştirir, böylece gömülü çalışma kitabı açıldığında düzenlenen hücreler kullanılabilir.

```javascript
const java = require("java");
const path = require("path");
java.classpath.push(path.resolve("aspose-cells.jar"));
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || frame.isObjectLink()) {
        console.log("The first shape is not an embedded OLE object.");
        return;
    }

    const data = frame.getEmbeddedData();
    const bytes = data && data.getEmbeddedFileData();
    if (!bytes || bytes.length === 0) {
        console.log("The frame contains no embedded file data.");
        return;
    }

    const extension = data.getEmbeddedFileExtension();
    if (!/^\.?xlsx$/i.test(extension)) {
        console.log("The embedded file is not an XLSX workbook.");
        return;
    }

    const workbookBytes = java.newArray("byte", Array.from(bytes));
    const input = java.newInstanceSync("java.io.ByteArrayInputStream", workbookBytes);
    const workbook = java.newInstanceSync("com.aspose.cells.Workbook", input);
    try {
        const cells = workbook.getWorksheets().get(0).getCells();
        cells.get("E1").putValue("E");
        cells.get("E2").putValue(12);
        cells.get("E3").putValue(14);
        cells.get("E4").putValue(15);

        const output = java.newInstanceSync("java.io.ByteArrayOutputStream");
        const xlsx = java.getStaticFieldValue("com.aspose.cells.SaveFormat", "XLSX");
        workbook.save(output, xlsx);
        const updatedBytes = java.newArray("byte", Array.from(output.toByteArray()));
        const updatedData = new slides.OleEmbeddedDataInfo(updatedBytes, "xlsx");
        frame.setEmbeddedData(updatedData);
    } finally {
        workbook.dispose();
    }

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Diğer Dosya Türlerini Slaytlara Gömme**

Ayrıca HTML belgelerini, PDF'leri ve ZIP arşivlerini gömebilirsiniz. Bu örnek, bir HTML belgesini ve bir ZIP arşivini ilk slaytta ayrı çerçevelere yerleştirmek için [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) kullanır. `true` ile [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) çağrısı her dosyayı bir simge olarak gösterir; okuyucu çift tıklayarak ilgili uygulamada açabilir.

```javascript
const slides = require("aspose.slides.via.java");
const fs = require("fs");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const htmlBuffer = fs.readFileSync("sample.html");
    const htmlBytes = java.newArray("byte", Array.from(new Int8Array(htmlBuffer)));
    const htmlData = new slides.OleEmbeddedDataInfo(htmlBytes, "html");
    const htmlFrame = slide.getShapes().addOleObjectFrame(150, 120, 50, 50, htmlData);
    htmlFrame.setObjectIcon(true);

    const zipBuffer = fs.readFileSync("sample.zip");
    const zipBytes = java.newArray("byte", Array.from(new Int8Array(zipBuffer)));
    const zipData = new slides.OleEmbeddedDataInfo(zipBytes, "zip");
    const zipFrame = slide.getShapes().addOleObjectFrame(150, 220, 50, 50, zipData);
    zipFrame.setObjectIcon(true);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Gömülü Nesneler için Dosya Türlerini Ayarlama**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/) içindeki uzantı, sağlanan baytların formatını tanımlar. İlk slayttaki ilk şekil zaten hatalı bir uzantıya sahip bir ZIP arşivi içeriyorsa, türünü düzeltmek için [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) kullanın. Örnek, mevcut uzantıyı yazdırır ve aynı arşiv baytlarını `zip` uzantısıyla kaydeder.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || frame.isObjectLink()) {
        console.log("The first shape is not an embedded OLE object.");
        return;
    }

    const data = frame.getEmbeddedData();
    const bytes = data && data.getEmbeddedFileData();
    if (!bytes || bytes.length === 0) {
        console.log("The frame contains no embedded file data.");
        return;
    }

    console.log("Current embedded file extension:", data.getEmbeddedFileExtension());
    const archiveBytes = java.newArray("byte", Array.from(bytes));
    const archiveData = new slides.OleEmbeddedDataInfo(archiveBytes, "zip");
    frame.setEmbeddedData(archiveData);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Gömülü Nesneler için Simge Görüntüleri ve Başlıkları Ayarlama**

Gömülü bir nesnenin simgesini özelleştirmek için, [getSubstitutePictureFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) tarafından döndürülen resim formatı aracılığıyla sunumun resim koleksiyonundan bir görüntü atayın ve başlığı [setSubstitutePictureTitle](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle) ile ayarlayın. Örnek, ilk slayttaki ilk şekil için bir PNG görüntüsü kullanır ve simgeyi ve başlığı göstermek için `true` ile [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) çağırır.

```javascript
const slides = require("aspose.slides.via.java");
const fs = require("fs");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || frame.isObjectLink()) {
        console.log("The first shape is not an embedded OLE object.");
        return;
    }

    const imageBuffer = fs.readFileSync("image.png");
    const imageBytes = java.newArray("byte", Array.from(new Int8Array(imageBuffer)));
    const iconImage = presentation.getImages().addImage(imageBytes);
    frame.setObjectIcon(true);
    frame.getSubstitutePictureFormat().getPicture().setImage(iconImage);
    frame.setSubstitutePictureTitle("Embedded workbook");

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Bir OLE Nesne Çerçevesinin Yeniden Boyutlandırılmasını ve Yeniden Konumlandırılmasını Önleme**

PowerPoint bir bağlı nesnenin önizlemesini yenilediğinde, çerçeve hareket edebilir veya boyutu değişebilir. Bu bağlantı için manuel güncellemeler talep etmek üzere [setUpdateAutomatic](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) yöntemini `false` ile çağırın. Örnek, ilk slayttaki ilk şekil bir bağlı OLE çerçevesi olduğunda bu ayarı uygular.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || !frame.isObjectLink()) {
        console.log("The first shape is not a linked OLE object.");
        return;
    }

    frame.setUpdateAutomatic(false);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Gömülü Dosyaları Çıkarma**

Asıl baytları çıkarmak için [getEmbeddedFileData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) okuyun ve çıktının adını belirlemek için [getEmbeddedFileExtension](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) kullanın. Bu örnek, ilk slayttaki üst düzey şekilleri tarar, bağlı nesneleri atlar ve her gömülü dosyayı geçerli dizine yazar. Şekil indeksi, aynı uzantıya sahip dosyaları ayırır.

```javascript
const slides = require("aspose.slides.via.java");
const fs = require("fs");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    let extracted = 0;
    for (let index = 0; index < shapes.size(); index++) {
        const frame = shapes.get_Item(index);
        if (!java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || frame.isObjectLink()) {
            continue;
        }

        const data = frame.getEmbeddedData();
        const bytes = data && data.getEmbeddedFileData();
        if (!bytes || bytes.length === 0) {
            console.log(`Shape ${index} contains no embedded file data.`);
            continue;
        }

        const extension = data.getEmbeddedFileExtension() || "";
        const suffix = extension.replace(/^\.+/, "");
        const fileName = "OLE_object_" + index + (suffix ? "." + suffix : "");
        fs.writeFileSync(fileName, Buffer.from(bytes));
        extracted++;
    }

    console.log(`Extracted ${extracted} embedded files.`);
} finally {
    presentation.dispose();
}
```

## **Gömülü ve Bağlı OLE Nesnelerini Listeleme**

[getObjectProgId](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getObjectProgId) yöntemi, bir uygulama ile ilişkili OLE nesne türünü belirler. Örneğin, `Word.Document.12` bir Word belgesini tanımlar. Gömülü dosya uzantısı ayrı bir değerdir. ProgID tek başına depolanmış verinin biçimini veya geçerliliğini doğrulamaz.

Örnek, `sample.pptx` içerisindeki tüm slaytları tarar ve iç içe gruplara girmek için [GroupShape.getShapes](https://reference.aspose.com/slides/nodejs-java/aspose.slides/groupshape/#getShapes) yöntemini izler. Her [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/) için slayt numarasını, [shape name](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink) ve orijinal ProgID'yi yazdırır. Tanıdık olmayan bir ProgID olduğu gibi görüntülenir. Boş bir ProgID son sütunu boş bırakır. Örnek, OLE içeriğini çıkarmadan, açmadan veya etkinleştirmeden yalnızca meta verileri okur.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    function reportObjects(shapes, slideNumber) {
        for (let index = 0; index < shapes.size(); index++) {
            const shape = shapes.get_Item(index);
            if (java.instanceOf(shape, "com.aspose.slides.OleObjectFrame")) {
                const progId = shape.getObjectProgId() || "";
                console.log(`${slideNumber} | ${shape.getName()} | ${shape.isObjectLink()} | ${progId}`);
            } else if (java.instanceOf(shape, "com.aspose.slides.GroupShape")) {
                reportObjects(shape.getShapes(), slideNumber);
            }
        }
    }

    console.log("Slide | Shape | IsObjectLink | ObjectProgId");
    const slideCollection = presentation.getSlides();
    for (let index = 0; index < slideCollection.size(); index++) {
        const slide = slideCollection.get_Item(index);
        reportObjects(slide.getShapes(), slide.getSlideNumber());
    }
} finally {
    presentation.dispose();
}
```

## **SSS**

**Bir OLE nesnesini PDF'ye veya bir görüntüye dışa aktardığımda ne görünür?**

İhracat, slaytta görünen simgeyi veya önizleme görüntüsünü gösterir. Görünümünü kontrol etmek için dışa aktarmadan önce özel bir önizleme ayarlayın. Gömülü dosyayı PDF eki olarak eklemek için [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/pdfoptions/#setIncludeOleData) yöntemini `true` ile çağırın. Bu seçenek varsayılan olarak devre dışıdır. Bakınız [Preserve Embedded OLE Files as PDF Attachments](/slides/tr/nodejs-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**PowerPoint'te bir OLE çerçevesine kazara yapılan değişiklikleri nasıl önleyebilirim?**

[shape-level locks](/slides/tr/nodejs-java/applying-protection-to-presentation/) uygulayarak çerçeveyi taşıma veya yeniden boyutlandırma gibi eylemleri kısıtlayabilirsiniz.

**Bağlı bir Excel nesnesi, sunumu açtığımda neden hareket eder veya boyutu değişir?**

PowerPoint, önizlemeyi bağlı çalışma sayfası aralığının boyutlarını kullanarak yenileyebilir. Boyutların tutarlı kalmasını sağlamak için çerçeveyi aralığa uygun şekilde ayarlayın veya aralığı sabit bir çerçeveye ölçekleyin ve eşleşen bir önizleme sağlayın. Bakınız [Working Solution for Worksheet Resizing](/slides/tr/nodejs-java/working-solution-for-worksheet-resizing/).

**Bir PPTX sunumu, bağlı bir OLE nesnesi için göreceli bir yol depolayabilir mi?**

Göreceli yol yalnızca eski PPT formatında mevcuttur. PPTX için, alıcıların erişebileceği tam bir yol kullanın veya dosyayı sunuma gömün.