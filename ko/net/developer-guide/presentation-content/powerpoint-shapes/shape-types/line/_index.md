---
title: .NET에서 프레젠테이션에 선 모양 추가
linktitle: 선
type: docs
weight: 50
url: /ko/net/line/
aliases:
  - /ko/net/Line/
keywords:
- 선
- 선 만들기
- 선 추가
- 일반 선
- 선 구성
- 선 사용자 지정
- 대시 스타일
- 화살표 머리
- PowerPoint
- 프레젠테이션
- .NET
- C#
- Aspose.Slides
description: "Aspose.Slides for .NET을 사용하여 C#에서 PowerPoint 슬라이드에 수평선과 화살표를 추가합니다. 선 너비, 대시 패턴, 색상 및 화살표 머리를 사용자 지정할 수 있습니다."
---
## **개요**

Aspose.Slides for .NET을 사용하면 PowerPoint 슬라이드에 선을 그릴 수 있고 C#에서 서식을 지정할 수 있습니다. 아래 예제는 동일한 수평선을 사용하여 위치와 길이를 설정하는 방법과 스트로크 및 화살표 머리 모양이 외관을 어떻게 바꾸는지 보여줍니다.

## **일반 선 만들기**

첫 번째 슬라이드에 선을 그리려면 [AddAutoShape](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addautoshape/)와 [ShapeType.Line](https://reference.aspose.com/slides/net/aspose.slides/shapetype/)를 사용합니다. 선은 왼쪽 가장자리에서 50포인트, 위쪽에서 150포인트 떨어진 위치에서 시작합니다. 너비가 300포인트이고 높이가 0이면 오른쪽으로 수평으로 확장됩니다.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);

presentation.Save("PlainLine.pptx", SaveFormat.Pptx);
```

## **화살표 모양 선 만들기**

선의 스타일을 지정하고 끝점을 독립적으로 설정하려면 [LineFormat](https://reference.aspose.com/slides/net/aspose.slides/shape/lineformat/)를 사용합니다. 이 예제에서는 짧은 타원이 왼쪽 끝을 표시하고 긴 삼각형 화살표 머리가 오른쪽을 가리킵니다. 적색 계열 스트로크는 10포인트 두께이며, 두 개의 얇은 선 사이에 굵은 선이 있고 반복되는 대시-점 패턴이 있습니다.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var arrow = slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);
var lineFormat = arrow.LineFormat;

lineFormat.Style = LineStyle.ThickBetweenThin;
lineFormat.Width = 10;
lineFormat.DashStyle = LineDashStyle.DashDot;
lineFormat.FillFormat.FillType = FillType.Solid;
lineFormat.FillFormat.SolidFillColor.Color = Color.Maroon;

lineFormat.BeginArrowheadStyle = LineArrowheadStyle.Oval;
lineFormat.BeginArrowheadLength = LineArrowheadLength.Short;
lineFormat.EndArrowheadStyle = LineArrowheadStyle.Triangle;
lineFormat.EndArrowheadLength = LineArrowheadLength.Long;

presentation.Save("ArrowLine.pptx", SaveFormat.Pptx);
```

## **화살표 머리 두께 비교**

[Width](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/width/)은 선의 두께를 포인트 단위로 설정합니다. 각 끝에서 화살표 머리 스타일은 모양을 결정하고, 길이는 선을 따라 크기를 설정하며, 너비는 선을 가로질러 크기를 설정합니다. [BeginArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/beginarrowheadwidth/)와 [EndArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/endarrowheadwidth/)은 각각 [LineArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/linearrowheadwidth/)에서 미리 정의된 상대 크기인 `Narrow`, `Medium`, 또는 `Wide`를 사용합니다. 형식 지정하려는 각 끝에 표시되는 화살표 머리 스타일을 선택하십시오. `None`을 사용하면 해당 끝에서 너비 설정이 보이지 않게 됩니다.

이 예제는 중간 길이의 삼각형 화살표 머리를 가진 6포인트 선 4개를 그립니다. 오직 화살표 머리의 두께만 변경됩니다. 마지막 선은 좁은 시작 화살표 머리와 넓은 끝 화살표 머리를 결합합니다.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var narrow = LineArrowheadWidth.Narrow;
var medium = LineArrowheadWidth.Medium;
var wide = LineArrowheadWidth.Wide;
var widths = new[] { (narrow, narrow), (medium, medium), (wide, wide), (narrow, wide) };

var y = 60;
foreach (var (startWidth, endWidth) in widths)
{
    var line = slide.Shapes.AddAutoShape(ShapeType.Line, 50, y, 300, 0);
    var format = line.LineFormat;
    format.Width = 6;
    format.BeginArrowheadStyle = format.EndArrowheadStyle = LineArrowheadStyle.Triangle;
    format.BeginArrowheadLength = format.EndArrowheadLength = LineArrowheadLength.Medium;
    format.BeginArrowheadWidth = startWidth;
    format.EndArrowheadWidth = endWidth;
    y += 50;
}

presentation.Save("ArrowheadWidths.pptx", SaveFormat.Pptx);
```

위에서 아래로, PowerPoint는 두 개의 좁은 화살표 머리, 두 개의 중간 화살표 머리, 두 개의 넓은 화살표 머리, 그리고 좁은 왼쪽 화살표 머리와 넓은 오른쪽 화살표 머리를 표시합니다.

![시작 및 끝 화살표 머리 두께가 다른 동일 두께의 네 개 수평선](arrowhead-widths.png)

## **자주 묻는 질문**

**라인이 이동할 때 도형에 계속 붙어 있게 하려면 어떻게 해야 하나요?**  
라인을 [Connector](https://reference.aspose.com/slides/net/aspose.slides/connector/)와 [그 끝점을 도형에 연결](/slides/ko/net/connector/)을 사용합니다. 일반 선은 도형이 이동해도 제자리에 유지됩니다.

**PowerPoint에서 선이 테마 설정을 상속할 때 표시되는 선 서식을 어떻게 읽을 수 있나요?**  
다음의 [유효 속성](/slides/ko/net/shape-effective-properties/)을 읽습니다. [ILineFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilineformateffectivedata/) 은 해결된 스트로크 설정을 제공하고, [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilinefillformateffectivedata/) 은 해결된 채우기 설정을 제공합니다.

**사용자가 선을 이동하거나 크기를 조정하지 못하도록 할 수 있나요?**  
예. [AutoShapeLock](https://reference.aspose.com/slides/net/aspose.slides/autoshape/autoshapelock/)을 사용하여 [이동, 크기 조정 또는 두 가지 모두를 잠그](/slides/ko/net/applying-protection-to-presentation/)합니다.