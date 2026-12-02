---
title: 在 Android 上管理演示文稿中的 OLE 对象
linktitle: 管理 OLE
type: docs
weight: 40
url: /zh/androidjava/manage-ole/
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
- Android
- Java
- Aspose.Slides
description: "使用 Aspose.Slides for Android via Java 将文件嵌入、链接 Excel 工作簿、更新 OLE 预览，并从 PowerPoint 演示文稿中提取嵌入的文件。"
---
## **简介**

对象链接与嵌入 (OLE) 允许 PowerPoint 幻灯片包含在其他应用程序中创建的对象，例如来自 Excel 工作簿的图表。嵌入对象将其数据存储在演示文稿中。链接对象引用外部文件。

PowerPoint 可以将对象显示为图标或显示其内容的预览。双击对象时，如果关联的应用程序可用，则激活其编辑。[Aspose.Slides for Android via Java](https://products.aspose.com/slides/androidjava/) 将嵌入和链接对象都表示为 [OleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleobjectframe/)。

## **向幻灯片添加 OLE 对象框**

要嵌入带有图表的 Excel 工作簿，需将工作簿字节和 `xlsx` 扩展名传递给 [OleEmbeddedDataInfo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleembeddeddatainfo/)。扩展名用于标识文件类型，以便 PowerPoint 选择关联的应用程序。在本例中，[addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) 将工作簿放置在第一张幻灯片上，并将框的大小设置为覆盖整张幻灯片。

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

### **添加链接的 OLE 对象框**

[addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-java.lang.String-java.lang.String-) 的链接重载接受 OLE 类标识符和源文件路径。此处 `Excel.Sheet.12` 标识 Excel 工作簿。示例将在第一张幻灯片上放置一个 200 × 150 点的框，距离顶部和左侧各 20 点。工作簿必须保持在存储路径可访问，以便 PowerPoint 打开。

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

## **访问 OLE 对象框**

使用 [getEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getEmbeddedData--) 读取嵌入 OLE 框中存储的文件。此示例检查第一张幻灯片上的第一个形状，并在嵌入数据可用时打印文件扩展名和字节计数。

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

### **访问链接 OLE 对象框属性**

对于链接框，[isObjectLink](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#isObjectLink--) 返回 true，且 [getLinkPathLong](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getLinkPathLong--) 标识源文件。示例打印第一张幻灯片上第一个形状的存储路径。PPT 演示文稿也可以存储相对路径，示例使用 [getLinkPathRelative](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getLinkPathRelative--) 读取并在可用时打印该路径。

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

## **更改 OLE 对象数据**

{{% alert color="info" title="Note" %}}
本示例使用 [Aspose.Cells for Android via Java](https://docs.aspose.com/cells/androidjava/) 编辑嵌入的工作簿。
{{% /alert %}}

示例期望在第一张幻灯片的第一个形状中有一个嵌入的 XLSX 工作簿。它从内存中打开工作簿，在第一张工作表的单元格 E1:E4 写入标签和三个数值，并以 XLSX 格式将工作簿保存回内存。[setEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) 替换框中存储的数据，以便在打开嵌入工作簿时能够看到已编辑的单元格。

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

## **在幻灯片中嵌入其他文件类型**

您还可以嵌入 HTML 文档、PDF 和 ZIP 存档。此示例使用 [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) 将 HTML 文档和 ZIP 存档分别放置在第一张幻灯片的不同框中。调用 [setObjectIcon](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) 并传入 `true`，可将每个文件显示为图标，读者可以双击打开关联的应用程序。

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

## **设置嵌入对象的文件类型**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleembeddeddatainfo/) 中的扩展名描述所提供字节的格式。如果第一张幻灯片的第一个形状已经包含扩展名错误的 ZIP 存档，请使用 [setEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) 更正其类型。示例打印当前扩展名，并使用 `zip` 扩展名保存相同的存档字节。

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

## **为嵌入对象设置图标图像和标题**

要自定义嵌入对象的图标，请通过 [getSubstitutePictureFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getSubstitutePictureFormat--) 返回的图片格式，从演示文稿的图像集合中分配图像，并使用 [setSubstitutePictureTitle](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setSubstitutePictureTitle-java.lang.String-) 设置标题。示例为第一张幻灯片的第一个形状使用 PNG 图像，并调用 [setObjectIcon](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) 并传入 `true`，以显示图标和标题。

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

## **防止 OLE 对象框被调整大小和重新定位**

当 PowerPoint 刷新链接对象的预览时，框可能会移动或改变大小。调用 [setUpdateAutomatic](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setUpdateAutomatic-boolean-) 并传入 `false`，可请求对该链接进行手动更新。示例在第一张幻灯片的第一个形状（如果它是链接的 OLE 框）上应用此设置。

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

## **提取嵌入文件**

读取 [getEmbeddedFileData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileData--) 可提取原始字节，使用 [getEmbeddedFileExtension](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileExtension--) 为输出命名。示例遍历第一张幻灯片的顶层形状，跳过链接对象，并将每个嵌入文件写入当前目录。形状索引用于区分具有相同扩展名的文件。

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

## **列出嵌入和链接的 OLE 对象**

[getObjectProgId](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getObjectProgId--) 方法标识与应用程序关联的 OLE 对象类型。例如，`Word.Document.12` 标识 Word 文档。嵌入文件的扩展名是另一个单独的值。仅凭 ProgID 无法确认存储数据的格式或有效性。

示例扫描 `sample.pptx` 中的每张幻灯片，并使用 [IGroupShape.getShapes](https://reference.aspose.com/slides/androidjava/com.aspose.slides/igroupshape/#getShapes--) 进入嵌套组。对于每个 [IOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/)，打印幻灯片编号、[shape name](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishape/#getName--)、[isObjectLink](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#isObjectLink--) 和原始 ProgID。未识别的 ProgID 将原样显示。空的 ProgID 将导致最后一列留空。示例仅读取元数据，未提取、打开或激活 OLE 内容。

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

## **常见问题**

**导出 OLE 对象为 PDF 或图像时会出现什么？**  
导出时显示幻灯片上可见的图标或预览图像。若要控制其外观，请在导出前设置自定义预览。若要将嵌入文件作为 PDF 附件包含，请调用 [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/pdfoptions/#setIncludeOleData-boolean-) 并传入 `true`。此选项默认未启用。请参阅 [Preserve Embedded OLE Files as PDF Attachments](/slides/zh/androidjava/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments)。

**如何防止在 PowerPoint 中意外更改 OLE 框？**  
应用 [shape-level locks](/slides/zh/androidjava/applying-protection-to-presentation/) 可限制移动或调整框大小等操作。

**为什么在打开演示文稿时链接的 Excel 对象会移动或改变大小？**  
PowerPoint 可能使用链接工作表范围的尺寸刷新预览。为保持尺寸一致，请将框适配到范围，或将范围缩放到固定框并提供匹配的预览。参见 [Working Solution for Worksheet Resizing](/slides/zh/androidjava/working-solution-for-worksheet-resizing/)。

**PPTX 演示文稿能存储链接 OLE 对象的相对路径吗？**  
相对路径仅在旧的 PPT 格式中可用。对于 PPTX，请使用收件人可访问的完整路径，或将文件嵌入演示文稿中。