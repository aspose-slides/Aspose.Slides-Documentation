---
title: PHP에서 프레젠테이션에 선 도형을 추가
linktitle: 선
type: docs
weight: 50
url: /ko/php-java/line/
aliases:
  - /ko/php-java/Line/
keywords:
- 선
- 선 만들기
- 선 추가
- 일반 선
- 선 구성
- 선 사용자 정의
- 대시 스타일
- 화살표 머리
- PowerPoint
- 프레젠테이션
- PHP
- Aspose.Slides
description: "Aspose.Slides for PHP via Java를 사용하여 PHP에서 PowerPoint 슬라이드에 수평선과 화살표를 추가합니다. 선 너비, 대시 패턴, 색상 및 화살표 머리를 사용자 정의할 수 있습니다."
---
## **개요**

Aspose.Slides for PHP via Java를 사용하면 PHP에서 PowerPoint 슬라이드에 선을 그리고 서식을 지정할 수 있습니다. 아래 예제에서는 동일한 가로선을 사용하여 위치와 길이가 설정되는 방식과 스트로크 및 화살표 머리 모양이 외관을 어떻게 변경하는지 보여줍니다.

## **일반 선 만들기**

첫 번째 슬라이드에 선을 그리려면 [addAutoShape](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAutoShape)와 [ShapeType::Line](https://reference.aspose.com/slides/php-java/aspose.slides/shapetype/#Line)을 사용합니다. 선은 왼쪽 가장자리에서 50포인트, 위쪽에서 150포인트 떨어진 지점에서 시작합니다. 너비 300포인트와 높이 0으로 설정하면 오른쪽으로 가로로 뻗게 됩니다.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $slide->getShapes()->addAutoShape(ShapeType::Line, 50, 150, 300, 0);

    $presentation->save("PlainLine.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **화살표 모양 선 만들기**

[line format](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getLineFormat)을 사용하여 선의 스타일을 지정하고 끝점을 독립적으로 설정합니다. 이 예제에서는 짧은 타원이 왼쪽 끝을 표시하고 긴 삼각형 화살표 머리가 오른쪽을 향합니다. 다크 레드 스트로크는 10포인트 두께이며, 얇은 두 줄 사이에 두꺼운 줄이 있고 점선‑대시 패턴이 반복됩니다.

```php
use aspose\slides\FillType;
use aspose\slides\LineArrowheadLength;
use aspose\slides\LineArrowheadStyle;
use aspose\slides\LineDashStyle;
use aspose\slides\LineStyle;
use aspose\slides\Presentation;
use aspose\slides\PresetColor;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $arrow = $slide->getShapes()->addAutoShape(ShapeType::Line, 50, 150, 300, 0);
    $lineFormat = $arrow->getLineFormat();

    $lineFormat->setStyle(LineStyle::ThickBetweenThin);
    $lineFormat->setWidth(10);
    $lineFormat->setDashStyle(LineDashStyle::DashDot);
    $lineFormat->getFillFormat()->setFillType(FillType::Solid);
    $lineFormat->getFillFormat()->getSolidFillColor()->setPresetColor(PresetColor::Maroon);

    $lineFormat->setBeginArrowheadStyle(LineArrowheadStyle::Oval);
    $lineFormat->setBeginArrowheadLength(LineArrowheadLength::Short);
    $lineFormat->setEndArrowheadStyle(LineArrowheadStyle::Triangle);
    $lineFormat->setEndArrowheadLength(LineArrowheadLength::Long);

    $presentation->save("ArrowLine.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **화살표 머리 폭 비교**

[setWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setWidth)은 선의 두께를 포인트 단위로 설정합니다. 각 끝에서는 화살표 머리 스타일이 모양을 결정하고, length가 선을 따라 길이를, width가 선을 가로질러 크기를 정의합니다. [setBeginArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setBeginArrowheadWidth)와 [setEndArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setEndArrowheadWidth)는 각각 [LineArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/linearrowheadwidth/)에 정의된 미리 정해진 상대 크기(`Narrow`, `Medium`, `Wide`) 중 하나를 선택합니다. 각 끝에 표시할 화살표 머리 스타일을 선택하십시오. `None`을 사용하면 해당 끝에서 너비 설정이 보이지 않게 됩니다.

이 예제는 중간 길이의 삼각형 화살표 머리를 가진 6포인트 선 네 개를 그립니다. 화살표 머리의 폭만 변경됩니다. 마지막 선은 좁은 시작 화살표 머리와 넓은 끝 화살표 머리를 조합합니다.

```php
use aspose\slides\LineArrowheadLength;
use aspose\slides\LineArrowheadStyle;
use aspose\slides\LineArrowheadWidth;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $narrow = LineArrowheadWidth::Narrow;
    $medium = LineArrowheadWidth::Medium;
    $wide = LineArrowheadWidth::Wide;
    $widths = [[$narrow, $narrow], [$medium, $medium], [$wide, $wide], [$narrow, $wide]];

    $y = 60;
    foreach ($widths as $pair) {
        $line = $slide->getShapes()->addAutoShape(ShapeType::Line, 50, $y, 300, 0);
        $format = $line->getLineFormat();
        $format->setWidth(6);
        $format->setBeginArrowheadStyle(LineArrowheadStyle::Triangle);
        $format->setEndArrowheadStyle(LineArrowheadStyle::Triangle);
        $format->setBeginArrowheadLength(LineArrowheadLength::Medium);
        $format->setEndArrowheadLength(LineArrowheadLength::Medium);
        $format->setBeginArrowheadWidth($pair[0]);
        $format->setEndArrowheadWidth($pair[1]);
        $y += 50;
    }

    $presentation->save("ArrowheadWidths.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

위에서 아래로, PowerPoint는 두 개의 좁은 화살표 머리, 두 개의 중간 화살표 머리, 두 개의 넓은 화살표 머리, 그리고 왼쪽에 좁고 오른쪽에 넓은 화살표 머리를 표시합니다.

![Four horizontal lines of equal thickness with different starting and ending arrowhead widths](arrowhead-widths.png)

## **자주 묻는 질문**

**선이 이동할 때 도형에 계속 부착되게 하려면 어떻게 해야 하나요?**

[Connector](https://reference.aspose.com/slides/php-java/aspose.slides/connector/)를 사용하고 [그 끝점을 도형에 부착](/slides/ko/php-java/connector/)합니다. 일반 선은 도형이 이동해도 제자리에 유지됩니다.

**테마 설정을 상속한 선의 서식을 PowerPoint가 표시하는 방식을 어떻게 읽을 수 있나요?**

[effective properties](/slides/ko/php-java/shape-effective-properties/)를 읽으십시오. 선 형식에서 [getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#getEffective)를 호출하여 해결된 스트로크 설정을 읽고, 그 다음 해결된 채우기 설정을 위해 fill format을 읽습니다.

**사용자가 선을 이동하거나 크기를 조정하지 못하도록 차단할 수 있나요?**

예. [getAutoShapeLock](https://reference.aspose.com/slides/php-java/aspose.slides/autoshape/#getAutoShapeLock)을 사용하여 [이동, 크기 조정 또는 둘 다를 잠금](/slides/ko/php-java/applying-protection-to-presentation/)합니다.