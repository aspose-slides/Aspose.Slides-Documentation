---
title: Tạo và Chỉnh sửa Các Hành vi Hoạt ảnh Tùy chỉnh trong .NET
linktitle: Hoạt ảnh Tùy chỉnh
type: docs
weight: 151
url: /vi/net/custom-animation/
keywords:
- hoạt ảnh tùy chỉnh
- hành vi hoạt ảnh
- đường chuyển động
- PowerPoint
- bản trình chiếu
- .NET
- C#
- Aspose.Slides
description: "Tạo, kiểm tra và chỉnh sửa các hành vi hoạt ảnh tùy chỉnh và các đường chuyển động có thể chỉnh sửa trong bản trình chiếu PowerPoint bằng Aspose.Slides cho .NET."
---
## **Tổng quan**

Các hành vi hoạt ảnh tùy chỉnh cho phép bạn kiểm soát các thao tác riêng lẻ trong một hiệu ứng hoạt ảnh, chẳng hạn như thay đổi màu, xoay hình, hoặc theo một đường chuyển động có thể chỉnh sửa. Hướng dẫn này chỉ ra cách tạo và kết hợp các hành vi, cấu hình thời gian của chúng, kiểm tra và sửa đổi các hoạt ảnh hiện có, và xác minh rằng các thuộc tính của chúng vẫn tồn tại sau khi lưu và mở lại một bản trình chiếu.

Đối với các hiệu ứng và trình kích hoạt nhấp chuột được định nghĩa sẵn, xem [Shape Animation](/slides/vi/net/shape-animation/).

## **Hiểu mô hình hoạt ảnh**

Một hoạt ảnh được tổ chức theo **Timeline → Sequence → Effect → Behaviors**:

- [Timeline](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/timeline/) của slide chứa chuỗi chính và các chuỗi tương tác.
- Một [ISequence](https://reference.aspose.com/slides/net/aspose.slides.animation/isequence/) chứa các hiệu ứng, có thể nhắm đến các hình dạng khác nhau.
- Một [IEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/) xác định hình dạng mục tiêu, bộ preset, subtype và thời gian hiệu ứng.
- [IEffect.Behaviors](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/behaviors/) chứa các thao tác thực thi hiệu ứng: thay đổi màu, di chuyển, xoay, đặt thuộc tính, v.v.

## **Tạo các hành vi riêng lẻ**

Gọi [ISequence.AddEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/isequence/addeffect/) để tạo một hiệu ứng và truy cập bộ sưu tập [Behaviors](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/behaviors/) của nó. Một preset có thể tự động điền bộ sưu tập này. Giữ lại các thao tác khi mở rộng preset, hoặc sử dụng [Clear](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/clear/) khi muốn thay thế chúng một cách có chủ ý.

[IBehaviorFactory](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/) tạo tám loại hành vi được minh họa bên dưới. Động chuyển được đề cập trong [Build a Motion Path](#build-a-motion-path). Mỗi ví dụ tạo đều là một chương trình hoàn chỉnh; các ví dụ chỉnh sửa sau này sẽ chỉ ra tệp đầu ra mà chúng sử dụng.

### **Rotation**

Sử dụng [CreateRotationEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createrotationeffect/) để tạo một phép quay. [By](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/by/) chỉ định góc tương đối tính bằng độ; [From](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/from/) và [To](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/to/) chỉ các điểm cuối.

Ví dụ bắt đầu với hiệu ứng Spin, thay thế các thao tác preset của nó bằng một hành vi quay, và đặt thời lượng cho thao tác đó là hai giây. Góc tương đối 90 độ biểu thị một phần tư vòng quay so với hướng ban đầu của hình, vì vậy không cần chỉ định góc bắt đầu rõ ràng.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Spin, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var rotation = factory.CreateRotationEffect();
rotation.By = 90f;
rotation.Timing.Duration = 2f;

effect.Behaviors.Add(rotation);

presentation.Save("rotation.pptx", SaveFormat.Pptx);
```

`rotation.pptx` chứa một hình và một hành vi quay. Bộ sưu tập, thời gian và các ví dụ chỉnh sửa quay dưới đây sử dụng tệp này.

### **Scale**

Sử dụng [CreateScaleEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createscaleeffect/) với phần trăm X/Y: [From](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/from/) và [To](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/to/) mô tả kích thước bắt đầu và kết thúc, trong khi [By](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/by/) mô tả sự thay đổi tương đối. Ở đây, 100 có nghĩa là kích thước gốc.

Ví dụ tăng cả hai chiều từ 100 % lên 125 % trong hai giây. Sử dụng các phần trăm ngang và dọc bằng nhau giữ tỷ lệ của hình; các phần trăm khác nhau sẽ kéo dài một chiều hơn chiều kia.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.GrowShrink, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var scale = factory.CreateScaleEffect();
scale.From = new PointF(100, 100);
scale.To = new PointF(125, 125);
scale.Timing.Duration = 2f;

effect.Behaviors.Add(scale);

presentation.Save("scale.pptx", SaveFormat.Pptx);
```

### **Color**

Chọn cách PowerPoint nội suy giữa các màu đổ [From](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/from/) và [To](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/to/) bằng [IColorEffect.ColorSpace](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/colorspace/). [ColorSpace.RGB](https://reference.aspose.com/slides/net/aspose.slides.animation/colorspace/) nội suy các kênh đỏ, xanh lá và xanh dương. HSL sử dụng hue, saturation và lightness. Đối với HSL, [IColorEffect.Direction](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/direction/) chọn đường [clockwise or counterclockwise](https://reference.aspose.com/slides/net/aspose.slides.animation/colordirection/) quanh bánh xe hue. Cả hai hướng đều chạy từ màu bắt đầu tới màu kết thúc trong khi hình vẫn ở yên.

Ví dụ sử dụng [CreateColorEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createcoloreffect/) để hoạt ảnh phần đổ của ba hình chữ nhật từ đỏ sang xanh. Ba hình bắt đầu đồng thời và chạy trong sáu giây.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

IBehaviorFactory factory = new BehaviorFactory();

var settings = new[]
{
    ("RGB", ColorSpace.RGB, ColorDirection.Clockwise),
    ("HSL clockwise", ColorSpace.HSL, ColorDirection.Clockwise),
    ("HSL counterclockwise", ColorSpace.HSL, ColorDirection.CounterClockwise)
};

int x = 30;
foreach (var (label, space, direction) in settings)
{
    var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, x, 190, 210, 120);
    shape.AddTextFrame(label);
    shape.FillFormat.FillType = FillType.Solid;
    shape.FillFormat.SolidFillColor.Color = Color.Red;

    var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.ChangeFillColor, EffectSubtype.None, EffectTriggerType.WithPrevious);
    effect.Behaviors.Clear();

    var color = factory.CreateColorEffect();
    color.Properties.Add(BehaviorProperty.FillColor);
    color.From.Color = Color.Red;
    color.To.Color = Color.Blue;
    color.ColorSpace = space;
    color.Direction = direction;
    color.Timing.Duration = 6f;
    effect.Behaviors.Add(color);
    
    x += 225;
}

presentation.Save("color-spaces.pptx", SaveFormat.Pptx);
```

Mở `color-spaces.pptx` trong PowerPoint và nhấn **F5** để bắt đầu chiếu slide. Quan sát các phần đổ ở giữa quá trình chuyển đổi. Hình chữ nhật RGB đi qua màu tím đậm, hình HSL theo chiều kim đồng hồ đi qua màu xanh lá, và hình HSL ngược chiều kim đồng hồ đi qua màu hồng sáng.

![Ba hình chữ nhật chuyển từ đỏ sang xanh trong PowerPoint qua màu tím đậm, xanh lá và hồng tương ứng.](color-spaces.gif)

### **Filter**

Sử dụng [CreateFilterEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createfiltereffect/) để chọn một wipe. [Type](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/type/), [Subtype](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/subtype/), và [Reveal](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/reveal/) xác định bộ lọc, hướng và việc tiết lộ hay ẩn hình.

Ví dụ này cấu hình một wipe hai giây tiết lộ hình bằng subtype hướng phải. Các cài đặt bộ lọc thuộc về hành vi bên trong hiệu ứng, vì vậy chúng được cấu hình sau khi các thao tác gốc của preset đã bị loại bỏ.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Wipe, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var filter = factory.CreateFilterEffect();
filter.Type = FilterEffectType.Wipe;
filter.Subtype = FilterEffectSubtype.Right;
filter.Reveal = FilterEffectRevealType.In;
filter.Timing.Duration = 2f;

effect.Behaviors.Add(filter);

presentation.Save("filter.pptx", SaveFormat.Pptx);
```

### **Property**

Sử dụng [CreatePropertyEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createpropertyeffect/) để hoạt ảnh độ mờ. [From](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/from/), [To](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/to/), và [By](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/by/) là các chuỗi được diễn giải bằng [ValueType](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/valuetype/) và [CalcMode](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/calcmode/). Hãy chọn các điểm cuối hoặc độ dịch tương đối thay vì đặt cả ba đồng thời một cách tùy tiện.

Ở đây, thuộc tính được chọn là opacity, và các chuỗi số đại diện cho sự thay đổi từ 25 % opacity lên opacity đầy đủ. Nội suy tuyến tính mô tả sự thay đổi dần dần giữa các giá trị đó. Khi áp dụng ví dụ này cho thuộc tính khác, hãy chọn kiểu giá trị và các giá trị đầu cuối phù hợp với thuộc tính đó.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Fade, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var property = factory.CreatePropertyEffect();
property.Properties.Add(BehaviorProperty.StyleOpacity);
property.ValueType = PropertyValueType.Number;
property.CalcMode = PropertyCalcModeType.Linear;
property.From = "0.25";
property.To = "1";
property.Timing.Duration = 2f;

effect.Behaviors.Add(property);

presentation.Save("property.pptx", SaveFormat.Pptx);
```

### **Set**

Sử dụng [CreateSetEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createseteffect/) để gán khả năng hiển thị qua [To](https://reference.aspose.com/slides/net/aspose.slides.animation/iseteffect/to/). Một hành vi set không nội suy giữa các điểm cuối.

Ví dụ chọn thuộc tính visibility và gán chuỗi `visible` khi hành vi chạy. Hình chữ nhật đã hiển thị trong bản trình chiếu tối thiểu này, vì vậy việc gán có thể không tạo ra thay đổi rõ ràng. Loại thao tác này hữu ích khi là một phần của hiệu ứng lớn hơn cũng kiểm soát thời điểm hình ẩn hoặc hiện.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Appear, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var set = factory.CreateSetEffect();
set.Properties.Add(BehaviorProperty.StyleVisibility);
set.To = "visible";

effect.Behaviors.Add(set);

presentation.Save("set.pptx", SaveFormat.Pptx);
```

### **Command**

Sử dụng [CreateCommandEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createcommandeffect/) và cấu hình [Type](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/type/), [CommandString](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/commandstring/), và [ShapeTarget](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/shapetarget/). Đặt một file âm thanh WAV tên `sample.wav` trong thư mục làm việc. Ví dụ này nhúng nó bằng [AddAudioFrameEmbedded](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addaudioframeembedded/) và gán lệnh phát cho khung âm thanh.

Khung âm thanh vừa là mục tiêu của hiệu ứng vừa là mục tiêu của lệnh. Điều này kết nối yêu cầu phát với bản ghi nhúng; một chuỗi lệnh đơn độc không xác định đối tượng media nào sẽ được điều khiển. Hiệu ứng được cấu hình để bắt đầu khi nhấp chuột trong khi trình chiếu.

```csharp
using System.IO;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

using var audioStream = File.OpenRead("sample.wav");
var audioFrame = slide.Shapes.AddAudioFrameEmbedded(100, 100, 40, 40, audioStream);

var effect = slide.Timeline.MainSequence.AddEffect(audioFrame, EffectType.MediaPlay, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var command = factory.CreateCommandEffect();
command.Type = CommandEffectType.Call;
command.CommandString = "play";
command.ShapeTarget = audioFrame;

effect.Behaviors.Add(command);

presentation.Save("command.pptx", SaveFormat.Pptx);
```

Lưu sẽ lưu lệnh trong `command.pptx`; nó không phát bản ghi. Phát lại yêu cầu một trình chiếu hỗ trợ lệnh và mục tiêu media của nó.

## **Quản lý bộ sưu tập hành vi**

[IBehaviorCollection](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/) hỗ trợ [Add](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/add/), [Insert](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/insert/), [Remove](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/remove/), và [RemoveAt](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/removeat/). Ví dụ này mở `rotation.pptx`, thêm scaling, di chuyển nó trước rotation, và loại bỏ rotation. Việc loại bỏ và chèn lại cùng một đối tượng thay đổi vị trí lưu trữ của nó mà không tạo bản sao.

Chuỗi các chỉnh sửa thay đổi bộ sưu tập từ rotation–scale thành scale–rotation, rồi chỉ còn scale. Các chỉ mục tham chiếu đến bộ sưu tập hiện tại, vì vậy việc loại bỏ sử dụng chỉ mục mới của rotation sau khi đã sắp xếp lại. Việc liệt kê cuối cùng xác nhận hành vi nào sẽ được lưu.

```csharp
using System;
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("rotation.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var behaviors = effect.Behaviors;

IBehaviorFactory factory = new BehaviorFactory();
var scale = factory.CreateScaleEffect();
scale.To = new PointF(125, 125);
scale.Timing.Duration = 2f;

behaviors.Add(scale);

behaviors.Remove(scale);
behaviors.Insert(0, scale);
behaviors.RemoveAt(1);

foreach (var behavior in behaviors)
    Console.WriteLine(behavior.GetType().Name);

presentation.Save("collection-edited.pptx", SaveFormat.Pptx);
```

Kết quả là `ScaleEffect`: chỉ còn scaling. Thứ tự trong bộ sưu tập không tự động lên lịch các hành vi theo thứ tự. Chỉ xóa bộ sưu tập khi muốn thay thế tất cả các thao tác của nó.

## **Cấu hình thời gian hành vi**

[IBehavior.Timing](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/timing/) cung cấp [ITiming](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/), độc lập với [IEffect.Timing](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/timing/). Thời gian hiệu ứng lên lịch cho toàn bộ effect; thời gian hành vi mô tả một thao tác bên trong.

### **Đặt Duration, Delay, Repetition và Acceleration**

Mở `rotation.pptx` và đặt [Duration](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/duration/) và [TriggerDelayTime](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/triggerdelaytime/) tính bằng giây, sau đó cấu hình [RepeatCount](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatcount/). [Accelerate](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/accelerate/) và [Decelerate](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/decelerate/) là các phân số của thời lượng; tổng của chúng tối đa là 1.

Tệp đầu vào là tệp được tạo trong ví dụ rotation, nơi hành vi đầu tiên được biết là một rotation. Ví dụ này chỉ thay đổi thời gian của hành vi đó; góc 90 độ vẫn giữ nguyên. Giữ góc và thời gian riêng biệt giúp dễ dàng điều chỉnh tốc độ mà không cần xây dựng lại hoạt ảnh.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("rotation.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];

var rotation = (IRotationEffect)effect.Behaviors[0];
rotation.Timing.Duration = 2f;
rotation.Timing.TriggerDelayTime = 0.5f;
rotation.Timing.RepeatCount = 3f;
rotation.Timing.Accelerate = 0.2f;
rotation.Timing.Decelerate = 0.2f;

presentation.Save("timing.pptx", SaveFormat.Pptx);
```

Hành vi này có thời lượng hai giây, độ trễ nửa giây, và số lần lặp 3. 20 % đầu và cuối thời lượng được dùng cho acceleration và deceleration.

Các chính sách lặp khác bao gồm [RepeatDuration](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatduration/), [RepeatUntilEndSlide](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatuntilendslide/), và [RepeatUntilNextClick](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatuntilnextclick/); hãy chọn một chính sách thay vì bật đồng thời tất cả. [AutoReverse](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/autoreverse/) phát hoạt ảnh ngược lại sau lần chạy xuôi. Acceleration và deceleration chỉ áp dụng cho các thay đổi liên tục, không phải cho các gán rời rạc hay lệnh.

## **Xây dựng một Motion Path**

Sử dụng [CreateMotionEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createmotioneffect/) để tạo chuyển động. Các trường [From](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/from/), [To](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/to/), và [By](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/by/) mô tả tọa độ hoặc độ dịch dựa trên phần trăm. Để có một lộ trình có thể chỉnh sửa, tạo một [MotionPath](https://reference.aspose.com/slides/net/aspose.slides.animation/motionpath/) và gán nó cho [IMotionEffect.Path](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/path/). [IMotionPath](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/) lưu trữ các lệnh đường.

[MotionCommandPathType](https://reference.aspose.com/slides/net/aspose.slides.animation/motioncommandpathtype/) chọn loại thao tác:

| Command | Points | Meaning |
| --- | --- | --- |
| MoveTo | One | Đặt vị trí bắt đầu. |
| LineTo | One | Di chuyển theo đoạn thẳng tới điểm cuối. |
| CurveTo | Three | Theo một đường cong bậc ba được xác định bởi hai điểm điều khiển và một điểm cuối. |
| CloseLoop | None | Quay trở lại vị trí bắt đầu. |
| End | None | Kết thúc đường. |

[MotionPathPointsType](https://reference.aspose.com/slides/net/aspose.slides.animation/motionpathpointstype/) mô tả đặc điểm chỉnh sửa điểm, chẳng hạn như corner hoặc smooth. Nó không thay thế loại command. Sử dụng kiểu điểm curve cho ví dụ đường cong dưới đây, và kiểu corner cho các đoạn thẳng.

Các tọa độ đường được chuẩn hoá theo kích thước slide: một độ dịch X = 0.25 biểu thị một phần tư chiều rộng slide, không phải 0.25 điểm. Trục Y dương đi xuống. Các command absolute chỉ định vị trí trong hệ tọa độ đường; các command relative chỉ định độ dịch so với vị trí hiện tại. Điều này tách biệt với [Origin](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/origin/), chọn khung tham chiếu của đường, và [PathEditMode](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/patheditmode/), kiểm soát cách đường di chuyển khi hình di chuyển.

### **Tạo đường thẳng**

Tạo một hành vi chuyển động với điểm bắt đầu, một đoạn thẳng, và một command end. [IMotionPath.Add](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/add/) nhận loại command, các điểm của nó, kiểu điểm, và flag tọa độ relative.

Command bắt đầu thiết lập (0, 0), và đoạn thẳng kết thúc tại (0.25, 0), tạo độ dịch ngang bằng một phần tư chiều rộng slide. Command kết thúc không có điểm tọa độ. Khi đường đã được gán, việc thêm hành vi chuyển động vào effect sẽ kết nối lộ trình này với hình chữ nhật.

```csharp
using System;
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.PathRight, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var motion = factory.CreateMotionEffect();
motion.Origin = MotionOriginType.Layout;
motion.Timing.Duration = 2f;

var path = new MotionPath();
path.Add(MotionCommandPathType.MoveTo, new[] { new PointF(0, 0) }, MotionPathPointsType.Auto, false);
path.Add(MotionCommandPathType.LineTo, new[] { new PointF(0.25f, 0) }, MotionPathPointsType.Corner, false);
path.Add(MotionCommandPathType.End, Array.Empty<PointF>(), MotionPathPointsType.None, false);

motion.Path = path;
effect.Behaviors.Add(motion);

presentation.Save("motion.pptx", SaveFormat.Pptx);
```

`motion.pptx` chứa một hành vi chuyển động với ba command đường. Các ví dụ chỉnh sửa tệp sau đây sử dụng cấu trúc đã biết này.

### **So sánh tọa độ Absolute và Relative**

Hai đối tượng đường này mô tả cùng một lộ trình. Command absolute kết thúc tại (0.3, 0.1); command relative cộng thêm (0.1, 0.1) vào vị trí hiện tại, (0.2, 0).

Cả hai đường đều bắt đầu tại cùng một vị trí. Đối với đoạn line relative, cộng các offset X và Y vào vị trí hiện tại để nhận endpoint; đối với line absolute, đọc trực tiếp endpoint. Thay đổi flag mà không chuyển đổi tọa độ sẽ mô tả một lộ trình khác.

```csharp
using System.Drawing;
using Aspose.Slides.Animation;

var absolutePath = new MotionPath();
absolutePath.Add(MotionCommandPathType.MoveTo, new[] { new PointF(0.2f, 0) }, MotionPathPointsType.Auto, false);
absolutePath.Add(MotionCommandPathType.LineTo, new[] { new PointF(0.3f, 0.1f) }, MotionPathPointsType.Corner, false);

var relativePath = new MotionPath();
relativePath.Add(MotionCommandPathType.MoveTo, new[] { new PointF(0.2f, 0) }, MotionPathPointsType.Auto, false);
relativePath.Add(MotionCommandPathType.LineTo, new[] { new PointF(0.1f, 0.1f) }, MotionPathPointsType.Corner, true);
```

Gán bất kỳ đường nào cho một hành vi chuyển động để sử dụng trong bài thuyết trình. Đối số Boolean cuối cùng chọn tọa độ relative cho command đó.

<!-- visual-explanation:custom-animation:start -->
[![Các lộ trình tương đương bắt đầu tại .2,0 và kết thúc tại .3,.1, sử dụng either một endpoint absolute hoặc một offset relative .1,.1.](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*Both path commands end at (0.3, 0.1). The absolute command specifies that endpoint; the relative command adds (0.1, 0.1) to the current position (0.2, 0). The diagrams show path-coordinate arithmetic, not measured slide pixels.*
<!-- visual-explanation:custom-animation:end -->

### **Thay thế một Line bằng Curve**

Mở `motion.pptx` và thay thế command line bằng một đường cong bậc ba. Đầu tiên cung cấp hai điểm điều khiển, sau đó là điểm cuối.

Vị trí bắt đầu được cung cấp bởi command trước đó. Hai điểm đầu tiên định hình đường cong, trong khi điểm thứ ba là điểm đến; chúng không phải là ba điểm đích liên tiếp. Cập nhật đồng thời loại command, kiểu chỉnh sửa điểm, và mảng điểm giúp đoạn giữ tính nhất quán với hình học mới.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var motion = (IMotionEffect)effect.Behaviors[0];

var path = motion.Path;
path[1].CommandType = MotionCommandPathType.CurveTo;
path[1].PointsType = MotionPathPointsType.CurveSmooth;
path[1].Points = new[] { new PointF(0.1f, 0), new PointF(0.2f, 0.1f), new PointF(0.3f, 0.1f) };

presentation.Save("curve.pptx", SaveFormat.Pptx);
```

Đường trong `curve.pptx` vẫn có ba command; command ở giữa hiện giờ là một curve.

## **Kiểm tra và chỉnh sửa một Path đã lưu**

Mỗi [IMotionCmdPath](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/) cung cấp [Points](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/points/), [CommandType](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/commandtype/), [PointsType](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/pointstype/), và [IsRelative](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/isrelative/). Các ví dụ dưới đây sử dụng đường ba command đã biết trong `motion.pptx`. Đối với đầu vào tùy ý, hãy xác định effect mong muốn và kiểm tra loại command và số điểm trước khi chỉnh sửa theo chỉ mục.

### **Đọc Commands và Coordinates**

Đọc đường mà không thay đổi nó. Các command end và close-loop không cần điểm, vì vậy cho phép mảng điểm null.

Kết quả liệt kê mỗi command cùng với flag tọa độ relative trước khi liệt kê các điểm của nó. Điều này giúp bạn phân biệt một endpoint với một offset trước khi chỉnh sửa đường. Một curve sẽ liệt kê ba điểm, trong khi line thẳng trong tệp này chỉ liệt kê một điểm.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Animation;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var motion = (IMotionEffect)effect.Behaviors[0];

var path = motion.Path;
foreach (var segment in path)
{
    Console.WriteLine($"{segment.CommandType}, relative: {segment.IsRelative}");
    if (segment.Points != null)
        foreach (var point in segment.Points)
            Console.WriteLine($"X={point.X}, Y={point.Y}");
}
```

Danh sách chứa một điểm bắt đầu, một line absolute kết thúc tại (0.25, 0), và một command end.

### **Thay đổi một Endpoint**

Mở `motion.pptx` và thay thế mảng điểm của line để di chuyển endpoint của nó.

Trong tệp đầu vào, chỉ mục 0 là command bắt đầu và chỉ mục 1 là line. Thay thế điểm duy nhất của line thay đổi đích mà không thay đổi loại command, thời gian hoặc vị trí trong bộ sưu tập. Vì command sử dụng tọa độ absolute, cặp mới xác định một vị trí thay vì một offset được cộng thêm.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];

var motion = (IMotionEffect)effect.Behaviors[0];
motion.Path[1].Points = new[] { new PointF(0.4f, 0.1f) };

presentation.Save("motion-endpoint.pptx", SaveFormat.Pptx);
```

Line trong `motion-endpoint.pptx` kết thúc tại (0.4, 0.1); tệp gốc không thay đổi.

### **Thay thế một Segment**

Sử dụng [Insert](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/insert/) và [RemoveAt](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/removeat/) để thay thế line trong `motion.pptx`. Việc chèn dịch line cũ sang chỉ mục 2.

Điều này minh họa việc thay thế một đối tượng command thay vì chỉnh sửa tọa độ hiện có của nó. Sau khi chèn, bộ sưu tập tạm thời chứa command bắt đầu, line mới, line cũ, và command end. Xóa chỉ mục 2 loại bỏ line cũ và để lại lộ trình mới.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var motion = (IMotionEffect)effect.Behaviors[0];

var path = motion.Path;
path.Insert(1, MotionCommandPathType.LineTo, new[] { new PointF(0.2f, 0.1f) }, MotionPathPointsType.Corner, false);
path.RemoveAt(2);

presentation.Save("motion-edited.pptx", SaveFormat.Pptx);
```

Path đã lưu vẫn có ba command, với line mới kết thúc tại (0.2, 0.1) và command end ở cuối.

## **Sửa đổi và xác minh một Behavior hiện có**

Khi không biết chỉ mục của behavior, hãy chọn nó theo kiểu. Ví dụ này mở `rotation.pptx`, tìm [IRotationEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/), thay đổi góc, và kiểm tra giá trị đã lưu sau khi mở lại.

Kiểm tra kiểu cho phép vòng lặp bỏ qua các behavior không phải là rotation. Lần tải thứ hai đọc tệp đã lưu vào một đối tượng presentation riêng, vì vậy việc so sánh kiểm tra dữ liệu đã lưu thay vì giá trị còn trong bộ nhớ. Ví dụ này vẫn giả định effect đã biết là đầu tiên trong chuỗi chính; chọn behavior theo kiểu không đảm bảo tìm đúng effect trong một presentation tùy ý.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("rotation.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];

foreach (var behavior in effect.Behaviors)
{
    if (behavior is IRotationEffect rotation)
        rotation.By = 180f;
}

presentation.Save("rotation-edited.pptx", SaveFormat.Pptx);

using var reopened = new Presentation("rotation-edited.pptx");
var savedEffect = reopened.Slides[0].Timeline.MainSequence[0];

foreach (var behavior in savedEffect.Behaviors)
{
    if (behavior is IRotationEffect rotation)
        Console.WriteLine($"Rotation preserved: {Math.Abs(rotation.By - 180f) < 0.001f}");
}
```

Kết quả là `Rotation preserved: True`. Áp dụng cùng mẫu kiểm tra kiểu cho các behavior khác. Để kiểm tra toàn diện, so sánh hình mục tiêu, effect, loại và thứ tự behavior, thời gian, và các command đường. Sử dụng độ sai số số cho các giá trị floating‑point. Đối với một presentation có bố cục hoạt ảnh không xác định, xem [Read Shape Animations](/slides/vi/net/shape-animation/#read-shape-animations) để duyệt các chuỗi chính và tương tác.

## **Thứ tự Behavior, Preset và Playback**

Thứ tự trong [IBehaviorCollection](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/) là thứ tự lưu trữ của các thao tác trong một effect. Nó không phải là một playlist mà mỗi behavior tự động đợi behavior trước. Thời gian và effect bao bọc quyết định lịch trình. Các behavior có thể chồng lên nhau, và các thao tác trên cùng một thuộc tính có thể tương tác qua [Additive](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/additive/) và [Accumulate](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/accumulate/). Đừng chỉ dùng việc sắp xếp lại bộ sưu tập để lên lịch “di chuyển, sau đó xoay”; hãy dùng thời gian rõ ràng hoặc các effect riêng như mô tả trong [Shape Animation](/slides/vi/net/shape-animation/).

[Type](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/type/) và [Subtype](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/subtype/) của effect mô tả preset của nó. Chúng không phải là mô tả đầy đủ của một cây behavior đã chỉnh sửa. Chọn preset và subtype trước khi tùy chỉnh behavior: việc thay đổi preset có thể xây dựng lại bộ sưu tập và bỏ các thao tác tùy chỉnh của bạn. Ví dụ, chuyển một hiệu ứng Spin đã tùy chỉnh thành Fade có thể thay thế behavior quay bằng các behavior set và filter. Kiểm tra lại bộ sưu tập sau khi thay đổi preset hoặc subtype. Xóa các behavior preset cũng có thể loại bỏ các thao tác visibility hoặc initialization mà preset cần. Các ví dụ cố ý sử dụng các hình hiển thị và thay thế các behavior; chúng không xây dựng lại toàn bộ cài đặt của mỗi preset.

## **Tương thích định dạng**

Một cây behavior được bảo tồn không đảm bảo phát lại giống hệt trong mọi trình xem hoặc bộ render xuất. Kiểm tra dữ liệu đã lưu và đầu ra được render riêng biệt.

| Định dạng hoặc output | Điều cần kiểm tra |
| --- | --- |
| PPTX | Dùng làm định dạng chính cho các ví dụ này. Mở lại để xác minh cây behavior có thể chỉnh sửa, sau đó kiểm tra phát lại trong phiên bản PowerPoint mong muốn. |
| PPT | Định dạng nhị phân legacy có thể khác với PPTX. Thực hiện một chu kỳ lưu‑mở‑phát lại riêng và kiểm tra; không suy ra hỗ trợ mọi tổ hợp tùy chỉnh chỉ từ việc PPTX chạy thành công. |
| PDF, PNG, JPEG và các ảnh slide tĩnh khác | Chứa bản đại diện slide tĩnh, không phải timeline behavior có thể phát hoặc khung hình cuối cùng được đảm bảo. |
| [HTML5](/slides/vi/net/export-to-html5/) | Có thể phát các animation được hỗ trợ khi bật shape animation trong tùy chọn xuất. Kiểm tra các tổ hợp tùy chỉnh trong trình duyệt. |
| [Animated GIF](/slides/vi/net/convert-powerpoint-to-animated-gif/) | Lưu các khung đã render, không phải behavior có thể chỉnh sửa hay tương tác click‑triggered. Kiểm tra chuyển động thực tế đã render. |
| [Video](/slides/vi/net/convert-powerpoint-to-video/) | Render các khung animation và mã hóa thành video. Hỗ trợ bị giới hạn bởi [các animation và effect được hỗ trợ](/slides/vi/net/convert-powerpoint-to-video/#supported-animations-and-effects) của renderer; các command và sự kiện tương tác không trở thành một timeline có thể chỉnh sửa. |

## **FAQ**

**Tại sao hiệu ứng của tôi có các behavior trước khi tôi thêm bất kỳ cái nào?**

Tạo một hiệu ứng preset có thể tạo ra các thao tác nền của nó. Kiểm tra chúng trước khi quyết định mở rộng preset hoặc thay thế các behavior.

**Việc di chuyển một behavior lên đầu có làm nó chạy trước không?**

Không nhất thiết. Thứ tự trong bộ sưu tập không thay thế cho thời gian. Kiểm tra delay, duration và tương tác giữa các thao tác trên cùng một thuộc tính.

**Tại sao một command end không có điểm?**

Nó đánh dấu kết thúc đường và không cần tọa độ. Khi kiểm tra một đường đọc từ tệp, hãy kiểm tra mảng điểm null.

**Một vòng tròn lưu‑mở‑lưu thành công có đủ để xác nhận phát lại không?**

Không. Mở lại chỉ xác nhận việc bảo tồn các thuộc tính bạn đã kiểm tra. Hãy thử trình chiếu hoặc xuất animation riêng để xác nhận hành vi trực quan.