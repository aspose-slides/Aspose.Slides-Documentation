---
title: 使用 PHP 在演示文稿中管理 OLE 对象
linktitle: 管理 OLE
type: docs
weight: 40
url: /zh/php-java/manage-ole/
keywords:
- OLE 对象
- 对象链接与嵌入
- 添加 OLE
- 嵌入 OLE
- 添加对象
- 嵌入对象
- 添加文件
- 嵌入文件
- 链接对象
- 链接文件
- 更改 OLE
- OLE 图标
- OLE 标题
- 提取 OLE
- 提取对象
- 提取文件
- PowerPoint
- 演示文稿
- PHP
- Aspose.Slides
description: "使用 Aspose.Slides for PHP via Java 将文件嵌入、链接 Excel 工作簿、更新 OLE 预览，并从 PowerPoint 演示文稿中提取嵌入的文件。"
---
## **介绍**

对象链接与嵌入（OLE）允许 PowerPoint 幻灯片包含在其他应用程序中创建的对象，例如来自 Excel 工作簿的图表。嵌入的对象将其数据存储在演示文稿中。链接的对象则引用外部文件。

PowerPoint 可以将对象显示为图标或显示其内容的预览。双击对象会在关联的应用程序可用时激活它进行编辑。[Aspose.Slides for PHP via Java](https://products.aspose.com/slides/php-java/) 将嵌入和链接的对象都表示为 [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/)。

## **向幻灯片添加 OLE 对象框架**

要嵌入包含图表的 Excel 工作簿，请将工作簿字节和 `xlsx` 扩展名传递给 [OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/)。扩展名用于标识文件类型，以便 PowerPoint 选择关联的应用程序。在本例中，[addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) 将工作簿放置在第一页上，并将框架大小设为覆盖整张幻灯片。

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

### **添加链接的 OLE 对象框架**

[addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) 的链接重载接受 OLE 类标识符和源文件路径。这里，`Excel.Sheet.12` 标识 Excel 工作簿。示例在第一页的左上角以 20 点的边距放置一个 200 × 150 点的框架。工作簿必须在存储路径处保持可访问，PowerPoint 才能打开它。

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

## **访问 OLE 对象框架**

使用 [getEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getEmbeddedData) 读取嵌入 OLE 框架中存储的文件。本示例检查第一页的第一个形状，并在嵌入数据可用时打印文件扩展名和字节计数。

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

### **访问链接的 OLE 对象框架属性**

对于链接的框架，[isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink) 返回 true，且 [getLinkPathLong](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathLong) 返回源文件路径。示例打印第一页第一个形状存储的路径。PPT 演示文稿也可以存储相对路径，示例使用 [getLinkPathRelative](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathRelative) 读取并在可用时打印该路径。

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

## **更改 OLE 对象数据**

{{% alert color="info" title="注意" %}}

本示例使用 [Aspose.Cells for PHP via Java](https://docs.aspose.com/cells/php-java/) 编辑嵌入的工作簿。

{{% /alert %}}

示例假设第一页的第一个形状中包含一个嵌入的 XLSX 工作簿。它从内存中打开工作簿，在第一个工作表的 E1:E4 单元格写入标签和三个数值，然后以 XLSX 格式将工作簿保存回内存。[setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData) 替换框架中存储的数据，从而在打开嵌入的工作簿时可以看到已编辑的单元格。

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

## **在幻灯片中嵌入其他文件类型**

您还可以嵌入 HTML 文档、PDF 和 ZIP 存档。此示例使用 [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) 将 HTML 文档和 ZIP 存档分别放置在第一页的不同框架中。调用 [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) 并传入 `true`，可以将每个文件显示为图标，读取者可双击以在关联应用程序中打开。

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

## **为嵌入对象设置文件类型**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/) 中的扩展名描述提供字节的数据格式。如果第一页的第一个形状已经包含一个扩展名错误的 ZIP 存档，请使用 [setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData) 更正其类型。示例打印当前扩展名，并使用 `zip` 扩展名保存相同的存档字节。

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

## **为嵌入对象设置图标图像和标题**

要自定义嵌入对象的图标，请通过 [getSubstitutePictureFormat](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) 返回的图片格式，从演示文稿的图像集合中分配图像，并使用 [setSubstitutePictureTitle](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle) 设置标题。示例对第一页的第一个形状使用 PNG 图像，并调用 [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) 并传入 `true`，以显示图标和标题。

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

## **防止 OLE 对象框架被重新大小或重新定位**

当 PowerPoint 刷新链接对象的预览时，框架可能会移动或改变大小。调用 [setUpdateAutomatic](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) 并传入 `false`，可请求手动更新该链接。示例将此设置应用于第一页的第一个形状（如果它是链接的 OLE 框架）。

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

## **提取嵌入文件**

读取 [getEmbeddedFileData](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) 以提取原始字节，使用 [getEmbeddedFileExtension](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) 确定输出文件的扩展名。本示例扫描第一页的顶层形状，跳过链接对象，并将每个嵌入文件写入当前目录。形状索引用于区分具有相同扩展名的文件。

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

## **列出嵌入和链接的 OLE 对象**

[getObjectProgId](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getObjectProgId) 方法标识与应用程序关联的 OLE 对象类型。例如，`Word.Document.12` 表示 Word 文档。嵌入文件的扩展名是另一项独立的值，仅凭 ProgID 无法确认存储数据的格式或有效性。

示例遍历 `sample.pptx` 中的每张幻灯片，并使用 [GroupShape::getShapes](https://reference.aspose.com/slides/php-java/aspose.slides/groupshape/#getShapes) 进入嵌套组。对于每个 [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/)，打印幻灯片编号、[shape name](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getName)、[isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink) 和原始 ProgID。未知的 ProgID 按原样显示。空的 ProgID 则在最后一列留空。示例仅读取元数据，不提取、打开或激活 OLE 内容。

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

## **常见问题**

**将 OLE 对象导出为 PDF 或图像时会显示什么？**

导出时显示的是幻灯片上可见的图标或预览图像。若要控制其外观，请在导出前设置自定义预览。若要将嵌入文件作为 PDF 附件包含，请调用 [PdfOptions::setIncludeOleData](https://reference.aspose.com/slides/php-java/aspose.slides/pdfoptions/#setIncludeOleData) 并传入 `true`。此选项默认关闭。参见 [Preserve Embedded OLE Files as PDF Attachments](/slides/zh/php-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments)。

**如何防止在 PowerPoint 中意外更改 OLE 框架？**

应用 [shape-level locks](/slides/zh/php-java/applying-protection-to-presentation/) 可限制移动或调整大小等操作。

**为什么链接的 Excel 对象在打开演示文稿时会移动或改变大小？**

PowerPoint 可能会使用链接工作表范围的尺寸刷新预览。为保持尺寸一致，请将框架适配到范围，或将范围缩放至固定框架并提供匹配的预览。参见 [Working Solution for Worksheet Resizing](/slides/zh/php-java/working-solution-for-worksheet-resizing/)。

**PPTX 演示文稿能否存储链接 OLE 对象的相对路径？**

相对路径仅在旧的 PPT 格式中可用。对于 PPTX，请使用收件人可访问的完整路径，或将文件嵌入演示文稿中。