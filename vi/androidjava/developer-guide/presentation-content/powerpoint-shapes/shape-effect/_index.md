---
title: Áp dụng hiệu ứng hình dạng trong bài thuyết trình trên Android
linktitle: Hiệu ứng hình dạng
type: docs
weight: 30
url: /vi/androidjava/shape-effect/
keywords:
- hiệu ứng hình dạng
- hiệu ứng bóng
- hiệu ứng phản chiếu
- hiệu ứng ánh sáng phát sáng
- hiệu ứng cạnh mềm
- định dạng hiệu ứng
- PowerPoint
- bài thuyết trình
- Android
- Java
- Aspose.Slides
description: "Biến đổi các tệp PPT và PPTX của bạn với các hiệu ứng hình dạng nâng cao bằng Aspose.Slides cho Android qua Java—tạo các slide ấn tượng, chuyên nghiệp trong vài giây."
---
## **Giới thiệu**

Trong khi các hiệu ứng trong PowerPoint có thể được sử dụng để làm cho một hình dạng nổi bật, chúng khác với [đổ màu](/slides/vi/androidjava/shape-formatting/#gradient-fill) hoặc viền. Sử dụng các hiệu ứng PowerPoint, bạn có thể tạo ra các phản chiếu thuyết phục trên một hình dạng, lan tỏa ánh sáng phát sáng của hình, v.v.

![Hiệu ứng hình dạng](shape-effect.png)

PowerPoint cung cấp sáu hiệu ứng có thể áp dụng cho các hình dạng. Bạn có thể áp dụng một hoặc nhiều hiệu ứng cho một hình dạng.

Một số kết hợp hiệu ứng trông đẹp hơn những kết hợp khác. Vì lý do này, PowerPoint cung cấp các tùy chọn dưới **Preset**. Các tùy chọn Preset là các kết hợp của hai hoặc nhiều hiệu ứng đã được biết là trông tốt. Bằng cách này, khi chọn một preset, bạn sẽ không phải mất thời gian thử nghiệm hoặc kết hợp các hiệu ứng khác nhau để tìm ra một kết hợp ưng ý.

Aspose.Slides cung cấp các thuộc tính và phương thức dưới lớp [EffectFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/) cho phép bạn áp dụng cùng các hiệu ứng cho các hình dạng trong bài thuyết trình PowerPoint.

## **Áp dụng hiệu ứng bóng**

Aspose.Slides for Android via Java hỗ trợ bóng bên ngoài và bên trong cho các hình dạng. Bạn có thể tùy chỉnh màu, hướng, khoảng cách và bán kính mờ để phù hợp với thiết kế bài thuyết trình của mình.

### **Áp dụng bóng bên ngoài**

Sử dụng bóng bên ngoài để làm cho một thẻ hoặc bảng nổi bật so với nền slide. Bóng mở rộng ra ngoài các cạnh của hình, tạo ấn tượng rằng hình đang nổi lên trên slide. Điều chỉnh màu, hướng, khoảng cách và bán kính mờ để phù hợp với ánh sáng và phong cách của mẫu.

Đoạn mã Java này cho thấy cách áp dụng [outer shadow effect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getOuterShadowEffect--) cho một hình chữ nhật:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableOuterShadowEffect();
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(Color.rgb(169, 169, 169));
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10);
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45);

    presentation.save("shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Hiệu ứng bóng](shadow_effect.png)

#### **Kiểm soát hướng bóng khi hình dạng quay**

Mặc định, bóng bên ngoài quay cùng với hình dạng. Để các hình dạng có các góc quay khác nhau đều được chiếu sáng từ cùng một hướng, gọi [setRotateShadowWithShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioutershadow/#setRotateShadowWithShape-boolean-) với `false` và sử dụng [setDirection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioutershadow/#setDirection-float-) để đặt cùng một hướng cho bóng.

Ví dụ tạo hai mũi tên màu xanh dương với bóng xám dịch 42 điểm về phía bên phải (0°). Sau đó sao chép slide và quay cả hai mũi tên 90° theo chiều kim đồng hồ.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide before = presentation.getSlides().get_Item(0);

    IAutoShape left = before.getShapes().addAutoShape(ShapeType.RightArrow, 55, 130, 110, 60);
    left.getFillFormat().setFillType(FillType.Solid);
    left.getFillFormat().getSolidFillColor().setColor(Color.rgb(70, 130, 180));
    left.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    left.getEffectFormat().enableOuterShadowEffect();
    IOuterShadow shadow = left.getEffectFormat().getOuterShadowEffect();
    shadow.getShadowColor().setColor(Color.rgb(128, 128, 128));
    shadow.setDirection(0);
    shadow.setDistance(42);
    shadow.setBlurRadius(0);
    shadow.setRotateShadowWithShape(true);

    IShape right = before.getShapes().addClone(left);
    right.setX(395);
    right.getEffectFormat().getOuterShadowEffect().setRotateShadowWithShape(false);

    ISlide after = presentation.getSlides().addClone(before);
    for (IShape arrow : after.getShapes()) {
        arrow.setRotation(90);
    }

    presentation.save("arrow_shadows.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Trên slide thứ hai, mũi tên bên trái chiếu bóng xuống dưới, trong khi mũi tên bên phải vẫn chiếu bóng sang phải. Hướng đã cấu hình vẫn là 0° cho cả hai bóng.

![Kết quả PowerPoint trước và sau một vòng quay 90°. Cả hai bóng đều bắt đầu ở bên phải. Sau khi quay, bóng di chuyển xuống dưới mũi tên bên trái và vẫn ở bên phải mũi tên bên phải.](arrow-shadow-rotation.png)

### **Áp dụng bóng bên trong**

Khi tái tạo kiểu dáng hình ảnh của mẫu, sử dụng bóng bên trong để tạo cảm giác khối hoặc bảng được lệch vào trong. Bóng bên ngoài mở rộng ra ngoài hình và làm cho nó trông nổi lên, trong khi bóng bên trong tạo bóng cho các cạnh bên trong.

Gọi [enableInnerShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#enableInnerShadowEffect--), sau đó cấu hình bóng trả về bởi [getInnerShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getInnerShadowEffect--). Giá trị bán kính mờ lớn hơn tạo ra các cạnh mềm hơn.

Ví dụ Java này tạo một thẻ màu xanh nhạt có bóng bên trong màu xám đậm và lưu nó dưới dạng tệp PPTX. Hướng bóng là 225 độ, khoảng cách là 7 điểm, và bán kính mờ là 6 điểm:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 200, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(Color.rgb(173, 216, 230));
    shape.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    shape.getEffectFormat().enableInnerShadowEffect();
    IInnerShadow shadow = shape.getEffectFormat().getInnerShadowEffect();
    shadow.getShadowColor().setColor(Color.rgb(105, 105, 105));
    shadow.setDirection(225);
    shadow.setDistance(7);
    shadow.setBlurRadius(6);

    presentation.save("inner_shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Hình chữ nhật màu xanh nhạt với bóng bên trong](inner_shadow_effect.png)

Để loại bỏ bóng bên trong, gọi [disableInnerShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#disableInnerShadowEffect--) trên định dạng hiệu ứng của hình.

### **Áp dụng, thay đổi và xóa một Preset Shadow**

Gọi [enablePresetShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#enablePresetShadowEffect--) và sử dụng [setPreset](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ipresetshadow/#setPreset-int-) để chọn một [PresetShadowType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presetshadowtype/). Để chuyển đổi kiểu, thay đổi preset trên cùng một hình. Gọi [disablePresetShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#disablePresetShadowEffect--) để xóa bóng trong khi vẫn giữ nguyên fill và outline.

Ví dụ này hiển thị bốn giai đoạn cạnh nhau trên một slide. Cả hai bóng đều dịch 10 điểm. Hướng 225° đặt bóng đầu tiên phía trên và bên trái của hình chữ nhật, và 45° đặt bóng thứ hai phía dưới và bên phải.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(800, 120, SlideSizeScaleType.DoNotScale);
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape shape = shapes.addAutoShape(ShapeType.Rectangle, 15, 30, 170, 60);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(Color.rgb(70, 130, 180));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color.rgb(0, 0, 139));
    shape.getTextFrame().setText("No shadow");
    shape.getTextFrame().getParagraphs().get_Item(0).getParagraphFormat().getDefaultPortionFormat().setFontHeight(14);
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().enablePresetShadowEffect();
    IPresetShadow shadow = shape.getEffectFormat().getPresetShadowEffect();
    shadow.setPreset(PresetShadowType.TopLeftDropShadow);
    shadow.setDistance(10);
    shadow.setDirection(225);
    shape.getTextFrame().setText("TopLeftDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shadow.setPreset(PresetShadowType.BottomRightDropShadow);
    shadow.setDirection(45);
    shape.getTextFrame().setText("BottomRightDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().disablePresetShadowEffect();
    shape.getTextFrame().setText("No shadow");

    presentation.save("preset_shadows.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

| Gốc | Preset đầu tiên | Preset thứ hai | Sau khi xóa |
| :---: | :---: | :---: | :---: |
| ![Không có bóng](preset_shadow_original.png) | ![TopLeftDropShadow](preset_shadow_top_left.png) | ![BottomRightDropShadow](preset_shadow_bottom_right.png) | ![Không có bóng sau khi xóa](preset_shadow_removed.png) |

## **Áp dụng hiệu ứng phản chiếu**

Để áp dụng một hiệu ứng phản chiếu trong Aspose.Slides for Android via Java, bạn có thể thêm một phản chiếu gương cho các hình dạng, điều chỉnh các tham số như khoảng cách, độ trong suốt và kích thước. Hiệu ứng này nâng cao thẩm mỹ của bài thuyết trình bằng cách tạo cho các hình dạng một vẻ ngoài bóng bẩy và tinh tế hơn. Nó dễ thực hiện với mã đơn giản, cho phép áp dụng nhanh chóng trên nhiều yếu tố để có thiết kế nhất quán.

Đoạn mã Java này cho thấy cách áp dụng [reflection effect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getReflectionEffect--) cho một hình dạng:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableReflectionEffect();
    shape.getEffectFormat().getReflectionEffect().setRectangleAlign(RectangleAlignment.Bottom);
    shape.getEffectFormat().getReflectionEffect().setDirection(90);
    shape.getEffectFormat().getReflectionEffect().setDistance(40);
    shape.getEffectFormat().getReflectionEffect().setBlurRadius(2);

    presentation.save("reflection_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Hiệu ứng phản chiếu](reflection_effect.png)

### **Kiểm soát độ mờ của phản chiếu**

[setStartPosAlpha](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setStartPosAlpha-float-) và [setEndPosAlpha](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setEndPosAlpha-float-) xác định **vị trí** bắt đầu và kết thúc độ mờ, tính theo phần trăm của khoảng cách dọc theo gradient. [setStartReflectionOpacity](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setStartReflectionOpacity-float-) và [setEndReflectionOpacity](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setEndReflectionOpacity-float-) xác định **độ trong suốt** của phản chiếu tại các vị trí đó. Ví dụ, với vị trí 0% và 50% và độ trong suốt 80% và 0%, phản chiếu bắt đầu ở độ trong suốt 80% và trở nên hoàn toàn trong suốt ở giữa gradient.

[setDirection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setDirection-float-) đặt góc mà phản chiếu lệch khỏi hình dạng. [setFadeDirection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setFadeDirection-float-) đặt góc mà độ trong suốt thay đổi. Ví dụ đặt tất cả năm phản chiếu dưới các hình chữ nhật và giữ nguyên tỷ lệ, khoảng cách và độ mờ.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(720, 200, SlideSizeScaleType.DoNotScale);
    ISlide slide = presentation.getSlides().get_Item(0);

    // Vị trí bắt đầu (%), vị trí kết thúc (%), độ mờ bắt đầu (%), độ mờ kết thúc (%), góc mờ (độ).
    int[][] settings = {
        {0, 100, 80, 0, 90},
        {50, 100, 80, 0, 90},
        {0, 50, 80, 0, 90},
        {0, 100, 50, 25, 90},
        {0, 100, 80, 0, 0}
    };

    for (int i = 0; i < settings.length; i++) {
        int[] fade = settings[i];
        int x = 16 + 144 * i;

        IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 48, 112, 62);
        shape.getEffectFormat().enableReflectionEffect();
        IReflection reflection = shape.getEffectFormat().getReflectionEffect();
        reflection.setRectangleAlign(RectangleAlignment.Bottom);
        reflection.setDirection(90);
        reflection.setDistance(6);
        reflection.setScaleHorizontal(100);
        reflection.setScaleVertical(-100);
        reflection.setBlurRadius(0);
        reflection.setStartPosAlpha(fade[0]);
        reflection.setEndPosAlpha(fade[1]);
        reflection.setStartReflectionOpacity(fade[2]);
        reflection.setEndReflectionOpacity(fade[3]);
        reflection.setFadeDirection(fade[4]);
    }

    presentation.save("reflection_fade.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Năm hình chữ nhật được dán nhãn trong một hàng. Bốn phản chiếu đầu tiên mờ xuống dưới và phản chiếu cuối cùng mờ sang bên phải.](reflection_fade.png)

Bảng minh họa cho thấy năm cài đặt từ trái sang phải.

- **Baseline.** Độ trong suốt giảm từ 80% xuống 0% trên toàn chiều cao của phản chiếu.
- **Later start.** Nửa trên giữ độ trong suốt 80%. Độ mờ bắt đầu ở giữa.
- **Earlier end.** Phản chiếu đạt độ trong suốt 0% ở giữa, phần dưới trở nên trong suốt.
- **Different opacities.** Độ mờ trải toàn chiều cao, bắt đầu ở 50% và kết thúc ở 25%, vì vậy cạnh dưới vẫn nhìn thấy được.
- **Horizontal fade.** So sánh hình chữ nhật cuối cùng với baseline ở phía bên trái. Cả hai phản chiếu đều lệch xuống dưới ở 90°. Thay đổi góc mờ từ 90° thành 0° làm gradient chuyển sang bên phải.

## **Áp dụng hiệu ứng ánh sáng phát sáng**

Để áp dụng hiệu ứng ánh sáng phát sáng cho một hình dạng trong Aspose.Slides for Android via Java, bạn có thể thêm một hào quang mềm mại quanh các hình dạng, điều chỉnh các thuộc tính như màu và kích thước. Hiệu ứng này giúp các hình dạng nổi bật và thêm một yếu tố hình ảnh thu hút vào bài thuyết trình của bạn. Nó dễ thực hiện với một đoạn mã ngắn, nâng cao vẻ ngoài tổng thể của các slide.

Đoạn mã Java này cho thấy cách áp dụng [glow effect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getGlowEffect--) cho một hình dạng:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableGlowEffect();
    shape.getEffectFormat().getGlowEffect().getColor().setColor(Color.MAGENTA);
    shape.getEffectFormat().getGlowEffect().setRadius(15);

    presentation.save("glow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Hiệu ứng ánh sáng phát sáng](glow_effect.png)

## **Áp dụng hiệu ứng cạnh mềm**

Để áp dụng hiệu ứng cạnh mềm trong Aspose.Slides for Android via Java, bạn có thể tạo một chuyển đổi mờ nhẹ quanh các cạnh của một hình dạng. Hiệu ứng này mang lại vẻ ngoài tinh tế và nhẹ nhàng, phù hợp cho các thiết kế cần sự mềm mại. Bạn có thể dễ dàng điều chỉnh các tham số như bán kính để đạt được hiệu quả mong muốn trên nhiều hình dạng khác nhau trong bài thuyết trình.

Đoạn mã Java này cho thấy cách áp dụng [soft edges effect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getSoftEdgeEffect--) cho một hình dạng:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 150);
    shape.getEffectFormat().enableSoftEdgeEffect();
    shape.getEffectFormat().getSoftEdgeEffect().setRadius(8);

    presentation.save("soft_edges_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![Hiệu ứng cạnh mềm](soft_edges_effect.png)

## **Áp dụng hiệu ứng làm mờ**

Sử dụng blur cho hình dạng để làm mềm fill và outline trong khi vẫn giữ cho hình dạng có thể chỉnh sửa được. Gọi [setBlurEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) trên định dạng hiệu ứng của hình. Bán kính được đo bằng điểm (1/72 inch): sử dụng giá trị không âm, giá trị lớn hơn tạo ra độ blur mạnh hơn. Bán kính bằng 0 giữ nguyên giao diện.

Cài đặt [getGrow](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iblur/#getGrow--) kiểm soát giới hạn hiển thị của hiệu ứng. Khi `false`, blur bị cắt trong giới hạn đã vẽ ban đầu, bao gồm cả outline. Khi `true`, blur có thể mở rộng ra ngoài những giới hạn đó. Cả hai cài đặt đều không thay đổi vị trí hoặc kích thước của hình.

So sánh dưới đây sử dụng cùng một fill, outline và kích thước hình suốt quá trình. Hàng trên sử dụng `grow = false`; hàng dưới sử dụng `grow = true`.

![Hình chữ nhật gốc so sánh với bán kính blur 5 và 15 điểm, với grow bị tắt và bật](shape_blur_comparison.png)

Ví dụ Java này tạo một hình chữ nhật màu cam với outline màu xanh đậm, áp dụng blur 5 điểm, sau đó cập nhật lên blur 15 điểm bằng cách gọi lại [setBlurEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-). Nó lưu cả hai trạng thái đã blur, sau đó gọi [disableBlurEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#disableBlurEffect--) và lưu hình mà không có blur.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 80, 160, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(Color.rgb(255, 165, 0));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color.rgb(0, 0, 139));
    shape.getLineFormat().setWidth(8);

    shape.getEffectFormat().setBlurEffect(5, false);
    presentation.save("shape_blur_5.pptx", SaveFormat.Pptx);

    shape.getEffectFormat().setBlurEffect(15, true);
    presentation.save("shape_blur_15.pptx", SaveFormat.Pptx);

    shape.getEffectFormat().disableBlurEffect();
    presentation.save("shape_blur_removed.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Blur hình dạng ảnh hưởng đến fill và outline cùng nhau. Hiệu ứng cạnh mềm làm mờ các cạnh của hình, trong khi blur bóng chỉ làm mềm bóng. Các hiệu ứng biến đổi hình ảnh hoạt động trên nội dung hình ảnh; ví dụ này áp dụng blur trực tiếp lên định dạng hiệu ứng của hình mà không chuyển hình sang ảnh.

## **Áp dụng hiệu ứng phủ lên fill**

Phương thức [getFillFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishape/#getFillFormat--) của một hình trả về các cài đặt fill cơ bản. Gọi [enableFillOverlayEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#enableFillOverlayEffect--) để thêm một fill thứ hai. Sử dụng [getFillFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifilloverlay/#getFillFormat--) trên overlay trả về bởi [getFillOverlayEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#getFillOverlayEffect--) để đặt màu overlay. Phương thức [setBlend](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifilloverlay/#setBlend-int-) của nó nhận một giá trị [FillBlendMode](https://reference.aspose.com/slides/androidjava/com.aspose.slides/fillblendmode/) điều khiển cách hai fill kết hợp với nhau.

Ví dụ giữ nguyên hình chữ nhật xanh gốc để so sánh. Nó áp dụng một overlay màu san hô đặc lên một bản sao, sau đó chỉ thay đổi chế độ blend trên bản sao tiếp theo. Trong bản sao cuối cùng, [disableFillOverlayEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#disableFillOverlayEffect--) loại bỏ overlay để hiển thị lại fill gốc.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape original = shapes.addAutoShape(ShapeType.Rectangle, 10, 15, 140, 90);
    original.getFillFormat().setFillType(FillType.Solid);
    original.getFillFormat().getSolidFillColor().setColor(Color.rgb(80, 140, 200));
    original.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    IShape multiply = shapes.addClone(original);
    multiply.setX(170);
    multiply.getEffectFormat().enableFillOverlayEffect();
    IFillOverlay overlay = multiply.getEffectFormat().getFillOverlayEffect();
    overlay.getFillFormat().setFillType(FillType.Solid);
    overlay.getFillFormat().getSolidFillColor().setColor(Color.rgb(200, 100, 80));
    overlay.setBlend(FillBlendMode.Multiply);

    IShape screen = shapes.addClone(multiply);
    screen.setX(330);
    screen.getEffectFormat().getFillOverlayEffect().setBlend(FillBlendMode.Screen);

    IShape removed = shapes.addClone(multiply);
    removed.setX(490);
    removed.getEffectFormat().disableFillOverlayEffect();

    presentation.save("fill_overlay.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Trong PowerPoint, `Multiply` làm tối màu xanh gốc và `Screen` làm sáng màu. Sau khi overlay bị loại bỏ, hình chữ nhật cuối cùng trùng với hình gốc.

![Bốn hình chữ nhật trong PowerPoint, từ trái sang phải: màu xanh gốc, tối với Multiply, sáng với Screen, và xanh lại sau khi loại bỏ overlay](fill_overlay_comparison.png)

## **Câu hỏi thường gặp**

**Tôi có thể áp dụng nhiều hiệu ứng cho cùng một hình dạng không?**

Có, bạn có thể kết hợp các hiệu ứng khác nhau, chẳng hạn như bóng, phản chiếu và ánh sáng phát sáng, trên một hình dạng duy nhất để tạo nên một diện mạo năng động hơn.

**Tôi có thể áp dụng hiệu ứng cho những hình dạng nào?**

Bạn có thể áp dụng hiệu ứng cho nhiều loại hình dạng, bao gồm autoshapes, biểu đồ, bảng, hình ảnh, đối tượng SmartArt, đối tượng OLE và nhiều hơn nữa.

**Tôi có thể áp dụng hiệu ứng cho các nhóm hình dạng không?**

Có, bạn có thể áp dụng hiệu ứng cho các nhóm hình dạng. Hiệu ứng sẽ được áp dụng cho toàn bộ nhóm.