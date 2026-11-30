---
title: 使用 Java 在簡報中套用形狀特效
linktitle: 形狀特效
type: docs
weight: 30
url: /zh-hant/java/shape-effect/
keywords:
- 形狀特效
- 陰影特效
- 反射特效
- 發光特效
- 柔化邊緣特效
- 特效格式
- PowerPoint
- 簡報
- Java
- Aspose.Slides
description: "使用 Aspose.Slides for Java 以先進的形狀特效轉換您的 PPT 與 PPTX 檔案——在數秒內打造引人注目、專業的投影片。"
---
## **簡介**

雖然 PowerPoint 中的特效可用於讓形狀突顯，但它們不同於 [填色](/slides/zh-hant/java/shape-formatting/#gradient-fill) 或輪廓。使用 PowerPoint 特效，您可以在形狀上創建逼真的反射、擴散形狀的發光等。

![形狀特效](shape-effect.png)

PowerPoint 提供六種可套用於形狀的特效。您可以對形狀套用一種或多種特效。

某些特效組合看起來比其他組合更佳。基於此，PowerPoint 在 **Preset** 下提供選項。Preset 選項是兩種或多種已知效果良好的組合。透過選取預設，您不必花時間測試或組合不同特效以找到合適的組合。

Aspose.Slides 在 [EffectFormat](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/) 類別中提供屬性與方法，讓您能將相同的特效套用於 PowerPoint 簡報中的形狀。

## **套用陰影特效**

Aspose.Slides for Java 支援形狀的外部與內部陰影。您可以自訂其顏色、方向、距離與模糊半徑，以符合簡報的設計。

### **套用外部陰影**

使用外部陰影可使卡片或面板在投影片背景下突顯。陰影延伸至形狀邊緣之外，營造形狀浮起於投影片之上的感覺。調整其顏色、方向、距離與模糊半徑，以符合範本的光線與樣式。

以下 Java 程式碼示範如何將 [外部陰影特效](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getOuterShadowEffect--) 套用於矩形：

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape = slide.getShapes().addAutoShape(ShapeType.RoundCornerRectangle, 20, 20, 200, 100);
    shape.getEffectFormat().enableOuterShadowEffect();
    shape.getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(new Color(169, 169, 169));
    shape.getEffectFormat().getOuterShadowEffect().setDistance(10);
    shape.getEffectFormat().getOuterShadowEffect().setDirection(45);

    presentation.save("shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![陰影特效](shadow_effect.png)

#### **控制形狀旋轉時的陰影方向**

預設情況下，外部陰影會隨形狀旋轉。若要使不同旋轉的形狀看起來來自同一方向的光照，請以 `false` 呼叫 [setRotateShadowWithShape](https://reference.aspose.com/slides/java/com.aspose.slides/ioutershadow/#setRotateShadowWithShape-boolean-)，並使用 [setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ioutershadow/#setDirection-float-) 給予陰影相同的方向。

此範例會建立兩個藍色箭頭，灰色陰影向右偏移 42 點 (0°)。接著複製投影片，並將兩個箭頭順時針旋轉 90°。

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide before = presentation.getSlides().get_Item(0);

    IAutoShape left = before.getShapes().addAutoShape(ShapeType.RightArrow, 55, 130, 110, 60);
    left.getFillFormat().setFillType(FillType.Solid);
    left.getFillFormat().getSolidFillColor().setColor(new Color(70, 130, 180));
    left.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    left.getEffectFormat().enableOuterShadowEffect();
    IOuterShadow shadow = left.getEffectFormat().getOuterShadowEffect();
    shadow.getShadowColor().setColor(Color.GRAY);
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

在第二張投影片中，左側箭頭的陰影向下投射，而右側箭頭的陰影仍向右。兩個陰影的設定方向皆保持 0°。

![PowerPoint 旋轉前後的渲染。兩個陰影起始在右側。旋轉後，左側箭頭的陰影移至下方，右側箭頭的陰影仍在右側。](arrow-shadow-rotation.png)

### **套用內部陰影**

在再現範本的視覺樣式時，使用內部陰影可讓卡片或面板呈現凹陷外觀。外部陰影延伸至形狀外部，使其看起來凸起；而內部陰影則為其邊緣內側著色。

呼叫 [enableInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#enableInnerShadowEffect--)，然後設定由 [getInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getInnerShadowEffect--) 返回的陰影。較大的模糊半徑值會產生較柔和的邊緣。

此 Java 範例建立一個淡藍色卡片，帶有深灰色內部陰影，並將其儲存為 PPTX 檔案。陰影方向為 225 度，距離為 7 點，模糊半徑為 6 點：

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 200, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(new Color(173, 216, 230));
    shape.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    shape.getEffectFormat().enableInnerShadowEffect();
    IInnerShadow shadow = shape.getEffectFormat().getInnerShadowEffect();
    shadow.getShadowColor().setColor(new Color(105, 105, 105));
    shadow.setDirection(225);
    shadow.setDistance(7);
    shadow.setBlurRadius(6);

    presentation.save("inner_shadow_effect.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

![帶內部陰影的淡藍色矩形](inner_shadow_effect.png)

若要移除內部陰影，請於形狀的 effect format 呼叫 [disableInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#disableInnerShadowEffect--)。

### **套用、變更與移除預設陰影**

呼叫 [enablePresetShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#enablePresetShadowEffect--)，並使用 [setPreset](https://reference.aspose.com/slides/java/com.aspose.slides/ipresetshadow/#setPreset-int-) 選取 [PresetShadowType](https://reference.aspose.com/slides/java/com.aspose.slides/presetshadowtype/)。若要切換樣式，可在同一形狀上變更預設。呼叫 [disablePresetShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disablePresetShadowEffect--) 可在保留填色與輪廓的同時移除陰影。

此範例在同一張投影片上並排顯示四個階段。兩個陰影均偏移 10 點。225° 的方向將第一個陰影放置於矩形左上方，而 45° 的方向則將第二個陰影放置於右下方。

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(800, 120, SlideSizeScaleType.DoNotScale);
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape shape = shapes.addAutoShape(ShapeType.Rectangle, 15, 30, 170, 60);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(new Color(70, 130, 180));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(new Color(0, 0, 139));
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

| 原始 | 第一預設 | 第二預設 | 移除後 |
| :---: | :---: | :---: | :---: |
| ![無陰影](preset_shadow_original.png) | ![左上投影](preset_shadow_top_left.png) | ![右下投影](preset_shadow_bottom_right.png) | ![移除後無陰影](preset_shadow_removed.png) |

## **套用反射特效**

在 Aspose.Slides for Java 中套用反射特效，您可以為形狀加入鏡像般的反射，調整距離、透明度與大小等參數。此特效提升簡報的美感，使形狀更顯精緻與專業。透過簡單程式碼即可輕鬆實作，快速在多個元件上套用，以維持一致的設計。

以下 Java 程式碼示範如何將 [反射特效](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getReflectionEffect--) 套用於形狀：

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

![反射特效](reflection_effect.png)

## **套用發光特效**

在 Aspose.Slides for Java 中為形狀套用發光特效，您可以在形狀周圍添加柔和、發光的光暈，調整顏色與大小等屬性。此特效讓形狀更為突出，為簡報增添吸引眼球的視覺效果。只需少量程式碼即可輕鬆實作，提升投影片的整體外觀。

以下 Java 程式碼示範如何將 [發光特效](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getGlowEffect--) 套用於形狀：

```java
import com.aspose.slides.*;
import java.awt.Color;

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

![發光特效](glow_effect.png)

## **套用柔化邊緣特效**

在 Aspose.Slides for Java 中套用柔化邊緣特效，您可以在形狀的邊緣創建平滑、模糊的過渡。此特效提供更細膩、精緻的外觀，適合需要柔和外觀的設計。您可以輕鬆調整半徑等參數，以在簡報中各種形狀上獲得理想效果。

以下 Java 程式碼示範如何將 [柔化邊緣特效](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getSoftEdgeEffect--) 套用於形狀：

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

![柔化邊緣特效](soft_edges_effect.png)

## **套用模糊特效**

使用形狀模糊可柔化形狀的填色與輪廓，同時保持形狀可編輯。於形狀的 effect format 呼叫 [setBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-)。半徑以點 (1/72 英吋) 為單位：使用非負值，較大數值會產生更強的模糊。半徑為 0 時外觀不變。

[getGrow](https://reference.aspose.com/slides/java/com.aspose.slides/iblur/#getGrow--) 設定控制效果的可見範圍。設為 `false` 時，模糊會被裁切至原始繪製範圍，包含輪廓。設為 `true` 時，模糊可超出該範圍。無論哪種設定，都不會改變形狀的位置或尺寸。

下表的比較在所有情況下皆使用相同的填色、輪廓與形狀尺寸。上列使用 `grow = false`；下列使用 `grow = true`。

![原始矩形與模糊半徑 5 與 15 點的比較（grow 停用與啟用）](shape_blur_comparison.png)

此 Java 範例建立一個橙色矩形，帶有深藍色輪廓，先套用 5 點模糊，然後再呼叫 [setBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) 以 15 點模糊更新。它會儲存兩個模糊狀態，接著呼叫 [disableBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disableBlurEffect--) 並儲存未模糊的形狀。

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 80, 160, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setColor(new Color(255, 165, 0));
    shape.getLineFormat().getFillFormat().setFillType(FillType.Solid);
    shape.getLineFormat().getFillFormat().getSolidFillColor().setColor(new Color(0, 0, 139));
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

形狀模糊同時影響填色與輪廓。柔化邊緣特效會淡化形狀的邊緣，而陰影模糊僅使陰影變柔。影像轉換特效作用於影像內容；此範例直接在形狀的 effect format 上套用模糊，而不將形狀轉換為影像。

## **套用填充覆蓋**

形狀的 [getFillFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ishape/#getFillFormat--) 方法會返回其基礎填色設定。呼叫 [enableFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#enableFillOverlayEffect--) 可加入第二層填色。使用 [getFillFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ifilloverlay/#getFillFormat--) 於由 [getFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#getFillOverlayEffect--) 取得的覆蓋層，以設定覆蓋顏色。其 [setBlend](https://reference.aspose.com/slides/java/com.aspose.slides/ifilloverlay/#setBlend-int-) 方法接受一個 [FillBlendMode](https://reference.aspose.com/slides/java/com.aspose.slides/fillblendmode/) 值，以控制兩個填色的合成方式。

此範例保留原始藍色矩形作為比較。它在複本上套用實心珊瑚色覆蓋，接著在下一個複本只更改混合模式。最後一個複本則透過呼叫 [disableFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disableFillOverlayEffect--) 移除覆蓋，以顯示基礎填色。

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    IAutoShape original = shapes.addAutoShape(ShapeType.Rectangle, 10, 15, 140, 90);
    original.getFillFormat().setFillType(FillType.Solid);
    original.getFillFormat().getSolidFillColor().setColor(new Color(80, 140, 200));
    original.getLineFormat().getFillFormat().setFillType(FillType.NoFill);

    IShape multiply = shapes.addClone(original);
    multiply.setX(170);
    multiply.getEffectFormat().enableFillOverlayEffect();
    IFillOverlay overlay = multiply.getEffectFormat().getFillOverlayEffect();
    overlay.getFillFormat().setFillType(FillType.Solid);
    overlay.getFillFormat().getSolidFillColor().setColor(new Color(200, 100, 80));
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

在 PowerPoint 中，`Multiply` 會使藍色矩形變暗，`Screen` 會使其變亮。移除覆蓋後，最後的矩形與原始相同。

![PowerPoint 中的四個矩形，從左至右分別為：原始藍色、使用 Multiply 變暗、使用 Screen 變亮，及移除覆蓋後恢復的藍色](fill_overlay_comparison.png)

## **常見問題**

**我可以對同一個形狀套用多個特效嗎？**

是的，您可以在單一形狀上結合不同的特效，例如陰影、反射與發光，以產生更具動態感的外觀。

**我可以對哪些形狀套用特效？**

您可以對各種形狀套用特效，包括自動形狀、圖表、表格、圖片、SmartArt 物件、OLE 物件等。

**我可以對群組形狀套用特效嗎？**

是的，您可以對群組形狀套用特效。該特效會套用於整個群組。