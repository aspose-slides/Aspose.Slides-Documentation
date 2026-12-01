---
title: 使用 Java 在簡報中套用圖形效果
linktitle: 圖形效果
type: docs
weight: 30
url: /zh-hant/java/shape-effect/
keywords:
- 圖形效果
- 陰影效果
- 反射效果
- 發光效果
- 柔和邊緣效果
- 效果格式
- PowerPoint
- 簡報
- Java
- Aspose.Slides
description: "使用 Aspose.Slides for Java 轉換您的 PPT 與 PPTX 檔案，透過先進的圖形效果，在數秒內打造引人注目、專業的投影片。"
---
## **簡介**

雖然 PowerPoint 中的效果可用於讓圖形突出，但它們與 [填色](/slides/zh-hant/java/shape-formatting/#gradient-fill) 或輪廓不同。使用 PowerPoint 效果，您可以為圖形建立逼真的反射、擴散圖形的發光等。

![圖形效果](shape-effect.png)

PowerPoint 提供六種可套用於圖形的效果。您可以對同一圖形套用一種或多種效果。

某些效果組合看起來比其他組合更佳。為此，PowerPoint 在 **Preset** 下提供選項。Preset 選項是已知看起來不錯的兩種或多種效果的組合。透過選取預設，您不必浪費時間測試或組合不同效果來找出好看的組合。

Aspose.Slides 在 [EffectFormat](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/) 類別中提供屬性與方法，讓您在 PowerPoint 簡報中對圖形套用相同的效果。

## **套用陰影效果**

Aspose.Slides for Java 支援對圖形套用外部與內部陰影。您可以自訂顏色、方向、距離與模糊半徑，以符合簡報設計。

### **套用外部陰影**

使用外部陰影可讓卡片或面板在投影片背景上突顯。陰影延伸至圖形邊緣之外，營造圖形懸浮於投影片之上的感覺。依需求調整顏色、方向、距離與模糊半徑，以符合範本的光線與樣式。

此 Java 程式碼示範如何對矩形套用 [外部陰影效果](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getOuterShadowEffect--)：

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

![陰影效果](shadow_effect.png)

#### **在圖形旋轉時控制陰影方向**

預設情況下，外部陰影會隨圖形旋轉。若要讓不同旋轉角度的圖形看起來皆來自相同光源，請以 `false` 呼叫 [setRotateShadowWithShape](https://reference.aspose.com/slides/java/com.aspose.slides/ioutershadow/#setRotateShadowWithShape-boolean-)，並使用 [setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ioutershadow/#setDirection-float-) 為陰影設定相同方向。

範例建立兩個藍色箭頭，灰色陰影向右平移 42 點 (0°)。接著複製投影片並將兩個箭頭順時針旋轉 90°。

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

在第二張投影片中，左側箭頭的陰影向下投射，而右側箭頭的陰影仍向右投射。兩個陰影的設定方向皆保留為 0°。

![PowerPoint 在 90° 旋轉前後的呈現。兩個陰影皆起始於右側。旋轉後，左側箭頭的陰影移至下方，右側箭頭的陰影仍在右側。](arrow-shadow-rotation.png)

### **套用內部陰影**

在複製範本的視覺樣式時，可使用內部陰影為卡片或面板營造凹陷效果。外部陰影延伸至圖形之外，使其看起來提升；內部陰影則為其邊緣內側加暗。

先呼叫 [enableInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#enableInnerShadowEffect--)，再使用 [getInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getInnerShadowEffect--) 取得的陰影物件進行設定。較大的模糊半徑會產生較柔和的邊緣。

此 Java 範例建立一個淡藍色卡片，套用深灰色內部陰影，並將其儲存為 PPTX 檔案。陰影方向為 225 度，距離為 7 點，模糊半徑為 6 點：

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

![帶有內部陰影的淡藍色矩形](inner_shadow_effect.png)

若要移除內部陰影，請對圖形的 effect format 呼叫 [disableInnerShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#disableInnerShadowEffect--)。

### **套用、變更與移除預設陰影**

呼叫 [enablePresetShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#enablePresetShadowEffect--)，並使用 [setPreset](https://reference.aspose.com/slides/java/com.aspose.slides/ipresetshadow/#setPreset-int-) 來選取 [PresetShadowType](https://reference.aspose.com/slides/java/com.aspose.slides/presetshadowtype/)。若要切換樣式，只需在同一圖形上變更預設。呼叫 [disablePresetShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disablePresetShadowEffect--) 可移除陰影，同時保留填色與輪廓。

此範例在同一張投影片上並排顯示四個階段。兩個陰影皆平移 10 點。225° 的方向使第一個陰影位於矩形左上方，45° 的方向則讓第二個陰影位於右下方。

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
| ![無陰影](preset_shadow_original.png) | ![左上投射陰影](preset_shadow_top_left.png) | ![右下投射陰影](preset_shadow_bottom_right.png) | ![移除陰影後的無陰影](preset_shadow_removed.png) |

## **套用反射效果**

在 Aspose.Slides for Java 中套用反射效果，只需為圖形加入鏡像反射，並調整距離、透明度與大小等參數。此效果可為簡報增添更精緻的外觀，且透過簡單程式碼即可快速於多個元素上一致套用。

此 Java 程式碼示範如何對圖形套用 [反射效果](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getReflectionEffect--)：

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

![反射效果](reflection_effect.png)

### **控制反射淡出**

[setStartPosAlpha](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setStartPosAlpha-float-) 與 [setEndPosAlpha](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setEndPosAlpha-float-) 指定淡入淡出起始與結束的位置，為相對於漸層距離的百分比。[setStartReflectionOpacity](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setStartReflectionOpacity-float-) 與 [setEndReflectionOpacity](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setEndReflectionOpacity-float-) 則指定這些位置的透明度。例如，位置為 0% 與 50%，不透明度為 80% 與 0% 時，反射從 80% 不透明度開始，在漸層中途完全透明。

[setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setDirection-float-) 設定反射相對於圖形的偏移角度。[setFadeDirection](https://reference.aspose.com/slides/java/com.aspose.slides/ireflection/#setFadeDirection-float-) 設定透明度變化的方向角度。範例將五個反射全部放置於各自矩形下方，且保持比例、距離與模糊相同。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    presentation.getSlideSize().setSize(720, 200, SlideSizeScaleType.DoNotScale);
    ISlide slide = presentation.getSlides().get_Item(0);

    // 起始位置 (%)、結束位置 (%)、起始不透明度 (%)、結束不透明度 (%)、淡出角度 (度)。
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

![同一列中五個有標示的矩形。前四個反射向下淡出，最後一個向右淡出。](reflection_fade.png)

說明從左至右展示五種設定：

- **基線。** 不透明度由 80% 線性下降至 0%，覆蓋整個反射高度。
- **較晚開始。** 上半部保持 80% 不透明度，淡出在中間開始。
- **較早結束。** 反射在中間達到 0% 不透明度，剩餘下半部完全透明。
- **不同不透明度。** 淡出跨越整個高度，從 50% 不透明度開始，以 25% 結束，底部仍可見。
- **水平淡出。** 與最左側基線矩形比較，兩者的反射皆向下偏移 90°。將淡出角度從 90° 改為 0°，即會使漸層向右。

## **套用發光效果**

在 Aspose.Slides for Java 中套用發光效果，只需在圖形周圍加入柔和、發光的光暈，並調整顏色與大小等屬性。此效果可使圖形更為突出，為簡報增添吸引人的視覺元素。實作簡易，僅需少量程式碼即可提升投影片的整體觀感。

此 Java 程式碼示範如何對圖形套用 [發光效果](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getGlowEffect--)：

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

![發光效果](glow_effect.png)

## **套用柔和邊緣效果**

在 Aspose.Slides for Java 中套用柔和邊緣效果，可為圖形的邊緣創建平滑、模糊的過渡。此效果提供更細膩、精緻的外觀，適合需要柔和外觀的設計。您可輕鬆調整半徑等參數，以在簡報中的各種圖形上取得理想效果。

此 Java 程式碼示範如何對圖形套用 [柔和邊緣效果](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#getSoftEdgeEffect--)：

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

![柔和邊緣效果](soft_edges_effect.png)

## **套用模糊效果**

使用圖形模糊可在保持圖形可編輯的同時軟化其填色與輪廓。對圖形的 effect format 呼叫 [setBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) 即可。半徑以點為單位 (1/72 吋)：使用非負值，值越大模糊程度越強。半徑為 0 時外觀不變。

[getGrow](https://reference.aspose.com/slides/java/com.aspose.slides/iblur/#getGrow--) 設定控制效果的可見範圍。`false` 時，模糊被限制在原始繪製範圍內，包含輪廓；`true` 時，模糊可超出該範圍。此設定不會改變圖形的位置或尺寸。

下圖比較在相同填色、輪廓與圖形尺寸下的效果。上排使用 `grow = false`；下排使用 `grow = true`。

![原始矩形與模糊半徑為 5 點與 15 點的比較，分別在關閉與開啟 grow 時呈現](shape_blur_comparison.png)

此 Java 範例建立一個橙色矩形，外框為深藍色，先套用 5 點模糊，然後再次呼叫 [setBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#setBlurEffect-double-boolean-) 改為 15 點模糊，並分別儲存兩個模糊狀態。最後呼叫 [disableBlurEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disableBlurEffect--)，儲存未模糊的圖形。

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

圖形模糊同時影響填色與輪廓。柔和邊緣效果僅淡化圖形邊緣，而陰影模糊則只軟化陰影。本例直接對圖形的 effect format 套用模糊，未將圖形轉換為影像，與影像轉換效果不同。

## **套用填色覆蓋**

圖形的 [getFillFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ishape/#getFillFormat--) 方法可取得其基礎填色設定。呼叫 [enableFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#enableFillOverlayEffect--) 可新增第二層填色。對由 [getFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#getFillOverlayEffect--) 取得的覆蓋層呼叫 [getFillFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ifilloverlay/#getFillFormat--)，即可設定覆蓋顏色。其 [setBlend](https://reference.aspose.com/slides/java/com.aspose.slides/ifilloverlay/#setBlend-int-) 方法接受 [FillBlendMode](https://reference.aspose.com/slides/java/com.aspose.slides/fillblendmode/) 值，以控制兩層填色的混合方式。

範例保留原始藍色矩形作為比較基準。先對副本套用實心珊瑚色覆蓋，接著在下一個副本僅變更混合模式。最後一個副本呼叫 [disableFillOverlayEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffectformat/#disableFillOverlayEffect--) 移除覆蓋，以顯示基礎填色。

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

![PowerPoint 中四個矩形，從左到右依序為：原始藍色、使用 Multiply 變暗、使用 Screen 變亮，以及移除覆蓋後再次呈現藍色](fill_overlay_comparison.png)

## **常見問題**

**我可以對同一圖形套用多種效果嗎？**

可以，您可以將陰影、反射、發光等不同效果組合於單一圖形，以打造更具動感的外觀。

**哪些圖形可以套用效果？**

您可以對各種圖形套用效果，包括自動圖形、圖表、表格、圖片、SmartArt 物件、OLE 物件等。

**我可以對群組圖形套用效果嗎？**

可以，效果會套用於整個群組。