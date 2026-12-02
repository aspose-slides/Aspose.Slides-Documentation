---
title: Quản lý các Đối tượng OLE trong Bản trình chiếu bằng PHP
linktitle: Quản lý OLE
type: docs
weight: 40
url: /vi/php-java/manage-ole/
keywords:
- đối tượng OLE
- Liên kết & Nhúng Đối tượng
- thêm OLE
- nhúng OLE
- thêm đối tượng
- nhúng đối tượng
- thêm tệp
- nhúng tệp
- đối tượng liên kết
- tệp liên kết
- thay đổi OLE
- biểu tượng OLE
- tiêu đề OLE
- trích xuất OLE
- trích xuất đối tượng
- trích xuất tệp
- PowerPoint
- bản trình chiếu
- PHP
- Aspose.Slides
description: "Nhúng tệp, liên kết sổ làm việc Excel, cập nhật bản xem trước OLE và trích xuất các tệp nhúng từ bản trình chiếu PowerPoint với Aspose.Slides cho PHP qua Java."
---
## **Giới thiệu**

Object Linking and Embedding (OLE) cho phép một slide PowerPoint chứa một đối tượng được tạo trong ứng dụng khác, chẳng hạn như biểu đồ từ một sổ làm việc Excel. Đối tượng nhúng lưu trữ dữ liệu của nó trong bản trình bày. Đối tượng liên kết tham chiếu tới một tệp bên ngoài.

PowerPoint có thể hiển thị đối tượng dưới dạng biểu tượng hoặc hiển thị bản xem trước nội dung của nó. Nhấp đúp vào đối tượng sẽ kích hoạt nó để chỉnh sửa khi ứng dụng liên quan có sẵn. [Aspose.Slides for PHP via Java](https://products.aspose.com/slides/php-java/) đại diện cho cả đối tượng nhúng và liên kết dưới dạng [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/).

## **Thêm Khung Đối Tượng OLE vào Slide**

Để nhúng một sổ làm việc Excel có biểu đồ, truyền byte của sổ làm việc và phần mở rộng `xlsx` cho [OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/). Phần mở rộng xác định loại tệp để PowerPoint có thể chọn ứng dụng liên quan. Trong ví dụ này, [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) đặt sổ làm việc vào slide đầu tiên và điều chỉnh kích thước khung để bao phủ toàn slide.

```php
use aspose\slides\OleEmbeddedDataInfo;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);
    $slideSize = $presentation->getSlideSize()->getSize();

    $files = new JavaClass("java.nio.file.Files");
    $workbookFile = new Java("java.io.File", "book.xlsx");
    $workbookBytes = $files->readAllBytes($workbookFile->toPath());
    $data = new OleEmbeddedDataInfo($workbookBytes, "xlsx");
    $slide->getShapes()->addOleObjectFrame(0, 0, $slideSize->getWidth(), $slideSize->getHeight(), $data);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **Thêm Khung Đối Tượng OLE Liên Kết**

Phiên bản tải trọng liên kết của [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) nhận một định danh lớp OLE và đường dẫn tới tệp nguồn. Ở đây, `Excel.Sheet.12` xác định một sổ làm việc Excel. Ví dụ đặt một khung 200 × 150 điểm, cách các cạnh trên và trái của slide đầu tiên 20 điểm. Sổ làm việc phải vẫn có thể truy cập tại đường dẫn đã lưu để PowerPoint có thể mở nó.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $workbookPath = realpath("book.xlsx");
    if ($workbookPath === false) {
        echo "Cannot locate book.xlsx." . PHP_EOL;
        return;
    }
    $slide->getShapes()->addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", $workbookPath);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Truy Cập Khung Đối Tượng OLE**

Sử dụng [getEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getEmbeddedData) để đọc tệp được lưu trong một khung OLE nhúng. Ví dụ này kiểm tra hình dạng đầu tiên trên slide đầu tiên và in ra phần mở rộng tệp và số byte khi dữ liệu nhúng có sẵn.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }

    $data = $frame->getEmbeddedData();
    $bytes = java_is_null($data) ? null : $data->getEmbeddedFileData();
    $array = new JavaClass("java.lang.reflect.Array");
    if (java_is_null($bytes) || java_values($array->getLength($bytes)) == 0) {
        echo "The frame contains no embedded file data." . PHP_EOL;
        return;
    }

    printf("Embedded file extension: %s, size: %d bytes.\n", $data->getEmbeddedFileExtension(), java_values($array->getLength($bytes)));
} finally {
    $presentation->dispose();
}
```

### **Truy Cập Thuộc Tính Khung Đối Tượng OLE Liên Kết**

Đối với một khung liên kết, [isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink) trả về true và [getLinkPathLong](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathLong) xác định tệp nguồn. Ví dụ in ra đường dẫn đã lưu cho hình dạng đầu tiên trên slide đầu tiên. Một bản trình chiếu PPT cũng có thể lưu một đường dẫn tương đối, mà ví dụ đọc bằng [getLinkPathRelative](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathRelative) và in ra khi có.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("sample.ppt");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not a linked OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || !java_values($frame->isObjectLink())) {
        echo "The first shape is not a linked OLE object." . PHP_EOL;
        return;
    }

    echo "Linked file: " . $frame->getLinkPathLong() . PHP_EOL;
    $relativePath = java_values($frame->getLinkPathRelative());
    if ($relativePath !== null && $relativePath !== "") {
        echo "Relative path: " . $relativePath . PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

## **Thay Đổi Dữ Liệu Đối Tượng OLE**

{{% alert color="info" title="Note" %}}
Ví dụ này sử dụng [Aspose.Cells for PHP via Java](https://docs.aspose.com/cells/php-java/) để chỉnh sửa sổ làm việc nhúng.
{{% /alert %}}

Ví dụ này mong đợi một sổ làm việc XLSX nhúng trong hình dạng đầu tiên trên slide đầu tiên. Nó mở sổ làm việc từ bộ nhớ, ghi một nhãn và ba giá trị vào các ô E1:E4 trên bảng tính đầu tiên, và lưu sổ làm việc trở lại bộ nhớ ở định dạng XLSX. [setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData) thay thế dữ liệu lưu trong khung để các ô đã chỉnh sửa có sẵn khi sổ làm việc nhúng được mở.

```php
use aspose\cells\FileFormatType;
use aspose\cells\Workbook;
use aspose\slides\OleEmbeddedDataInfo;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }

    $data = $frame->getEmbeddedData();
    $bytes = java_is_null($data) ? null : $data->getEmbeddedFileData();
    $array = new JavaClass("java.lang.reflect.Array");
    if (java_is_null($bytes) || java_values($array->getLength($bytes)) == 0) {
        echo "The frame contains no embedded file data." . PHP_EOL;
        return;
    }

    $extension = (string) $data->getEmbeddedFileExtension();
    if (!in_array(strtolower($extension), ["xlsx", ".xlsx"], true)) {
        echo "The embedded file is not an XLSX workbook." . PHP_EOL;
        return;
    }

    $input = new Java("java.io.ByteArrayInputStream", $bytes);
    $workbook = new Workbook($input);
    try {
        $cells = $workbook->getWorksheets()->get(0)->getCells();
        $cells->get("E1")->putValue("E");
        $cells->get("E2")->putValue(12);
        $cells->get("E3")->putValue(14);
        $cells->get("E4")->putValue(15);

        $output = new Java("java.io.ByteArrayOutputStream");
        $workbook->save($output, FileFormatType::XLSX);
        $updatedBytes = $output->toByteArray();
        $updatedData = new OleEmbeddedDataInfo($updatedBytes, "xlsx");
        $frame->setEmbeddedData($updatedData);
    } finally {
        $workbook->dispose();
    }

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Nhúng Các Loại Tệp Khác vào Slide**

Bạn cũng có thể nhúng tài liệu HTML, PDF và tệp ZIP. Ví dụ này sử dụng [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) để đặt một tài liệu HTML và một tệp ZIP vào các khung riêng biệt trên slide đầu tiên. Gọi [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) với `true` sẽ hiển thị mỗi tệp dưới dạng biểu tượng mà người đọc có thể nhấp đúp để mở trong ứng dụng liên quan.

```php
use aspose\slides\OleEmbeddedDataInfo;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);
    $files = new JavaClass("java.nio.file.Files");

    $htmlFile = new Java("java.io.File", "sample.html");
    $htmlBytes = $files->readAllBytes($htmlFile->toPath());
    $htmlData = new OleEmbeddedDataInfo($htmlBytes, "html");
    $htmlFrame = $slide->getShapes()->addOleObjectFrame(150, 120, 50, 50, $htmlData);
    $htmlFrame->setObjectIcon(true);

    $zipFile = new Java("java.io.File", "sample.zip");
    $zipBytes = $files->readAllBytes($zipFile->toPath());
    $zipData = new OleEmbeddedDataInfo($zipBytes, "zip");
    $zipFrame = $slide->getShapes()->addOleObjectFrame(150, 220, 50, 50, $zipData);
    $zipFrame->setObjectIcon(true);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Đặt Kiểu Tệp cho Đối Tượng Nhúng**

Phần mở rộng trong [OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/) mô tả định dạng của các byte được cung cấp. Nếu hình dạng đầu tiên trên slide đầu tiên đã chứa một tệp ZIP với phần mở rộng không đúng, hãy sử dụng [setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData) để sửa loại của nó. Ví dụ in ra phần mở rộng hiện tại và lưu các byte của cùng một tệp ZIP với phần mở rộng `zip`.

```php
use aspose\slides\OleEmbeddedDataInfo;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }

    $data = $frame->getEmbeddedData();
    $bytes = java_is_null($data) ? null : $data->getEmbeddedFileData();
    $array = new JavaClass("java.lang.reflect.Array");
    if (java_is_null($bytes) || java_values($array->getLength($bytes)) == 0) {
        echo "The frame contains no embedded file data." . PHP_EOL;
        return;
    }

    echo "Current embedded file extension: " . $data->getEmbeddedFileExtension() . PHP_EOL;
    $archiveData = new OleEmbeddedDataInfo($bytes, "zip");
    $frame->setEmbeddedData($archiveData);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Đặt Hình Ảnh Biểu Tượng và Tiêu Đề cho Đối Tượng Nhúng**

Để tùy chỉnh biểu tượng cho một đối tượng nhúng, gán một hình ảnh từ bộ sưu tập hình ảnh của bản trình bày thông qua định dạng hình ảnh trả về bởi [getSubstitutePictureFormat](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) và đặt chú thích bằng [setSubstitutePictureTitle](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle). Ví dụ sử dụng một hình PNG cho hình dạng đầu tiên trên slide đầu tiên và gọi [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) với `true` để hiển thị biểu tượng và chú thích.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }

    $files = new JavaClass("java.nio.file.Files");
    $imageFile = new Java("java.io.File", "image.png");
    $imageBytes = $files->readAllBytes($imageFile->toPath());
    $iconImage = $presentation->getImages()->addImage($imageBytes);
    $frame->setObjectIcon(true);
    $frame->getSubstitutePictureFormat()->getPicture()->setImage($iconImage);
    $frame->setSubstitutePictureTitle("Embedded workbook");

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Ngăn Khung Đối Tượng OLE bị Thay Đổi Kích Thước và Vị Trí**

Khi PowerPoint làm mới bản xem trước của đối tượng liên kết, khung có thể di chuyển hoặc thay đổi kích thước. Gọi [setUpdateAutomatic](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) với `false` để yêu cầu cập nhật thủ công cho liên kết đó. Ví dụ áp dụng thiết lập này cho hình dạng đầu tiên trên slide đầu tiên khi nó là một khung OLE liên kết.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not a linked OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || !java_values($frame->isObjectLink())) {
        echo "The first shape is not a linked OLE object." . PHP_EOL;
        return;
    }

    $frame->setUpdateAutomatic(false);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Trích Xuất Các Tệp Nhúng**

Đọc [getEmbeddedFileData](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) để trích xuất các byte gốc và [getEmbeddedFileExtension](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) để đặt tên cho đầu ra. Ví dụ này quét các hình dạng cấp cao nhất trên slide đầu tiên, bỏ qua các đối tượng liên kết, và ghi mỗi tệp nhúng vào thư mục hiện tại. Chỉ số hình dạng phân biệt các tệp có cùng phần mở rộng.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    $extracted = 0;
    $shapeCount = java_values($shapes->size());
    $array = new JavaClass("java.lang.reflect.Array");
    for ($index = 0; $index < $shapeCount; $index++) {
        $frame = $shapes->get_Item($index);
        if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
            continue;
        }

        $data = $frame->getEmbeddedData();
        $bytes = java_is_null($data) ? null : $data->getEmbeddedFileData();
        if (java_is_null($bytes) || java_values($array->getLength($bytes)) == 0) {
            printf("Shape %d contains no embedded file data.\n", $index);
            continue;
        }

        $extension = (string) java_values($data->getEmbeddedFileExtension());
        $suffix = ltrim($extension, ".");
        $fileName = "OLE_object_" . $index . ($suffix === "" ? "" : "." . $suffix);
        $output = new Java("java.io.FileOutputStream", $fileName);
        try {
            $output->write($bytes);
        } finally {
            $output->close();
        }
        $extracted++;
    }

    printf("Extracted %d embedded files.\n", $extracted);
} finally {
    $presentation->dispose();
}
```

## **Liệt Kê Các Đối Tượng OLE Nhúng và Liên Kết**

Phương thức [getObjectProgId](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getObjectProgId) xác định loại đối tượng OLE liên quan đến một ứng dụng. Ví dụ, `Word.Document.12` xác định một tài liệu Word. Phần mở rộng tệp nhúng là một giá trị riêng. ProgID một mình không thể xác nhận định dạng hoặc tính hợp lệ của dữ liệu đã lưu.

Ví dụ quét mọi slide trong `sample.pptx` và theo [GroupShape::getShapes](https://reference.aspose.com/slides/php-java/aspose.slides/groupshape/#getShapes) vào các nhóm lồng nhau. Đối với mỗi [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/), nó in ra số slide, [shape name](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink), và ProgID gốc. Một ProgID không quen thuộc sẽ xuất hiện như đã lưu. Một ProgID rỗng để lại cột cuối cùng trống. Ví dụ chỉ đọc siêu dữ liệu, mà không trích xuất, mở hoặc kích hoạt nội dung OLE.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("sample.pptx");
try {
    $reportObjects = function ($shapes, $slideNumber) use (&$reportObjects) {
        $shapeCount = java_values($shapes->size());
        for ($i = 0; $i < $shapeCount; $i++) {
            $shape = $shapes->get_Item($i);
            if (java_instanceof($shape, new JavaClass("com.aspose.slides.OleObjectFrame"))) {
                $progId = java_values($shape->getObjectProgId());
                $linked = java_values($shape->isObjectLink());
                printf("%d | %s | %s | %s\n", $slideNumber, $shape->getName(), $linked ? "true" : "false", $progId ?? "");
            } elseif (java_instanceof($shape, new JavaClass("com.aspose.slides.GroupShape"))) {
                $reportObjects($shape->getShapes(), $slideNumber);
            }
        }
    };

    echo "Slide | Shape | IsObjectLink | ObjectProgId" . PHP_EOL;
    $slides = $presentation->getSlides();
    $slideCount = java_values($slides->size());
    for ($i = 0; $i < $slideCount; $i++) {
        $slide = $slides->get_Item($i);
        $reportObjects($slide->getShapes(), java_values($slide->getSlideNumber()));
    }
} finally {
    $presentation->dispose();
}
```

## **FAQ**

**Đi gì xuất hiện khi tôi xuất một đối tượng OLE sang PDF hoặc hình ảnh?**

Việc xuất hiển thị biểu tượng hoặc hình ảnh xem trước hiện trên slide. Để kiểm soát cách hiển thị, hãy đặt một bản xem trước tùy chỉnh trước khi xuất. Để bao gồm tệp nhúng dưới dạng tệp đính kèm PDF, gọi [PdfOptions::setIncludeOleData](https://reference.aspose.com/slides/php-java/aspose.slides/pdfoptions/#setIncludeOleData) với `true`. Tùy chọn này mặc định bị tắt. Xem [Bảo Vệ Các Tệp OLE Nhúng dưới Dạng Tệp Đính Kèm PDF](/slides/vi/php-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Làm sao tôi có thể ngăn ngừa các thay đổi vô tình đối với khung OLE trong PowerPoint?**

Áp dụng [khóa cấp hình dạng](/slides/vi/php-java/applying-protection-to-presentation/) để hạn chế các thao tác như di chuyển hoặc thay đổi kích thước khung.

**Tại sao một đối tượng Excel liên kết lại di chuyển hoặc thay đổi kích thước khi tôi mở bản trình bày?**

PowerPoint có thể làm mới bản xem trước bằng cách sử dụng kích thước của phạm vi bảng tính liên kết. Để giữ kích thước nhất quán, hãy điều chỉnh khung cho phù hợp với phạm vi hoặc thu phóng phạm vi vào một khung cố định và cung cấp bản xem trước phù hợp. Xem [Giải Pháp Hoạt Động cho Việc Thay Đổi Kích Thước Bảng Tính](/slides/vi/php-java/working-solution-for-worksheet-resizing/).

**Bản trình bày PPTX có thể lưu trữ đường dẫn tương đối cho một đối tượng OLE liên kết không?**

Đường dẫn tương đối chỉ có sẵn trong định dạng PPT cũ. Đối với PPTX, hãy sử dụng đường dẫn đầy đủ mà người nhận có thể truy cập hoặc nhúng tệp vào bản trình bày.