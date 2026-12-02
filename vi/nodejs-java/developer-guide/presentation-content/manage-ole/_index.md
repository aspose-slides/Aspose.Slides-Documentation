---
title: Quản lý Đối tượng OLE trong Bản trình chiếu bằng JavaScript
linktitle: Quản lý OLE
type: docs
weight: 40
url: /vi/nodejs-java/manage-ole/
keywords:
- Đối tượng OLE
- Liên kết & Nhúng Đối tượng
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
- Bản trình chiếu
- Node.js
- JavaScript
- Aspose.Slides
description: "Nhúng tệp, liên kết sổ làm việc Excel, cập nhật bản xem trước OLE, và trích xuất các tệp nhúng từ các bản trình chiếu PowerPoint với Aspose.Slides cho Node.js qua Java."
---
## **Giới thiệu**

Object Linking and Embedding (OLE) cho phép một slide PowerPoint chứa một đối tượng được tạo trong ứng dụng khác, chẳng hạn như biểu đồ từ một sổ Excel. Đối tượng nhúng lưu dữ liệu của nó trong bản trình chiếu. Đối tượng liên kết tham chiếu đến một tệp bên ngoài.

PowerPoint có thể hiển thị đối tượng dưới dạng biểu tượng hoặc hiển thị bản xem trước nội dung của nó. Nhấp đúp vào đối tượng sẽ kích hoạt chế độ chỉnh sửa khi ứng dụng liên quan có sẵn. [Aspose.Slides for Node.js via Java](https://products.aspose.com/slides/nodejs-java/) biểu diễn cả đối tượng nhúng và liên kết dưới dạng một [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/).

## **Thêm Khung Đối Tượng OLE vào Slide**

Để nhúng một sổ Excel có biểu đồ, truyền các byte của sổ và phần mở rộng `xlsx` cho [OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/). Phần mở rộng xác định loại tệp để PowerPoint có thể chọn ứng dụng liên quan. Trong ví dụ này, [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) đặt sổ vào slide đầu tiên và điều chỉnh kích thước khung để phủ toàn bộ slide.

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

### **Thêm Khung Đối Tượng OLE Liên Kết**

Phiên bản liên kết của [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) nhận một định danh lớp OLE và đường dẫn đến tệp nguồn. Ở đây, `Excel.Sheet.12` xác định một sổ Excel. Ví dụ đặt một khung 200 × 150 điểm, cách 20 điểm từ mép trên và trái của slide đầu tiên. Sổ phải vẫn có thể truy cập tại đường dẫn đã lưu để PowerPoint có thể mở nó.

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

## **Truy cập Khung Đối Tượng OLE**

Sử dụng [getEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getEmbeddedData) để đọc tệp được lưu trong một khung OLE nhúng. Ví dụ này kiểm tra hình dạng đầu tiên trên slide đầu tiên và in ra phần mở rộng tệp và số byte khi dữ liệu nhúng có sẵn.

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

### **Truy cập Thuộc tính Khung Đối Tượng OLE Liên Kết**

Đối với một khung liên kết, [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink) trả về true và [getLinkPathLong](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathLong) xác định tệp nguồn. Ví dụ in ra đường dẫn đã lưu cho hình dạng đầu tiên trên slide đầu tiên. Một bản trình chiếu PPT cũng có thể lưu một đường dẫn tương đối, mà ví dụ đọc bằng [getLinkPathRelative](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathRelative) và in ra khi có.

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

## **Thay đổi Dữ liệu Đối Tượng OLE**

{{% alert color="info" title="Note" %}}
Ví dụ này sử dụng [Aspose.Cells for Java](https://docs.aspose.com/cells/java/) để chỉnh sửa sổ Excel nhúng. Đặt tệp JAR của Aspose.Cells trong thư mục làm việc với tên `aspose-cells.jar` để ví dụ có thể thêm nó vào classpath trước khi tải Aspose.Slides.
{{% /alert %}}

Ví dụ mong đợi một sổ XLSX nhúng trong hình dạng đầu tiên trên slide đầu tiên. Nó mở sổ từ bộ nhớ, ghi một nhãn và ba giá trị vào các ô E1:E4 trên trang tính đầu tiên, và lưu sổ trở lại bộ nhớ ở định dạng XLSX. [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) thay thế dữ liệu lưu trong khung để các ô đã chỉnh sửa có sẵn khi sổ nhúng được mở.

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

## **Nhúng Các Loại Tệp Khác vào Slide**

Bạn cũng có thể nhúng tài liệu HTML, PDF và tệp ZIP. Ví dụ này sử dụng [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) để đặt một tài liệu HTML và một tệp ZIP vào các khung riêng biệt trên slide đầu tiên. Gọi [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) với `true` hiển thị mỗi tệp dưới dạng biểu tượng mà người đọc có thể nhấp đúp để mở trong ứng dụng liên quan.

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

## **Đặt Loại Tệp cho Các Đối Tượng Nhúng**

Phần mở rộng trong [OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/) mô tả định dạng của các byte được cung cấp. Nếu hình dạng đầu tiên trên slide đầu tiên đã chứa một tệp ZIP với phần mở rộng không chính xác, hãy sử dụng [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) để sửa loại của nó. Ví dụ in ra phần mở rộng hiện tại và lưu lại các byte của cùng một tệp ZIP với phần mở rộng `zip`.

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

## **Đặt Hình Ảnh Biểu Tượng và Tiêu Đề cho Các Đối Tượng Nhúng**

Để tùy chỉnh biểu tượng cho một đối tượng nhúng, gán một hình ảnh từ bộ sưu tập hình ảnh của bản trình chiếu thông qua định dạng hình ảnh trả về bởi [getSubstitutePictureFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) và đặt chú thích bằng [setSubstitutePictureTitle](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle). Ví dụ sử dụng một ảnh PNG cho hình dạng đầu tiên trên slide đầu tiên và gọi [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) với `true` để hiển thị biểu tượng và chú thích.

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

## **Ngăn Khung Đối Tượng OLE Bị Thay Đổi Kích Thước và Vị Trí**

Khi PowerPoint làm mới bản xem trước của đối tượng liên kết, khung có thể di chuyển hoặc thay đổi kích thước. Gọi [setUpdateAutomatic](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) với `false` để yêu cầu cập nhật thủ công cho liên kết đó. Ví dụ áp dụng cài đặt này cho hình dạng đầu tiên trên slide đầu tiên khi nó là một khung OLE liên kết.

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

## **Trích Xuất Các Tệp Nhúng**

Đọc [getEmbeddedFileData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) để trích xuất các byte gốc và [getEmbeddedFileExtension](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) để đặt tên cho kết quả. Ví dụ này quét các hình dạng cấp cao nhất trên slide đầu tiên, bỏ qua các đối tượng liên kết, và ghi mỗi tệp nhúng vào thư mục hiện tại. Chỉ mục hình dạng phân biệt các tệp có cùng phần mở rộng.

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

## **Liệt Kê Các Đối Tượng OLE Nhúng và Liên Kết**

Phương thức [getObjectProgId](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getObjectProgId) xác định loại đối tượng OLE liên kết với một ứng dụng. Ví dụ, `Word.Document.12` xác định một tài liệu Word. Phần mở rộng tệp nhúng là một giá trị riêng. ProgID một mình không thể xác nhận định dạng hoặc tính hợp lệ của dữ liệu đã lưu.

Ví dụ này quét mọi slide trong `sample.pptx` và theo [GroupShape.getShapes](https://reference.aspose.com/slides/nodejs-java/aspose.slides/groupshape/#getShapes) vào các nhóm lồng nhau. Đối với mỗi [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/), nó in ra số slide, [shape name](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink), và ProgID gốc. Một ProgID không quen thuộc sẽ hiển thị như đã lưu. ProgID trống để lại cột cuối cùng trống. Ví dụ chỉ đọc siêu dữ liệu, không trích xuất, mở hoặc kích hoạt nội dung OLE.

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

## **Câu hỏi thường gặp**

**Điều gì hiển thị khi tôi xuất một đối tượng OLE sang PDF hoặc hình ảnh?**

Việc xuất hiển thị biểu tượng hoặc hình ảnh xem trước hiện trên slide. Để kiểm soát cách hiển thị, đặt một bản xem trước tùy chỉnh trước khi xuất. Để bao gồm tệp nhúng như một tệp đính kèm PDF, gọi [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/pdfoptions/#setIncludeOleData) với `true`. Tùy chọn này mặc định bị tắt. Xem [Preserve Embedded OLE Files as PDF Attachments](/slides/vi/nodejs-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Làm thế nào để tôi ngăn ngừa các thay đổi tình cờ đối với khung OLE trong PowerPoint?**

Áp dụng [shape-level locks](/slides/vi/nodejs-java/applying-protection-to-presentation/) để hạn chế các thao tác như di chuyển hoặc thay đổi kích thước khung.

**Tại sao một đối tượng Excel liên kết lại di chuyển hoặc thay đổi kích thước khi tôi mở bản trình chiếu?**

PowerPoint có thể làm mới bản xem trước bằng cách sử dụng kích thước của phạm vi bảng tính liên kết. Để giữ kích thước nhất quán, hãy điều chỉnh khung cho phù hợp với phạm vi hoặc co giãn phạm vi vào một khung cố định và cung cấp bản xem trước phù hợp. Xem [Working Solution for Worksheet Resizing](/slides/vi/nodejs-java/working-solution-for-worksheet-resizing/).

**Liệu một bản trình chiếu PPTX có thể lưu đường dẫn tương đối cho một đối tượng OLE liên kết không?**

Đường dẫn tương đối chỉ có sẵn trong định dạng PPT cũ. Đối với PPTX, hãy sử dụng đường dẫn đầy đủ mà người nhận có thể truy cập hoặc nhúng tệp vào bản trình chiếu.