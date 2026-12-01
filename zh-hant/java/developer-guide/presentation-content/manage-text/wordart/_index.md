---
title: 在 Java 中建立與套用 WordArt 效果
linktitle: WordArt
type: docs
weight: 110
url: /zh-hant/java/wordart/
keywords:
- WordArt
- 建立 WordArt
- WordArt 範本
- WordArt 效果
- 陰影效果
- 反射效果
- 發光效果
- WordArt 變形
- 3D 效果
- 外部陰影效果
- 內部陰影效果
- Java
- Aspose.Slides
description: "在 Aspose.Slides for Java 中建立與自訂 WordArt 效果。此一步一步的指南協助開發人員使用 Java 為簡報增添專業文字。"
---
## **概述**

WordArt 效果讓您能以填色、輪廓、陰影、反射、發光、變形和 3D 格式化來設計文字。本文說明如何在未安裝 Microsoft Office 的情況下，使用 Aspose.Slides for Java 在 PowerPoint 簡報中建立和自訂這些效果。

## **建立簡易 WordArt 範本並套用至文字**

以下範例透過設定文字、字型、圖案填充和輪廓，建立簡單的 WordArt 風格。

每個範例都會建立新簡報並在第一張投影片加入矩形；不需要輸入檔案。第一個範例將文字設為「Aspose.Slides」。形狀的位置與尺寸以點 (point) 為單位測量：

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);
    ITextFrame textFrame = autoShape.getTextFrame();

    IPortion portion = textFrame.getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
} finally {
    presentation.dispose();
}
```

將字型設定為 36 點的 Arial Black，以使格式更為顯眼：

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

    IPortion portion = autoShape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
    FontData font = new FontData("Arial Black");
    portion.getPortionFormat().setLatinFont(font);
    portion.getPortionFormat().setFontHeight(36);
} finally {
    presentation.dispose();
}
```

套用 [SmallGrid](https://reference.aspose.com/slides/java/com.aspose.slides/patternstyle/#SmallGrid) 圖案，前景為深橙色、背景為白色，然後加入寬度為 1 點的黑色文字輪廓：

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

    IPortion portion = autoShape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
    FontData font = new FontData("Arial Black");
    portion.getPortionFormat().setLatinFont(font);
    portion.getPortionFormat().setFontHeight(36);

    portion.getPortionFormat().getFillFormat().setFillType(FillType.Pattern);
    Color darkOrange = new Color(255, 140, 0);
    portion.getPortionFormat().getFillFormat().getPatternFormat().getForeColor().setColor(darkOrange);
    portion.getPortionFormat().getFillFormat().getPatternFormat().getBackColor().setColor(Color.WHITE);
    portion.getPortionFormat().getFillFormat().getPatternFormat().setPatternStyle(PatternStyle.SmallGrid);

    portion.getPortionFormat().getLineFormat().setWidth(1);
    portion.getPortionFormat().getLineFormat().getFillFormat().setFillType(FillType.Solid);
    portion.getPortionFormat().getLineFormat().getFillFormat().getSolidFillColor().setColor(Color.BLACK);
} finally {
    presentation.dispose();
}
```

產生的文字：

![The simple WordArt template](WordArt_template.png)

## **套用其他 WordArt 效果**

以下範例示範如何對文字套用陰影、反射、發光、變形與 3D 效果。

### **套用外部陰影效果**

外部陰影透過在文字後方放置陰影來增加深度。您可以自訂其顏色、方向、距離、模糊半徑、比例與傾斜。

此範例呼叫 [enableOuterShadowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#enableOuterShadowEffect--)，設定黑色陰影、4 點模糊半徑、230 度方向與 30 點距離。比例值 100 保持陰影大小，水平傾斜 20 度。Alpha 變換將不透明度設為 32%：

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

    IPortion portion = autoShape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
    FontData font = new FontData("Arial Black");
    portion.getPortionFormat().setLatinFont(font);
    portion.getPortionFormat().setFontHeight(36);

    portion.getPortionFormat().getEffectFormat().enableOuterShadowEffect();
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().getShadowColor().setColor(Color.BLACK);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setScaleHorizontal(100);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setScaleVertical(100);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setBlurRadius(4);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setDirection(230);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setDistance(30);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setSkewHorizontal(20);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().setSkewVertical(0);
    portion.getPortionFormat().getEffectFormat().getOuterShadowEffect().getShadowColor().getColorTransform().add(ColorTransformOperation.SetAlpha, 0.32f);
} finally {
    presentation.dispose();
}
```

產生的文字：

![The Outer Shadow effect](outer_shadow_effect.png)

{{% alert color="info" title="Note" %}}
- 當外部陰影與預設陰影同時使用時，僅套用外部陰影。
- 如果同時使用外部與內部陰影，最終效果會依 PowerPoint 版本而異。例如，在 PowerPoint 2013 中，效果會加倍；而在 PowerPoint 2007 中，僅套用外部陰影。
{{% /alert %}}

### **套用反射效果**

反射會為文字建立鏡像副本。調整其位置、比例、模糊與不透明度即可控制外觀。

此範例呼叫 [enableReflectionEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#enableReflectionEffect--)，以 -100% 的比例垂直翻轉反射。使用 0.5 點模糊半徑與 4.72 點距離。不透明度在 0% 至 60% 的位置間，從 60% 下降至 0.9%：

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

    IPortion portion = autoShape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
    FontData font = new FontData("Arial Black");
    portion.getPortionFormat().setLatinFont(font);
    portion.getPortionFormat().setFontHeight(36);

    portion.getPortionFormat().getEffectFormat().enableReflectionEffect();
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setBlurRadius(0.5);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setDistance(4.72);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setStartPosAlpha(0f);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setEndPosAlpha(60f);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setDirection(90);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setScaleHorizontal(100);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setScaleVertical(-100);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setStartReflectionOpacity(60f);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setEndReflectionOpacity(0.9f);
    portion.getPortionFormat().getEffectFormat().getReflectionEffect().setRectangleAlign(RectangleAlignment.BottomLeft);
} finally {
    presentation.dispose();
}
```

產生的文字：

![The Reflection effect](reflection_effect.png)

如需圖形位置、透明度值與淡入角度的視覺比較，請參見 [控制反射淡入](/slides/zh-hant/java/shape-effect/#control-the-reflection-fade)。

### **套用發光效果**

發光會在文字周圍添加柔和的彩色輪廓。調整其顏色、不透明度與半徑即可控制效果。

此範例呼叫 [enableGlowEffect](https://reference.aspose.com/slides/java/com.aspose.slides/effectformat/#enableGlowEffect--)，套用 54% 不透明度、半徑 7 點的紅色發光：

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

    IPortion portion = autoShape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.setText("Aspose.Slides");
    FontData font = new FontData("Arial Black");
    portion.getPortionFormat().setLatinFont(font);
    portion.getPortionFormat().setFontHeight(36);

    portion.getPortionFormat().getEffectFormat().enableGlowEffect();
    portion.getPortionFormat().getEffectFormat().getGlowEffect().getColor().setColor(Color.RED);
    portion.getPortionFormat().getEffectFormat().getGlowEffect().getColor().getColorTransform().add(ColorTransformOperation.SetAlpha, 0.54f);
    portion.getPortionFormat().getEffectFormat().getGlowEffect().setRadius(7);
} finally {
    presentation.dispose();
}
```

產生的文字：

![The Glow effect](glow_effect.png)

### **套用 WordArt 變形**

WordArt 變形會彎曲、伸展或扭曲文字區塊。

將 [setTransform](https://reference.aspose.com/slides/java/com.aspose.slides/textframeformat/#setTransform-byte-) 設為 [ArchUpPour](https://reference.aspose.com/slides/java/com.aspose.slides/textshapetype/#ArchUpPour) 以將整個文字框向上彎曲：

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);

    ITextFrame textFrame = autoShape.getTextFrame();
    textFrame.setText("Aspose.Slides");
    textFrame.getTextFrameFormat().setTransform(TextShapeType.ArchUpPour);
} finally {
    presentation.dispose();
}
```

產生的文字：

![The WordArt transformation](transform_effect.png)

{{% alert color="info" title="Note" %}}
Aspose.Slides for Java 提供一組預定義的 [變形類型](https://reference.aspose.com/slides/java/com.aspose.slides/textshapetype/)。
{{% /alert %}}

### **套用 3D 效果於圖案與文字**

您可以將 3D 效果套用於圖案或其文字。倒角、擠壓、燈光與相機設定共同決定最終外觀。

以下範例使用 [ThreeDFormat](https://reference.aspose.com/slides/java/com.aspose.slides/threedformat/) 為矩形加入圓形倒角、橙色擠壓與深紅色輪廓。倒角尺寸、擠壓高度、輪廓寬度與深度皆以點為單位。塑膠材質、以 Z 軸旋轉 40 度的平衡燈光以及透視相機定義其外觀：

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);
    autoShape.getTextFrame().setText("Aspose.Slides");

    autoShape.getThreeDFormat().getBevelBottom().setBevelType(BevelPresetType.Circle);
    autoShape.getThreeDFormat().getBevelBottom().setHeight(10.5);
    autoShape.getThreeDFormat().getBevelBottom().setWidth(10.5);

    autoShape.getThreeDFormat().getBevelTop().setBevelType(BevelPresetType.Circle);
    autoShape.getThreeDFormat().getBevelTop().setHeight(12.5);
    autoShape.getThreeDFormat().getBevelTop().setWidth(11);

    Color orange = new Color(255, 165, 0);
    autoShape.getThreeDFormat().getExtrusionColor().setColor(orange);
    autoShape.getThreeDFormat().setExtrusionHeight(6);

    Color darkRed = new Color(139, 0, 0);
    autoShape.getThreeDFormat().getContourColor().setColor(darkRed);
    autoShape.getThreeDFormat().setContourWidth(1.5);

    autoShape.getThreeDFormat().setDepth(3);

    autoShape.getThreeDFormat().setMaterial(MaterialPresetType.Plastic);

    autoShape.getThreeDFormat().getLightRig().setDirection(LightingDirection.Top);
    autoShape.getThreeDFormat().getLightRig().setLightType(LightRigPresetType.Balanced);
    autoShape.getThreeDFormat().getLightRig().setRotation(0, 0, 40);

    autoShape.getThreeDFormat().getCamera().setCameraType(CameraPresetType.PerspectiveContrastingRightFacing);
} finally {
    presentation.dispose();
}
```

產生的圖案：

![The shape 3D effect](shape_3D_effect.png)

此範例透過 [TextFrameFormat.getThreeDFormat](https://reference.aspose.com/slides/java/com.aspose.slides/textframeformat/#getThreeDFormat--) 為文字套用相似的 3D 格式。較小的倒角塑造字母邊緣，擠壓與燈光則為文字增添深度：

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape autoShape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 200);
    ITextFrame textFrame = autoShape.getTextFrame();
    textFrame.setText("Aspose.Slides");

    textFrame.getTextFrameFormat().getThreeDFormat().getBevelBottom().setBevelType(BevelPresetType.Circle);
    textFrame.getTextFrameFormat().getThreeDFormat().getBevelBottom().setHeight(3.5);
    textFrame.getTextFrameFormat().getThreeDFormat().getBevelBottom().setWidth(3.5);

    textFrame.getTextFrameFormat().getThreeDFormat().getBevelTop().setBevelType(BevelPresetType.Circle);
    textFrame.getTextFrameFormat().getThreeDFormat().getBevelTop().setHeight(4);
    textFrame.getTextFrameFormat().getThreeDFormat().getBevelTop().setWidth(4);

    Color orange = new Color(255, 165, 0);
    textFrame.getTextFrameFormat().getThreeDFormat().getExtrusionColor().setColor(orange);
    textFrame.getTextFrameFormat().getThreeDFormat().setExtrusionHeight(6);

    Color darkRed = new Color(139, 0, 0);
    textFrame.getTextFrameFormat().getThreeDFormat().getContourColor().setColor(darkRed);
    textFrame.getTextFrameFormat().getThreeDFormat().setContourWidth(1.5);

    textFrame.getTextFrameFormat().getThreeDFormat().setDepth(3);

    textFrame.getTextFrameFormat().getThreeDFormat().setMaterial(MaterialPresetType.Plastic);

    textFrame.getTextFrameFormat().getThreeDFormat().getLightRig().setDirection(LightingDirection.Top);
    textFrame.getTextFrameFormat().getThreeDFormat().getLightRig().setLightType(LightRigPresetType.Balanced);
    textFrame.getTextFrameFormat().getThreeDFormat().getLightRig().setRotation(0, 0, 40);

    textFrame.getTextFrameFormat().getThreeDFormat().getCamera().setCameraType(CameraPresetType.PerspectiveContrastingRightFacing);
} finally {
    presentation.dispose();
}
```

產生的文字：

![The text 3D effect](text_3D_effect.png)

{{% alert color="info" title="Note" %}}
文字或其圖形套用 3D 效果時，兩者之間的互動遵循特定規則。請考慮同時包含文字與其所在圖形的情境。3D 效果包括物件的 3D 表示以及其所置於的場景。

- 若圖形與文字均設定了場景，圖形的場景優先，文字的場景會被忽略。
- 若圖形本身沒有場景但具有 3D 表示，則使用文字的場景。
- 若圖形根本沒有任何 3D 效果，則視為平面，僅將 3D 效果套用於文字。

此行為與 [ThreeDFormat.getLightRig](https://reference.aspose.com/slides/java/com.aspose.slides/threedformat/#getLightRig--) 與 [ThreeDFormat.getCamera](https://reference.aspose.com/slides/java/com.aspose.slides/threedformat/#getCamera--) 方法相關。
{{% /alert %}}

如欲在保留圖形 3D 格式的同時讓文字保持平面且易讀，請參見 [保持文字平面於 3D 圖形](/slides/zh-hant/java/3d-presentation/) 以比較兩種設定並檢視完整的 Java 範例。

## **常見問題**

**我可以將 WordArt 效果用於不同的字型或文字系統（例如阿拉伯文、中文）嗎？**

可以，Aspose.Slides for Java 支援 Unicode，並可與所有主要字型與文字系統搭配使用。無論使用哪種語言，都能套用陰影、填色與輪廓等 WordArt 效果，僅字型可用性與渲染可能受系統字型影響。

**我可以將 WordArt 效果套用至投影片母片元素嗎？**

可以，您能將 WordArt 效果套用於母片投影片上的圖形，包括標題佔位符、頁腳或背景文字。對母版版面的變更會自動反映至所有相關投影片。

**WordArt 效果會影響簡報檔案大小嗎？**

會略微影響。陰影、發光與漸層填色等 WordArt 效果會因新增的格式化資訊稍微增加檔案大小，但差異通常可忽略不計。

**我可以在未儲存簡報的情況下預覽 WordArt 效果的結果嗎？**

可以，您可使用 [ISlide.getImage](https://reference.aspose.com/slides/java/com.aspose.slides/islide/#getImage--) 將包含 WordArt 的投影片渲染為影像（如 PNG、JPEG），或使用 [IShape.getImage](https://reference.aspose.com/slides/java/com.aspose.slides/ishape/#getImage--) 直接渲染單一圖形。如此即可在記憶體或螢幕上預覽結果，而無需儲存或匯出完整簡報。