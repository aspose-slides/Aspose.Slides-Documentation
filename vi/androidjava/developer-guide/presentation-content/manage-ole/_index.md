---
title: Quản lý Đối tượng OLE trong Bản trình bày trên Android
linktitle: Quản lý OLE
type: docs
weight: 40
url: /vi/androidjava/manage-ole/
keywords:
- Đối tượng OLE
- Liên kết và Nhúng đối tượng
- Thêm OLE
- Nhúng OLE
- Thêm đối tượng
- Nhúng đối tượng
- Thêm tệp
- Nhúng tệp
- Đối tượng liên kết
- Tệp liên kết
- Thay đổi OLE
- Biểu tượng OLE
- Tiêu đề OLE
- Trích xuất OLE
- Trích xuất đối tượng
- Trích xuất tệp
- PowerPoint
- Bản trình bày
- Android
- Java
- Aspose.Slides
description: "Nhúng tệp, liên kết workbook Excel, cập nhật bản xem trước OLE và trích xuất tệp nhúng từ bản trình bày PowerPoint với Aspose.Slides cho Android qua Java."
---
## **Introduction**

Object Linking and Embedding (OLE) cho phép một slide PowerPoint chứa một đối tượng được tạo trong ứng dụng khác, chẳng hạn như biểu đồ từ một workbook Excel. Đối tượng nhúng lưu trữ dữ liệu của nó trong bản trình bày. Đối tượng được liên kết tham chiếu tới một tệp bên ngoài.

PowerPoint có thể hiển thị đối tượng dưới dạng biểu tượng hoặc hiển thị bản xem trước nội dung của nó. Nhấp đúp vào đối tượng sẽ kích hoạt chế độ chỉnh sửa khi ứng dụng liên quan khả dụng. [Aspose.Slides for Android via Java](https://products.aspose.com/slides/androidjava/) đại diện cho cả đối tượng nhúng và liên kết dưới dạng một [OleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleobjectframe/).

## **Thêm Khung Đối Tượng OLE vào Slide**

Để nhúng một workbook Excel có biểu đồ, truyền byte của workbook và phần mở rộng `xlsx` cho [OleEmbeddedDataInfo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleembeddeddatainfo/). Phần mở rộng xác định loại tệp để PowerPoint có thể chọn ứng dụng liên quan. Trong ví dụ này, [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) đặt workbook trên slide đầu tiên và điều chỉnh kích thước khung để bao phủ slide.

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

### **Thêm Khung Đối Tượng OLE Liên Kết**

Phiên bản overload liên kết của [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-java.lang.String-java.lang.String-) nhận một định danh lớp OLE và đường dẫn tới tệp nguồn. Ở đây, `Excel.Sheet.12` xác định một workbook Excel. Ví dụ đặt một khung 200 × 150 điểm cách 20 điểm từ mép trên và mép trái của slide đầu tiên. Workbook phải vẫn có thể truy cập được tại đường dẫn đã lưu để PowerPoint có thể mở nó.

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

## **Truy cập Khung Đối Tượng OLE**

Sử dụng [getEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getEmbeddedData--) để đọc tệp được lưu trong một khung OLE nhúng. Ví dụ này kiểm tra hình dạng đầu tiên trên slide đầu tiên và in ra phần mở rộng tệp và số byte khi dữ liệu nhúng khả dụng.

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

### **Truy cập Thuộc tính Khung Đối Tượng OLE Liên Kết**

Đối với một khung liên kết, [isObjectLink](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#isObjectLink--) trả về true và [getLinkPathLong](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getLinkPathLong--) xác định tệp nguồn. Ví dụ in ra đường dẫn đã lưu cho hình dạng đầu tiên trên slide đầu tiên. Một bản trình bày PPT cũng có thể lưu một đường dẫn tương đối, mà ví dụ đọc bằng [getLinkPathRelative](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getLinkPathRelative--) và in ra khi có.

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

## **Thay đổi Dữ liệu Đối Tượng OLE**

{{% alert color="info" title="Note" %}}
Ví dụ này sử dụng [Aspose.Cells for Android via Java](https://docs.aspose.com/cells/androidjava/) để chỉnh sửa workbook nhúng.
{{% /alert %}}

Ví dụ mong đợi một workbook XLSX nhúng trong hình dạng đầu tiên trên slide đầu tiên. Nó mở workbook từ bộ nhớ, ghi một nhãn và ba giá trị vào các ô E1:E4 trên worksheet đầu tiên, và lưu workbook lại vào bộ nhớ ở định dạng XLSX. [setEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) thay thế dữ liệu được lưu trong khung để các ô đã chỉnh sửa có sẵn khi mở workbook nhúng.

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

## **Nhúng Các Loại Tệp Khác vào Slide**

Bạn cũng có thể nhúng tài liệu HTML, PDF và tệp ZIP. Ví dụ này sử dụng [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) để đặt một tài liệu HTML và một tệp ZIP trong các khung riêng biệt trên slide đầu tiên. Gọi [setObjectIcon](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) với `true` hiển thị mỗi tệp dưới dạng biểu tượng mà người đọc có thể nhấp đúp để mở trong ứng dụng liên quan.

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

## **Đặt Kiểu Tệp cho Đối Tượng Nhúng**

Phần mở rộng trong [OleEmbeddedDataInfo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleembeddeddatainfo/) mô tả định dạng của các byte được cung cấp. Nếu hình dạng đầu tiên trên slide đầu tiên đã chứa một tệp ZIP với phần mở rộng không đúng, hãy sử dụng [setEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) để sửa kiểu của nó. Ví dụ in ra phần mở rộng hiện tại và lưu các byte của cùng một tệp archive với phần mở rộng `zip`.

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

## **Đặt Hình Ảnh Biểu Tượng và Tiêu Đề cho Đối Tượng Nhúng**

Để tùy chỉnh biểu tượng cho một đối tượng nhúng, gán một hình ảnh từ bộ sưu tập hình ảnh của bản trình chiếu thông qua định dạng hình ảnh trả về bởi [getSubstitutePictureFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getSubstitutePictureFormat--) và đặt chú thích bằng [setSubstitutePictureTitle](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setSubstitutePictureTitle-java.lang.String-). Ví dụ sử dụng một hình PNG cho hình dạng đầu tiên trên slide đầu tiên và gọi [setObjectIcon](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) với `true` để hiển thị biểu tượng và chú thích.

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

## **Ngăn Không Cho Khung Đối Tượng OLE Bị Thay Đổi Kích Thước và Vị Trí**

Khi PowerPoint làm mới bản xem trước của đối tượng liên kết, khung có thể di chuyển hoặc thay đổi kích thước. Gọi [setUpdateAutomatic](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setUpdateAutomatic-boolean-) với `false` để yêu cầu cập nhật thủ công cho liên kết đó. Ví dụ áp dụng cài đặt này cho hình dạng đầu tiên trên slide đầu tiên khi nó là một khung OLE liên kết.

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

## **Trích xuất Các Tệp Nhúng**

Đọc [getEmbeddedFileData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileData--) để trích xuất các byte gốc và [getEmbeddedFileExtension](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileExtension--) để đặt tên cho đầu ra. Ví dụ này quét các hình dạng cấp cao nhất trên slide đầu tiên, bỏ qua các đối tượng liên kết, và ghi mỗi tệp nhúng vào thư mục hiện tại. Chỉ số hình dạng phân biệt các tệp có cùng phần mở rộng.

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

## **Liệt kê Các Đối Tượng OLE Nhúng và Liên Kết**

Phương thức [getObjectProgId](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getObjectProgId--) xác định loại đối tượng OLE liên quan đến một ứng dụng. Ví dụ, `Word.Document.12` xác định một tài liệu Word. Phần mở rộng tệp nhúng là một giá trị riêng. ProgID đơn độc không thể xác nhận định dạng hoặc tính hợp lệ của dữ liệu đã lưu.

Ví dụ quét mọi slide trong `sample.pptx` và theo [IGroupShape.getShapes](https://reference.aspose.com/slides/androidjava/com.aspose.slides/igroupshape/#getShapes--) vào các nhóm lồng nhau. Đối với mỗi [IOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/), nó in ra số slide, [shape name](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishape/#getName--), [isObjectLink](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#isObjectLink--), và ProgID gốc. Một ProgID không quen thuộc sẽ xuất hiện như đã lưu. Một ProgID trống sẽ để cột cuối cùng trống. Ví dụ chỉ đọc siêu dữ liệu, mà không trích xuất, mở hoặc kích hoạt nội dung OLE.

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

## **Câu Hỏi Thường Gặp**

**Khi tôi xuất một đối tượng OLE sang PDF hoặc hình ảnh, sẽ xuất hiện gì?**

Kết xuất hiển thị biểu tượng hoặc hình ảnh xem trước hiện trên slide. Để kiểm soát diện mạo của nó, hãy đặt trước một bản xem trước tùy chỉnh trước khi xuất. Để bao gồm tệp nhúng như một tệp đính kèm PDF, gọi [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/pdfoptions/#setIncludeOleData-boolean-) với `true`. Tùy chọn này mặc định bị tắt. Xem [Preserve Embedded OLE Files as PDF Attachments](/slides/vi/androidjava/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Làm thế nào để ngăn việc thay đổi vô tình một khung OLE trong PowerPoint?**

Áp dụng [shape-level locks](/slides/vi/androidjava/applying-protection-to-presentation/) để hạn chế các hành động như di chuyển hoặc thay đổi kích thước khung.

**Tại sao một đối tượng Excel liên kết lại di chuyển hoặc thay đổi kích thước khi tôi mở bản trình bày?**

PowerPoint có thể làm mới bản xem trước bằng cách sử dụng kích thước của phạm vi bảng tính liên kết. Để giữ kích thước nhất quán, hãy điều chỉnh khung vừa với phạm vi hoặc thu nhỏ phạm vi vào một khung cố định và cung cấp bản xem trước phù hợp. Xem [Working Solution for Worksheet Resizing](/slides/vi/androidjava/working-solution-for-worksheet-resizing/).

**Bản trình bày PPTX có thể lưu một đường dẫn tương đối cho một đối tượng OLE liên kết không?**

Đường dẫn tương đối chỉ có sẵn trong định dạng PPT cũ. Đối với PPTX, hãy sử dụng đường dẫn đầy đủ mà người nhận có thể truy cập hoặc nhúng tệp vào bản trình bày.