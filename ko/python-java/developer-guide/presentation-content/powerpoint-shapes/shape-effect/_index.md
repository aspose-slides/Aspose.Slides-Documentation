---
title: Python via Java를 사용한 프레젠테이션의 도형 효과 적용
linktitle: 도형 효과
type: docs
weight: 30
url: /ko/python-java/shape-effect/
keywords:
- 도형 효과
- 그림자 효과
- 반사 효과
- 글로우 효과
- 부드러운 가장자리 효과
- 효과 포맷
- PowerPoint
- 프레젠테이션
- Python
- Java
- Aspose.Slides
description: "Aspose.Slides for Python via Java를 사용하여 고급 도형 효과로 PPT 및 PPTX 파일을 변환하고 몇 초 만에 눈에 띄고 전문적인 슬라이드를 만들 수 있습니다."
---
## **소개**

PowerPoint 효과는 도형을 돋보이게 할 수 있지만, [채우기](/slides/ko/python-java/shape-formatting/#gradient-fill) 또는 윤곽선과는 다릅니다. PowerPoint 효과를 사용하면 도형에 설득력 있는 반사 효과를 만들거나, 도형의 글로우를 퍼뜨리는 등 다양한 작업을 할 수 있습니다.

![도형 효과](shape-effect.png)

PowerPoint는 도형에 적용할 수 있는 6가지 효과를 제공합니다. 하나 이상의 효과를 도형에 적용할 수 있습니다.

일부 효과 조합은 다른 조합보다 더 보기 좋습니다. 이러한 이유로 PowerPoint는 **Preset** 아래에 옵션을 제공합니다. 프리셋 옵션은 보기 좋다고 알려진 두 개 이상의 효과 조합입니다. 따라서 프리셋을 선택하면 다양한 효과를 시험하거나 조합해 보면서 시간을 낭비할 필요가 없습니다.

Aspose.Slides는 [EffectFormat](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/) 클래스 아래에 속성 및 메서드를 제공하여 PowerPoint 프레젠테이션에서 동일한 효과를 도형에 적용할 수 있게 합니다.

## **그림자 효과 적용**

Aspose.Slides for Python via Java는 도형에 대한 외부 및 내부 그림자를 지원합니다. 색상, 방향, 거리 및 흐림 반경을 사용자 지정하여 프레젠테이션 디자인에 맞출 수 있습니다.

### **외부 그림자 적용**

외부 그림자를 사용하면 카드나 패널이 슬라이드 배경에서 돋보이게 할 수 있습니다. 그림자가 도형 가장자리를 넘어 확장되어 도형이 슬라이드 위에 띄워진 듯한 인상을 줍니다. 색상, 방향, 거리 및 흐림 반경을 조정하여 템플릿의 조명 및 스타일에 맞출 수 있습니다.

이 Python 코드는 사각형에 [외부 그림자 효과](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getOuterShadowEffect)를 적용하는 방법을 보여줍니다:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableOuterShadowEffect()
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(Color(169, 169, 169))
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10)
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45)

    presentation.save("shadow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![그림자 효과](shadow_effect.png)

#### **도형 회전 시 그림자 방향 제어**

기본적으로 외부 그림자는 도형과 함께 회전됩니다. 서로 다른 회전을 가진 도형이 동일한 방향에서 조명된 것처럼 보이게 하려면 `False`와 함께 [setRotateShadowWithShape](https://reference.aspose.com/slides/python-java/aspose.slides/outershadow/#setRotateShadowWithShape)를 호출하고, [setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/outershadow/#setDirection)를 사용하여 그림자 방향을 동일하게 지정합니다.

예제는 회전 없이 오른쪽으로 42포인트 이동된 회색 그림자를 가진 파란색 화살표 두 개를 생성합니다(0°). 그런 다음 슬라이드를 복제하고 두 화살표를 시계 방향으로 90° 회전합니다.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    before = presentation.getSlides().get_Item(0)
    
    left = before.getShapes().addAutoShape(ShapeType.RightArrow, 55, 130, 110, 60)
    left.getFillFormat().setFillType(FillType.Solid)
    left.getFillFormat().getSolidFillColor().setColor(Color(70, 130, 180))
    left.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    left.getEffectFormat().enableOuterShadowEffect()
    shadow = left.getEffectFormat().getOuterShadowEffect()
    shadow.getShadowColor().setColor(Color.GRAY)
    shadow.setDirection(0)
    shadow.setDistance(42)
    shadow.setBlurRadius(0)
    shadow.setRotateShadowWithShape(True)

    right = before.getShapes().addClone(left)
    right.setX(395)
    right.getEffectFormat().getOuterShadowEffect().setRotateShadowWithShape(False)

    after = presentation.getSlides().addClone(before)
    for arrow in after.getShapes():
        arrow.setRotation(90)

    presentation.save("arrow_shadows.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

두 번째 슬라이드에서 왼쪽 화살표는 그림자가 아래로 드리워지고, 오른쪽 화살표는 여전히 오른쪽으로 그림자를 드리웁니다. 구성된 방향은 두 그림자 모두 0°로 유지됩니다.

![90° 회전 전후 PowerPoint 렌더링. 두 그림자는 오른쪽에서 시작합니다. 회전 후, 왼쪽 화살표 아래에 그림자가 이동하고 오른쪽 화살표 오른쪽에 그림자가 유지됩니다.](arrow-shadow-rotation.png)

### **내부 그림자 적용**

템플릿의 시각적 스타일을 재현할 때 내부 그림자를 사용하여 카드나 패널에 움푹 들어간 모습을 부여할 수 있습니다. 외부 그림자는 도형 외부에 확장되어 도형이 떠 있는 듯 보이게 하지만, 내부 그림자는 가장자리 내부를 어둡게 하여 움푹 들어간 효과를 줍니다.

[enableInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableInnerShadowEffect)를 호출한 뒤, [getInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getInnerShadowEffect)으로 반환된 그림자를 구성합니다. 흐림 반경 값이 클수록 가장자리가 부드러워집니다.

이 Python 예제는 연한 파란색 카드에 어두운 회색 내부 그림자를 적용하고 PPTX 파일로 저장합니다. 그림자 방향은 225도, 거리 7포인트, 흐림 반경 6포인트입니다:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 200, 100)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(173, 216, 230))
    shape.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    shape.getEffectFormat().enableInnerShadowEffect()
    shadow = shape.getEffectFormat().getInnerShadowEffect()
    shadow.getShadowColor().setColor(Color(105, 105, 105))
    shadow.setDirection(225)
    shadow.setDistance(7)
    shadow.setBlurRadius(6)

    presentation.save("inner_shadow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![내부 그림자가 있는 연한 파란색 사각형](inner_shadow_effect.png)

내부 그림자를 제거하려면 도형의 EffectFormat에서 [disableInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableInnerShadowEffect)를 호출하면 됩니다.

### **프리셋 그림자 적용, 변경 및 제거**

[enablePresetShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enablePresetShadowEffect)를 호출한 뒤, [setPreset](https://reference.aspose.com/slides/python-java/aspose.slides/presetshadow/#setPreset)로 [PresetShadowType](https://reference.aspose.com/slides/python-java/aspose.slides/presetshadowtype/)을 선택합니다. 동일한 도형에서 스타일을 전환하려면 프리셋을 변경하면 됩니다. 그림자를 유지하면서 채우기와 윤곽선을 보존하려면 [disablePresetShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disablePresetShadowEffect)를 호출합니다.

예제는 각 단계마다 사각형을 복제하여 하나의 슬라이드에 네 가지 상태를 나란히 비교할 수 있게 합니다. 두 그림자는 각각 10포인트씩 오프셋됩니다. 225° 방향은 첫 번째 그림자를 사각형의 왼쪽 위에 배치하고, 45° 방향은 두 번째 그림자를 오른쪽 아래에 배치합니다.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, PresetShadowType, SaveFormat, ShapeType, SlideSizeScaleType
from java.awt import Color

presentation = Presentation()
try:
    presentation.getSlideSize().setSize(800, 120, SlideSizeScaleType.DoNotScale)
    shapes = presentation.getSlides().get_Item(0).getShapes()

    shape = shapes.addAutoShape(ShapeType.Rectangle, 15, 30, 170, 60)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(70, 130, 180))
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid)
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color(0, 0, 139))
    text_frame = shape.getTextFrame()
    text_frame.setText("No shadow")
    paragraph_format = text_frame.getParagraphs().get_Item(0).getParagraphFormat()
    paragraph_format.getDefaultPortionFormat().setFontHeight(14)
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shape.getEffectFormat().enablePresetShadowEffect()
    shadow = shape.getEffectFormat().getPresetShadowEffect()
    shadow.setPreset(PresetShadowType.TopLeftDropShadow)
    shadow.setDistance(10)
    shadow.setDirection(225)
    text_frame.setText("TopLeftDropShadow")
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shadow.setPreset(PresetShadowType.BottomRightDropShadow)
    shadow.setDirection(45)
    text_frame.setText("BottomRightDropShadow")
    shapes.addClone(shape)

    shape.setX(shape.getX() + 200)
    shape.getEffectFormat().disablePresetShadowEffect()
    text_frame.setText("No shadow")

    presentation.save("preset_shadows.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

| 원본 | 첫 번째 프리셋 | 두 번째 프리셋 | 제거 후 |
| :---: | :---: | :---: | :---: |
| ![그림자 없음](preset_shadow_original.png) | ![TopLeftDropShadow](preset_shadow_top_left.png) | ![BottomRightDropShadow](preset_shadow_bottom_right.png) | ![제거 후 그림자 없음](preset_shadow_removed.png) |

## **반사 효과 적용**

Aspose.Slides for Python via Java에서 반사 효과를 적용하려면 도형에 거울 같은 반사를 추가하고 거리, 투명도, 크기 등을 조정할 수 있습니다. 이 효과는 도형에 보다 세련되고 전문적인 느낌을 부여하여 프레젠테이션의 미적 가치를 높여 줍니다. 간단한 코드로 손쉽게 구현할 수 있어 여러 요소에 일관된 디자인을 빠르게 적용할 수 있습니다.

이 Python 코드는 도형에 [반사 효과](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getReflectionEffect)를 적용하는 방법을 보여줍니다:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RectangleAlignment, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableReflectionEffect()
    shape.getEffectFormat().getReflectionEffect().setRectangleAlign(RectangleAlignment.Bottom)
    shape.getEffectFormat().getReflectionEffect().setDirection(90)
    shape.getEffectFormat().getReflectionEffect().setDistance(40)
    shape.getEffectFormat().getReflectionEffect().setBlurRadius(2)

    presentation.save("reflection_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![반사 효과](reflection_effect.png)

### **반사 페이드 제어**

[setStartPosAlpha](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setStartPosAlpha)와 [setEndPosAlpha](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setEndPosAlpha)는 그라디언트 거리의 백분율로 **페이드 시작**과 **끝** 위치를 지정합니다. [setStartReflectionOpacity](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setStartReflectionOpacity)와 [setEndReflectionOpacity](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setEndReflectionOpacity)는 해당 위치에서 반사의 **불투명도**를 지정합니다. 예를 들어 시작 위치 0%와 끝 위치 50%, 불투명도 80%와 0%를 지정하면 반사는 80% 불투명도로 시작해 그라디언트 중간에 완전히 투명해집니다.

[setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setDirection)은 반사가 도형으로부터 오프셋되는 각도를 설정합니다. [setFadeDirection](https://reference.aspose.com/slides/python-java/aspose.slides/reflection/#setFadeDirection)은 불투명도가 변하는 각도를 설정합니다. 예제에서는 다섯 개의 반사를 모두 사각형 아래에 배치하고 스케일, 거리, 흐림을 동일하게 유지했습니다.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RectangleAlignment, SaveFormat, ShapeType, SlideSizeScaleType

presentation = Presentation()
try:
    presentation.getSlideSize().setSize(720, 200, SlideSizeScaleType.DoNotScale)
    slide = presentation.getSlides().get_Item(0)

    # 시작 위치 (%), 종료 위치 (%), 시작 불투명도 (%), 종료 불투명도 (%), 페이드 각도 (도).
    settings = [
        (0, 100, 80, 0, 90),
        (50, 100, 80, 0, 90),
        (0, 50, 80, 0, 90),
        (0, 100, 50, 25, 90),
        (0, 100, 80, 0, 0),
    ]

    for i, (start_pos, end_pos, start_opacity, end_opacity, fade_angle) in enumerate(settings):
        x = 16 + 144 * i
        shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 48, 112, 62)
        shape.getEffectFormat().enableReflectionEffect()
        reflection = shape.getEffectFormat().getReflectionEffect()
        reflection.setRectangleAlign(RectangleAlignment.Bottom)
        reflection.setDirection(90)
        reflection.setDistance(6)
        reflection.setScaleHorizontal(100)
        reflection.setScaleVertical(-100)
        reflection.setBlurRadius(0)
        reflection.setStartPosAlpha(start_pos)
        reflection.setEndPosAlpha(end_pos)
        reflection.setStartReflectionOpacity(start_opacity)
        reflection.setEndReflectionOpacity(end_opacity)
        reflection.setFadeDirection(fade_angle)

    presentation.save("reflection_fade.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![한 행에 라벨이 붙은 다섯 개 사각형. 첫 네 개 반사는 아래쪽으로 페이드되고 마지막은 오른쪽으로 페이드됩니다.](reflection_fade.png)

설명은 왼쪽부터 오른쪽 순서대로 다섯 설정을 보여줍니다.

- **기본선.** 불투명도가 80%에서 0%로 전체 반사 높이 동안 감소합니다.
- **뒤쪽 시작.** 상반부는 80% 불투명도를 유지하고, 페이드는 중간부터 시작됩니다.
- **앞쪽 끝.** 반사가 중간에 0% 불투명도에 도달해 하반부가 투명해집니다.
- **다른 불투명도.** 페이드는 전체 높이를 차지하며, 시작은 50% 불투명도, 끝은 25% 불투명도로 하단 가장자리가 남아 보입니다.
- **수평 페이드.** 가장 왼쪽의 기본선 사각형과 마지막 사각형을 비교하세요. 두 반사 모두 90° 아래쪽으로 오프셋되었습니다. 페이드 각도를 90°에서 0°로 바꾸면 그라디언트가 오른쪽으로 바뀝니다.

## **글로우 효과 적용**

Aspose.Slides for Python via Java에서 도형에 글로우 효과를 적용하면 도형 주위에 부드럽고 빛나는 오라를 추가할 수 있으며, 색상과 크기 같은 속성을 조정할 수 있습니다. 이 효과는 도형을 돋보이게 하고 프레젠테이션에 매력적이고 눈에 띄는 시각 요소를 더해 줍니다. 최소한의 코드로 쉽게 구현할 수 있어 슬라이드 전체의 외관을 향상시킵니다.

이 Python 코드는 도형에 [글로우 효과](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getGlowEffect)를 적용하는 방법을 보여줍니다:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100)
    shape.getEffectFormat().enableGlowEffect()
    shape.getEffectFormat().getGlowEffect().getColor().setColor(Color.MAGENTA)
    shape.getEffectFormat().getGlowEffect().setRadius(15)

    presentation.save("glow_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![글로우 효과](glow_effect.png)

## **부드러운 가장자리 효과 적용**

Aspose.Slides for Python via Java에서 부드러운 가장자리 효과를 적용하면 도형 가장자리 주변에 부드럽고 흐릿한 전환을 만들 수 있습니다. 이 효과는 보다 미묘하고 정교한 외관을 제공하므로, 부드러운 외형이 필요한 디자인에 적합합니다. 반경과 같은 매개변수를 쉽게 조정하여 프레젠테이션의 다양한 도형에 원하는 효과를 적용할 수 있습니다.

이 Python 코드는 도형에 [부드러운 가장자리 효과](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getSoftEdgeEffect)를 적용하는 방법을 보여줍니다:

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 150)
    shape.getEffectFormat().enableSoftEdgeEffect()
    shape.getEffectFormat().getSoftEdgeEffect().setRadius(8)

    presentation.save("soft_edges_effect.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

![부드러운 가장자리 효과](soft_edges_effect.png)

## **흐림 효과 적용**

도형 흐림을 사용하면 도형의 채우기와 윤곽선을 부드럽게 만들면서도 도형을 편집 가능하게 유지할 수 있습니다. 도형의 EffectFormat에서 [setBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#setBlurEffect)를 호출합니다. 반경은 포인트(1/72인치) 단위이며, 값이 클수록 흐림이 강해집니다. 반경이 0이면 외관이 변하지 않습니다.

[getGrow](https://reference.aspose.com/slides/python-java/aspose.slides/blur/#getGrow) 설정은 효과의 가시적 경계를 제어합니다. `False`이면 흐림이 원래 그려진 경계(윤곽선 포함) 안에 제한되고, `True`이면 경계를 넘어 확장될 수 있습니다. 두 설정 모두 도형의 위치나 크기를 변경하지 않습니다.

아래 비교에서는 전체적으로 동일한 채우기, 윤곽선 및 도형 크기를 사용했습니다. 상단 행은 `grow = False`; 하단 행은 `grow = True`입니다.

![흐림 반경 5포인트와 15포인트, grow 비활성화 및 활성화 상태를 비교한 원본 사각형](shape_blur_comparison.png)

이 Python 예제는 주황색 사각형에 어두운 파란색 윤곽선을 적용하고 5포인트 흐림을 적용한 뒤, 다시 [setBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#setBlurEffect)를 호출해 15포인트 흐림으로 업데이트합니다. 두 흐림 상태를 저장한 뒤 [disableBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableBlurEffect)를 호출해 흐림이 없는 도형을 저장합니다.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 80, 160, 100)
    shape.getFillFormat().setFillType(FillType.Solid)
    shape.getFillFormat().getSolidFillColor().setColor(Color(255, 165, 0))
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid)
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color(0, 0, 139))
    shape.getLineFormat().setWidth(8)

    shape.getEffectFormat().setBlurEffect(5, False)
    presentation.save("shape_blur_5.pptx", SaveFormat.Pptx)

    shape.getEffectFormat().setBlurEffect(15, True)
    presentation.save("shape_blur_15.pptx", SaveFormat.Pptx)

    shape.getEffectFormat().disableBlurEffect()
    presentation.save("shape_blur_removed.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

도형 흐림은 채우기와 윤곽선을 함께 영향을 줍니다. 부드러운 가장자리 효과는 도형 가장자리를 흐리게 하고, 그림자 흐림은 그림자만 부드럽게 합니다. 이미지 변환 효과는 이미지 콘텐츠에 적용되지만, 이 예제에서는 도형을 이미지로 변환하지 않고 직접 도형의 EffectFormat에 흐림을 적용합니다.

## **채우기 오버레이 적용**

도형의 [getFillFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getFillFormat) 메서드는 기본 채우기 설정을 반환합니다. [enableFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableFillOverlayEffect)를 호출해 두 번째 채우기를 추가합니다. [getFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getFillOverlayEffect)로 반환된 오버레이에서 [getFillFormat](https://reference.aspose.com/slides/python-java/aspose.slides/filloverlay/#getFillFormat)를 호출해 오버레이 색을 설정합니다. 그 [setBlend](https://reference.aspose.com/slides/python-java/aspose.slides/filloverlay/#setBlend) 메서드는 두 채우기가 결합되는 방식을 제어하는 [FillBlendMode](https://reference.aspose.com/slides/python-java/aspose.slides/fillblendmode/) 값을 사용합니다.

예제는 비교를 위해 원본 파란 사각형을 유지하고, 복사본에 단색 산호색 오버레이를 적용한 뒤, 다음 복사본에서는 혼합 모드만 변경합니다. 마지막 복사본에서는 [disableFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableFillOverlayEffect)를 호출해 오버레이를 제거하고 기본 채우기를 보여줍니다.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillBlendMode, FillType, Presentation, SaveFormat, ShapeType
from java.awt import Color

presentation = Presentation()
try:
    shapes = presentation.getSlides().get_Item(0).getShapes()

    original = shapes.addAutoShape(ShapeType.Rectangle, 10, 15, 140, 90)
    original.getFillFormat().setFillType(FillType.Solid)
    original.getFillFormat().getSolidFillColor().setColor(Color(80, 140, 200))
    original.getLineFormat().getFillFormat().setFillType(FillType.NoFill)

    multiply = shapes.addClone(original)
    multiply.setX(170)
    multiply.getEffectFormat().enableFillOverlayEffect()
    overlay = multiply.getEffectFormat().getFillOverlayEffect()
    overlay.getFillFormat().setFillType(FillType.Solid)
    overlay.getFillFormat().getSolidFillColor().setColor(Color(200, 100, 80))
    overlay.setBlend(FillBlendMode.Multiply)

    screen = shapes.addClone(multiply)
    screen.setX(330)
    screen.getEffectFormat().getFillOverlayEffect().setBlend(FillBlendMode.Screen)

    removed = shapes.addClone(multiply)
    removed.setX(490)
    removed.getEffectFormat().disableFillOverlayEffect()

    presentation.save("fill_overlay.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

PowerPoint에서 `Multiply`는 파란 사각형을 어둡게 하고, `Screen`은 밝게 합니다. 오버레이를 제거한 뒤 마지막 사각형은 원본과 동일해집니다.

![PowerPoint에서 왼쪽부터 오른쪽 순서: 원본 파란색, Multiply로 어두워진, Screen으로 밝아진, 오버레이 제거 후 다시 파란색](fill_overlay_comparison.png)

## **FAQ**

**동일한 도형에 여러 효과를 적용할 수 있나요?**

예, 그림자, 반사, 글로우 등 다양한 효과를 하나의 도형에 결합하여 보다 역동적인 모습을 만들 수 있습니다.

**어떤 도형에 효과를 적용할 수 있나요?**

자동 도형, 차트, 표, 사진, SmartArt 개체, OLE 개체 등 다양한 도형에 효과를 적용할 수 있습니다.

**그룹화된 도형에 효과를 적용할 수 있나요?**

예, 그룹화된 도형 전체에 효과를 적용할 수 있습니다. 효과는 전체 그룹에 적용됩니다.