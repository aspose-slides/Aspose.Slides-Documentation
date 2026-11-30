---
title: 使用 Python via Java 在簡報中套用形狀效果
linktitle: 形狀效果
type: docs
weight: 30
url: /zh-hant/python-java/shape-effect/
keywords:
- 形狀效果
- 陰影效果
- 反射效果
- 發光效果
- 柔和邊緣效果
- 效果格式
- PowerPoint
- 簡報
- Python
- Java
- Aspose.Slides
description: "使用 Aspose.Slides for Python via Java 轉換您的 PPT 和 PPTX 檔案，並套用進階形狀效果──於秒內打造引人注目、專業的投影片。"
---
## **簡介**

雖然 PowerPoint 中的效果可用於讓形狀脫穎而出，但它們與 [填色](/slides/zh-hant/python-java/shape-formatting/#gradient-fill) 或輪廓不同。使用 PowerPoint 效果，您可以在形狀上創建逼真的反射、擴散形狀的發光等。

![Shape effect](shape-effect.png)

PowerPoint 提供六種可套用於形狀的效果。您可以對一個形狀套用一個或多個效果。

某些效果組合看起來比其他組合更好。為此，PowerPoint 在 **Preset** 下提供選項。Preset 選項是兩個或多個已知效果良好組合的集合。透過選取預設，您不必浪費時間測試或組合不同的效果以找到合適的組合。

Aspose.Slides 在 [EffectFormat](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/) 類別中提供屬性與方法，讓您能在 PowerPoint 簡報的形狀上套用相同的效果。

## **套用陰影效果**

Aspose.Slides for Python via Java 支援形狀的外部與內部陰影。您可以自訂它們的顏色、方向、距離與模糊半徑，以符合簡報的設計需求。

### **套用外部陰影**

使用外部陰影可讓卡片或面板在投影片背景上更為突出。陰影延伸至形狀邊緣之外，產生形狀被抬起的感覺。調整其顏色、方向、距離與模糊半徑，以符合範本的光源與樣式。

以下 Python 程式碼示範如何將 [outer shadow effect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getOuterShadowEffect) 套用至矩形：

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

![Shadow effect](shadow_effect.png)

#### **在形狀旋轉時控制陰影方向**

預設情況下，外部陰影會隨形狀一起旋轉。若要讓不同旋轉角度的形狀看起來光源來自相同方向，請以 `False` 呼叫 [setRotateShadowWithShape](https://reference.aspose.com/slides/python-java/aspose.slides/outershadow/#setRotateShadowWithShape) 並使用 [setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/outershadow/#setDirection) 為它們設定相同的方向。

此範例建立兩個藍色箭頭，灰色陰影向右偏移 42 點 (0°)。接著複製投影片並將兩個箭頭順時針旋轉 90°。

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

在第二張投影片中，左側箭頭的陰影向下投射，而右側箭頭的陰影仍向右。兩個陰影的方向皆維持 0°。

![PowerPoint rendering before and after a 90° rotation. Both shadows start on the right. After rotation, the shadow moves below the left arrow and stays to the right of the right arrow.](arrow-shadow-rotation.png)

### **套用內部陰影**

在還原範本的視覺風格時，使用內部陰影可讓卡片或面板呈現凹陷的外觀。外部陰影延伸至形狀之外，使其看起來被抬起；而內部陰影則在邊緣內側加暗。

先呼叫 [enableInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableInnerShadowEffect)，再設定由 [getInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getInnerShadowEffect) 取得的陰影。較大的模糊半徑會產生較柔和的邊緣。

此 Python 範例建立一個淡藍色卡片，內部陰影為深灰色，並將其儲存為 PPTX 檔案。陰影方向為 225 度，距離為 7 點，模糊半徑為 6 點：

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

![Light blue rectangle with an inner shadow](inner_shadow_effect.png)

若要移除內部陰影，請對形狀的 effect format 呼叫 [disableInnerShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableInnerShadowEffect)。

### **套用、變更與移除預設陰影**

呼叫 [enablePresetShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enablePresetShadowEffect)，然後使用 [setPreset](https://reference.aspose.com/slides/python-java/aspose.slides/presetshadow/#setPreset) 來選取 [PresetShadowType](https://reference.aspose.com/slides/python-java/aspose.slides/presetshadowtype/)。若要切換樣式，請在同一個形狀上變更預設。呼叫 [disablePresetShadowEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disablePresetShadowEffect) 可在保留填色與輪廓的情況下移除陰影。

此範例在每個階段都複製矩形，以便在同一投影片上並排比較四種狀態。兩個陰影皆向右偏移 10 點。225° 的方向使第一個陰影位於矩形左上方；45° 的方向則使第二個陰影位於右下方。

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

| 原始 | 第一個預設 | 第二個預設 | 移除後 |
| :---: | :---: | :---: | :---: |
| ![No shadow](preset_shadow_original.png) | ![TopLeftDropShadow](preset_shadow_top_left.png) | ![BottomRightDropShadow](preset_shadow_bottom_right.png) | ![No shadow after removal](preset_shadow_removed.png) |

## **套用反射效果**

要在 Aspose.Slides for Python via Java 中套用反射效果，您可以為形狀加入類似鏡面的反射，並調整距離、透明度與大小等參數。此效果可提升簡報的美感，使形狀看起來更為精緻與專業。只需簡單程式碼即可快速在多個元素上套用，保持設計一致性。

以下 Python 程式碼示範如何將 [reflection effect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getReflectionEffect) 套用至形狀：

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

![Reflection effect](reflection_effect.png)

## **套用發光效果**

要在 Aspose.Slides for Python via Java 中為形狀套用發光效果，您可以在形狀周圍添加柔和的光暈，並調整顏色與大小等屬性。此效果有助於讓形狀更為突出，為簡報增添吸睛的視覺元素。只需少量程式碼即可實作，提升投影片的整體觀感。

以下 Python 程式碼示範如何將 [glow effect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getGlowEffect) 套用至形狀：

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

![Glow effect](glow_effect.png)

## **套用柔和邊緣效果**

要在 Aspose.Slides for Python via Java 中套用柔和邊緣效果，您可以為形狀的邊緣創建平滑、模糊的過渡。此效果提供更細膩、精緻的外觀，適合需要柔和呈現的設計。您可以輕鬆調整半徑等參數，以在不同形狀上達到理想的效果。

以下 Python 程式碼示範如何將 [soft edges effect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getSoftEdgeEffect) 套用至形狀：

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

![Soft edges effect](soft_edges_effect.png)

## **套用模糊效果**

使用形狀模糊可在保持形狀可編輯的前提下，使其填色與輪廓變得柔和。對形狀的 effect format 呼叫 [setBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#setBlurEffect) 即可。半徑以點為單位 (1/72 英吋)：使用非負值，值越大模糊程度越高。半徑為零時外觀不變。

[getGrow](https://reference.aspose.com/slides/python-java/aspose.slides/blur/#getGrow) 設定控制效果的可見範圍。若為 `False`，模糊會被裁剪至原始繪製範圍（包括輪廓）。若為 `True`，模糊可延伸超出該範圍。兩者皆不會改變形狀的位置或尺寸。

下方比較使用相同的填色、輪廓與形狀尺寸。上排使用 `grow = False`；下排使用 `grow = True`。

![Original rectangle compared with blur radii of 5 and 15 points, with grow disabled and enabled](shape_blur_comparison.png)

此 Python 範例建立一個橙色矩形，暗藍色輪廓，先套用 5 點模糊，然後再次呼叫 [setBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#setBlurEffect) 改為 15 點模糊，並分別儲存兩個模糊狀態；最後呼叫 [disableBlurEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableBlurEffect) 並儲存未模糊的形狀。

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

形狀模糊同時影響填色與輪廓。柔和邊緣效果只會淡化形狀的邊緣，而陰影模糊僅會軟化陰影。圖像轉換效果作用於圖像內容；本範例直接對形狀的 effect format 套用模糊，而不需先將形狀轉換為圖像。

## **套用填色覆蓋**

形狀的 [getFillFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getFillFormat) 方法會回傳其基礎填色設定。呼叫 [enableFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#enableFillOverlayEffect) 可加入第二層填色。對由 [getFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#getFillOverlayEffect) 取得的覆蓋層呼叫 [getFillFormat](https://reference.aspose.com/slides/python-java/aspose.slides/filloverlay/#getFillFormat) 以設定覆蓋顏色。其 [setBlend](https://reference.aspose.com/slides/python-java/aspose.slides/filloverlay/#setBlend) 方法接受一個 [FillBlendMode](https://reference.aspose.com/slides/python-java/aspose.slides/fillblendmode/) 值，決定兩層填色的混合方式。

範例保留原始藍色矩形作為比較。對副本套用實心珊瑚色覆蓋，然後在下一個副本僅變更混合模式。最後的副本呼叫 [disableFillOverlayEffect](https://reference.aspose.com/slides/python-java/aspose.slides/effectformat/#disableFillOverlayEffect) 移除覆蓋，顯示基礎填色。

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

在 PowerPoint 中，`Multiply` 會加深藍色矩形，而 `Screen` 會提亮。移除覆蓋後，最後的矩形與原始相同。

![Four rectangles in PowerPoint, from left to right: original blue, darkened with Multiply, lightened with Screen, and blue again after removing the overlay](fill_overlay_comparison.png)

## **常見問題**

**我可以在同一個形狀上套用多個效果嗎？**

可以，您可以將陰影、反射、發光等不同效果組合於同一形狀，以打造更具動態的外觀。

**哪些形狀可以套用效果？**

您可以對各種形狀套用效果，包括自動圖形、圖表、表格、圖片、SmartArt 物件、OLE 物件等。

**我可以對群組形狀套用效果嗎？**

可以，您可以對群組形狀套用效果，該效果會套用至整個群組。