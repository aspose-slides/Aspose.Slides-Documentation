---
title: Python으로 프레젠테이션에 도형 효과 적용
linktitle: 도형 효과
type: docs
weight: 30
url: /ko/python-net/shape-effect
keywords:
- 도형 효과
- 그림자 효과
- 반사 효과
- 광채 효과
- 부드러운 가장자리 효과
- 효과 형식
- PowerPoint
- OpenDocument
- 프레젠테이션
- Python
- Aspose.Slides
description: "Aspose.Slides for Python을 사용하여 고급 도형 효과로 PPT, PPTX 및 ODP 파일을 변환—몇 초 만에 눈에 띄고 전문적인 슬라이드를 만들 수 있습니다."
---
## **소개**

PowerPoint의 효과는 도형을 돋보이게 할 수 있지만, [채우기](/slides/ko/python-net/shape-formatting/#gradient-fill) 또는 윤곽선과는 다릅니다. PowerPoint 효과를 사용하면 도형에 사실적인 반사를 만들거나, 도형의 광채를 퍼뜨리는 등 다양한 효과를 구현할 수 있습니다.

![도형 효과](shape-effect.png)

PowerPoint는 도형에 적용할 수 있는 여섯 가지 효과를 제공합니다. 하나 이상의 효과를 도형에 적용할 수 있습니다.

효과 조합 중에는 다른 조합보다 더 보기 좋은 경우가 있습니다. 이러한 이유로 PowerPoint는 **Preset** 옵션을 제공합니다. Preset 옵션은 기본적으로 보기 좋은 두 개 이상의 효과 조합을 의미합니다. 따라서 프리셋을 선택하면 다양한 효과를 시험하거나 결합하는 데 시간을 낭비하지 않아도 됩니다.

Aspose.Slides는 [EffectFormat](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/) 클래스의 속성과 메서드를 제공하여 PowerPoint 프레젠테이션의 도형에 동일한 효과를 적용할 수 있습니다.

## **그림자 효과 적용**

Aspose.Slides for Python via .NET은 도형에 외부 및 내부 그림자를 지원합니다. 색상, 방향, 거리 및 흐림 반경을 사용자 정의하여 프레젠테이션 디자인에 맞출 수 있습니다.

### **외부 그림자 적용**

외부 그림자를 사용하면 카드나 패널을 슬라이드 배경에 대해 돋보이게 할 수 있습니다. 그림자는 도형 가장자리 너머까지 확장되어 도형이 슬라이드 위로 떠 있는 듯한 인상을 줍니다. 색상, 방향, 거리 및 흐림 반경을 조정하여 템플릿의 조명과 스타일에 맞출 수 있습니다.

다음 Python 코드는 직사각형에 [외부 그림자 효과](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/outer_shadow_effect/)를 적용하는 방법을 보여줍니다:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_outer_shadow_effect()
    shape.effect_format.outer_shadow_effect.shadow_color.color = slides.Color.dark_gray
    shape.effect_format.outer_shadow_effect.distance = 10
    shape.effect_format.outer_shadow_effect.direction = 45

    presentation.save("shadow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![그림자 효과](shadow_effect.png)

#### **도형이 회전할 때 그림자 방향 제어**

기본적으로 [OuterShadow.rotate_shadow_with_shape](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/rotate_shadow_with_shape/) 은 `True`이며, 따라서 그림자는 도형과 함께 회전합니다. 동일한 방향에서 조명을 받는 것처럼 보이게 하려면 이 속성을 `False`로 설정하고 그림자에 같은 [direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/outershadow/direction/) 을 지정합니다.

예제는 회색 그림자를 오른쪽으로 42 포인트(`direction = 0`) 오프셋한 두 개의 화살표를 만든 다음, 슬라이드를 복제하고 두 화살표를 시계 방향으로 90° 회전합니다.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    before = presentation.slides[0]

    left = before.shapes.add_auto_shape(slides.ShapeType.RIGHT_ARROW, 55, 130, 110, 60)
    left.fill_format.fill_type = slides.FillType.SOLID
    left.fill_format.solid_fill_color.color = slides.Color.steel_blue
    left.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    left.effect_format.enable_outer_shadow_effect()
    shadow = left.effect_format.outer_shadow_effect
    shadow.shadow_color.color = slides.Color.gray
    shadow.direction = 0
    shadow.distance = 42
    shadow.blur_radius = 0
    shadow.rotate_shadow_with_shape = True

    right = before.shapes.add_clone(left)
    right.x = 395
    right.effect_format.outer_shadow_effect.rotate_shadow_with_shape = False

    after = presentation.slides.add_clone(before)
    for arrow in after.shapes:
        arrow.rotation = 90

    presentation.save("arrow_shadows.pptx", slides.export.SaveFormat.PPTX)
```

두 번째 슬라이드에서 왼쪽 화살표는 그림자가 아래로 드리워지고, 오른쪽 화살표는 여전히 오른쪽으로 그림자를 드리웁니다. 구성된 방향은 두 그림자 모두 0°로 유지됩니다.

![PowerPoint 렌더링 전후 90° 회전. 두 그림자는 오른쪽에 시작합니다. 회전 후 왼쪽 화살표의 그림자는 아래로 이동하고 오른쪽 화살표의 그림자는 오른쪽에 남아 있습니다.](arrow-shadow-rotation.png)

### **내부 그림자 적용**

템플릿의 시각적 스타일을 재현할 때 내부 그림자를 사용하면 카드나 패널에 들어간 듯한 효과를 줄 수 있습니다. 외부 그림자는 도형 밖으로 확장되어 도형이 떠 있는 듯 보이게 하는 반면, 내부 그림자는 가장자리 안쪽을 어둡게 합니다.

[enable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_inner_shadow_effect/) 를 호출한 뒤 [inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/inner_shadow_effect/) 를 구성합니다. 흐림 반경 값이 클수록 가장자리가 부드러워집니다.

다음 Python 예제는 연한 파란색 카드에 어두운 회색 내부 그림자를 적용하고 PPTX 파일로 저장합니다:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 200, 100)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.light_blue
    shape.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    shape.effect_format.enable_inner_shadow_effect()
    shadow = shape.effect_format.inner_shadow_effect
    shadow.shadow_color.color = slides.Color.dim_gray
    shadow.direction = 225
    shadow.distance = 7
    shadow.blur_radius = 6

    presentation.save("inner_shadow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![내부 그림자가 있는 연파란색 직사각형](inner_shadow_effect.png)

내부 그림자를 제거하려면 도형의 효과 형식에서 [disable_inner_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_inner_shadow_effect/) 를 호출합니다.

### **프리셋 그림자 적용, 변경 및 제거**

[enable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_preset_shadow_effect/) 를 호출하고 그림자의 [preset](https://reference.aspose.com/slides/python-net/aspose.slides.effects/presetshadow/preset/) 속성을 [PresetShadowType](https://reference.aspose.com/slides/python-net/aspose.slides/presetshadowtype/) 값으로 설정합니다. 스타일을 전환하려면 동일한 도형에서 프리셋을 변경하면 됩니다. 그림자를 제거하되 채우기와 윤곽선은 유지하려면 [disable_preset_shadow_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_preset_shadow_effect/) 를 호출합니다.

다음 예제는 하나의 슬라이드에 네 단계의 결과를 나란히 보여줍니다. 각 변경 전마다 직사각형을 복제하여 결과를 비교할 수 있도록 합니다. 두 그림자는 각각 10 포인트씩 오프셋됩니다. 225° 방향은 첫 번째 그림자를 직사각형의 왼쪽 위에 배치하고, 45° 방향은 두 번째 그림자를 오른쪽 아래에 배치합니다.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    presentation.slide_size.set_size(800, 120, slides.SlideSizeScaleType.DO_NOT_SCALE)
    shapes = presentation.slides[0].shapes

    shape = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 15, 30, 170, 60)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.steel_blue
    shape.line_format.fill_format.fill_type = slides.FillType.SOLID
    shape.line_format.fill_format.solid_fill_color.color = slides.Color.dark_blue
    shape.text_frame.text = "No shadow"
    shape.text_frame.paragraphs[0].paragraph_format.default_portion_format.font_height = 14
    shapes.add_clone(shape)

    shape.x += 200
    shape.effect_format.enable_preset_shadow_effect()
    shadow = shape.effect_format.preset_shadow_effect
    shadow.preset = slides.PresetShadowType.TOP_LEFT_DROP_SHADOW
    shadow.distance = 10
    shadow.direction = 225
    shape.text_frame.text = "TopLeftDropShadow"
    shapes.add_clone(shape)

    shape.x += 200
    shadow.preset = slides.PresetShadowType.BOTTOM_RIGHT_DROP_SHADOW
    shadow.direction = 45
    shape.text_frame.text = "BottomRightDropShadow"
    shapes.add_clone(shape)

    shape.x += 200
    shape.effect_format.disable_preset_shadow_effect()
    shape.text_frame.text = "No shadow"

    presentation.save("preset_shadows.pptx", slides.export.SaveFormat.PPTX)
```

| 원본 | 첫 번째 사전 설정 | 두 번째 사전 설정 | 제거 후 |
| :---: | :---: | :---: | :---: |
| ![그림자 없음](preset_shadow_original.png) | ![좌측 상단 그림자](preset_shadow_top_left.png) | ![우측 하단 그림자](preset_shadow_bottom_right.png) | ![제거 후 그림자 없음](preset_shadow_removed.png) |

## **반사 효과 적용**

Aspose.Slides for Python via .NET에서 반사 효과를 적용하려면 도형에 거울과 같은 반사를 추가하고 거리, 투명도 및 크기와 같은 매개변수를 조정하면 됩니다. 이 효과는 도형을 보다 세련되고 정교하게 보이게 하여 프레젠테이션의 미관을 향상시킵니다. 간단한 코드로 손쉽게 구현할 수 있어 여러 요소에 일관된 디자인을 빠르게 적용할 수 있습니다.

다음 Python 코드는 도형에 [반사 효과](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/reflection_effect/)를 적용하는 방법을 보여줍니다:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_reflection_effect()
    shape.effect_format.reflection_effect.rectangle_align = slides.RectangleAlignment.BOTTOM
    shape.effect_format.reflection_effect.direction = 90
    shape.effect_format.reflection_effect.distance = 40
    shape.effect_format.reflection_effect.blur_radius = 2

    presentation.save("reflection_effect.pptx", slides.export.SaveFormat.PPTX)
```

![반사 효과](reflection_effect.png)

### **반사 페이드 제어**

[start_pos_alpha](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/start_pos_alpha/) 및 [end_pos_alpha](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/end_pos_alpha/) 은 페이드가 시작하고 끝나는 위치를 지정하며, 그 위치는 그라디언트 거리의 백분율로 표시됩니다. [start_reflection_opacity](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/start_reflection_opacity/) 및 [end_reflection_opacity](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/end_reflection_opacity/) 은 해당 위치에서 반사의 불투명도를 지정합니다. 예를 들어 시작 위치 0%와 50%, 불투명도 80%와 0%인 경우, 반사는 80% 불투명도에서 시작해 그라디언트 중간에 완전히 투명해집니다.

[direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/direction/) 은 반사가 도형에서 얼마나 오프셋되는지를 각도로 지정합니다. [fade_direction](https://reference.aspose.com/slides/python-net/aspose.slides.effects/reflection/fade_direction/) 은 투명도가 변하는 각도를 지정합니다. 예제에서는 다섯 개의 반사를 모두 직사각형 아래에 배치하고 스케일, 거리 및 흐림 효과는 동일하게 유지합니다.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    presentation.slide_size.set_size(720, 200, slides.SlideSizeScaleType.DO_NOT_SCALE)
    slide = presentation.slides[0]

    settings = [
        (0, 100, 80, 0, 90),
        (50, 100, 80, 0, 90),
        (0, 50, 80, 0, 90),
        (0, 100, 50, 25, 90),
        (0, 100, 80, 0, 0),
    ]

    for i, (start_pos, end_pos, start_opacity, end_opacity, fade_angle) in enumerate(settings):
        x = 16 + 144 * i
        shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, x, 48, 112, 62)
        shape.effect_format.enable_reflection_effect()
        reflection = shape.effect_format.reflection_effect
        reflection.rectangle_align = slides.RectangleAlignment.BOTTOM
        reflection.direction = 90
        reflection.distance = 6
        reflection.scale_horizontal = 100
        reflection.scale_vertical = -100
        reflection.blur_radius = 0
        reflection.start_pos_alpha = start_pos
        reflection.end_pos_alpha = end_pos
        reflection.start_reflection_opacity = start_opacity
        reflection.end_reflection_opacity = end_opacity
        reflection.fade_direction = fade_angle

    presentation.save("reflection_fade.pptx", slides.export.SaveFormat.PPTX)
```

![한 행에 라벨이 붙은 다섯 개 직사각형. 처음 네 개 반사는 아래로 페이드되고 마지막은 오른쪽으로 페이드됩니다.](reflection_fade.png)

그림은 왼쪽부터 오른쪽 순서대로 다섯 가지 설정을 보여줍니다.

- **기본**. 불투명도가 80%에서 0%로 전체 높이에 걸쳐 감소합니다.
- **후반 시작**. 상반부는 80% 불투명도를 유지하고, 페이드는 중간부터 시작합니다.
- **앞선 종료**. 반사는 중간에서 0% 불투명도에 도달해 하반부가 투명해집니다.
- **다른 불투명도**. 페이드는 전체 높이에 걸쳐 진행되며, 시작은 50% 불투명도, 끝은 25% 불투명도로 하단 가장자리가 보입니다.
- **수평 페이드**. 가장 왼쪽의 기본 설정과 마지막 직사각형을 비교합니다. 두 반사 모두 90° 아래로 오프셋됩니다. 페이드 각도를 90°에서 0°로 바꾸면 그라디언트가 오른쪽으로 이동합니다.

## **광채 효과 적용**

Aspose.Slides for Python via .NET에서 도형에 광채 효과를 적용하면 부드럽고 빛나는 아우라를 추가할 수 있으며, 색상과 크기와 같은 속성을 조정할 수 있습니다. 이 효과는 도형을 돋보이게 하고 프레젠테이션에 매력적이고 눈에 띄는 시각 요소를 더해줍니다. 최소한의 코드로 구현할 수 있어 슬라이드 전체의 외관을 손쉽게 향상시킬 수 있습니다.

다음 Python 코드는 도형에 [광채 효과](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/glow_effect/)를 적용하는 방법을 보여줍니다:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 100)
    shape.effect_format.enable_glow_effect()
    shape.effect_format.glow_effect.color.color = slides.Color.magenta
    shape.effect_format.glow_effect.radius = 15

    presentation.save("glow_effect.pptx", slides.export.SaveFormat.PPTX)
```

![광채 효과](glow_effect.png)

## **부드러운 가장자리 효과 적용**

Aspose.Slides for Python via .NET에서 부드러운 가장자리 효과를 적용하면 도형 가장자리 주변에 부드럽고 흐릿한 전환을 만들 수 있습니다. 이 효과는 보다 미묘하고 정교한 분위기를 제공하므로 부드러운 외관이 필요한 디자인에 적합합니다. 반경과 같은 매개변수를 쉽게 조정하여 프레젠테이션 내 다양한 도형에 원하는 효과를 구현할 수 있습니다.

다음 Python 코드는 도형에 [soft edges](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/soft_edge_effect/)를 적용하는 방법을 보여줍니다:

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.ROUND_CORNER_RECTANGLE, 20, 20, 200, 150)
    shape.effect_format.enable_soft_edge_effect()
    shape.effect_format.soft_edge_effect.radius = 8

    presentation.save("soft_edges_effect.pptx", slides.export.SaveFormat.PPTX)
```

![부드러운 가장자리 효과](soft_edges_effect.png)

## **흐림 효과 적용**

도형 흐림을 사용하면 도형의 채우기와 윤곽선을 부드럽게 만들면서 도형을 편집 가능한 상태로 유지할 수 있습니다. 도형의 효과 형식에서 [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) 를 호출합니다. 반경은 포인트(1/72 인치) 단위이며, 0 이상의 값을 사용합니다. 값이 클수록 흐림이 강해집니다. 반경 0은 외관을 변경하지 않습니다.

[grow](https://reference.aspose.com/slides/python-net/aspose.slides.effects/blur/grow/) 설정은 효과의 가시적 경계를 제어합니다. `False`이면 흐림이 원래 그려진 경계(윤곽선 포함) 안에 클리핑되고, `True`이면 경계를 넘어 확장될 수 있습니다. 두 설정 모두 도형의 위치나 크기를 변경하지 않습니다.

아래 비교는 동일한 채우기, 윤곽선 및 도형 크기를 사용합니다. 상단 행은 `grow = False`; 하단 행은 `grow = True` 로 설정했습니다.

![원본 직사각형과 흐림 반경 5·15 포인트를 적용한 비교, grow 비활성화 및 활성화 상태](shape_blur_comparison.png)

다음 Python 예제는 주황색 직사각형에 어두운 파란색 윤곽선을 적용하고 5포인트 흐림을 적용한 뒤, 다시 [set_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/set_blur_effect/) 를 호출해 15포인트 흐림으로 업데이트합니다. 두 흐림 상태를 저장한 뒤 [disable_blur_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_blur_effect/) 를 호출해 흐림이 없는 도형을 저장합니다.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 80, 160, 100)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.color = slides.Color.orange
    shape.line_format.fill_format.fill_type = slides.FillType.SOLID
    shape.line_format.fill_format.solid_fill_color.color = slides.Color.dark_blue
    shape.line_format.width = 8

    shape.effect_format.set_blur_effect(5, False)
    presentation.save("shape_blur_5.pptx", slides.export.SaveFormat.PPTX)

    shape.effect_format.set_blur_effect(15, True)
    presentation.save("shape_blur_15.pptx", slides.export.SaveFormat.PPTX)

    shape.effect_format.disable_blur_effect()
    presentation.save("shape_blur_removed.pptx", slides.export.SaveFormat.PPTX)
```

도형 흐림은 채우기와 윤곽선을 함께 영향을 줍니다. 부드러운 가장자리 효과는 도형 가장자리만 흐리게 하고, 그림자 흐림은 그림자만 부드럽게 합니다. 이미지 변환 효과는 이미지 내용에 적용되지만, 이 예제는 도형을 이미지로 변환하지 않고 직접 도형의 효과 형식에 흐림을 적용합니다.

## **채우기 오버레이 적용**

도형의 [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/fill_format/) 은 기본 채우기를 정의합니다. [enable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/enable_fill_overlay_effect/) 를 호출해 두 번째 채우기를 추가합니다. [fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/fill_overlay_effect/) 의 [fill_format](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/fill_format/) 을 사용해 오버레이 색상을 설정합니다. 해당 [blend](https://reference.aspose.com/slides/python-net/aspose.slides.effects/filloverlay/blend/) 속성은 두 채우기가 어떻게 결합되는지를 제어하는 [FillBlendMode](https://reference.aspose.com/slides/python-net/aspose.slides/fillblendmode/) 값을 사용합니다.

예제는 비교를 위해 원본 파란색 직사각형을 유지합니다. 복사본에 고체 코랄 오버레이를 적용하고, 다음 복사본에서는 blend 모드만 변경합니다. 마지막 복사본에서는 [disable_fill_overlay_effect](https://reference.aspose.com/slides/python-net/aspose.slides/effectformat/disable_fill_overlay_effect/) 로 오버레이를 제거해 기본 채우기를 표시합니다.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    shapes = presentation.slides[0].shapes

    original = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 15, 140, 90)
    original.fill_format.fill_type = slides.FillType.SOLID
    original.fill_format.solid_fill_color.color = slides.Color.from_argb(80, 140, 200)
    original.line_format.fill_format.fill_type = slides.FillType.NO_FILL

    multiply = shapes.add_clone(original)
    multiply.x = 170
    multiply.effect_format.enable_fill_overlay_effect()
    overlay = multiply.effect_format.fill_overlay_effect
    overlay.fill_format.fill_type = slides.FillType.SOLID
    overlay.fill_format.solid_fill_color.color = slides.Color.from_argb(200, 100, 80)
    overlay.blend = slides.FillBlendMode.MULTIPLY

    screen = shapes.add_clone(multiply)
    screen.x = 330
    screen.effect_format.fill_overlay_effect.blend = slides.FillBlendMode.SCREEN

    removed = shapes.add_clone(multiply)
    removed.x = 490
    removed.effect_format.disable_fill_overlay_effect()

    presentation.save("fill_overlay.pptx", slides.export.SaveFormat.PPTX)
```

PowerPoint에서 `MULTIPLY`는 파란색 직사각형을 어둡게 하고 `SCREEN`은 밝게 합니다. 오버레이를 제거하면 마지막 직사각형이 원본과 동일해집니다.

![PowerPoint에서 네 개의 직사각형, 왼쪽부터 원본 파란색, Multiply 적용, Screen 적용, 오버레이 제거 후 다시 파란색](fill_overlay_comparison.png)

## **FAQ**

**한 도형에 여러 효과를 적용할 수 있나요?**

네, 그림자, 반사, 광채 등 다양한 효과를 하나의 도형에 결합하여 보다 동적인 모습을 만들 수 있습니다.

**어떤 도형에 효과를 적용할 수 있나요?**

자동 도형, 차트, 표, 사진, SmartArt 객체, OLE 객체 등 다양한 도형에 효과를 적용할 수 있습니다.

**그룹화된 도형에도 효과를 적용할 수 있나요?**

네, 그룹화된 도형에도 효과를 적용할 수 있습니다. 효과는 전체 그룹에 적용됩니다.