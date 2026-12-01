---
title: Áp dụng hiệu ứng hình dạng trong bài thuyết trình bằng C++
linktitle: Hiệu ứng hình
type: docs
weight: 30
url: /vi/cpp/shape-effect/
keywords:
- hiệu ứng hình dạng
- hiệu ứng bóng
- hiệu ứng phản chiếu
- hiệu ứng phát sáng
- hiệu ứng cạnh mềm
- định dạng hiệu ứng
- PowerPoint
- bản trình bày
- C++
- Aspose.Slides
description: "Biến đổi các tệp PPT và PPTX của bạn với các hiệu ứng hình dạng tiên tiến bằng Aspose.Slides cho C++ — tạo các slide nổi bật, chuyên nghiệp trong vài giây."
---
## **Giới thiệu**

Trong khi các hiệu ứng trong PowerPoint có thể được sử dụng để làm nổi bật một hình dạng, chúng khác với [đổ màu](/slides/vi/cpp/shape-formatting/#gradient-fill) hoặc đường viền. Sử dụng các hiệu ứng PowerPoint, bạn có thể tạo ra những phản chiếu thuyết phục trên một hình dạng, làm lan tỏa ánh sáng phát sáng của hình dạng, v.v.

![Hiệu ứng hình](shape-effect.png)

PowerPoint cung cấp sáu hiệu ứng có thể áp dụng cho các hình dạng. Bạn có thể áp dụng một hoặc nhiều hiệu ứng cho một hình dạng.

Một số kết hợp của các hiệu ứng trông tốt hơn so với những cái khác. Vì lý do này, PowerPoint có các tùy chọn dưới **Preset**. Các tùy chọn Preset cơ bản là sự kết hợp của hai hoặc nhiều hiệu ứng được biết là trông tốt khi sử dụng cùng nhau. Nhờ vậy, khi chọn một preset, bạn sẽ không phải tốn thời gian thử nghiệm hoặc kết hợp các hiệu ứng khác nhau để tìm ra một kết hợp ưng ý.

Aspose.Slides cung cấp các thuộc tính và phương thức dưới lớp [EffectFormat](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/) cho phép bạn áp dụng các hiệu ứng tương tự cho các hình dạng trong bài thuyết trình PowerPoint.

## **Áp dụng hiệu ứng bóng**

Aspose.Slides for C++ hỗ trợ bóng ngoài và bóng trong cho các hình dạng. Bạn có thể tùy chỉnh màu, hướng, khoảng cách và bán kính mờ để phù hợp với thiết kế của bản trình bày.

### **Áp dụng bóng bên ngoài**

Sử dụng bóng bên ngoài để làm cho một thẻ hoặc bảng điều khiển nổi bật so với nền slide. Bóng mở rộng ra ngoài các cạnh của hình dạng, tạo ấn tượng rằng hình dạng được nâng lên phía trên slide. Điều chỉnh màu, hướng, khoảng cách và bán kính mờ để phù hợp với ánh sáng và phong cách của mẫu.

Đoạn mã C++ này cho thấy cách áp dụng [outer shadow effect](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/get_outershadoweffect/) cho một hình chữ nhật:

```cpp
#include <DOM/Effects/IOuterShadow.h>
#include <DOM/IAutoShape.h>
#include <DOM/IColorFormat.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::RoundCornerRectangle, 20.0f, 20.0f, 200.0f, 100.0f);
auto effectFormat = shape->get_EffectFormat();
effectFormat->EnableOuterShadowEffect();
auto outerShadowEffect = effectFormat->get_OuterShadowEffect();
outerShadowEffect->get_ShadowColor()->set_Color(Color::get_DarkGray());
outerShadowEffect->set_Distance(10);
outerShadowEffect->set_Direction(45.0f);

presentation->Save(u"shadow_effect.pptx", SaveFormat::Pptx);
```

![Hiệu ứng bóng](shadow_effect.png)

#### **Kiểm soát hướng bóng khi hình dạng xoay**

Mặc định, một bóng ngoài sẽ xoay cùng với hình dạng của nó. Để các hình dạng có các góc quay khác nhau xuất hiện được chiếu sáng từ cùng một hướng, gọi [set_RotateShadowWithShape](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ioutershadow/set_rotateshadowwithshape/) với `false` và sử dụng [set_Direction](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ioutershadow/set_direction/) để đặt góc cho bóng của chúng.

Ví dụ tạo hai mũi tên với bóng xám lệch sang phải (0°). Sau đó sao chép slide và xoay cả hai mũi tên 90° theo chiều kim đồng hồ.

```cpp
#include <DOM/Effects/IOuterShadow.h>
#include <DOM/FillType.h>
#include <DOM/IAutoShape.h>
#include <DOM/IColorFormat.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IFillFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
auto before = presentation->get_Slide(0);

auto left = before->get_Shapes()->AddAutoShape(ShapeType::RightArrow, 55, 130, 110, 60);
left->get_FillFormat()->set_FillType(FillType::Solid);
left->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_SteelBlue());
left->get_LineFormat()->get_FillFormat()->set_FillType(FillType::NoFill);

left->get_EffectFormat()->EnableOuterShadowEffect();
auto shadow = left->get_EffectFormat()->get_OuterShadowEffect();
shadow->get_ShadowColor()->set_Color(Color::get_Gray());
shadow->set_Direction(0);
shadow->set_Distance(42);
shadow->set_BlurRadius(0);
shadow->set_RotateShadowWithShape(true);

auto right = before->get_Shapes()->AddClone(left);
right->set_X(395);
right->get_EffectFormat()->get_OuterShadowEffect()->set_RotateShadowWithShape(false);

auto after = presentation->get_Slides()->AddClone(before);
for (auto i = 0; i < after->get_Shapes()->get_Count(); ++i)
{
    after->get_Shape(i)->set_Rotation(90);
}

presentation->Save(u"arrow_shadows.pptx", SaveFormat::Pptx);
```

Trên slide thứ hai, mũi tên bên trái đổ bóng xuống dưới, trong khi mũi tên bên phải vẫn đổ bóng sang phải. Hướng đã cấu hình vẫn giữ là 0° cho cả hai bóng.

![Kết xuất PowerPoint trước và sau khi quay 90°. Cả hai bóng đều bắt đầu ở bên phải. Sau khi quay, bóng di chuyển xuống dưới mũi tên trái và vẫn ở bên phải của mũi tên phải.](arrow-shadow-rotation.png)

### **Áp dụng bóng bên trong**

Khi tái tạo phong cách trực quan của một mẫu, sử dụng bóng bên trong để tạo cảm giác khối thẻ hoặc bảng điều khiển bị chùn xuống. Bóng ngoài mở rộng ra ngoài hình dạng và làm nó trông nổi lên, trong khi bóng bên trong làm tối các cạnh bên trong của nó.

Gọi [EnableInnerShadowEffect](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/enableinnershadoweffect/), sau đó cấu hình [InnerShadowEffect](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/get_innershadoweffect/). Giá trị bán kính mờ lớn hơn tạo ra các cạnh mềm hơn.

Đoạn mã C++ này tạo một thẻ màu xanh nhạt với bóng bên trong màu xám đậm và lưu nó dưới dạng tệp PPTX:

```cpp
#include <DOM/Effects/IInnerShadow.h>
#include <DOM/IAutoShape.h>
#include <DOM/IColorFormat.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IFillFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/FillType.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 20.0f, 20.0f, 200.0f, 100.0f);
shape->get_FillFormat()->set_FillType(FillType::Solid);
shape->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_LightBlue());
shape->get_LineFormat()->get_FillFormat()->set_FillType(FillType::NoFill);

shape->get_EffectFormat()->EnableInnerShadowEffect();
auto shadow = shape->get_EffectFormat()->get_InnerShadowEffect();
shadow->get_ShadowColor()->set_Color(Color::get_DimGray());
shadow->set_Direction(225);
shadow->set_Distance(7);
shadow->set_BlurRadius(6);

presentation->Save(u"inner_shadow_effect.pptx", SaveFormat::Pptx);
```

![Hình chữ nhật màu xanh nhạt với bóng bên trong](inner_shadow_effect.png)

Để xóa bỏ bóng bên trong, gọi [DisableInnerShadowEffect](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/disableinnershadoweffect/) trên định dạng hiệu ứng của hình dạng.

### **Áp dụng, Thay đổi và Xóa bỏ bóng Preset**

Gọi [EnablePresetShadowEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/enablepresetshadoweffect/) và sử dụng [set_Preset](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ipresetshadow/set_preset/) để chọn một [PresetShadowType](https://reference.aspose.com/slides/cpp/aspose.slides/presetshadowtype/). Để chuyển đổi kiểu, thay đổi preset trên cùng một hình dạng. Gọi [DisablePresetShadowEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/disablepresetshadoweffect/) để xóa bỏ bóng trong khi vẫn giữ nguyên đổ màu và đường viền.

Ví dụ này giữ một bản sao của hình chữ nhật ở mỗi giai đoạn. Cả hai bóng đều lệch 10 điểm. Hướng 225° đặt bóng đầu tiên phía trên và bên trái của hình chữ nhật, và 45° đặt bóng thứ hai phía dưới và bên phải.

```cpp
#include <DOM/Effects/IPresetShadow.h>
#include <DOM/FillType.h>
#include <DOM/IAutoShape.h>
#include <DOM/IColorFormat.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IFillFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/IParagraph.h>
#include <DOM/IParagraphFormat.h>
#include <DOM/IPortionFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideSize.h>
#include <DOM/ITextFrame.h>
#include <DOM/Presentation.h>
#include <DOM/PresetShadowType.h>
#include <DOM/ShapeType.h>
#include <DOM/SlideSizeScaleType.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>
#include <system/enum.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
presentation->get_SlideSize()->SetSize(800, 120, SlideSizeScaleType::DoNotScale);
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto shape = shapes->AddAutoShape(ShapeType::Rectangle, 15, 30, 170, 60);
shape->get_FillFormat()->set_FillType(FillType::Solid);
shape->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_SteelBlue());
auto outline = shape->get_LineFormat()->get_FillFormat();
outline->set_FillType(FillType::Solid);
outline->get_SolidFillColor()->set_Color(Color::get_DarkBlue());
auto textFrame = shape->get_TextFrame();
textFrame->set_Text(u"No shadow");
textFrame->get_Paragraph(0)->get_ParagraphFormat()->get_DefaultPortionFormat()->set_FontHeight(14);
shapes->AddClone(shape);

shape->set_X(shape->get_X() + 200);
auto effectFormat = shape->get_EffectFormat();
effectFormat->EnablePresetShadowEffect();
auto shadow = effectFormat->get_PresetShadowEffect();
shadow->set_Preset(PresetShadowType::TopLeftDropShadow);
shadow->set_Distance(10);
shadow->set_Direction(225);
textFrame->set_Text(System::Enum<PresetShadowType>::GetName(shadow->get_Preset()));
shapes->AddClone(shape);

shape->set_X(shape->get_X() + 200);
shadow->set_Preset(PresetShadowType::BottomRightDropShadow);
shadow->set_Direction(45);
textFrame->set_Text(System::Enum<PresetShadowType>::GetName(shadow->get_Preset()));
shapes->AddClone(shape);

shape->set_X(shape->get_X() + 200);
effectFormat->DisablePresetShadowEffect();
textFrame->set_Text(u"No shadow");

presentation->Save(u"preset_shadows.pptx", SaveFormat::Pptx);
```

| Ban đầu | Preset đầu tiên | Preset thứ hai | Sau khi xóa |
| :---: | :---: | :---: | :---: |
| ![Không có bóng](preset_shadow_original.png) | ![Bóng rơi Trên Trái](preset_shadow_top_left.png) | ![Bóng rơi Dưới Phải](preset_shadow_bottom_right.png) | ![Không có bóng sau khi xóa](preset_shadow_removed.png) |

## **Áp dụng hiệu ứng phản chiếu**

Để áp dụng hiệu ứng phản chiếu trong Aspose.Slides for C++, bạn có thể thêm một phản chiếu giống gương vào các hình dạng, điều chỉnh các tham số như khoảng cách, độ trong suốt và kích thước. Hiệu ứng này nâng cao thẩm mỹ của bản trình bày bằng cách cung cấp cho các hình dạng một vẻ ngoài mượt mà và tinh tế hơn. Nó dễ thực hiện với mã đơn giản, cho phép áp dụng nhanh chóng trên nhiều yếu tố để đạt được thiết kế nhất quán.

Đoạn mã C++ này cho thấy cách áp dụng [reflection effect](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/get_reflectioneffect/) cho một hình dạng:

```cpp
#include <DOM/Effects/IReflection.h>
#include <DOM/IAutoShape.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/RectangleAlignment.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::RoundCornerRectangle, 20.0f, 20.0f, 200.0f, 100.0f);
auto effectFormat = shape->get_EffectFormat();
effectFormat->EnableReflectionEffect();
auto reflectionEffect = effectFormat->get_ReflectionEffect();
reflectionEffect->set_RectangleAlign(RectangleAlignment::Bottom);
reflectionEffect->set_Direction(90.0f);
reflectionEffect->set_Distance(40);
reflectionEffect->set_BlurRadius(2);

presentation->Save(u"reflection_effect.pptx", SaveFormat::Pptx);
```

![Hiệu ứng phản chiếu](reflection_effect.png)

#### **Kiểm soát độ mờ của phản chiếu**

[set_StartPosAlpha](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ireflection/set_startposalpha/) và [set_EndPosAlpha](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ireflection/set_endposalpha/) chỉ định **vị trí** bắt đầu và kết thúc độ mờ, tính theo phần trăm khoảng cách dọc theo gradient. [set_StartReflectionOpacity](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ireflection/set_startreflectionopacity/) và [set_EndReflectionOpacity](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ireflection/set_endreflectionopacity/) chỉ định **độ đục** của phản chiếu tại các vị trí đó. Ví dụ, với vị trí 0% và 50% và độ đục 80% và 0%, phản chiếu bắt đầu ở độ đục 80% và dần trong suốt khi đạt tới giữa gradient.

[set_Direction](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ireflection/set_direction/) xác định góc mà phản chiếu lệch khỏi hình dạng. [set_FadeDirection](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ireflection/set_fadedirection/) xác định góc mà độ đục thay đổi. Ví dụ đặt tất cả năm phản chiếu dưới các hình chữ nhật và giữ nguyên tỉ lệ, khoảng cách và độ mờ.

```cpp
#include <DOM/Effects/IReflection.h>
#include <DOM/IAutoShape.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideSize.h>
#include <DOM/Presentation.h>
#include <DOM/RectangleAlignment.h>
#include <DOM/ShapeType.h>
#include <DOM/SlideSizeScaleType.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
presentation->get_SlideSize()->SetSize(720, 200, SlideSizeScaleType::DoNotScale);
auto slide = presentation->get_Slide(0);

struct FadeSettings
{
    int startPos;
    int endPos;
    int startOpacity;
    int endOpacity;
    int fadeAngle;
};

const FadeSettings settings[] = {
    {0, 100, 80, 0, 90},
    {50, 100, 80, 0, 90},
    {0, 50, 80, 0, 90},
    {0, 100, 50, 25, 90},
    {0, 100, 80, 0, 0}
};

auto x = 16.0f;
for (const auto& fade : settings)
{
    auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, x, 48, 112, 62);
    auto effectFormat = shape->get_EffectFormat();
    effectFormat->EnableReflectionEffect();
    auto reflection = effectFormat->get_ReflectionEffect();
    reflection->set_RectangleAlign(RectangleAlignment::Bottom);
    reflection->set_Direction(90);
    reflection->set_Distance(6);
    reflection->set_ScaleHorizontal(100);
    reflection->set_ScaleVertical(-100);
    reflection->set_BlurRadius(0);
    reflection->set_StartPosAlpha(fade.startPos);
    reflection->set_EndPosAlpha(fade.endPos);
    reflection->set_StartReflectionOpacity(fade.startOpacity);
    reflection->set_EndReflectionOpacity(fade.endOpacity);
    reflection->set_FadeDirection(fade.fadeAngle);
    x += 144;
}

presentation->Save(u"reflection_fade.pptx", SaveFormat::Pptx);
```

![Năm hình chữ nhật có nhãn trong một hàng. Bốn phản chiếu đầu tiên mờ xuống dưới và cái cuối cùng mờ sang phải.](reflection_fade.png)

Bản minh họa cho thấy năm cài đặt từ trái sang phải.

- **Cơ bản.** Độ đục giảm từ 80% xuống 0% trên toàn bộ chiều cao của phản chiếu.
- **Bắt đầu trễ hơn.** Nửa trên vẫn ở độ đục 80%. Độ mờ bắt đầu từ giữa.
- **Kết thúc sớm hơn.** Phản chiếu đạt độ đục 0% ở giữa, để nửa dưới trong suốt.
- **Độ đục khác nhau.** Độ mờ trải toàn bộ chiều cao, bắt đầu ở 50% và kết thúc ở 25%, vì vậy cạnh dưới vẫn nhìn thấy được.
- **Mờ ngang.** So sánh hình chữ nhật cuối cùng với cơ bản ở phía trái xa nhất. Cả hai phản chiếu đều lệch xuống dưới 90°. Thay đổi góc mờ từ 90° sang 0° làm gradient chuyển sang bên phải.

## **Áp dụng hiệu ứng phát sáng**

Để áp dụng hiệu ứng phát sáng cho một hình dạng trong Aspose.Slides for C++, bạn có thể thêm một hào quang mềm mại quanh các hình dạng, điều chỉnh các thuộc tính như màu và kích thước. Hiệu ứng này giúp các hình dạng nổi bật và thêm một yếu tố trực quan thu hút mắt vào bản trình bày của bạn. Nó dễ thực hiện với mã tối thiểu, nâng cao tổng thể giao diện các slide.

Đoạn mã C++ này cho thấy cách áp dụng [glow effect](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/get_gloweffect/) cho một hình dạng:

```cpp
#include <DOM/Effects/IGlow.h>
#include <DOM/IAutoShape.h>
#include <DOM/IColorFormat.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::RoundCornerRectangle, 20.0f, 20.0f, 200.0f, 100.0f);
auto effectFormat = shape->get_EffectFormat();
effectFormat->EnableGlowEffect();
auto glowEffect = effectFormat->get_GlowEffect();
glowEffect->get_Color()->set_Color(Color::get_Magenta());
glowEffect->set_Radius(15);

presentation->Save(u"glow_effect.pptx", SaveFormat::Pptx);
```

![Hiệu ứng phát sáng](glow_effect.png)

## **Áp dụng hiệu ứng cạnh mềm**

Để áp dụng hiệu ứng cạnh mềm trong Aspose.Slides for C++, bạn có thể tạo một chuyển đổi mờ, mượt quanh các cạnh của một hình dạng. Hiệu ứng này mang lại vẻ ngoài tinh tế, nhẹ nhàng, phù hợp cho các thiết kế cần sự mềm mại. Bạn có thể dễ dàng điều chỉnh các tham số như bán kính để đạt được hiệu quả mong muốn trên nhiều hình dạng trong bản trình bày.

Đoạn mã C++ này cho thấy cách áp dụng [soft edges](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/get_softedgeeffect/) cho một hình dạng:

```cpp
#include <DOM/Effects/ISoftEdge.h>
#include <DOM/IAutoShape.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::RoundCornerRectangle, 20.0f, 20.0f, 200.0f, 150.0f);
auto effectFormat = shape->get_EffectFormat();
effectFormat->EnableSoftEdgeEffect();
auto softEdgeEffect = effectFormat->get_SoftEdgeEffect();
softEdgeEffect->set_Radius(8);

presentation->Save(u"soft_edges_effect.pptx", SaveFormat::Pptx);
```

![Hiệu ứng cạnh mềm](soft_edges_effect.png)

## **Áp dụng hiệu ứng làm mờ**

Sử dụng blur cho hình dạng để làm mềm đổ màu và đường viền trong khi vẫn giữ hình dạng có thể chỉnh sửa. Gọi [SetBlurEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/setblureffect/) trên định dạng hiệu ứng của hình dạng. Bán kính được đo bằng điểm (1/72 inch): sử dụng giá trị không âm, giá trị lớn hơn tạo độ mờ mạnh hơn. Bán kính bằng 0 giữ nguyên giao diện.

Cài đặt [Grow](https://reference.aspose.com/slides/cpp/aspose.slides.effects/iblur/get_grow/) kiểm soát giới hạn hiển thị của hiệu ứng. Với `false`, blur bị cắt theo giới hạn vẽ gốc, bao gồm cả đường viền. Với `true`, blur có thể mở rộng ra ngoài giới hạn đó. Cả hai cài đặt đều không thay đổi vị trí hay kích thước của hình dạng.

So sánh dưới đây sử dụng cùng một đổ màu, đường viền và kích thước hình dạng trong suốt quá trình. Hàng trên dùng `grow = false`; hàng dưới dùng `grow = true`.

![Hình chữ nhật gốc so sánh với bán kính blur 5 và 15 điểm, với grow tắt và bật](shape_blur_comparison.png)

Đoạn mã C++ này tạo một hình chữ nhật màu cam với đường viền màu xanh đậm, áp dụng blur 5 điểm, sau đó cập nhật lên blur 15 điểm bằng cách gọi lại [SetBlurEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/setblureffect/). Nó lưu cả hai trạng thái blur, rồi gọi [DisableBlurEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/disableblureffect/) và lưu hình dạng không có blur.

```cpp
#include <DOM/IAutoShape.h>
#include <DOM/IColorFormat.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IFillFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/FillType.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 100.0f, 80.0f, 160.0f, 100.0f);
shape->get_FillFormat()->set_FillType(FillType::Solid);
shape->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_Orange());
shape->get_LineFormat()->get_FillFormat()->set_FillType(FillType::Solid);
shape->get_LineFormat()->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_DarkBlue());
shape->get_LineFormat()->set_Width(8);

shape->get_EffectFormat()->SetBlurEffect(5, false);
presentation->Save(u"shape_blur_5.pptx", SaveFormat::Pptx);

shape->get_EffectFormat()->SetBlurEffect(15, true);
presentation->Save(u"shape_blur_15.pptx", SaveFormat::Pptx);

shape->get_EffectFormat()->DisableBlurEffect();
presentation->Save(u"shape_blur_removed.pptx", SaveFormat::Pptx);
```

Blur hình dạng ảnh hưởng đến cả đổ màu và đường viền. Hiệu ứng cạnh mềm làm mờ các cạnh hình dạng, trong khi blur bóng chỉ làm mềm bóng. Các hiệu ứng chuyển đổi ảnh hoạt động trên nội dung ảnh; ví dụ này áp dụng blur trực tiếp lên định dạng hiệu ứng của hình dạng mà không cần chuyển hình dạng thành ảnh.

## **Áp dụng lớp phủ tô đầy**

Phương thức [get_FillFormat](https://reference.aspose.com/slides/cpp/aspose.slides/ishape/get_fillformat/) của một hình dạng trả về định dạng đổ màu cơ bản. Gọi [EnableFillOverlayEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/enablefilloverlayeffect/) để thêm một lớp đổ màu thứ hai. Sử dụng [get_FillFormat](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ifilloverlay/get_fillformat/) trên lớp phủ trả về bởi [get_FillOverlayEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/get_filloverlayeffect/) để đặt màu lớp phủ. Truyền một giá trị [FillBlendMode](https://reference.aspose.com/slides/cpp/aspose.slides/fillblendmode/) cho [set_Blend](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ifilloverlay/set_blend/) để điều khiển cách hai lớp đổ màu kết hợp.

Ví dụ giữ nguyên hình chữ nhật xanh gốc để so sánh. Nó áp dụng một lớp phủ màu san hô đặc vào một bản sao, sau đó chỉ thay đổi chế độ hòa trộn trên bản sao tiếp theo. Ở bản sao cuối cùng, [DisableFillOverlayEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/disablefilloverlayeffect/) loại bỏ lớp phủ để lộ lại lớp đổ màu cơ bản.

```cpp
#include <DOM/Effects/IFillOverlay.h>
#include <DOM/FillBlendMode.h>
#include <DOM/FillType.h>
#include <DOM/IAutoShape.h>
#include <DOM/IColorFormat.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IFillFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto original = shapes->AddAutoShape(ShapeType::Rectangle, 10, 15, 140, 90);
original->get_FillFormat()->set_FillType(FillType::Solid);
original->get_FillFormat()->get_SolidFillColor()->set_Color(Color::FromArgb(80, 140, 200));
original->get_LineFormat()->get_FillFormat()->set_FillType(FillType::NoFill);

auto multiply = shapes->AddClone(original);
multiply->set_X(170);
multiply->get_EffectFormat()->EnableFillOverlayEffect();
auto overlay = multiply->get_EffectFormat()->get_FillOverlayEffect();
overlay->get_FillFormat()->set_FillType(FillType::Solid);
overlay->get_FillFormat()->get_SolidFillColor()->set_Color(Color::FromArgb(200, 100, 80));
overlay->set_Blend(FillBlendMode::Multiply);

auto screen = shapes->AddClone(multiply);
screen->set_X(330);
screen->get_EffectFormat()->get_FillOverlayEffect()->set_Blend(FillBlendMode::Screen);

auto removed = shapes->AddClone(multiply);
removed->set_X(490);
removed->get_EffectFormat()->DisableFillOverlayEffect();

presentation->Save(u"fill_overlay.pptx", SaveFormat::Pptx);
```

Trong PowerPoint, `Multiply` làm tối hình chữ nhật xanh và `Screen` làm sáng nó. Sau khi lớp phủ bị xóa, hình chữ nhật cuối cùng giống hệt hình gốc.

![Bốn hình chữ nhật trong PowerPoint, từ trái sang phải: màu xanh gốc, tối hơn với Multiply, sáng hơn với Screen, và màu xanh lại sau khi xóa lớp phủ](fill_overlay_comparison.png)

## **Câu hỏi thường gặp**

**Tôi có thể áp dụng nhiều hiệu ứng cho cùng một hình dạng không?**

Có, bạn có thể kết hợp các hiệu ứng khác nhau, chẳng hạn như bóng, phản chiếu và phát sáng, trên một hình dạng duy nhất để tạo ra một giao diện năng động hơn.

**Tôi có thể áp dụng hiệu ứng cho những hình dạng nào?**

Bạn có thể áp dụng hiệu ứng cho nhiều loại hình dạng, bao gồm autoshapes, biểu đồ, bảng, hình ảnh, đối tượng SmartArt, đối tượng OLE và nhiều hơn nữa.

**Tôi có thể áp dụng hiệu ứng cho các hình dạng được nhóm không?**

Có, bạn có thể áp dụng hiệu ứng cho các hình dạng được nhóm. Hiệu ứng sẽ áp dụng cho toàn bộ nhóm.