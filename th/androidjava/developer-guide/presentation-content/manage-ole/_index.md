---
title: จัดการวัตถุ OLE ในงานนำเสนอบน Android
linktitle: จัดการ OLE
type: docs
weight: 40
url: /th/androidjava/manage-ole/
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
- แก้ไข OLE
- ไอคอน OLE
- ชื่อ OLE
- สกัด OLE
- สกัดวัตถุ
- สกัดไฟล์
- PowerPoint
- การนำเสนอ
- Android
- Java
- Aspose.Slides
description: "ฝังไฟล์, เชื่อมโยงเวิร์กบุ๊ก Excel, อัปเดตภาพตัวอย่าง OLE, และสกัดไฟล์ที่ฝังจากงานนำเสนอ PowerPoint ด้วย Aspose.Slides สำหรับ Android ผ่าน Java."
---
## **บทนำ**

Object Linking and Embedding (OLE) ทำให้สไลด์ PowerPoint สามารถบรรจุอ็อบเจกต์ที่สร้างจากแอปพลิเคชันอื่น เช่น แผนภูมิจากไฟล์ Excel การฝังออบเจกต์จะเก็บข้อมูลไว้ในงานนำเสนอ ส่วนออบเจกต์ที่เชื่อมโยงจะอ้างอิงไฟล์ภายนอก

PowerPoint สามารถแสดงออบเจกต์เป็นไอคอนหรือแสดงภาพตัวอย่างของเนื้อหา การคลิกสองครั้งที่ออบเจกต์จะเปิดใช้งานเพื่อแก้ไขเมื่อแอปพลิเคชันที่เกี่ยวข้องพร้อมใช้งาน [Aspose.Slides สำหรับ Android ผ่าน Java](https://products.aspose.com/slides/androidjava/) แสดงออบเจกต์ที่ฝังและที่เชื่อมโยงเป็น [OleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleobjectframe/)

## **เพิ่ม OLE Object Frames ลงในสไลด์**

เพื่อฝังไฟล์ Excel พร้อมแผนภูมิ ส่งไบต์ของเวิร์กบุ๊กและส่วนขยาย `xlsx` ไปยัง [OleEmbeddedDataInfo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleembeddeddatainfo/)。ส่วนขยายช่วยระบุประเภทไฟล์เพื่อให้ PowerPoint เลือกแอปพลิเคชันที่เกี่ยวข้อง ตัวอย่างนี้ใช้ [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) วางเวิร์กบุ๊กบนสไลด์แรกและกำหนดขนาดเฟรมให้ครอบสไลด์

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

### **เพิ่ม Linked OLE Object Frames**

รูปแบบที่รับค่าเชื่อมโยงของ [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-java.lang.String-java.lang.String-) รับตัวระบุคลาส OLE และเส้นทางไฟล์ต้นฉบับ ที่นี่ `Excel.Sheet.12` ระบุเวิร์กบุ๊ก Excel ตัวอย่างวางเฟรมขนาด 200 × 150 พอยท์ ที่ห่างจากขอบบนและซ้ายของสไลด์แรก 20 พอยท์ เวิร์กบุ๊กต้องสามารถเข้าถึงได้ตามเส้นทางที่เก็บไว้เพื่อให้ PowerPoint เปิดได้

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

## **เข้าถึง OLE Object Frames**

ใช้ [getEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getEmbeddedData--) เพื่ออ่านไฟล์ที่เก็บไว้ในเฟรม OLE ที่ฝัง ตัวอย่างนี้ตรวจสอบรูปร่างแรกบนสไลด์แรกและพิมพ์ส่วนขยายไฟล์และจำนวนไบต์เมื่อมีข้อมูลฝังอยู่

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

### **เข้าถึงคุณสมบัติของ Linked OLE Object Frame**

สำหรับเฟรมที่เชื่อมโยง [isObjectLink](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#isObjectLink--) จะคืนค่า true และ [getLinkPathLong](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getLinkPathLong--) จะระบุตำแหน่งไฟล์ต้นฉบับ ตัวอย่างพิมพ์เส้นทางที่เก็บไว้สำหรับรูปร่างแรกบนสไลด์แรก PPT สามารถเก็บเส้นทางแบบสัมพันธ์ได้ ซึ่งตัวอย่างจะอ่านด้วย [getLinkPathRelative](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getLinkPathRelative--) และพิมพ์เมื่อมีค่า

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

## **เปลี่ยนข้อมูล OLE Object**

{{% alert color="info" title="หมายเหตุ" %}}
ตัวอย่างนี้ใช้ [Aspose.Cells สำหรับ Android ผ่าน Java](https://docs.aspose.com/cells/androidjava/) เพื่อแก้ไขเวิร์กบุ๊กที่ฝังอยู่
{{% /alert %}}

ตัวอย่างคาดว่าเวิร์กบุ๊ก XLSX จะถูกฝังในรูปร่างแรกของสไลด์แรก เปิดเวิร์กบุ๊กจากหน่วยความจำ เขียนป้ายและค่าต่าง ๆ ไปยังเซลล์ E1:E4 บนแผ่นงานแรก แล้วบันทึกเวิร์กบุ๊กกลับไปยังหน่วยความจำในรูปแบบ XLSX [setEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) จะแทนที่ข้อมูลที่เก็บในเฟรมเพื่อให้เซลล์ที่แก้ไขพร้อมใช้เมื่อเปิดเวิร์กบุ๊กที่ฝัง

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

## **ฝังไฟล์ประเภทอื่นในสไลด์**

คุณสามารถฝังเอกสาร HTML, PDF และไฟล์ ZIP ได้ ตัวอย่างนี้ใช้ [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) เพื่อวางเอกสาร HTML และไฟล์ ZIP ลงในเฟรมแยกกันบนสไลด์แรก การเรียก [setObjectIcon](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) พร้อม `true` จะแสดงแต่ละไฟล์เป็นไอคอนที่ผู้อ่านสามารถคลิกสองครั้งเพื่อเปิดด้วยแอปพลิเคชันที่เกี่ยวข้อง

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

## **ตั้งค่าประเภทไฟล์สำหรับอ็อบเจกต์ที่ฝัง**

ส่วนขยายใน [OleEmbeddedDataInfo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleembeddeddatainfo/) อธิบายรูปแบบของไบต์ที่ให้ไว้ หากรูปร่างแรกบนสไลด์แรกมีไฟล์ ZIP ที่ส่วนขยายผิดพลาด ให้ใช้ [setEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) แก้ไขประเภท ตัวอย่างพิมพ์ส่วนขยายปัจจุบันและบันทึกไบต์ของไฟล์เดียวกันโดยใช้ส่วนขยาย `zip`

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

## **ตั้งค่ารูปไอคอนและหัวเรื่องสำหรับอ็อบเจกต์ที่ฝัง**

เพื่อกำหนดไอคอนสำหรับอ็อบเจกต์ที่ฝัง ให้กำหนดรูปภาพจากคอลเลกชันรูปภาพของงานนำเสนอผ่านรูปแบบภาพที่ได้จาก [getSubstitutePictureFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getSubstitutePictureFormat--) และตั้งค่าคำอธิบายด้วย [setSubstitutePictureTitle](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setSubstitutePictureTitle-java.lang.String-) ตัวอย่างใช้รูป PNG สำหรับรูปร่างแรกบนสไลด์แรกและเรียก [setObjectIcon](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) ด้วย `true` เพื่อแสดงไอคอนและคำอธิบาย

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

## **ป้องกันไม่ให้ OLE Object Frame ถูกปรับขนาดหรือย้ายตำแหน่ง**

เมื่อ PowerPoint รีเฟรชภาพตัวอย่างของอ็อบเจกต์ที่เชื่อมโยง เฟรมอาจย้ายหรือเปลี่ยนขนาด เรียก [setUpdateAutomatic](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setUpdateAutomatic-boolean-) ด้วย `false` เพื่อขอการอัปเดตแบบแมนนวลสำหรับลิงก์นั้น ตัวอย่างใช้การตั้งค่านี้กับรูปร่างแรกบนสไลด์แรกเมื่อเป็นเฟรม OLE ที่เชื่อมโยง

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

## **สกัดไฟล์ที่ฝังอยู่**

อ่าน [getEmbeddedFileData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileData--) เพื่อสกัดไบต์ต้นฉบับและ [getEmbeddedFileExtension](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileExtension--) เพื่อตั้งชื่อตัวไฟล์ผลลัพธ์ ตัวอย่างสแกนรูปร่างระดับบนสุดบนสไลด์แรก ข้ามอ็อบเจกต์ที่เชื่อมโยง และบันทึกไฟล์ที่ฝังแต่ละไฟล์ลงในไดเรกทอรีปัจจุบัน ดัชนีรูปร่างช่วยแยกไฟล์ที่มีส่วนขยายเดียวกัน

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

## **รายการ OLE Object ที่ฝังและเชื่อมโยง**

เมธอด [getObjectProgId](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getObjectProgId--) ระบุประเภทอ็อบเจกต์ OLE ที่สัมพันธ์กับแอปพลิเคชัน ตัวอย่างเช่น `Word.Document.12` ระบุเอกสาร Word ส่วนขยายไฟล์ที่ฝังเป็นค่าที่แยกต่างหาก ProgID เพียงอย่างเดียวไม่สามารถยืนยันรูปแบบหรือความถูกต้องของข้อมูลที่เก็บได้

ตัวอย่างสแกนทุกสไลด์ใน `sample.pptx` และตาม [IGroupShape.getShapes](https://reference.aspose.com/slides/androidjava/com.aspose.slides/igroupshape/#getShapes--) เข้าไปในกลุ่มย่อย สำหรับแต่ละ [IOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/) จะพิมพ์หมายเลขสไลด์, [ชื่อรูปร่าง](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishape/#getName--), [isObjectLink](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#isObjectLink--) และ ProgID ดั้งเดิม ProgID ที่ไม่คุ้นเคยจะแสดงตามที่เก็บไว้ ProgID ว่างจะทำให้คอลัมน์สุดท้ายว่างเปล่า ตัวอย่างอ่านเฉพาะเมตาดาต้าโดยไม่สกัด, เปิด หรือเปิดใช้งานเนื้อหา OLE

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

## **FAQ**

**จะเห็นอะไรเมื่อส่งออก OLE Object เป็น PDF หรือรูปภาพ?**

การส่งออกจะแสดงไอคอนหรือภาพตัวอย่างที่ปรากฏบนสไลด์ เพื่อควบคุมการแสดงผล ให้ตั้งค่าตัวอย่างล่วงหน้าก่อนส่งออก หากต้องการรวมไฟล์ที่ฝังเป็นไฟล์แนบ PDF ให้เรียก [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/pdfoptions/#setIncludeOleData-boolean-) ด้วย `true` ตัวเลือกนี้ปิดอยู่เป็นค่าเริ่มต้น ดู [Preserve Embedded OLE Files as PDF Attachments](/slides/th/androidjava/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments)

**จะป้องกันการเปลี่ยนแปลงโดยบังเอิญของ OLE Frame ใน PowerPoint อย่างไร?**

ใช้ [shape-level locks](/slides/th/androidjava/applying-protection-to-presentation/) เพื่อจำกัดการกระทำเช่น การย้ายหรือการปรับขนาดของเฟรม

**ทำไมอ็อบเจกต์ Excel ที่เชื่อมโยงถึงย้ายหรือเปลี่ยนขนาดเมื่อเปิดงานนำเสนอ?**

PowerPoint อาจรีเฟรชภาพตัวอย่างโดยใช้ขนาดของช่วง Worksheet ที่เชื่อมโยง เพื่อให้ขนาดคงที่ ให้ปรับเฟรมให้พอดีกับช่วงหรือสเกลช่วงให้เข้ากับเฟรมคงที่และจัดเตรียมภาพตัวอย่างที่ตรงกัน ดู [Working Solution for Worksheet Resizing](/slides/th/androidjava/working-solution-for-worksheet-resizing/)

**PPTX สามารถเก็บเส้นทางสัมพันธ์สำหรับ OLE Object ที่เชื่อมโยงได้หรือไม่?**

เส้นทางสัมพันธ์มีเฉพาะในรูปแบบ PPT เก่า สำหรับ PPTX ให้ใช้เส้นทางเต็มที่ผู้รับสามารถเข้าถึงได้ หรือฝังไฟล์ลงในงานนำเสนอ