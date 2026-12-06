---
title: 在 Java 中管理簡報主題
linktitle: 簡報主題
type: docs
weight: 10
url: /zh-hant/java/presentation-theme/
keywords:
- PowerPoint 主題
- 簡報主題
- 投影片主題
- 設定主題
- 變更主題
- 管理主題
- 外部主題
- THMX
- 主題顏色
- 附加調色盤
- 主題字型
- 主題樣式
- 主題效果
- PowerPoint
- OpenDocument
- 簡報
- Java
- Aspose.Slides
description: "在 Aspose.Slides for Java 中掌握簡報主題，建立、客製化並轉換具一致品牌形象的 PowerPoint 檔案。"
---
## **簡介**

簡報主題定義了一組協調的顏色、字型、背景樣式、填滿、線條與效果。具備主題感知的物件會參照這些共用定義，而不是將每個視覺屬性儲存為固定值，因而在變更主題時可一次更新許多物件。

在 Aspose.Slides 中，可透過 [Presentation.getMasterTheme](https://reference.aspose.com/slides/java/com.aspose.slides/presentation/) 取得簡報層級的主題。簡報也可以在較低層級包含主題覆寫。母片可透過 [MasterThemeManager.getOverrideTheme](https://reference.aspose.com/slides/java/com.aspose.slides/masterthememanager/) 覆寫簡報主題，而版面或單一投影片可透過 [BaseOverrideThemeManager.getOverrideTheme](https://reference.aspose.com/slides/java/com.aspose.slides/baseoverridethememanager/) 覆寫其繼承的主題。實務上，投影片的實際主題會依照以下繼承鏈解析：簡報主題 → 母片覆寫 → 版面覆寫 → 投影片覆寫。

![主題組成元件：顏色、字型、背景樣式與效果](theme-constituents.png)

以下章節說明最常見的主題工作流程：檢查主題、變更顏色與字型、複製或套用主題、更新背景與效果樣式，以及在繼承與覆寫完成後讀取實際值。

## **檢查主題**

[MasterTheme](https://reference.aspose.com/slides/java/com.aspose.slides/mastertheme/) 物件會透過 [MasterTheme.getColorScheme](https://reference.aspose.com/slides/java/com.aspose.slides/mastertheme/)、[MasterTheme.getFontScheme](https://reference.aspose.com/slides/java/com.aspose.slides/mastertheme/) 與 [MasterTheme.getFormatScheme](https://reference.aspose.com/slides/java/com.aspose.slides/mastertheme/) 暴露主題的顏色方案、字型方案與格式方案。在變更前先檢查這些集合非常有用，特別是當簡報來自外部來源時，樣式條目的數量與內容可能各不相同。

以下範例讀取主要主題屬性，並報告主題中儲存了多少背景、填滿、線條與效果樣式：

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    IMasterTheme theme = presentation.getMasterTheme();
    System.out.println("Theme name: " + theme.getName());
    System.out.println("Accent 1: " + theme.getColorScheme().getAccent1().getColor());
    System.out.println("Major Latin font: " + theme.getFontScheme().getMajor().getLatinFont().getFontName());
    System.out.println("Minor Latin font: " + theme.getFontScheme().getMinor().getLatinFont().getFontName());
    System.out.println("Background fill styles: " + theme.getFormatScheme().getBackgroundFillStyles().size());
    System.out.println("Fill styles: " + theme.getFormatScheme().getFillStyles().size());
    System.out.println("Line styles: " + theme.getFormatScheme().getLineStyles().size());
    System.out.println("Effect styles: " + theme.getFormatScheme().getEffectStyles().size());
} finally {
    presentation.dispose();
}
```

如果檔案使用多個母片，請勿假設每張投影片都有相同的實際主題。檢查與投影片關聯的母片，並在版面或投影片可能有覆寫時，使用本文稍後說明的實際主題工作流程。

### **取得特定顏色的實際填滿與線條樣式**

若要在不將主題樣式套用至圖形的情況下比較主題樣式，請對投影片的主題管理器呼叫 [createThemeEffective](https://reference.aspose.com/slides/java/com.aspose.slides/baseoverridethememanager/#createThemeEffective--)。使用產生的主題的 [getFormatScheme](https://reference.aspose.com/slides/java/com.aspose.slides/ithemeeffectivedata/#getFormatScheme--) 來呼叫 [getFillStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatschemeeffectivedata/#getFillStyles-java.awt.Color-) 與 [getLineStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatschemeeffectivedata/#getLineStyles-java.awt.Color-)。

兩個方法皆使用 `styleColor` 來解析依賴於提供值的顏色。主題可以套用變換以產生較亮或較暗的色階。固定顏色則保持不變。

以下範例比較新簡報預設主題在紅色與藍色下的填滿與線條樣式：

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IThemeEffectiveData theme = slide.getThemeManager().createThemeEffective();
    IFormatSchemeEffectiveData scheme = theme.getFormatScheme();

    for (Color styleColor : new Color[] { Color.RED, Color.BLUE }) {
        System.out.println("Style color: " + styleColor);

        for (IFillFormatEffectiveData fill : scheme.getFillStyles(styleColor)) {
            System.out.println("Fill type: " + fill.getFillType());

            if (fill.getFillType() == FillType.Solid) {
                System.out.println("  Color: " + fill.getSolidFillColor());
            } else if (fill.getFillType() == FillType.Gradient) {
                for (IGradientStopEffectiveData stop : fill.getGradientFormat().getGradientStops()) {
                    System.out.println("  Gradient stop color: " + stop.getColor());
                }
            }
        }

        for (ILineFormatEffectiveData line : scheme.getLineStyles(styleColor)) {
            ILineFillFormatEffectiveData fill = line.getFillFormat();
            System.out.println("Line width: " + line.getWidth() + " pt, fill type: " + fill.getFillType());

            if (fill.getFillType() == FillType.Solid) {
                System.out.println("  Color: " + fill.getSolidFillColor());
            } else if (fill.getFillType() == FillType.Gradient) {
                for (IGradientStopEffectiveData stop : fill.getGradientFormat().getGradientStops()) {
                    System.out.println("  Gradient stop color: " + stop.getColor());
                }
            }
        }
    }
} finally {
    presentation.dispose();
}
```

在預設主題中，從紅色切換至藍色會變更實心填滿顏色、漸層停止顏色與線條顏色。線條寬度仍保持 0.75、2 與 3 點不變。其他主題可能產生不同結果。

這些方法會在不變更主題或將樣式指定給圖形的情況下檢查實際主題樣式。局部格式化可覆寫這些樣式。若要檢查圖形的最終外觀，請參閱 [Shape Effective Properties](/slides/zh-hant/java/shape-effective-properties/)。

## **變更主題顏色**

具備主題感知的填滿、線條與文字可以參照 [SchemeColor](https://reference.aspose.com/slides/java/com.aspose.slides/schemecolor/) 列舉中的邏輯顏色。當您變更 [IColorScheme](https://reference.aspose.com/slides/java/com.aspose.slides/icolorscheme/) 中對應的條目時，所有仍參照該主題顏色的物件都會以新值重新解析。使用直接 RGB 顏色的物件不會因主題顏色更新而改變。

以下端對端範例建立一個使用 `Accent4` 的圖形，將主題的 `Accent4` 顏色變更為紅色，儲存簡報，重新開啟，並列印實際填滿顏色：

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 10, 100, 100);
    shape.getFillFormat().setFillType(FillType.Solid);
    shape.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4);

    presentation.getMasterTheme().getColorScheme().getAccent4().setColor(Color.RED);

    presentation.save("theme-color.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

Presentation savedPresentation = new Presentation("theme-color.pptx");
try {
    ISlide savedSlide = savedPresentation.getSlides().get_Item(0);

    IShape savedShape = savedSlide.getShapes().get_Item(0);
    IFillFormatEffectiveData effectiveFill = savedShape.getFillFormat().getEffective();
    System.out.println("Effective fill color: " + effectiveFill.getSolidFillColor());
} finally {
    savedPresentation.dispose();
}
```

因為矩形仍連結至 `Accent4`，在變更主題後其可見顏色變為紅色。如果您在圖形上以直接顏色取代了該方案顏色，之後對 `Accent4` 的變更就不會再影響該填滿。

### **使用附加調色盤的顏色**

PowerPoint 會透過套用顏色變換，從主題顏色衍生較亮與較暗的變體。Aspose.Slides 透過 [ColorTransformOperation](https://reference.aspose.com/slides/java/com.aspose.slides/colortransformoperation/) 列舉公開這些變換。

![主要主題顏色與從附加調色盤產生的較亮與較暗顏色](additional-palette-colors.png)

**1** - 主要主題顏色。  
**2** - 由主要主題顏色產生的較亮與較暗變體。

以下範例建立六個以 `Accent4` 為基礎的矩形，對其中五個套用亮度變換，並儲存結果：

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IShape shape1 = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 10, 50, 50);
    shape1.getFillFormat().setFillType(FillType.Solid);
    shape1.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4);

    IShape shape2 = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 70, 50, 50);
    shape2.getFillFormat().setFillType(FillType.Solid);
    shape2.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4);
    shape2.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.2f);
    shape2.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.AddLuminance, 0.8f);

    IShape shape3 = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 130, 50, 50);
    shape3.getFillFormat().setFillType(FillType.Solid);
    shape3.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4);
    shape3.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.4f);
    shape3.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.AddLuminance, 0.6f);

    IShape shape4 = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 190, 50, 50);
    shape4.getFillFormat().setFillType(FillType.Solid);
    shape4.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4);
    shape4.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.6f);
    shape4.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.AddLuminance, 0.4f);

    IShape shape5 = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 250, 50, 50);
    shape5.getFillFormat().setFillType(FillType.Solid);
    shape5.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4);
    shape5.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.75f);

    IShape shape6 = slide.getShapes().addAutoShape(ShapeType.Rectangle, 10, 310, 50, 50);
    shape6.getFillFormat().setFillType(FillType.Solid);
    shape6.getFillFormat().getSolidFillColor().setSchemeColor(SchemeColor.Accent4);
    shape6.getFillFormat().getSolidFillColor().getColorTransform().add(ColorTransformOperation.MultiplyLuminance, 0.5f);

    presentation.save("theme-color-palette.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

這些變體仍以主題顏色為基礎。如果稍後變更 `Accent4`，變換後的顏色會根據新的 `Accent4` 值重新計算。

### **將 `SchemeColor` 值對映至 `IColorScheme` 插槽**

[SchemeColor](https://reference.aspose.com/slides/java/com.aspose.slides/schemecolor/) 列舉使用 `Text1`、`Background1`、`Text2` 與 `Background2`，而 [IColorScheme](https://reference.aspose.com/slides/java/com.aspose.slides/icolorscheme/) 則以 `Dark1`、`Light1`、`Dark2`、`Light2` 曝露相同的主題插槽。對映固定如下：

* `Text1` = `Dark1`
* `Background1` = `Light1`
* `Text2` = `Dark2`
* `Background2` = `Light2`

這些是相同主題插槽的別名；它們不是會動態相互轉換的值。

## **變更主題字型**

主題字型方案包含標題的主要字型集合與內文的次要字型集合。[IFontScheme.getMajor](https://reference.aspose.com/slides/java/com.aspose.slides/ifontscheme/) 與 [IFontScheme.getMinor](https://reference.aspose.com/slides/java/com.aspose.slides/ifontscheme/) 方法會暴露這兩個集合。

PowerPoint 相容的主題字型識別碼可在文字格式設定中使用：

* `+mn-lt` - 內文字型 Latin（次要 Latin 字型）
* `+mj-lt` - 標題字型 Latin（主要 Latin 字型）
* `+mn-ea` - 內文字型 East Asian（次要 East Asian 字型）
* `+mj-ea` - 標題字型 East Asian（主要 East Asian 字型）
* `+mn-cs` - 內文字型 Complex Script（次要 Complex Script 字型）
* `+mj-cs` - 標題字型 Complex Script（主要 Complex Script 字型）

以下範例建立一個使用主要 Latin 主題字型的標題與一個使用次要 Latin 主題字型的內文，然後變更主題字型並儲存結果：

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape heading = slide.getShapes().addAutoShape(ShapeType.Rectangle, 40, 40, 500, 60);
    heading.getTextFrame().setText("Theme heading");
    heading.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0).getPortionFormat().setLatinFont(new FontData("+mj-lt"));

    IAutoShape body = slide.getShapes().addAutoShape(ShapeType.Rectangle, 40, 120, 500, 60);
    body.getTextFrame().setText("Theme body text");
    body.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0).getPortionFormat().setLatinFont(new FontData("+mn-lt"));

    presentation.getMasterTheme().getFontScheme().getMajor().setLatinFont(new FontData("Aptos Display"));
    presentation.getMasterTheme().getFontScheme().getMinor().setLatinFont(new FontData("Arial"));

    presentation.save("theme-fonts.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

標題遵循主要字型，內文則遵循次要字型。若文字使用了明確的字型名稱而非主題識別碼，則不會在主題字型方案變更時自動切換。

主要與次要字型集合亦可包含針對個別書寫系統（如西里爾文、阿拉伯文、日文、喬治亞文與 Thaana）的字型映射。若要檢查、加入、取代或移除這些映射，請參閱 [Script-Specific Theme Fonts](/slides/zh-hant/java/script-specific-font-mappings/)。

{{% alert color="info" title="Tip" %}}
欲取得更多有關簡報字型的資訊，請參閱 [PowerPoint Fonts](/slides/zh-hant/java/powerpoint-fonts/)。
{{% /alert %}}

### **解析主題字型參照**

檢查文字時，[IFontData.getFontName](https://reference.aspose.com/slides/java/com.aspose.slides/ifontdata/#getFontName--) 可能會回傳如 `+mn-lt` 的主題參照，而非字型族名稱。請以適當的 [IThemeEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ithemeeffectivedata/) 呼叫 [IFontData.getFontName](https://reference.aspose.com/slides/java/com.aspose.slides/ifontdata/#getFontName-com.aspose.slides.IThemeEffectiveData-) 以解析該參照。`+mj` 與 `+mn` 前綴分別選取主要與次要字型集合；`-lt`、`-ea`、`-cs` 後綴則分別選取它們的 Latin、East Asian 與 Complex Script 字型。

取得實際主題可於套用於欲檢查文字之物件上呼叫 [IThemeable.createThemeEffective](https://reference.aspose.com/slides/java/com.aspose.slides/ithemeable/#createThemeEffective--)。對於投影片上的普通文字，請在投影片上呼叫此方法，使其情境包含該投影片繼承的主題與本地覆寫。檢查版面或母片本身時，則使用其自身的實際主題。請勿假設第一個母片的主題會套用至所有投影片。

以下範例建立一段明確參照次要 Latin 字型的文字。透過 [IOverrideTheme.initFontSchemeFromInherited](https://reference.aspose.com/slides/java/com.aspose.slides/ioverridetheme/#initFontSchemeFromInherited--) 初始化投影片字型方案，並將主要與次要 Latin 家族設定為 `Arial` 與 `Calibri`，使結果在未提供輸入檔案時仍可重現。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IOverrideTheme theme = slide.getThemeManager().getOverrideTheme();
    theme.initFontSchemeFromInherited();
    theme.getFontScheme().getMajor().setLatinFont(new FontData("Arial"));
    theme.getFontScheme().getMinor().setLatinFont(new FontData("Calibri"));

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 20, 20, 400, 60);
    shape.getTextFrame().setText("Text using the minor theme font");

    IPortion portion = shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.getPortionFormat().setLatinFont(new FontData("+mn-lt"));

    IFontData font = portion.getPortionFormat().getLatinFont();
    IThemeEffectiveData effectiveTheme = slide.createThemeEffective();
    System.out.println(font.getFontName() + " -> " + font.getFontName(effectiveTheme));

    FontData explicitFont = new FontData("Verdana");
    System.out.println(explicitFont.getFontName() + " -> " + explicitFont.getFontName(effectiveTheme));
} finally {
    presentation.dispose();
}
```

輸出為 `+mn-lt -> Calibri` 後接 `Verdana -> Verdana`。儲存的參照保持不變，僅回傳明確的家族名稱。如改用 `+mj-lt`，則會解析為此主題中的 `Arial`。

解析主題參照會找出字型族是由主題指定的，但不會檢查字型可用性或在渲染期間替代或字形回退後實際使用的字型檔案。相關說明請參閱 [Font Selection Sequence](/slides/zh-hant/java/font-selection-sequence/) 與 [Font Substitution](/slides/zh-hant/java/font-substitution/)。

## **複製或套用主題**

以下工作流程解決不同的主題相關問題。

### **將外部主題套用至依賴特定母片的投影片**

當您有 PowerPoint 主題檔 (`.thmx`) 並想重新設計所有依賴特定母片的投影片時，請使用 [IMasterSlide.applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/java/com.aspose.slides/imasterslide/)。從 [Presentation.getMasters](https://reference.aspose.com/slides/java/com.aspose.slides/presentation/) 集合中選取母片（該集合實作 [IMasterSlideCollection](https://reference.aspose.com/slides/java/com.aspose.slides/imasterslidecollection/)），將主題檔路徑傳遞給此方法。

此方法執行以下操作：

1. 以選取的母片為基礎建立新母片。
1. 將外部主題套用至新母片。
1. 將先前依賴於選取母片的所有投影片指派給新母片。
1. 回傳新建立的 [IMasterSlide](https://reference.aspose.com/slides/java/com.aspose.slides/imasterslide/)。

以下範例將外部主題套用至依賴第一個母片的投影片，並儲存簡報：

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("presentation.pptx");
try {
    IMasterSlide selectedMaster = presentation.getMasters().get_Item(0);

    IMasterSlide themedMaster = selectedMaster.applyExternalThemeToDependingSlides("corporate-theme.thmx");
    System.out.println("Created master: " + themedMaster.getName());

    presentation.save("presentation-with-external-theme.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

無效、受損或不支援的主題可能會拋出 [PptxReadException](https://reference.aspose.com/slides/java/com.aspose.slides/pptxreadexception/)。請驗證使用者提供的路徑、處理檔案系統存取失敗，並僅在成功套用主題後才儲存簡報。

只有依賴於所選母片的投影片會被重新指派。與其他母片關聯的投影片會保留其既有母片與主題。具備主題感知的顏色、字型、填滿、線條、背景與效果會相對於外部主題重新解析。直接指定的顏色、字型、填滿與其他明確格式可能保持不變。版面層級與投影片層級的覆寫亦可能優先於從新母片繼承的值。

主題可能參照執行環境中不存在的字型。為確保一致的渲染與匯出，請安裝所需字型、透過 [custom font sources](/slides/zh-hant/java/custom-font/) 提供，或設定 [font substitution](/slides/zh-hant/java/font-substitution/)。

這是一個直接的母片層級工作流程：方法接受 `.thmx` 檔案路徑，且不需要手動建立投影片層級或版面層級的主題覆寫。

### **在多母片簡報中套用不同的外部主題**

當事先不知道相關母片時，可透過 [ISlide.getLayoutSlide](https://reference.aspose.com/slides/java/com.aspose.slides/islide/) 及 [ILayoutSlide.getMasterSlide](https://reference.aspose.com/slides/java/com.aspose.slides/ilayoutslide/) 從代表性投影片取得母片。套用任何主題前請先儲存原始母片參考，因為每次呼叫都會在簡報中建立另一個母片。

以下範例使用兩個區段的投影片找出其母片，並分別對每個群組套用不同的外部主題：

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("multi-master-presentation.pptx");
try {
    if (presentation.getSlides().size() < 5) {
        System.out.println("The presentation does not contain the expected representative slides.");
    } else {
        IMasterSlide firstGroupMaster = presentation.getSlides().get_Item(0).getLayoutSlide().getMasterSlide();
        IMasterSlide secondGroupMaster = presentation.getSlides().get_Item(4).getLayoutSlide().getMasterSlide();

        if (firstGroupMaster.getSlideId() == secondGroupMaster.getSlideId()) {
            System.out.println("The representative slides use the same master.");
        } else {
            IMasterSlide firstThemedMaster = firstGroupMaster.applyExternalThemeToDependingSlides("blue-theme.thmx");
            IMasterSlide secondThemedMaster = secondGroupMaster.applyExternalThemeToDependingSlides("green-theme.thmx");

            System.out.println("First themed master: " + firstThemedMaster.getName());
            System.out.println("Second themed master: " + secondThemedMaster.getName());

            presentation.save("multi-master-with-external-themes.pptx", SaveFormat.Pptx);
        }
    }
} finally {
    presentation.dispose();
}
```

第一次呼叫僅影響依賴 `firstGroupMaster` 的投影片；第二次呼叫僅影響依賴 `secondGroupMaster` 的投影片。屬於其他母片的投影片不會被重新樣式化。

### **在搬移投影片時保留來源主題**

若要將投影片搬移至另一個簡報且保留其原始設計，請使用 [IMasterSlideCollection.addClone](https://reference.aspose.com/slides/java/com.aspose.slides/imasterslidecollection/) 將來源母片克隆至目標簡報，接著使用 [ISlideCollection.addClone](https://reference.aspose.com/slides/java/com.aspose.slides/islidecollection/) 以及已克隆的母片克隆投影片。這會將母片、其版面與相關主題一併帶入。

```java
import com.aspose.slides.*;

Presentation source = new Presentation("source-theme.pptx");
try {
    Presentation target = new Presentation("target.pptx");
    try {
        ISlide sourceSlide = source.getSlides().get_Item(0);

        IMasterSlide sourceMaster = sourceSlide.getLayoutSlide().getMasterSlide();
        IMasterSlide clonedMaster = target.getMasters().addClone(sourceMaster);

        target.getSlides().addClone(sourceSlide, clonedMaster, true);

        target.save("theme-preserved.pptx", SaveFormat.Pptx);
    } finally {
        target.dispose();
    }
} finally {
    source.dispose();
}
```

當必須讓來源投影片在目標簡報中保持相同外觀時，這是首選工作流程。僅將內容克隆至不相關的目標母片可能會改變受主題驅動的顏色、字型、背景與效果。

### **將主題值套用至已有投影片**

若目標投影片必須保留其目前的母片與版面，可從來源主題初始化投影片層級的覆寫。使用 [OverrideTheme.initColorSchemeFrom](https://reference.aspose.com/slides/java/com.aspose.slides/overridetheme/)、[OverrideTheme.initFontSchemeFrom](https://reference.aspose.com/slides/java/com.aspose.slides/overridetheme/) 與 [OverrideTheme.initFormatSchemeFrom](https://reference.aspose.com/slides/java/com.aspose.slides/overridetheme/) 方法將三大主題元件複製至覆寫。

```java
import com.aspose.slides.*;

Presentation source = new Presentation("source-theme.pptx");
try {
    Presentation target = new Presentation("target.pptx");
    try {
        ISlide targetSlide = presentation.getSlides().get_Item(0);

        IOverrideTheme overrideTheme = targetSlide.getThemeManager().getOverrideTheme();
        overrideTheme.initColorSchemeFrom(source.getMasterTheme().getColorScheme());
        overrideTheme.initFontSchemeFrom(source.getMasterTheme().getFontScheme());
        overrideTheme.initFormatSchemeFrom(source.getMasterTheme().getFormatScheme());

        target.save("theme-applied-to-slide.pptx", SaveFormat.Pptx);
    } finally {
        target.dispose();
    }
} finally {
    source.dispose();
}
```

此做法會變更該投影片使用的主題，而不會影響其他投影片繼承的主題。若要移除本地覆寫並回復至繼承值，請呼叫 [OverrideTheme.clear](https://reference.aspose.com/slides/java/com.aspose.slides/overridetheme/)。

### **將主題覆寫套用至版面**

版面層級的覆寫會影響使用該版面的投影片，除非特定投影片有自己的覆寫。相同的初始化方法可透過 [LayoutSlideThemeManager](https://reference.aspose.com/slides/java/com.aspose.slides/layoutslidethememanager/) 使用：

```java
import com.aspose.slides.*;

Presentation source = new Presentation("source-theme.pptx");
try {
    Presentation target = new Presentation("target.pptx");
    try {
        ISlide targetSlide = presentation.getSlides().get_Item(0);

        ILayoutSlide targetLayout = targetSlide.getLayoutSlide();
        IOverrideTheme overrideTheme = targetLayout.getThemeManager().getOverrideTheme();
        overrideTheme.initColorSchemeFrom(source.getMasterTheme().getColorScheme());
        overrideTheme.initFontSchemeFrom(source.getMasterTheme().getFontScheme());
        overrideTheme.initFormatSchemeFrom(source.getMasterTheme().getFormatScheme());

        target.save("theme-applied-to-layout.pptx", SaveFormat.Pptx);
    } finally {
        target.dispose();
    }
} finally {
    source.dispose();
}
```

當多個版面與投影片應共享相同的基礎設計時，使用母片或簡報層級的主題；當單一版面家族需要不同樣式時，使用版面覆寫；僅在真正例外時才使用投影片覆寫。過度的投影片層級覆寫會使之後的全域主題變更難以預測。

<!-- visual-explanation:presentation-theme:start -->
[![母片主題供應兩個版面；版面覆寫影響其投影片，除非投影片有更局部的覆寫。](visual-presentation-theme-20ad12f2193b.svg)](visual-presentation-theme-20ad12f2193b.svg)

*版面覆寫會套用至使用該版面的投影片，除非投影片自行提供覆寫。主題式的值遵循其解析後的方案；明確格式化的物件則可保留其本地外觀。請將覆寫限制在預期的設計例外範圍內。*
<!-- visual-explanation:presentation-theme:end -->

## **更新主題背景樣式**

主題的背景填滿儲存在 [IFormatScheme.getBackgroundFillStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatscheme/) 中。PowerPoint 在 UI 中可以呈現比此集合實際儲存的填充定義更多的背景選項，因為 UI 能將主題填充與主題顏色以及其他樣式參照組合。

![PowerPoint 的簡報主題背景樣式畫廊](presentation-design_8.png)

在使用背景樣式前，請檢查儲存的集合與目前的 [Background.getStyleIndex](https://reference.aspose.com/slides/java/com.aspose.slides/background/)。`0` 代表沒有主題填充；正數則是主題背景樣式參照。這與直接以 Java 集合索引不同，`get_Item(0)` 代表第一個儲存項目。請勿假設每個簡報都有相同數量的背景填充樣式。

以下範例報告可用的背景填充計數，將一個主題背景參照指派給第一個母片，並儲存簡報：

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    IFillFormatCollection backgroundStyles = presentation.getMasterTheme().getFormatScheme().getBackgroundFillStyles();
    System.out.println("Background fill styles: " + backgroundStyles.size());
    if (backgroundStyles.size() == 0) {
        throw new IllegalStateException("The presentation theme does not contain background fill styles.");
    }

    IMasterSlide masterSlide = presentation.getMasters().get_Item(0);
    masterSlide.getBackground().setType(BackgroundType.Themed);
    masterSlide.getBackground().setStyleIndex(1);

    presentation.save("theme-background.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

可見結果取決於母片參考的主題條目以及版面或投影片層級可能的背景覆寫。若投影片使用了自己的背景，僅變更母片背景可能不會影響該投影片。需要取得繼承後最終背景時，請使用 [Background.getEffective](https://reference.aspose.com/slides/java/com.aspose.slides/background/)。

{{% alert color="warning" title="Warning" %}}
請勿將樣式索引視為零基的集合索引。另外，避免硬編碼某個檔案的樣式編號，並假設在另一個檔案中有相同外觀；主題樣式定義是依簡報而異的。
{{% /alert %}}

{{% alert color="info" title="Tip" %}}
欲取得直接的背景格式化與背景繼承說明，請參閱 [Presentation Background](/slides/zh-hant/java/presentation-background/)。
{{% /alert %}}

## **更新主題效果**

主題格式方案包含分別的填充、線條與效果樣式集合，分別透過 [IFormatScheme.getFillStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatscheme/)、[IFormatScheme.getLineStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatscheme/)、[IFormatScheme.getEffectStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatscheme/) 暴露。一般 Office 主題常包含三個主要樣式條目，視覺上對應微妙、適中與強烈的格式化，但程式碼應自行檢查每個集合，而非假設固定數量。

![對同一圖形套用微妙、適中與強烈的主題效果](presentation-design_10.png)

在 Java 中存取這些集合時，集合索引為零基：`get_Item(0)` 為第一個儲存的樣式，`get_Item(2)` 為第三個。圖形的樣式參照索引是另一概念，透過 [IShapeStyle](https://reference.aspose.com/slides/java/com.aspose.slides/ishapestyle/) 暴露。修改主題樣式會影響參照該主題樣式的圖形；直接格式化的圖形可能保持不變。

以下範例檢查必要的樣式條目是否存在，變更第一個線條樣式、變更第三個填充樣式，並在第三個效果樣式中啟用外部陰影，最後儲存結果：

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation("Subtle_Moderate_Intense.pptx");
try {
    IFormatScheme formatScheme = presentation.getMasterTheme().getFormatScheme();
    if (formatScheme.getLineStyles().size() < 1 || formatScheme.getFillStyles().size() < 3 || formatScheme.getEffectStyles().size() < 3) {
        throw new IllegalStateException("The theme does not contain the style entries required by this example.");
    }
    formatScheme.getLineStyles().get_Item(0).getFillFormat().setFillType(FillType.Solid);
    formatScheme.getLineStyles().get_Item(0).getFillFormat().getSolidFillColor().setColor(Color.RED);
    formatScheme.getFillStyles().get_Item(2).setFillType(FillType.Solid);
    formatScheme.getFillStyles().get_Item(2).getSolidFillColor().setColor(new Color(34, 139, 34));
    IEffectFormat effectFormat = formatScheme.getEffectStyles().get_Item(2).getEffectFormat();
    effectFormat.enableOuterShadowEffect();
    effectFormat.getOuterShadowEffect().setDistance(10f);

    presentation.save("theme-effects.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

對於參照這些插槽的圖形而言，第一個主題線條樣式會變為紅色，第三個主題填充樣式會變為實心森林綠，第三個效果樣式會新增距離為 10 點的外部陰影。最終視覺結果仍取決於每個圖形參照的樣式插槽以及直接格式化是否覆寫主題。

![變更線條、填充與陰影設定後的主題效果樣式](presentation-design_11.png)

## **為圖形選取主題填充與線條樣式**

圖形可透過 [IShapeStyle.setFillStyleIndex](https://reference.aspose.com/slides/java/com.aspose.slides/ishapestyle/#setFillStyleIndex-short-) 與 [IShapeStyle.setLineStyleIndex](https://reference.aspose.com/slides/java/com.aspose.slides/ishapestyle/#setLineStyleIndex-int-) 個別選取其填充與輪廓。對於任一方法，索引 `1` 會選取相應主題集合的第一個條目（`get_Item(0)`），索引 `2` 則選取第二個（`get_Item(1)`）。

以下範例在新簡報的預設主題中設定兩個填充樣式（金色與天藍）與兩個線條樣式（深藍 6 pt 與深紅 12 pt），並在三個階段儲存投影片，以便在 PowerPoint 中比較結果：

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    IFormatScheme styles = presentation.getMasterTheme().getFormatScheme();

    IFillFormat goldFill = styles.getFillStyles().get_Item(0);
    goldFill.setFillType(FillType.Solid);
    goldFill.getSolidFillColor().setColor(new Color(255, 215, 0));
    IFillFormat blueFill = styles.getFillStyles().get_Item(1);
    blueFill.setFillType(FillType.Solid);
    blueFill.getSolidFillColor().setColor(new Color(135, 206, 235));

    ILineFormat thinLine = styles.getLineStyles().get_Item(0);
    thinLine.getFillFormat().setFillType(FillType.Solid);
    thinLine.getFillFormat().getSolidFillColor().setColor(new Color(0, 0, 139));
    thinLine.setWidth(6);
    ILineFormat thickLine = styles.getLineStyles().get_Item(1);
    thickLine.getFillFormat().setFillType(FillType.Solid);
    thickLine.getFillFormat().getSolidFillColor().setColor(new Color(139, 0, 0));
    thickLine.setWidth(12);

    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();
    IAutoShape left = shapes.addAutoShape(ShapeType.Rectangle, 100, 205, 200, 130);
    IAutoShape right = shapes.addAutoShape(ShapeType.Rectangle, 420, 205, 200, 130);
    left.getShapeStyle().setFillStyleIndex((short) 1);
    right.getShapeStyle().setFillStyleIndex((short) 2);
    left.getShapeStyle().setLineStyleIndex(1);
    right.getShapeStyle().setLineStyleIndex(1);
    presentation.save("01-initial.pptx", SaveFormat.Pptx);

    right.getShapeStyle().setLineStyleIndex(2);
    presentation.save("02-line-changed.pptx", SaveFormat.Pptx);

    goldFill.getSolidFillColor().setColor(new Color(46, 139, 87));
    presentation.save("03-theme-changed.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

| 初始樣式 | 變更右側輪廓 | 編輯第一個主題填充 |
|:---:|:---:|:---:|
| ![金色與天藍矩形，配有相同的細深藍輪廓](theme-style-initial.png) | ![天藍矩形現在有粗深紅輪廓](theme-style-line-changed.png) | ![左側矩形現在變成綠色，兩個輪廓保持不變](theme-style-fill-changed.png) |

變更不同的線條樣式僅會改變右側矩形的輪廓。編輯第一個主題填充會更新所有使用該填充的圖形，此例中僅左側矩形變為綠色。

在現有圖形上，局部的填充顏色、線條顏色或線寬可覆寫該主題樣式的相應部分。如果變更樣式索引後沒有可見效果，請檢查圖形的 [direct formatting](/slides/zh-hant/java/shape-formatting/)。

## **判斷實際實心填充是否使用主題顏色**

填充可以直接儲存在物件上，或繼承自段落、版面、母片、主題樣式或其他格式層級。呼叫 [IFillFormat.getEffective](https://reference.aspose.com/slides/java/com.aspose.slides/ifillformat/) 以將此階層解析成不可變的 [IFillFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ifillformateffectivedata/)。首先檢查 [IFillFormatEffectiveData.getFillType](https://reference.aspose.com/slides/java/com.aspose.slides/ifillformateffectivedata/)；只有在回傳 `FillType.Solid` 時才應讀取實心填充屬性。

對於實心填充，[IFillFormatEffectiveData.getSolidFillColor](https://reference.aspose.com/slides/java/com.aspose.slides/ifillformateffectivedata/) 會在繼承、主題查找與顏色變換後返回最終渲染的 RGB 值。[IFillFormatEffectiveData.getSolidFillSchemeColor](https://reference.aspose.com/slides/java/com.aspose.slides/ifillformateffectivedata/) 會返回相對應的邏輯 [SchemeColor](https://reference.aspose.com/slides/java/com.aspose.slides/schemecolor/) 插槽，如 `Text1` 或 `Accent6`。`SchemeColor.NotDefined` 表示實際實心填充並非基於方案顏色。在填充僅為主題顏色或直接 RGB 顏色的工作流程中，此值即識別為直接 RGB 填充。

不要僅以本地的 [IColorFormat.getSchemeColor](https://reference.aspose.com/slides/java/com.aspose.slides/icolorformat/) 值來分類填充。例如，文字片段可能沒有本地定義的方案顏色，因此其本地值為 `NotDefined`，但其實際填充可能繼承自主題顏色，最終解析為 `Text1` 或 `Accent6`。相對地，`getSolidFillSchemeColor` 告訴您是哪個邏輯主題插槽產生了實際顏色，但不會告訴您該插槽來自物件、段落、版面、母片或其他層級。

以下範例載入簡報，稽核圖形填充與文字片段填充，列印每個最終 RGB 值與相關方案顏色，並標記不會追蹤主題顏色變更的實心填充：

```java
import com.aspose.slides.*;
import java.awt.Color;
import java.util.function.BiConsumer;

BiConsumer<String, IFillFormat> auditFill = (objectName, localFill) -> {
    IFillFormatEffectiveData effectiveFill = localFill.getEffective();

    if (effectiveFill.getFillType() != FillType.Solid) {
        System.out.println(objectName + ": fill type = " + effectiveFill.getFillType() + "; not a solid fill.");
        return;
    }

    Color rgb = effectiveFill.getSolidFillColor();
    int effectiveSchemeColor = effectiveFill.getSolidFillSchemeColor();
    int localSchemeColor = localFill.getSolidFillColor().getSchemeColor();

    System.out.printf("%s: RGB = #%02X%02X%02X%n", objectName, rgb.getRed(), rgb.getGreen(), rgb.getBlue());
    System.out.println(objectName + ": local scheme = " + localSchemeColor + ", effective scheme = " + effectiveSchemeColor);

    if (effectiveSchemeColor == SchemeColor.NotDefined) {
        System.out.println(objectName + ": direct RGB or another non-scheme fill; audit as theme-independent.");
    } else {
        System.out.println(objectName + ": theme-dependent through " + effectiveSchemeColor + ".");
    }
};

Presentation presentation = new Presentation("input.pptx");
try {
    int slideCount = presentation.getSlides().size();
    for (int slideIndex = 0; slideIndex < slideCount; slideIndex++) {
        ISlide slide = presentation.getSlides().get_Item(slideIndex);

        int shapeCount = slide.getShapes().size();
        for (int shapeIndex = 0; shapeIndex < shapeCount; shapeIndex++) {
            IShape shape = slide.getShapes().get_Item(shapeIndex);
            String shapeName = "Slide " + (slideIndex + 1) + ", shape " + (shapeIndex + 1);
            auditFill.accept(shapeName, shape.getFillFormat());

            if (shape instanceof IAutoShape) {
                IAutoShape autoShape = (IAutoShape) shape;
                int paragraphCount = autoShape.getTextFrame().getParagraphs().getCount();
                for (int paragraphIndex = 0; paragraphIndex < paragraphCount; paragraphIndex++) {
                    IParagraph paragraph = autoShape.getTextFrame().getParagraphs().get_Item(paragraphIndex);

                    int portionCount = paragraph.getPortions().getCount();
                    for (int portionIndex = 0; portionIndex < portionCount; portionIndex++) {
                        IPortion portion = paragraph.getPortions().get_Item(portionIndex);
                        String portionName = shapeName + ", paragraph " + (paragraphIndex + 1) + ", portion " + (portionIndex + 1);
                        auditFill.accept(portionName, portion.getPortionFormat().getFillFormat());
                    }
                }
            }
        }
    }
} finally {
    presentation.dispose();
}
```

`NotDefined` 分支會提供一份稽核清單，列出在變更主題顏色插槽時不會回應的實心填充。當簡報必須遵循新的品牌調色盤時，請檢查這些物件。報告的 RGB 值仍顯示目前外觀，而方案值說明該外觀是否與主題相連。

實際格式物件是快照。變更簡報主題、主題覆寫或任何繼承格式後，請再次呼叫 `getEffective`，並在比較或報告顏色前讀取新的 `IFillFormatEffectiveData` 物件。

## **讀取實際主題值**

原始主題物件會告訴您在特定層級定義了什麼。實際值則告訴您投影片或圖形在繼承與本地覆寫解析後實際使用了什麼。對於投影片，請呼叫 [BaseOverrideThemeManager.createThemeEffective](https://reference.aspose.com/slides/java/com.aspose.slides/baseoverridethememanager/)。對於背景，使用 [Background.getEffective](https://reference.aspose.com/slides/java/com.aspose.slides/background/)，對於填充則使用 [FillFormat.getEffective](https://reference.aspose.com/slides/java/com.aspose.slides/fillformat/)。

以下範例讀取投影片的實際主題、背景與第一個圖形的填充：

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IThemeEffectiveData effectiveTheme = slide.getThemeManager().createThemeEffective();
    IBackgroundEffectiveData effectiveBackground = slide.getBackground().getEffective();

    System.out.println("Effective major Latin font: " + effectiveTheme.getFontScheme().getMajor().getLatinFont().getFontName());
    System.out.println("Effective minor Latin font: " + effectiveTheme.getFontScheme().getMinor().getLatinFont().getFontName());
    System.out.println("Effective background fill type: " + effectiveBackground.getFillFormat().getFillType());

    if (slide.getShapes().size() > 0) {
        IFillFormatEffectiveData effectiveFill = slide.getShapes().get_Item(0).getFillFormat().getEffective();
        System.out.println("First shape effective fill type: " + effectiveFill.getFillType());
        if (effectiveFill.getFillType() == FillType.Solid) {
            System.out.println("First shape effective fill color: " + effectiveFill.getSolidFillColor());
        }
    }
} finally {
    presentation.dispose();
}
```

將實際資料用於渲染診斷、驗證與比較。如果僅檢查 [Presentation.getMasterTheme](https://reference.aspose.com/slides/java/com.aspose.slides/presentation/)，可能會遺漏變更最終外觀的母片、版面、投影片或圖形覆寫。

## **常見問題**

**套用外部主題會影響簡報中的每張投影片嗎？**

不會。[IMasterSlide.applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/java/com.aspose.slides/imasterslide/) 只會重新指派依賴所選母片的投影片。使用其他母片的投影片會保留其現有主題。

**可以在不變更母片的情況下，僅對單一投影片套用主題嗎？**

可以。使用投影片的 [SlideThemeManager](https://reference.aspose.com/slides/java/com.aspose.slides/slidethememanager/) 並初始化其覆寫主題。變更僅限於該投影片；其他投影片仍會繼承其現有主題。

**將主題從一個簡報搬移至另一個簡報的最安全方式是什麼？**

在搬移投影片且保留來源外觀時，請使用 [IMasterSlideCollection.addClone](https://reference.aspose.com/slides/java/com.aspose.slides/imasterslidecollection/) 將來源母片克隆至目標簡報，並使用 [ISlideCollection.addClone](https://reference.aspose.com/slides/java/com.aspose.slides/islidecollection/) 搭配該母片克隆投影片。這會將母片、版面與主題一起保留下來。

**如何在繼承與覆寫後查看實際值？**

對於投影片或版面主題，使用 [BaseOverrideThemeManager.createThemeEffective](https://reference.aspose.com/slides/java/com.aspose.slides/baseoverridethememanager/)。對於格式物件，如背景與填充，分別使用 [Background.getEffective](https://reference.aspose.com/slides/java/com.aspose.slides/background/) 與 [FillFormat.getEffective](https://reference.aspose.com/slides/java/com.aspose.slides/fillformat/)。這些 API 會在繼承與覆寫完成後返回解析後的值。