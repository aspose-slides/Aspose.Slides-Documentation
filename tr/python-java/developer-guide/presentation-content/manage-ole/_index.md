---
title: Python'da Sunumlarda OLE Nesnelerini Yönetme
linktitle: OLE'yi Yönet
type: docs
weight: 40
url: /tr/python-java/manage-ole/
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
- nesneyi çıkar
- dosyayı çıkar
- PowerPoint
- sunum
- Python
- Java
- Aspose.Slides
description: "Dosyaları göm, Excel çalışma kitaplarını bağla, OLE önizlemelerini güncelle ve PowerPoint sunumlarından gömülü dosyaları Aspose.Slides for Python via Java ile çıkar."
---
## **Giriş**

Object Linking and Embedding (OLE), bir PowerPoint slaytının başka bir uygulamada oluşturulan bir nesneyi, örneğin bir Excel çalışma kitabından bir grafiği içermesini sağlar. Gömülü bir nesne, verilerini sunumda saklar. Bağlantılı bir nesne ise harici bir dosyaya başvurur.

PowerPoint, nesneyi bir simge olarak gösterebilir veya içeriğinin bir önizlemesini gösterir. Nesneye çift tıklamak, ilgili uygulama mevcut olduğunda düzenleme için etkinleştirir. [Aspose.Slides for Python via Java](https://products.aspose.com/slides/python-java/) hem gömülü hem de bağlantılı nesneleri bir [OleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/) olarak temsil eder.

## **OLE Nesne Çerçevelerini Slaytlara Ekleme**

Bir Excel çalışma kitabını bir grafikle gömmek için, çalışma kitabı baytlarını ve `xlsx` uzantısını [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/)’a geçirin. Uzantı, dosya türünü tanımlar, böylece PowerPoint ilgili uygulamayı seçebilir. Bu örnekte, [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) çalışma kitabını ilk slayta yerleştirir ve çerçeveyi slaytı kaplayacak şekilde boyutlandırır.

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

### **Bağlantılı OLE Nesne Çerçevelerini Ekleme**

Bağlantılı aşırı yüklemesi olan [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame), bir OLE sınıf tanımlayıcısı ve kaynak dosyanın yolunu alır. Burada, `Excel.Sheet.12` bir Excel çalışma kitabını tanımlar. Örnek, ilk slaytın üst ve sol kenarlarından 20 nokta uzaklıkta 200 × 150 nokta bir çerçeve yerleştirir. PowerPoint'in dosyayı açabilmesi için çalışma kitabının saklanan yolda erişilebilir olması gerekir.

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

## **OLE Nesne Çerçevelerine Erişim**

[getEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getEmbeddedData) kullanarak gömülü bir OLE çerçevesinde saklanan dosyayı okuyabilirsiniz. Bu örnek, ilk slayttaki ilk şekli inceler ve gömülü veri mevcut olduğunda dosya uzantısını ve bayt sayısını yazdırır.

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

### **Bağlantılı OLE Nesne Çerçevesi Özelliklerine Erişim**

Bağlantılı bir çerçeve için, [isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink) doğru (true) döndürür ve [getLinkPathLong](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathLong) kaynak dosyayı tanımlar. Örnek, ilk slayttaki ilk şekil için saklanan yolu yazdırır. Bir PPT sunumu ayrıca bir göreli yol da saklayabilir; bu örnek, mevcut olduğunda [getLinkPathRelative](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathRelative) ile göreli yolu okur ve yazdırır.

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

## **OLE Nesne Verisini Değiştirme**

{{% alert color="info" title="Note" %}}
Bu örnek, gömülü çalışma kitabını düzenlemek için [Aspose.Cells for Python via Java](https://docs.aspose.com/cells/python-java/) kullanır.
{{% /alert %}}

Örnek, ilk slayttaki ilk şekil içinde gömülü bir XLSX çalışma kitabı olduğunu varsayar. Çalışma kitabını bellekte açar, ilk çalışma sayfasının E1:E4 hücrelerine bir etiket ve üç değer yazar ve çalışma kitabını XLSX biçiminde belleğe geri kaydeder. [setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData) çerçevede saklanan verileri değiştirir, böylece gömülü çalışma kitabı açıldığında düzenlenmiş hücreler kullanılabilir.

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

## **Diğer Dosya Türlerini Slaytlara Gömme**

HTML belgelerini, PDF'leri ve ZIP arşivlerini de gömebilirsiniz. Bu örnek, ilk slaytta ayrı çerçevelere bir HTML belgesi ve bir ZIP arşivi yerleştirmek için [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) kullanır. `True` ile [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon) çağrısı, her dosyayı okuyucunun çift tıklayarak ilgili bir uygulamada açabileceği bir simge olarak gösterir.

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

## **Gömülü Nesneler İçin Dosya Türlerini Belirleme**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/) içindeki uzantı, sağlanan baytların biçimini tanımlar. Eğer ilk slayttaki ilk şekil zaten hatalı bir uzantıya sahip bir ZIP arşivi içeriyorsa, türünü düzeltmek için [setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData) kullanın. Örnek, mevcut uzantıyı yazdırır ve aynı arşiv baytlarını `zip` uzantısıyla kaydeder.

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

## **Gömülü Nesneler İçin Simge Görüntülerini ve Başlıklarını Ayarlama**

Gömülü bir nesne için simgeyi özelleştirmek amacıyla, [getSubstitutePictureFormat](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) tarafından döndürülen resim formatı aracılığıyla sunumun resim koleksiyonundan bir görüntü atayın ve başlığı [setSubstitutePictureTitle](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle) ile ayarlayın. Örnek, ilk slayttaki ilk şekil için bir PNG görüntüsü kullanır ve simgeyi ve başlığı göstermek için `True` ile [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon) çağırır.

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

## **Bir OLE Nesne Çerçevesinin Yeniden Boyutlandırılmasını ve Yeniden Konumlandırılmasını Önleme**

PowerPoint bir bağlantılı nesnenin önizlemesini yenilediğinde, çerçeve hareket edebilir veya boyutunu değiştirebilir. Bu bağlantı için manuel güncellemeler talep etmek üzere [setUpdateAutomatic](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) metodunu `False` ile çağırın. Örnek, ilk slayttaki ilk şekil bir bağlantılı OLE çerçevesi olduğunda bu ayarı uygular.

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

## **Gömülü Dosyaları Çıkarma**

[getEmbeddedFileData](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) okuyarak orijinal baytları çıkarın ve çıktının adını belirlemek için [getEmbeddedFileExtension](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) kullanın. Bu örnek, ilk slayttaki üst düzey şekilleri tarar, bağlantılı nesneleri atlar ve her gömülü dosyayı geçerli dizine yazar. Şekil indeksi, aynı uzantıya sahip dosyaları ayırır.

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

## **Gömülü ve Bağlantılı OLE Nesnelerini Listeleme**

[getObjectProgId](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getObjectProgId) yöntemi, bir uygulama ile ilişkili OLE nesne türünü tanımlar. Örneğin, `Word.Document.12` bir Word belgesini tanımlar. Gömülü dosya uzantısı ayrı bir değerdir. ProgID yalnız başına, saklanan verinin biçimini veya geçerliliğini teyit edemez.

Örnek, `sample.pptx` içindeki her slaytı tarar ve iç içe gruplara girmek için [GroupShape.getShapes](https://reference.aspose.com/slides/python-java/aspose.slides/groupshape/#getShapes) metodunu izler. Her [OleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/) için slayt numarasını, [shape name](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink) ve özgün ProgID'yi yazdırır. Bilinmeyen bir ProgID, saklandığı gibi görüntülenir. Boş bir ProgID son sütunu boş bırakır. Örnek, OLE içeriğini çıkarmadan, açmadan veya etkinleştirmeden yalnızca meta verileri okur.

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

## **SSS**

**OLE nesnesini PDF veya resim olarak dışa aktardığımda ne görünür?**

Dışa aktarma, slaytta görünen simgeyi veya önizleme resmini gösterir. Görünümünü kontrol etmek için dışa aktarmadan önce özel bir önizleme ayarlayın. Gömülü dosyayı PDF eki olarak eklemek için [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/python-java/aspose.slides/pdfoptions/#setIncludeOleData) metodunu `True` ile çağırın. Bu seçenek varsayılan olarak kapalıdır. Bkz. [Preserve Embedded OLE Files as PDF Attachments](/slides/tr/python-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**PowerPoint'ta bir OLE çerçevesinde kazara değişiklikleri nasıl önleyebilirim?**

Çerçevenin taşınması veya yeniden boyutlandırılması gibi eylemleri kısıtlamak için [shape-level locks](/slides/tr/python-java/applying-protection-to-presentation/) uygulayın.

**Sunumu açtığımda bağlantılı bir Excel nesnesi neden hareket ediyor veya boyutu değişiyor?**

PowerPoint, bağlantılı çalışma sayfası aralığının boyutlarını kullanarak önizlemeyi yenileyebilir. Boyutların tutarlı kalmasını sağlamak için çerçeveyi aralığa uydurun veya aralığı sabit bir çerçeveye ölçekleyin ve eşleşen bir önizleme sağlayın. Bkz. [Working Solution for Worksheet Resizing](/slides/tr/python-java/working-solution-for-worksheet-resizing/).

**Bir PPTX sunumu, bağlantılı bir OLE nesnesi için göreli bir yol depolayabilir mi?**

Göreli yol yalnızca eski PPT biçiminde mevcuttur. PPTX için, alıcıların erişebileceği tam bir yol kullanın veya dosyayı sunuma gömün.