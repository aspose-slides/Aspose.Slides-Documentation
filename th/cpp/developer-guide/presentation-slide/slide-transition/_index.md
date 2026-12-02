---
title: จัดการการเปลี่ยนผ่านสไลด์ในงานนำเสนอด้วย C++
linktitle: การเปลี่ยนผ่านสไลด์
type: docs
weight: 80
url: /th/cpp/slide-transition/
keywords:
- การเปลี่ยนผ่านสไลด์
- เพิ่มการเปลี่ยนผ่านสไลด์
- ใช้การเปลี่ยนผ่านสไลด์
- การเปลี่ยนผ่านสไลด์ขั้นสูง
- การเปลี่ยนผ่าน Morph
- ประเภทการเปลี่ยนผ่าน
- เอฟเฟกต์การเปลี่ยนผ่าน
- PowerPoint
- OpenDocument
- งานนำเสนอ
- C++
- Aspose.Slides
description: "ใช้การเปลี่ยนผ่านสไลด์, ตั้งค่าการเลื่อนสไลด์อัตโนมัติ, และปรับแต่ง Morph รวมถึงเอฟเฟกต์การเปลี่ยนผ่านอื่นๆ ด้วย Aspose.Slides สำหรับ C++."
---
## **ภาพรวม**

การเปลี่ยนผ่านของสไลด์ควบคุมว่าการแสดงสไลด์ปรากฏอย่างไรในระหว่างการแสดงสไลด์โชว์ ด้วย Aspose.Slides สำหรับ C++ คุณสามารถเลือกเอฟเฟ็กต์การเปลี่ยนผ่านสำหรับแต่ละสไลด์ กำหนดการเลื่อนต่อด้วยการคลิกเมาส์หรือด้วยตัวจับเวลา และปรับตัวเลือกเฉพาะของเอฟเฟ็กต์ได้ บทความนี้ใช้ตัวอย่าง C++ เพื่อใช้การเปลี่ยนผ่าน ตั้งค่าระยะเวลาการเปลี่ยนผ่านที่แน่นอน จัดการเวลาแสดงสไลด์ และสร้างการเปลี่ยนผ่าน Morph ระหว่างสองสไลด์ ตัวอย่างยังแสดงวิธีการบันทึกการตั้งค่าเป็นไฟล์ PPTX

## **เพิ่มการเปลี่ยนผ่านสไลด์**

เพื่อใช้การเปลี่ยนผ่าน ให้โหลดงานนำเสนอด้วยคลาส [Presentation](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/) และเข้าถึงการตั้งค่าการเปลี่ยนผ่านของสไลด์ผ่าน [get_SlideShowTransition](https://reference.aspose.com/slides/cpp/aspose.slides/ibaseslide/get_slideshowtransition/). เรียก [set_Type](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_type/) ด้วยค่าจาก enumeration [TransitionType](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/transitiontype/) จากนั้นบันทึกงานนำเสนอ

ตัวอย่างต่อไปนี้ใช้การเปลี่ยนผ่าน Circle กับสไลด์แรกและการเปลี่ยนผ่าน Comb กับสไลด์ที่สอง ใช้ไฟล์ `input.pptx` ที่มีอย่างน้อยสองสไลด์

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ISlideShowTransition.h>
#include <DOM/SlideShowTransition/TransitionType.h>
#include <Export/SaveFormat.h>
#include <system/console.h>

using namespace System;
using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace Aspose::Slides::SlideShow;

auto presentation = MakeObject<Presentation>(u"input.pptx");

if (presentation->get_Slides()->get_Count() >= 2)
{
    presentation->get_Slide(0)->get_SlideShowTransition()->set_Type(TransitionType::Circle);
    presentation->get_Slide(1)->get_SlideShowTransition()->set_Type(TransitionType::Comb);

    presentation->Save(u"slide-transitions.pptx", SaveFormat::Pptx);
}
else
{
    Console::WriteLine(u"The input presentation must contain at least two slides.");
}

presentation->Dispose();
```

## **การเปลี่ยนผ่านแบบล้อ**

เมธอด [set_Spokes](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/iwheeltransition/set_spokes/) ของ [IWheelTransition](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/iwheeltransition/) ควบคุมจำนวนส่วนรัศมีที่เปิดเผยสไลด์เป้าหมาย เรียก [set_Type](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_type/) ด้วย Wheel จาก [TransitionType](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/transitiontype/) ก่อนเข้าถึง [get_Value](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/get_value/) ในฐานะ [IWheelTransition](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/iwheeltransition/)

ตัวอย่างนี้สร้างคู่สไลด์ที่เหมือนกันสองชุด: สไลด์สีดำตามด้วยสไลด์ที่มีสี่เหลี่ยมสีทอง สไลด์เป้าหมายใช้จำนวน spoke เป็น 1 และ 8 โดยตั้งค่า speed เดียวกันผ่าน [set_Speed](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_speed/) และกำหนดระยะเวลาที่ชัดเจนเป็น 8,000 มิลลิวินาทีผ่าน [set_Duration](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_duration/) เพื่อให้สังเกตความแตกต่างได้ง่าย

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ISlideSize.h>
#include <DOM/ISlideShowTransition.h>
#include <DOM/IBackground.h>
#include <DOM/BackgroundType.h>
#include <DOM/IFillFormat.h>
#include <DOM/FillType.h>
#include <DOM/IColorFormat.h>
#include <DOM/IAutoShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ITextFrame.h>
#include <DOM/ShapeType.h>
#include <DOM/SlideShowTransition/IWheelTransition.h>
#include <DOM/SlideShowTransition/ITransitionValueBase.h>
#include <DOM/SlideShowTransition/TransitionType.h>
#include <DOM/SlideShowTransition/TransitionSpeed.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>
#include <drawing/size_f.h>
#include <system/object_ext.h>
#include <cstdint>

using namespace System;
using namespace System::Drawing;
using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace Aspose::Slides::SlideShow;

auto presentation = MakeObject<Presentation>();
auto slideWidth = presentation->get_SlideSize()->get_Size().get_Width();
auto slideHeight = presentation->get_SlideSize()->get_Size().get_Height();

auto blackSlide = presentation->get_Slide(0);
blackSlide->get_Shapes()->Clear();
blackSlide->get_Background()->set_Type(BackgroundType::OwnBackground);
blackSlide->get_Background()->get_FillFormat()->set_FillType(FillType::Solid);
blackSlide->get_Background()->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_Black());

auto destinationSlide = presentation->get_Slides()->AddClone(blackSlide);
auto rectangle = destinationSlide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 0, 0, slideWidth, slideHeight);
rectangle->get_FillFormat()->set_FillType(FillType::Solid);
rectangle->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_Gold());
rectangle->get_TextFrame()->set_Text(u"Wheel transition");

presentation->get_Slides()->AddClone(blackSlide);
presentation->get_Slides()->AddClone(destinationSlide);

const uint32_t spokeCounts[] = { 1, 8 };
for (auto i = 0; i < 2; i++)
{
    auto transition = presentation->get_Slide(i * 2 + 1)->get_SlideShowTransition();
    transition->set_Type(TransitionType::Wheel);
    auto wheelTransition = ExplicitCast<IWheelTransition>(transition->get_Value());
    wheelTransition->set_Spokes(spokeCounts[i]);
    transition->set_Speed(TransitionSpeed::Slow);
    transition->set_Duration(8000);
}

presentation->Save(u"wheel-transitions.pptx", SaveFormat::Pptx);

presentation->Dispose();
```

เปิดงานนำเสนอผลลัพธ์ใน PowerPoint แล้วเริ่มการแสดงสไลด์ ไปจากสไลด์ 1 ไปสไลด์ 2 จากนั้นจากสไลด์ 3 ไปสไลด์ 4 ในการเล่น PowerPoint จำนวน spoke ที่ตรวจสอบแล้วเป็น 1 จะเปิดเผยสไลด์ด้วยการกวาดตามเข็มนาฬิกาหนึ่งครั้ง; จำนวน 8 จะเปิดเผยโดยใช้ส่วนรัศมีแปดส่วนพร้อมกัน เนื้อหาเป้าหมายและเวลาการเปลี่ยนผ่านเหมือนกัน ดังนั้นความแตกต่างอยู่ที่จำนวนส่วนที่เปิดเผย

## **กำหนดทิศทาง Flythrough และการกระเด้ง**

บนสไลด์เป้าหมาย ให้เรียก [set_Type](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_type/) ด้วย `TransitionType::Flythrough` ก่อนเข้าถึงค่าที่ส่งคืนโดย [get_Value](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/get_value/) ในรูปแบบ [IFlyThroughTransition](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/iflythroughtransition/). ประเภทที่เลือกกำหนดว่ามีการตั้งค่าใดบ้างที่ใช้ได้ เรียก [set_Direction](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/iflythroughtransition/set_direction/) ด้วย `In` หรือ `Out` จาก [TransitionInOutDirectionType](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/transitioninoutdirectiontype/) เพื่อเลือกทิศทางการเคลื่อนที่ แล้วเรียก [set_HasBounce](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/iflythroughtransition/set_hasbounce/) ด้วย `true` เพื่อเพิ่มการกระเด้งให้การเคลื่อนที่

ตัวอย่างนี้สร้างสไลด์ที่มีสี่เหลี่ยมและสไลด์ที่มีวงกลม จากนั้นทำสำเนาคู่สไลด์ ทั้งสองการเปลี่ยนผ่านใช้ทิศทางเข้าและมีระยะเวลา 2 วินาที เพียงสไลด์ที่สองเท่านั้นมีการกระเด้ง

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/ILayoutSlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ISlideShowTransition.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IAutoShape.h>
#include <DOM/ShapeType.h>
#include <DOM/SlideShowTransition/IFlyThroughTransition.h>
#include <DOM/SlideShowTransition/ITransitionValueBase.h>
#include <DOM/SlideShowTransition/TransitionInOutDirectionType.h>
#include <DOM/SlideShowTransition/TransitionType.h>
#include <Export/SaveFormat.h>
#include <system/object_ext.h>
#include <initializer_list>

using namespace System;
using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace Aspose::Slides::SlideShow;

auto presentation = MakeObject<Presentation>();

auto source = presentation->get_Slide(0);
auto destination = presentation->get_Slides()->AddEmptySlide(source->get_LayoutSlide());
source->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 50, 100, 240, 150);
destination->get_Shapes()->AddAutoShape(ShapeType::Ellipse, 380, 200, 200, 200);

presentation->get_Slides()->AddClone(source);
auto destinationWithBounce = presentation->get_Slides()->AddClone(destination);

for (const auto& slide : { destination, destinationWithBounce })
{
    auto transition = slide->get_SlideShowTransition();
    transition->set_Type(TransitionType::Flythrough);
    transition->set_Duration(2000);

    auto flythrough = ExplicitCast<IFlyThroughTransition>(transition->get_Value());
    flythrough->set_Direction(TransitionInOutDirectionType::In);
    flythrough->set_HasBounce(slide == destinationWithBounce);
}

presentation->Save(u"flythrough.pptx", SaveFormat::Pptx);
presentation->Dispose();
```

เปิด `flythrough.pptx` ใน PowerPoint แล้วกด **F5** เพื่อเริ่มการแสดงสไลด์ ไปจากสไลด์ 1 ไปสไลด์ 2 เพื่อดูการเคลื่อนที่โดยไม่มีการกระเด้ง แล้วจากสไลด์ 3 ไปสไลด์ 4 เพื่อดูการกระเด้ง รูปภาพสไลด์คงที่แสดงเพียงรูปทรงที่อยู่ในสภาพนิ่ง

![การแสดงผล PowerPoint ข้างเคียงของการเปลี่ยนผ่าน Flythrough แบบเข้าภายในโดยไม่มีการกระเด้งทางซ้ายและมีการกระเด้งทางขวา](flythrough-bounce.gif)

## **ค่อยมืดผ่านสีดำด้วยการเปลี่ยนผ่าน Reveal**

ตั้งค่าประเภทการเปลี่ยนผ่านของสไลด์เป้าหมายเป็น Reveal แล้วเรียก [set_ThroughBlack](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/irevealtransition/set_throughblack/) บนอินเทอร์เฟซ [IRevealTransition](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/irevealtransition/) ตัวอย่างนี้สร้างสไลด์ต้นทางสีเทาเขียวและสไลด์เป้าหมายสีปะการัง แล้วทำสำเนาทั้งสองเพื่อให้คุณเปรียบเทียบการเปลี่ยนผ่าน 2‑วินาทีเดียวกันโดยเปิดหรือปิดการค่อยมืดผ่านสีดำ

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ISlideShowTransition.h>
#include <DOM/IBackground.h>
#include <DOM/BackgroundType.h>
#include <DOM/IFillFormat.h>
#include <DOM/FillType.h>
#include <DOM/IColorFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IAutoShape.h>
#include <DOM/ShapeType.h>
#include <DOM/ITextFrame.h>
#include <DOM/IParagraph.h>
#include <DOM/IPortion.h>
#include <DOM/IPortionFormat.h>
#include <DOM/SlideShowTransition/IRevealTransition.h>
#include <DOM/SlideShowTransition/ITransitionValueBase.h>
#include <DOM/SlideShowTransition/TransitionLeftRightDirectionType.h>
#include <DOM/SlideShowTransition/TransitionSpeed.h>
#include <DOM/SlideShowTransition/TransitionType.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>
#include <system/object_ext.h>

using namespace System;
using namespace System::Drawing;
using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace Aspose::Slides::SlideShow;

auto styleSlide = [](SharedPtr<ISlide> slide, Color background, const String& label)
{
    slide->get_Background()->set_Type(BackgroundType::OwnBackground);
    auto fill = slide->get_Background()->get_FillFormat();
    fill->set_FillType(FillType::Solid);
    fill->get_SolidFillColor()->set_Color(background);

    auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 160, 180, 400, 130);
    auto textFrame = shape->get_TextFrame();
    textFrame->set_Text(label);
    textFrame->get_Paragraph(0)->get_Portion(0)->get_PortionFormat()->set_FontHeight(44);
};

auto presentation = MakeObject<Presentation>();

auto source = presentation->get_Slide(0);
auto destination = presentation->get_Slides()->AddClone(source);
styleSlide(source, Color::get_Teal(), u"Source");
styleSlide(destination, Color::get_Coral(), u"Destination");
presentation->get_Slides()->AddClone(source);
presentation->get_Slides()->AddClone(destination);

for (auto index : {1, 3})
{
    auto transition = presentation->get_Slide(index)->get_SlideShowTransition();
    transition->set_Type(TransitionType::Reveal);
    transition->set_Speed(TransitionSpeed::Slow);
    transition->set_Duration(2000);

    auto reveal = ExplicitCast<IRevealTransition>(transition->get_Value());
    reveal->set_Direction(TransitionLeftRightDirectionType::Left);
    reveal->set_ThroughBlack(index == 3);
}

presentation->Save(u"reveal-transitions.pptx", SaveFormat::Pptx);
presentation->Dispose();
```

ใน PowerPoint ให้ไปจากสไลด์ 1 ไปสไลด์ 2 สีเทาเขียวจะค่อยมืดตรงเข้าสีปะการัง จากนั้นไปจากสไลด์ 3 ไปสไลด์ 4 หน้าจอจะมืดลงเป็นสีดำใกล้กับสีดำก่อนที่สไลด์ปะการังจะปรากฏ สไลด์ทั้งสองยังคงสีพื้นหลังเดิม

แถวด้านล่างแสดงเฟรมจาก PowerPoint ทุกครึ่งวินาที เปรียบเทียบเฟรมกลางของแต่ละแถวเพื่อดูผลของการตั้งค่า

![การเล่น PowerPoint กับ ThroughBlack ปิด (บน) และเปิด (ล่าง) เฉพาะแถวล่างที่ผ่านสีดำใกล้เคียง](reveal-through-black.png)

## **เพิ่มการเปลี่ยนผ่านสไลด์ขั้นสูง**

คุณสามารถกำหนดระยะเวลาที่สไลด์อยู่บนหน้าจอและว่าการคลิกเมาส์จะเลื่อนการแสดงสไลด์หรือไม่ วิธีต่อไปนี้ควบคุมพฤติกรรมนี้:

- [set_AdvanceOnClick](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_advanceonclick/) ให้ผู้ชมเลื่อนโดยคลิกเมาส์
- [set_AdvanceAfter](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_advanceafter/) เปิดการเลื่อนอัตโนมัติ
- [set_AdvanceAfterTime](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_advanceaftertime/) ระบุความล่าช้าก่อนการเลื่อนอัตโนมัติ (มิลลิวินาที)

เปิดการเลื่อนทั้งแบบคลิกและแบบกำหนดเวลาเพื่อให้ผู้ชมสามารถดำเนินการด้วยการคลิกหรือรอจนถึงตัวจับเวลา หากต้องการใช้เฉพาะตัวจับเวลา ให้เรียก [set_AdvanceOnClick](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_advanceonclick/) ด้วย `false` ความล่าช้าควบคุมเวลาที่การแสดงสไลด์ก้าวต่อไป; ไม่ได้กำหนดระยะเวลาของเอฟเฟกต์การเปลี่ยนผ่านเอง

ตัวอย่างนี้กำหนดเอฟเฟกต์ต่าง ๆ ให้กับสามสไลด์แรกและเปิดการเลื่อนอัตโนมัติหลัง 3, 5 และ 7 วินาทีตามลำดับ การคลิกเมาส์ก็สามารถเลื่อนสไลด์เหล่านี้ได้ ใช้ไฟล์ `input.pptx` ที่มีอย่างน้อยสามสไลด์

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ISlideShowTransition.h>
#include <DOM/SlideShowTransition/TransitionType.h>
#include <Export/SaveFormat.h>
#include <system/console.h>

using namespace System;
using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace Aspose::Slides::SlideShow;

auto presentation = MakeObject<Presentation>(u"input.pptx");

if (presentation->get_Slides()->get_Count() >= 3)
{
    auto firstTransition = presentation->get_Slide(0)->get_SlideShowTransition();
    firstTransition->set_Type(TransitionType::Circle);
    firstTransition->set_AdvanceOnClick(true);
    firstTransition->set_AdvanceAfter(true);
    firstTransition->set_AdvanceAfterTime(3000);

    auto secondTransition = presentation->get_Slide(1)->get_SlideShowTransition();
    secondTransition->set_Type(TransitionType::Comb);
    secondTransition->set_AdvanceOnClick(true);
    secondTransition->set_AdvanceAfter(true);
    secondTransition->set_AdvanceAfterTime(5000);

    auto thirdTransition = presentation->get_Slide(2)->get_SlideShowTransition();
    thirdTransition->set_Type(TransitionType::Zoom);
    thirdTransition->set_AdvanceOnClick(true);
    thirdTransition->set_AdvanceAfter(true);
    thirdTransition->set_AdvanceAfterTime(7000);

    presentation->Save(u"advanced-transitions.pptx", SaveFormat::Pptx);
}
else
{
    Console::WriteLine(u"The input presentation must contain at least three slides.");
}

presentation->Dispose();
```

เพื่อตรวจสอบว่าการเลื่อนตามเวลาเปิดอยู่หรือไม่ ให้เรียก [get_AdvanceAfter](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/get_advanceafter/). ค่าความล่าช้าที่เก็บอยู่เพียงอย่างเดียวไม่ได้บ่งบอกว่าตัวจับเวลาใช้งานอยู่

ตัวอย่างต่อไปเปิดไฟล์ที่บันทึกไว้ข้างต้น รายงานตัวจับเวลาที่เปิดใช้แต่ละรายการและปิดการเลื่อนอัตโนมัติสำหรับสไลด์ที่มีความล่าชุมากกว่าสองวินาที แล้วเปิดการคลิกเมาส์สำหรับสไลด์เหล่านั้นและบันทึกการตั้งค่าใหม่

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ISlideShowTransition.h>
#include <Export/SaveFormat.h>
#include <system/console.h>

using namespace System;
using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = MakeObject<Presentation>(u"advanced-transitions.pptx");

for (auto&& slide : presentation->get_Slides())
{
    auto transition = slide->get_SlideShowTransition();

    if (transition->get_AdvanceAfter())
    {
        Console::WriteLine(u"Slide {0}: advance after {1} ms.", slide->get_SlideNumber(), transition->get_AdvanceAfterTime());

        if (transition->get_AdvanceAfterTime() > 2000)
        {
            transition->set_AdvanceAfter(false);
            transition->set_AdvanceOnClick(true);
        }
    }
}

presentation->Save(u"adjusted-transitions.pptx", SaveFormat::Pptx);

presentation->Dispose();
```

## **ควบคุมระยะเวลาเปลี่ยนผ่านอย่างแม่นยำ**

ใช้ [set_Duration](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_duration/) เพื่อตั้งระยะเวลาที่แน่นอนของเอฟเฟกต์การเปลี่ยนผ่าน (มิลลิวินาที) วิธี [get_SlideShowTransition](https://reference.aspose.com/slides/cpp/aspose.slides/ibaseslide/get_slideshowtransition/) ของสไลด์เปิดเผยการตั้งค่าเหล่านี้ผ่าน [ISlideShowTransition](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/):

| เมธอด | วัตถุประสงค์ |
| --- | --- |
| [set_Duration](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_duration/) | กำหนดระยะเวลาของเอฟเฟกต์การเปลี่ยนผ่านเองเป็นมิลลิวินาที |
| [set_AdvanceAfterTime](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_advanceaftertime/) | กำหนดความล่าช้าก่อนสไลด์เลื่อนอัตโนมัติ (มิลลิวินาที) เรียก [set_AdvanceAfter](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_advanceafter/) ด้วย `true` เพื่อเปิดใช้งานตัวจับเวลานี้ |
| [set_Speed](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_speed/) | เลือกหมวดความเร็วที่กำหนดไว้ล่วงหน้าจาก [TransitionSpeed](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/transitionspeed/) ได้แก่ Slow, Medium, หรือ Fast ใช้เมื่อไม่ได้กำหนดระยะเวลาที่แน่นอน |

[set_Duration](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_duration/) ควบคุมเฉพาะเอฟเฟกต์การเปลี่ยนผ่าน; ไม่ได้กำหนดระยะเวลาที่สไลด์คงอยู่บนหน้าจอ จัดการความล่าช้าการเลื่อนอัตโนมัติแยกต่างหาก เมื่อไม่มีการกำหนดระยะเวลาชัดเจน Aspose.Slides จะพิจารณาเอฟเฟกต์จากประเภทการเปลี่ยนผ่านและค่าที่คืนจาก [get_Speed](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/get_speed/)

<!-- visual-explanation:slide-transition:start -->
[![แถบแยกระบุระยะเวลาเปลี่ยนผ่าน 750 มิลลิวินาทีและการตั้งค่าการก้าวอัตโนมัติ 5,000 มิลลิวินาที](visual-slide-transition-1f705a740cf6.svg)](visual-slide-transition-1f705a740cf6.svg)

*ตัวอย่างร่วมนี้ให้แต่ละสไลด์มีการเปลี่ยนผ่าน Fade 750 มิลลิวินาทีและเปิดใช้งานการเลื่อนอัตโนมัติที่ 5,000 มิลลิวินาที ระยะเวลาเปลี่ยนผ่านควบคุมเอฟเฟกต์; การเลื่อนควบคุมเวลาที่ออกจากสไลด์ แถบเหล่านี้เป็นการตั้งค่าแบบผัง ไม่ได้เป็นไทม์ไลน์ที่วัดจริง*
<!-- visual-explanation:slide-transition:end -->

### **ใช้ระยะเวลาเดียวกันกับทุกสไลด์**

เพื่อให้จังหวะสอดคล้อง ให้ใช้เอฟเฟกต์เดียวกันและระยะเวลาที่แน่นอนกับทุกสไลด์ ตัวอย่างนี้โหลด `input.pptx` เลือก Fade จาก [TransitionType](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/transitiontype/) และกำหนดระยะเวลา 750 มิลลิวินาทีสำหรับแต่ละการเปลี่ยนผ่าน แยกเปิดการเลื่อนอัตโนมัติหลัง 5,000 มิลลิวินาทีและปิดการเลื่อนด้วยคลิกเมาส์ แล้วบันทึกเป็น PPTX

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ISlideShowTransition.h>
#include <DOM/SlideShowTransition/TransitionType.h>
#include <Export/SaveFormat.h>

using namespace System;
using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace Aspose::Slides::SlideShow;

auto presentation = MakeObject<Presentation>(u"input.pptx");

for (auto&& slide : presentation->get_Slides())
{
    auto transition = slide->get_SlideShowTransition();
    transition->set_Type(TransitionType::Fade);
    transition->set_Duration(750);

    // กำหนดการเลื่อนอัตโนมัติแยกจากระยะเวลาเอฟเฟกต์
    transition->set_AdvanceAfter(true);
    transition->set_AdvanceAfterTime(5000);
    transition->set_AdvanceOnClick(false);
}

presentation->Save(u"precise-transitions.pptx", SaveFormat::Pptx);

presentation->Dispose();
```

### **ตั้งระยะเวลาต่างกันสำหรับสไลด์แต่ละอัน**

สไลด์ต่าง ๆ สามารถใช้ระยะเวลาเอฟเฟกต์ที่แตกต่างกันได้ ตัวอย่างเช่น ใช้การเปลี่ยนผ่านสั้นสำหรับสไลด์หัวข้อและใช้การเปลี่ยนผ่านยาวสำหรับสไลด์แนะนำส่วน ตัวอย่างนี้กำหนด 500 มิลลิวินาทีสำหรับสไลด์แรกและ 1,200 มิลลิวินาทีสำหรับสไลด์ที่สอง ใช้ไฟล์ `input.pptx` ที่มีอย่างน้อยสองสไลด์

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ISlideShowTransition.h>
#include <DOM/SlideShowTransition/TransitionType.h>
#include <Export/SaveFormat.h>
#include <system/console.h>

using namespace System;
using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace Aspose::Slides::SlideShow;

auto presentation = MakeObject<Presentation>(u"input.pptx");

if (presentation->get_Slides()->get_Count() >= 2)
{
    auto firstTransition = presentation->get_Slide(0)->get_SlideShowTransition();
    firstTransition->set_Type(TransitionType::Fade);
    firstTransition->set_Duration(500);

    auto secondTransition = presentation->get_Slide(1)->get_SlideShowTransition();
    secondTransition->set_Type(TransitionType::Push);
    secondTransition->set_Duration(1200);

    presentation->Save(u"individual-transition-durations.pptx", SaveFormat::Pptx);
}
else
{
    Console::WriteLine(u"The input presentation must contain at least two slides.");
}

presentation->Dispose();
```

### **ประสานการเปลี่ยนผ่านกับผลลัพธ์แอนิเมชัน**

เมื่อเตรียม [animated GIF](/slides/th/cpp/convert-powerpoint-to-animated-gif/), [HTML5 presentation](/slides/th/cpp/export-to-html5/), หรือ [video](/slides/th/cpp/convert-powerpoint-to-video/), ให้ตั้งระยะเวลาเปลี่ยนผ่านที่แน่นอนก่อนส่งออกเพื่อให้ตรงกับจังหวะที่ต้องการ ตัวอย่างเช่น ใช้การค่อยมืด 600 มิลลิวินาทีระหว่างฉาก และปรับความล่าช้าการเลื่อนของแต่ละสไลด์แยกต่างหากเพื่อให้มีเวลาสำหรับการบรรยายหรือเนื้อหา

สำหรับ GIF และวิดีโอ ให้ประสานอัตราเฟรมของผลลัพธ์กับระยะเวลาเอฟเฟกต์: 600 มิลลิวินาทีเท่ากับ 18 เฟรมที่ 30 เฟรมต่อวินาที ใน HTML5 ให้เปิดการเปลี่ยนผ่านแอนิเมชันในการตั้งค่าการส่งออก ตรวจสอบเอฟเฟกต์และตัวเลือกเวลาที่สนับสนุนโดยรูปแบบการส่งออกที่เลือกและดูตัวอย่างผลลัพธ์เพื่อยืนยันความสอดคล้องกัน

### **อ่านระยะเวลาเปลี่ยนผ่านที่มีอยู่**

เรียก [get_Duration](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/get_duration/) ก่อนแก้ไขการเปลี่ยนผ่านเพื่อดูว่ามีค่าที่ชัดเจนถูกเก็บหรือไม่ ค่า `-1` หมายความว่าไม่ได้กำหนดระยะเวลาที่ชัดเจน; ค่าที่ไม่เป็นลบจะแสดงระยะเวลาที่เก็บไว้เป็นมิลลิวินาที ค่าที่ไม่ได้ตั้งนี้ไม่ใช่ระยะเวลาการเล่นที่คำนวณ: Aspose.Slides จะใช้ประเภทการเปลี่ยนผ่านและค่าที่คืนจาก [get_Speed](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/get_speed/) เพื่อกำหนดระยะเวลานั้น การตั้งค่าประเภทการเปลี่ยนผ่านอาจทำให้กำหนดค่าเริ่มต้นของระยะเวลาขึ้น ดังนั้นควรตรวจสอบการตั้งค่าเดิมก่อน

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ISlideShowTransition.h>
#include <DOM/SlideShowTransition/TransitionType.h>
#include <DOM/SlideShowTransition/TransitionSpeed.h>
#include <system/console.h>

using namespace System;
using namespace Aspose::Slides;

auto presentation = MakeObject<Presentation>(u"input.pptx");

for (auto&& slide : presentation->get_Slides())
{
    auto transition = slide->get_SlideShowTransition();
    auto duration = transition->get_Duration();

    if (duration >= 0)
    {
        Console::WriteLine(u"Slide {0}: stored transition duration is {1} ms.", slide->get_SlideNumber(), duration);
    }
    else
    {
        Console::WriteLine(u"Slide {0}: no explicit duration; timing depends on {1} and {2}.", slide->get_SlideNumber(), transition->get_Type(), transition->get_Speed());
    }
}

presentation->Dispose();
```

## **การเปลี่ยนผ่าน Morph**

การเปลี่ยนผ่าน Morph ทำให้การเปลี่ยนแปลงระหว่างวัตถุบนสไลด์ต่อเนื่องเกิดการเคลื่อนไหว เพื่อสร้างเอฟเฟกต์ Morph อย่างง่าย ให้ทำสำเนาสไลด์ ย้ายหรือปรับขนาดวัตถุบนสำเนา แล้วใช้การเปลี่ยนผ่าน Morph กับสไลด์ที่สอง ซึ่งจะทำให้วัตถุตรงกันเคลื่อนที่จากสภาพเดิมไปยังสภาพที่แก้ไข

ตัวอย่างต่อไปนี้สร้างสไลด์ที่มีสี่เหลี่ยมข้อความ ทำสำเนาสไลด์และเปลี่ยนตำแหน่งและขนาดของสี่เหลี่ยมบนสำเนา จากนั้นเลือก Morph จาก enumeration [TransitionType](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/transitiontype/) สำหรับสไลด์ที่สอง เปิดไฟล์ที่บันทึกในตัวดูงานนำเสนอที่รองรับ Morph เพื่อดูเอฟเฟกต์ในระหว่างการแสดงสไลด์

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ISlideShowTransition.h>
#include <DOM/IAutoShape.h>
#include <DOM/IShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ITextFrame.h>
#include <DOM/ShapeType.h>
#include <DOM/SlideShowTransition/TransitionType.h>
#include <Export/SaveFormat.h>

using namespace System;
using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace Aspose::Slides::SlideShow;

auto presentation = MakeObject<Presentation>();

auto firstSlide = presentation->get_Slide(0);
auto rectangle = firstSlide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 100, 100, 400, 100);
rectangle->get_TextFrame()->set_Text(u"Morph transition");

auto secondSlide = presentation->get_Slides()->AddClone(firstSlide);
auto movedRectangle = secondSlide->get_Shape(0);
movedRectangle->set_X(movedRectangle->get_X() + 100);
movedRectangle->set_Y(movedRectangle->get_Y() + 50);
movedRectangle->set_Width(movedRectangle->get_Width() - 200);
movedRectangle->set_Height(movedRectangle->get_Height() - 10);

secondSlide->get_SlideShowTransition()->set_Type(TransitionType::Morph);

presentation->Save(u"morph-transition.pptx", SaveFormat::Pptx);

presentation->Dispose();
```

## **ประเภทการเปลี่ยนผ่าน Morph**

enumeration [TransitionMorphType](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/transitionmorphtype/) ควบคุมวิธีที่ Morph จับคู่และทำแอนิเมชันเนื้อหา:

- [ByObject](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/transitionmorphtype/) ปฏิบัติต่อแต่ละรูปทรงเป็นวัตถุทั้งหมด
- [ByWord](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/transitionmorphtype/) ทำแอนิเมชันข้อความโดยจับคู่คำตามที่เป็นไปได้
- [ByChar](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/transitionmorphtype/) ทำแอนิเมชันข้อความโดยจับคู่ตัวอักษรตามที่เป็นไปได้

เรียก [set_Type](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_type/) ด้วย Morph ก่อนเข้าถึง [get_Value](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/get_value/) ค่าที่ได้จะให้อินเทอร์เฟซ [IMorphTransition](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/imorphtransition/) ซึ่งเมธอด [set_MorphType](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/imorphtransition/set_morphtype/) เลือกโหมดการจับคู่

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ISlideShowTransition.h>
#include <DOM/SlideShowTransition/IMorphTransition.h>
#include <DOM/SlideShowTransition/ITransitionValueBase.h>
#include <DOM/SlideShowTransition/TransitionMorphType.h>
#include <DOM/SlideShowTransition/TransitionType.h>
#include <Export/SaveFormat.h>
#include <system/console.h>
#include <system/object_ext.h>

using namespace System;
using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace Aspose::Slides::SlideShow;

auto presentation = MakeObject<Presentation>(u"morph-transition.pptx");

if (presentation->get_Slides()->get_Count() >= 2)
{
    auto transition = presentation->get_Slide(1)->get_SlideShowTransition();
    transition->set_Type(TransitionType::Morph);

    auto morphTransition = AsCast<IMorphTransition>(transition->get_Value());
    if (morphTransition != nullptr)
    {
        morphTransition->set_MorphType(TransitionMorphType::ByWord);
        presentation->Save(u"morph-by-word.pptx", SaveFormat::Pptx);
    }
    else
    {
        Console::WriteLine(u"Morph transition options are unavailable.");
    }
}
else
{
    Console::WriteLine(u"The input presentation must contain at least two slides.");
}

presentation->Dispose();
```

## **ตั้งค่าเอฟเฟ็กต์การเปลี่ยนผ่าน**

บางการเปลี่ยนผ่านเปิดเผยตัวเลือกเพิ่มเติม เช่น ด้านหรือว่าเอฟเฟกต์เริ่มจากหน้าจอสีดำ ตัวเลือกที่ใช้ได้ขึ้นอยู่กับประเภทการเปลี่ยนผ่านที่เลือก ตั้งค่าประเภทก่อน จากนั้นใช้อินเทอร์เฟซที่เหมาะสมซึ่งได้จาก [get_Value](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/get_value/)

ตัวอย่างต่อไปนี้ใช้การเปลี่ยนผ่าน Cut กับสไลด์แรกของ `input.pptx` เรียก [set_FromBlack](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/ioptionalblacktransition/set_fromblack/) ด้วย `true` ผ่าน [IOptionalBlackTransition](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/ioptionalblacktransition/) เพื่อให้การเปลี่ยนผ่านเริ่มจากหน้าจอสีดำ

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ISlideShowTransition.h>
#include <DOM/SlideShowTransition/IOptionalBlackTransition.h>
#include <DOM/SlideShowTransition/ITransitionValueBase.h>
#include <DOM/SlideShowTransition/TransitionType.h>
#include <Export/SaveFormat.h>
#include <system/console.h>
#include <system/object_ext.h>

using namespace System;
using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace Aspose::Slides::SlideShow;

auto presentation = MakeObject<Presentation>(u"input.pptx");
auto transition = presentation->get_Slide(0)->get_SlideShowTransition();
transition->set_Type(TransitionType::Cut);

auto cutTransition = AsCast<IOptionalBlackTransition>(transition->get_Value());
if (cutTransition != nullptr)
{
    cutTransition->set_FromBlack(true);
    presentation->Save(u"cut-from-black.pptx", SaveFormat::Pptx);
}
else
{
    Console::WriteLine(u"Cut transition options are unavailable.");
}

presentation->Dispose();
```

## **FAQ**

**ฉันสามารถควบคุมความเร็วการเล่นของการเปลี่ยนผ่านสไลด์ได้หรือไม่?**

ใช่. ควรใช้ [set_Duration](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_duration/) เมื่อคุณต้องการระยะเวลาเอฟเฟกต์ที่แน่นอนเป็นมิลลิวินาที ใช้ [set_Speed](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_speed/) เมื่อหมวดความเร็วที่กำหนดไว้ล่วงหน้าใน [TransitionSpeed](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/transitionspeed/) — Slow, Medium, หรือ Fast — เพียงพอและไม่มีการกำหนดระยะเวลาชัดเจน การตั้งค่าเหล่านี้ควบคุมเอฟเฟกต์การเปลี่ยนผ่านแยกจากความล่าช้าการเลื่อนอัตโนมัติ

**ฉันสามารถแนบเสียงกับการเปลี่ยนผ่านและทำให้วนซ้ำได้หรือไม่?**

ใช่. กำหนดเสียงฝังด้วย [set_Sound](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_sound/), เรียก [set_SoundMode](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_soundmode/) ด้วย `StartSound` จาก enumeration [TransitionSoundMode](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/transitionsoundmode/) และเปิดการวนลูปด้วย [set_SoundLoop](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_soundloop/) เสียงจะวนจนกว่าจะมีเหตุการณ์เสียงถัดไปในการแสดงสไลด์

**วิธีที่เร็วที่สุดในการใช้การเปลี่ยนผ่านเดียวกันกับทุกสไลด์คืออะไร?**

วนลูปผ่านคอลเลกชันที่ได้จากเมธอด [get_Slides](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/get_slides/) ของงานนำเสนอและเรียก [set_Type](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/set_type/) ด้วยค่เดียวกันสำหรับการเปลี่ยนผ่านของแต่ละสไลด์ ตั้งค่าการเลื่อนและตัวเลือกเอฟเฟกต์ในลูปเดียวกันเพื่อให้พฤติกรรมสอดคล้องกันในทุกสไลด์

**ฉันจะตรวจสอบว่าการเปลี่ยนผ่านใดกำหนดอยู่ในสไลด์ปัจจุบันได้อย่างไร?**

เรียก [get_Type](https://reference.aspose.com/slides/cpp/aspose.slides/islideshowtransition/get_type/) บนการเปลี่ยนผ่านที่ได้จากเมธอด [get_SlideShowTransition](https://reference.aspose.com/slides/cpp/aspose.slides/ibaseslide/get_slideshowtransition/) ของสไลด์ มันจะคืนค่าจาก enumeration [TransitionType](https://reference.aspose.com/slides/cpp/aspose.slides.slideshow/transitiontype/) ค่า `None` หมายความว่าไม่มีการใช้เอฟเฟกต์การเปลี่ยนผ่าน

