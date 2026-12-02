---
title: Python ile Sunumlarda OLE Nesnelerini Yönetme
linktitle: OLE Yönetimi
type: docs
weight: 40
url: /tr/python-net/manage-ole/
keywords:
- OLE nesnesi
- Nesne Bağlama ve Gömme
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
- Python
- Aspose.Slides
description: "Dosyaları göm, Excel çalışma kitaplarını bağla, OLE önizlemelerini güncelle ve Aspose.Slides for Python via .NET ile PowerPoint sunumlarından gömülü dosyaları çıkar."
---
## **Giriş**

Object Linking and Embedding (OLE), bir PowerPoint slaytının başka bir uygulamada oluşturulan bir nesneyi içermesini sağlar; örneğin bir Excel çalışma kitabından bir grafik gibi. Gömülü bir nesne verilerini sunumda depolar. Bağlantılı bir nesne dış bir dosyaya başvurur.

PowerPoint nesneyi bir simge olarak gösterebilir veya içeriğinin önizlemesini sunabilir. Nesneye çift tıklamak, ilişkili uygulama mevcut olduğunda düzenleme için etkinleştirir. [Python için .NET üzerinden Aspose.Slides](https://products.aspose.com/slides/python-net/) hem gömülü hem de bağlantılı nesneleri bir [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/) olarak temsil eder.

## **Slaytlara OLE Nesne Çerçeveleri Ekle**

Bir Excel çalışma kitabını grafik ile gömmek için, çalışma kitabı baytlarını ve `xlsx` uzantısını [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/)’a geçirin. Uzantı dosya tipini tanımlar, böylece PowerPoint ilişkili uygulamayı seçebilir. Bu örnekte, [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) çalışma kitabını ilk slayta yerleştirir ve çerçeveyi slaytı kapsayacak şekilde boyutlandırır.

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

### **Bağlantılı OLE Nesne Çerçeveleri Ekle**

[add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/)’nin bağlantılı aşırı yüklemesi bir OLE sınıf tanımlayıcısı ve kaynak dosyanın yolunu alır. Burada, `Excel.Sheet.12` bir Excel çalışma kitabını tanımlar. Örnek, ilk slaytın üst ve sol kenarlarından 20 nokta uzaklıkta 200 × 150 puanlık bir çerçeve yerleştirir. Çalışma kitabı, PowerPoint’in açabilmesi için kaydedilen yolda erişilebilir olmalıdır.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    workbook_path = str(Path("book.xlsx").resolve())
    slide.shapes.add_ole_object_frame(20, 20, 200, 150, "Excel.Sheet.12", workbook_path)

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **OLE Nesne Çerçevelerine Erişim**

[embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/embedded_data/) kullanılarak gömülü bir OLE çerçevesinde depolanan dosya okunabilir. Bu örnek, ilk slayttaki ilk şekli inceler ve gömülü veri mevcut olduğunda dosya uzantısını ve bayt sayısını yazdırır.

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

### **Bağlantılı OLE Nesne Çerçeve Özelliklerine Erişim**

Bağlantılı bir çerçeve için [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/) **True** değerine sahiptir ve [link_path_long](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_long/) kaynak dosyayı gösterir. Örnek, ilk slayttaki ilk şeklin kaydedilen yolunu yazdırır. Bir PPT sunumu ayrıca [link_path_relative](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_relative/) içinde bir göreli yolu depolayabilir; bu örnek kullanılabilir olduğunda göreli yolu da yazar.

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

## **OLE Nesne Verilerini Değiştir**

{{% alert color="info" title="Note" %}}
Bu örnek, gömülü çalışma kitabını düzenlemek için [Python için .NET üzerinden Aspose.Cells](https://docs.aspose.com/cells/python-net/) kullanır.
{{% /alert %}}

Örnek, ilk slayttaki ilk şeklde gömülü bir XLSX çalışma kitabı beklentisi içindedir. Çalışma kitabını bellekten açar, ilk çalışma sayfasındaki E1:E4 hücrelerine bir etiket ve üç değer yazar, ardından çalışma kitabını XLSX biçiminde bellekte geri kaydeder. [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) çerçevede depolanan veriyi değiştirir, böylece düzenlenen hücreler gömülü çalışma kitabı açıldığında kullanılabilir olur.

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

## **Slaytlara Diğer Dosya Türlerini Göm**

HTML belgelerini, PDF’leri ve ZIP arşivlerini de gömebilirsiniz. Bu örnek, [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) kullanarak bir HTML belgesi ve bir ZIP arşivini ayrı çerçeveler içinde ilk slayta yerleştirir. [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) `True` olarak ayarlandığında, her dosya bir simge olarak gösterilir; okuyucu bu simgeye çift tıklayarak ilişkili uygulamada açabilir.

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

## **Gömülü Nesneler İçin Dosya Türlerini Ayarla**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/)’daki uzantı, sağlanan baytların formatını açıklar. İlk slayttaki ilk şekil zaten hatalı bir uzantıya sahip bir ZIP arşivi içeriyorsa, türünü düzeltmek için [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) kullanın. Örnek, mevcut uzantıyı yazar ve aynı arşiv baytlarını `zip` uzantısıyla kaydeder.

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

## **Gömülü Nesneler İçin Simge Görüntüleri ve Başlıkları Ayarla**

Gömülü bir nesnenin simgesini özelleştirmek için sunumun resim koleksiyonundan bir resmi [substitute_picture_format](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_format/)’a atayın ve başlığı [substitute_picture_title](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_title/) ile ayarlayın. Örnek, ilk slayttaki ilk şekil için bir PNG resmi kullanır ve simgeyi ve başlığı göstermek için [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/)’ı etkinleştirir.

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

## **Bir OLE Nesne Çerçevesinin Yeniden Boyutlandırılmasını ve Yeniden Konumlandırılmasını Önle**

PowerPoint bir bağlantılı nesnenin önizlemesini yenilediğinde çerçeve hareket edebilir veya boyutu değişebilir. Bu bağlantı için manuel güncellemeler talep etmek üzere [update_automatic](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/update_automatic/) `False` olarak ayarlanır. Örnek, bağlantılı bir OLE çerçevesi olduğunda bu ayarı ilk slayttaki ilk şekle uygular.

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

## **Gömülü Dosyaları Çıkart**

[embedded_file_data](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_data/) okunarak orijinal baytlar elde edilir ve [embedded_file_extension](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_extension/) kullanılarak çıktı adı belirlenir. Bu örnek, ilk slayttaki üst‑seviye şekilleri tarar, bağlantılı nesneleri atlar ve her gömülü dosyayı geçerli dizine yazar. Şekil indeksi, aynı uzantıya sahip dosyaları ayırt eder.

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

## **Gömülü ve Bağlantılı OLE Nesnelerini Listele**

[object_prog_id](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/object_prog_id/) özelliği, bir uygulamayla ilişkili OLE nesne tipini tanımlar. Örneğin, `Word.Document.12` bir Word belgesini gösterir. Gömülü dosya uzantısı ayrı bir değerdir. ProgID yalnız başına depolanan verinin formatını veya geçerliliğini doğrulamaz.

Örnek, `sample.pptx` içindeki tüm slaytları tarar ve [GroupShape.shapes](https://reference.aspose.com/slides/python-net/aspose.slides/groupshape/shapes/) aracılığıyla iç içe gruplara iner. Her [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/) için slayt numarasını, [shape name](https://reference.aspose.com/slides/python-net/aspose.slides/shape/name/), [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/) ve orijinal ProgID’yi yazar. Tanınmayan bir ProgID olduğu gibi gösterilir. Boş bir ProgID son sütunu boş bırakır. Örnek yalnızca meta verileri okur; OLE içeriğini çıkartmaz, açmaz veya etkinleştirmez.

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

## **SSS**

**OLE nesnesini PDF veya bir görüntüye dışa aktarırken ne görünür?**  
Dışa aktarma, slaytta görünen simgeyi veya önizleme resmini gösterir. Görünümünü kontrol etmek için dışa aktarmadan önce özel bir önizleme ayarlayın. Gömülü dosyayı PDF eki olarak eklemek için [PdfOptions.include_ole_data](https://reference.aspose.com/slides/python-net/aspose.slides.export/pdfoptions/include_ole_data/) özelliğini etkinleştirin. Bu seçenek varsayılan olarak devre dışıdır. Ayrıntılar için [Preserve Embedded OLE Files as PDF Attachments](/slides/tr/python-net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments) bölümüne bakın.

**PowerPoint’te bir OLE çerçevesinde yanlışlıkla değişiklik yapılmasını nasıl önleyebilirim?**  
[shape-level locks](/slides/tr/python-net/applying-protection-to-presentation/) uygulayarak çerçevenin taşınması veya yeniden boyutlandırılması gibi eylemleri kısıtlayabilirsiniz.

**Bağlantılı bir Excel nesnesi, sunumu açtığımda neden hareket eder veya boyutu değişir?**  
PowerPoint, önizlemeyi bağlantılı çalışma sayfası aralığının boyutlarıyla yenileyebilir. Boyutların tutarlı kalması için çerçeveyi aralığa sığdırın veya aralığı sabit bir çerçeveye ölçekleyin ve eşleşen bir önizleme sağlayın. Çözüm için [Working Solution for Worksheet Resizing](/slides/tr/python-net/working-solution-for-worksheet-resizing/) bölümüne bakın.

**Bir PPTX sunumu, bağlantılı bir OLE nesnesi için göreli bir yol depolayabilir mi?**  
Göreli yol yalnızca eski PPT formatında bulunur. PPTX için alıcıların erişebileceği tam bir yol kullanın veya dosyayı sunuma gömün.