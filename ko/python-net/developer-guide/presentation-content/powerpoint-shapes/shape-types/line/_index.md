---
title: Python에서 프레젠테이션에 선 모양 추가
linktitle: 선
type: docs
weight: 50
url: /ko/python-net/line/
keywords:
- 선
- 선 만들기
- 선 추가
- 일반 선
- 선 구성
- 선 맞춤 설정
- 대시 스타일
- 화살표 머리
- PowerPoint
- 프레젠테이션
- Python
- Aspose.Slides
description: "Aspose.Slides for Python via .NET를 사용하여 Python에서 PowerPoint 슬라이드에 가로선과 화살표를 추가합니다. 선 너비, 대시 패턴, 색상 및 화살표 머리를 사용자 정의합니다."
---
## **Overview**

Aspose.Slides for Python via .NET를 사용하면 PowerPoint 슬라이드에 선을 그리고 Python에서 형식을 지정할 수 있습니다. 아래 예제는 동일한 가로선을 사용하여 위치와 길이가 어떻게 설정되는지, 그리고 스트로크와 화살표 머리 모양이 모양을 어떻게 바꾸는지 보여줍니다.

## **Create a Plain Line**

[add_auto_shape](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_auto_shape/)와 [ShapeType.LINE](https://reference.aspose.com/slides/python-net/aspose.slides/shapetype/)을 사용하여 첫 번째 슬라이드에 선을 그립니다. 선은 왼쪽 가장자리에서 50포인트, 위쪽에서 150포인트 떨어진 위치에서 시작합니다. 폭 300포인트와 높이 0을 설정하면 오른쪽으로 가로로 뻗습니다.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", slides.export.SaveFormat.PPTX)
```

## **Create an Arrow-Shaped Line**

[line_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/line_format/)을 사용하여 선을 스타일링하고 끝점을 독립적으로 설정합니다. 이 예에서는 짧은 타원이 왼쪽 끝을 표시하고 긴 삼각형 화살표 머리가 오른쪽을 가리킵니다. 마룬 색 스트로크는 10포인트 두께이며, 두 얇은 줄 사이에 굵은 줄이 있고 점선‑대시 패턴이 반복됩니다.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    arrow = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)
    line_format = arrow.line_format

    line_format.style = slides.LineStyle.THICK_BETWEEN_THIN
    line_format.width = 10
    line_format.dash_style = slides.LineDashStyle.DASH_DOT
    line_format.fill_format.fill_type = slides.FillType.SOLID
    line_format.fill_format.solid_fill_color.color = "Maroon"

    line_format.begin_arrowhead_style = slides.LineArrowheadStyle.OVAL
    line_format.begin_arrowhead_length = slides.LineArrowheadLength.SHORT
    line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
    line_format.end_arrowhead_length = slides.LineArrowheadLength.LONG

    presentation.save("ArrowLine.pptx", slides.export.SaveFormat.PPTX)
```

## **Compare Arrowhead Widths**

[width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/width/)은 선의 두께를 포인트 단위로 설정합니다. 각 끝에서는 화살표 머리 스타일이 형태를 결정하고, length는 선을 따라 길이를, width는 선을 가로질러 크기를 설정합니다. [begin_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/begin_arrowhead_width/)와 [end_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/end_arrowhead_width/)는 각각 [LineArrowheadWidth](https://reference.aspose.com/slides/python-net/aspose.slides/linearrowheadwidth/)에서 `NARROW`, `MEDIUM`, `WIDE` 중 사전 정의된 상대 크기를 사용합니다. 각 끝에서 포맷하려는 눈에 보이는 화살표 머리 스타일을 선택하십시오. `NONE`을 사용하면 해당 끝에서 너비 설정이 보이지 않게 됩니다.

이 예제는 중간 길이 삼각형 화살표 머리를 가진 6포인트 선 네 개를 그립니다. 화살표 머리 너비만 변경됩니다. 마지막 선은 좁은 시작 화살표 머리와 넓은 끝 화살표 머리를 결합합니다.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    narrow = slides.LineArrowheadWidth.NARROW
    medium = slides.LineArrowheadWidth.MEDIUM
    wide = slides.LineArrowheadWidth.WIDE
    widths = [(narrow, narrow), (medium, medium), (wide, wide), (narrow, wide)]

    y = 60
    for start_width, end_width in widths:
        line = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, y, 300, 0)
        line_format = line.line_format
        line_format.width = 6
        line_format.begin_arrowhead_style = line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
        line_format.begin_arrowhead_length = line_format.end_arrowhead_length = slides.LineArrowheadLength.MEDIUM
        line_format.begin_arrowhead_width = start_width
        line_format.end_arrowhead_width = end_width
        y += 50

    presentation.save("ArrowheadWidths.pptx", slides.export.SaveFormat.PPTX)
```

![두께가 동일하고 시작 및 끝 화살표 머리 너비가 다른 네 개의 가로선](arrowhead-widths.png)

## **FAQ**

**라인을 이동할 때 도형에 계속 연결되게 하려면 어떻게 해야 하나요?**

[Connector](https://reference.aspose.com/slides/python-net/aspose.slides/connector/)와 [그 끝점을 도형에 연결](/slides/ko/python-net/connector/)을 사용합니다. 일반 선은 도형이 이동해도 제자리에 유지됩니다.

**라인이 테마 설정을 상속받을 때 PowerPoint가 표시하는 라인 서식을 어떻게 읽을 수 있나요?**

[유효 속성](/slides/ko/python-net/shape-effective-properties/)을 읽습니다. [ILineFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilineformateffectivedata/)는 해결된 스트로크 설정을 제공하고, [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilinefillformateffectivedata/)는 해결된 채우기 설정을 제공합니다.

**사용자가 라인을 이동하거나 크기 조정하지 못하게 할 수 있나요?**

예. [auto_shape_lock](https://reference.aspose.com/slides/python-net/aspose.slides/autoshape/auto_shape_lock/)를 사용하여 [이동, 크기 조정 또는 모두 잠금](/slides/ko/python-net/applying-protection-to-presentation/)합니다.