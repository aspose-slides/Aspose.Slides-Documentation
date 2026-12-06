---
title: Tạo và chỉnh sửa các hành vi hoạt họa tùy chỉnh trong Java
linktitle: Hoạt họa tùy chỉnh
type: docs
weight: 151
url: /vi/java/custom-animation/
keywords:
- hoạt họa tùy chỉnh
- hành vi hoạt họa
- đường chuyển động
- PowerPoint
- bản trình chiếu
- Java
- Aspose.Slides
description: "Tạo, kiểm tra và chỉnh sửa các hành vi hoạt họa tùy chỉnh và các đường chuyển động có thể chỉnh sửa trong bản trình chiếu PowerPoint với Aspose.Slides cho Java."
---
## **Tổng quan**

Các hành vi hoạt họa tùy chỉnh cho phép bạn kiểm soát các thao tác riêng lẻ trong một hiệu ứng hoạt họa, chẳng hạn như thay đổi màu, xoay hình dạng, hoặc theo một đường chuyển động có thể chỉnh sửa. Hướng dẫn này cho thấy cách tạo và kết hợp các hành vi, cấu hình thời gian của chúng, kiểm tra và sửa đổi các hoạt họa hiện có, và xác minh các thuộc tính vẫn tồn tại sau khi lưu và mở lại bản trình chiếu.

Đối với các hiệu ứng được định trước và kích hoạt bằng nhấp chuột, xem [Hoạt họa hình dạng](/slides/vi/java/shape-animation/).

## **Hiểu mô hình hoạt họa**

Một hoạt họa được tổ chức theo **Timeline → Sequence → Effect → Behaviors**:

- Phương thức [getTimeline](https://reference.aspose.com/slides/java/com.aspose.slides/ibaseslide/#getTimeline--) trả về dòng thời gian của slide, chứa chuỗi chính và các chuỗi tương tác.
- Một [ISequence](https://reference.aspose.com/slides/java/com.aspose.slides/isequence/) chứa các hiệu ứng, có thể nhắm tới các hình dạng khác nhau.
- Một [IEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/) xác định hình dạng mục tiêu, preset, subtype và thời gian hiệu ứng.
- Bộ sưu tập trả về bởi [IEffect.getBehaviors](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getBehaviors--) chứa các thao tác thực hiện hiệu ứng: thay đổi màu, di chuyển, xoay, đặt thuộc tính, v.v.

## **Tạo các hành vi riêng lẻ**

Gọi [ISequence.addEffect](https://reference.aspose.com/slides/java/com.aspose.slides/isequence/#addEffect-com.aspose.slides.IShape-int-int-int-) để tạo một hiệu ứng và truy cập bộ sưu tập [getBehaviors](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getBehaviors--). Một preset có thể tự động điền bộ sưu tập này. Giữ các thao tác của nó khi mở rộng preset, hoặc dùng [clear](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#clear--) khi muốn thay thế chúng một cách có chủ đích.

[IBehaviorFactory](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/) tạo tám kiểu hành vi được minh họa dưới đây. Motion được đề cập trong [Xây dựng một đường chuyển động](#build-a-motion-path). Mỗi đoạn mã bao gồm các import; đặt các câu lệnh thực thi bên trong một phương thức. Các ví dụ chỉnh sửa sau này chỉ ra tệp đầu ra mà chúng sử dụng.

### **Xoay**

Dùng [createRotationEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createRotationEffect--) để tạo một hiệu ứng xoay. [getBy](https://reference.aspose.com/slides/java/com.aspose.slides/irotationeffect/#getBy--) chỉ định góc tương đối tính bằng độ; [getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/irotationeffect/#getFrom--) và [getTo](https://reference.aspose.com/slides/java/com.aspose.slides/irotationeffect/#getTo--) chỉ định các điểm đầu và cuối.

Ví dụ bắt đầu bằng một hiệu ứng Spin, thay thế các thao tác preset của nó bằng một hành vi xoay, và đặt thời lượng cho thao tác đó là hai giây. Góc tương đối 90 độ thể hiện một vòng tựa từ hướng ban đầu của hình dạng, vì vậy không cần góc ban đầu rõ ràng.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Spin, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IRotationEffect rotation = factory.createRotationEffect();
    rotation.setBy(90f);
    rotation.getTiming().setDuration(2f);

    effect.getBehaviors().add(rotation);

    presentation.save("rotation.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`rotation.pptx` chứa một hình dạng và một hành vi xoay. Bộ sưu tập, thời gian và các ví dụ chỉnh sửa xoay dưới đây sử dụng tệp này.

### **Phóng to/thu nhỏ**

Dùng [createScaleEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createScaleEffect--) với phần trăm X/Y: [getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/iscaleeffect/#getFrom--) và [getTo](https://reference.aspose.com/slides/java/com.aspose.slides/iscaleeffect/#getTo--) mô tả kích thước bắt đầu và kết thúc, trong khi [getBy](https://reference.aspose.com/slides/java/com.aspose.slides/iscaleeffect/#getBy--) mô tả sự thay đổi tương đối. Ở đây, 100 có nghĩa là kích thước gốc.

Ví dụ tăng cả hai chiều từ 100 % lên 125 % trong hai giây. Sử dụng các phần trăm ngang và dọc bằng nhau giữ tỷ lệ hình dạng; các phần trăm khác nhau sẽ kéo dãn một chiều hơn chiều còn lại.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.GrowShrink, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IScaleEffect scale = factory.createScaleEffect();
    scale.setFrom(new Point2D.Float(100, 100));
    scale.setTo(new Point2D.Float(125, 125));
    scale.getTiming().setDuration(2f);

    effect.getBehaviors().add(scale);

    presentation.save("scale.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Màu**

Chọn cách PowerPoint nội suy giữa màu nền [getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/icoloreffect/#getFrom--) và [getTo](https://reference.aspose.com/slides/java/com.aspose.slides/icoloreffect/#getTo--) bằng [IColorEffect.setColorSpace](https://reference.aspose.com/slides/java/com.aspose.slides/icoloreffect/#setColorSpace-int-). [ColorSpace.RGB](https://reference.aspose.com/slides/java/com.aspose.slides/colorspace/#RGB) nội suy các kênh đỏ, xanh lá và xanh dương. HSL dùng hue, saturation và lightness. Đối với HSL, [IColorEffect.setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/icoloreffect/#setDirection-int-) chọn đường [clockwise or counterclockwise](https://reference.aspose.com/slides/java/com.aspose.slides/colordirection/) quanh bánh xe hue. Cả hai hướng đều chạy từ màu bắt đầu tới màu kết thúc trong khi hình dạng giữ vị trí.

Ví dụ dùng [createColorEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createColorEffect--) để hoạt họa nền ba hình chữ nhật từ đỏ sang xanh dương. Cả ba đều bắt đầu đồng thời và chạy trong sáu giây.

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IBehaviorFactory factory = new BehaviorFactory();

    String[] labels = { "RGB", "HSL clockwise", "HSL counterclockwise" };
    int[] spaces = { ColorSpace.RGB, ColorSpace.HSL, ColorSpace.HSL };
    int[] directions = { ColorDirection.Clockwise, ColorDirection.Clockwise, ColorDirection.CounterClockwise };

    int x = 30;
    for (int i = 0; i < labels.length; i++) {
        IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 190, 210, 120);
        shape.addTextFrame(labels[i]);
        shape.getFillFormat().setFillType(FillType.Solid);
        shape.getFillFormat().getSolidFillColor().setColor(Color.RED);

        IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.ChangeFillColor, EffectSubtype.None, EffectTriggerType.WithPrevious);
        effect.getBehaviors().clear();

        IColorEffect color = factory.createColorEffect();
        color.getProperties().add(BehaviorProperty.getFillColor().getValue());
        color.getFrom().setColor(Color.RED);
        color.getTo().setColor(Color.BLUE);
        color.setColorSpace(spaces[i]);
        color.setDirection(directions[i]);
        color.getTiming().setDuration(6f);
        effect.getBehaviors().add(color);

        x += 225;
    }

    presentation.save("color-spaces.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Mở `color-spaces.pptx` trong PowerPoint và nhấn **F5** để bắt đầu trình chiếu. Quan sát các nền khi chuyển đổi ở giữa. Hình chữ nhật RGB đi qua màu tím đậm, hình HSL theo chiều kim đồng hồ qua màu xanh lá, và hình HSL ngược chiều kim đồng hồ qua màu hồng tươi.

![Ba hình chữ nhật chuyển từ đỏ sang xanh dương trong PowerPoint qua màu tím đậm, xanh lá và hồng tương ứng.](color-spaces.gif)

### **Bộ lọc**

Dùng [createFilterEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createFilterEffect--) để chọn một wipe. [getType](https://reference.aspose.com/slides/java/com.aspose.slides/ifiltereffect/#getType--), [getSubtype](https://reference.aspose.com/slides/java/com.aspose.slides/ifiltereffect/#getSubtype--), và [getReveal](https://reference.aspose.com/slides/java/com.aspose.slides/ifiltereffect/#getReveal--) chỉ định bộ lọc, hướng và việc hiển thị hay ẩn hình dạng.

Ví dụ này cấu hình một wipe hai giây hiển thị hình dạng bằng subtype hướng phải. Cài đặt bộ lọc thuộc về hành vi bên trong hiệu ứng, vì vậy chúng được cấu hình sau khi các thao tác gốc của preset đã bị xóa.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Wipe, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IFilterEffect filter = factory.createFilterEffect();
    filter.setType(FilterEffectType.Wipe);
    filter.setSubtype(FilterEffectSubtype.Right);
    filter.setReveal(FilterEffectRevealType.In);
    filter.getTiming().setDuration(2f);

    effect.getBehaviors().add(filter);

    presentation.save("filter.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Thuộc tính**

Dùng [createPropertyEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createPropertyEffect--) để hoạt họa độ trong suốt. [getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getFrom--), [getTo](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getTo--), và [getBy](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getBy--) là các chuỗi được giải thích bằng [getValueType](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getValueType--) và [getCalcMode](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getCalcMode--). Chọn các điểm cuối hoặc một độ lệch tương đối thay vì đặt cả ba một cách tùy tiện.

Ở đây, thuộc tính được chọn là độ trong suốt, và các chuỗi số đại diện cho sự thay đổi từ 25 % độ trong suốt lên độ trong suốt đầy đủ. Nội suy tuyến tính mô tả sự thay đổi dần dần giữa các giá trị đó. Khi áp dụng ví dụ này cho thuộc tính khác, hãy chọn kiểu giá trị và các giá trị đầu cuối phù hợp.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Fade, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IPropertyEffect property = factory.createPropertyEffect();
    property.getProperties().add(BehaviorProperty.getStyleOpacity().getValue());
    property.setValueType(PropertyValueType.Number);
    property.setCalcMode(PropertyCalcModeType.Linear);
    property.setFrom("0.25");
    property.setTo("1");
    property.getTiming().setDuration(2f);

    effect.getBehaviors().add(property);

    presentation.save("property.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Đặt**

Dùng [createSetEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createSetEffect--) để gán tính năng hiển thị qua [getTo](https://reference.aspose.com/slides/java/com.aspose.slides/iseteffect/#getTo--). Một hành vi set không nội suy giữa các điểm cuối.

Ví dụ chọn thuộc tính hiển thị và gán chuỗi `visible` khi hành vi chạy. Hình chữ nhật đã hiển thị trong bản trình chiếu tối thiểu này, vì vậy việc gán có thể không tạo ra thay đổi trực quan rõ ràng. Một thao tác như vậy hữu ích khi là một phần của hiệu ứng lớn hơn cũng kiểm soát thời điểm hình dạng bị ẩn hoặc hiện.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Appear, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    ISetEffect set = factory.createSetEffect();
    set.getProperties().add(BehaviorProperty.getStyleVisibility().getValue());
    set.setTo("visible");

    effect.getBehaviors().add(set);

    presentation.save("set.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Lệnh**

Dùng [createCommandEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createCommandEffect--) và cấu hình [getType](https://reference.aspose.com/slides/java/com.aspose.slides/icommandeffect/#getType--), [getCommandString](https://reference.aspose.com/slides/java/com.aspose.slides/icommandeffect/#getCommandString--), và [getShapeTarget](https://reference.aspose.com/slides/java/com.aspose.slides/icommandeffect/#getShapeTarget--). Đặt một tệp âm thanh WAV có tên `sample.wav` trong thư mục làm việc. Ví dụ này nhúng nó bằng [addAudioFrameEmbedded](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addAudioFrameEmbedded-float-float-float-float-java.io.InputStream-) và gắn một lệnh play vào khung âm thanh.

Khung âm thanh vừa là mục tiêu của hiệu ứng vừa là mục tiêu của lệnh. Điều này kết nối yêu cầu phát với bản ghi được nhúng; một chuỗi lệnh đơn độc không xác định đối tượng media nào sẽ được điều khiển. Hiệu ứng được cấu hình để bắt đầu khi nhấp chuột trong khi chiếu slide.

```java
import com.aspose.slides.*;
import java.io.FileInputStream;
import java.io.IOException;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    try (FileInputStream audioStream = new FileInputStream("sample.wav")) {
        IAudioFrame audioFrame = slide.getShapes().addAudioFrameEmbedded(100, 100, 40, 40, audioStream);

        IEffect effect = slide.getTimeline().getMainSequence().addEffect(audioFrame, EffectType.MediaPlay, EffectSubtype.None, EffectTriggerType.OnClick);
        effect.getBehaviors().clear();

        IBehaviorFactory factory = new BehaviorFactory();
        ICommandEffect command = factory.createCommandEffect();
        command.setType(CommandEffectType.Call);
        command.setCommandString("play");
        command.setShapeTarget(audioFrame);

        effect.getBehaviors().add(command);

        presentation.save("command.pptx", SaveFormat.Pptx);
    } catch (IOException exception) {
        System.out.println("Unable to read sample.wav: " + exception.getMessage());
    }
} finally {
    presentation.dispose();
}
```

Lưu trữ sẽ ghi lệnh vào `command.pptx`; nó không phát bản ghi. Phát lại yêu cầu một trình chiếu hỗ trợ lệnh và mục tiêu media của nó.

## **Quản lý bộ sưu tập hành vi**

[IBehaviorCollection](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/) hỗ trợ [add](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#add-com.aspose.slides.IBehavior-), [insert](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#insert-int-com.aspose.slides.IBehavior-), [remove](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#remove-com.aspose.slides.IBehavior-), và [removeAt](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#removeAt-int-). Ví dụ này mở `rotation.pptx`, thêm phép thu phóng, di chuyển nó trước xoay, và xóa xoay. Việc xóa và chèn lại cùng một đối tượng sẽ thay đổi vị trí lưu trữ của nó mà không tạo bản sao.

Chuỗi các chỉnh sửa thay đổi bộ sưu tập từ rotation–scale thành scale–rotation, rồi thành chỉ scale. Các chỉ mục tham chiếu tới bộ sưu tập hiện tại, vì vậy việc xóa dùng chỉ mục mới của rotation sau khi sắp xếp lại. Việc liệt kê cuối cùng xác nhận hành vi nào sẽ được lưu.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("rotation.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IBehaviorCollection behaviors = effect.getBehaviors();

    IBehaviorFactory factory = new BehaviorFactory();
    IScaleEffect scale = factory.createScaleEffect();
    scale.setTo(new Point2D.Float(125, 125));
    scale.getTiming().setDuration(2f);

    behaviors.add(scale);

    behaviors.remove(scale);
    behaviors.insert(0, scale);
    behaviors.removeAt(1);

    for (IBehavior behavior : behaviors)
        System.out.println(behavior.getClass().getSimpleName());

    presentation.save("collection-edited.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Kết quả là `ScaleEffect`: chỉ còn lại phép thu phóng. Thứ tự trong bộ sưu tập tự thân không lên lịch các hành vi liên tiếp. Xóa toàn bộ bộ sưu tập chỉ khi bạn muốn thay thế tất cả các thao tác của nó.

## **Cấu hình thời gian hành vi**

[IBehavior.getTiming](https://reference.aspose.com/slides/java/com.aspose.slides/ibehavior/#getTiming--) cung cấp [ITiming](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/), độc lập với [IEffect.getTiming](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getTiming--). Thời gian hiệu ứng lên lịch cho toàn bộ hiệu ứng; thời gian hành vi mô tả một thao tác bên trong nó.

### **Đặt thời lượng, độ trễ, lặp lại và tăng tốc**

Mở `rotation.pptx` và đặt thời lượng ([getDuration](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getDuration--)) và độ trễ kích hoạt ([getTriggerDelayTime](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getTriggerDelayTime--)) tính bằng giây, sau đó cấu hình số lần lặp qua [setRepeatCount](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#setRepeatCount-float-). [getAccelerate](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getAccelerate--) và [getDecelerate](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getDecelerate--) là các phần của thời lượng; giữ tổng của chúng không vượt quá 1.

Tệp đầu vào là tệp đã tạo trong ví dụ xoay, trong đó hành vi đầu tiên được biết là một phép xoay. Ví dụ này chỉ thay đổi thời gian của hành vi đó; góc 90 độ vẫn giữ nguyên. Giữ góc và thời gian riêng biệt giúp dễ điều chỉnh tốc độ mà không cần xây dựng lại hoạt họa.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("rotation.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    IRotationEffect rotation = (IRotationEffect)effect.getBehaviors().get_Item(0);
    rotation.getTiming().setDuration(2f);
    rotation.getTiming().setTriggerDelayTime(0.5f);
    rotation.getTiming().setRepeatCount(3f);
    rotation.getTiming().setAccelerate(0.2f);
    rotation.getTiming().setDecelerate(0.2f);

    presentation.save("timing.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Hành vi này có thời lượng hai giây, độ trễ nửa giây, và số lần lặp là 3. 20 % đầu và cuối thời lượng được dùng cho tăng tốc và giảm tốc.

Các chính sách lặp khác bao gồm [getRepeatDuration](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getRepeatDuration--), [getRepeatUntilEndSlide](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getRepeatUntilEndSlide--), và [getRepeatUntilNextClick](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getRepeatUntilNextClick--); chọn một chính sách thay vì bật chúng cùng lúc. [getAutoReverse](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getAutoReverse--) phát hoạt họa ngược lại sau khi chạy xuôi. Tăng tốc và giảm tốc áp dụng cho các thay đổi liên tục, không phải cho các gán rời rạc hoặc lệnh.

## **Xây dựng một đường chuyển động**

Dùng [createMotionEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createMotionEffect--) để tạo chuyển động. Các phương thức [getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getFrom--), [getTo](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getTo--), và [getBy](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getBy--) mô tả các tọa độ hoặc độ lệch dựa trên phần trăm. Để có một tuyến đường có thể chỉnh sửa, tạo một [MotionPath](https://reference.aspose.com/slides/java/com.aspose.slides/motionpath/) và gán nó bằng [IMotionEffect.setPath](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#setPath-com.aspose.slides.IMotionPath-). [IMotionPath](https://reference.aspose.com/slides/java/com.aspose.slides/imotionpath/) lưu các lệnh đường.

[MotionCommandPathType](https://reference.aspose.com/slides/java/com.aspose.slides/motioncommandpathtype/) chọn thao tác:

| Lệnh | Điểm | Ý nghĩa |
| --- | --- | --- |
| MoveTo | Một | Đặt vị trí bắt đầu. |
| LineTo | Một | Di chuyển theo đoạn thẳng tới điểm cuối. |
| CurveTo | Ba | Theo một đường cong bậc ba được xác định bởi hai điểm điều khiển và một điểm cuối. |
| CloseLoop | Không có | Quay lại vị trí bắt đầu. |
| End | Không có | Kết thúc đường. |

[MotionPathPointsType](https://reference.aspose.com/slides/java/com.aspose.slides/motionpathpointstype/) mô tả đặc điểm chỉnh sửa điểm, chẳng hạn như điểm góc hoặc mượt. Nó không thay thế loại lệnh. Dùng kiểu điểm curve cho ví dụ đường cong dưới đây, và kiểu điểm corner cho các đoạn thẳng.

Các tọa độ đường được chuẩn hoá theo kích thước slide: độ dịch X 0.25 đại diện cho một phần tư chiều rộng slide, không phải 0.25 điểm. Y dương chạy xuống dưới. Các lệnh absolute chỉ định vị trí trong hệ tọa độ đường; các lệnh relative chỉ định độ lệch so với vị trí hiện tại. Điều này riêng biệt với [getOrigin](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getOrigin--), chọn khung tham chiếu của đường, và [getPathEditMode](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getPathEditMode--), điều khiển cách đường di chuyển khi hình dạng di chuyển.

### **Tạo một đường thẳng**

Tạo một hành vi chuyển động với một điểm bắt đầu, một đoạn thẳng, và một lệnh kết thúc. [IMotionPath.add](https://reference.aspose.com/slides/java/com.aspose.slides/imotionpath/#add-int-java.awt.geom.Point2D.Float---int-boolean-) nhận loại lệnh, các điểm của nó, kiểu điểm, và cờ tọa độ tương đối.

Lệnh bắt đầu thiết lập (0, 0), và đoạn thẳng kết thúc ở (0.25, 0), tạo ra độ dịch ngang bằng một phần tư chiều rộng slide. Lệnh kết thúc không có điểm tọa độ. Khi đường đã được gán, việc thêm hành vi chuyển động vào hiệu ứng sẽ kết nối tuyến đường đó với hình chữ nhật.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.PathRight, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IMotionEffect motion = factory.createMotionEffect();
    motion.setOrigin(MotionOriginType.Layout);
    motion.getTiming().setDuration(2f);

    IMotionPath path = new MotionPath();
    path.add(MotionCommandPathType.MoveTo, new Point2D.Float[] { new Point2D.Float(0, 0) }, MotionPathPointsType.Auto, false);
    path.add(MotionCommandPathType.LineTo, new Point2D.Float[] { new Point2D.Float(0.25f, 0) }, MotionPathPointsType.Corner, false);
    path.add(MotionCommandPathType.End, new Point2D.Float[0], MotionPathPointsType.None, false);

    motion.setPath(path);
    effect.getBehaviors().add(motion);

    presentation.save("motion.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`motion.pptx` chứa một hành vi chuyển động với ba lệnh đường. Các ví dụ chỉnh sửa tệp dưới đây sử dụng cấu trúc đã biết này.

### **So sánh tọa độ absolute và relative**

Hai đối tượng đường này mô tả cùng một tuyến đường. Lệnh absolute kết thúc ở (0.3, 0.1); lệnh relative thêm (0.1, 0.1) vào vị trí hiện tại, (0.2, 0).

Cả hai đường đều bắt đầu ở cùng một vị trí. Đối với đoạn line relative, cộng các độ lệch X và Y vào vị trí hiện tại để có điểm cuối; đối với line absolute, đọc trực tiếp điểm cuối. Thay đổi cờ mà không chuyển đổi tọa độ sẽ mô tả một tuyến đường khác.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

MotionPath absolutePath = new MotionPath();
absolutePath.add(MotionCommandPathType.MoveTo, new Point2D.Float[] { new Point2D.Float(0.2f, 0) }, MotionPathPointsType.Auto, false);
absolutePath.add(MotionCommandPathType.LineTo, new Point2D.Float[] { new Point2D.Float(0.3f, 0.1f) }, MotionPathPointsType.Corner, false);

MotionPath relativePath = new MotionPath();
relativePath.add(MotionCommandPathType.MoveTo, new Point2D.Float[] { new Point2D.Float(0.2f, 0) }, MotionPathPointsType.Auto, false);
relativePath.add(MotionCommandPathType.LineTo, new Point2D.Float[] { new Point2D.Float(0.1f, 0.1f) }, MotionPathPointsType.Corner, true);
```

Gán bất kỳ đường nào cho hành vi chuyển động để sử dụng trong bản trình chiếu. Đối số Boolean cuối cùng chọn tọa độ relative cho lệnh đó.

### **Thay thế một đoạn line bằng một curve**

Mở `motion.pptx` và thay thế lệnh line của nó bằng một đường cong bậc ba. Đầu tiên cung cấp hai điểm điều khiển, sau đó là điểm cuối.

Vị trí bắt đầu được cung cấp bởi lệnh trước. Hai điểm đầu tiên tạo hình cong, trong khi điểm thứ ba là điểm đến; chúng không phải là ba điểm đích liên tiếp. Cập nhật đồng thời loại lệnh, kiểu chỉnh sửa điểm và mảng điểm giúp đoạn giữ được tính nhất quán với hình học mới.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    path.get_Item(1).setCommandType(MotionCommandPathType.CurveTo);
    path.get_Item(1).setPointsType(MotionPathPointsType.CurveSmooth);
    path.get_Item(1).setPoints(new Point2D.Float[] { new Point2D.Float(0.1f, 0), new Point2D.Float(0.2f, 0.1f), new Point2D.Float(0.3f, 0.1f) });

    presentation.save("curve.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Đường trong `curve.pptx` vẫn có ba lệnh; lệnh giữa giờ định nghĩa một curve.

<!-- visual-explanation:custom-animation:start -->
[![Đoạn thẳng màu cam kết thúc tại .25,0; phần thay thế curve màu xanh dùng hai điểm điều khiển được gán nhãn và kết thúc tại .3,.1.](visual-custom-animation-b1f00ab59d82.svg)](visual-custom-animation-b1f00ab59d82.svg)

*Đoạn line gốc kết thúc ở (0.25, 0). Phần thay thế curve sử dụng các điểm điều khiển (0.1, 0) và (0.2, 0.1), sau đó kết thúc ở (0.3, 0.1). Lệnh trước cung cấp điểm bắt đầu; các điểm điều khiển không phải là các đích liên tiếp.*
<!-- visual-explanation:custom-animation:end -->

## **Kiểm tra và chỉnh sửa một đường đã lưu**

Mỗi [IMotionCmdPath](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/) cung cấp [getPoints](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/#getPoints--), [getCommandType](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/#getCommandType--), [getPointsType](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/#getPointsType--), và [isRelative](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/#isRelative--). Các ví dụ dưới đây dùng đường ba lệnh đã biết trong `motion.pptx`. Đối với đầu vào tùy ý, trước khi chỉnh sửa theo chỉ số hãy xác định hiệu ứng mong muốn và kiểm tra loại lệnh và số điểm.

### **Đọc các lệnh và tọa độ**

Đọc đường mà không thay đổi nó. Các lệnh end và close-loop không cần điểm, vì vậy cho phép mảng điểm null.

Kết quả liệt kê mỗi loại lệnh số với cờ tọa độ relative trước khi liệt kê các điểm. Điều này cho phép bạn phân biệt một điểm cuối với một độ lệch trước khi sửa đường. Một curve sẽ liệt kê ba điểm, trong khi line thẳng trong tệp này chỉ có một.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    for (IMotionCmdPath segment : path)
    {
        System.out.println(segment.getCommandType() + ", relative: " + segment.isRelative());
        if (segment.getPoints() != null)
            for (Point2D.Float point : segment.getPoints())
                System.out.println("X=" + point.x + ", Y=" + point.y);
    }
} finally {
    presentation.dispose();
}
```

Danh sách chứa một điểm bắt đầu, một line absolute kết thúc ở (0.25, 0), và một lệnh end.

### **Thay đổi một điểm cuối**

Mở `motion.pptx` và thay thế mảng điểm của line để di chuyển điểm cuối của nó.

Trong tệp đầu vào, chỉ mục 0 là lệnh bắt đầu và chỉ mục 1 là line. Thay thế mảng điểm duy nhất của line sẽ thay đổi đích mà không thay đổi loại lệnh, thời gian, hoặc vị trí trong bộ sưu tập. Vì lệnh sử dụng tọa độ absolute, cặp mới chỉ định một vị trí chứ không phải một độ lệch được cộng thêm.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);
    motion.getPath().get_Item(1).setPoints(new Point2D.Float[] { new Point2D.Float(0.4f, 0.1f) });

    presentation.save("motion-endpoint.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Line trong `motion-endpoint.pptx` kết thúc ở (0.4, 0.1); tệp gốc không thay đổi.

### **Thay thế một đoạn**

Dùng [insert](https://reference.aspose.com/slides/java/com.aspose.slides/imotionpath/#insert-int-int-java.awt.geom.Point2D.Float---int-boolean-) và [removeAt](https://reference.aspose.com/slides/java/com.aspose.slides/imotionpath/#removeAt-int-) để thay thế line trong `motion.pptx`. Khi chèn, line cũ sẽ dịch sang chỉ mục 2.

Điều này minh họa việc thay thế một đối tượng lệnh thay vì chỉnh sửa các tọa độ hiện có. Sau khi chèn, bộ sưu tập tạm thời chứa lệnh bắt đầu, line mới, line cũ, và lệnh end. Xóa chỉ mục 2 sẽ loại bỏ line cũ và giữ lại tuyến đường mới.

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    path.insert(1, MotionCommandPathType.LineTo, new Point2D.Float[] { new Point2D.Float(0.2f, 0.1f) }, MotionPathPointsType.Corner, false);
    path.removeAt(2);

    presentation.save("motion-edited.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Đường đã lưu vẫn có ba lệnh, với line mới kết thúc ở (0.2, 0.1) và lệnh end ở cuối.

## **Sửa đổi và xác minh một hành vi hiện có**

Khi không biết chỉ mục của hành vi, chọn nó theo loại. Ví dụ này mở `rotation.pptx`, tìm [IRotationEffect](https://reference.aspose.com/slides/java/com.aspose.slides/irotationeffect/), thay đổi góc, và kiểm tra giá trị đã lưu sau khi mở lại.

Kiểm tra loại cho phép vòng lặp bỏ qua các hành vi không phải xoay. Lần tải thứ hai đọc tệp đã lưu vào một đối tượng presentation riêng, vì vậy so sánh kiểm tra dữ liệu đã lưu thay vì giá trị còn trong bộ nhớ. Ví dụ này vẫn giả định hiệu ứng đã biết là đầu tiên trong chuỗi chính; chọn hành vi theo loại không đảm bảo tìm đúng hiệu ứng trong một bản trình chiếu tùy ý.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("rotation.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    for (IBehavior behavior : effect.getBehaviors())
    {
        if (behavior instanceof IRotationEffect) {
            IRotationEffect rotation = (IRotationEffect) behavior;
            rotation.setBy(180f);
        }
    }

    presentation.save("rotation-edited.pptx", SaveFormat.Pptx);

    Presentation reopened = new Presentation("rotation-edited.pptx");
    try {
        IEffect savedEffect = reopened.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

        for (IBehavior behavior : savedEffect.getBehaviors())
        {
            if (behavior instanceof IRotationEffect) {
                IRotationEffect rotation = (IRotationEffect) behavior;
                System.out.println("Rotation preserved: " + (Math.abs(rotation.getBy() - 180f) < 0.001f));
            }
        }
    } finally {
        reopened.dispose();
    }
} finally {
    presentation.dispose();
}
```

Kết quả là `Rotation preserved: true`. Áp dụng mẫu kiểm tra loại tương tự cho các hành vi khác. Để kiểm tra toàn bộ việc bảo tồn, so sánh hình dạng mục tiêu, hiệu ứng, các loại và thứ tự hành vi, thời gian và các lệnh đường. Dùng độ sai số số cho các giá trị dấu chấm động. Đối với bản trình chiếu có bố cục hoạt họa không xác định, xem [Đọc hoạt họa hình dạng](/slides/vi/java/shape-animation/#read-shape-animations) để duyệt chuỗi chính và chuỗi tương tác.

## **Thứ tự hành vi, preset và phát lại**

Thứ tự trong [IBehaviorCollection](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/) là thứ tự lưu trữ các thao tác của một hiệu ứng. Nó không phải là một playlist mà mỗi hành vi tự động chờ hành vi trước. Thời gian và hiệu ứng bao quanh quyết định lịch trình. Các hành vi có thể chồng lên nhau, và các thao tác trên cùng một thuộc tính có thể tương tác qua [getAdditive](https://reference.aspose.com/slides/java/com.aspose.slides/ibehavior/#getAdditive--) và [getAccumulate](https://reference.aspose.com/slides/java/com.aspose.slides/ibehavior/#getAccumulate--). Không nên chỉ dùng việc sắp xếp lại bộ sưu tập để lên lịch “di chuyển, rồi xoay”; hãy dùng thời gian rõ ràng hoặc các hiệu ứng riêng như mô tả trong [Hoạt họa hình dạng](/slides/vi/java/shape-animation/).

[getType](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getType--) và [getSubtype](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getSubtype--) của hiệu ứng mô tả preset của nó. Chúng không phải là mô tả đầy đủ của cây hành vi đã chỉnh sửa. Chọn preset và subtype trước khi tùy chỉnh hành vi: thay đổi preset có thể tạo lại bộ sưu tập và xóa các thao tác tùy chỉnh của bạn. Ví dụ, chuyển một hiệu ứng Spin đã tùy chỉnh sang Fade có thể thay thế hành vi xoay bằng các hành vi set và filter. Kiểm tra lại bộ sưu tập sau khi thay đổi preset hoặc subtype. Xóa các hành vi preset cũng có thể loại bỏ các thao tác hiển thị hoặc khởi tạo mà preset cần. Các ví dụ ở đây cố ý dùng các hình dạng đã hiển thị và thay thế các hành vi; chúng không tái tạo toàn bộ triển khai của mỗi preset.

## **Tương thích định dạng**

Một cây hành vi được bảo tồn không bảo đảm phát lại giống nhau trong mọi trình xem hoặc bộ xuất. Kiểm tra dữ liệu đã lưu và kết quả render riêng biệt.

| Định dạng hoặc đầu ra | Những gì cần xác minh |
| --- | --- |
| PPTX | Dùng làm định dạng chính cho các ví dụ này. Mở lại để xác minh cây hành vi có thể chỉnh sửa, sau đó kiểm tra phát lại trong phiên bản PowerPoint mong muốn. |
| PPT | Định dạng nhị phân legacy có thể khác với PPTX. Kiểm tra vòng lưu‑mở‑lại và phát lại riêng; đừng suy ra hỗ trợ mọi kết hợp tùy chỉnh chỉ từ kết quả PPTX thành công. |
| PDF, PNG, JPEG và các hình ảnh slide tĩnh khác | Chứa hình ảnh slide tĩnh, không phải dòng thời gian hoạt họa có thể phát hoặc khung cuối hoạt họa cuối cùng được đảm bảo. |
| [HTML5](/slides/vi/java/export-to-html5/) | Có thể phát các hoạt họa được hỗ trợ khi bật hoạt họa hình dạng trong tùy chọn xuất. Kiểm tra các kết hợp tùy chỉnh trong trình duyệt. |
| [Animated GIF](/slides/vi/java/convert-powerpoint-to-animated-gif/) | Lưu các khung render, không phải hành vi có thể chỉnh sửa hoặc tương tác click‑trigger. Kiểm tra chuyển động thực tế đã render. |
| [Video](/slides/vi/java/convert-powerpoint-to-video/) | Render các khung hoạt họa và mã hoá thành video. Hỗ trợ bị giới hạn bởi danh sách [các hoạt họa và hiệu ứng được hỗ trợ](/slides/vi/java/convert-powerpoint-to-video/#supported-animations-and-effects); các lệnh và sự kiện tương tác không trở thành một dòng thời gian có thể chỉnh sửa. |

## **Câu hỏi thường gặp**

**Tại sao hiệu ứng của tôi lại chứa các hành vi trước khi tôi thêm bất kỳ hành vi nào?**

Tạo một hiệu ứng preset có thể tạo các thao tác cơ bản của nó. Kiểm tra chúng trước khi quyết định mở rộng preset hoặc thay thế các hành vi.

**Việc di chuyển một hành vi lên đầu có làm nó chạy trước không?**

Không nhất thiết. Thứ tự trong bộ sưu tập không thay thế cho thời gian. Kiểm tra độ trễ, thời lượng và tương tác giữa các thao tác trên cùng một thuộc tính.

**Tại sao lệnh end không có điểm?**

Nó đánh dấu kết thúc đường và không cần tọa độ. Khi kiểm tra một đường đọc từ tệp, hãy kiểm tra mảng điểm null.

**Một vòng đi‑lại thành công có đủ để xác nhận phát lại không?**

Không. Mở lại chỉ xác nhận các thuộc tính bạn đã kiểm tra được bảo tồn. Hãy thử trình chiếu hoặc xuất động ảnh riêng để xác nhận hành vi trực quan.