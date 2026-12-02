---
title: Quản lý chuyển đổi slide trong các bài thuyết trình bằng .NET
linktitle: Chuyển đổi Slide
type: docs
weight: 90
url: /vi/net/slide-transition/
keywords:
- chuyển đổi slide
- thêm chuyển đổi slide
- áp dụng chuyển đổi slide
- chuyển đổi slide nâng cao
- chuyển đổi morph
- loại chuyển đổi
- hiệu ứng chuyển đổi
- PowerPoint
- OpenDocument
- bài thuyết trình
- .NET
- C#
- Aspose.Slides
description: "Áp dụng chuyển đổi slide, cấu hình tiến trình slide tự động và tùy chỉnh Morph cùng các hiệu ứng chuyển đổi khác với Aspose.Slides cho .NET."
---
## **Tổng quan**

Các chuyển đổi slide điều khiển cách các slide xuất hiện trong buổi trình chiếu. Với Aspose.Slides for .NET, bạn có thể chọn hiệu ứng chuyển đổi cho mỗi slide, cấu hình việc tiến tới bằng cú nhấp chuột hoặc bộ hẹn giờ, và điều chỉnh các tùy chọn riêng cho mỗi hiệu ứng. Bài viết này sử dụng các ví dụ C# để áp dụng chuyển đổi, đặt thời lượng chuyển đổi chính xác, quản lý thời gian slide, và tạo chuyển đổi Morph giữa hai slide. Các ví dụ cũng cho thấy cách lưu cài đặt vào tệp PPTX.

## **Thêm Chuyển Đổi Slide**

Để áp dụng một chuyển đổi, tải một bài thuyết trình bằng lớp [Presentation](https://reference.aspose.com/slides/net/aspose.slides/presentation/) và truy cập thuộc tính [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/) của slide. Đặt [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) của nó thành một giá trị từ liệt kê [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/), sau đó lưu bài thuyết trình.

Ví dụ sau áp dụng chuyển đổi Circle cho slide đầu tiên và chuyển đổi Comb cho slide thứ hai. Sử dụng tệp `input.pptx` có ít nhất hai slide.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");

if (presentation.Slides.Count >= 2)
{
    presentation.Slides[0].SlideShowTransition.Type = TransitionType.Circle;
    presentation.Slides[1].SlideShowTransition.Type = TransitionType.Comb;

    presentation.Save("slide-transitions.pptx", SaveFormat.Pptx);
}
else
{
    Console.WriteLine("The input presentation must contain at least two slides.");
}
```

## **Chuyển Đổi Wheel**

Thuộc tính [Spokes](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/spokes/) của [IWheelTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/) kiểm soát số sector tia radial sẽ hiển thị slide đích. Đặt [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) của slide thành Wheel từ [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) trước khi truy cập [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/) dưới dạng [IWheelTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/).

Ví dụ này tạo hai cặp slide giống hệt nhau: một slide đen theo sau là một slide có hình chữ nhật màu vàng. Các slide đích dùng số spoke là 1 và 8, với cùng một [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) và một [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) là 8.000 mili giây để dễ quan sát sự khác biệt.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation();
var slideWidth = presentation.SlideSize.Size.Width;
var slideHeight = presentation.SlideSize.Size.Height;

var blackSlide = presentation.Slides[0];
blackSlide.Shapes.Clear();
blackSlide.Background.Type = BackgroundType.OwnBackground;
blackSlide.Background.FillFormat.FillType = FillType.Solid;
blackSlide.Background.FillFormat.SolidFillColor.Color = Color.Black;

var destinationSlide = presentation.Slides.AddClone(blackSlide);
var rectangle = destinationSlide.Shapes.AddAutoShape(ShapeType.Rectangle, 0, 0, slideWidth, slideHeight);
rectangle.FillFormat.FillType = FillType.Solid;
rectangle.FillFormat.SolidFillColor.Color = Color.Gold;
rectangle.TextFrame.Text = "Wheel transition";

presentation.Slides.AddClone(blackSlide);
presentation.Slides.AddClone(destinationSlide);

var spokeCounts = new uint[] { 1, 8 };
for (var i = 0; i < spokeCounts.Length; i++)
{
    var transition = presentation.Slides[i * 2 + 1].SlideShowTransition;
    transition.Type = TransitionType.Wheel;
    var wheelTransition = (IWheelTransition)transition.Value;
    wheelTransition.Spokes = spokeCounts[i];
    transition.Speed = TransitionSpeed.Slow;
    transition.Duration = 8000;
}

presentation.Save("wheel-transitions.pptx", SaveFormat.Pptx);
```

Mở bản trình bày kết quả trong PowerPoint và chạy buổi trình chiếu. Tiến từ slide 1 sang slide 2, rồi từ slide 3 sang slide 4. Trong chế độ phát lại của PowerPoint, số spoke được xác thực là 1 sẽ hiển thị slide bằng một vòng quay theo chiều kim đồng hồ; số 8 sẽ hiển thị slide qua tám sector radial đồng thời. Nội dung và thời gian chuyển đổi của các slide đích là giống nhau, vì vậy sự khác biệt duy nhất là số sector hiển thị.

## **Đặt Hướng Flythrough và Bounce**

Trên slide đích, đặt [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) thành `TransitionType.Flythrough` trước khi truy cập [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/) dưới dạng [IFlyThroughTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/). Kiểu đã chọn sẽ quyết định các cài đặt nào khả dụng. Đặt [Direction](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/direction/) thành `In` hoặc `Out` từ [TransitionInOutDirectionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitioninoutdirectiontype/) để chọn hướng di chuyển. Bật [HasBounce](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/hasbounce/) để thêm độ nảy cho chuyển động.

Ví dụ tạo một slide có hình chữ nhật và một slide có hình tròn, sau đó sao chép cặp này. Cả hai chuyển đổi đều dùng hướng vào và kéo dài hai giây. Chỉ slide thứ hai có bounce.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation();

var source = presentation.Slides[0];
var destination = presentation.Slides.AddEmptySlide(source.LayoutSlide);
source.Shapes.AddAutoShape(ShapeType.Rectangle, 50, 100, 240, 150);
destination.Shapes.AddAutoShape(ShapeType.Ellipse, 380, 200, 200, 200);

presentation.Slides.AddClone(source);
var destinationWithBounce = presentation.Slides.AddClone(destination);

foreach (var slide in new[] { destination, destinationWithBounce })
{
    var transition = slide.SlideShowTransition;
    transition.Type = TransitionType.Flythrough;
    transition.Duration = 2000;
    
    var flythrough = (IFlyThroughTransition)transition.Value;
    flythrough.Direction = TransitionInOutDirectionType.In;
    flythrough.HasBounce = slide == destinationWithBounce;
}

presentation.Save("flythrough.pptx", SaveFormat.Pptx);
```

Mở `flythrough.pptx` trong PowerPoint và nhấn **F5** để bắt đầu buổi trình chiếu. Tiến từ slide 1 sang slide 2 để xem chuyển động không có bounce, rồi từ slide 3 sang slide 4 để xem có bounce. Hình ảnh tĩnh của slide chỉ hiển thị các hình dạng ở trạng thái nghỉ.

![Side-by-side PowerPoint playback of the inward Flythrough transition without a bounce on the left and with a bounce on the right.](flythrough-bounce.gif)

## **Fade Through Black với Chuyển Đổi Reveal**

Đặt loại chuyển đổi của slide đích thành Reveal, sau đó dùng [IRevealTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/irevealtransition/) để đặt [ThroughBlack](https://reference.aspose.com/slides/net/aspose.slides.slideshow/irevealtransition/throughblack/). Ví dụ tạo một slide nguồn màu xanh ngọc và một slide đích màu san hô, sau đó sao chép cả hai để bạn có thể so sánh cùng một chuyển đổi hai giây với chế độ mờ đen bật và tắt.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation();

var source = presentation.Slides[0];
var destination = presentation.Slides.AddClone(source);
StyleSlide(source, Color.Teal, "Source");
StyleSlide(destination, Color.Coral, "Destination");
presentation.Slides.AddClone(source);
presentation.Slides.AddClone(destination);

foreach (var index in new[] { 1, 3 })
{
    var transition = presentation.Slides[index].SlideShowTransition;
    transition.Type = TransitionType.Reveal;
    transition.Speed = TransitionSpeed.Slow;
    transition.Duration = 2000;

    var reveal = (IRevealTransition)transition.Value;
    reveal.Direction = TransitionLeftRightDirectionType.Left;
    reveal.ThroughBlack = index == 3;
}

presentation.Save("reveal-transitions.pptx", SaveFormat.Pptx);

void StyleSlide(ISlide slide, Color background, string label)
{
    slide.Background.Type = BackgroundType.OwnBackground;
    slide.Background.FillFormat.FillType = FillType.Solid;
    slide.Background.FillFormat.SolidFillColor.Color = background;

    var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 160, 180, 400, 130);
    shape.TextFrame.Text = label;
    shape.TextFrame.Paragraphs[0].Portions[0].PortionFormat.FontHeight = 44;
}
```

Trong buổi trình chiếu PowerPoint, tiến từ slide 1 sang slide 2. Màu xanh ngọc mờ dần vào màu san hô. Sau đó tiến từ slide 3 sang slide 4. Màn hình sẽ tạm thời tối xuống gần màu đen trước khi slide san hô xuất hiện. Cả hai slide đều giữ màu nền gốc của chúng.

Các hàng dưới đây hiển thị các khung hình từ PowerPoint mỗi nửa giây. So sánh khung hình giữa mỗi hàng để thấy hiệu ứng của cài đặt.

![PowerPoint playback with ThroughBlack disabled (top) and enabled (bottom). Only the bottom row passes through near black.](reveal-through-black.png)

## **Thêm Chuyển Đổi Slide Nâng Cao**

Bạn có thể cấu hình thời gian một slide ở trên màn hình và liệu một cú nhấp chuột có tiến tới buổi trình chiếu hay không. Các thuộc tính sau kiểm soát hành vi này:

- [AdvanceOnClick](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceonclick/) cho phép người xem tiến tới bằng cách nhấp chuột.
- [AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/) bật tiến tới tự động.
- [AdvanceAfterTime](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceaftertime/) xác định độ trễ trước khi tiến tới tự động, tính bằng mili giây.

Bật cả tiến tới bằng cú nhấp và bằng bộ hẹn giờ để cho phép người xem chuyển sang bằng một cú nhấp hoặc chờ timer. Để chỉ dùng timer, đặt [AdvanceOnClick](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceonclick/) thành `false`. Độ trễ kiểm soát thời điểm buổi trình chiếu tiến tới; nó không xác định thời lượng của hiệu ứng chuyển đổi trực quan.

Ví dụ này gán các hiệu ứng khác nhau cho ba slide đầu tiên và bật tiến tới tự động sau 3, 5 và 7 giây tương ứng. Các slide cũng có thể được tiến tới bằng cú nhấp chuột. Sử dụng tệp `input.pptx` có ít nhất ba slide.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");

if (presentation.Slides.Count >= 3)
{
    var firstTransition = presentation.Slides[0].SlideShowTransition;
    firstTransition.Type = TransitionType.Circle;
    firstTransition.AdvanceOnClick = true;
    firstTransition.AdvanceAfter = true;
    firstTransition.AdvanceAfterTime = 3000;

    var secondTransition = presentation.Slides[1].SlideShowTransition;
    secondTransition.Type = TransitionType.Comb;
    secondTransition.AdvanceOnClick = true;
    secondTransition.AdvanceAfter = true;
    secondTransition.AdvanceAfterTime = 5000;

    var thirdTransition = presentation.Slides[2].SlideShowTransition;
    thirdTransition.Type = TransitionType.Zoom;
    thirdTransition.AdvanceOnClick = true;
    thirdTransition.AdvanceAfter = true;
    thirdTransition.AdvanceAfterTime = 7000;

    presentation.Save("advanced-transitions.pptx", SaveFormat.Pptx);
}
else
{
    Console.WriteLine("The input presentation must contain at least three slides.");
}
```

Để kiểm tra xem tiến tới bằng timer có được bật hay không, đọc [AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/). Một độ trễ được lưu không đồng nghĩa với việc timer đang hoạt động.

Ví dụ tiếp theo mở tệp đã lưu ở trên, báo cáo mỗi timer được bật, và tắt tiến tới tự động cho các slide có độ trễ lớn hơn hai giây. Nó bật cú nhấp chuột cho các slide đó và lưu các cài đặt đã cập nhật.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("advanced-transitions.pptx");

foreach (var slide in presentation.Slides)
{
    var transition = slide.SlideShowTransition;

    if (transition.AdvanceAfter)
    {
        Console.WriteLine($"Slide {slide.SlideNumber}: advance after {transition.AdvanceAfterTime} ms.");

        if (transition.AdvanceAfterTime > 2000)
        {
            transition.AdvanceAfter = false;
            transition.AdvanceOnClick = true;
        }
    }
}

presentation.Save("adjusted-transitions.pptx", SaveFormat.Pptx);
```

## **Kiểm Soát Thời Gian Chuyển Đổi Một Cách Chính Xác**

Sử dụng [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) để chỉ định độ dài chính xác của một hiệu ứng chuyển đổi tính bằng mili giây. Thuộc tính [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/) của slide cung cấp các cài đặt này qua [ISlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/):

| Property | Purpose |
| --- | --- |
| [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) | Đặt thời lượng của chính hiệu ứng chuyển đổi, tính bằng mili giây. |
| [AdvanceAfterTime](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/advanceaftertime/) | Đặt độ trễ trước khi slide tự động tiến tới, tính bằng mili giây. Bật [AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/) để kích hoạt timer này. |
| [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) | Chọn một danh mục tốc độ được định nghĩa sẵn từ [TransitionSpeed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionspeed/): Slow, Medium hoặc Fast. Nó được dùng khi không có thời lượng chính xác được chỉ định. |

[Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) chỉ điều khiển hiệu ứng chuyển đổi; nó không xác định thời gian slide còn hiển thị. Cấu hình độ trễ tiến tới tự động riêng biệt. Khi không có thời lượng cụ thể, Aspose.Slides sẽ xác định thời lượng hiệu ứng dựa trên loại chuyển đổi và giá trị [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/).

### **Áp Dụng Cùng Một Thời Lượng Cho Mọi Slide**

Để duy trì tốc độ đồng đều, áp dụng cùng một hiệu ứng và thời lượng chính xác cho mọi slide. Ví dụ này tải `input.pptx`, chọn Fade từ [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/), và đặt thời lượng mỗi chuyển đổi là 750 mili giây. Nó cũng bật tiến tới tự động sau 5.000 mili giây và tắt tiến tới bằng cú nhấp chuột, sau đó lưu kết quả dưới dạng PPTX.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");

foreach (var slide in presentation.Slides)
{
    var transition = slide.SlideShowTransition;
    transition.Type = TransitionType.Fade;
    transition.Duration = 750;

    // Cấu hình tiến trình tự động độc lập với thời lượng hiệu ứng.
    transition.AdvanceAfter = true;
    transition.AdvanceAfterTime = 5000;
    transition.AdvanceOnClick = false;
}

presentation.Save("precise-transitions.pptx", SaveFormat.Pptx);
```

### **Đặt Thời Lượng Khác Nhau Cho Các Slide Riêng Lẻ**

Các slide khác nhau có thể dùng thời lượng hiệu ứng khác nhau. Ví dụ, dùng chuyển đổi nhanh cho slide tiêu đề và chuyển đổi lâu hơn cho phần giới thiệu chương. Ví dụ này đặt 500 mili giây cho slide đầu tiên và 1.200 mili giây cho slide thứ hai. Sử dụng tệp `input.pptx` có ít nhất hai slide.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");

if (presentation.Slides.Count >= 2)
{
    var firstTransition = presentation.Slides[0].SlideShowTransition;
    firstTransition.Type = TransitionType.Fade;
    firstTransition.Duration = 500;

    var secondTransition = presentation.Slides[1].SlideShowTransition;
    secondTransition.Type = TransitionType.Push;
    secondTransition.Duration = 1200;

    presentation.Save("individual-transition-durations.pptx", SaveFormat.Pptx);
}
else
{
    Console.WriteLine("The input presentation must contain at least two slides.");
}
```

### **Phối Hợp Chuyển Đổi Với Đầu Ra Được Hoạt Họa**

Khi chuẩn bị một [animated GIF](/slides/vi/net/convert-powerpoint-to-animated-gif/), [HTML5 presentation](/slides/vi/net/export-to-html5/) hoặc [video](/slides/vi/net/convert-powerpoint-to-video/), đặt thời lượng chuyển đổi chính xác trước khi xuất để khớp nhịp độ mong muốn. Ví dụ, dùng fade 600 mili giây giữa các cảnh, và điều chỉnh mỗi độ trễ tiến tới slide riêng biệt để cho phép thời gian cho lời thuyết minh hoặc nội dung.

Đối với GIF và video, phối hợp tốc độ khung hình đầu ra với thời lượng hiệu ứng: 600 mili giây tương đương 18 khung hình ở 30 khung hình mỗi giây. Trong HTML5, bật chuyển đổi hoạt hình trong cài đặt xuất. Kiểm tra các hiệu ứng và tùy chọn thời gian được hỗ trợ bởi định dạng xuất đã chọn, và xem trước đầu ra để xác nhận đồng bộ.

### **Đọc Thời Lượng Chuyển Đổi Đã Tồn Tại**

Đọc [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) trước khi sửa đổi chuyển đổi để xác định liệu đã có giá trị rõ ràng được lưu hay chưa. Giá trị `-1` có nghĩa là không có thời lượng rõ ràng; một giá trị không âm chỉ thời lượng đã lưu tính bằng mili giây. Giá trị chưa đặt không phải là thời lượng phát lại được tính toán: Aspose.Slides sử dụng loại chuyển đổi và [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) để xác định thời lượng đó. Đặt một loại chuyển đổi có thể khởi tạo thời lượng, vì vậy hãy kiểm tra các cài đặt gốc trước.

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("input.pptx");

foreach (var slide in presentation.Slides)
{
    var transition = slide.SlideShowTransition;
    var duration = transition.Duration;

    if (duration >= 0)
    {
        Console.WriteLine($"Slide {slide.SlideNumber}: stored transition duration is {duration} ms.");
    }
    else
    {
        Console.WriteLine($"Slide {slide.SlideNumber}: no explicit duration; timing depends on {transition.Type} and {transition.Speed}.");
    }
}
```

## **Chuyển Đổi Morph**

Chuyển đổi Morph hoạt ảnh các thay đổi giữa các đối tượng trên các slide liên tiếp. Để tạo một hiệu ứng Morph đơn giản, sao chép một slide, di chuyển hoặc thay đổi kích thước một đối tượng trên bản sao, và áp dụng chuyển đổi Morph cho slide thứ hai. Điều này cung cấp cho các đối tượng tương ứng để hoạt ảnh giữa trạng thái gốc và đã thay đổi.

Ví dụ sau tạo một slide có hình chữ nhật chứa văn bản, sao chép slide, và thay đổi vị trí và kích thước của hình chữ nhật trên bản sao. Sau đó chọn Morph từ liệt kê [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) cho slide thứ hai. Mở tệp đã lưu trong một trình xem hỗ trợ Morph để thấy hiệu ứng trong buổi trình chiếu.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation();

var firstSlide = presentation.Slides[0];
var rectangle = firstSlide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 400, 100);
rectangle.TextFrame.Text = "Morph transition";

var secondSlide = presentation.Slides.AddClone(firstSlide);
var movedRectangle = secondSlide.Shapes[0];
movedRectangle.X += 100;
movedRectangle.Y += 50;
movedRectangle.Width -= 200;
movedRectangle.Height -= 10;

secondSlide.SlideShowTransition.Type = TransitionType.Morph;

presentation.Save("morph-transition.pptx", SaveFormat.Pptx);
```

## **Các Loại Morph Transition**

Liệt kê [TransitionMorphType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) quyết định cách Morph khớp và hoạt ảnh nội dung:

- [ByObject](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) coi mỗi hình dạng như một đối tượng toàn bộ.
- [ByWord](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) hoạt ảnh văn bản bằng cách khớp các từ khi có thể.
- [ByChar](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) hoạt ảnh văn bản bằng cách khớp các ký tự khi có thể.

Đặt [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) thành Morph trước khi truy cập [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/). Giá trị sau đó cung cấp giao diện [IMorphTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/imorphtransition/), thuộc tính [MorphType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/imorphtransition/morphtype/) của nó chọn chế độ khớp.

Ví dụ này mở bài thuyết trình đã tạo ở phần trước và cấu hình slide thứ hai để sử dụng hoạt ảnh Morph dựa trên từ.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("morph-transition.pptx");

if (presentation.Slides.Count >= 2)
{
    var transition = presentation.Slides[1].SlideShowTransition;
    transition.Type = TransitionType.Morph;

    if (transition.Value is IMorphTransition morphTransition)
    {
        morphTransition.MorphType = TransitionMorphType.ByWord;
        presentation.Save("morph-by-word.pptx", SaveFormat.Pptx);
    }
    else
    {
        Console.WriteLine("Morph transition options are unavailable.");
    }
}
else
{
    Console.WriteLine("The input presentation must contain at least two slides.");
}
```

<!-- visual-explanation:slide-transition:start -->
[![Morph matching units shown as a whole shape, individual words, and individual characters.](visual-slide-transition-76bdbee41cb7.svg)](visual-slide-transition-76bdbee41cb7.svg)

*Morph có thể khớp toàn bộ hình dạng, từ hoặc ký tự khi có thể. Những hình vuông này xác định các đơn vị khớp thay vì chuyển động quan sát được. Ví dụ chọn ByWord trên slide thứ hai.*
<!-- visual-explanation:slide-transition:end -->

## **Đặt Các Hiệu Ứng Chuyển Đổi**

Một số chuyển đổi cung cấp các tùy chọn bổ sung, chẳng hạn hướng hoặc việc hiệu ứng bắt đầu từ màn hình đen. Các tùy chọn khả dụng phụ thuộc vào [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) đã chọn. Đặt loại trước, sau đó sử dụng giao diện thích hợp từ [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/).

Ví dụ sau áp dụng chuyển đổi Cut cho slide đầu tiên của `input.pptx`. Nó đặt [FromBlack](https://reference.aspose.com/slides/net/aspose.slides.slideshow/ioptionalblacktransition/fromblack/) qua [IOptionalBlackTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/ioptionalblacktransition/) để chuyển đổi bắt đầu từ màn hình đen.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");
var transition = presentation.Slides[0].SlideShowTransition;
transition.Type = TransitionType.Cut;

if (transition.Value is IOptionalBlackTransition cutTransition)
{
    cutTransition.FromBlack = true;
    presentation.Save("cut-from-black.pptx", SaveFormat.Pptx);
}
else
{
    Console.WriteLine("Cut transition options are unavailable.");
}
```

## **Câu Hỏi Thường Gặp**

**Tôi có thể kiểm soát tốc độ phát lại của một chuyển đổi slide không?**

Có. Ưu tiên sử dụng [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) khi bạn cần thời lượng hiệu ứng chính xác tính bằng mili giây. Dùng [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) khi một danh mục [TransitionSpeed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionspeed/) đã định sẵn—Slow, Medium hoặc Fast—đủ và không có thời lượng cụ thể được đặt. Các cài đặt này kiểm soát hiệu ứng chuyển đổi độc lập với độ trễ tiến tới tự động.

**Tôi có thể gắn âm thanh vào một chuyển đổi và lặp lại nó không?**

Có. Gán âm thanh nhúng cho [Sound](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/sound/), đặt [SoundMode](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/soundmode/) thành StartSound từ liệt kê [TransitionSoundMode](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionsoundmode/), và bật [SoundLoop](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/soundloop/). Âm thanh sẽ lặp lại cho đến sự kiện âm thanh tiếp theo trong buổi trình chiếu.

**Cách nhanh nhất để áp dụng cùng một chuyển đổi cho mọi slide là gì?**

Duyệt qua bộ sưu tập [Slides](https://reference.aspose.com/slides/net/aspose.slides/presentation/slides/) của bài thuyết trình và đặt [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) của mỗi slide thành cùng một giá trị. Đặt bất kỳ cài đặt thời gian và hiệu ứng nào trong cùng một vòng lặp để giữ hành vi nhất quán giữa các slide.

**Làm sao kiểm tra chuyển đổi nào hiện đang được đặt trên một slide?**

Đọc thuộc tính [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) từ [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/) của slide. Nó trả về một giá trị từ liệt kê [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/); None có nghĩa là không có hiệu ứng chuyển đổi nào được áp dụng.