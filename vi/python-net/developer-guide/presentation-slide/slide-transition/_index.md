---
title: Quản lý chuyển đổi slide trong bài thuyết trình bằng Python
linktitle: Chuyển đổi Slide
type: docs
weight: 90
url: /vi/python-net/slide-transition/
keywords:
- chuyển đổi slide
- thêm chuyển đổi slide
- áp dụng chuyển đổi slide
- chuyển đổi slide nâng cao
- chuyển đổi morph
- kiểu chuyển đổi
- hiệu ứng chuyển đổi
- PowerPoint
- OpenDocument
- bài thuyết trình
- Python
- Aspose.Slides
description: "Áp dụng chuyển đổi slide, cấu hình tiến triển slide tự động, và tùy chỉnh Morph cùng các hiệu ứng chuyển đổi khác với Aspose.Slides cho Python qua .NET."
---
## **Tổng quan**

Chuyển đổi slide điều khiển cách các slide xuất hiện trong buổi chiếu. Với Aspose.Slides for Python via .NET, bạn có thể chọn hiệu ứng chuyển đổi cho mỗi slide, cấu hình việc tiến tới bằng cú nhấp chuột hoặc hẹn giờ, và điều chỉnh các tùy chọn riêng cho mỗi hiệu ứng. Bài viết này sử dụng các ví dụ Python để áp dụng chuyển đổi, đặt thời lượng chuyển đổi chính xác, quản lý thời gian slide, và tạo chuyển đổi Morph giữa hai slide. Các ví dụ cũng cho thấy cách lưu các cài đặt vào tệp PPTX.

## **Thêm chuyển đổi slide**

Để áp dụng một chuyển đổi, tải một bản trình chiếu bằng lớp [Presentation](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/) và truy cập thuộc tính [slide_show_transition](https://reference.aspose.com/slides/python-net/aspose.slides/slide/slide_show_transition/) của slide. Đặt [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) của nó thành một giá trị từ liệt kê [TransitionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/), sau đó lưu bản trình chiếu.

Ví dụ sau áp dụng chuyển đổi Circle cho slide đầu tiên và chuyển đổi Comb cho slide thứ hai. Sử dụng tệp `input.pptx` chứa ít nhất hai slide.

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    if len(presentation.slides) >= 2:
        presentation.slides[0].slide_show_transition.type = slides.slideshow.TransitionType.CIRCLE
        presentation.slides[1].slide_show_transition.type = slides.slideshow.TransitionType.COMB

        presentation.save("slide-transitions.pptx", slides.export.SaveFormat.PPTX)
    else:
        print("The input presentation must contain at least two slides.")
```

## **Chuyển đổi Wheel**

Thuộc tính [spokes](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/wheeltransition/spokes/) của [WheelTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/wheeltransition/) điều khiển số sector tia radial tiết lộ slide đích. Đặt [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) của slide thành WHEEL từ [TransitionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/) trước khi truy cập [value](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/value/) dưới dạng [WheelTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/wheeltransition/).

Ví dụ này tạo hai cặp slide giống hệt: một slide màu đen theo sau là slide có hình chữ nhật màu vàng. Các slide đích sử dụng số spoke là 1 và 8, với cùng một [speed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/speed/) và một [duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/) rõ ràng là 8.000 mili giây để dễ quan sát sự khác biệt.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide_width = presentation.slide_size.size.width
    slide_height = presentation.slide_size.size.height

    black_slide = presentation.slides[0]
    black_slide.shapes.clear()
    black_slide.background.type = slides.BackgroundType.OWN_BACKGROUND
    black_slide.background.fill_format.fill_type = slides.FillType.SOLID
    black_slide.background.fill_format.solid_fill_color.preset_color = slides.PresetColor.BLACK

    destination_slide = presentation.slides.add_clone(black_slide)
    rectangle = destination_slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 0, 0, slide_width, slide_height)
    rectangle.fill_format.fill_type = slides.FillType.SOLID
    rectangle.fill_format.solid_fill_color.preset_color = slides.PresetColor.GOLD
    rectangle.text_frame.text = "Wheel transition"

    presentation.slides.add_clone(black_slide)
    presentation.slides.add_clone(destination_slide)

    spoke_counts = [1, 8]
    for i, spoke_count in enumerate(spoke_counts):
        transition = presentation.slides[i * 2 + 1].slide_show_transition
        transition.type = slides.slideshow.TransitionType.WHEEL
        wheel_transition = transition.value
        wheel_transition.spokes = spoke_count
        transition.speed = slides.slideshow.TransitionSpeed.SLOW
        transition.duration = 8000

    presentation.save("wheel-transitions.pptx", slides.export.SaveFormat.PPTX)
```

Mở bản trình chiếu đầu ra trong PowerPoint và chạy chiếu slide. Tiến từ slide 1 tới slide 2, rồi từ slide 3 tới slide 4. Trong phát lại PowerPoint, số spoke 1 được xác nhận sẽ tiết lộ slide bằng một vòng quay đồng hồ; số 8 sẽ tiết lộ nó qua tám sector radial đồng thời. Nội dung và thời gian chuyển đổi của slide đích là giống nhau, do đó sự khác nhau chỉ nằm ở số sector hiển thị.

## **Đặt hướng Flythrough và Bounce**

Trên slide đích, đặt [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) thành [TransitionType.FLYTHROUGH](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/) trước khi truy cập [value](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/value/) dưới dạng [FlyThroughTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/flythroughtransition/). Kiểu đã chọn quyết định các cài đặt khả dụng. Đặt [direction](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/flythroughtransition/direction/) thành `IN` hoặc `OUT` từ [TransitionInOutDirectionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitioninoutdirectiontype/) để chọn hướng di chuyển. Bật [has_bounce](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/flythroughtransition/has_bounce/) để thêm hiệu ứng rebound cho chuyển động.

Ví dụ tạo một slide chứa hình chữ nhật và một slide chứa hình tròn, sau đó sao chép cặp này. Cả hai chuyển đổi đều sử dụng hướng inward và kéo dài hai giây. Chỉ slide thứ hai có bounce.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    source = presentation.slides[0]
    destination = presentation.slides.add_empty_slide(source.layout_slide)
    source.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 50, 100, 240, 150)
    destination.shapes.add_auto_shape(slides.ShapeType.ELLIPSE, 380, 200, 200, 200)

    presentation.slides.add_clone(source)
    destination_with_bounce = presentation.slides.add_clone(destination)

    for slide, has_bounce in ((destination, False), (destination_with_bounce, True)):
        transition = slide.slide_show_transition
        transition.type = slides.slideshow.TransitionType.FLYTHROUGH
        transition.duration = 2000

        flythrough = transition.value
        flythrough.direction = slides.slideshow.TransitionInOutDirectionType.IN
        flythrough.has_bounce = has_bounce

    presentation.save("flythrough.pptx", slides.export.SaveFormat.PPTX)
```

Mở `flythrough.pptx` trong PowerPoint và nhấn **F5** để bắt đầu chiếu slide. Tiến từ slide 1 tới slide 2 để xem chuyển động không có bounce, sau đó từ slide 3 tới slide 4 để xem có bounce. Ảnh tĩnh của slide chỉ hiển thị các hình dạng khi đứng yên.

![Side-by-side PowerPoint playback of the inward Flythrough transition without a bounce on the left and with a bounce on the right.](flythrough-bounce.gif)

## **Fade Through Black với chuyển đổi Reveal**

Đặt [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) của slide đích thành Reveal, sau đó đặt [through_black](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/revealtransition/through_black/) trên đối tượng [RevealTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/revealtransition/) được tạo ra. Ví dụ này tạo một slide nguồn màu xanh lam và một slide đích màu san hô, rồi sao chép cặp này. Cả hai cặp đều sử dụng cùng một chuyển đổi Reveal kéo dài hai giây. Chỉ cặp thứ hai thực hiện fade qua màu đen.

```python
import aspose.slides as slides


def style_slide(slide, background_color, label):
    slide.background.type = slides.BackgroundType.OWN_BACKGROUND
    slide.background.fill_format.fill_type = slides.FillType.SOLID
    slide.background.fill_format.solid_fill_color.preset_color = background_color

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 160, 180, 400, 130)
    shape.text_frame.text = label
    shape.text_frame.paragraphs[0].portions[0].portion_format.font_height = 44


with slides.Presentation() as presentation:
    source = presentation.slides[0]
    destination = presentation.slides.add_clone(source)
    style_slide(source, slides.PresetColor.TEAL, "Source")
    style_slide(destination, slides.PresetColor.CORAL, "Destination")
    presentation.slides.add_clone(source)
    presentation.slides.add_clone(destination)

    for index in (1, 3):
        transition = presentation.slides[index].slide_show_transition
        transition.type = slides.slideshow.TransitionType.REVEAL
        transition.speed = slides.slideshow.TransitionSpeed.SLOW
        transition.duration = 2000
        
        reveal = transition.value
        reveal.direction = slides.slideshow.TransitionLeftRightDirectionType.LEFT
        reveal.through_black = index == 3

    presentation.save("reveal-transitions.pptx", slides.export.SaveFormat.PPTX)
```

Mở `reveal-transitions.pptx` trong PowerPoint và bắt đầu chiếu slide. Tiến từ slide 1 tới slide 2 để thấy màu xanh lam chuyển trực tiếp sang màu san hô. Sau đó tiến từ slide 3 tới slide 4. Màn hình sẽ nhanh chóng tối gần đen trước khi slide san hô xuất hiện. Cả hai slide vẫn giữ màu nền gốc.

Các hàng dưới đây hiển thị các khung hình PowerPoint mỗi nửa giây. So sánh khung giữa trong mỗi hàng để thấy hiệu ứng của cài đặt.

![PowerPoint playback with through_black disabled (top) and enabled (bottom). Only the bottom row passes through near black.](reveal-through-black.png)

## **Thêm chuyển đổi slide nâng cao**

Bạn có thể cấu hình thời gian một slide ở lại màn hình và liệu một cú nhấp chuột có tiến tới slide tiếp theo hay không. Các thuộc tính sau điều khiển hành vi này:

- [advance_on_click](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_on_click/) cho phép người xem tiến tới bằng cách nhấp chuột.
- [advance_after](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_after/) kích hoạt tiến tới tự động.
- [advance_after_time](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_after_time/) chỉ định độ trễ trước khi tiến tới tự động, tính bằng mili giây.

Bật cả hai cách tiến tới bằng nhấp chuột và thời gian để người xem có thể tiến tới bằng cách nhấp hoặc chờ hẹn giờ. Để chỉ dùng hẹn giờ, đặt [advance_on_click](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_on_click/) thành `False`. Độ trễ kiểm soát thời điểm slide chiếu tiến tới; nó không xác định thời lượng của hiệu ứng chuyển đổi trực quan.

Ví dụ này gán các hiệu ứng khác nhau cho ba slide đầu tiên và bật tiến tới tự động sau 3, 5, và 7 giây tương ứng. Các slide cũng có thể được tiến tới bằng cú nhấp chuột. Sử dụng tệp `input.pptx` chứa ít nhất ba slide.

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    if len(presentation.slides) >= 3:
        first_transition = presentation.slides[0].slide_show_transition
        first_transition.type = slides.slideshow.TransitionType.CIRCLE
        first_transition.advance_on_click = True
        first_transition.advance_after = True
        first_transition.advance_after_time = 3000

        second_transition = presentation.slides[1].slide_show_transition
        second_transition.type = slides.slideshow.TransitionType.COMB
        second_transition.advance_on_click = True
        second_transition.advance_after = True
        second_transition.advance_after_time = 5000

        third_transition = presentation.slides[2].slide_show_transition
        third_transition.type = slides.slideshow.TransitionType.ZOOM
        third_transition.advance_on_click = True
        third_transition.advance_after = True
        third_transition.advance_after_time = 7000

        presentation.save("advanced-transitions.pptx", slides.export.SaveFormat.PPTX)
    else:
        print("The input presentation must contain at least three slides.")
```

Để kiểm tra xem tiến tới theo thời gian có được bật hay không, đọc [advance_after](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_after/). Một độ trễ được lưu không đồng nghĩa với việc timer đang hoạt động.

Ví dụ tiếp theo mở tệp đã lưu ở trên, báo cáo mỗi timer được bật, và tắt tiến tới tự động cho các slide có độ trễ lớn hơn hai giây. Nó bật nhấp chuột cho các slide đó và lưu lại cài đặt đã cập nhật.

```python
import aspose.slides as slides

with slides.Presentation("advanced-transitions.pptx") as presentation:
    for slide in presentation.slides:
        transition = slide.slide_show_transition

        if transition.advance_after:
            print(f"Slide {slide.slide_number}: advance after {transition.advance_after_time} ms.")

            if transition.advance_after_time > 2000:
                transition.advance_after = False
                transition.advance_on_click = True

    presentation.save("adjusted-transitions.pptx", slides.export.SaveFormat.PPTX)
```

## **Kiểm soát thời gian chuyển đổi một cách chính xác**

Sử dụng [duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/) để chỉ định độ dài chính xác của một hiệu ứng chuyển đổi tính bằng mili giây. Thuộc tính [slide_show_transition](https://reference.aspose.com/slides/python-net/aspose.slides/slide/slide_show_transition/) của slide cung cấp các cài đặt này qua [SlideShowTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/):

| Property | Purpose |
| --- | --- |
| [duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/) | Đặt thời lượng của chính hiệu ứng chuyển đổi, tính bằng mili giây. |
| [advance_after_time](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_after_time/) | Đặt độ trễ trước khi slide tự động tiến tới, tính bằng mili giây. Bật [advance_after](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/advance_after/) để kích hoạt timer này. |
| [speed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/speed/) | Chọn một hạng mục tốc độ định trước từ [TransitionSpeed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionspeed/): SLOW, MEDIUM hoặc FAST. Được sử dụng khi không có thời lượng cụ thể được chỉ định. |

[duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/) chỉ kiểm soát hiệu ứng chuyển đổi; nó không quyết định thời gian slide còn hiển thị. Cấu hình độ trễ tiến tới tự động riêng biệt. Khi không có thời lượng cụ thể, Aspose.Slides sẽ xác định thời lượng hiệu ứng dựa trên kiểu chuyển đổi và giá trị [speed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/speed/).

<!-- visual-explanation:slide-transition:start -->
[![Separate bars identify the 750-ms transition duration and 5,000-ms automatic advancement setting.](visual-slide-transition-1f705a740cf6.svg)](visual-slide-transition-1f705a740cf6.svg)

*The shared example gives each slide a 750-ms Fade transition and separately enables automatic advancement at 5,000 ms. Transition duration controls the effect; advancement controls when to leave the slide. These bars are schematic settings, not a measured combined timeline.*
<!-- visual-explanation:slide-transition:end -->

### **Áp dụng cùng một thời lượng cho mọi slide**

Để duy trì nhịp độ đồng nhất, áp dụng cùng một hiệu ứng và thời lượng chính xác cho mọi slide. Ví dụ này tải `input.pptx`, chọn Fade từ [TransitionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/), và đặt thời lượng mỗi chuyển đổi là 750 mili giây. Nó bật tiến tới tự động sau 5.000 mili giây và tắt tiến tới bằng nhấp chuột, sau đó lưu kết quả dưới dạng PPTX.

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    for slide in presentation.slides:
        transition = slide.slide_show_transition
        transition.type = slides.slideshow.TransitionType.FADE
        transition.duration = 750

        # Cấu hình tiến trình tự động riêng biệt với thời lượng hiệu ứng.
        transition.advance_after = True
        transition.advance_after_time = 5000
        transition.advance_on_click = False

    presentation.save("precise-transitions.pptx", slides.export.SaveFormat.PPTX)
```

### **Đặt thời lượng khác nhau cho từng slide**

Các slide khác nhau có thể dùng thời lượng hiệu ứng khác nhau. Ví dụ, dùng chuyển đổi ngắn cho slide tiêu đề và chuyển đổi dài hơn cho slide giới thiệu phần. Ví dụ này đặt 500 mili giây cho slide đầu tiên và 1.200 mili giây cho slide thứ hai. Sử dụng tệp `input.pptx` chứa ít nhất hai slide.

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    if len(presentation.slides) >= 2:
        first_transition = presentation.slides[0].slide_show_transition
        first_transition.type = slides.slideshow.TransitionType.FADE
        first_transition.duration = 500

        second_transition = presentation.slides[1].slide_show_transition
        second_transition.type = slides.slideshow.TransitionType.PUSH
        second_transition.duration = 1200

        presentation.save("individual-transition-durations.pptx", slides.export.SaveFormat.PPTX)
    else:
        print("The input presentation must contain at least two slides.")
```

### **Phối hợp chuyển đổi với đầu ra động**

Khi chuẩn bị một [animated GIF](/slides/vi/python-net/convert-powerpoint-to-animated-gif/), [HTML5 presentation](/slides/vi/python-net/export-to-html5/), hoặc [video](/slides/vi/python-net/convert-powerpoint-to-video/), đặt thời lượng chuyển đổi chính xác trước khi xuất để đồng bộ nhịp độ mong muốn. Ví dụ, dùng fade 600 mili giây giữa các cảnh, và điều chỉnh độ trễ tiến tới của mỗi slide riêng biệt để cho phép thời gian cho lời thuyết minh hoặc nội dung.

Đối với GIF và video, đồng bộ tốc độ khung hình đầu ra với thời lượng hiệu ứng: 600 mili giây tương đương 18 khung ở tốc độ 30 khung/giây. Trong HTML5, bật chuyển đổi động trong cài đặt xuất. Kiểm tra các hiệu ứng và tùy chọn thời gian được hỗ trợ của định dạng xuất đã chọn, và xem trước đầu ra để xác nhận sự đồng bộ.

### **Đọc thời lượng chuyển đổi hiện có**

Đọc [duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/) trước khi thay đổi chuyển đổi để xác định có giá trị cụ thể nào được lưu hay không. Giá trị `-1` nghĩa là không có thời lượng rõ ràng; giá trị không âm chỉ thời lượng đã lưu tính bằng mili giây. Giá trị chưa đặt không phải là thời lượng phát lại được tính toán: Aspose.Slides sử dụng kiểu chuyển đổi và [speed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/speed/) để xác định thời lượng đó. Đặt kiểu chuyển đổi có thể khởi tạo thời lượng, vì vậy hãy kiểm tra cài đặt gốc trước.

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    for slide in presentation.slides:
        transition = slide.slide_show_transition
        duration = transition.duration

        if duration >= 0:
            print(f"Slide {slide.slide_number}: stored transition duration is {duration} ms.")
        else:
            print(f"Slide {slide.slide_number}: no explicit duration; timing depends on {transition.type} and {transition.speed}.")
```

## **Chuyển đổi Morph**

Chuyển đổi Morph tạo hoạt ảnh cho các thay đổi giữa các đối tượng trên các slide liên tiếp. Để tạo hiệu ứng Morph đơn giản, sao chép một slide, di chuyển hoặc thay đổi kích thước một đối tượng trên bản sao, và áp dụng chuyển đổi Morph cho slide thứ hai. Điều này cho phép các đối tượng tương ứng chuyển động giữa trạng thái ban đầu và đã chỉnh sửa.

Ví dụ sau tạo một slide có hình chữ nhật chứa văn bản, sao chép slide, và thay đổi vị trí và kích thước của hình chữ nhật trên bản sao. Sau đó chọn Morph từ liệt kê [TransitionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/) cho slide thứ hai. Mở tệp đã lưu trong một trình xem hỗ trợ Morph để xem hiệu ứng trong buổi chiếu slide.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    first_slide = presentation.slides[0]
    rectangle = first_slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 400, 100)
    rectangle.text_frame.text = "Morph transition"

    second_slide = presentation.slides.add_clone(first_slide)
    moved_rectangle = second_slide.shapes[0]
    moved_rectangle.x += 100
    moved_rectangle.y += 50
    moved_rectangle.width -= 200
    moved_rectangle.height -= 10

    second_slide.slide_show_transition.type = slides.slideshow.TransitionType.MORPH

    presentation.save("morph-transition.pptx", slides.export.SaveFormat.PPTX)
```

## **Các loại Morph Transition**

Liệt kê [TransitionMorphType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionmorphtype/) quyết định cách Morph khớp và hoạt ảnh nội dung:

- [BY_OBJECT](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionmorphtype/) xử lý mỗi hình dạng như một đối tượng toàn bộ.
- [BY_WORD](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionmorphtype/) hoạt ảnh văn bản bằng cách khớp các từ khi có thể.
- [BY_CHAR](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionmorphtype/) hoạt ảnh văn bản bằng cách khớp các ký tự khi có thể.

Đặt [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) của chuyển đổi thành Morph trước khi truy cập [value](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/value/). Giá trị sau đó cung cấp đối tượng [MorphTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/morphtransition/), trong đó thuộc tính [morph_type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/morphtransition/morph_type/) chọn chế độ khớp.

Ví dụ này mở bản trình chiếu được tạo trong phần trước và cấu hình slide thứ hai sử dụng hoạt ảnh Morph dựa trên từ.

```python
import aspose.slides as slides

with slides.Presentation("morph-transition.pptx") as presentation:
    if len(presentation.slides) >= 2:
        transition = presentation.slides[1].slide_show_transition
        transition.type = slides.slideshow.TransitionType.MORPH
        morph_transition = transition.value

        if isinstance(morph_transition, slides.slideshow.MorphTransition):
            morph_transition.morph_type = slides.slideshow.TransitionMorphType.BY_WORD
            presentation.save("morph-by-word.pptx", slides.export.SaveFormat.PPTX)
        else:
            print("Morph transition options are unavailable.")
    else:
        print("The input presentation must contain at least two slides.")
```

## **Đặt hiệu ứng chuyển đổi**

Một số chuyển đổi cung cấp các tùy chọn bổ sung, chẳng hạn như hướng hoặc liệu hiệu ứng có bắt đầu từ màn hình đen hay không. Các tùy chọn khả dụng phụ thuộc vào [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) của chuyển đổi đã chọn. Đặt kiểu trước, sau đó sử dụng đối tượng chuyển đổi thích hợp từ [value](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/value/).

Ví dụ sau áp dụng chuyển đổi Cut cho slide đầu tiên của `input.pptx`. Nó đặt [from_black](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/optionalblacktransition/from_black/) qua [OptionalBlackTransition](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/optionalblacktransition/) để chuyển đổi bắt đầu từ màn hình đen.

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    transition = presentation.slides[0].slide_show_transition
    transition.type = slides.slideshow.TransitionType.CUT
    cut_transition = transition.value

    if isinstance(cut_transition, slides.slideshow.OptionalBlackTransition):
        cut_transition.from_black = True
        presentation.save("cut-from-black.pptx", slides.export.SaveFormat.PPTX)
    else:
        print("Cut transition options are unavailable.")
```

## **Câu hỏi thường gặp**

**Tôi có thể kiểm soát tốc độ phát lại của một chuyển đổi slide không?**

Có. Ưu tiên sử dụng [duration](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/duration/) khi bạn cần thời lượng hiệu ứng chính xác tính bằng mili giây. Dùng [speed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/speed/) khi một hạng mục [TransitionSpeed](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionspeed/) định trước—SLOW, MEDIUM hoặc FAST—đủ và không cần đặt thời lượng cụ thể. Các cài đặt này kiểm soát hiệu ứng chuyển đổi một cách độc lập với độ trễ tiến tới tự động.

**Tôi có thể gắn âm thanh vào một chuyển đổi và lặp lại nó không?**

Có. Gán âm thanh nhúng cho [sound](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/sound/), đặt [sound_mode](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/sound_mode/) thành START_SOUND từ liệt kê [TransitionSoundMode](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitionsoundmode/), và bật [sound_loop](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/sound_loop/). Âm thanh sẽ lặp lại cho đến sự kiện âm thanh tiếp theo trong buổi chiếu.

**Cách nhanh nhất để áp dụng cùng một chuyển đổi cho mọi slide là gì?**

Duyệt qua bộ sưu tập [slides](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/slides/) của bản trình chiếu và đặt [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) của mỗi slide thành cùng một giá trị. Đặt bất kỳ tùy chọn thời gian và hiệu ứng nào trong cùng một vòng lặp để duy trì hành vi nhất quán trên mọi slide.

**Làm sao kiểm tra chuyển đổi nào đang được đặt trên một slide?**

Đọc thuộc tính [type](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/slideshowtransition/type/) từ [slide_show_transition](https://reference.aspose.com/slides/python-net/aspose.slides/slide/slide_show_transition/) của slide. Nó sẽ trả về một giá trị từ liệt kê [TransitionType](https://reference.aspose.com/slides/python-net/aspose.slides.slideshow/transitiontype/); NONE có nghĩa là không có hiệu ứng chuyển đổi nào được áp dụng.