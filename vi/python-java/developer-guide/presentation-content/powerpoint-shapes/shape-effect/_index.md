---
title: Áp dụng Hiệu ứng Hình dạng trong Bản trình chiếu bằng Python qua Java
linktitle: Hiệu ứng Hình dạng
type: docs
weight: 30
url: /vi/python-java/shape-effect/
keywords:
- hiệu ứng hình dạng
- hiệu ứng bóng đổ
- hiệu ứng phản chiếu
- hiệu ứng hào quang
- hiệu ứng cạnh mềm
- định dạng hiệu ứng
- PowerPoint
- bản trình chiếu
- Python
- Java
- Aspose.Slides
description: "Biến đổi các tệp PPT và PPTX của bạn với các hiệu ứng hình dạng nâng cao bằng Aspose.Slides cho Python qua Java—tạo các slide ấn tượng, chuyên nghiệp trong tích tắc."
---
## **Giới thiệu**

Trong PowerPoint, hiệu ứng có thể được sử dụng để làm cho một hình dạng nổi bật, nhưng chúng khác với [đổ màu](/slides/vi/python-java/shape-formatting/#gradient-fill) hoặc đường viền. Bằng cách sử dụng các hiệu ứng PowerPoint, bạn có thể tạo các phản chiếu thuyết phục trên một hình dạng, lan tỏa ánh hào quang của hình dạng, v.v.

![Hiệu ứng hình dạng](shape-effect.png)

PowerPoint cung cấp sáu hiệu ứng có thể áp dụng cho các hình dạng. Bạn có thể áp dụng một hoặc nhiều hiệu ứng cho một hình dạng.

Một số kết hợp hiệu ứng trông tốt hơn những kết hợp khác. Vì lý do này, PowerPoint cung cấp các tùy chọn dưới **Preset**. Các tùy chọn Preset là các kết hợp của hai hoặc nhiều hiệu ứng đã được biết là trông đẹp. Bằng cách này, khi chọn một preset, bạn sẽ không phải tốn thời gian thử nghiệm hoặc kết hợp các hiệu ứng khác nhau để tìm một kết hợp ưng ý.

Aspose.Slides cung cấp các thuộc tính và phương thức dưới lớp [EffectFormat](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/) cho phép bạn áp dụng cùng các hiệu ứng cho các hình dạng trong bản trình chiếu PowerPoint.

## **Áp dụng Hiệu ứng Bóng Đổ**

Aspose.Slides for Python via Java hỗ trợ bóng đổ ngoài và bên trong cho các hình dạng. Bạn có thể tùy chỉnh màu sắc, hướng, khoảng cách và bán kính làm mờ để phù hợp với thiết kế bản trình chiếu của mình.

### **Áp dụng Bóng Đổ Ngoài**

Sử dụng bóng đổ ngoài để làm cho một thẻ hoặc bảng nổi bật so với nền slide. Bóng đổ mở rộng ra ngoài các cạnh của hình dạng, tạo ấn tượng rằng hình dạng được nâng lên trên slide. Điều chỉnh màu, hướng, khoảng cách và bán kính làm mờ để phù hợp với ánh sáng và phong cách của mẫu.

Đoạn mã Python sau đây cho thấy cách áp dụng [hiệu ứng bóng đổ ngoài](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getOuterShadowEffect) cho một hình chữ nhật:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableOuterShadowEffect()
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(Color(169, 169, 169))
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10)
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45)

    presentation.save("shadow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![Hiệu ứng bóng đổ](shadow_effect.png)

#### **Kiểm soát Hướng Bóng Khi Hình Dạng Xoay**

Mặc định, bóng đổ ngoài sẽ xoay cùng hình dạng. Để làm cho các hình dạng có các góc quay khác nhau trông được chiếu sáng từ cùng một hướng, gọi [setRotateShadowWithShape](https://reference.aspose.com/slides/python-java/aspose.slides/outershadow/#setRotateShadowWithShape) với `False` và sử dụng [setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/outershadow/#setDirection) để đưa bóng của chúng về cùng một hướng.

Ví dụ tạo hai mũi tên màu xanh dương với bóng màu xám dịch 42 điểm sang phải (0°). Sau đó sao chép slide và xoay cả hai mũi tên 90° theo chiều kim đồng hồ.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    before = presentation.getSlides().get_Item(0)
    
    left = before.getShapes().addAutoShape(ShapeType.RightArrow, 55, 130, 110, 60)
    left.getFillFormat().setFillType(FillType.Solid)
    left.getFillFormat().getSolidFillColor().setColor(Color(70, 130, 180))
    left.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    left.getEffectFormat().enableOuterShadowEffect()
    shadow = left.getEffectFormat().getOuterShadowEffect()
    shadow.getShadowColor().setColor(Color.GRAY)
    shadow.setDirection(0)
    shadow.setDistance(42)
    shadow.setBlurRadius(0)
    shadow.setRotateShadowWithShape(True)

    right = before.getShapes().addClone(left)
    right.setX(395)
    right.getEffectFormat().getOuterShadowEffect().setRotateShadowWithShape(False)

    after = presentation.getSlides().addClone(before)
    for arrow in after.getShapes():
        arrow.setRotation(90)

    presentation.save("arrow_shadows.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Trên slide thứ hai, mũi tên trái đổ bóng xuống dưới, trong khi mũi tên phải vẫn đổ bóng sang phải. Hướng đã cấu hình vẫn là 0° cho cả hai bóng.

![Kết quả PowerPoint trước và sau khi xoay 90°. Cả hai bóng đều bắt đầu ở bên phải. Sau khi xoay, bóng di chuyển xuống dưới mũi tên trái và vẫn ở bên phải mũi tên phải.](arrow-shadow-rotation.png)

### **Áp dụng Bóng Đổ Bên Trong**

Khi tái tạo phong cách trực quan của một mẫu, sử dụng bóng đổ bên trong để tạo cảm giác lõm cho thẻ hoặc bảng. Bóng đổ ngoài mở rộng ra bên ngoài hình dạng và làm cho nó trông nổi lên, trong khi bóng đổ bên trong làm tối các cạnh bên trong của nó.

Gọi [enableInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableInnerShadowEffect), sau đó cấu hình bóng trả về bởi [getInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getInnerShadowEffect). Giá trị bán kính làm mờ lớn hơn tạo ra các cạnh mềm hơn.

Ví dụ Python này tạo một thẻ màu xanh nhạt với bóng đổ bên trong màu xám đậm và lưu nó dưới dạng tệp PPTX. Hướng bóng là 225 độ, khoảng cách là 7 điểm, và bán kính làm mờ là 6 điểm:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 200, 100)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(173, 216, 230))
    shape.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    shape.getEffectFormat().enableInnerShadowEffect()
    shadow = shape.getEffectFormat().getInnerShadowEffect()
    shadow.getShadowColor().setColor(Color(105, 105, 105))
    shadow.setDirection(225)
    shadow.setDistance(7)
    shadow.setBlurRadius(6)

    presentation.save("inner_shadow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![Hình chữ nhật màu xanh nhạt với bóng đổ bên trong](inner_shadow_effect.png)

Để loại bỏ bóng đổ bên trong, gọi [disableInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableInnerShadowEffect) trên định dạng hiệu ứng của hình dạng.

### **Áp dụng, Thay Đổi và Xóa Bóng Đổ Preset**

Gọi [enablePresetShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enablePresetShadowEffect), sau đó sử dụng [setPreset](https://reference.aspose.com/slides/python-java/aspose.slides/presetshadow/#setPreset) để chọn một [PresetShadowType](https://reference.aspose.com/slides/python-java/aspose.slides/presetshadowtype/). Để chuyển đổi kiểu, thay đổi preset trên cùng một hình dạng. Gọi [disablePresetShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disablePresetShadowEffect) để xóa bóng trong khi giữ nguyên đổ màu và đường viền.

Ví dụ sao chép hình chữ nhật ở mỗi giai đoạn để bạn có thể so sánh bốn trạng thái cạnh nhau trên một slide. Cả hai bóng đều dịch 10 điểm. Hướng 225° đặt bóng đầu tiên ở phía trên và bên trái của hình chữ nhật. Hướng 45° đặt bóng thứ hai ở phía dưới và bên phải.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, PresetShadowType, SaveFormat, ShapeType, SlideSizeScaleType
from java.awt import Color

presentation = Presentation()
try:
    presentation.getSlideSize().setSize(800, 120, SlideSizeScaleType.DoNotScale)
    shapes = presentation.getSlides().get_Item(0).getShapes()

    shape = shapes.addAutoShape(ShapeType.Rectangle, 15, 30, 170, 60)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(70, 130, 180))
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid)
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color(0, 0, 139))
    text_frame = shape.getTextFrame()
    text_frame.setText("No shadow")
    paragraph_format = text_frame.getParagraphs().get_Item(0).getParagraphFormat()
    paragraph_format.getDefaultPortionFormat().setFontHeight(14)
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shape.getEffectFormat().enablePresetShadowEffect()
    shadow = shape.getEffectFormat().getPresetShadowEffect()
    shadow.setPreset(PresetShadowType.TopLeftDropShadow)
    shadow.setDistance(10)
    shadow.setDirection(225)
    text_frame.setText("TopLeftDropShadow")
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shadow.setPreset(PresetShadowType.BottomRightDropShadow)
    shadow.setDirection(45)
    text_frame.setText("BottomRightDropShadow")
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shape.getEffectFormat().disablePresetShadowEffect()
    text_frame.setText("No shadow")

    presentation.save("preset_shadows.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

| Gốc | Preset đầu tiên | Preset thứ hai | Sau khi xóa |
| :---: | :---: | :---: | :---: |
| ![Không có bóng](preset_shadow_original.png) | ![TopLeftDropShadow](preset_shadow_top_left.png) | ![BottomRightDropShadow](preset_shadow_bottom_right.png) | ![Không có bóng sau khi xóa](preset_shadow_removed.png) |

## **Áp dụng Hiệu ứng Phản Chiếu**

Để áp dụng hiệu ứng phản chiếu trong Aspose.Slides for Python via Java, bạn có thể thêm một phản chiếu gương cho các hình dạng, điều chỉnh các tham số như khoảng cách, độ trong suốt và kích thước. Hiệu ứng này nâng cao tính thẩm mỹ của bản trình chiếu bằng cách mang lại cho các hình dạng một diện mạo tinh tế và chuyên nghiệp hơn. Nó dễ thực hiện với một đoạn mã đơn giản, cho phép áp dụng nhanh trên nhiều phần tử để có thiết kế đồng nhất.

Đoạn mã Python sau đây cho thấy cách áp dụng [hiệu ứng phản chiếu](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getReflectionEffect) cho một hình dạng:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RectangleAlignment, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableReflectionEffect()
    shape.getEffectFormat().getReflectionEffect().setRectangleAlign(RectangleAlignment.Bottom)
    shape.getEffectFormat().getReflectionEffect().setDirection(90)
    shape.getEffectFormat().getReflectionEffect().setDistance(40)
    shape.getEffectFormat().getReflectionEffect().setBlurRadius(2)

    presentation.save("reflection_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![Hiệu ứng phản chiếu](reflection_effect.png)

### **Kiểm soát Độ Mờ Phản Chiếu**

[setStartPosAlpha](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setStartPosAlpha) và [setEndPosAlpha](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setEndPosAlpha) chỉ định **vị trí** bắt đầu và kết thúc độ mờ, dưới dạng phần trăm khoảng cách dọc theo gradient. [setStartReflectionOpacity](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setStartReflectionOpacity) và [setEndReflectionOpacity](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setEndReflectionOpacity) chỉ định **độ đậm** của phản chiếu tại các vị trí đó. Ví dụ, với vị trí 0% và 50% và độ đậm 80% và 0%, phản chiếu bắt đầu ở độ đậm 80% và trở nên hoàn toàn trong suốt ở nửa đường gradient.

[setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setDirection) đặt góc mà phản chiếu lệch so với hình dạng. [setFadeDirection](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setFadeDirection) đặt góc mà độ trong suốt thay đổi. Ví dụ đặt tất cả năm phản chiếu dưới các hình chữ nhật và giữ tỷ lệ, khoảng cách và độ mờ giống nhau.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RectangleAlignment, SaveFormat, ShapeType, SlideSizeScaleType

presentation = Presentation()
try:
    presentation.getSlideSize().setSize(720, 200, SlideSizeScaleType.DoNotScale)
    slide = presentation.getSlides().get_Item(0)

    # Vị trí bắt đầu (%), vị trí kết thúc (%), độ trong suốt bắt đầu (%), độ trong suốt kết thúc (%), góc mờ (độ).
    settings = [
        (0, 100, 80, 0, 90),
        (50, 100, 80, 0, 90),
        (0, 50, 80, 0, 90),
        (0, 100, 50, 25, 90),
        (0, 100, 80, 0, 0),
    ]

    for i, (start_pos, end_pos, start_opacity, end_opacity, fade_angle) in enumerate(settings):
        x = 16 + 144 * i
        shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 48, 112, 62)
        shape.getEffectFormat().enableReflectionEffect()
        reflection = shape.getEffectFormat().getReflectionEffect()
        reflection.setRectangleAlign(RectangleAlignment.Bottom)
        reflection.setDirection(90)
        reflection.setDistance(6)
        reflection.setScaleHorizontal(100)
        reflection.setScaleVertical(-100)
        reflection.setBlurRadius(0)
        reflection.setStartPosAlpha(start_pos)
        reflection.setEndPosAlpha(end_pos)
        reflection.setStartReflectionOpacity(start_opacity)
        reflection.setEndReflectionOpacity(end_opacity)
        reflection.setFadeDirection(fade_angle)

    presentation.save("reflection_fade.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![Năm hình chữ nhật được dán nhãn trong một hàng. Bốn phản chiếu đầu tiên mờ dần xuống dưới và cái cuối cùng mờ sang phải.](reflection_fade.png)

Bức minh họa hiển thị năm cài đặt từ trái sang phải.

- **Đường cơ bản.** Độ trong suốt giảm từ 80% xuống 0% trên toàn chiều cao của phản chiếu.
- **Bắt đầu muộn hơn.** Nửa trên giữ độ trong suốt 80%. Độ mờ bắt đầu ở nửa dưới.
- **Kết thúc sớm hơn.** Phản chiếu đạt 0% độ trong suốt ở nửa dưới, để lại nửa dưới trong suốt.
- **Độ trong suốt khác nhau.** Độ mờ trải toàn bộ chiều cao, bắt đầu ở 50% và kết thúc ở 25%, vì vậy mép dưới vẫn nhìn thấy.
- **Mờ ngang.** So sánh hình chữ nhật cuối cùng với đường cơ bản ở phía bên trái. Cả hai phản chiếu đều lệch xuống dưới 90°. Thay đổi góc mờ từ 90° sang 0° sẽ làm gradient sang phải.

## **Áp dụng Hiệu ứng Hào Quang**

Để áp dụng hiệu ứng hào quang cho một hình dạng trong Aspose.Slides for Python via Java, bạn có thể thêm một hào quang mềm mại, phát sáng quanh các hình dạng, điều chỉnh các thuộc tính như màu sắc và kích thước. Hiệu ứng này giúp các hình dạng nổi bật và thêm một yếu tố hình ảnh hấp dẫn cho bản trình chiếu của bạn. Nó dễ triển khai với mã tối thiểu, nâng cao tổng thể giao diện các slide.

Đoạn mã Python sau đây cho thấy cách áp dụng [hiệu ứng hào quang](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getGlowEffect) cho một hình dạng:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableGlowEffect()
    shape.getEffectFormat().getGlowEffect().getColor().setColor(Color.MAGENTA)
    shape.getEffectFormat().getGlowEffect().setRadius(15)

    presentation.save("glow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![Hiệu ứng hào quang](glow_effect.png)

## **Áp dụng Hiệu ứng Độ Mềm Viền**

Để áp dụng hiệu ứng độ mềm viền trong Aspose.Slides for Python via Java, bạn có thể tạo một chuyển đổi mờ nhẹ, mượt mà quanh các cạnh của một hình dạng. Hiệu ứng này thêm một vẻ ngoài tinh tế và tinh vi hơn, hoàn hảo cho các thiết kế cần một diện mạo nhẹ nhàng hơn. Bạn có thể dễ dàng điều chỉnh các tham số như bán kính để đạt được hiệu ứng mong muốn trên nhiều hình dạng trong bản trình chiếu.

Đoạn mã Python sau đây cho thấy cách áp dụng [hiệu ứng độ mềm viền](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getSoftEdgeEffect) cho một hình dạng:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 150)
    shape.getEffectFormat().enableSoftEdgeEffect()
    shape.getEffectFormat().getSoftEdgeEffect().setRadius(8)

    presentation.save("soft_edges_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![Hiệu ứng độ mềm viền](soft_edges_effect.png)

## **Áp dụng Hiệu ứng Làm Mờ**

Sử dụng làm mờ hình dạng để làm mềm màu đổ và đường viền của hình dạng trong khi vẫn giữ hình dạng có thể chỉnh sửa. Gọi [setBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#setBlurEffect) trên định dạng hiệu ứng của hình dạng. Bán kính được tính bằng điểm (1/72 inch): sử dụng giá trị không âm, với giá trị lớn hơn tạo độ mờ mạnh hơn. Bán kính bằng không sẽ không làm thay đổi giao diện.

Cài đặt [getGrow](https://reference.aspose.com/slides/python-java/aspose.slides/blur/#getGrow) kiểm soát giới hạn hiển thị của hiệu ứng. Khi `False`, hiệu ứng mờ bị cắt theo giới hạn đã vẽ ban đầu, bao gồm cả đường viền. Khi `True`, hiệu ứng mờ có thể mở rộng ra ngoài các giới hạn đó. Cả hai cài đặt không thay đổi vị trí hay kích thước của hình dạng.

So sánh dưới đây sử dụng cùng màu đổ, đường viền và kích thước hình dạng trong toàn bộ ví dụ. Hàng trên dùng `grow = False`; hàng dưới dùng `grow = True`.

![Hình chữ nhật gốc so sánh với bán kính mờ 5 và 15 điểm, với grow tắt và bật](shape_blur_comparison.png)

Ví dụ Python này tạo một hình chữ nhật màu cam với đường viền màu xanh đậm, áp dụng mờ 5 điểm, sau đó cập nhật lên mờ 15 điểm bằng cách gọi lại [setBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#setBlurEffect). Nó lưu cả hai trạng thái đã mờ, sau đó gọi [disableBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableBlurEffect) và lưu hình dạng không có mờ.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 80, 160, 100)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(255, 165, 0))
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid)
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color(0, 0, 139))
    shape.getLineFormat().setWidth(8)

    shape.getEffectFormat().setBlurEffect(5, False)
    presentation.save("shape_blur_5.pptx", SaveFormat.Pptx)

    shape.getEffectFormat().setBlurEffect(15, True)
    presentation.save("shape_blur_15.pptx", SaveFormat.Pptx)

    shape.getEffectFormat().disableBlurEffect()
    presentation.save("shape_blur_removed.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Làm mờ hình dạng ảnh hưởng đến cả màu đổ và đường viền. Hiệu ứng độ mềm viền làm mờ các cạnh của hình dạng, trong khi làm mờ bóng chỉ làm mềm bóng. Các hiệu ứng biến đổi hình ảnh hoạt động trên nội dung ảnh; ví dụ này áp dụng làm mờ trực tiếp lên định dạng hiệu ứng của hình dạng mà không chuyển đổi hình dạng thành ảnh.

## **Áp dụng Lớp Đè Đổ Màu**

Phương thức [getFillFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getFillFormat) của một hình dạng trả về cài đặt đổ màu cơ bản. Gọi [enableFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableFillOverlayEffect) để thêm một lớp đổ màu thứ hai. Sử dụng [getFillFormat](https://reference.aspose.com/slides/python-java/aspose.slides/filloverlay/#getFillFormat) trên lớp đổ màu trả về bởi [getFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getFillOverlayEffect) để đặt màu lớp đè. Phương thức [setBlend](https://reference.aspose.com/slides/python-java/aspose.slides/filloverlay/#setBlend) của nó nhận một giá trị [FillBlendMode](https://reference.aspose.com/slides/python-java/aspose.slides/fillblendmode/) điều khiển cách hai lớp đổ màu kết hợp.

Ví dụ giữ lại hình chữ nhật xanh gốc để so sánh. Nó áp dụng lớp đổ màu rắn màu san hô lên một bản sao, sau đó chỉ thay đổi chế độ hòa trộn trên bản sao tiếp theo. Ở bản sao cuối cùng, [disableFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableFillOverlayEffect) loại bỏ lớp đè để hiển thị lại màu đổ gốc.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillBlendMode, FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    shapes = presentation.getSlides().get_Item(0).getShapes()

    original = shapes.addAutoShape(ShapeType.Rectangle, 10, 15, 140, 90)
    original.getFillFormat().setFillType(FillType.Solid)
    original.getFillFormat().getSolidFillColor().setColor(Color(80, 140, 200))
    original.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    multiply = shapes.addClone(original)
    multiply.setX(170)
    multiply.getEffectFormat().enableFillOverlayEffect()
    overlay = multiply.getEffectFormat().getFillOverlayEffect()
    overlay.getFillFormat().setFillType(FillType.Solid)
    overlay.getFillFormat().getSolidFillColor().setColor(Color(200, 100, 80))
    overlay.setBlend(FillBlendMode.Multiply)

    screen = shapes.addClone(multiply)
    screen.setX(330)
    screen.getEffectFormat().getFillOverlayEffect().setBlend(FillBlendMode.Screen)

    removed = shapes.addClone(multiply)
    removed.setX(490)
    removed.getEffectFormat().disableFillOverlayEffect()

    presentation.save("fill_overlay.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Trong PowerPoint, `Multiply` làm tối hình chữ nhật xanh và `Screen` làm sáng nó. Sau khi lớp đè bị loại bỏ, hình chữ nhật cuối cùng khớp với hình gốc.

![Bốn hình chữ nhật trong PowerPoint, từ trái qua phải: xanh gốc, tối bằng Multiply, sáng bằng Screen, và xanh lại sau khi xóa lớp đè](fill_overlay_comparison.png)

## **Câu hỏi thường gặp**

**Tôi có thể áp dụng nhiều hiệu ứng cho cùng một hình dạng không?**

Có, bạn có thể kết hợp các hiệu ứng khác nhau, chẳng hạn như bóng, phản chiếu và hào quang, trên một hình dạng duy nhất để tạo ra một diện mạo động hơn.

**Tôi có thể áp dụng hiệu ứng cho những hình dạng nào?**

Bạn có thể áp dụng hiệu ứng cho nhiều loại hình dạng, bao gồm autoshapes, biểu đồ, bảng, hình ảnh, đối tượng SmartArt, đối tượng OLE và hơn nữa.

**Tôi có thể áp dụng hiệu ứng cho các nhóm hình dạng không?**

Có, bạn có thể áp dụng hiệu ứng cho các nhóm hình dạng. Hiệu ứng sẽ được áp dụng cho toàn bộ nhóm.