---
title: مدیریت اشیای OLE در ارائه‌ها با C++
linktitle: مدیریت OLE
type: docs
weight: 40
url: /fa/cpp/manage-ole/
keywords:
- شی OLE
- پیونددهی و جاسازی شی
- افزودن OLE
- جاسازی OLE
- افزودن شی
- جاسازی شی
- افزودن فایل
- جاسازی فایل
- شی مرتبط
- فایل مرتبط
- تغییر OLE
- نماد OLE
- عنوان OLE
- استخراج OLE
- استخراج شی
- استخراج فایل
- PowerPoint
- ارائه
- C++
- Aspose.Slides
description: "فایل‌ها را جاسازی کنید، کتاب‌کارهای Excel را پیوند دهید، پیش‌نمایش OLE را به‌روزرسانی کنید و فایل‌های جاسازی‌شده را از ارائه‌های PowerPoint با Aspose.Slides برای C++ استخراج کنید."
---
## **معرفی**

پیونددهی و جاسازی شی (OLE) به یک اسلاید PowerPoint اجازه می‌دهد شی‌ای را که در برنامه‌ای دیگر ایجاد شده است، مانند یک نمودار از یک کتاب‌کار Excel، در خود داشته باشد. یک شی جاسازی‌شده داده‌های خود را در ارائه ذخیره می‌کند. یک شی مرتبط به یک فایل خارجی ارجاع می‌دهد.

PowerPoint می‌تواند شی را به صورت یک نماد نمایش دهد یا پیش‌نمایش محتوای آن را نشان دهد. دوبار کلیک بر روی شی آن را برای ویرایش فعال می‌کند وقتی برنامه مرتبط در دسترس باشد. [Aspose.Slides for C++](https://products.aspose.com/slides/cpp/) شی‌های جاسازی‌شده و مرتبط را به عنوان یک [OleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/oleobjectframe/) نشان می‌دهد.

## **افزودن قاب‌های شی OLE به اسلایدها**

برای جاسازی یک کتاب‌کار Excel با یک نمودار، بایت‌های کتاب‌کار و پسوند `xlsx` را به [OleEmbeddedDataInfo](https://reference.aspose.com/slides/cpp/aspose.slides.dom.ole/oleembeddeddatainfo/) پاس دهید. این پسوند نوع فایل را شناسایی می‌کند تا PowerPoint بتواند برنامه مرتبط را انتخاب کند. در این مثال، [AddOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addoleobjectframe/) کتاب‌کار را بر روی اولین اسلاید قرار می‌دهد و قاب را طوری تنظیم می‌کند که کل اسلاید را پوشش دهد.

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

### **افزودن قاب‌های شی OLE مرتبط**

بارگذاری مرتبط [AddOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addoleobjectframe/) یک شناسه کلاس OLE و مسیر فایل منبع را می‌گیرد. در اینجا، `Excel.Sheet.12` یک کتاب‌کار Excel را شناسایی می‌کند. مثال یک قاب 200 × 150 پوینت را 20 پوینت از لبه‌های بالا و چپ اولین اسلاید قرار می‌دهد. کتاب‌کار باید در مسیر ذخیره‌شده در دسترس بماند تا PowerPoint بتواند آن را باز کند.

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

## **دسترسی به قاب‌های شی OLE**

از [get_EmbeddedData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_embeddeddata/) برای خواندن فایلی که در یک قاب OLE جاسازی‌شده ذخیره شده استفاده کنید. این مثال اولین شکل روی اولین اسلاید را بررسی می‌کند و پسوند فایل و تعداد بایت‌ها را زمانی که داده‌های جاسازی‌شده موجود باشد چاپ می‌کند.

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

### **دسترسی به ویژگی‌های قاب شی OLE مرتبط**

برای یک قاب مرتبط، [get_IsObjectLink](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_isobjectlink/) مقدار `true` برمی‌گرداند و [get_LinkPathLong](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_linkpathlong/) فایل منبع را شناسایی می‌کند. مثال مسیر ذخیره‌شده را برای اولین شکل روی اولین اسلاید چاپ می‌کند. یک ارائه PPT می‌تواند مسیر نسبی را در [get_LinkPathRelative](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_linkpathrelative/) ذخیره کند که مثال در صورت موجود بودن آن را چاپ می‌کند.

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

## **تغییر داده‌های شی OLE**

{{% alert color="info" title="Note" %}}
این مثال از [Aspose.Cells for C++](https://docs.aspose.com/cells/cpp/) برای ویرایش کتاب‌کار جاسازی‌شده استفاده می‌کند.
{{% /alert %}}

این مثال یک کتاب‌کار XLSX جاسازی‌شده را در اولین شکل روی اولین اسلاید انتظار دارد. کتاب‌کار را از حافظه باز می‌کند، یک برچسب و سه مقدار را در سلول‌های E1:E4 در اولین ورک‌شیت می‌نویسد و کتاب‌کار را دوباره در حافظه به فرمت XLSX ذخیره می‌کند. [SetEmbeddedData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/setembeddeddata/) داده‌های ذخیره‌شده در قاب را جایگزین می‌کند تا سلول‌های ویرایش‌شده هنگام باز شدن کتاب‌کار جاسازی‌شده در دسترس باشند.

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

## **جاسازی انواع فایل دیگر در اسلایدها**

شما می‌توانید اسناد HTML، PDFها و آرشیوهای ZIP را نیز جاسازی کنید. این مثال از [AddOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addoleobjectframe/) برای قرار دادن یک سند HTML و یک آرشیو ZIP در قاب‌های جداگانه روی اولین اسلاید استفاده می‌کند. فراخوانی [set_IsObjectIcon](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_isobjecticon/) با `true` هر فایل را به صورت یک نماد نمایش می‌دهد که خواننده می‌تواند با دوبار کلیک آن را در برنامه مرتبط باز کند.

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

## **تنظیم نوع فایل برای اشیای جاسازی‌شده**

پسوند در [OleEmbeddedDataInfo](https://reference.aspose.com/slides/cpp/aspose.slides.dom.ole/oleembeddeddatainfo/) قالب بایت‌های ارائه‌شده را توصیف می‌کند. اگر اولین شکل روی اولین اسلاید پیش از این شامل یک آرشیو ZIP با پسوند نادرست باشد، از [SetEmbeddedData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/setembeddeddata/) برای اصلاح نوع آن استفاده کنید. مثال پسوند فعلی را چاپ می‌کند و همان بایت‌های آرشیو را با پسوند `zip` ذخیره می‌نماید.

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

## **تنظیم تصاویر نماد و عناوین برای اشیای جاسازی‌شده**

برای سفارشی‌سازی نماد یک شی جاسازی‌شده، یک تصویر از مجموعه تصاویر ارائه را به تصویر در قالبی که توسط [get_SubstitutePictureFormat](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_substitutepictureformat/) بازگردانده شده اختصاص دهید و عنوان را با [set_SubstitutePictureTitle](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_substitutepicturetitle/) تنظیم کنید. مثال از یک تصویر PNG برای اولین شکل روی اولین اسلاید استفاده می‌کند و با فراخوانی [set_IsObjectIcon](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_isobjecticon/) با `true` نماد و عنوان را نمایش می‌دهد.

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

## **جلوگیری از تغییر اندازه و موقعیت‌گذاری قاب شی OLE**

هنگامی که PowerPoint پیش‌نمایش یک شی مرتبط را تازه می‌کند، قاب می‌تواند حرکت کند یا اندازه‌اش تغییر یابد. با فراخوانی [set_UpdateAutomatic](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_updateautomatic/) با `false` به‌روزرسانی‌های دستی برای آن لینک درخواست کنید. مثال این تنظیم را برای اولین شکل روی اولین اسلاید زمانی که یک قاب OLE مرتبط است اعمال می‌کند.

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

## **استخراج فایل‌های جاسازی‌شده**

با خواندن [get_EmbeddedFileData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleembeddeddatainfo/get_embeddedfiledata/) بایت‌های اصلی استخراج می‌شوند و با [get_EmbeddedFileExtension](https://reference.aspose.com/slides/cpp/aspose.slides/ioleembeddeddatainfo/get_embeddedfileextension/) برای نام‌گذاری خروجی استفاده می‌شود. این مثال شکل‌های سطح بالا را در اولین اسلاید اسکن می‌کند، اشیای مرتبط را نادیده می‌گیرد و هر فایل جاسازی‌شده را در پوشه جاری می‌نویسد. شاخص شکل فایل‌های با همان پسوند را متمایز می‌کند.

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

## **فهرست اشیای OLE جاسازی‌شده و مرتبط**

متد [get_ObjectProgId](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_objectprogid/) نوع شی OLE مرتبط با برنامه را شناسایی می‌کند. به عنوان مثال، `Word.Document.12` یک سند Word را شناسایی می‌کند. پسوند فایل جاسازی‌شده یک مقدار جداگانه است. تنها ProgID نمی‌تواند فرمت یا اعتبار داده‌های ذخیره‌شده را تأیید کند.

مثال هر اسلاید در `sample.pptx` را اسکن می‌کند و با دنبال کردن [IGroupShape::get_Shapes](https://reference.aspose.com/slides/cpp/aspose.slides/igroupshape/get_shapes/) به گروه‌های تو در تو می‌پردازد. برای هر [IOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/) شماره اسلاید، [shape name](https://reference.aspose.com/slides/cpp/aspose.slides/ishape/get_name/)، [get_IsObjectLink](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_isobjectlink/) و ProgID اصلی را چاپ می‌کند. یک ProgID نام‌آشنا همان‌طور که ذخیره شده ظاهر می‌شود. یک ProgID خالی ستون آخر را خالی می‌گذارد. مثال فقط متادیتا را می‌خواند، بدون استخراج، باز کردن یا فعال‌سازی محتوای OLE.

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

## **سوالات متداول**

**چه چیزی هنگام خروجی‌گیری یک شی OLE به PDF یا تصویر ظاهر می‌شود؟**

خروجی نماد یا تصویر پیش‌نمایش قابل مشاهده روی اسلاید را نشان می‌دهد. برای کنترل ظاهر آن، قبل از خروجی‌گیری یک پیش‌نمایش سفارشی تنظیم کنید. برای شامل کردن فایل جاسازی‌شده به عنوان پیوست PDF، [PdfOptions::set_IncludeOleData](https://reference.aspose.com/slides/cpp/aspose.slides.export/pdfoptions/set_includeoledata/) را با `true` فراخوانی کنید. این گزینه به‌صورت پیش‌فرض غیرفعال است. ببینید [حفظ فایل‌های OLE جاسازی‌شده به عنوان پیوست PDF](/slides/fa/cpp/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**چگونه می‌توانم از تغییرات ناخواسته در یک قاب OLE در PowerPoint جلوگیری کنم؟**

[قفل‌های سطح شکل](/slides/fa/cpp/applying-protection-to-presentation/) را اعمال کنید تا اقدامات مانند جابجایی یا تغییر اندازه قاب محدود شوند.

**چرا یک شی Excel مرتبط هنگام باز کردن ارائه حرکت می‌کند یا اندازه‌اش تغییر می‌یابد؟**

PowerPoint ممکن است پیش‌نمایش را با استفاده از ابعاد محدوده صفحه‌کاری مرتبط تازه کند. برای حفظ سازگاری ابعاد، قاب را با محدوده منطبق کنید یا محدوده را به یک قاب ثابت مقیاس‌بندی کنید و پیش‌نمایشی مطابقت‌دار ارائه دهید. ببینید [راه حل عملی برای تغییر اندازه صفحه‌کاری](/slides/fa/cpp/working-solution-for-worksheet-resizing/).

**آیا یک ارائه PPTX می‌تواند مسیر نسبی برای یک شی OLE مرتبط ذخیره کند؟**

مسیر نسبی فقط در فرمت قدیمی PPT موجود است. برای PPTX از مسیر کامل استفاده کنید که گیرندگان بتوانند به آن دسترسی داشته باشند یا فایل را در ارائه جاسازی کنید.