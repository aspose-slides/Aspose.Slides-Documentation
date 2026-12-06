---
title: 管理 Python 中的 PowerPoint 簡報佈景主題
linktitle: 簡報佈景主題
type: docs
weight: 10
url: /zh-hant/python-net/presentation-theme/
keywords:
- PowerPoint 佈景
- 簡報佈景
- 投影片佈景
- 設定佈景
- 變更佈景
- 管理佈景
- 外部佈景
- THMX
- 佈景顏色
- 額外調色盤
- 佈景字型
- 佈景樣式
- 佈景效果
- PowerPoint
- OpenDocument
- 簡報
- Python
- Aspose.Slides
description: "透過 .NET 在 Aspose.Slides for Python 中管理簡報佈景，建立、客製化及轉換 PowerPoint 檔案，確保品牌一致性。"
---
## **簡介**

簡報佈景主題定義一組協調的顏色、字型、背景樣式、填滿、線條與效果。支援佈景主題的物件會參照這些共享定義，而不是將每個視覺屬性儲存為固定值，這樣變更佈景主題即可一次更新多個物件。

在 Aspose.Slides 中，簡報層級的佈景主題可以透過 [Presentation.master_theme](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/master_theme/) 屬性取得。簡報也可以在較低層級包含佈景主題的覆寫。母片可以透過 [MasterThemeManager.override_theme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/masterthememanager/override_theme/) 覆寫簡報佈景主題，版面配置可以透過 [BaseOverrideThemeManager.override_theme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/override_theme/) 覆寫其繼承的佈景主題，而單一投影片亦可如此。實作上，投影片的有效佈景主題是透過以下繼承鏈解析：簡報佈景主題 → 母片覆寫 → 版面配置覆寫 → 投影片覆寫。

![主題組成元件：顏色、字型、背景樣式與效果](theme-constituents.png)

以下各節說明最常見的佈景主題工作流程：檢查佈景主題、變更顏色與字型、複製或套用佈景主題、更新背景與效果樣式，以及在繼承與覆寫解析後讀取有效值。

## **檢查佈景主題**

[MasterTheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/) 物件會公開佈景主題的 [color_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/color_scheme/)、[font_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/font_scheme/) 以及 [format_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/format_scheme/) 屬性。變更之前先檢查這些集合在簡報來自外部來源時特別有用，因為樣式條目的數量與內容可能會不同。

以下範例讀取主要佈景主題屬性，並報告佈景主題中儲存了多少背景、填滿、線條與效果樣式：

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    theme = presentation.master_theme

    print(f"Theme name: {theme.name}")
    print(f"Accent 1: {theme.color_scheme.accent1.color}")
    print(f"Major Latin font: {theme.font_scheme.major.latin_font.font_name}")
    print(f"Minor Latin font: {theme.font_scheme.minor.latin_font.font_name}")
    print(f"Background fill styles: {len(theme.format_scheme.background_fill_styles)}")
    print(f"Fill styles: {len(theme.format_scheme.fill_styles)}")
    print(f"Line styles: {len(theme.format_scheme.line_styles)}")
    print(f"Effect styles: {len(theme.format_scheme.effect_styles)}")
```

如果檔案使用多個母片，請勿假設每張投影片都有相同的有效佈景主題。請檢查與投影片關聯的母片，並在版面配置或投影片有覆寫時使用本篇文章稍後說明的有效佈景主題工作流程。

### **取得特定顏色的有效填滿與線條樣式**

若要在不將樣式套用到圖形的情況下比較佈景主題樣式，請在投影片的佈景主題管理員上呼叫 [create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/create_theme_effective/)。使用產生的佈景主題的 [format_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/ithemeeffectivedata/format_scheme/) 呼叫 [get_fill_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/iformatschemeeffectivedata/get_fill_styles/) 與 [get_line_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/iformatschemeeffectivedata/get_line_styles/)。

兩個方法皆使用 `style_color` 來解析依賴所提供值的顏色。佈景主題會套用轉換以產生較亮或較暗的色階。固定顏色則保持不變。

以下範例比較新簡報預設佈景主題在紅色與藍色下的填滿與線條樣式：

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    theme = slide.theme_manager.create_theme_effective()
    scheme = theme.format_scheme

    color_type = type(presentation.master_theme.color_scheme.accent1.color)
    for style_color in (color_type.red, color_type.blue):
        print(f"Style color: {style_color.name}")

        for fill in scheme.get_fill_styles(style_color):
            print(f"Fill type: {fill.fill_type}")

            if fill.fill_type == slides.FillType.SOLID:
                print(f"  Color: {fill.solid_fill_color}")
            elif fill.fill_type == slides.FillType.GRADIENT:
                for stop in fill.gradient_format.gradient_stops:
                    print(f"  Gradient stop color: {stop.color}")

        for line in scheme.get_line_styles(style_color):
            fill = line.fill_format
            print(f"Line width: {line.width} pt, fill type: {fill.fill_type}")

            if fill.fill_type == slides.FillType.SOLID:
                print(f"  Color: {fill.solid_fill_color}")
            elif fill.fill_type == slides.FillType.GRADIENT:
                for stop in fill.gradient_format.gradient_stops:
                    print(f"  Gradient stop color: {stop.color}")
```

在預設佈景主題中，從紅色切換到藍色會改變實心填色、漸層停止顏色與線條顏色。線條寬度仍維持 0.75、2 與 3 點。其他佈景主題可能產生不同結果。

這些方法會檢查有效的佈景主題樣式，而不會變更佈景主題或將樣式指派給圖形。區域格式化可以覆寫這些樣式。若要檢查圖形的最終外觀，請參閱 [Shape Effective Properties](/slides/zh-hant/python-net/shape-effective-properties/)。

## **變更佈景主題顏色**

支援佈景主題的填滿、線條與文字可以參照 [SchemeColor](https://reference.aspose.com/slides/python-net/aspose.slides/schemecolor/) 列舉中的邏輯顏色。當您變更佈景主題的 [ColorScheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/colorscheme/) 中對應的條目時，所有仍參照該佈景主題顏色的物件都會依新值重新解析。直接使用 RGB 顏色的物件不會受到佈景主題顏色更新的影響。

以下端到端範例建立一個使用 `ACCENT4` 的圖形，將佈景主題的 `accent4` 顏色變為紅色，儲存簡報，重新開啟，並列印有效的填滿顏色：

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 10, 100, 100)
    shape.fill_format.fill_type = slides.FillType.SOLID
    shape.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4

    presentation.master_theme.color_scheme.accent4.color = draw.Color.red

    presentation.save("theme-color.pptx", slides.export.SaveFormat.PPTX)

with slides.Presentation("theme-color.pptx") as saved_presentation:
    saved_slide = saved_presentation.slides[0]
    saved_shape = saved_slide.shapes[0]
    effective_fill = saved_shape.fill_format.get_effective()
    print(f"Effective fill color: {effective_fill.solid_fill_color}")
```

由於矩形仍連結至 `ACCENT4`，佈景主題變更後其可見顏色會變成紅色。如果您在圖形上以直接顏色取代配色，之後對 `accent4` 的變更將不再影響該填滿。

### **使用額外調色盤中的顏色**

PowerPoint 會透過套用顏色轉換，從佈景主題色彩衍生較亮與較暗的變體。Aspose.Slides 透過 [ColorTransformOperation](https://reference.aspose.com/slides/python-net/aspose.slides/colortransformoperation/) 列舉公開這些轉換。

![主要佈景主題顏色與從額外調色盤產生的較亮與較暗顏色](additional-palette-colors.png)

**1** - 主要佈景主題顏色。

**2** - 由主要佈景主題顏色產生的較亮與較暗變體。

以下範例建立六個以 `ACCENT4` 為基礎的矩形，對其中五個套用亮度轉換，並儲存結果：

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape1 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 10, 50, 50)
    shape1.fill_format.fill_type = slides.FillType.SOLID
    shape1.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4

    shape2 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 70, 50, 50)
    shape2.fill_format.fill_type = slides.FillType.SOLID
    shape2.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4
    shape2.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.MULTIPLY_LUMINANCE, 0.2)
    shape2.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.ADD_LUMINANCE, 0.8)

    shape3 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 130, 50, 50)
    shape3.fill_format.fill_type = slides.FillType.SOLID
    shape3.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4
    shape3.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.MULTIPLY_LUMINANCE, 0.4)
    shape3.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.ADD_LUMINANCE, 0.6)

    shape4 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 190, 50, 50)
    shape4.fill_format.fill_type = slides.FillType.SOLID
    shape4.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4
    shape4.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.MULTIPLY_LUMINANCE, 0.6)
    shape4.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.ADD_LUMINANCE, 0.4)

    shape5 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 250, 50, 50)
    shape5.fill_format.fill_type = slides.FillType.SOLID
    shape5.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4
    shape5.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.MULTIPLY_LUMINANCE, 0.75)

    shape6 = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 10, 310, 50, 50)
    shape6.fill_format.fill_type = slides.FillType.SOLID
    shape6.fill_format.solid_fill_color.scheme_color = slides.SchemeColor.ACCENT4
    shape6.fill_format.solid_fill_color.color_transform.add(slides.ColorTransformOperation.MULTIPLY_LUMINANCE, 0.5)

    presentation.save("theme-color-palette.pptx", slides.export.SaveFormat.PPTX)
```

這些變體仍基於佈景主題顏色。如果稍後 `accent4` 變更，轉換後的顏色會依新 `accent4` 值重新計算。

### **將 `SchemeColor` 值對映至 `ColorScheme` 插槽**

[SchemeColor](https://reference.aspose.com/slides/python-net/aspose.slides/schemecolor/) 列舉使用 `TEXT1`、`BACKGROUND1`、`TEXT2`、`BACKGROUND2`，而 [ColorScheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/colorscheme/) 以 `dark1`、`light1`、`dark2`、`light2` 方式公開相同的佈景主題插槽。對映固定如下：

* `TEXT1` = `dark1`
* `BACKGROUND1` = `light1`
* `TEXT2` = `dark2`
* `BACKGROUND2` = `light2`

這些是同一佈景主題插槽的別名；它們不是會在不同形式之間動態轉換的值。

## **變更佈景主題字型**

佈景主題字型方案包含標題使用的主要字型集合與內文使用的次要字型集合。[FontScheme.major](https://reference.aspose.com/slides/python-net/aspose.slides.theme/fontscheme/major/) 與 [FontScheme.minor](https://reference.aspose.com/slides/python-net/aspose.slides.theme/fontscheme/minor/) 屬性會公開這些集合。

PowerPoint 相容的佈景主題字型識別碼可用於文字格式化：

* `+mn-lt` - 內文字型 Latin（次要 Latin 字型）
* `+mj-lt` - 標題字型 Latin（主要 Latin 字型）
* `+mn-ea` - 內文字型 East Asian（次要 East Asian 字型）
* `+mj-ea` - 標題字型 East Asian（主要 East Asian 字型）
* `+mn-cs` - 內文字型 Complex Script（次要 Complex Script 字型）
* `+mj-cs` - 標題字型 Complex Script（主要 Complex Script 字型）

以下範例建立一個使用主要 Latin 佈景字型的標題與一個使用次要 Latin 佈景字型的內文行，然後變更佈景字型並儲存結果：

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    heading = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 40, 40, 500, 60)
    heading.text_frame.text = "Theme heading"
    heading.text_frame.paragraphs[0].portions[0].portion_format.latin_font = slides.FontData("+mj-lt")

    body = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 40, 120, 500, 60)
    body.text_frame.text = "Theme body text"
    body.text_frame.paragraphs[0].portions[0].portion_format.latin_font = slides.FontData("+mn-lt")

    presentation.master_theme.font_scheme.major.latin_font = slides.FontData("Aptos Display")
    presentation.master_theme.font_scheme.minor.latin_font = slides.FontData("Arial")

    presentation.save("theme-fonts.pptx", slides.export.SaveFormat.PPTX)
```

標題會遵循主要字型，內文會遵循次要字型。若文字明確指定字型名稱而非佈景識別碼，變更佈景字型方案時不會自動切換。

主要與次要字型集合亦可包含針對個別書寫系統（例如西里爾文、阿拉伯文、日文、格魯吉亞文與 Thaana）的字型對映。若要檢查、加入、取代或移除這些對映，請參閱 [Script-Specific Theme Fonts](/slides/zh-hant/python-net/script-specific-font-mappings/)。

{{% alert color="info" title="Tip" %}}

欲取得更多簡報字型資訊，請參閱 [PowerPoint Fonts](/slides/zh-hant/python-net/powerpoint-fonts/)。

{{% /alert %}}

### **解析佈景字型參照**

在檢查文字時，[FontData.font_name](https://reference.aspose.com/slides/python-net/aspose.slides/fontdata/font_name/) 可能包含類似 `+mn-lt` 的佈景參照，而非字型名稱。請使用適當的 [IThemeEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides.theme/ithemeeffectivedata/) 呼叫 [FontData.get_font_name](https://reference.aspose.com/slides/python-net/aspose.slides/fontdata/get_font_name/) 以解析該參照。`+mj` 與 `+mn` 前綴選擇主要與次要字型集合；`-lt`、`-ea`、`-cs` 後綴分別選擇其 Latin、East Asian 與 Complex Script 字型。

透過 [Slide.create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides/slide/create_theme_effective/) 取得套用於檢查文字之物件的有效佈景主題。對於投影片上的普通文字，使用 `slide.create_theme_effective` 可確保情境包含該投影片的繼承佈景與區域覆寫。檢查版面配置或母片本身時，則使用它們各自的有效佈景。請勿假設第一個母片的佈景會套用至所有投影片。

以下範例建立一段明確參照次要 Latin 字型的文字。它透過 [OverrideTheme.init_font_scheme_from_inherited](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_font_scheme_from_inherited/) 初始化投影片字型方案，並將主要與次要 Latin 字族設為 `Arial` 與 `Calibri`，使結果在沒有輸入檔案的情況下可重現。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    theme = slide.theme_manager.override_theme
    theme.init_font_scheme_from_inherited()
    theme.font_scheme.major.latin_font = slides.FontData("Arial")
    theme.font_scheme.minor.latin_font = slides.FontData("Calibri")

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 20, 20, 400, 60)
    shape.text_frame.text = "Text using the minor theme font"

    portion = shape.text_frame.paragraphs[0].portions[0]
    portion.portion_format.latin_font = slides.FontData("+mn-lt")

    font = portion.portion_format.latin_font
    effective_theme = slide.create_theme_effective()
    print(f"{font.font_name} -> {font.get_font_name(effective_theme)}")

    explicit_font = slides.FontData("Verdana")
    print(f"{explicit_font.font_name} -> {explicit_font.get_font_name(effective_theme)}")
```

輸出為 `+mn-lt -> Calibri` 後接 `Verdana -> Verdana`。儲存的參照保持不變，而明確的字族名稱則如實回傳。若該段落使用 `+mj-lt`，則會解析為此佈景中的 `Arial`。

解析佈景參照會找出佈景指定的字型族，並不會檢查字型是否可用，也不會決定取代或字形備援後最終使用的字型檔案。請參閱 [Font Selection Sequence](/slides/zh-hant/python-net/font-selection-sequence/) 與 [Font Substitution](/slides/zh-hant/python-net/font-substitution/) 以了解這些獨立步驟。

## **複製或套用佈景主題**

以下工作流程解決不同的佈景主題相關問題。

### **將外部佈景套用至母片所依賴的投影片**

當您有 PowerPoint 佈景檔 (`.thmx`) 且想重新樣式化所有依賴特定母片的投影片時，可使用 [MasterSlide.apply_external_theme_to_depending_slides](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/apply_external_theme_to_depending_slides/)。從 [Presentation.masters](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/masters/) 集合（[MasterSlideCollection](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/)）選取母片，並將佈景檔路徑傳入方法。

此方法執行以下操作：

1. 以選取的母片為基礎建立新母片。
1. 將外部佈景套用至新母片。
1. 將先前依賴該母片的所有投影片指派給新母片。
1. 回傳新建立的 [MasterSlide](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/)。

以下範例將外部佈景套用至依賴第一個母片的投影片，並儲存簡報：

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    selected_master = presentation.masters[0]

    themed_master = selected_master.apply_external_theme_to_depending_slides("corporate-theme.thmx")
    print(f"Created master: {themed_master.name}")

    presentation.save("presentation-with-external-theme.pptx", slides.export.SaveFormat.PPTX)
```

無效、損毀或不支援的佈景可能會引發 [PptxException](https://reference.aspose.com/slides/python-net/aspose.slides/pptxexception/) 或其格式相關子類別。請驗證使用者提供的路徑、處理檔案系統存取失敗，並在佈景成功套用後才儲存簡報。

只有依賴選取母片的投影片會被重新指派。與其他母片相關的投影片會保留其現有母片與佈景。支援佈景的顏色、字型、填滿、線條、背景與效果會依外部佈景重新解析。直接指派的顏色、字型、填滿與其他明確格式化可能保持不變。版面配置層級與投影片層級的覆寫亦可能優先於新母片繼承的值。

佈景可能參照在執行環境中不存在的字型。為確保一致的渲染與匯出，請安裝所需字型、透過 [custom font sources](/slides/zh-hant/python-net/custom-font/) 提供，或設定 [font substitution](/slides/zh-hant/python-net/font-substitution/)。

此為直接的母片層級工作流程：方法接受 `.thmx` 檔案路徑，無需手動建立投影片層級或版面配置層級的佈景覆寫。

### **在多母片簡報中套用不同外部佈景**

若未事先知道相關母片，可透過 [Slide.layout_slide](https://reference.aspose.com/slides/python-net/aspose.slides/slide/layout_slide/) 及 [LayoutSlide.master_slide](https://reference.aspose.com/slides/python-net/aspose.slides/layoutslide/master_slide/) 從代表性投影片取得。套用任何佈景前請先保存原始母片參照，因為每次呼叫都會在簡報中建立另一個母片。

以下範例使用兩個章節的投影片定位其母片，並對每組投影片套用不同的外部佈景：

```python
import aspose.slides as slides

with slides.Presentation("multi-master-presentation.pptx") as presentation:
    if len(presentation.slides) < 5:
        print("The presentation does not contain the expected representative slides.")
    else:
        first_group_master = presentation.slides[0].layout_slide.master_slide
        second_group_master = presentation.slides[4].layout_slide.master_slide

        if first_group_master.slide_id == second_group_master.slide_id:
            print("The representative slides use the same master.")
        else:
            first_themed_master = first_group_master.apply_external_theme_to_depending_slides("blue-theme.thmx")
            second_themed_master = second_group_master.apply_external_theme_to_depending_slides("green-theme.thmx")

            print(f"First themed master: {first_themed_master.name}")
            print(f"Second themed master: {second_themed_master.name}")

            presentation.save("multi-master-with-external-themes.pptx", slides.export.SaveFormat.PPTX)
```

第一次呼叫僅影響依賴 `first_group_master` 的投影片，第二次呼叫僅影響依賴 `second_group_master` 的投影片。屬於其他母片的投影片不會被重新樣式化。

### **在搬移投影片時保留來源佈景**

若要將投影片搬移至另一個簡報且保留其原始設計，請使用 [MasterSlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/add_clone/) 將來源母片克隆至目標簡報，接著使用 [SlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/slidecollection/add_clone/) 與克隆的母片一起克隆投影片。這會將母片、其版面配置與關聯的佈景一起帶入。

```python
import aspose.slides as slides

with slides.Presentation("source-theme.pptx") as source:
    with slides.Presentation("target.pptx") as target:
        source_slide = source.slides[0]

        source_master = source_slide.layout_slide.master_slide
        cloned_master = target.masters.add_clone(source_master)
        target.slides.add_clone(source_slide, cloned_master, True)

        target.save("theme-preserved.pptx", slides.export.SaveFormat.PPTX)
```

在必須讓來源投影片在目的地保持相同外觀時，此為首選工作流程。單純將內容克隆至無關的目標母片可能會改變受佈景驅動的顏色、字型、背景與效果。

### **將佈景值套用至現有投影片**

若目標投影片必須停留在目前的母片與版面配置上，請從來源佈景初始化投影片層級的覆寫。使用 [OverrideTheme.init_color_scheme_from](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_color_scheme_from/)、[OverrideTheme.init_font_scheme_from](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_font_scheme_from/) 與 [OverrideTheme.init_format_scheme_from](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_format_scheme_from/) 方法將三個主要佈景組件複製到覆寫中。

```python
import aspose.slides as slides

with slides.Presentation("source-theme.pptx") as source:
    with slides.Presentation("target.pptx") as target:
        target_slide = target.slides[0]

        override_theme = target_slide.theme_manager.override_theme
        override_theme.init_color_scheme_from(source.master_theme.color_scheme)
        override_theme.init_font_scheme_from(source.master_theme.font_scheme)
        override_theme.init_format_scheme_from(source.master_theme.format_scheme)

        target.save("theme-applied-to-slide.pptx", slides.export.SaveFormat.PPTX)
```

此做法會變更該投影片使用的佈景，而不會改變其他投影片繼承的佈景。若要移除區域覆寫並回復至繼承值，請呼叫 [OverrideTheme.clear](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/clear/)。

### **將佈景覆寫套用至版面配置**

版面配置層級的覆寫會套用至使用該版面配置的投影片，除非特定投影片有自己的覆寫。相同的初始化方法可透過版面配置的 [LayoutSlideThemeManager](https://reference.aspose.com/slides/python-net/aspose.slides.theme/layoutslidethememanager/) 使用：

```python
import aspose.slides as slides

with slides.Presentation("source-theme.pptx") as source:
    with slides.Presentation("target.pptx") as target:
        target_slide = target.slides[0]
        
        override_theme = target_slide.layout_slide.theme_manager.override_theme
        override_theme.init_color_scheme_from(source.master_theme.color_scheme)
        override_theme.init_font_scheme_from(source.master_theme.font_scheme)
        override_theme.init_format_scheme_from(source.master_theme.format_scheme)

        target.save("theme-applied-to-layout.pptx", slides.export.SaveFormat.PPTX)
```

當需要多個版面配置與投影片共享相同基礎設計時，請使用母片或簡報層級的佈景；當某一版面配置族需要不同樣式時，使用版面配置覆寫；僅在真實例外情況下才使用投影片覆寫。過度的投影片層級覆寫會使之後的全域佈景變更更難預測。

## **更新佈景主題背景樣式**

佈景主題的背景填滿儲存在 [FormatScheme.background_fill_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/background_fill_styles/) 中。PowerPoint 在 UI 中可以呈現比此集合實際存儲的填滿定義更多的背景選項，因為 UI 能將佈景填滿與佈景顏色以及其他樣式參照結合。

![PowerPoint 簡報佈景的背景樣式庫](presentation-design_8.png)

在使用背景樣式之前，請檢查儲存的集合與目前的 [Background.style_index](https://reference.aspose.com/slides/python-net/aspose.slides/background/style_index/)。`style_index` 為 `0` 代表沒有佈景填滿；正值代表佈景背景樣式參照。這與直接以 Python 集合索引不同，`[0]` 代表第一個儲存的項目。請勿假設每個簡報都有相同數量的背景填滿樣式。

以下範例報告可用的背景填滿計數，將佈景背景參照指派給第一個母片，並儲存簡報：

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:

    background_styles = presentation.master_theme.format_scheme.background_fill_styles
    print(f"Background fill styles: {len(background_styles)}")

    if len(background_styles) == 0:
        raise RuntimeError("The presentation theme does not contain background fill styles.")

    master_slide = presentation.masters[0]
    master_slide.background.type = slides.BackgroundType.THEMED
    master_slide.background.style_index = 1

    presentation.save("theme-background.pptx", slides.export.SaveFormat.PPTX)
```

最終顯示結果取決於母片參照的佈景條目以及版面配置或投影片層級的任何背景覆寫。若投影片使用自己的背景，僅變更母片背景可能不會影響該投影片。需要得知繼承後最終背景時，請使用 [Background.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/background/get_effective/)。

{{% alert color="warning" title="Warning" %}}

請勿將 `style_index` 視為零基礎的集合索引。也請避免硬編碼某檔案的樣式編號，並假設在另一檔案中具有相同外觀；佈景樣式定義是針對簡報特定的。

{{% /alert %}}

{{% alert color="info" title="Tip" %}}

欲了解直接背景格式化與背景繼承，請參閱 [Presentation Background](/slides/zh-hant/python-net/presentation-background/)。

{{% /alert %}}

## **更新佈景主題效果**

佈景主題格式方案包含獨立的 [FormatScheme.fill_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/fill_styles/)、[FormatScheme.line_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/line_styles/)、以及 [FormatScheme.effect_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/effect_styles/) 集合。一般 Office 佈景常包含三個主要樣式條目，視覺上對應細緻、適中與強烈的格式化，但程式碼應檢查每個集合，而非假設固定的計數。

![細緻、適中與強烈的佈景效果套用於同一圖形](presentation-design_10.png)

在 Python 中存取這些集合時，索引是零基礎的：`[0]` 為第一個儲存的樣式，`[2]` 為第三個。圖形的樣式參照索引則是另一概念，透過 [ShapeStyle](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/) 暴露。修改佈景樣式會影響參照該佈景樣式的圖形；直接格式化的圖形可能保持不變。

以下範例檢查所需的樣式條目是否存在，變更第一個線條樣式、變更第三個填滿樣式，並在第三個效果樣式中啟用外部陰影，最後儲存結果：

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("Subtle_Moderate_Intense.pptx") as presentation:
    format_scheme = presentation.master_theme.format_scheme
    if len(format_scheme.line_styles) < 1 or len(format_scheme.fill_styles) < 3 or len(format_scheme.effect_styles) < 3:
        raise RuntimeError("The theme does not contain the style entries required by this example.")

    format_scheme.line_styles[0].fill_format.fill_type = slides.FillType.SOLID
    format_scheme.line_styles[0].fill_format.solid_fill_color.color = draw.Color.red
    format_scheme.fill_styles[2].fill_type = slides.FillType.SOLID
    format_scheme.fill_styles[2].solid_fill_color.color = draw.Color.forest_green
    format_scheme.effect_styles[2].effect_format.enable_outer_shadow_effect()
    format_scheme.effect_styles[2].effect_format.outer_shadow_effect.distance = 10

    presentation.save("theme-effects.pptx", slides.export.SaveFormat.PPTX)
```

對於參照這些插槽的圖形，第一個佈景線條樣式會變成紅色，第三個佈景填滿樣式會變為實心森林綠，第三個效果樣式會新增距離為 10 點的外部陰影。最終的視覺結果仍取決於每個圖形參照的樣式插槽以及直接格式化是否覆寫佈景。

![變更線條、填滿與陰影設定後的佈景效果樣式](presentation-design_11.png)

## **為圖形選取佈景填滿與線條樣式**

圖形可透過 [ShapeStyle.fill_style_index](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/fill_style_index/) 與 [ShapeStyle.line_style_index](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/line_style_index/) 獨立選取其填滿與輪廓。兩個屬性皆以 `1` 表示選取對應佈景集合的第一筆條目（`fill_styles[0]` 或 `line_styles[0]`），`2` 表示選取第二筆條目。

以下範例在新簡報的預設佈景中定義兩個填滿（金色與天藍）與兩個輪廓（6 pt 深藍與 12 pt 深紅），並在三個階段儲存投影片，讓您在 PowerPoint 中比較結果：

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    styles = presentation.master_theme.format_scheme

    gold_fill = styles.fill_styles[0]
    gold_fill.fill_type = slides.FillType.SOLID
    gold_fill.solid_fill_color.preset_color = slides.PresetColor.GOLD
    blue_fill = styles.fill_styles[1]
    blue_fill.fill_type = slides.FillType.SOLID
    blue_fill.solid_fill_color.preset_color = slides.PresetColor.SKY_BLUE

    thin_line = styles.line_styles[0]
    thin_line.fill_format.fill_type = slides.FillType.SOLID
    thin_line.fill_format.solid_fill_color.preset_color = slides.PresetColor.DARK_BLUE
    thin_line.width = 6
    thick_line = styles.line_styles[1]
    thick_line.fill_format.fill_type = slides.FillType.SOLID
    thick_line.fill_format.solid_fill_color.preset_color = slides.PresetColor.DARK_RED
    thick_line.width = 12

    shapes = presentation.slides[0].shapes
    left = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 205, 200, 130)
    right = shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 420, 205, 200, 130)
    left.shape_style.fill_style_index = 1
    right.shape_style.fill_style_index = 2
    left.shape_style.line_style_index = 1
    right.shape_style.line_style_index = 1
    presentation.save("01-initial.pptx", slides.export.SaveFormat.PPTX)

    right.shape_style.line_style_index = 2
    presentation.save("02-line-changed.pptx", slides.export.SaveFormat.PPTX)

    gold_fill.solid_fill_color.preset_color = slides.PresetColor.SEA_GREEN
    presentation.save("03-theme-changed.pptx", slides.export.SaveFormat.PPTX)
```

| 初始樣式 | 變更右側輪廓 | 編輯第一個佈景填滿 |
|:---:|:---:|:---:|
| ![金色與天藍矩形搭配細深藍輪廓](theme-style-initial.png) | ![天藍矩形現在有粗深紅輪廓](theme-style-line-changed.png) | ![左側矩形變成綠色，兩個輪廓保持不變](theme-style-fill-changed.png) |

選取不同的線條樣式只會變更右側矩形的輪廓。編輯第一個佈景填滿會更新所有使用該填滿的圖形，此例中僅左側矩形變為綠色。

在現有圖形上，區域的填色、線色或線寬可覆寫佈景樣式的該部分。若變更樣式索引後沒有可見效果，請檢查圖形的 [direct formatting](/slides/zh-hant/python-net/shape-formatting/)。

## **判斷有效實心填滿是否使用佈景顏色**

填滿可以直接儲存在物件上，或從段落、版面配置、母片、佈景樣式或其他格式層級繼承。呼叫 [FillFormat.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/fillformat/get_effective/) 可將此階層解析為不可變的 [IFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/)。首先檢查 [IFillFormatEffectiveData.fill_type](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/fill_type/)。只有當其為 `FillType.SOLID` 時，才應讀取實心填滿屬性。

對於實心填滿，[IFillFormatEffectiveData.solid_fill_color](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/solid_fill_color/) 會回傳繼承、佈景查找與顏色轉換後的最終 RGB 值。[IFillFormatEffectiveData.solid_fill_scheme_color](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/solid_fill_scheme_color/) 則回傳對應的邏輯 [SchemeColor](https://reference.aspose.com/slides/python-net/aspose.slides/schemecolor/) 插槽，例如 `TEXT1` 或 `ACCENT6`。`SchemeColor.NOT_DEFINED` 表示有效的實心填滿並非基於配色。若工作流程僅在佈景顏色或直接 RGB 之間切換，該值即表示直接 RGB 填滿。

請勿僅依賴區域的 [ColorFormat.scheme_color](https://reference.aspose.com/slides/python-net/aspose.slides/colorformat/scheme_color/) 來分類填滿。例如，文字段落本地未定義配色，則其本地值為 `NOT_DEFINED`，但其有效填滿可能繼承自佈景顏色而解析為 `TEXT1` 或 `ACCENT6`。相對地，`solid_fill_scheme_color` 告訴您是哪個邏輯佈景插槽產生了有效顏色，但不會說明該插槽來源於物件、段落、版面配置、母片或其他層級。

以下範例載入簡報，稽核圖形填滿與文字段落填滿，列印每個最終 RGB 值與關聯的配色槽，並標示不會追蹤佈景顏色變更的實心填滿：

```python
import aspose.slides as slides


def audit_fill(object_name, local_fill):
    effective_fill = local_fill.get_effective()

    if effective_fill.fill_type != slides.FillType.SOLID:
        print(f"{object_name}: fill type = {effective_fill.fill_type}; not a solid fill.")
        return

    rgb = effective_fill.solid_fill_color
    effective_scheme_color = effective_fill.solid_fill_scheme_color
    local_scheme_color = local_fill.solid_fill_color.scheme_color

    print(f"{object_name}: RGB = #{rgb.r:02X}{rgb.g:02X}{rgb.b:02X}")
    print(f"{object_name}: local scheme = {local_scheme_color}, effective scheme = {effective_scheme_color}")

    if effective_scheme_color == slides.SchemeColor.NOT_DEFINED:
        print(f"{object_name}: direct RGB or another non-scheme fill; audit as theme-independent.")
    else:
        print(f"{object_name}: theme-dependent through {effective_scheme_color}.")


with slides.Presentation("input.pptx") as presentation:
    for slide_index, slide in enumerate(presentation.slides):
        for shape_index, shape in enumerate(slide.shapes):
            shape_name = f"Slide {slide_index + 1}, shape {shape_index + 1}"
            audit_fill(shape_name, shape.fill_format)

            if isinstance(shape, slides.AutoShape):
                for paragraph_index, paragraph in enumerate(shape.text_frame.paragraphs):
                    for portion_index, portion in enumerate(paragraph.portions):
                        portion_name = f"{shape_name}, paragraph {paragraph_index + 1}, portion {portion_index + 1}"
                        audit_fill(portion_name, portion.portion_format.fill_format)
```

`NOT_DEFINED` 分支會提供一份稽核清單，列出不會因佈景顏色槽變更而更新的實心填滿。在簡報必須遵循新品牌調色盤時，請檢查這些物件。報告的 RGB 值仍顯示當前外觀，而配色槽則說明該外觀是否與佈景相連。

有效格式物件是快照。變更簡報佈景、佈景覆寫或任何繼承格式後，請再次呼叫 `get_effective` 並取得新的 `IFillFormatEffectiveData`，再進行比較或報告顏色。

## **讀取有效佈景值**

原始佈景物件僅告訴您在特定層級定義了什麼。有效值則告訴您投影片或圖形在繼承與區域覆寫解析後實際使用的內容。對於投影片，呼叫 [BaseOverrideThemeManager.create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/create_theme_effective/)。對於背景，使用 [Background.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/background/get_effective/)，對於填滿，使用 [FillFormat.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/fillformat/get_effective/)。

以下範例讀取投影片的有效佈景、背景與第一個圖形的填滿：

```python
import aspose.slides as slides

with slides.Presentation("input.pptx") as presentation:
    slide = presentation.slides[0]

    effective_theme = slide.theme_manager.create_theme_effective()
    effective_background = slide.background.get_effective()

    print(f"Effective major Latin font: {effective_theme.font_scheme.major.latin_font.font_name}")
    print(f"Effective minor Latin font: {effective_theme.font_scheme.minor.latin_font.font_name}")
    print(f"Effective background fill type: {effective_background.fill_format.fill_type}")

    if len(slide.shapes) > 0:
        effective_fill = slide.shapes[0].fill_format.get_effective()
        print(f"First shape effective fill type: {effective_fill.fill_type}")
        if effective_fill.fill_type == slides.FillType.SOLID:
            print(f"First shape effective fill color: {effective_fill.solid_fill_color}")
```

使用有效資料進行渲染診斷、驗證與比較。若僅檢查 [Presentation.master_theme](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/master_theme/)，可能會錯過母片、版面配置、投影片或圖形的覆寫，這些都會改變最終外觀。

## **常見問答**

**套用外部佈景會影響簡報中的每張投影片嗎？**

不會。[MasterSlide.apply_external_theme_to_depending_slides](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/apply_external_theme_to_depending_slides/) 僅重新指派依賴所選母片的投影片。使用其他母片的投影片會保留其現有佈景。

**我可以在不變更母片的情況下只對單一投影片套用佈景嗎？**

可以。使用投影片的 [SlideThemeManager](https://reference.aspose.com/slides/python-net/aspose.slides.theme/slidethememanager/) 並初始化其覆寫佈景。變更僅限於該投影片；其他投影片仍繼承其既有佈景。

**將佈景從一個簡報搬移到另一個簡報的最安全方式是？**

在搬移投影片且保留來源外觀時，使用 [MasterSlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/add_clone/) 將來源母片克隆至目標簡報，並以該母片使用 [SlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/slidecollection/add_clone/) 克隆投影片。這會同時保留母片、版面配置與佈景。

**如何查看繼承與覆寫之後的有效值？**

對投影片或版面配置佈景使用 [BaseOverrideThemeManager.create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/create_theme_effective/)，以及對格式物件（如 [Background.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/background/get_effective/) 與 [FillFormat.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/fillformat/get_effective/)）使用相應的有效資料方法。這些 API 會在繼承與覆寫套用後回傳解析後的值。