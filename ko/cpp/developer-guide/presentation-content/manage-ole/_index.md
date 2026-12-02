---
title: C++에서 프레젠테이션의 OLE 객체 관리
linktitle: OLE 관리
type: docs
weight: 40
url: /ko/cpp/manage-ole/
keywords:
- OLE 객체
- 객체 연결 및 삽입
- OLE 추가
- OLE 삽입
- 객체 추가
- 객체 삽입
- 파일 추가
- 파일 삽입
- 연결된 객체
- 연결된 파일
- OLE 변경
- OLE 아이콘
- OLE 제목
- OLE 추출
- 객체 추출
- 파일 추출
- PowerPoint
- 프레젠테이션
- C++
- Aspose.Slides
description: "Aspose.Slides for C++를 사용하여 파일을 삽입하고, Excel 통합 문서를 연결하며, OLE 미리보기를 업데이트하고, PowerPoint 프레젠테이션에서 삽입된 파일을 추출합니다."
---
## **소개**

Object Linking and Embedding (OLE)은 PowerPoint 슬라이드에 Excel 통합 문서의 차트와 같이 다른 응용 프로그램에서 만든 객체를 포함할 수 있게 합니다. 삽입된 객체는 데이터가 프레젠테이션에 저장됩니다. 연결된 객체는 외부 파일을 참조합니다.

PowerPoint은 객체를 아이콘으로 표시하거나 내용 미리보기를 보여줄 수 있습니다. 객체를 더블 클릭하면 해당 응용 프로그램이 사용 가능할 때 편집 모드로 전환됩니다. [Aspose.Slides for C++](https://products.aspose.com/slides/cpp/)은 삽입형 및 연결형 객체를 모두 [OleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/oleobjectframe/)으로 나타냅니다.

## **슬라이드에 OLE 객체 프레임 추가**

차트가 포함된 Excel 통합 문서를 삽입하려면 통합 문서 바이트와 `xlsx` 확장자를 [OleEmbeddedDataInfo](https://reference.aspose.com/slides/cpp/aspose.slides.dom.ole/oleembeddeddatainfo/)에 전달합니다. 확장자는 파일 형식을 식별하여 PowerPoint가 해당 응용 프로그램을 선택하도록 합니다. 이 예제에서는 [AddOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addoleobjectframe/)을 사용해 첫 번째 슬라이드에 통합 문서를 배치하고 프레임 크기를 슬라이드 전체에 맞춥니다.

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

### **연결된 OLE 객체 프레임 추가**

[AddOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addoleobjectframe/)의 연결 오버로드는 OLE 클래스 식별자와 원본 파일 경로를 입력받습니다. 여기서 `Excel.Sheet.12`는 Excel 통합 문서를 나타냅니다. 예제에서는 첫 번째 슬라이드의 상단 및 왼쪽 가장자리에서 20포인트 떨어진 위치에 200 × 150포인트 크기의 프레임을 배치합니다. PowerPoint가 파일을 열 수 있도록 해당 경로에 통합 문서가 계속 존재해야 합니다.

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

## **OLE 객체 프레임에 접근**

삽입형 OLE 프레임에 저장된 파일을 읽으려면 [get_EmbeddedData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_embeddeddata/)를 사용합니다. 이 예제는 첫 번째 슬라이드의 첫 번째 도형을 검사하고, 삽입된 데이터가 존재할 경우 파일 확장자와 바이트 수를 출력합니다.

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

### **연결된 OLE 객체 프레임 속성에 접근**

연결된 프레임의 경우 [get_IsObjectLink](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_isobjectlink/)이 `true`를 반환하고, [get_LinkPathLong](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_linkpathlong/)이 원본 파일 경로를 식별합니다. 예제는 첫 번째 슬라이드의 첫 번째 도형에 저장된 경로를 출력합니다. PPT 프레젠테이션은 또한 [get_LinkPathRelative](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_linkpathrelative/)에 상대 경로를 저장할 수 있으며, 예제에서는 해당 경로가 존재할 경우 출력합니다.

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

## **OLE 객체 데이터 변경**

{{% alert color="info" title="Note" %}}
이 예제는 삽입된 통합 문서를 편집하기 위해 [Aspose.Cells for C++](https://docs.aspose.com/cells/cpp/)를 사용합니다.
{{% /alert %}}

예제는 첫 번째 슬라이드의 첫 번째 도형에 삽입된 XLSX 통합 문서를 기대합니다. 메모리에서 통합 문서를 열고, 첫 번째 워크시트의 셀 E1:E4에 라벨과 세 개의 값을 기록한 뒤, XLSX 형식으로 다시 메모리에 저장합니다. [SetEmbeddedData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/setembeddeddata/)는 프레임에 저장된 데이터를 교체하여 편집된 셀이 삽입된 통합 문서를 열 때 사용할 수 있도록 합니다.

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

## **슬라이드에 다른 파일 형식 삽입**

HTML 문서, PDF 및 ZIP 압축 파일도 삽입할 수 있습니다. 이 예제는 [AddOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addoleobjectframe/)을 사용해 첫 번째 슬라이드에 HTML 문서와 ZIP 압축 파일을 각각 별도의 프레임에 배치합니다. [set_IsObjectIcon](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_isobjecticon/)에 `true`를 전달하면 각 파일이 아이콘으로 표시되며, 사용자는 아이콘을 더블 클릭해 연결된 응용 프로그램에서 열 수 있습니다.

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

## **삽입된 객체의 파일 형식 지정**

[OleEmbeddedDataInfo](https://reference.aspose.com/slides/cpp/aspose.slides.dom.ole/oleembeddeddatainfo/)의 확장자는 제공된 바이트의 형식을 설명합니다. 첫 번째 슬라이드의 첫 번째 도형이 이미 잘못된 확장자를 가진 ZIP 압축 파일을 포함하고 있다면, [SetEmbeddedData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/setembeddeddata/)를 사용해 형식을 올바르게 지정할 수 있습니다. 예제는 현재 확장자를 출력하고 동일한 압축 파일 바이트를 `zip` 확장자로 저장합니다.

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

## **삽입 객체의 아이콘 이미지와 제목 설정**

삽입된 객체의 아이콘을 사용자 정의하려면 프레젠테이션 이미지 컬렉션에서 이미지를 가져와 [get_SubstitutePictureFormat](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_substitutepictureformat/)이 반환하는 형식에 할당하고, [set_SubstitutePictureTitle](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_substitutepicturetitle/)으로 캡션을 지정합니다. 예제는 첫 번째 슬라이드의 첫 번째 도형에 PNG 이미지를 사용하고, [set_IsObjectIcon](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_isobjecticon/)에 `true`를 설정해 아이콘과 캡션을 표시합니다.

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

## **OLE 객체 프레임의 크기 및 위치 변경 방지**

PowerPoint가 연결된 객체의 미리보기를 새로 고칠 때 프레임이 이동하거나 크기가 바뀔 수 있습니다. 해당 링크에 대해 수동 업데이트를 요청하려면 [set_UpdateAutomatic](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_updateautomatic/)에 `false`를 지정합니다. 예제는 첫 번째 슬라이드의 첫 번째 도형이 연결된 OLE 프레임인 경우 이 설정을 적용합니다.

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

## **삽입된 파일 추출**

[get_EmbeddedFileData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleembeddeddatainfo/get_embeddedfiledata/)를 읽어 원본 바이트를 추출하고, [get_EmbeddedFileExtension](https://reference.aspose.com/slides/cpp/aspose.slides/ioleembeddeddatainfo/get_embeddedfileextension/)으로 출력 파일의 확장자를 지정합니다. 이 예제는 첫 번째 슬라이드의 최상위 도형을 검사하면서 연결된 객체는 건너뛰고, 각 삽입 파일을 현재 디렉터리에 저장합니다. 도형 인덱스는 동일한 확장자를 가진 파일을 구분하는 데 사용됩니다.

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

## **삽입 및 연결된 OLE 객체 목록**

[get_ObjectProgId](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_objectprogid/) 메서드는 해당 응용 프로그램과 연결된 OLE 객체 유형을 식별합니다. 예를 들어 `Word.Document.12`는 Word 문서를 나타냅니다. 삽입된 파일 확장자는 별도의 값으로 제공됩니다. ProgID만으로는 저장된 데이터의 형식이나 유효성을 확인할 수 없습니다.

예제는 `sample.pptx`의 모든 슬라이드를 스캔하고, [IGroupShape::get_Shapes](https://reference.aspose.com/slides/cpp/aspose.slides/igroupshape/get_shapes/)를 따라 중첩 그룹을 탐색합니다. 각 [IOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/)에 대해 슬라이드 번호, [shape name](https://reference.aspose.com/slides/cpp/aspose.slides/ishape/get_name/), [get_IsObjectLink](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_isobjectlink/), 원본 ProgID를 출력합니다. 익숙하지 않은 ProgID는 그대로 저장된 값으로 표시되며, 빈 ProgID는 마지막 열을 비워 둡니다. 예제는 메타데이터만 읽으며, OLE 콘텐츠를 추출하거나 열거나 활성화하지 않습니다.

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

**OLE 객체를 PDF 또는 이미지로 내보낼 때 무엇이 표시됩니까?**

내보내기 결과는 슬라이드에 표시된 아이콘 또는 미리보기 이미지가 나타납니다. 표시 방식을 제어하려면 내보내기 전에 사용자 정의 미리보기를 설정하십시오. 삽입된 파일을 PDF 첨부 파일로 포함하려면 [PdfOptions::set_IncludeOleData](https://reference.aspose.com/slides/cpp/aspose.slides.export/pdfoptions/set_includeoledata/)에 `true`를 전달합니다. 이 옵션은 기본적으로 비활성화되어 있습니다. 자세한 내용은 [Preserve Embedded OLE Files as PDF Attachments](/slides/ko/cpp/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments)을 참고하십시오.

**PowerPoint에서 OLE 프레임을 실수로 변경하지 않으려면 어떻게 해야 합니까?**

[shape-level locks](/slides/ko/cpp/applying-protection-to-presentation/)을 적용하여 프레임 이동 또는 크기 조정과 같은 작업을 제한할 수 있습니다.

**프레젠테이션을 열 때 연결된 Excel 객체가 이동하거나 크기가 변하는 이유는 무엇입니까?**

PowerPoint가 연결된 워크시트 범위의 치수를 사용해 미리보기를 새로 고칠 수 있습니다. 치수를 일관되게 유지하려면 프레임을 범위에 맞추거나 고정된 프레임에 맞게 범위를 스케일링하고 일치하는 미리보드를 제공하십시오. 자세한 내용은 [Working Solution for Worksheet Resizing](/slides/ko/cpp/working-solution-for-worksheet-resizing/)를 확인하십시오.

**PPTX 프레젠테이션이 연결된 OLE 객체에 대한 상대 경로를 저장할 수 있나요?**

상대 경로는 기존 PPT 형식에서만 지원됩니다. PPTX에서는 수신자가 액세스할 수 있는 전체 경로를 사용하거나 파일을 프레젠테이션에 삽입하십시오.