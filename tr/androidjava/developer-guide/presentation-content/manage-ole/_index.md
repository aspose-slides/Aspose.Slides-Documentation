---
title: Android'te Sunumlarda OLE Nesnelerini Yönetme
linktitle: OLE'yi Yönet
type: docs
weight: 40
url: /tr/androidjava/manage-ole/
keywords:
- OLE nesnesi
- Nesne Bağlantısı ve Gömülmesi
- OLE ekle
- OLE göm
- nesne ekle
- nesne göm
- dosya ekle
- dosya göm
- bağlantılı nesne
- bağlantılı dosya
- OLE değiştir
- OLE simgesi
- OLE başlığı
- OLE çıkar
- nesne çıkar
- dosya çıkar
- PowerPoint
- sunum
- Android
- Java
- Aspose.Slides
description: "Dosyaları gömün, Excel çalışma kitaplarına bağlayın, OLE önizlemelerini güncelleyin ve Aspose.Slides for Android via Java ile PowerPoint sunumlarından gömülü dosyaları çıkarın."
---
## **Giriş**

Nesne Bağlantısı ve Gömülmesi (OLE), bir PowerPoint slaytının başka bir uygulamada oluşturulan bir nesneyi, örneğin bir Excel çalışma kitabından bir grafik gibi, içermesini sağlar. Gömülü bir nesne verilerini sunumda depolar. Bağlantılı bir nesne harici bir dosyaya referans verir.

PowerPoint nesneyi bir simge olarak görüntüleyebilir veya içeriğinin önizlemesini gösterebilir. Nesneye çift tıkladığınızda, ilişkili uygulama mevcutsa düzenleme için etkinleşir. [Aspose.Slides for Android via Java](https://products.aspose.com/slides/androidjava/) hem gömülü hem de bağlantılı nesneleri bir [OleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleobjectframe/) olarak temsil eder.

## **Slaytlara OLE Nesne Çerçeveleri Ekle**

Bir grafik içeren bir Excel çalışma kitabını gömmek için, çalışma kitabı baytlarını ve `xlsx` uzantısını [OleEmbeddedDataInfo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleembeddeddatainfo/) öğesine iletin. Uzantı, dosya türünü belirler, böylece PowerPoint ilgili uygulamayı seçebilir. Bu örnekte, [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) çalışma kitabını ilk slayta yerleştirir ve çerçeveyi slaytı kaplayacak şekilde boyutlandırır.

```java
import com.aspose.slides.*;
import java.io.DataInputStream;
import java.io.File;
import java.io.FileInputStream;
import com.aspose.slides.android.SizeF;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);
    SizeF slideSize = presentation.getSlideSize().getSize();

    File bookFile = new File("book.xlsx");
    byte[] bytes = new byte[(int) bookFile.length()];
    try (DataInputStream input = new DataInputStream(new FileInputStream(bookFile))) {
        input.readFully(bytes);
    }
    OleEmbeddedDataInfo data = new OleEmbeddedDataInfo(bytes, "xlsx");
    slide.getShapes().addOleObjectFrame(0, 0, slideSize.getWidth(), slideSize.getHeight(), data);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Bağlantılı OLE Nesne Çerçeveleri Ekle**

Bağlantılı aşırı yükleme olan [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-java.lang.String-java.lang.String-) bir OLE sınıf tanımlayıcısı ve kaynak dosyanın yolunu alır. Burada, `Excel.Sheet.12` bir Excel çalışma kitabını tanımlar. Örnek, ilk slaytın üst ve sol kenarlarından 20 nokta uzaklıkta 200 × 150 nokta boyutunda bir çerçeve yerleştirir. Çalışma kitabının, PowerPoint'in açabilmesi için kaydedilen yolda erişilebilir olması gerekir.

```java
import com.aspose.slides.*;
import java.io.File;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    String workbookPath = new File("book.xlsx").getCanonicalPath();
    slide.getShapes().addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", workbookPath);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **OLE Nesne Çerçevelerine Erişim**

[getEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getEmbeddedData--) kullanarak gömülü bir OLE çerçevesinde depolanan dosyayı okuyun. Bu örnek, ilk slayttaki ilk şekli inceler ve gömülü veri mevcut olduğunda dosya uzantısını ve bayt sayısını yazdırır.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (frame.isObjectLink()) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }

    IOleEmbeddedDataInfo data = frame.getEmbeddedData();
    byte[] bytes = data == null ? null : data.getEmbeddedFileData();
    if (bytes == null || bytes.length == 0) {
        System.out.println("The frame contains no embedded file data.");
        return;
    }

    System.out.printf("Embedded file extension: %s, size: %d bytes.%n", data.getEmbeddedFileExtension(), bytes.length);
} finally {
    presentation.dispose();
}
```

### **Bağlantılı OLE Nesne Çerçeve Özelliklerine Erişim**

Bağlantılı bir çerçeve için, [isObjectLink](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#isObjectLink--) true döndürür ve [getLinkPathLong](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getLinkPathLong--) kaynak dosyayı belirler. Örnek, ilk slayttaki ilk şekil için saklanan yolu yazdırır. Bir PPT sunumu ayrıca göreli bir yolu depolayabilir; bu yol, örnek [getLinkPathRelative](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getLinkPathRelative--) ile okunur ve mevcut olduğunda yazdırılır.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.ppt");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not a linked OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (!frame.isObjectLink()) {
        System.out.println("The first shape is not a linked OLE object.");
        return;
    }

    System.out.println("Linked file: " + frame.getLinkPathLong());
    String relativePath = frame.getLinkPathRelative();
    if (relativePath != null && !relativePath.isEmpty()) {
        System.out.println("Relative path: " + relativePath);
    }
} finally {
    presentation.dispose();
}
```

## **OLE Nesne Verisini Değiştirme**

{{% alert color="info" title="Note" %}}
Bu örnek, gömülü çalışma kitabını düzenlemek için [Aspose.Cells for Android via Java](https://docs.aspose.com/cells/androidjava/) kullanır.
{{% /alert %}}

Örnek, ilk slayttaki ilk şeklin içinde gömülü bir XLSX çalışma kitabı bekler. Çalışma kitabını bellekten açar, ilk çalışma sayfasındaki E1:E4 hücrelerine bir etiket ve üç değer yazar ve çalışma kitabını XLSX biçiminde yeniden belleğe kaydeder. [setEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) çerçevede depolanan veriyi değiştirir, böylece gömülü çalışma kitabı açıldığında düzenlenmiş hücreler kullanılabilir.

```java
import com.aspose.slides.*;
import com.aspose.cells.Cells;
import com.aspose.cells.Workbook;
import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import com.aspose.cells.FileFormatType;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (frame.isObjectLink()) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }

    IOleEmbeddedDataInfo data = frame.getEmbeddedData();
    byte[] bytes = data == null ? null : data.getEmbeddedFileData();
    if (bytes == null || bytes.length == 0) {
        System.out.println("The frame contains no embedded file data.");
        return;
    }

    String extension = data.getEmbeddedFileExtension();
    if (!"xlsx".equalsIgnoreCase(extension) && !".xlsx".equalsIgnoreCase(extension)) {
        System.out.println("The embedded file is not an XLSX workbook.");
        return;
    }

    ByteArrayInputStream input = new ByteArrayInputStream(bytes);
    Workbook workbook = new Workbook(input);
    try {
        Cells cells = workbook.getWorksheets().get(0).getCells();
        cells.get("E1").putValue("E");
        cells.get("E2").putValue(12);
        cells.get("E3").putValue(14);
        cells.get("E4").putValue(15);

        ByteArrayOutputStream output = new ByteArrayOutputStream();
        workbook.save(output, FileFormatType.XLSX);
        byte[] updatedBytes = output.toByteArray();
        OleEmbeddedDataInfo updatedData = new OleEmbeddedDataInfo(updatedBytes, "xlsx");
        frame.setEmbeddedData(updatedData);
    } finally {
        workbook.dispose();
    }

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Diğer Dosya Türlerini Slaytlara Gömme**

HTML belgelerini, PDF'leri ve ZIP arşivlerini de gömebilirsiniz. Bu örnek, bir HTML belgesi ve bir ZIP arşivini ilk slaytta ayrı çerçevelere yerleştirmek için [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) kullanır. [setObjectIcon](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) `true` ile çağrıldığında, her dosya okuyucunun çift tıklayarak ilişkili bir uygulamada açabileceği bir simge olarak görüntülenir.

```java
import com.aspose.slides.*;
import java.io.DataInputStream;
import java.io.File;
import java.io.FileInputStream;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    File htmlFile = new File("sample.html");
    byte[] htmlBytes = new byte[(int) htmlFile.length()];
    try (DataInputStream input = new DataInputStream(new FileInputStream(htmlFile))) {
        input.readFully(htmlBytes);
    }
    OleEmbeddedDataInfo htmlData = new OleEmbeddedDataInfo(htmlBytes, "html");
    IOleObjectFrame htmlFrame = slide.getShapes().addOleObjectFrame(150, 120, 50, 50, htmlData);
    htmlFrame.setObjectIcon(true);

    File zipFile = new File("sample.zip");
    byte[] zipBytes = new byte[(int) zipFile.length()];
    try (DataInputStream input = new DataInputStream(new FileInputStream(zipFile))) {
        input.readFully(zipBytes);
    }
    OleEmbeddedDataInfo zipData = new OleEmbeddedDataInfo(zipBytes, "zip");
    IOleObjectFrame zipFrame = slide.getShapes().addOleObjectFrame(150, 220, 50, 50, zipData);
    zipFrame.setObjectIcon(true);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Gömülü Nesneler İçin Dosya Türlerini Ayarlama**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleembeddeddatainfo/) içindeki uzantı, sağlanan baytların formatını tanımlar. İlk slayttaki ilk şekil zaten hatalı bir uzantıya sahip bir ZIP arşivi içeriyorsa, türünü düzeltmek için [setEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) kullanın. Örnek, mevcut uzantıyı yazdırır ve aynı arşiv baytlarını `zip` uzantısıyla kaydeder.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (frame.isObjectLink()) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }

    IOleEmbeddedDataInfo data = frame.getEmbeddedData();
    byte[] bytes = data == null ? null : data.getEmbeddedFileData();
    if (bytes == null || bytes.length == 0) {
        System.out.println("The frame contains no embedded file data.");
        return;
    }

    System.out.println("Current embedded file extension: " + data.getEmbeddedFileExtension());
    OleEmbeddedDataInfo archiveData = new OleEmbeddedDataInfo(bytes, "zip");
    frame.setEmbeddedData(archiveData);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Gömülü Nesneler İçin Simge Görüntüleri ve Başlıkları Ayarlama**

Gömülü bir nesnenin simgesini özelleştirmek için, [getSubstitutePictureFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getSubstitutePictureFormat--) tarafından döndürülen resim biçimi aracılığıyla sunumun resim koleksiyonundan bir görsel atayın ve [setSubstitutePictureTitle](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setSubstitutePictureTitle-java.lang.String-) ile başlığı ayarlayın. Örnek, ilk slayttaki ilk şekil için bir PNG görseli kullanır ve simgeyi ve başlığı göstermek için [setObjectIcon](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) `true` ile çağırır.

```java
import com.aspose.slides.*;
import java.io.DataInputStream;
import java.io.File;
import java.io.FileInputStream;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (frame.isObjectLink()) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }

    File imageFile = new File("image.png");
    byte[] imageBytes = new byte[(int) imageFile.length()];
    try (DataInputStream input = new DataInputStream(new FileInputStream(imageFile))) {
        input.readFully(imageBytes);
    }
    IPPImage iconImage = presentation.getImages().addImage(imageBytes);
    frame.setObjectIcon(true);
    frame.getSubstitutePictureFormat().getPicture().setImage(iconImage);
    frame.setSubstitutePictureTitle("Embedded workbook");

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Bir OLE Nesne Çerçevesinin Yeniden Boyutlandırılmasını ve Yeniden Konumlandırılmasını Önleme**

PowerPoint bir bağlantılı nesnenin önizlemesini yenilediğinde, çerçeve hareket edebilir veya boyutu değişebilir. Bu bağlantı için manuel güncellemeler talep etmek üzere [setUpdateAutomatic](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setUpdateAutomatic-boolean-) `false` ile çağırın. Örnek, ilk slayttaki ilk şekil bir bağlantılı OLE çerçevesi olduğunda bu ayarı uygular.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not a linked OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (!frame.isObjectLink()) {
        System.out.println("The first shape is not a linked OLE object.");
        return;
    }

    frame.setUpdateAutomatic(false);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Gömülü Dosyaları Çıkarma**

[getEmbeddedFileData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileData--) okuyarak orijinal baytları çıkarın ve çıktıyı adlandırmak için [getEmbeddedFileExtension](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileExtension--) kullanın. Bu örnek, ilk slayttaki üst düzey şekilleri tarar, bağlantılı nesneleri atlar ve her gömülü dosyayı geçerli dizine yazar. Şekil indeksi, aynı uzantıya sahip dosyaları ayırt eder.

```java
import com.aspose.slides.*;
import java.io.FileOutputStream;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    int extracted = 0;
    for (int index = 0; index < shapes.size(); index++) {
        IShape shape = shapes.get_Item(index);
        if (!(shape instanceof IOleObjectFrame)) {
            continue;
        }
        IOleObjectFrame frame = (IOleObjectFrame) shape;
        if (frame.isObjectLink()) {
            continue;
        }

        IOleEmbeddedDataInfo data = frame.getEmbeddedData();
        byte[] bytes = data == null ? null : data.getEmbeddedFileData();
        if (bytes == null || bytes.length == 0) {
            System.out.printf("Shape %d contains no embedded file data.%n", index);
            continue;
        }

        String extension = data.getEmbeddedFileExtension();
        String suffix = extension == null ? "" : extension.replaceFirst("^\\.+", "");
        String fileName = "OLE_object_" + index + (suffix.isEmpty() ? "" : "." + suffix);
        try (FileOutputStream output = new FileOutputStream(fileName)) {
            output.write(bytes);
        }
        extracted++;
    }

    System.out.printf("Extracted %d embedded files.%n", extracted);
} finally {
    presentation.dispose();
}
```

## **Gömülü ve Bağlantılı OLE Nesnelerini Listeleme**

[getObjectProgId](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getObjectProgId--) yöntemi, bir uygulamayla ilişkili OLE nesne türünü belirler. Örneğin, `Word.Document.12` bir Word belgesini tanımlar. Gömülü dosya uzantısı ayrı bir değerdir. ProgID yalnız başına depolanan verinin biçimini veya geçerliliğini doğrulamaz.

Örnek, `sample.pptx` içindeki her slaytı tarar ve [IGroupShape.getShapes](https://reference.aspose.com/slides/androidjava/com.aspose.slides/igroupshape/#getShapes--) aracılığıyla iç içe gruplara girer. Her bir [IOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/) için slayt numarasını, [shape name](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishape/#getName--) , [isObjectLink](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#isObjectLink--) ve orijinal ProgID'yi yazdırır. Tanımlanmamış bir ProgID olduğu gibi görünür. Boş bir ProgID son sütunu boş bırakır. Örnek, OLE içeriğini çıkarmadan, açmadan veya etkinleştirmeden yalnızca meta verileri okur.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.pptx");
try {
    class ObjectReporter {
        void reportObjects(IShapeCollection shapes, int slideNumber) {
            for (IShape shape : shapes) {
                if (shape instanceof IOleObjectFrame) {
                    IOleObjectFrame frame = (IOleObjectFrame) shape;
                    String progId = frame.getObjectProgId();
                    System.out.printf("%d | %s | %b | %s%n", slideNumber, shape.getName(), frame.isObjectLink(), progId == null ? "" : progId);
                } else if (shape instanceof IGroupShape) {
                    IGroupShape group = (IGroupShape) shape;
                    reportObjects(group.getShapes(), slideNumber);
                }
            }
        }
    }

    System.out.println("Slide | Shape | IsObjectLink | ObjectProgId");
    ObjectReporter reporter = new ObjectReporter();
    for (ISlide slide : presentation.getSlides()) {
        reporter.reportObjects(slide.getShapes(), slide.getSlideNumber());
    }
} finally {
    presentation.dispose();
}
```

## **SSS**

**OLE nesnesini PDF'ye ya da bir görüntüye dışa aktarınca ne görünür?**

Dışa aktarma, slaytta görünen simgeyi veya önizleme görüntüsünü gösterir. Görünümünü kontrol etmek için dışa aktarmadan önce özel bir önizleme ayarlayın. Gömülü dosyayı PDF eki olarak eklemek için [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/pdfoptions/#setIncludeOleData-boolean-) `true` ile çağırın. Bu seçenek varsayılan olarak devre dışıdır. Bakınız [Preserve Embedded OLE Files as PDF Attachments](/slides/tr/androidjava/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**PowerPoint'te bir OLE çerçevesinin istem dışı değişmesini nasıl önleyebilirim?**

Çerçevenin taşınması veya yeniden boyutlandırılması gibi işlemleri kısıtlamak için [shape-level locks](/slides/tr/androidjava/applying-protection-to-presentation/) uygulayın.

**Bir bağlantılı Excel nesnesi sunumu açtığımda neden hareket eder veya boyutu değişir?**

PowerPoint, önizlemeyi bağlantılı çalışma sayfası aralığının boyutlarını kullanarak yenileyebilir. Boyutların tutarlı kalması için çerçeveyi aralığa uydurun veya aralığı sabit bir çerçeveye ölçekleyip eşleşen bir önizleme sağlayın. Bakınız [Working Solution for Worksheet Resizing](/slides/tr/androidjava/working-solution-for-worksheet-resizing/).

**Bir PPTX sunumu, bağlantılı bir OLE nesnesi için göreli bir yol depolayabilir mi?**

Göreli yol yalnızca eski PPT formatında mevcuttur. PPTX için, alıcıların erişebileceği tam bir yol kullanın ya da dosyayı sunuma gömün.