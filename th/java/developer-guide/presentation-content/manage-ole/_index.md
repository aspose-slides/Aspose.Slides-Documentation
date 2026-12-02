---
title: จัดการวัตถุ OLE ในการนำเสนอด้วย Java
linktitle: จัดการ OLE
type: docs
weight: 40
url: /th/java/manage-ole/
keywords:
- วัตถุ OLE
- การเชื่อมโยงและฝังวัตถุ
- เพิ่ม OLE
- ฝัง OLE
- เพิ่มวัตถุ
- ฝังวัตถุ
- เพิ่มไฟล์
- ฝังไฟล์
- วัตถุที่เชื่อมโยง
- ไฟล์ที่เชื่อมโยง
- เปลี่ยน OLE
- ไอคอน OLE
- ชื่อ OLE
- สกัด OLE
- สกัดวัตถุ
- สกัดไฟล์
- PowerPoint
- การนำเสนอ
- Java
- Aspose.Slides
description: "ฝังไฟล์, เชื่อมโยงสมุดงาน Excel, อัปเดตการแสดงตัวอย่าง OLE, และสกัดไฟล์ที่ฝังจากการนำเสนอ PowerPoint ด้วย Aspose.Slides สำหรับ Java."
---
## **บทนำ**

Object Linking and Embedding (OLE) ทำให้สไลด์ PowerPoint สามารถบรรจวัตถุที่สร้างจากแอปพลิเคชันอื่น เช่น แผนภูมิกจากสมุดงาน Excel ได้ วัตถุแบบฝัง (embedded) จะเก็บข้อมูลไว้ในงานนำเสนอ ส่วนวัตถุแบบเชื่อมโยง (linked) จะอ้างอิงถึงไฟล์ภายนอก

PowerPoint สามารถแสดงวัตถุเป็นไอคอนหรือแสดงภาพตัวอย่างของเนื้อหาได้ การคลิกสองครั้งที่วัตถุจะทำให้มันเปิดเพื่อแก้ไขเมื่อแอปพลิเคชันที่เกี่ยวข้องพร้อมใช้งาน

[Aspose.Slides for Java](https://products.aspose.com/slides/java/) แสดงวัตถุที่ฝังและเชื่อมโยงเป็น [OleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/oleobjectframe/).

## **เพิ่มกรอบวัตถุ OLE ไปยังสไลด์**

เพื่อฝังสมุดงาน Excel ที่มีแผนภูมิ ให้ส่งไบต์ของสมุดงานและส่วนขยาย `xlsx` ไปยัง [OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/). ส่วนขยายจะระบุประเภทไฟล์เพื่อให้ PowerPoint สามารถเลือกแอปพลิเคชันที่สัมพันธ์ได้ ในตัวอย่างนี้ [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) วางสมุดงานบนสไลด์แรกและปรับขนาดกรอบให้ครอบคลุมสไลด์

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.awt.geom.Dimension2D;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);
    Dimension2D slideSize = presentation.getSlideSize().getSize();

    byte[] bytes = Files.readAllBytes(Paths.get("book.xlsx"));
    OleEmbeddedDataInfo data = new OleEmbeddedDataInfo(bytes, "xlsx");
    slide.getShapes().addOleObjectFrame(0, 0, (float) slideSize.getWidth(), (float) slideSize.getHeight(), data);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **เพิ่มกรอบวัตถุ OLE ที่เชื่อมโยง**

เวอร์ชันที่เชื่อมโยงของ [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-java.lang.String-java.lang.String-) รับตัวระบุคลาส OLE และเส้นทางไปยังไฟล์ต้นทาง ที่นี่ `Excel.Sheet.12` ระบุสมุดงาน Excel ตัวอย่างวางกรอบขนาด 200 × 150 จุด ห่างจากขอบบนและซ้ายของสไลด์แรก 20 จุด สมุดงานต้องยังคงเข้าถึงได้ที่เส้นทางที่จัดเก็บเพื่อให้ PowerPoint สามารถเปิดได้

```java
import com.aspose.slides.*;
import java.nio.file.Paths;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    String workbookPath = Paths.get("book.xlsx").toAbsolutePath().normalize().toString();
    slide.getShapes().addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", workbookPath);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **เข้าถึงกรอบวัตถุ OLE**

ใช้ [getEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getEmbeddedData--) เพื่ออ่านไฟล์ที่เก็บในกรอบ OLE แบบฝัง ตัวอย่างนี้ตรวจสอบรูปทรงแรกบนสไลด์แรกและพิมพ์ส่วนขยายไฟล์และจำนวนไบต์เมื่อมีข้อมูลที่ฝังอยู่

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

### **เข้าถึงคุณสมบัติกรอบวัตถุ OLE ที่เชื่อมโยง**

สำหรับกรอบที่เชื่อมโยง，[isObjectLink](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#isObjectLink--) คืนค่า true และ [getLinkPathLong](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getLinkPathLong--) ระบุไฟล์ต้นทาง ตัวอย่างจะพิมพ์เส้นทางที่จัดเก็บสำหรับรูปทรงแรกบนสไลด์แรก พรีเซนเทชั่น PPT ยังสามารถเก็บเส้นทางสัมพัทธ์ได้ ซึ่งตัวอย่างจะอ่านด้วย [getLinkPathRelative](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getLinkPathRelative--) และพิมพ์เมื่อมี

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

## **เปลี่ยนข้อมูลวัตถุ OLE**

{{% alert color="info" title="Note" %}}
ตัวอย่างนี้ใช้ [Aspose.Cells for Java](https://docs.aspose.com/cells/java/) เพื่อแก้ไขสมุดงานที่ฝัง
{{% /alert %}}

ตัวอย่างนี้คาดว่ามีสมุดงาน XLSX ที่ฝังอยู่ในรูปทรงแรกบนสไลด์แรก มันเปิดสมุดงานจากหน่วยความจำ เขียนป้ายชื่อและค่าสามค่าไปยังเซลล์ E1:E4 ในแผ่นงานแรก และบันทึกสมุดงานกลับไปยังหน่วยความจำในรูปแบบ XLSX [setEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) แทนที่ข้อมูลที่เก็บในกรอบเพื่อให้เซลล์ที่แก้ไขแล้วพร้อมใช้งานเมื่อเปิดสมุดงานที่ฝัง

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

## **ฝังประเภทไฟล์อื่นในสไลด์**

คุณสามารถฝังเอกสาร HTML, PDF, และไฟล์ ZIP ได้เช่นกัน ตัวอย่างนี้ใช้ [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) เพื่อวางเอกสาร HTML และไฟล์ ZIP แยกเป็นกรอบบนสไลด์แรก การเรียก [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) ด้วยค่า `true` จะแสดงแต่ละไฟล์เป็นไอคอนที่ผู้อ่านสามารถคลิกสองครั้งเพื่อเปิดในแอปพลิเคชันที่สัมพันธ์

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Paths;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    byte[] htmlBytes = Files.readAllBytes(Paths.get("sample.html"));
    OleEmbeddedDataInfo htmlData = new OleEmbeddedDataInfo(htmlBytes, "html");
    IOleObjectFrame htmlFrame = slide.getShapes().addOleObjectFrame(150, 120, 50, 50, htmlData);
    htmlFrame.setObjectIcon(true);

    byte[] zipBytes = Files.readAllBytes(Paths.get("sample.zip"));
    OleEmbeddedDataInfo zipData = new OleEmbeddedDataInfo(zipBytes, "zip");
    IOleObjectFrame zipFrame = slide.getShapes().addOleObjectFrame(150, 220, 50, 50, zipData);
    zipFrame.setObjectIcon(true);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **กำหนดประเภทไฟล์สำหรับวัตถุที่ฝัง**

ส่วนขยายใน [OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/) บรรยายรูปแบบของไบต์ที่ให้ หากรูปทรงแรกบนสไลด์แรกมีไฟล์ ZIP ที่ส่วนขยายไม่ถูกต้อง ให้ใช้ [setEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) เพื่อแก้ไขประเภท ตัวอย่างพิมพ์ส่วนขยายปัจจุบันและบันทึกไบต์ของไฟล์เดียวกันด้วยส่วนขยาย `zip`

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

## **ตั้งค่าภาพไอคอนและชื่อสำหรับวัตถุที่ฝัง**

เพื่อปรับแต่งไอคอนสำหรับวัตถุที่ฝัง ให้นำภาพจากคอลเลกชันภาพของงานนำเสนอผ่านรูปแบบภาพที่คืนค่าจาก [getSubstitutePictureFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getSubstitutePictureFormat--) และตั้งชื่อกับ [setSubstitutePictureTitle](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setSubstitutePictureTitle-java.lang.String-). ตัวอย่างใช้ภาพ PNG สำหรับรูปทรงแรกบนสไลด์แรกและเรียก [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) ด้วยค่า `true` เพื่อแสดงไอคอนและชื่อ

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Paths;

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

    byte[] imageBytes = Files.readAllBytes(Paths.get("image.png"));
    IPPImage iconImage = presentation.getImages().addImage(imageBytes);
    frame.setObjectIcon(true);
    frame.getSubstitutePictureFormat().getPicture().setImage(iconImage);
    frame.setSubstitutePictureTitle("Embedded workbook");

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **ป้องกันไม่ให้กรอบวัตถุ OLE ถูกปรับขนาดและย้ายตำแหน่ง**

เมื่อ PowerPoint รีเฟรชภาพตัวอย่างของวัตถุที่เชื่อมโยง กรอบอาจย้ายตำแหน่งหรือเปลี่ยนขนาด เรียก [setUpdateAutomatic](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setUpdateAutomatic-boolean-) ด้วยค่า `false` เพื่อขอการอัปเดตด้วยตนเองสำหรับลิงก์นั้น ตัวอย่างใช้การตั้งค่านี้กับรูปทรงแรกบนสไลด์แรกเมื่อเป็นกรอบ OLE ที่เชื่อมโยง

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

## **สกัดไฟล์ที่ฝัง**

อ่าน [getEmbeddedFileData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileData--) เพื่อสกัดไบต์ดั้งเดิมและ [getEmbeddedFileExtension](https://reference.aspose.com/slides/java/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileExtension--) เพื่อกำหนดชื่อไฟล์ผลลัพธ์ ตัวอย่างนี้สแกนรูปทรงระดับบนสุดบนสไลด์แรก ข้ามวัตถุที่เชื่อมโยง และเขียนไฟล์ที่ฝังแต่ละไฟล์ลงในไดเรกทอรีปัจจุบัน ดัชนีรูปทรงแยกไฟล์ที่มีส่วนขยายเดียวกัน

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Paths;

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
        Files.write(Paths.get(fileName), bytes);
        extracted++;
    }

    System.out.printf("Extracted %d embedded files.%n", extracted);
} finally {
    presentation.dispose();
}
```

## **รายการวัตถุ OLE ที่ฝังและเชื่อมโยง**

เมธอด [getObjectProgId](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getObjectProgId--) ระบุประเภทวัตถุ OLE ที่สัมพันธ์กับแอปพลิเคชัน ตัวอย่างเช่น `Word.Document.12` ระบุเอกสาร Word ส่วนขยายไฟล์ที่ฝังเป็นค่าแยกต่างหาก ProgID เพียงอย่างเดียวไม่สามารถยืนยันรูปแบบหรือความถูกต้องของข้อมูลที่เก็บได้

ตัวอย่างนี้สแกนทุกสไลด์ใน `sample.pptx` และตาม [IGroupShape.getShapes](https://reference.aspose.com/slides/java/com.aspose.slides/igroupshape/#getShapes--) ไปยังกลุ่มย่อย สำหรับแต่ละ [IOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/) จะพิมพ์หมายเลขสไลด์, [shape name](https://reference.aspose.com/slides/java/com.aspose.slides/ishape/#getName--), [isObjectLink](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#isObjectLink--), และ ProgID ดั้งเดิม ProgID ที่ไม่คุ้นเคยจะแสดงตามที่เก็บไว้ ProgID ว่างจะทำให้คอลัมน์สุดท้ายว่างเปล่า ตัวอย่างอ่านเฉพาะเมตาดาต้าโดยไม่สกัด, ไม่เปิด หรือไม่เปิดใช้งานเนื้อหา OLE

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

## **คำถามที่พบบ่อย**

**อะไรแสดงเมื่อฉันส่งออกวัตถุ OLE เป็น PDF หรือรูปภาพ?**

การส่งออกจะแสดงไอคอนหรือภาพตัวอย่างที่มองเห็นบนสไลด์ เพื่อควบคุมการแสดงให้ตั้งค่าตัวอย่างแบบกำหนดเองก่อนส่งออก หากต้องการรวมไฟล์ที่ฝังเป็นแนบใน PDF ให้เรียก [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/java/com.aspose.slides/pdfoptions/#setIncludeOleData-boolean-) ด้วยค่า `true` ตัวเลือกนี้ถูกปิดใช้งานโดยค่าเริ่มต้น ดู [Preserve Embedded OLE Files as PDF Attachments](/slides/th/java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**ฉันจะป้องกันการเปลี่ยนแปลงโดยไม่ตั้งใจของกรอบ OLE ใน PowerPoint ได้อย่างไร?**

ใช้ [shape-level locks](/slides/th/java/applying-protection-to-presentation/) เพื่อจำกัดการกระทำ เช่น การย้ายหรือปรับขนาดกรอบ

**ทำไมวัตถุ Excel ที่เชื่อมโยงจึงย้ายหรือเปลี่ยนขนาดเมื่อฉันเปิดพรีเซนเทชัน?**

PowerPoint อาจรีเฟรชภาพตัวอย่างโดยใช้มิติของช่วงงานชีตที่เชื่อมโยง เพื่อให้มิติสม่ำเสมอ ให้ปรับกรอบให้พอดีกับช่วงหรือปรับขนาดช่วงให้เข้ากับกรอบคงที่และจัดเตรียมภาพตัวอย่างที่ตรงกัน ดู [Working Solution for Worksheet Resizing](/slides/th/java/working-solution-for-worksheet-resizing/).

**พรีเซนเทชัน PPTX สามารถเก็บเส้นทางสัมพันธ์สำหรับวัตถุ OLE ที่เชื่อมโยงได้หรือไม่?**

เส้นทางสัมพันธ์มีได้เฉพาะในรูปแบบ PPT เก่า สำหรับ PPTX ให้ใช้เส้นทางเต็มที่ผู้รับสามารถเข้าถึงได้หรือฝังไฟล์ไว้ในพรีเซนเทชัน