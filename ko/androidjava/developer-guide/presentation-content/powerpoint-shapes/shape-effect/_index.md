---
title: Android에서 프레젠테이션에 도형 효과 적용
linktitle: 도형 효과
type: docs
weight: 30
url: /ko/androidjava/shape-effect/
keywords:
- 도형 효과
- 그림자 효과
- 반사 효과
- 광택 효과
- 소프트 에지 효과
- 효과 형식
- PowerPoint
- 프레젠테이션
- Android
- Java
- Aspose.Slides
description: "Aspose.Slides for Android via Java를 사용하여 고급 도형 효과로 PPT 및 PPTX 파일을 변환하고 몇 초 만에 인상적이고 전문적인 슬라이드를 만들 수 있습니다."
---
## **소개**

PowerPoint에서 효과를 사용하면 모양을 돋보이게 할 수 있지만, 이는 [채우기](/slides/ko/androidjava/shape-formatting/#gradient-fill)나 윤곽선과는 다릅니다. PowerPoint 효과를 사용하면 모양에 실감나는 반사 효과를 만들거나, 모양에 빛나는 효과를 퍼뜨릴 수 있습니다.

![모양 효과](shape-effect.png)

PowerPoint는 모양에 적용할 수 있는 6가지 효과를 제공합니다. 하나 이상의 효과를 모양에 적용할 수 있습니다.

일부 효과 조합은 다른 조합보다 더 보기 좋습니다. 이러한 이유로 PowerPoint는 **프리셋** 아래에 옵션을 제공합니다. 프리셋 옵션은 두 개 이상의 효과를 조합한 것으로, 보기 좋은 조합으로 알려져 있습니다. 따라서 프리셋을 선택하면 다양한 효과를 시험하거나 조합하는 데 시간을 낭비하지 않아도 됩니다.

Aspose.Slides는 [EffectFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/) 클래스 아래에 속성과 메서드를 제공하여 PowerPoint 프레젠테이션의 모양에 동일한 효과를 적용할 수 있게 합니다.

## **그림자 효과 적용**

Aspose.Slides for Android via Java는 모양에 외부 및 내부 그림자를 지원합니다. 색상, 방향, 거리, 흐림 반경을 사용자 지정하여 프레젠테이션 디자인에 맞출 수 있습니다.

### **외부 그림자 적용**

외부 그림자를 사용하면 카드나 패널을 슬라이드 배경에 대비해 돋보이게 할 수 있습니다. 그림자는 모양의 가장자리를 넘어 확장되어 모양이 슬라이드 위에 떠 있는 듯한 인상을 줍니다. 색상, 방향, 거리 및 흐림 반경을 조정하여 템플릿의 조명 및 스타일에 맞추세요.

다음 Java 코드는 사각형에 [외부 그림자 효과](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getOuterShadowEffect--)를 적용하는 방법을 보여줍니다:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableOuterShadowEffect();
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(Color.rgb(169, 169, 169));
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10);
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45);

    presentation.save("shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![그림자 효과](shadow_effect.png)

#### **모양이 회전할 때 그림자 방향 제어**

기본적으로 외부 그림자는 모양과 함께 회전합니다. 서로 다른 회전을 가진 모양이 같은 방향에서 빛을 받는 것처럼 보이게 하려면 `false`와 함께 [setRotateShadowWithShape](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioutershadow/#setRotateShadowWithShape-boolean-)을 호출하고, [setDirection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioutershadow/#setDirection-float-)을 사용해 그림자에 동일한 방향을 지정합니다.

예제는 회색 그림자가 오른쪽으로 42포인트(0°) 이동한 두 개의 파란 화살표를 만들고, 슬라이드를 복제한 뒤 두 화살표를 시계 방향으로 90° 회전시킵니다.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide before = presentation.getSlides().get_Item(0);

    IAutoShape left = before.getShapes().addAutoShape(ShapeType.RightArrow, 55, 130, 110, 60);
    left.getFillFormat().setFillType(FillType.Solid);
    left.getFillFormat().getSolidFillColor().setColor(Color.rgb(70, 130, 180));
    left.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    left.getEffectFormat().enableOuterShadowEffect();
    IOuterShadow shadow = left.getEffectFormat().getOuterShadowEffect();
    shadow.getShadowColor().setColor(Color.rgb(128, 128, 128));
    shadow.setDirection(0);
    shadow.setDistance(42);
    shadow.setBlurRadius(0);
    shadow.setRotateShadowWithShape(true);

    IShape right = before.getShapes().addClone(left);
    right.setX(395);
    right.getEffectFormat().getOuterShadowEffect().setRotateShadowWithShape(false);

    ISlide after = presentation.getSlides().addClone(before);
    for (IShape arrow : after.getShapes()) {
        arrow.setRotation(90);
    }

    presentation.save("arrow_shadows.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

두 번째 슬라이드에서 왼쪽 화살표는 그림자가 아래로 떨어지고, 오른쪽 화살표는 여전히 오른쪽으로 그림자를 남깁니다. 두 그림자의 방향은 모두 0°로 유지됩니다.

![PowerPoint 렌더링 전후 90° 회전. 두 그림자는 오른쪽에서 시작합니다. 회전 후, 그림자는 왼쪽 화살표 아래로 이동하고 오른쪽 화살표 오른쪽에 남아 있습니다.](arrow-shadow-rotation.png)

### **내부 그림자 적용**

템플릿의 시각적 스타일을 재현할 때는 카드를 혹은 패널을 안쪽으로 들어간 듯 보이게 하는 내부 그림자를 사용합니다. 외부 그림자는 모양 밖으로 확장되어 떠 있는 듯한 효과를 주지만, 내부 그림자는 가장자리 안쪽을 어둡게 만들어 들어간 느낌을 줍니다.

[enableInnerShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#enableInnerShadowEffect--)를 호출한 뒤, [getInnerShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getInnerShadowEffect--)이 반환하는 그림자를 구성합니다. 흐림 반경 값이 클수록 가장자리가 부드러워집니다.

다음 Java 예제는 연한 파란 카드에 짙은 회색 내부 그림자를 적용하고 PPTX 파일로 저장합니다. 그림자 방향은 225도, 거리 7포인트, 흐림 반경은 6포인트입니다:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 200, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(Color.rgb(173, 216, 230));
    shape.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    shape.getEffectFormat().enableInnerShadowEffect();
    IInnerShadow shadow = shape.getEffectFormat().getInnerShadowEffect();
    shadow.getShadowColor().setColor(Color.rgb(105, 105, 105));
    shadow.setDirection(225);
    shadow.setDistance(7);
    shadow.setBlurRadius(6);

    presentation.save("inner_shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![내부 그림자가 있는 연파랑 사각형](inner_shadow_effect.png)

내부 그림자를 제거하려면 모양의 효과 형식에서 [disableInnerShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#disableInnerShadowEffect--)을 호출하십시오.

### **프리셋 그림자 적용, 변경 및 제거**

[enablePresetShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#enablePresetShadowEffect--)를 호출하고 [setPreset](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ipresetshadow/#setPreset-int-)을 사용해 [PresetShadowType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presetshadowtype/)을 선택합니다. 같은 모양에서 스타일을 전환하려면 프리셋을 변경하면 됩니다. 그림자를 제거하면서 채우기와 윤곽선은 유지하려면 [disablePresetShadowEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#disablePresetShadowEffect--)를 호출하십시오.

다음 예제는 한 슬라이드에 네 단계가 나란히 표시됩니다. 두 그림자는 모두 10포인트씩 오프셋됩니다. 225° 방향은 첫 번째 그림자를 사각형의 왼쪽 위에 배치하고, 45°는 두 번째 그림자를 오른쪽 아래에 배치합니다.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(800, 120, SlideSizeScaleType.DoNotScale);
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape shape = shapes.addAutoShape(ShapeType.Rectangle, 15, 30, 170, 60);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(Color.rgb(70, 130, 180));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color.rgb(0, 0, 139));
    shape.getTextFrame().setText("No shadow");
    shape.getTextFrame().getParagraphs().get_Item(0).getParagraphFormat().getDefaultPortionFormat().setFontHeight(14);
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().enablePresetShadowEffect();
    IPresetShadow shadow = shape.getEffectFormat().getPresetShadowEffect();
    shadow.setPreset(PresetShadowType.TopLeftDropShadow);
    shadow.setDistance(10);
    shadow.setDirection(225);
    shape.getTextFrame().setText("TopLeftDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shadow.setPreset(PresetShadowType.BottomRightDropShadow);
    shadow.setDirection(45);
    shape.getTextFrame().setText("BottomRightDropShadow");
    shapes.addClone(shape);

    shape.setX(shape.getX() + 200);
    shape.getEffectFormat().disablePresetShadowEffect();
    shape.getTextFrame().setText("No shadow");

    presentation.save("preset_shadows.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

| 원본 | 첫 번째 프리셋 | 두 번째 프리셋 | 제거 후 |
| :---: | :---: | :---: | :---: |
| ![그림자 없음](preset_shadow_original.png) | ![왼쪽 위 그림자](preset_shadow_top_left.png) | ![오른쪽 아래 그림자](preset_shadow_bottom_right.png) | ![제거 후 그림자 없음](preset_shadow_removed.png) |

## **반사 효과 적용**

Aspose.Slides for Android via Java에서 반사 효과를 적용하려면 모양에 거울 같은 반사를 추가하고 거리, 투명도, 크기와 같은 매개변수를 조정하면 됩니다. 이 효과는 프레젠테이션에 더 세련되고 정교한 외관을 부여합니다. 간단한 코드로 구현이 쉬워 여러 요소에 일관된 디자인을 빠르게 적용할 수 있습니다.

다음 Java 코드는 [반사 효과](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getReflectionEffect--)를 모양에 적용하는 방법을 보여줍니다:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableReflectionEffect();
    shape.getEffectFormat().getReflectionEffect().setRectangleAlign(RectangleAlignment.Bottom);
    shape.getEffectFormat().getReflectionEffect().setDirection(90);
    shape.getEffectFormat().getReflectionEffect().setDistance(40);
    shape.getEffectFormat().getReflectionEffect().setBlurRadius(2);

    presentation.save("reflection_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![반사 효과](reflection_effect.png)

### **반사 페이드 제어**

[setStartPosAlpha](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setStartPosAlpha-float-)와 [setEndPosAlpha](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setEndPosAlpha-float-)는 그라디언트 거리의 백분율로 **페이드 시작 및 종료 위치**를 지정합니다. [setStartReflectionOpacity](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setStartReflectionOpacity-float-)와 [setEndReflectionOpacity](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setEndReflectionOpacity-float-)는 해당 위치에서 **반사의 불투명도**를 지정합니다. 예를 들어 시작 위치 0%, 종료 위치 50%, 시작 불투명도 80%, 종료 불투명도 0%이면 반사는 80% 불투명도로 시작해 그라디언트 중간에 완전히 투명해집니다.

[setDirection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setDirection-float-)는 반사가 모양에서 오프셋되는 각도를 설정합니다. [setFadeDirection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ireflection/#setFadeDirection-float-)는 불투명도가 변하는 각도를 설정합니다. 예제에서는 다섯 개의 반사를 모두 사각형 아래에 배치하고 스케일, 거리, 흐림을 동일하게 유지했습니다.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(720, 200, SlideSizeScaleType.DoNotScale);
    ISlide slide = presentation.getSlides().get_Item(0);

    // 시작 위치 (%), 종료 위치 (%), 시작 불투명도 (%), 종료 불투명도 (%), 페이드 각도 (도).
    int[][] settings = {
        {0, 100, 80, 0, 90},
        {50, 100, 80, 0, 90},
        {0, 50, 80, 0, 90},
        {0, 100, 50, 25, 90},
        {0, 100, 80, 0, 0}
    };

    for (int i = 0; i < settings.length; i++) {
        int[] fade = settings[i];
        int x = 16 + 144 * i;

        IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 48, 112, 62);
        shape.getEffectFormat().enableReflectionEffect();
        IReflection reflection = shape.getEffectFormat().getReflectionEffect();
        reflection.setRectangleAlign(RectangleAlignment.Bottom);
        reflection.setDirection(90);
        reflection.setDistance(6);
        reflection.setScaleHorizontal(100);
        reflection.setScaleVertical(-100);
        reflection.setBlurRadius(0);
        reflection.setStartPosAlpha(fade[0]);
        reflection.setEndPosAlpha(fade[1]);
        reflection.setStartReflectionOpacity(fade[2]);
        reflection.setEndReflectionOpacity(fade[3]);
        reflection.setFadeDirection(fade[4]);
    }

    presentation.save("reflection_fade.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![한 행에 다섯 개 라벨이 붙은 사각형. 앞 네 개 반사는 아래로 페이드되고 마지막은 오른쪽으로 페이드됩니다.](reflection_fade.png)

다음은 왼쪽부터 오른쪽 순서대로 다섯 설정을 나타낸 그림입니다.

- **기준선** : 불투명도가 80%에서 0%로 전체 높이 동안 감소합니다.  
- **다음에 시작** : 상반부는 80% 불투명도를 유지하고, 페이드는 중간부터 시작합니다.  
- **먼저 종료** : 반사는 중간에 0% 불투명도가 되어 하반부가 투명해집니다.  
- **다른 불투명도** : 전체 높이에 걸쳐 페이드가 진행되며, 시작은 50% 불투명도, 종료는 25% 불투명도이므로 하단 가장자리는 남아 보입니다.  
- **수평 페이드** : 가장 왼쪽 기준선 사각형과 마지막 사각형을 비교합니다. 두 반사 모두 90° 아래로 오프셋되었습니다. 페이드 각도를 90°에서 0°로 바꾸면 그라디언트가 오른쪽으로 전환됩니다.

## **광택 효과 적용**

Aspose.Slides for Android via Java에서 모양에 광택 효과를 적용하면 부드럽고 빛나는 오라를 추가할 수 있습니다. 색상 및 크기와 같은 속성을 조정하여 모양을 돋보이게 하고 프레젠테이션에 매력적인 시각 요소를 더할 수 있습니다. 최소한의 코드로 구현이 쉬워 슬라이드 전체의 외관을 향상시킵니다.

다음 Java 코드는 [광택 효과](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getGlowEffect--)를 모양에 적용하는 방법을 보여줍니다:

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableGlowEffect();
    shape.getEffectFormat().getGlowEffect().getColor().setColor(Color.MAGENTA);
    shape.getEffectFormat().getGlowEffect().setRadius(15);

    presentation.save("glow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![광택 효과](glow_effect.png)

## **소프트 에지 효과 적용**

Aspose.Slides for Android via Java에서 소프트 에지 효과를 적용하면 모양 가장자리 주변에 부드럽고 흐릿한 전환을 만들 수 있습니다. 이 효과는 더욱 섬세하고 정교한 외관을 제공하므로 부드러운 디자인에 적합합니다. 반경과 같은 매개변수를 쉽게 조정하여 프레젠테이션의 다양한 모양에 원하는 효과를 적용할 수 있습니다.

다음 Java 코드는 [소프트 에지 효과](https://reference.aspose.com/slides/androidjava/com.aspose.slides/effectformat/#getSoftEdgeEffect--)를 모양에 적용하는 방법을 보여줍니다:

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 150);
    shape.getEffectFormat().enableSoftEdgeEffect();
    shape.getEffectFormat().getSoftEdgeEffect().setRadius(8);

    presentation.save("soft_edges_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![소프트 에지 효과](soft_edges_effect.png)

## **흐림 효과 적용**

모양 흐림을 사용하면 모양의 채우기와 윤곽선을 부드럽게 만들면서도 모양을 편집 가능하게 유지합니다. 모양의 효과 형식에서 [setBlurEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-)를 호출하십시오. 반경은 포인트(1/72 인치) 단위이며, 값이 클수록 흐림이 강해집니다. 반경이 0이면 모양 외관이 변경되지 않습니다.

[getGrow](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iblur/#getGrow--) 설정은 효과의 가시 영역을 제어합니다. `false`이면 흐림이 원래 그려진 경계(윤곽선 포함) 안에 잘립니다. `true`이면 흐림이 해당 경계를 넘어 확장될 수 있습니다. 두 설정 모두 모양의 위치나 크기를 변경하지 않습니다.

아래 비교는 동일한 채우기, 윤곽선 및 모양 크기를 사용합니다. 상단 행은 `grow = false`; 하단 행은 `grow = true`를 사용합니다.

![원본 사각형과 흐림 반경 5포인트와 15포인트, 각각 grow 비활성 및 활성 상태 비교](shape_blur_comparison.png)

이 Java 예제는 주황색 사각형에 짙은 파란색 윤곽선을 적용하고 5포인트 흐림을 적용한 뒤, 다시 [setBlurEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-)을 호출해 15포인트 흐림으로 업데이트합니다. 두 흐림 상태를 저장한 뒤 [disableBlurEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#disableBlurEffect--)를 호출해 흐림이 없는 모양을 저장합니다.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 80, 160, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(Color.rgb(255, 165, 0));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(Color.rgb(0, 0, 139));
    shape.getLineFormat().setWidth(8);

    shape.getEffectFormat().setBlurEffect(5, false);
    presentation.save("shape_blur_5.pptx", SaveFormat.Pptx);

    shape.getEffectFormat().setBlurEffect(15, true);
    presentation.save("shape_blur_15.pptx", SaveFormat.Pptx);

    shape.getEffectFormat().disableBlurEffect();
    presentation.save("shape_blur_removed.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

모양 흐림은 채우기와 윤곽선을 함께 영향을 줍니다. 소프트 에지 효과는 모양 가장자리를 흐리게 하고, 그림자 흐림은 그림자만 부드럽게 합니다. 이미지 변환 효과는 이미지 내용에 적용되지만, 이 예제는 모양을 이미지로 변환하지 않고 직접 모양의 효과 형식에 흐림을 적용합니다.

## **채우기 오버레이 적용**

모양의 [getFillFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishape/#getFillFormat--) 메서드는 기본 채우기 설정을 반환합니다. [enableFillOverlayEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#enableFillOverlayEffect--)를 호출해 두 번째 채우기를 추가합니다. [getFillOverlayEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#getFillOverlayEffect--)가 반환하는 오버레이에서 [getFillFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifilloverlay/#getFillFormat--)를 호출해 오버레이 색상을 설정합니다. 그 [setBlend](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ifilloverlay/#setBlend-int-) 메서드는 두 채우기가 결합되는 방식을 제어하는 [FillBlendMode](https://reference.aspose.com/slides/androidjava/com.aspose.slides/fillblendmode/) 값을 받습니다.

예제는 비교를 위해 원본 파란 사각형을 유지합니다. 복사본에는 고체 산호색 오버레이를 적용하고, 다음 복사본에서는 혼합 모드만 변경합니다. 마지막 복사본에서는 [disableFillOverlayEffect](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ieffectformat/#disableFillOverlayEffect--)를 호출해 오버레이를 제거하고 기본 채우기를 표시합니다.

```java
import com.aspose.slides.*;
import android.graphics.Color;

Presentation presentation = new Presentation();
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape original = shapes.addAutoShape(ShapeType.Rectangle, 10, 15, 140, 90);
    original.getFillFormat().setFillType(FillType.Solid);
    original.getFillFormat().getSolidFillColor().setColor(Color.rgb(80, 140, 200));
    original.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    IShape multiply = shapes.addClone(original);
    multiply.setX(170);
    multiply.getEffectFormat().enableFillOverlayEffect();
    IFillOverlay overlay = multiply.getEffectFormat().getFillOverlayEffect();
    overlay.getFillFormat().setFillType(FillType.Solid);
    overlay.getFillFormat().getSolidFillColor().setColor(Color.rgb(200, 100, 80));
    overlay.setBlend(FillBlendMode.Multiply);

    IShape screen = shapes.addClone(multiply);
    screen.setX(330);
    screen.getEffectFormat().getFillOverlayEffect().setBlend(FillBlendMode.Screen);

    IShape removed = shapes.addClone(multiply);
    removed.setX(490);
    removed.getEffectFormat().disableFillOverlayEffect();

    presentation.save("fill_overlay.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

PowerPoint에서 `Multiply`는 파란 사각형을 어두워지게 하고 `Screen`은 밝게 합니다. 오버레이를 제거하면 마지막 사각형이 원본과 일치합니다.

![PowerPoint에서 네 개 사각형: 왼쪽부터 원본 파란색, Multiply 적용해 어두워진 것, Screen 적용해 밝아진 것, 오버레이 제거 후 다시 파란색](fill_overlay_comparison.png)

## **FAQ**

**같은 모양에 여러 효과를 적용할 수 있나요?**

네, 그림자, 반사, 광택 등 다양한 효과를 결합하여 하나의 모양에 보다 역동적인 외관을 만들 수 있습니다.

**어떤 모양에 효과를 적용할 수 있나요?**

자동 도형, 차트, 표, 그림, SmartArt 객체, OLE 객체 등 다양한 모양에 효과를 적용할 수 있습니다.

**그룹화된 모양에도 효과를 적용할 수 있나요?**

네, 그룹화된 모양 전체에 효과가 적용됩니다.