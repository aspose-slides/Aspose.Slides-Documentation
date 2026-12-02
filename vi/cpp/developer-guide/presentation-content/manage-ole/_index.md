---
title: Quản lý đối tượng OLE trong bài thuyết trình bằng C++
linktitle: Quản lý OLE
type: docs
weight: 40
url: /vi/cpp/manage-ole/
keywords:
- đối tượng OLE
- Liên kết và Nhúng Đối tượng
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
- bài thuyết trình
- C++
- Aspose.Slides
description: "Nhúng tệp, liên kết workbook Excel, cập nhật bản xem trước OLE và trích xuất tệp nhúng từ bài thuyết trình PowerPoint bằng Aspose.Slides cho C++."
---
## **Giới thiệu**

Object Linking and Embedding (OLE) cho phép một slide PowerPoint chứa một đối tượng được tạo trong ứng dụng khác, chẳng hạn như biểu đồ từ một workbook Excel. Đối tượng được nhúng lưu trữ dữ liệu của nó trong bản trình chiếu. Đối tượng liên kết tham chiếu đến một tệp ngoài.

PowerPoint có thể hiển thị đối tượng dưới dạng biểu tượng hoặc hiển thị bản xem trước nội dung của nó. Nhấp đúp vào đối tượng sẽ kích hoạt chế độ chỉnh sửa khi ứng dụng liên quan có sẵn. [Aspose.Slides for C++](https://products.aspose.com/slides/cpp/) đại diện cho cả đối tượng nhúng và liên kết như một [OleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/oleobjectframe/).

## **Thêm khung OLE Object vào các slide**

Để nhúng một workbook Excel có biểu đồ, truyền byte của workbook và phần mở rộng `xlsx` cho [OleEmbeddedDataInfo](https://reference.aspose.com/slides/cpp/aspose.slides.dom.ole/oleembeddeddatainfo/). Phần mở rộng xác định loại tệp để PowerPoint có thể chọn ứng dụng liên quan. Trong ví dụ này, [AddOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addoleobjectframe/) đặt workbook lên slide đầu tiên và điều chỉnh kích thước khung để phủ toàn slide.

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

### **Thêm khung OLE Object liên kết**

Phiên bản overload liên kết của [AddOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addoleobjectframe/) nhận một định danh lớp OLE và đường dẫn tới tệp nguồn. Ở đây, `Excel.Sheet.12` xác định một workbook Excel. Ví dụ đặt một khung 200 × 150 điểm, cách mép trên và trái của slide đầu tiên 20 điểm. Workbook phải vẫn có thể truy cập ở đường dẫn đã lưu để PowerPoint mở được.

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

## **Truy cập các khung OLE Object**

Sử dụng [get_EmbeddedData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_embeddeddata/) để đọc tệp được lưu trong một khung OLE nhúng. Ví dụ này kiểm tra hình dạng đầu tiên trên slide đầu tiên và in ra phần mở rộng tệp và số byte khi dữ liệu nhúng có sẵn.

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

### **Truy cập thuộc tính khung OLE Object liên kết**

Đối với một khung liên kết, [get_IsObjectLink](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_isobjectlink/) trả về `true` và [get_LinkPathLong](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_linkpathlong/) xác định tệp nguồn. Ví dụ in ra đường dẫn đã lưu cho hình dạng đầu tiên trên slide đầu tiên. Một bản trình chiếu PPT cũng có thể lưu một đường dẫn tương đối trong [get_LinkPathRelative](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_linkpathrelative/), mà ví dụ sẽ in ra khi có.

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

## **Thay đổi dữ liệu OLE Object**

{{% alert color="info" title="Note" %}}
Ví dụ này sử dụng [Aspose.Cells for C++](https://docs.aspose.com/cells/cpp/) để chỉnh sửa workbook được nhúng.
{{% /alert %}}

Ví dụ này yêu cầu một workbook XLSX được nhúng trong hình dạng đầu tiên trên slide đầu tiên. Nó mở workbook từ bộ nhớ, ghi một nhãn và ba giá trị vào các ô E1:E4 trên worksheet đầu tiên, và lưu lại workbook vào bộ nhớ dưới định dạng XLSX. [SetEmbeddedData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/setembeddeddata/) thay thế dữ liệu được lưu trong khung để các ô đã chỉnh sửa có sẵn khi workbook nhúng được mở.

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

## **Nhúng các loại tệp khác vào slide**

Bạn cũng có thể nhúng tài liệu HTML, PDF và các tệp ZIP. Ví dụ này sử dụng [AddOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addoleobjectframe/) để đặt một tài liệu HTML và một tệp ZIP trong các khung riêng biệt trên slide đầu tiên. Gọi [set_IsObjectIcon](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_isobjecticon/) với `true` sẽ hiển thị mỗi tệp dưới dạng biểu tượng mà người đọc có thể nhấp đúp để mở trong ứng dụng liên quan.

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

## **Đặt loại tệp cho các đối tượng nhúng**

Phần mở rộng trong [OleEmbeddedDataInfo](https://reference.aspose.com/slides/cpp/aspose.slides.dom.ole/oleembeddeddatainfo/) mô tả định dạng của các byte được cung cấp. Nếu hình dạng đầu tiên trên slide đầu tiên đã chứa một tệp ZIP với phần mở rộng không đúng, hãy sử dụng [SetEmbeddedData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/setembeddeddata/) để sửa loại của nó. Ví dụ in ra phần mở rộng hiện tại và lưu lại các byte của cùng một tệp archive với phần mở rộng `zip`.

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

## **Đặt hình ảnh biểu tượng và tiêu đề cho các đối tượng nhúng**

Để tùy chỉnh biểu tượng cho một đối tượng nhúng, gán một hình ảnh từ bộ sưu tập hình ảnh của bản trình chiếu vào ảnh trong định dạng được trả về bởi [get_SubstitutePictureFormat](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_substitutepictureformat/) và đặt chú thích bằng [set_SubstitutePictureTitle](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_substitutepicturetitle/). Ví dụ sử dụng một hình ảnh PNG cho hình dạng đầu tiên trên slide đầu tiên và gọi [set_IsObjectIcon](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_isobjecticon/) với `true` để hiển thị biểu tượng và chú thích.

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

## **Ngăn khung OLE Object bị thay đổi kích thước và vị trí**

Khi PowerPoint làm mới bản xem trước của đối tượng liên kết, khung có thể di chuyển hoặc thay đổi kích thước. Gọi [set_UpdateAutomatic](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_updateautomatic/) với `false` để yêu cầu cập nhật thủ công cho liên kết đó. Ví dụ áp dụng cài đặt này cho hình dạng đầu tiên trên slide đầu tiên khi nó là một khung OLE liên kết.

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

## **Trích xuất các tệp nhúng**

Đọc [get_EmbeddedFileData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleembeddeddatainfo/get_embeddedfiledata/) để trích xuất các byte gốc và [get_EmbeddedFileExtension](https://reference.aspose.com/slides/cpp/aspose.slides/ioleembeddeddatainfo/get_embeddedfileextension/) để đặt tên cho tệp đầu ra. Ví dụ này quét các hình dạng cấp cao nhất trên slide đầu tiên, bỏ qua các đối tượng liên kết, và ghi mỗi tệp nhúng vào thư mục hiện tại. Chỉ mục hình dạng phân biệt các tệp có cùng phần mở rộng.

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

## **Liệt kê các OLE Object được nhúng và liên kết**

Phương thức [get_ObjectProgId](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_objectprogid/) xác định loại đối tượng OLE liên kết với một ứng dụng. Ví dụ, `Word.Document.12` xác định một tài liệu Word. Phần mở rộng tệp nhúng là một giá trị riêng. Chỉ ProgID không thể xác nhận định dạng hoặc tính hợp lệ của dữ liệu đã lưu.

Ví dụ quét mọi slide trong `sample.pptx` và theo dõi [IGroupShape::get_Shapes](https://reference.aspose.com/slides/cpp/aspose.slides/igroupshape/get_shapes/) đến các nhóm lồng nhau. Đối với mỗi [IOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/), nó in ra số slide, [shape name](https://reference.aspose.com/slides/cpp/aspose.slides/ishape/get_name/), [get_IsObjectLink](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_isobjectlink/), và ProgID gốc. Một ProgID không quen sẽ xuất hiện như đã lưu. Một ProgID trống để lại cột cuối cùng trống. Ví dụ chỉ đọc siêu dữ liệu, mà không trích xuất, mở hoặc kích hoạt nội dung OLE.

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

## **FAQ**

**Điều gì xuất hiện khi tôi xuất một OLE object sang PDF hoặc hình ảnh?**

Khi xuất, sẽ hiển thị biểu tượng hoặc hình ảnh xem trước hiện trên slide. Để kiểm soát sự hiển thị, đặt một bản xem trước tùy chỉnh trước khi xuất. Để bao gồm tệp nhúng dưới dạng tệp đính kèm PDF, gọi [PdfOptions::set_IncludeOleData](https://reference.aspose.com/slides/cpp/aspose.slides.export/pdfoptions/set_includeoledata/) với `true`. Tùy chọn này mặc định bị tắt. Xem [Preserve Embedded OLE Files as PDF Attachments](/slides/vi/cpp/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Làm sao tôi có thể ngăn ngừa việc thay đổi vô tình khung OLE trong PowerPoint?**

Áp dụng [shape-level locks](/slides/vi/cpp/applying-protection-to-presentation/) để hạn chế các hành động như di chuyển hoặc thay đổi kích thước khung.

**Tại sao một đối tượng Excel liên kết lại di chuyển hoặc thay đổi kích thước khi tôi mở bản trình chiếu?**

PowerPoint có thể làm mới bản xem trước bằng cách sử dụng kích thước của phạm vi worksheet liên kết. Để giữ kích thước nhất quán, hãy điều chỉnh khung cho phù hợp với phạm vi hoặc tỷ lệ phạm vi vào một khung cố định và cung cấp bản xem trước phù hợp. Xem [Working Solution for Worksheet Resizing](/slides/vi/cpp/working-solution-for-worksheet-resizing/).

**Bản trình chiếu PPTX có thể lưu trữ đường dẫn tương đối cho một OLE object liên kết không?**

Đường dẫn tương đối chỉ có sẵn trong định dạng PPT cũ. Đối với PPTX, sử dụng đường dẫn đầy đủ mà người nhận có thể truy cập hoặc nhúng tệp vào bản trình chiếu.