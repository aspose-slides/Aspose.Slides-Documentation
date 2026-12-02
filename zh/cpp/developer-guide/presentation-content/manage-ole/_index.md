---
title: 在 C++ 中管理演示文稿中的 OLE 对象
linktitle: 管理 OLE
type: docs
weight: 40
url: /zh/cpp/manage-ole/
keywords:
- OLE 对象
- 对象链接和嵌入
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
- C++
- Aspose.Slides
description: "使用 Aspose.Slides for C++ 在 PowerPoint 演示文稿中嵌入文件、链接 Excel 工作簿、更新 OLE 预览并提取嵌入的文件。"
---
## **简介**

对象链接和嵌入 (OLE) 允许 PowerPoint 幻灯片包含在其他应用程序中创建的对象，例如来自 Excel 工作簿的图表。嵌入对象将其数据存储在演示文稿中。链接对象则引用外部文件。

PowerPoint 可以将对象显示为图标，或显示其内容的预览。双击对象时，如果关联的应用程序可用，则会激活对象进行编辑。[Aspose.Slides for C++](https://products.aspose.com/slides/cpp/) 将嵌入和链接的对象都表示为 [OleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/oleobjectframe/)。

## **向幻灯片添加 OLE 对象帧**

要嵌入带有图表的 Excel 工作簿，请将工作簿字节和 `xlsx` 扩展名传递给 [OleEmbeddedDataInfo](https://reference.aspose.com/slides/cpp/aspose.slides.dom.ole/oleembeddeddatainfo/)。扩展名用于标识文件类型，以便 PowerPoint 能选择关联的应用程序。在本示例中，[AddOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addoleobjectframe/) 将工作簿放置在第一页并将帧大小设置为覆盖整张幻灯片。

```cpp
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideSize.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Ole/OleEmbeddedDataInfo.h>
#include <drawing/size_f.h>
#include <system/io/file.h>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::DOM::Ole;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::IO;

auto presentation = MakeObject<Presentation>();
auto slideSize = presentation->get_SlideSize()->get_Size();
auto slide = presentation->get_Slide(0);

auto fileData = File::ReadAllBytes(u"book.xlsx");
auto dataInfo = MakeObject<OleEmbeddedDataInfo>(fileData, u"xlsx");
slide->get_Shapes()->AddOleObjectFrame(0, 0, slideSize.get_Width(), slideSize.get_Height(), dataInfo);

presentation->Save(u"output.pptx", SaveFormat::Pptx);
```

### **添加链接的 OLE 对象帧**

[AddOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addoleobjectframe/) 的链接重载接受 OLE 类标识符和源文件路径。此处，`Excel.Sheet.12` 标识 Excel 工作簿。示例在第一页的左上角偏移 20 点的位置放置一个 200 × 150 点的帧。工作簿必须保持在存储的路径可访问，以便 PowerPoint 打开它。

```cpp
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <system/io/path.h>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::IO;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto workbookPath = Path::GetFullPath(u"book.xlsx");
slide->get_Shapes()->AddOleObjectFrame(20, 20, 200, 150, u"Excel.Sheet.12", workbookPath);

presentation->Save(u"output.pptx", SaveFormat::Pptx);
```

## **访问 OLE 对象帧**

使用 [get_EmbeddedData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_embeddeddata/) 读取嵌入 OLE 帧中存储的文件。此示例检查第一页的首个形状，并在存在嵌入数据时打印文件扩展名和字节数。

```cpp
#include <DOM/IOleEmbeddedDataInfo.h>
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <iostream>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace System;

auto presentation = MakeObject<Presentation>(u"sample.pptx");
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto frame = shapes->get_Count() > 0 ? AsCast<IOleObjectFrame>(shapes->idx_get(0)) : nullptr;
if (!frame || frame->get_IsObjectLink())
{
    std::cout << "The first shape is not an embedded OLE object." << std::endl;
    return;
}

auto data = frame->get_EmbeddedData();
auto bytes = data ? data->get_EmbeddedFileData() : nullptr;
if (!bytes || bytes->get_Length() == 0)
{
    std::cout << "The frame contains no embedded file data." << std::endl;
    return;
}

std::wcout << L"Embedded file extension: " << data->get_EmbeddedFileExtension() << L", size: " << bytes->get_Length() << L" bytes." << std::endl;
```

### **访问链接的 OLE 对象帧属性**

对于链接帧，[get_IsObjectLink](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_isobjectlink/) 返回 `true`，且 [get_LinkPathLong](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_linkpathlong/) 标识源文件。示例打印第一页首个形状的存储路径。PPT 演示文稿还可以在 [get_LinkPathRelative](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_linkpathrelative/) 中存储相对路径，示例在可用时打印该路径。

```cpp
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <iostream>
#include <system/smart_ptr.h>
#include <system/string.h>

using namespace Aspose::Slides;
using namespace System;

auto presentation = MakeObject<Presentation>(u"sample.ppt");
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto frame = shapes->get_Count() > 0 ? AsCast<IOleObjectFrame>(shapes->idx_get(0)) : nullptr;
if (!frame || !frame->get_IsObjectLink())
{
    std::cout << "The first shape is not a linked OLE object." << std::endl;
    return;
}

std::wcout << L"Linked file: " << frame->get_LinkPathLong() << std::endl;
if (!String::IsNullOrEmpty(frame->get_LinkPathRelative()))
{
    std::wcout << L"Relative path: " << frame->get_LinkPathRelative() << std::endl;
}
```

## **更改 OLE 对象数据**

{{% alert color="info" title="Note" %}}
此示例使用 [Aspose.Cells for C++](https://docs.aspose.com/cells/cpp/) 编辑嵌入的工作簿。
{{% /alert %}}

示例假设第一页的首个形状中嵌入了 XLSX 工作簿。它从内存中打开工作簿，在第一个工作表的单元格 E1:E4 中写入标签和三个数值，然后以 XLSX 格式将工作簿保存回内存。[SetEmbeddedData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/setembeddeddata/) 替换帧中存储的数据，以便在打开嵌入的工作簿时能够看到编辑后的单元格。

```cpp
#include "Aspose.Cells/Cell.h"
#include "Aspose.Cells/Cells.h"
#include "Aspose.Cells/Initializer.h"
#include "Aspose.Cells/OoxmlSaveOptions.h"
#include "Aspose.Cells/SaveFormat.h"
#include "Aspose.Cells/U16String.h"
#include "Aspose.Cells/Vector.h"
#include "Aspose.Cells/Workbook.h"
#include "Aspose.Cells/Worksheet.h"
#include "Aspose.Cells/WorksheetCollection.h"
#include <DOM/IOleEmbeddedDataInfo.h>
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Ole/OleEmbeddedDataInfo.h>
#include <iostream>
#include <system/smart_ptr.h>
#include <vector>

using namespace Aspose::Slides;
using namespace Aspose::Slides::DOM::Ole;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>(u"sample.pptx");
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto frame = shapes->get_Count() > 0 ? AsCast<IOleObjectFrame>(shapes->idx_get(0)) : nullptr;
if (!frame || frame->get_IsObjectLink())
{
    std::cout << "The first shape is not an embedded OLE object." << std::endl;
    return;
}

auto data = frame->get_EmbeddedData();
auto bytes = data ? data->get_EmbeddedFileData() : nullptr;
if (!bytes || bytes->get_Length() == 0)
{
    std::cout << "The frame contains no embedded file data." << std::endl;
    return;
}

auto extension = data->get_EmbeddedFileExtension().TrimStart(u'.');
if (!extension.Equals(u"xlsx", StringComparison::OrdinalIgnoreCase))
{
    std::cout << "The embedded file is not an XLSX workbook." << std::endl;
    return;
}

Aspose::Cells::Startup();
{
    Aspose::Cells::Vector<uint8_t> input(bytes->data().data(), bytes->get_Length());
    Aspose::Cells::Workbook workbook(input);
    auto cells = workbook.GetWorksheets().Get(0).GetCells();
    cells.Get(0, 4).PutValue(Aspose::Cells::U16String("E"));
    cells.Get(1, 4).PutValue(12);
    cells.Get(2, 4).PutValue(14);
    cells.Get(3, 4).PutValue(15);

    Aspose::Cells::OoxmlSaveOptions options(Aspose::Cells::SaveFormat::Xlsx);
    auto output = workbook.Save(options);
    auto updatedBytes = MakeArray<uint8_t>(std::vector<uint8_t>(output.GetData(), output.GetData() + output.GetLength()));
    auto updatedData = MakeObject<OleEmbeddedDataInfo>(updatedBytes, u"xlsx");
    frame->SetEmbeddedData(updatedData);
}
Aspose::Cells::Cleanup();

presentation->Save(u"output.pptx", SaveFormat::Pptx);
```

## **在幻灯片中嵌入其他文件类型**

您还可以嵌入 HTML 文档、PDF 和 ZIP 压缩包。此示例使用 [AddOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addoleobjectframe/) 将 HTML 文档和 ZIP 压缩包分别放置在第一页的不同帧中。调用 [set_IsObjectIcon](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_isobjecticon/) 并传入 `true`，可将每个文件显示为图标，读取器可以双击图标在关联的应用程序中打开。

```cpp
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Ole/OleEmbeddedDataInfo.h>
#include <system/io/file.h>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::DOM::Ole;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::IO;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto htmlData = File::ReadAllBytes(u"sample.html");
auto htmlDataInfo = MakeObject<OleEmbeddedDataInfo>(htmlData, u"html");
auto htmlOleFrame = slide->get_Shapes()->AddOleObjectFrame(150, 120, 50, 50, htmlDataInfo);
htmlOleFrame->set_IsObjectIcon(true);

auto zipData = File::ReadAllBytes(u"sample.zip");
auto zipDataInfo = MakeObject<OleEmbeddedDataInfo>(zipData, u"zip");
auto zipOleFrame = slide->get_Shapes()->AddOleObjectFrame(150, 220, 50, 50, zipDataInfo);
zipOleFrame->set_IsObjectIcon(true);

presentation->Save(u"output.pptx", SaveFormat::Pptx);
```

## **设置嵌入对象的文件类型**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/cpp/aspose.slides.dom.ole/oleembeddeddatainfo/) 中的扩展名描述所提供字节的格式。如果第一页的首个形状已经包含扩展名错误的 ZIP 压缩包，可使用 [SetEmbeddedData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/setembeddeddata/) 更正其类型。示例打印当前扩展名，并使用 `zip` 扩展名保存相同的压缩包字节。

```cpp
#include <DOM/IOleEmbeddedDataInfo.h>
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Ole/OleEmbeddedDataInfo.h>
#include <iostream>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::DOM::Ole;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>(u"sample.pptx");
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto frame = shapes->get_Count() > 0 ? AsCast<IOleObjectFrame>(shapes->idx_get(0)) : nullptr;
if (!frame || frame->get_IsObjectLink())
{
    std::cout << "The first shape is not an embedded OLE object." << std::endl;
    return;
}

auto data = frame->get_EmbeddedData();
auto bytes = data ? data->get_EmbeddedFileData() : nullptr;
if (!bytes || bytes->get_Length() == 0)
{
    std::cout << "The frame contains no embedded file data." << std::endl;
    return;
}

std::wcout << L"Current embedded file extension: " << data->get_EmbeddedFileExtension() << std::endl;
auto archiveData = MakeObject<OleEmbeddedDataInfo>(bytes, u"zip");
frame->SetEmbeddedData(archiveData);

presentation->Save(u"output.pptx", SaveFormat::Pptx);
```

## **为嵌入对象设置图标图像和标题**

要自定义嵌入对象的图标，请将演示文稿的图像集合中的图像分配给由 [get_SubstitutePictureFormat](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_substitutepictureformat/) 返回的图片格式，并使用 [set_SubstitutePictureTitle](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_substitutepicturetitle/) 设置标题。示例为第一页的首个形状使用 PNG 图像，并调用 [set_IsObjectIcon](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_isobjecticon/) 传入 `true`，以显示图标和标题。

```cpp
#include <DOM/IImageCollection.h>
#include <DOM/IOleObjectFrame.h>
#include <DOM/IPictureFillFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlidesPicture.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <iostream>
#include <system/io/file.h>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::IO;

auto presentation = MakeObject<Presentation>(u"sample.pptx");
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto frame = shapes->get_Count() > 0 ? AsCast<IOleObjectFrame>(shapes->idx_get(0)) : nullptr;
if (!frame || frame->get_IsObjectLink())
{
    std::cout << "The first shape is not an embedded OLE object." << std::endl;
    return;
}

auto imageBytes = File::ReadAllBytes(u"image.png");
auto iconImage = presentation->get_Images()->AddImage(imageBytes);
frame->set_IsObjectIcon(true);
frame->get_SubstitutePictureFormat()->get_Picture()->set_Image(iconImage);
frame->set_SubstitutePictureTitle(u"Embedded workbook");

presentation->Save(u"output.pptx", SaveFormat::Pptx);
```

## **防止 OLE 对象帧被重新调整大小和重新定位**

当 PowerPoint 刷新链接对象的预览时，帧可能移动或改变大小。调用 [set_UpdateAutomatic](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_updateautomatic/) 并传入 `false`，可请求对该链接进行手动更新。示例在第一页的首个形状是链接 OLE 帧时应用此设置。

```cpp
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <iostream>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>(u"sample.pptx");
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto frame = shapes->get_Count() > 0 ? AsCast<IOleObjectFrame>(shapes->idx_get(0)) : nullptr;
if (!frame || !frame->get_IsObjectLink())
{
    std::cout << "The first shape is not a linked OLE object." << std::endl;
    return;
}

frame->set_UpdateAutomatic(false);

presentation->Save(u"output.pptx", SaveFormat::Pptx);
```

## **提取嵌入文件**

读取 [get_EmbeddedFileData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleembeddeddatainfo/get_embeddedfiledata/) 以提取原始字节，并使用 [get_EmbeddedFileExtension](https://reference.aspose.com/slides/cpp/aspose.slides/ioleembeddeddatainfo/get_embeddedfileextension/) 为输出命名。此示例扫描第一页的顶层形状，跳过链接对象，并将每个嵌入文件写入当前目录。形状索引用于区分同一扩展名的文件。

```cpp
#include <DOM/IOleEmbeddedDataInfo.h>
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <iostream>
#include <system/io/file.h>
#include <system/io/path.h>
#include <system/smart_ptr.h>
#include <system/string.h>

using namespace Aspose::Slides;
using namespace System;
using namespace System::IO;

auto presentation = MakeObject<Presentation>(u"sample.pptx");
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto extracted = 0;
for (auto index = 0; index < shapes->get_Count(); ++index)
{
    auto frame = AsCast<IOleObjectFrame>(shapes->idx_get(index));
    if (!frame || frame->get_IsObjectLink())
        continue;

    auto data = frame->get_EmbeddedData();
    auto bytes = data ? data->get_EmbeddedFileData() : nullptr;
    if (!bytes || bytes->get_Length() == 0)
    {
        std::cout << "Shape " << index << " contains no embedded file data." << std::endl;
        continue;
    }

    auto extension = data->get_EmbeddedFileExtension().TrimStart(u'.');
    auto path = Path::ChangeExtension(String::Format(u"OLE_object_{0}", index), extension);
    File::WriteAllBytes(path, bytes);
    ++extracted;
}

std::cout << "Extracted " << extracted << " embedded files." << std::endl;
```

## **列出嵌入和链接的 OLE 对象**

[get_ObjectProgId](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_objectprogid/) 方法标识与应用程序关联的 OLE 对象类型。例如，`Word.Document.12` 标识 Word 文档。嵌入文件的扩展名是另一个独立的值。仅凭 ProgID 无法确认存储数据的格式或有效性。

示例扫描 `sample.pptx` 中的每张幻灯片，并通过 [IGroupShape::get_Shapes](https://reference.aspose.com/slides/cpp/aspose.slides/igroupshape/get_shapes/) 进入嵌套组。对于每个 [IOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/)，它打印幻灯片编号、[shape name](https://reference.aspose.com/slides/cpp/aspose.slides/ishape/get_name/)、[get_IsObjectLink](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_isobjectlink/) 和原始 ProgID。未知的 ProgID 按原样显示；空的 ProgID 则留下最后一列为空。示例仅读取元数据，不提取、打开或激活 OLE 内容。

```cpp
#include <DOM/IGroupShape.h>
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/Presentation.h>
#include <iostream>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace System;

auto presentation = MakeObject<Presentation>(u"sample.pptx");

auto reportObjects = [](const auto& self, const SharedPtr<IShapeCollection>& shapes, int slideNumber) -> void
{
    for (auto index = 0; index < shapes->get_Count(); ++index)
    {
        auto shape = shapes->idx_get(index);
        if (auto frame = AsCast<IOleObjectFrame>(shape))
        {
            std::wcout << slideNumber << L" | " << shape->get_Name() << L" | " << std::boolalpha << frame->get_IsObjectLink() << L" | " << frame->get_ObjectProgId() << std::endl;
        }
        else if (auto group = AsCast<IGroupShape>(shape))
        {
            self(self, group->get_Shapes(), slideNumber);
        }
    }
};

std::wcout << L"Slide | Shape | IsObjectLink | ObjectProgId" << std::endl;
for (auto index = 0; index < presentation->get_Slides()->get_Count(); ++index)
{
    auto slide = presentation->get_Slide(index);
    reportObjects(reportObjects, slide->get_Shapes(), slide->get_SlideNumber());
}
```

## **常见问题**

**将 OLE 对象导出为 PDF 或图像时会出现什么？**  
导出时显示幻灯片上可见的图标或预览图像。要控制其外观，请在导出前设置自定义预览。若要将嵌入文件作为 PDF 附件包含，请调用 [PdfOptions::set_IncludeOleData](https://reference.aspose.com/slides/cpp/aspose.slides.export/pdfoptions/set_includeoledata/) 并传入 `true`。此选项默认已禁用。参见 [保留嵌入的 OLE 文件为 PDF 附件](/slides/zh/cpp/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments)。

**如何防止在 PowerPoint 中意外更改 OLE 帧？**  
应用 [形状级别锁定](/slides/zh/cpp/applying-protection-to-presentation/) 以限制移动或调整帧大小等操作。

**为什么在打开演示文稿时链接的 Excel 对象会移动或改变大小？**  
PowerPoint 可能会使用链接工作表范围的尺寸来刷新预览。为保持尺寸一致，可将帧适配到范围，或将范围缩放到固定帧并提供匹配的预览。参见 [工作表大小调整的解决方案](/slides/zh/cpp/working-solution-for-worksheet-resizing/)。

**PPTX 演示文稿能存储链接 OLE 对象的相对路径吗？**  
相对路径仅在旧的 PPT 格式中可用。对于 PPTX，请使用接收者能够访问的完整路径，或将文件嵌入演示文稿中。