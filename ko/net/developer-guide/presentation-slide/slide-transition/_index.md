---
title: .NET에서 프레젠테이션의 슬라이드 전환 관리
linktitle: 슬라이드 전환
type: docs
weight: 90
url: /ko/net/slide-transition/
keywords:
- 슬라이드 전환
- 슬라이드 전환 추가
- 슬라이드 전환 적용
- 고급 슬라이드 전환
- Morph 전환
- 전환 유형
- 전환 효과
- PowerPoint
- OpenDocument
- 프레젠테이션
- .NET
- C#
- Aspose.Slides
description: "Aspose.Slides for .NET을 사용하여 슬라이드 전환을 적용하고 자동 슬라이드 진행을 구성하며 Morph 및 기타 전환 효과를 사용자 지정합니다."
---
## **개요**

슬라이드 전환은 슬라이드쇼 중 슬라이드가 나타나는 방식을 제어합니다. Aspose.Slides for .NET을 사용하면 각 슬라이드에 전환 효과를 선택하고 마우스 클릭 또는 타이머에 의해 진행을 구성하며 효과에 따라 특정 옵션을 조정할 수 있습니다. 이 문서에서는 C# 예제를 사용하여 전환을 적용하고, 정확한 전환 지속 시간을 설정하고, 슬라이드 타이밍을 관리하며, 두 슬라이드 간에 Morph 전환을 만드는 방법을 설명합니다. 예제에서는 설정을 PPTX 파일에 저장하는 방법도 보여줍니다.

## **슬라이드 전환 추가**

전환을 적용하려면 [Presentation](https://reference.aspose.com/slides/net/aspose.slides/presentation/) 클래스로 프레젠테이션을 로드하고 슬라이드의 [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/) 속성에 접근합니다. 해당 속성의 [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/)을 [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) 열거형 값 중 하나로 설정한 뒤 프레젠테이션을 저장합니다.

다음 예제는 첫 번째 슬라이드에 Circle 전환을, 두 번째 슬라이드에 Comb 전환을 적용합니다. 최소 두 개의 슬라이드가 있는 `input.pptx` 파일을 사용하십시오.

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

## **Wheel 전환**

[IWheelTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/)의 [Spokes](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/spokes/) 속성은 대상 슬라이드를 표시하는 방사형 섹터 수를 제어합니다. 전환 [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/)을 [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/)에서 Wheel로 설정한 뒤 [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/)를 [IWheelTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/)로 접근합니다.

이 예제는 두 개의 동일한 슬라이드 쌍을 만듭니다: 검은색 슬라이드와 금색 사각형이 있는 슬라이드. 대상 슬라이드는 각각 1과 8개의 스포크 수를 사용하며, 동일한 [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/)과 8,000밀리초의 명시적 [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/)을 지정하여 차이를 쉽게 관찰할 수 있게 합니다.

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

출력 프레젠테이션을 PowerPoint에서 열고 슬라이드쇼를 실행합니다. 슬라이드 1에서 2로, 그 다음 슬라이드 3에서 4로 진행합니다. PowerPoint 재생 시 스포크 수가 1인 경우 시계 방향으로 한 번 스윕하여 슬라이드가 표시되고, 8인 경우 동시에 8개의 방사형 섹터를 통해 표시됩니다. 대상 콘텐츠와 전환 타이밍은 동일하므로 차이는 표시 섹터 수에 있습니다.

## **Flythrough 방향 및 Bounce 설정**

대상 슬라이드에서 전환 [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/)을 `TransitionType.Flythrough`로 설정한 뒤 [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/)를 [IFlyThroughTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/)로 접근합니다. 선택된 유형에 따라 사용할 수 있는 설정이 결정됩니다. [Direction](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/direction/)을 `In` 또는 `Out` 중 하나로 설정하려면 [TransitionInOutDirectionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitioninoutdirectiontype/)를 사용합니다. [HasBounce](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/hasbounce/)을 활성화하면 이동에 바운스가 추가됩니다.

예제는 사각형이 있는 슬라이드와 원이 있는 슬라이드를 만든 뒤 쌍을 복제합니다. 두 전환 모두 내부 방향을 사용하고 2초 지속되며, 두 번째만 바운스가 적용됩니다.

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

`flythrough.pptx`를 PowerPoint에서 열고 **F5**를 눌러 슬라이드쇼를 시작합니다. 슬라이드 1에서 2로 진행하면 바운스 없이 움직임을 확인하고, 슬라이드 3에서 4로 진행하면 바운스가 적용된 움직임을 확인합니다. 정적 슬라이드 이미지에는 정지된 형태만 표시됩니다.

![Side-by-side PowerPoint playback of the inward Flythrough transition without a bounce on the left and with a bounce on the right.](flythrough-bounce.gif)

## **Reveal 전환을 사용한 검은색을 통한 페이드**

대상 슬라이드의 전환 유형을 Reveal로 설정한 뒤 [IRevealTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/irevealtransition/)을 사용하여 [ThroughBlack](https://reference.aspose.com/slides/net/aspose.slides.slideshow/irevealtransition/throughblack/)을 지정합니다. 예제는 청록색 원본 슬라이드와 산호색 대상 슬라이드를 만든 뒤 두 슬라이드를 복제하여 페이드가 비활성화된 경우와 활성화된 경우의 동일한 2초 전환을 비교할 수 있게 합니다.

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

PowerPoint 슬라이드쇼에서 슬라이드 1에서 2로 진행하면 청록색이 바로 산호색으로 페이드됩니다. 슬라이드 3에서 4로 진행하면 화면이 잠시 거의 검은색으로 어두워진 뒤 산호색 슬라이드가 나타납니다. 두 슬라이드 모두 원래 배경 색을 유지합니다.

아래 행은 0.5초 간격으로 캡처한 PowerPoint 프레임을 보여줍니다. 각 행의 중간 프레임을 비교하여 설정 효과를 확인하십시오.

![PowerPoint playback with ThroughBlack disabled (top) and enabled (bottom). Only the bottom row passes through near black.](reveal-through-black.png)

## **고급 슬라이드 전환 추가**

슬라이드가 화면에 머무는 시간과 마우스 클릭으로 슬라이드쇼를 진행할지 여부를 구성할 수 있습니다. 다음 속성이 해당 동작을 제어합니다:

- [AdvanceOnClick](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceonclick/)은 사용자가 마우스를 클릭하여 진행할 수 있게 합니다.
- [AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/)는 자동 진행을 활성화합니다.
- [AdvanceAfterTime](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceaftertime/)은 자동 진행 전에 지연 시간을 밀리초 단위로 지정합니다.

클릭과 타이머 진행을 모두 활성화하면 사용자는 클릭하거나 타이머를 기다려 진행할 수 있습니다. 타이머만 사용하려면 [AdvanceOnClick](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceonclick/)을 `false`로 설정합니다. 지연 시간은 슬라이드쇼가 진행되는 시점을 제어하며, 시각적 전환 효과의 지속 시간을 설정하지는 않습니다.

이 예제는 첫 번째 세 슬라이드에 서로 다른 효과를 할당하고 각각 3초, 5초, 7초 후 자동 진행을 활성화합니다. 마우스 클릭으로도 슬라이드를 진행할 수 있습니다. 최소 세 개의 슬라이드가 있는 `input.pptx` 파일을 사용하십시오.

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

타이머 진행이 활성화되었는지 확인하려면 [AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/)를 읽습니다. 저장된 지연만으로는 타이머가 활성화되었는지 알 수 없습니다.

다음 예제는 위에서 저장한 파일을 열어 각 활성화된 타이머를 보고, 지연 시간이 2초 이상인 슬라이드의 자동 진행을 비활성화합니다. 해당 슬라이드에 대해 클릭 진행을 활성화하고 업데이트된 설정을 저장합니다.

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

## **전환 타이밍 정확하게 제어**

[Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/)을 사용하여 전환 효과의 정확한 길이를 밀리초 단위로 지정합니다. 슬라이드의 [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/) 속성은 [ISlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/)을 통해 이러한 설정에 접근할 수 있게 합니다.

| Property | Purpose |
| --- | --- |
| [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) | 전환 효과 자체의 지속 시간을 밀리초 단위로 설정합니다. |
| [AdvanceAfterTime](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/advanceaftertime/) | 슬라이드가 자동으로 진행되기 전의 지연 시간을 밀리초 단위로 설정합니다. 이 타이머를 활성화하려면 [AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/)를 활성화하십시오. |
| [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) | [TransitionSpeed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionspeed/) 열거형의 사전 정의 속도 카테고리(Slow, Medium, Fast) 중 하나를 선택합니다. 정확한 지속 시간이 지정되지 않은 경우에 사용됩니다. |

[Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/)은 전환 효과만 제어하며 슬라이드가 화면에 머무는 시간을 결정하지 않습니다. 자동 진행 지연은 별도로 구성하십시오. 명시적 지속 시간이 없을 경우 Aspose.Slides는 전환 유형과 [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) 값을 기반으로 효과 지속 시간을 결정합니다.

### **모든 슬라이드에 동일한 지속 시간 적용**

일관된 템포를 위해 모든 슬라이드에 동일한 효과와 정확한 지속 시간을 적용합니다. 이 예제는 `input.pptx`를 로드하고 [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/)에서 Fade를 선택한 뒤 각 전환에 750밀리초의 지속 시간을 부여합니다. 또한 자동 진행을 5,000밀리초 후에 활성화하고 마우스 클릭 진행을 비활성화한 뒤 결과를 PPTX로 저장합니다.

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

    // 효과 지속 시간과 무관하게 자동 진행을 구성합니다.
    transition.AdvanceAfter = true;
    transition.AdvanceAfterTime = 5000;
    transition.AdvanceOnClick = false;
}

presentation.Save("precise-transitions.pptx", SaveFormat.Pptx);
```

### **개별 슬라이드에 서로 다른 지속 시간 설정**

슬라이드마다 서로 다른 효과 지속 시간을 사용할 수 있습니다. 예를 들어 제목 슬라이드에는 짧은 전환을, 섹션 소개 슬라이드에는 더 긴 전환을 사용할 수 있습니다. 이 예제는 첫 번째 슬라이드에 500밀리초, 두 번째 슬라이드에 1,200밀리초를 설정합니다. 최소 두 개의 슬라이드가 있는 `input.pptx` 파일을 사용하십시오.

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

### **애니메이션 출력과 전환 동기화**

[animated GIF](/slides/ko/net/convert-powerpoint-to-animated-gif/), [HTML5 presentation](/slides/ko/net/export-to-html5/) 또는 [video](/slides/ko/net/convert-powerpoint-to-video/)를 준비할 때 내보내기 전에 정확한 전환 지속 시간을 설정하여 의도한 템포와 일치시킵니다. 예를 들어 장면 사이에 600밀리초 페이드를 사용하고, 각 슬라이드의 자동 진행 지연을 별도로 조정하여 내레이션이나 콘텐츠에 충분한 시간을 확보합니다.

GIF와 비디오의 경우 효과 지속 시간에 맞춰 프레임 레이트를 조정합니다: 600밀리초는 초당 30프레임 기준 18프레임에 해당합니다. HTML5에서는 내보내기 설정에서 애니메이션 전환을 활성화하십시오. 선택한 내보내기 형식이 지원하는 효과와 타이밍 옵션을 확인하고, 출력물을 미리 보기하여 동기화를 검증하십시오.

### **기존 전환 지속 시간 읽기**

전환을 수정하기 전에 [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/)을 읽어 명시적 값이 저장되어 있는지 확인합니다. `-1` 값은 명시적 지속 시간이 없음을 의미하고, 0 이상 값은 밀리초 단위의 저장된 지속 시간을 나타냅니다. 이 값은 계산된 재생 지속 시간이 아니며, Aspose.Slides는 전환 유형과 [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/)을 사용해 그 기간을 결정합니다. 전환 유형을 설정하면 지속 시간이 초기화될 수 있으므로 원래 설정을 먼저 검사하십시오.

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

## **Morph 전환**

Morph 전환은 연속된 슬라이드 간 객체 변경을 애니메이션화합니다. 간단한 Morph 효과를 만들려면 슬라이드를 복제하고 복제본에서 객체를 이동하거나 크기를 조정한 뒤 두 번째 슬라이드에 Morph 전환을 적용합니다. 이렇게 하면 원본과 수정된 상태 사이를 애니메이션화하는 전환이 생성됩니다.

다음 예제는 텍스트 사각형이 있는 슬라이드를 만들고, 슬라이드를 복제한 뒤 복제본에서 사각형의 위치와 크기를 변경합니다. 그런 다음 두 번째 슬라이드의 [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) 열거형에서 Morph를 선택합니다. Morph를 지원하는 프레젠테이션 뷰어에서 저장된 파일을 열어 슬라이드쇼 중 효과를 확인하십시오.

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

## **Morph 전환 유형**

[TransitionMorphType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) 열거형은 Morph가 콘텐츠를 매칭하고 애니메이션화하는 방식을 제어합니다:

- [ByObject](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/)은 각 도형을 하나의 전체 객체로 처리합니다.
- [ByWord](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/)은 가능한 경우 단어별로 텍스트를 매칭하여 애니메이션합니다.
- [ByChar](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/)은 가능한 경우 문자별로 텍스트를 매칭하여 애니메이션합니다.

전환 [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/)을 Morph로 설정한 뒤 [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/)에 접근합니다. 이 값은 [IMorphTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/imorphtransition/) 인터페이스를 제공하며, 해당 인터페이스의 [MorphType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/imorphtransition/morphtype/) 속성을 사용해 매칭 모드를 선택합니다.

이 예제는 앞 섹션에서 만든 프레젠테이션을 열고 두 번째 슬라이드를 단어 기반 Morph 애니메이션으로 구성합니다.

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

*Morph는 가능한 경우 전체 도형, 단어 또는 문자 단위로 매칭할 수 있습니다. 이 상자는 움직임이 아니라 매칭 단위를 나타냅니다. 예제는 두 번째 슬라이드에서 ByWord를 선택합니다.*
<!-- visual-explanation:slide-transition:end -->

## **전환 효과 설정**

일부 전환은 방향이나 효과가 검은 화면에서 시작되는지 여부와 같은 추가 옵션을 제공합니다. 사용 가능한 옵션은 선택한 전환 [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/)에 따라 다릅니다. 먼저 유형을 설정한 뒤 해당 [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/)에서 적절한 인터페이스를 사용합니다.

다음 예제는 `input.pptx`의 첫 번째 슬라이드에 Cut 전환을 적용합니다. [IOptionalBlackTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/ioptionalblacktransition/)을 통해 [FromBlack](https://reference.aspose.com/slides/net/aspose.slides.slideshow/ioptionalblacktransition/fromblack/)을 설정하여 전환이 검은 화면에서 시작되도록 합니다.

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

## **FAQ**

**슬라이드 전환 재생 속도를 제어할 수 있나요?**

예. 밀리초 단위의 정확한 효과 지속 시간이 필요하면 [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/)을 우선 사용하십시오. 사전 정의된 [TransitionSpeed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionspeed/) 카테고리(Slow, Medium, Fast)만으로 충분하고 명시적 지속 시간이 설정되지 않은 경우에는 [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/)을 사용합니다. 이러한 설정은 자동 진행 지연과는 독립적으로 전환 효과를 제어합니다.

**전환에 오디오를 연결하고 반복 재생하도록 할 수 있나요?**

예. [Sound](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/sound/)에 삽입된 오디오를 할당하고, [TransitionSoundMode](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionsoundmode/) 열거형에서 `StartSound`를 선택하여 [SoundMode](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/soundmode/)에 지정하며, [SoundLoop](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/soundloop/)을 활성화합니다. 오디오는 슬라이드쇼의 다음 사운드 이벤트가 발생할 때까지 반복됩니다.

**모든 슬라이드에 동일한 전환을 적용하는 가장 빠른 방법은?**

프레젠테이션의 [Slides](https://reference.aspose.com/slides/net/aspose.slides/presentation/slides/) 컬렉션을 순회하면서 각 슬라이드의 전환 [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/)을 동일한 값으로 설정합니다. 동일한 루프 내에서 타이밍 및 효과 옵션도 설정하면 슬라이드 전반에 걸쳐 동작이 일관됩니다.

**현재 슬라이드에 설정된 전환을 확인하려면 어떻게 해야 하나요?**

슬라이드의 [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/)에서 [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) 속성을 읽습니다. 반환값은 [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) 열거형의 값이며, None이면 전환 효과가 적용되지 않았음을 의미합니다.