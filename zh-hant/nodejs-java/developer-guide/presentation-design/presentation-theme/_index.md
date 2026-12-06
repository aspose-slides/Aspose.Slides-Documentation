---
title: 管理 JavaScript 中的簡報主題
linktitle: 簡報主題
type: docs
weight: 10
url: /zh-hant/nodejs-java/presentation-theme/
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
- 額外調色盤
- 主題字型
- 主題樣式
- 主題效果
- PowerPoint
- OpenDocument
- 簡報
- Node.js
- JavaScript
- Aspose.Slides
description: "使用 Aspose.Slides for Node.js 在 JavaScript 中管理簡報主題，建立、客製化並轉換 PowerPoint 檔案，以維持一致的品牌形象。"
---
## **簡介**

簡報主題定義了一組協調的顏色、字型、背景樣式、填充、線條與效果。具備主題感知的物件會參考這些共享定義，而不是將每個視覺屬性儲存為固定值，因而一次變更主題即可同時更新許多物件。

在 Aspose.Slides 中，簡報層級的主題可透過 [Presentation.getMasterTheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presentation/#getMasterTheme) 取得。簡報也可能在較低層級具有主題覆寫。Master 可透過 [MasterThemeManager.getOverrideTheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/masterthememanager/) 覆寫簡報主題，而版面配置或單一投影片則可透過 [BaseOverrideThemeManager.getOverrideTheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/baseoverridethememanager/) 覆寫其繼承的主題。實務上，投影片的有效主題是透過以下繼承鏈解析：簡報主題 → Master 覆寫 → 版面配置覆寫 → 投影片覆寫。

![主題組成：顏色、字型、背景樣式與效果](theme-constituents.png)

以下章節說明最常見的主題工作流程：檢查主題、變更顏色與字型、複製或套用主題、更新背景與效果樣式，並在繼承與覆寫解析後讀取有效值。

## **檢查主題**

[MasterTheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/mastertheme/) 物件會透過 [MasterTheme.getColorScheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/mastertheme/)、[MasterTheme.getFontScheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/mastertheme/) 與 [MasterTheme.getFormatScheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/mastertheme/) 暴露主題的顏色方案、字型方案與格式方案。在變更之前先檢查這些集合特別有用，因為從外部來源取得的簡報，其樣式項目的數量與內容可能會不同。

以下範例讀取主要主題屬性，並回報主題中儲存了多少個背景、填充、線條與效果樣式：

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const presentation = new aspose.slides.Presentation("input.pptx");
try {
    const theme = presentation.getMasterTheme();
    
    console.log("Theme name: " + theme.getName());
    console.log("Accent 1: " + theme.getColorScheme().getAccent1().getColor());
    console.log("Major Latin font: " + theme.getFontScheme().getMajor().getLatinFont().getFontName());
    console.log("Minor Latin font: " + theme.getFontScheme().getMinor().getLatinFont().getFontName());
    console.log("Background fill styles: " + theme.getFormatScheme().getBackgroundFillStyles().size());
    console.log("Fill styles: " + theme.getFormatScheme().getFillStyles().size());
    console.log("Line styles: " + theme.getFormatScheme().getLineStyles().size());
    console.log("Effect styles: " + theme.getFormatScheme().getEffectStyles().size());
} finally {
    presentation.dispose();
}
```

如果檔案使用多個 master，請勿假設每張投影片都有相同的有效主題。檢查與投影片關聯的 master，並在版面配置或投影片可能有覆寫時，使用本文稍後說明的有效主題工作流程。

### **取得特定顏色的有效填充與線條樣式**

若要在不套用到圖形的情況下比較主題樣式，請對投影片的主題管理員呼叫 [createThemeEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/baseoverridethememanager/#createThemeEffective)。使用得到的主題的 [getFormatScheme](https://reference.aspose.com/slides/java/com.aspose.slides/ithemeeffectivedata/#getFormatScheme--) 呼叫 [getFillStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatschemeeffectivedata/#getFillStyles-java.awt.Color-) 與 [getLineStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatschemeeffectivedata/#getLineStyles-java.awt.Color-)。

兩個方法皆使用 `styleColor` 解析依賴於提供值的顏色。主題可以套用變換以產生較亮或較暗的色調。固定顏色則保持不變。

以下範例比較新簡報預設主題使用紅色與藍色時的填充與線條樣式：

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const theme = slide.getThemeManager().createThemeEffective();
    const scheme = theme.getFormatScheme();

    const red = java.getStaticFieldValue("java.awt.Color", "RED");
    const blue = java.getStaticFieldValue("java.awt.Color", "BLUE");
    for (const styleColor of [red, blue]) {
        console.log("Style color: " + styleColor);

        const fills = scheme.getFillStyles(styleColor);
        for (let i = 0; i < fills.size(); i++) {
            const fill = fills.get_Item(i);
            console.log("Fill type: " + fill.getFillType());

            if (fill.getFillType() === aspose.slides.FillType.Solid) {
                console.log("  Color: " + fill.getSolidFillColor());
            } else if (fill.getFillType() === aspose.slides.FillType.Gradient) {
                const stops = fill.getGradientFormat().getGradientStops();
                for (let i = 0; i < stops.size(); i++) {
                    const stop = stops.get_Item(i);
                    console.log("  Gradient stop color: " + stop.getColor());
                }
            }
        }

        const lines = scheme.getLineStyles(styleColor);
        for (let i = 0; i < lines.size(); i++) {
            const line = lines.get_Item(i);
            const fill = line.getFillFormat();
            console.log("Line width: " + line.getWidth() + " pt, fill type: " + fill.getFillType());

            if (fill.getFillType() === aspose.slides.FillType.Solid) {
                console.log("  Color: " + fill.getSolidFillColor());
            } else if (fill.getFillType() === aspose.slides.FillType.Gradient) {
                const stops = fill.getGradientFormat().getGradientStops();
                for (let i = 0; i < stops.size(); i++) {
                    const stop = stops.get_Item(i);
                    console.log("  Gradient stop color: " + stop.getColor());
                }
            }
        }
    }
} finally {
    presentation.dispose();
}
```

在預設主題中，從紅色切換至藍色會改變實心填充顏色、漸層停靠點顏色與線條顏色。線條寬度仍保持 0.75、2 與 3 點不變。其他主題可能產生不同結果。

這些方法在不變更主題或將樣式指派給圖形的情況下檢查有效主題樣式。局部格式化可以覆寫這些樣式。若要檢查圖形的最終外觀，請參考 [Shape Effective Properties](/slides/zh-hant/nodejs-java/shape-effective-properties/)。

## **變更主題顏色**

具備主題感知的填充、線條與文字可以參考 [SchemeColor](https://reference.aspose.com/slides/nodejs-java/aspose.slides/schemecolor/) 列舉中的邏輯顏色。當您在 [ColorScheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/colorscheme/) 中變更對應的項目時，所有仍參考該主題顏色的物件都會以新值重新解析。使用直接 RGB 顏色的物件不會因主題顏色更新而改變。

以下端對端範例建立一個使用 `Accent4` 的圖形，將主題的 `Accent4` 顏色變為紅色，儲存簡報，重新開啟並印出有效填充顏色：

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 10, 10, 100, 100);
    shape.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    shape.getFillFormat().getSolidFillColor().setSchemeColor(aspose.slides.SchemeColor.Accent4);

    presentation.getMasterTheme().getColorScheme().getAccent4().setColor(java.getStaticFieldValue("java.awt.Color", "RED"));

    presentation.save("theme-color.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}

const savedPresentation = new aspose.slides.Presentation("theme-color.pptx");
try {
    const savedSlide = savedPresentation.getSlides().get_Item(0);

    const savedShape = savedSlide.getShapes().get_Item(0);
    const effectiveFill = savedShape.getFillFormat().getEffective();
    console.log("Effective fill color: " + effectiveFill.getSolidFillColor());
} finally {
    savedPresentation.dispose();
}
```

因為矩形仍連結至 `Accent4`，主題變更後其可見顏色會變為紅色。若您在圖形上以直接顏色取代方案顏色，之後對 `Accent4` 的變更將不再影響該填充。

### **使用額外調色盤中的顏色**

PowerPoint 會透過顏色變換從主題顏色衍生較亮與較暗的變體。Aspose.Slides 透過 [ColorTransformOperation](https://reference.aspose.com/slides/nodejs-java/aspose.slides/colortransformoperation/) 列舉公開這些變換。

![主要主題顏色與從額外調色盤產生的較亮與較暗顏色](additional-palette-colors.png)

**1** – 主要主題顏色。  
**2** – 由主要主題顏色產生的較亮與較暗變體。

以下範例建立六個基於 `Accent4` 的矩形，對其中五個套用亮度變換，並儲存結果：

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape1 = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 10, 10, 50, 50);
    shape1.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    shape1.getFillFormat().getSolidFillColor().setSchemeColor(aspose.slides.SchemeColor.Accent4);

    const shape2 = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 10, 70, 50, 50);
    shape2.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    shape2.getFillFormat().getSolidFillColor().setSchemeColor(aspose.slides.SchemeColor.Accent4);
    shape2.getFillFormat().getSolidFillColor().getColorTransform().add(aspose.slides.ColorTransformOperation.MultiplyLuminance, java.newFloat(0.2));
    shape2.getFillFormat().getSolidFillColor().getColorTransform().add(aspose.slides.ColorTransformOperation.AddLuminance, java.newFloat(0.8));

    const shape3 = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 10, 130, 50, 50);
    shape3.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    shape3.getFillFormat().getSolidFillColor().setSchemeColor(aspose.slides.SchemeColor.Accent4);
    shape3.getFillFormat().getSolidFillColor().getColorTransform().add(aspose.slides.ColorTransformOperation.MultiplyLuminance, java.newFloat(0.4));
    shape3.getFillFormat().getSolidFillColor().getColorTransform().add(aspose.slides.ColorTransformOperation.AddLuminance, java.newFloat(0.6));

    const shape4 = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 10, 190, 50, 50);
    shape4.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    shape4.getFillFormat().getSolidFillColor().setSchemeColor(aspose.slides.SchemeColor.Accent4);
    shape4.getFillFormat().getSolidFillColor().getColorTransform().add(aspose.slides.ColorTransformOperation.MultiplyLuminance, java.newFloat(0.6));
    shape4.getFillFormat().getSolidFillColor().getColorTransform().add(aspose.slides.ColorTransformOperation.AddLuminance, java.newFloat(0.4));

    const shape5 = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 10, 250, 50, 50);
    shape5.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    shape5.getFillFormat().getSolidFillColor().setSchemeColor(aspose.slides.SchemeColor.Accent4);
    shape5.getFillFormat().getSolidFillColor().getColorTransform().add(aspose.slides.ColorTransformOperation.MultiplyLuminance, java.newFloat(0.75));

    const shape6 = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 10, 310, 50, 50);
    shape6.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    shape6.getFillFormat().getSolidFillColor().setSchemeColor(aspose.slides.SchemeColor.Accent4);
    shape6.getFillFormat().getSolidFillColor().getColorTransform().add(aspose.slides.ColorTransformOperation.MultiplyLuminance, java.newFloat(0.5));

    presentation.save("theme-color-palette.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

這些變體仍以主題顏色為基礎。若 `Accent4` 後續變更，轉換後的顏色會以新的 `Accent4` 值重新計算。

### **將 `SchemeColor` 值對映至 `ColorScheme` 插槽**

[SchemeColor](https://reference.aspose.com/slides/nodejs-java/aspose.slides/schemecolor/) 列舉使用 `Text1`、`Background1`、`Text2` 與 `Background2`，而 [ColorScheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/colorscheme/) 以 `Dark1`、`Light1`、`Dark2`、`Light2` 暴露相同的主題插槽。對映固定如下：

* `Text1` = `Dark1`
* `Background1` = `Light1`
* `Text2` = `Dark2`
* `Background2` = `Light2`

這些是相同主題插槽的別名，並非會在執行時相互轉換的值。

## **變更主題字型**

主題字型方案包含標題的主要字型集合與內文的次要字型集合。[FontScheme.getMajor](https://reference.aspose.com/slides/nodejs-java/aspose.slides/fontscheme/) 與 [FontScheme.getMinor](https://reference.aspose.com/slides/nodejs-java/aspose.slides/fontscheme/) 方法會暴露這兩個集合。

PowerPoint 相容的主題字型識別碼可用於文字格式化：

* `+mn-lt` – 內文字型 Latin（次要 Latin 字型）
* `+mj-lt` – 標題字型 Latin（主要 Latin 字型）
* `+mn-ea` – 內文字型 East Asian（次要東亞字型）
* `+mj-ea` – 標題字型 East Asian（主要東亞字型）
* `+mn-cs` – 內文字型 Complex Script（次要複雜文字字型）
* `+mj-cs` – 標題字型 Complex Script（主要複雜文字字型）

以下範例建立一個使用主要 Latin 主題字型的標題以及一個使用次要 Latin 主題字型的內文，然後變更主題字型並儲存結果：

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const heading = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 40, 40, 500, 60);
    heading.getTextFrame().setText("Theme heading");
    heading.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0).getPortionFormat().setLatinFont(new aspose.slides.FontData("+mj-lt"));

    const body = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 40, 120, 500, 60);
    body.getTextFrame().setText("Theme body text");
    body.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0).getPortionFormat().setLatinFont(new aspose.slides.FontData("+mn-lt"));

    presentation.getMasterTheme().getFontScheme().getMajor().setLatinFont(new aspose.slides.FontData("Aptos Display"));
    presentation.getMasterTheme().getFontScheme().getMinor().setLatinFont(new aspose.slides.FontData("Arial"));

    presentation.save("theme-fonts.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

標題遵循主要字型，內文則遵循次要字型。若文字使用明確的字型名稱而非主題識別碼，則在字型方案變更時不會自動切換。

主要與次要字型集合也可以包含針對個別書寫系統的字型映射，例如西里爾、阿拉伯、日文、喬治亞與 Thaana。若要檢查、加入、取代或移除這些映射，請參考 [Script-Specific Theme Fonts](/slides/zh-hant/nodejs-java/script-specific-font-mappings/)。

{{% alert color="info" title="Tip" %}}
想了解更多簡報字型資訊，請參見 [PowerPoint Fonts](/slides/zh-hant/nodejs-java/powerpoint-fonts/)。
{{% /alert %}}

### **解析主題字型參考**

檢查文字時，[FontData.getFontName](https://reference.aspose.com/slides/nodejs-java/aspose.slides/fontdata/) 可能會回傳類似 `+mn-lt` 的主題參考，而非字型系列名稱。使用適當的有效主題呼叫 [FontData.getFontName](https://reference.aspose.com/slides/nodejs-java/aspose.slides/fontdata/) 以解析該參考。`+mj` 與 `+mn` 前綴選擇主要或次要字型集合；`-lt`、`-ea`、`-cs` 後綴分別選擇其 Latin、East Asian 與 Complex Script 字型。

透過在適用於被檢查文字之物件上呼叫 [Slide.createThemeEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slide/) 取得有效主題。對於投影片上的普通文字，直接在投影片上呼叫此方法即可取得包含該投影片繼承主題與局部覆寫的上下文。檢查版面配置或 Master 本身時，則使用其自身的有效主題。切勿假設第一個 master 的主題適用於所有投影片。

以下範例建立一段明確參考次要 Latin 字型的文字。透過 [OverrideTheme.initFontSchemeFromInherited](https://reference.aspose.com/slides/nodejs-java/aspose.slides/overridetheme/) 初始化投影片字型方案，並將主要與次要 Latin 系列分別設定為 `Arial` 與 `Calibri`，使結果可在不需要輸入檔的情況下重現。

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const theme = slide.getThemeManager().getOverrideTheme();
    theme.initFontSchemeFromInherited();
    theme.getFontScheme().getMajor().setLatinFont(new aspose.slides.FontData("Arial"));
    theme.getFontScheme().getMinor().setLatinFont(new aspose.slides.FontData("Calibri"));

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 20, 20, 400, 60);
    shape.getTextFrame().setText("Text using the minor theme font");

    const portion = shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0);
    portion.getPortionFormat().setLatinFont(new aspose.slides.FontData("+mn-lt"));

    const font = portion.getPortionFormat().getLatinFont();
    const effectiveTheme = slide.createThemeEffective();
    console.log(font.getFontName() + " -> " + font.getFontName(effectiveTheme));

    const explicitFont = new aspose.slides.FontData("Verdana");
    console.log(explicitFont.getFontName() + " -> " + explicitFont.getFontName(effectiveTheme));
} finally {
    presentation.dispose();
}
```

輸出為 `+mn-lt -> Calibri`，其後是 `Verdana -> Verdana`。儲存的參考保持不變，而明確的系列名稱則原樣回傳。若該段使用 `+mj-lt`，則會在此主題中解析為 `Arial`。

解析主題參考僅識別主題所指定的字型系列，並不會檢查字型是否可用，也不會判斷最終在渲染時因替代或字形回退而使用的字型檔。相關步驟請參見 [Font Selection Sequence](/slides/zh-hant/nodejs-java/font-selection-sequence/) 與 [Font Substitution](/slides/zh-hant/nodejs-java/font-substitution/)。

## **複製或套用主題**

以下工作流程解決不同的主題相關問題。

### **將外部主題套用至某 Master 所屬的投影片**

當您有 PowerPoint 主題檔 (`.thmx`) 且想重新樣式化所有依賴特定 master 的投影片時，請使用 [MasterSlide.applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/nodejs-java/aspose.slides/masterslide/)。從 [Presentation.getMasters](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presentation/) 取得的集合（由 [MasterSlideCollection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/masterslidecollection/) 表示）中選取目標 master，並將主題檔路徑傳入方法。

該方法執行以下操作：

1. 基於選取的 master 建立新 master 投影片。  
1. 將外部主題套用至新 master。  
1. 將先前依賴選取 master 的所有投影片指派至新 master。  
1. 回傳新建立的 [MasterSlide](https://reference.aspose.com/slides/nodejs-java/aspose.slides/masterslide/)。

以下範例將外部主題套用至依賴第一個 master 的投影片，並儲存簡報：

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const presentation = new aspose.slides.Presentation("presentation.pptx");
try {
    const selectedMaster = presentation.getMasters().get_Item(0);
    const themedMaster = selectedMaster.applyExternalThemeToDependingSlides("corporate-theme.thmx");

    console.log("Created master: " + themedMaster.getName());

    presentation.save("presentation-with-external-theme.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

無效、損毀或不支援的主題可能會拋出 [PptxReadException](https://reference.aspose.com/slides/nodejs-java/aspose.slides/pptxreadexception/)。請驗證使用者提供的路徑、處理檔案系統存取失敗，並僅在主題成功套用後才儲存簡報。

僅重新指派依賴所選 master 的投影片。與其他 master 關聯的投影片會保留其現有的 master 與主題。具備主題感知的顏色、字型、填充、線條、背景與效果會根據外部主題重新解析。直接指派的顏色、字型、填充與其他明確格式化可能保持不變。版面配置層級與投影片層級的覆寫亦可能優先於新 master 繼承的值。

主題可能參考執行環境中不存在的字型。為確保一致的呈現與匯出，請安裝所需字型、透過 [custom font sources](/slides/zh-hant/nodejs-java/custom-font/) 提供，或設定 [font substitution](/slides/zh-hant/nodejs-java/font-substitution/)。

這是直接的 master 層級工作流程：方法接受 `.thmx` 檔案路徑，無需手動建立投影片層級或版面配置層級的主題覆寫。

### **在多 Master 簡報中套用不同的外部主題**

當事先無法確定相關的 master 時，請透過 [Slide.getLayoutSlide](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slide/) 取得版面配置，並再以 [LayoutSlide.getMasterSlide](https://reference.aspose.com/slides/nodejs-java/aspose.slides/layoutslide/) 取得 master。套用任何主題之前，先保存原始 master 參考，因為每次呼叫都會在簡報中建立另一個 master。

以下範例使用兩個章節的投影片定位其 master，並對每組投影片套用不同的外部主題：

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const presentation = new aspose.slides.Presentation("multi-master-presentation.pptx");
try {
    if (presentation.getSlides().size() < 5) {
        console.log("The presentation does not contain the expected representative slides.");
    } else {
        const firstGroupMaster = presentation.getSlides().get_Item(0).getLayoutSlide().getMasterSlide();
        const secondGroupMaster = presentation.getSlides().get_Item(4).getLayoutSlide().getMasterSlide();

        if (firstGroupMaster.getSlideId() === secondGroupMaster.getSlideId()) {
            console.log("The representative slides use the same master.");
        } else {
            const firstThemedMaster = firstGroupMaster.applyExternalThemeToDependingSlides("blue-theme.thmx");
            const secondThemedMaster = secondGroupMaster.applyExternalThemeToDependingSlides("green-theme.thmx");

            console.log("First themed master: " + firstThemedMaster.getName());
            console.log("Second themed master: " + secondThemedMaster.getName());

            presentation.save("multi-master-with-external-themes.pptx", aspose.slides.SaveFormat.Pptx);
        }
    }
} finally {
    presentation.dispose();
}
```

第一次呼叫僅影響依賴 `firstGroupMaster` 的投影片，第二次呼叫僅影響依賴 `secondGroupMaster` 的投影片。屬於其他 master 的投影片不會被重新樣式化。

### **移動投影片時保留來源主題**

若要將投影片移至另一個簡報且保留其原始設計，請先以 [MasterSlideCollection.addClone](https://reference.aspose.com/slides/nodejs-java/aspose.slides/masterslidecollection/) 將來源 master 複製至目標簡報，接著以 [SlideCollection.addClone](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slidecollection/) 與該複製的 master 複製投影片。如此即可同時攜帶 master、其版面配置與相關主題。

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const source = new aspose.slides.Presentation("source-theme.pptx");
try {
    const target = new aspose.slides.Presentation("target.pptx");
    try {
        const sourceSlide = source.getSlides().get_Item(0);

        const clonedMaster = target.getMasters().addClone(sourceSlide.getLayoutSlide().getMasterSlide());

        target.getSlides().addClone(sourceSlide, clonedMaster, true);

        target.save("theme-preserved.pptx", aspose.slides.SaveFormat.Pptx);
    } finally {
        target.dispose();
    }
} finally {
    source.dispose();
}
```

當來源投影片必須在目的地保持相同外觀時，這是首選工作流程。僅將內容複製到不相關的目的地 master 可能會改變主題驅動的顏色、字型、背景與效果。

### **將主題值套用至現有投影片**

若目標投影片必須保留目前的 master 與版面配置，可從來源主題初始化投影片層級的覆寫。使用 [OverrideTheme.initColorSchemeFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/overridetheme/)、[OverrideTheme.initFontSchemeFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/overridetheme/) 與 [OverrideTheme.initFormatSchemeFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/overridetheme/) 方法將三大主題組件複製到覆寫中。

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const source = new aspose.slides.Presentation("source-theme.pptx");
try {
    const target = new aspose.slides.Presentation("target.pptx");
    try {
        const sourceTheme = source.getMasterTheme();
        const targetSlide = target.getSlides().get_Item(0);

        const overrideTheme = targetSlide.getThemeManager().getOverrideTheme();
        overrideTheme.initColorSchemeFrom(sourceTheme.getColorScheme());
        overrideTheme.initFontSchemeFrom(sourceTheme.getFontScheme());
        overrideTheme.initFormatSchemeFrom(sourceTheme.getFormatScheme());

        target.save("theme-applied-to-slide.pptx", aspose.slides.SaveFormat.Pptx);
    } finally {
        target.dispose();
    }
} finally {
    source.dispose();
}
```

此操作會變更該投影片使用的主題，而不會改變其他投影片繼承的主題。若要移除局部覆寫並回復繼承值，請呼叫 [OverrideTheme.clear](https://reference.aspose.com/slides/nodejs-java/aspose.slides/overridetheme/)。

### **將主題覆寫套用至版面配置**

版面配置層級的覆寫會影響使用該版面的所有投影片，除非特定投影片有自己的覆寫。相同的初始化方法可透過 [LayoutSlideThemeManager](https://reference.aspose.com/slides/nodejs-java/aspose.slides/layoutslidethememanager/) 使用：

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const source = new aspose.slides.Presentation("source-theme.pptx");
try {
    const target = new aspose.slides.Presentation("target.pptx");
    try {
        const sourceTheme = source.getMasterTheme();
        const targetSlide = target.getSlides().get_Item(0);

        const overrideTheme = targetSlide.getLayoutSlide().getThemeManager().getOverrideTheme();
        overrideTheme.initColorSchemeFrom(sourceTheme.getColorScheme());
        overrideTheme.initFontSchemeFrom(sourceTheme.getFontScheme());
        overrideTheme.initFormatSchemeFrom(sourceTheme.getFormatScheme());

        target.save("theme-applied-to-layout.pptx", aspose.slides.SaveFormat.Pptx);
    } finally {
        target.dispose();
    }
} finally {
    source.dispose();
}
```

當許多版面配置與投影片應共享相同基礎設計時，使用 master 或簡報層級的主題；當單一版面配置族需不同樣式時，使用版面配置覆寫；只有在真正例外情況下才使用投影片覆寫。過多的投影片層級覆寫會讓之後的全域主題變更變得難以預測。

<!-- visual-explanation:presentation-theme:start -->
[![一個 master 主題供應兩個版面配置；版面配置覆寫影響其投影片，除非投影片有更局部的覆寫。](visual-presentation-theme-20ad12f2193b.svg)](visual-presentation-theme-20ad12f2193b.svg)

*版面配置覆寫會影響使用該版面的投影片，除非投影片自行提供覆寫。基於主題的值遵循其已解析的方案；明確格式化的物件可保留其局部外觀。請將覆寫範圍限制在預期的設計例外之內。*
<!-- visual-explanation:presentation-theme:end -->

## **更新主題背景樣式**

主題的背景填充儲存在 [FormatScheme.getBackgroundFillStyles](https://reference.aspose.com/slides/nodejs-java/aspose.slides/formatscheme/) 中。PowerPoint 在 UI 中可以呈現比此集合實際存放的填充定義更多的背景選項，因為 UI 可以將主題填充與主題顏色、其他樣式參考結合。

![PowerPoint 針對簡報主題的背景樣式圖庫](presentation-design_8.png)

在使用背景樣式之前，請先檢查儲存的集合與目前的 [Background.getStyleIndex](https://reference.aspose.com/slides/nodejs-java/aspose.slides/background/)。`0` 代表沒有主題填充；正值代表主題背景樣式參考。這與直接以 JavaScript 索引集合不同，後者的 `0` 代表第一筆儲存項目。請勿假設每個簡報都有相同數量的背景填充樣式。

以下範例回報可用的背景填充數量，將主題背景參考指派給第一個 master，並儲存簡報：

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new aspose.slides.Presentation("input.pptx");
try {
    const backgroundStyles = presentation.getMasterTheme().getFormatScheme().getBackgroundFillStyles();
    console.log("Background fill styles: " + backgroundStyles.size());
    if (backgroundStyles.size() === 0) {
        throw new Error("The presentation theme does not contain background fill styles.");
    }

    const masterSlide = presentation.getMasters().get_Item(0);
    masterSlide.getBackground().setType(java.newByte(aspose.slides.BackgroundType.Themed));
    masterSlide.getBackground().setStyleIndex(1);

    presentation.save("theme-background.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

可見的結果取決於 master 參考的主題項目以及版面配置或投影片層級的任何背景覆寫。若投影片使用自己的背景，只變更 master 背景可能不會影響該投影片。需要取得繼承後最終背景時，請使用 [Background.getEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/background/)。

{{% alert color="warning" title="Warning" %}}
請勿將樣式索引誤認為零基集合索引。同時也避免硬編碼某檔案的樣式編號，並假設在其他檔案中會有相同外觀；主題樣式定義是依簡報而異的。
{{% /alert %}}

{{% alert color="info" title="Tip" %}}
欲直接設定背景格式與背景繼承，請參見 [Presentation Background](/slides/zh-hant/nodejs-java/presentation-background/)。
{{% /alert %}}

## **更新主題效果**

主題格式方案包含分別的填充、線條與效果樣式集合，透過 [FormatScheme.getFillStyles](https://reference.aspose.com/slides/nodejs-java/aspose.slides/formatscheme/)、[FormatScheme.getLineStyles](https://reference.aspose.com/slides/nodejs-java/aspose.slides/formatscheme/)、[FormatScheme.getEffectStyles](https://reference.aspose.com/slides/nodejs-java/aspose.slides/formatscheme/) 暴露。一般 Office 主題常包含三個主要樣式項目，對應視覺上為細膩、中等與強烈的格式化，但程式碼應檢查每個集合，而非假設固定數量。

![細膩、中等與強烈的主題效果套用於相同圖形](presentation-design_10.png)

在 JavaScript 中存取這些集合時，集合索引為零基：`0` 為第一筆儲存樣式，`2` 為第三筆。圖形的樣式參考索引則是另一概念，透過 [ShapeStyle](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapestyle/) 暴露。修改主題樣式會影響引用該主題樣式的圖形；直接格式化的圖形可能保持不變。

以下範例檢查必要的樣式項目是否存在，變更第一個線條樣式、變更第三個填充樣式，並在第三個效果樣式中啟用外部陰影，最後儲存結果：

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new aspose.slides.Presentation("Subtle_Moderate_Intense.pptx");
try {
    const formatScheme = presentation.getMasterTheme().getFormatScheme();
    if (formatScheme.getLineStyles().size() < 1 || formatScheme.getFillStyles().size() < 3 || formatScheme.getEffectStyles().size() < 3) {
        throw new Error("The theme does not contain the style entries required by this example.");
    }
    formatScheme.getLineStyles().get_Item(0).getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    formatScheme.getLineStyles().get_Item(0).getFillFormat().getSolidFillColor().setColor(java.getStaticFieldValue("java.awt.Color", "RED"));
    formatScheme.getFillStyles().get_Item(2).setFillType(java.newByte(aspose.slides.FillType.Solid));
    formatScheme.getFillStyles().get_Item(2).getSolidFillColor().setColor(java.newInstanceSync("java.awt.Color", 34, 139, 34));
    const effectFormat = formatScheme.getEffectStyles().get_Item(2).getEffectFormat();
    effectFormat.enableOuterShadowEffect();
    effectFormat.getOuterShadowEffect().setDistance(10);

    presentation.save("theme-effects.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

對於引用這些插槽的圖形，第一個主題線條樣式會變為紅色，第三個主題填充樣式會變為實心森林綠，第三個效果樣式會加入距離 10 點的外部陰影。最終視覺結果仍取決於每個圖形引用的樣式插槽以及是否有直接格式化覆寫主題。

![變更線條、填充與陰影設定後的主題效果樣式](presentation-design_11.png)

## **為圖形選取主題填充與線條樣式**

圖形可以透過 [ShapeStyle.setFillStyleIndex](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapestyle/#setFillStyleIndex) 與 [ShapeStyle.setLineStyleIndex](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapestyle/#setLineStyleIndex) 分別獨立選取填充與輪廓。對於任一方法，索引 `1` 代表對應主題集合的第一筆項目 (`get_Item(0)`)，索引 `2` 代表第二筆 (`get_Item(1)`)。

以下範例在新簡報的預設主題中設定兩個填充樣式（金色與天空藍）與兩個線條樣式（深藍 6 pt 與深紅 12 pt），並在三個階段儲存投影片，以便於在 PowerPoint 中比較結果：

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const styles = presentation.getMasterTheme().getFormatScheme();

    const goldFill = styles.getFillStyles().get_Item(0);
    goldFill.setFillType(java.newByte(aspose.slides.FillType.Solid));
    goldFill.getSolidFillColor().setColor(java.newInstanceSync("java.awt.Color", 255, 215, 0));
    const blueFill = styles.getFillStyles().get_Item(1);
    blueFill.setFillType(java.newByte(aspose.slides.FillType.Solid));
    blueFill.getSolidFillColor().setColor(java.newInstanceSync("java.awt.Color", 135, 206, 235));

    const thinLine = styles.getLineStyles().get_Item(0);
    thinLine.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    thinLine.getFillFormat().getSolidFillColor().setColor(java.newInstanceSync("java.awt.Color", 0, 0, 139));
    thinLine.setWidth(6);
    const thickLine = styles.getLineStyles().get_Item(1);
    thickLine.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
    thickLine.getFillFormat().getSolidFillColor().setColor(java.newInstanceSync("java.awt.Color", 139, 0, 0));
    thickLine.setWidth(12);

    const shapes = presentation.getSlides().get_Item(0).getShapes();
    const left = shapes.addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 205, 200, 130);
    const right = shapes.addAutoShape(aspose.slides.ShapeType.Rectangle, 420, 205, 200, 130);
    left.getShapeStyle().setFillStyleIndex(java.newShort(1));
    right.getShapeStyle().setFillStyleIndex(java.newShort(2));
    left.getShapeStyle().setLineStyleIndex(1);
    right.getShapeStyle().setLineStyleIndex(1);
    presentation.save("01-initial.pptx", aspose.slides.SaveFormat.Pptx);

    right.getShapeStyle().setLineStyleIndex(2);
    presentation.save("02-line-changed.pptx", aspose.slides.SaveFormat.Pptx);

    goldFill.getSolidFillColor().setColor(java.newInstanceSync("java.awt.Color", 46, 139, 87));
    presentation.save("03-theme-changed.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

| 初始樣式 | 變更右側輪廓 | 編輯第一個主題填充 |
|:---:|:---:|:---:|
| ![金色與天空藍矩形，配有相同的細深藍輪廓](theme-style-initial.png) | ![天空藍矩形現在有粗深紅輪廓](theme-style-line-changed.png) | ![左側矩形變為綠色，兩個輪廓皆未變](theme-style-fill-changed.png) |

選取不同的線條樣式僅會改變右側矩形的輪廓。編輯第一個主題填充會更新所有使用該填充的圖形，此例中僅左側矩形變為綠色。

在既有圖形上，局部的填充顏色、線條顏色或線條寬度可以覆寫主題樣式的該部分。若變更樣式索引後沒有可見效果，請檢查圖形的 [direct formatting](/slides/zh-hant/nodejs-java/shape-formatting/)。

## **判斷有效實心填充是否使用主題顏色**

填充可以直接儲存在物件上，或從段落、版面配置、master、主題樣式或其他格式層級繼承。呼叫 [FillFormat.getEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/fillformat/) 可將此層級階層解析為不可變的有效填充快照。首先檢查其 `getFillType` 值，僅當其為 `FillType.Solid` 時才讀取實心填充屬性。

對於實心填充，`getSolidFillColor` 會在繼承、主題查找與顏色變換後回傳最終呈現的 RGB 值。`getSolidFillSchemeColor` 方法則回傳對應的邏輯 [SchemeColor](https://reference.aspose.com/slides/nodejs-java/aspose.slides/schemecolor/) 插槽，例如 `Text1` 或 `Accent6`。若回傳 `SchemeColor.NotDefined`，表示有效實心填充並非基於方案顏色。在填充僅為主題顏色或直接 RGB 顏色的工作流程中，此值即代表直接 RGB 填充。

請勿僅使用本地 [ColorFormat.getSchemeColor](https://reference.aspose.com/slides/nodejs-java/aspose.slides/colorformat/) 值來分類填充。例如，文字段落可能沒有本地定義的方案顏色，故其本地值為 `NotDefined`，但其有效填充可能繼承自主題顏色，最終解析為 `Text1` 或 `Accent6`。相反地，`getSolidFillSchemeColor` 告訴您產生有效顏色的邏輯主題插槽，但不說明該插槽來自哪個層級（物件、段落、版面配置、master 或其他）。

以下範例載入簡報，審核圖形填充與文字段落填充，列印每個最終 RGB 值與對應的方案顏色，並標記不會隨主題顏色變更的實心填充：

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");
const java = require("java");

function toHexColor(color) {
    const red = color.getRed().toString(16).padStart(2, "0");
    const green = color.getGreen().toString(16).padStart(2, "0");
    const blue = color.getBlue().toString(16).padStart(2, "0");
    return `#${red}${green}${blue}`.toUpperCase();
}

function auditFill(objectName, localFill) {
    const effectiveFill = localFill.getEffective();

    if (effectiveFill.getFillType() !== aspose.slides.FillType.Solid) {
        console.log(objectName + ": fill type = " + effectiveFill.getFillType() + "; not a solid fill.");
        return;
    }

    const rgb = effectiveFill.getSolidFillColor();
    const effectiveSchemeColor = effectiveFill.getSolidFillSchemeColor();
    const localSchemeColor = localFill.getSolidFillColor().getSchemeColor();

    console.log(objectName + ": RGB = " + toHexColor(rgb));
    console.log(objectName + ": local scheme = " + localSchemeColor + ", effective scheme = " + effectiveSchemeColor);

    if (effectiveSchemeColor === aspose.slides.SchemeColor.NotDefined) {
        console.log(objectName + ": direct RGB or another non-scheme fill; audit as theme-independent.");
    } else {
        console.log(objectName + ": theme-dependent through " + effectiveSchemeColor + ".");
    }
}

const presentation = new aspose.slides.Presentation("input.pptx");
try {
    const slideCount = presentation.getSlides().size();
    for (let slideIndex = 0; slideIndex < slideCount; slideIndex++) {
        const slide = presentation.getSlides().get_Item(slideIndex);

        const shapeCount = slide.getShapes().size();
        for (let shapeIndex = 0; shapeIndex < shapeCount; shapeIndex++) {
            const shape = slide.getShapes().get_Item(shapeIndex);
            const shapeName = "Slide " + (slideIndex + 1) + ", shape " + (shapeIndex + 1);
            auditFill(shapeName, shape.getFillFormat());

            if (java.instanceOf(shape, "com.aspose.slides.IAutoShape")) {
                const paragraphCount = shape.getTextFrame().getParagraphs().getCount();
                for (let paragraphIndex = 0; paragraphIndex < paragraphCount; paragraphIndex++) {
                    const paragraph = shape.getTextFrame().getParagraphs().get_Item(paragraphIndex);

                    const portionCount = paragraph.getPortions().getCount();
                    for (let portionIndex = 0; portionIndex < portionCount; portionIndex++) {
                        const portion = paragraph.getPortions().get_Item(portionIndex);
                        const portionName = shapeName + ", paragraph " + (paragraphIndex + 1) + ", portion " + (portionIndex + 1);
                        auditFill(portionName, portion.getPortionFormat().getFillFormat());
                    }
                }
            }
        }
    }
} finally {
    presentation.dispose();
}
```

`NotDefined` 分支提供一份審核清單，列出在主題顏色槽變更時不會回應的實心填充。請在簡報必須遵循新品牌調色盤時檢查這些物件。回報的 RGB 值仍顯示目前外觀，而方案值則說明該外觀是否連結至主題。

有效格式物件是快照。變更簡報主題、主題覆寫或任何繼承的格式後，請再次呼叫 `getEffective` 並讀取新的有效填充物件，才能進行比較或報告顏色。

## **讀取有效主題值**

原始主題物件告訴您在特定層級定義了什麼。有效值則告訴您投影片或圖形在繼承與局部覆寫解析後實際使用了什麼。對於投影片，呼叫 [BaseOverrideThemeManager.createThemeEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/baseoverridethememanager/)。對於背景，使用 [Background.getEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/background/)，對於填充，使用 [FillFormat.getEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/fillformat/)。

以下範例從投影片讀取有效主題、背景與第一個圖形的填充：

```javascript
const aspose = {};
aspose.slides = require("aspose.slides.via.java");

const presentation = new aspose.slides.Presentation("input.pptx");
try {
    const slide = presentation.getSlides().get_Item(0);

    const effectiveTheme = slide.getThemeManager().createThemeEffective();
    const effectiveBackground = slide.getBackground().getEffective();

    console.log("Effective major Latin font: " + effectiveTheme.getFontScheme().getMajor().getLatinFont().getFontName());
    console.log("Effective minor Latin font: " + effectiveTheme.getFontScheme().getMinor().getLatinFont().getFontName());
    console.log("Effective background fill type: " + effectiveBackground.getFillFormat().getFillType());

    if (slide.getShapes().size() > 0) {
        const effectiveFill = slide.getShapes().get_Item(0).getFillFormat().getEffective();
        console.log("First shape effective fill type: " + effectiveFill.getFillType());
        if (effectiveFill.getFillType() === aspose.slides.FillType.Solid) {
            console.log("First shape effective fill color: " + effectiveFill.getSolidFillColor());
        }
    }
} finally {
    presentation.dispose();
}
```

使用有效資料進行渲染診斷、驗證與比較。若僅檢查 [Presentation.getMasterTheme](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presentation/#getMasterTheme)，可能會錯過改變最終外觀的 master、版面配置、投影片或圖形覆寫。

## **常見問題**

**套用外部主題會影響簡報中的每張投影片嗎？**

不會。[MasterSlide.applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/nodejs-java/aspose.slides/masterslide/) 僅重新指派依賴選取 master 的投影片。使用其他 master 的投影片會保留其現有主題。

**我可以在不變更 master 的情況下只對單一投影片套用主題嗎？**

可以。使用投影片的 [SlideThemeManager](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slidethememanager/) 並初始化其覆寫主題。變更將僅限於該投影片；其他投影片仍會繼承其既有主題。

**將主題從一個簡報攜帶到另一個簡報的最安全方式是什麼？**

在移動投影片並保留來源外觀時，先將來源 master 複製至目標簡報，然後使用 [MasterSlideCollection.addClone](https://reference.aspose.com/slides/nodejs-java/aspose.slides/masterslidecollection/) 與 [SlideCollection.addClone](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slidecollection/) 連同該 master 複製投影片。這樣可同時保留 master、版面配置與主題。

**如何查看繼承與覆寫之後的有效值？**

對於投影片或版面配置主題，使用 [BaseOverrideThemeManager.createThemeEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/baseoverridethememanager/)，針對格式物件則使用對應的有效資料方法，例如 [Background.getEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/background/) 與 [FillFormat.getEffective](https://reference.aspose.com/slides/nodejs-java/aspose.slides/fillformat/)。這些 API 會在繼承與覆寫套用後回傳解析後的值。