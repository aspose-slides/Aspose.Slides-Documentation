---
title: Java에서 프레젠테이션에 선 도형 추가
linktitle: 선
type: docs
weight: 50
url: /ko/java/line/
aliases:
  - /ko/java/Line/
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
- Java
- Aspose.Slides
description: "Java용 Aspose.Slides를 사용하여 PowerPoint 슬라이드에 수평선과 화살표를 추가합니다. 선 두께, 대시 패턴, 색상 및 화살표 머리를 사용자 지정하세요."
---
## **개요**

Aspose.Slides for Java는 Java에서 PowerPoint 슬라이드에 선을 그리고 형식화할 수 있게 해줍니다. 아래 예제는 동일한 수평선을 사용하여 위치와 길이를 설정하는 방법 및 선의 스트로크와 화살표 머리 모양이 외관을 어떻게 바꾸는지 보여줍니다.

## **단순 선 만들기**

[addAutoShape](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-)을 [ShapeType.Line](https://reference.aspose.com/slides/java/com.aspose.slides/shapetype/#Line)과 함께 사용하여 첫 번째 슬라이드에 선을 그립니다. 선은 왼쪽 가장자리에서 50포인트, 위쪽에서 150포인트 떨어진 위치에서 시작합니다. 너비가 300포인트이고 높이가 0이므로 오른쪽으로 수평으로 연장됩니다.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0);

    presentation.save("PlainLine.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **화살표 모양 선 만들기**

[getLineFormat](https://reference.aspose.com/slides/java/com.aspose.slides/shape/#getLineFormat--)을 사용하여 선의 스타일을 지정하고 양쪽 끝을 독립적으로 설정합니다. 이 예제에서는 짧은 타원이 왼쪽 끝을 표시하고 긴 삼각형 화살표 머리가 오른쪽을 가리킵니다. 적갈색 스트로크는 10포인트 두께이며, 두 개의 얇은 줄 사이에 굵은 줄이 있고 대시-점 패턴이 반복됩니다.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape arrow = slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0);
    ILineFormat lineFormat = arrow.getLineFormat();

    lineFormat.setStyle(LineStyle.ThickBetweenThin);
    lineFormat.setWidth(10);
    lineFormat.setDashStyle(LineDashStyle.DashDot);
    lineFormat.getFillFormat().setFillType(FillType.Solid);
    lineFormat.getFillFormat().getSolidFillColor().setPresetColor(PresetColor.Maroon);

    lineFormat.setBeginArrowheadStyle(LineArrowheadStyle.Oval);
    lineFormat.setBeginArrowheadLength(LineArrowheadLength.Short);
    lineFormat.setEndArrowheadStyle(LineArrowheadStyle.Triangle);
    lineFormat.setEndArrowheadLength(LineArrowheadLength.Long);

    presentation.save("ArrowLine.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **화살표 머리 두께 비교**

[setWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setWidth-double-)은 선의 두께를 포인트 단위로 설정합니다. 각 끝에서 화살표 머리 스타일은 모양을 결정하고, 길이는 선을 따라 크기를 설정하며, 너비는 선을 가로질러 크기를 설정합니다. [setBeginArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-)와 [setEndArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-)는 각각 [LineArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/linearrowheadwidth/)에서 사전 정의된 상대 크기인 `Narrow`, `Medium`, `Wide` 중 하나를 사용합니다. 형식 지정하려는 각 끝에 표시되는 화살표 머리 스타일을 선택합니다. `None`을 사용하면 해당 끝에서 너비 설정이 보이지 않습니다.

이 예제는 중간 길이 삼각형 화살표 머리를 가진 6포인트 선 네 개를 그립니다. 화살표 머리의 너비만 변경됩니다. 마지막 선은 좁은 시작 화살표 머리와 넓은 끝 화살표 머리를 결합합니다.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    byte narrow = LineArrowheadWidth.Narrow;
    byte medium = LineArrowheadWidth.Medium;
    byte wide = LineArrowheadWidth.Wide;
    byte[][] widths = { { narrow, narrow }, { medium, medium }, { wide, wide }, { narrow, wide } };

    int y = 60;
    for (byte[] pair : widths) {
        IAutoShape line = slide.getShapes().addAutoShape(ShapeType.Line, 50, y, 300, 0);
        ILineFormat format = line.getLineFormat();
        format.setWidth(6);
        format.setBeginArrowheadStyle(LineArrowheadStyle.Triangle);
        format.setEndArrowheadStyle(LineArrowheadStyle.Triangle);
        format.setBeginArrowheadLength(LineArrowheadLength.Medium);
        format.setEndArrowheadLength(LineArrowheadLength.Medium);
        format.setBeginArrowheadWidth(pair[0]);
        format.setEndArrowheadWidth(pair[1]);
        y += 50;
    }

    presentation.save("ArrowheadWidths.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

위에서 아래로, PowerPoint는 두 개의 좁은 화살표 머리, 두 개의 중간 화살표 머리, 두 개의 넓은 화살표 머리, 그리고 왼쪽에 좁은 화살표 머리와 오른쪽에 넓은 화살표 머리를 표시합니다.

![시작 및 끝 화살표 머리 두께가 다른 동일 두께의 네 개 수평선](arrowhead-widths.png)

## **FAQ**

**선이 이동할 때 도형에 연결된 상태를 유지하려면 어떻게 해야 하나요?**

[Connector](https://reference.aspose.com/slides/java/com.aspose.slides/connector/)를 사용하고 [그 끝점을 도형에 연결](/slides/ko/java/connector/)을 수행합니다. 단순 선은 도형이 움직여도 제자리에 유지됩니다.

**선이 테마 설정을 상속받을 때 PowerPoint가 표시하는 선 서식을 어떻게 읽을 수 있나요?**

[실제 속성](/slides/ko/java/shape-effective-properties/)을 읽습니다. [ILineFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformateffectivedata/)는 해석된 스트로크 설정을 제공하고, [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilinefillformateffectivedata/)는 해석된 채우기 설정을 제공합니다.

**사용자가 선을 이동하거나 크기를 조정하지 못하도록 할 수 있나요?**

예. [getAutoShapeLock](https://reference.aspose.com/slides/java/com.aspose.slides/autoshape/#getAutoShapeLock--)를 사용하여 [이동, 크기 조정 또는 둘 다 잠그기](/slides/ko/java/applying-protection-to-presentation/)를 수행합니다.