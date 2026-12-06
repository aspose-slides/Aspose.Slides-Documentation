---
title: PythonでPowerPointプレゼンテーションテーマを管理する
linktitle: プレゼンテーションテーマ
type: docs
weight: 10
url: /ja/python-net/presentation-theme/
keywords:
- PowerPointテーマ
- プレゼンテーションテーマ
- スライドテーマ
- テーマの設定
- テーマの変更
- テーマの管理
- 外部テーマ
- THMX
- テーマカラー
- 追加パレット
- テーマフォント
- テーマスタイル
- テーマ効果
- PowerPoint
- OpenDocument
- プレゼンテーション
- Python
- Aspose.Slides
description: "Aspose.Slides for Python（.NET経由）でマスタープレゼンテーションテーマを操作し、一貫したブランディングでPowerPointファイルを作成、カスタマイズ、変換します。"
---
## **はじめに**

プレゼンテーションのテーマは、色、フォント、背景スタイル、塗りつぶし、線、効果の調整されたセットを定義します。テーマ対応オブジェクトは、すべての視覚プロパティを固定値として保存する代わりに、これらの共有定義を参照するため、テーマを変更すると多くのオブジェクトが一度に更新されます。

Aspose.Slides では、プレゼンテーションレベルのテーマは [Presentation.master_theme](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/master_theme/) プロパティで利用できます。プレゼンテーションは、下位レベルでもテーマのオーバーライドを含めることができます。マスタは [MasterThemeManager.override_theme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/masterthememanager/override_theme/) を使用してプレゼンテーションテーマをオーバーライドでき、レイアウトは [BaseOverrideThemeManager.override_theme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/override_theme/) を使用して継承されたテーマをオーバーライドでき、個々のスライドも同様に行えます。実際には、スライドの有効テーマは次の継承チェーンを通して解決されます：プレゼンテーションテーマ、マスタオーバーライド、レイアウトオーバーライド、スライドオーバーライド。

![Theme components: colors, fonts, background styles, and effects](theme-constituents.png)

以下のセクションでは、最も一般的なテーマのワークフローを示します。テーマの検査、色とフォントの変更、テーマのコピーまたは適用、背景と効果スタイルの更新、継承とオーバーライドが解決された後の有効な値の取得です。

## **テーマの検査**

[MasterTheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/) オブジェクトはテーマの [color_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/color_scheme/)、[font_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/font_scheme/)、[format_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/mastertheme/format_scheme/) プロパティを公開します。変更前にこれらのコレクションを検査することは、外部ソースからのプレゼンテーションの場合に特に有用です。スタイルエントリの数と内容は変わり得ます。

次の例は、メインテーマのプロパティを読み取り、テーマに格納されている背景、塗りつぶし、線、効果スタイルの数を報告します。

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

ファイルが複数のマスタを使用している場合、すべてのスライドが同じ有効テーマを持つとは限りません。スライドに関連付けられたマスタを検査し、レイアウトまたはスライドのオーバーライドが存在する可能性がある場合は、後述の有効テーマワークフローを使用してください。

### **特定の色の有効な塗りつぶしと線スタイルを取得する**

シェイプに適用せずにテーマスタイルを比較するには、スライドのテーママネージャで [create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/create_theme_effective/) を呼び出します。得られたテーマの [format_scheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/ithemeeffectivedata/format_scheme/) を使用して、[get_fill_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/iformatschemeeffectivedata/get_fill_styles/) と [get_line_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/iformatschemeeffectivedata/get_line_styles/) を呼び出します。

両メソッドは `style_color` を使用して、提供された値に依存する色を解決します。テーマは変換を適用して、より明るいまたは暗い色相を生成できます。固定色は変更されません。

次の例は、赤と青を使用して新しいプレゼンテーションのデフォルトテーマの塗りつぶしと線スタイルを比較します。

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

デフォルトテーマでは、赤から青に切り替えると、実線の塗りつぶし色、グラデーションストップ色、線の色が変わります。線幅は 0.75、2、3 ポイントのままです。他のテーマでは異なる結果になることがあります。

これらのメソッドはテーマを変更したりシェイプにスタイルを割り当てたりせずに有効なテーマスタイルを検査します。ローカルの書式設定がそれらのスタイルを上書きする可能性があります。シェイプの最終的な外観を検査するには、[Shape Effective Properties](/slides/ja/python-net/shape-effective-properties/) を参照してください。

## **テーマの色を変更する**

テーマ対応の塗りつぶし、線、テキストは [SchemeColor](https://reference.aspose.com/slides/python-net/aspose.slides/schemecolor/) 列挙体の論理色を参照できます。テーマの [ColorScheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/colorscheme/) で対応するエントリを変更すると、まだそのテーマ色を参照しているすべてのオブジェクトが新しい値に解決されます。直接 RGB 色を使用しているオブジェクトはテーマ色の更新の影響を受けません。

次のエンドツーエンドの例は、`ACCENT4` を使用するシェイプを作成し、テーマの `accent4` 色を赤に変更し、プレゼンテーションを保存して再度開き、実際の塗りつぶし色を出力します。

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

矩形は `ACCENT4` にリンクされたままで、テーマが変更されると表示色が赤になります。シェイプ上でスキームカラーを直接の色に置き換えると、以降の `accent4` の変更はその塗りつぶしに影響しなくなります。

### **追加パレットから色を使用する**

PowerPoint はテーマカラーに対して明るい・暗いバリアントを生成するために色変換を適用します。Aspose.Slides はこれらの変換を [ColorTransformOperation](https://reference.aspose.com/slides/python-net/aspose.slides/colortransformoperation/) 列挙体で公開しています。

![Main theme colors and lighter and darker colors generated from the additional palette](additional-palette-colors.png)

**1** - メインテーマカラー。

**2** - メインテーマカラーから生成された明るい・暗いバリアント。

次の例は、`ACCENT4` に基づく 6 つの矩形を作成し、うち 5 つに輝度変換を適用して結果を保存します。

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

これらのバリアントはテーマカラーに基づいたままです。`accent4` が後で変更されると、変換された色は新しい `accent4` の値から再計算されます。

### **`SchemeColor` の値を `ColorScheme` スロットにマッピングする**

[SchemeColor](https://reference.aspose.com/slides/python-net/aspose.slides/schemecolor/) 列挙体は `TEXT1`、`BACKGROUND1`、`TEXT2`、`BACKGROUND2` を使用し、[ColorScheme](https://reference.aspose.com/slides/python-net/aspose.slides.theme/colorscheme/) は同じテーマスロットを `dark1`、`light1`、`dark2`、`light2` として公開します。マッピングは固定されています。

* `TEXT1` = `dark1`
* `BACKGROUND1` = `light1`
* `TEXT2` = `dark2`
* `BACKGROUND2` = `light2`

これらは同じテーマスロットの別名であり、動的に変換される値ではありません。

## **テーマのフォントを変更する**

テーマフォントスキームは見出し用のメジャーフォントセットと本文用のマイナーフォントセットを含みます。[FontScheme.major](https://reference.aspose.com/slides/python-net/aspose.slides.theme/fontscheme/major/) と [FontScheme.minor](https://reference.aspose.com/slides/python-net/aspose.slides.theme/fontscheme/minor/) プロパティでそれらのセットにアクセスできます。

PowerPoint 互換のテーマフォント識別子はテキスト書式設定で使用できます。

* `+mn-lt` - 本文フォント ラテン文字 (Minor Latin Font)
* `+mj-lt` - 見出しフォント ラテン文字 (Major Latin Font)
* `+mn-ea` - 本文フォント 東アジア文字 (Minor East Asian Font)
* `+mj-ea` - 見出しフォント 東アジア文字 (Major East Asian Font)
* `+mn-cs` - 本文フォント 複雑スクリプト (Minor Complex Script Font)
* `+mj-cs` - 見出しフォント 複雑スクリプト (Major Complex Script Font)

次の例は、メジャー ラテンテーマフォントを使用する見出しと、マイナー ラテンテーマフォントを使用する本文行を作成し、テーマフォントを変更して結果を保存します。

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

見出しはメジャーフォントに、本文はマイナーフォントに従います。テーマ識別子ではなく明示的なフォント名が設定されているテキストは、テーマフォントスキームが変更されても自動的に切り替わりません。

メジャーとマイナーフォントコレクションには、キリル文字、アラビア文字、日本語、ジョージア文字、ターナ文字など、個別の書字システム向けのフォントマッピングも含めることができます。これらのマッピングを検査、追加、置換、削除するには、[Script-Specific Theme Fonts](/slides/ja/python-net/script-specific-font-mappings/) を参照してください。

{{% alert color="info" title="Tip" %}}
プレゼンテーションフォントに関する詳細は、[PowerPoint Fonts](/slides/ja/python-net/powerpoint-fonts/) を参照してください。
{{% /alert %}}

### **テーマフォント参照を解決する**

テキストを検査する際、[FontData.font_name](https://reference.aspose.com/slides/python-net/aspose.slides/fontdata/font_name/) には `+mn-lt` のようなテーマ参照が含まれることがあります。適切な [IThemeEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides.theme/ithemeeffectivedata/) を使用して [FontData.get_font_name](https://reference.aspose.com/slides/python-net/aspose.slides/fontdata/get_font_name/) を呼び出すとその参照が解決されます。`+mj` と `+mn` プレフィックスはそれぞれメジャーとマイナーフォントセットを選択し、`-lt`、`-ea`、`-cs` サフィックスがラテン、東アジア、複雑スクリプトのフォントを選択します。

有効テーマは、対象テキストが属するオブジェクトの [Slide.create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides/slide/create_theme_effective/) で取得します。スライド上の普通のテキストの場合は `slide.create_theme_effective` を使用して、そのスライドの継承テーマとローカルオーバーライドを含むコンテキストを取得します。レイアウトやマスタ自体を検査する場合は、それぞれの有効テーマを使用してください。最初のマスタのテーマがすべてのスライドに適用されると仮定しないでください。

次の例は、マイナー ラテンフォントを明示的に参照するテキスト部分を作成し、[OverrideTheme.init_font_scheme_from_inherited](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_font_scheme_from_inherited/) でスライドのフォントスキームを初期化し、メジャーとマイナー ラテンファミリをそれぞれ `Arial` と `Calibri` に設定します。これにより入力ファイルなしで結果を再現できます。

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

出力は `+mn-lt -> Calibri` の後に `Verdana -> Verdana` となります。保存された参照は変更されず、明示的なファミリ名がそのまま返されます。`+mj-lt` を使用していれば、このテーマでは `Arial` に解決されます。

テーマ参照の解決は、テーマが指定したフォントファミリを特定しますが、フォントの可用性や置換・代替フォントの最終的な使用は確認しません。これらの別ステップについては、[Font Selection Sequence](/slides/ja/python-net/font-selection-sequence/) と [Font Substitution](/slides/ja/python-net/font-substitution/) を参照してください。

## **テーマのコピーまたは適用**

以下のワークフローは、さまざまなテーマ関連の課題を解決します。

### **外部テーマをマスタ依存スライドに適用する**

PowerPoint テーマファイル (`.thmx`) があり、特定のマスタに依存するすべてのスライドのスタイルを変更したい場合は、[MasterSlide.apply_external_theme_to_depending_slides](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/apply_external_theme_to_depending_slides/) を使用します。対象のマスタは [Presentation.masters](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/masters/) コレクション ([MasterSlideCollection](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/)) から選択し、メソッドにテーマファイルパスを渡します。

メソッドは次の操作を行います。

1. 選択したマスタを基に新しいマスタスライドを作成します。
1. 外部テーマを新しいマスタに適用します。
1. 以前に選択したマスタに依存していたすべてのスライドに新しいマスタを割り当てます。
1. 新しく作成された [MasterSlide](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/) を返します。

次の例は、最初のマスタに依存するスライドに外部テーマを適用し、プレゼンテーションを保存します。

```python
import aspose.slides as slides

with slides.Presentation("presentation.pptx") as presentation:
    selected_master = presentation.masters[0]

    themed_master = selected_master.apply_external_theme_to_depending_slides("corporate-theme.thmx")
    print(f"Created master: {themed_master.name}")

    presentation.save("presentation-with-external-theme.pptx", slides.export.SaveFormat.PPTX)
```

無効、破損、またはサポートされていないテーマは [PptxException](https://reference.aspose.com/slides/python-net/aspose.slides/pptxexception/) やそのフォーマット関連サブクラスを引き起こす可能性があります。ユーザーが指定したパスの検証、ファイルシステムアクセス失敗の処理、テーマが正常に適用された後にのみプレゼンテーションを保存してください。

選択したマスタに依存していたスライドだけが再割り当てされます。その他のマスタに関連付けられたスライドは既存のマスタとテーマを保持します。テーマ対応の色、フォント、塗りつぶし、線、背景、効果は外部テーマに対して解決されます。直接割り当てられた色、フォント、塗りつぶし、その他の明示的な書式設定は変更されないままになることがあります。レイアウトレベルおよびスライドレベルのオーバーライドは、新しいマスタから継承された値よりも優先されることがあります。

テーマは実行環境に存在しないフォントを参照することがあります。一貫したレンダリングとエクスポートのために、必要なフォントをインストールするか、[custom font sources](/slides/ja/python-net/custom-font/) を通じて提供するか、[font substitution](/slides/ja/python-net/font-substitution/) を構成してください。

これは直接的なマスタレベルのワークフローです。メソッドは `.thmx` ファイルへのパスを受け取り、スライドレベルやレイアウトレベルのテーマオーバーライドを手動で作成する必要はありません。

### **マルチマスタ プレゼンテーションで異なる外部テーマを適用する**

対象マスタが事前に分からない場合は、[Slide.layout_slide](https://reference.aspose.com/slides/python-net/aspose.slides/slide/layout_slide/) と [LayoutSlide.master_slide](https://reference.aspose.com/slides/python-net/aspose.slides/layoutslide/master_slide/) を使用して代表的なスライドから取得し、テーマを適用する前に元のマスタ参照を保存してください。各呼び出しはプレゼンテーションに新しいマスタを作成します。

次の例は、2 つのセクションのスライドからそれぞれのマスタを特定し、各グループに別々の外部テーマを適用します。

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

最初の呼び出しは `first_group_master` に依存するスライドのみを変更し、2 番目の呼び出しは `second_group_master` に依存するスライドのみを変更します。他のマスタに属するスライドは再スタイルされません。

### **スライドを移動するときにソーステーマを保持する**

スライドを別のプレゼンテーションに移動し、元のデザインを保持したい場合は、[MasterSlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/add_clone/) でソースマスタをターゲットプレゼンテーションにクローンし、続いて [SlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/slidecollection/add_clone/) でスライドとクローンしたマスタをコピーします。これによりマスタ、レイアウト、関連テーマが一緒に持ち込まれます。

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

この方法は、ソーススライドが宛先でも同じ外観になることが必須の場合に推奨されます。無関係な宛先マスタにコンテンツだけをクローンすると、テーマ駆動の色、フォント、背景、効果が変わる可能性があります。

### **既存スライドにテーマ値を適用する**

対象スライドを現在のマスタやレイアウトのままにしたい場合は、ソーステーマからスライドレベルのオーバーライドを初期化します。次のメソッドは 3 つの主要テーマコンポーネントをオーバーライドにコピーします： [OverrideTheme.init_color_scheme_from](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_color_scheme_from/)、[OverrideTheme.init_font_scheme_from](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_font_scheme_from/)、[OverrideTheme.init_format_scheme_from](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/init_format_scheme_from/)。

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

これにより他のスライドが継承しているテーマは変わらず、対象スライドだけのテーマが変更されます。ローカルオーバーライドを削除して継承値に戻すには、[OverrideTheme.clear](https://reference.aspose.com/slides/python-net/aspose.slides.theme/overridetheme/clear/) を呼び出してください。

### **レイアウトにテーマオーバーライドを適用する**

レイアウトレベルのオーバーライドは、そのレイアウトを使用するスライドに適用されます（ただし個々のスライドが独自のオーバーライドを持つ場合は除く）。同じ初期化メソッドはレイアウトの [LayoutSlideThemeManager](https://reference.aspose.com/slides/python-net/aspose.slides.theme/layoutslidethememanager/) を通して使用できます。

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

多くのレイアウトやスライドが同一の基本デザインを共有する場合はマスタまたはプレゼンテーションレベルのテーマを使用し、特定のレイアウトファミリで異なるスタイリングが必要な場合はレイアウトオーバーライドを、真の例外だけにスライドオーバーライドを使用してください。過剰なスライドレベルのオーバーライドは、後のグローバルテーマ変更を予測しにくくします。

## **テーマの背景スタイルを更新する**

テーマの背景塗りつぶしは [FormatScheme.background_fill_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/background_fill_styles/) に格納されています。PowerPoint の UI は、このコレクションに物理的に格納されている塗りつぶし定義の数以上の背景選択肢を提示できます。これは、テーマ塗りつぶしとテーマカラー、その他のスタイル参照を組み合わせることができるためです。

![PowerPoint background style gallery for a presentation theme](presentation-design_8.png)

背景スタイルを使用する前に、格納されたコレクションと現在の [Background.style_index](https://reference.aspose.com/slides/python-net/aspose.slides/background/style_index/) を検査してください。`style_index` が `0` の場合はテーマ塗りつぶしなし、正の値はテーマ背景スタイル参照を意味します。これは Python のコレクションインデックスとは異なり、`[0]` が最初の格納項目を指す点に注意してください。すべてのプレゼンテーションが同じ数の背景塗りつぶしスタイルを持つとは限りません。

次の例は利用可能な背景塗りつぶし数を報告し、最初のマスタにテーマ背景参照を割り当て、プレゼンテーションを保存します。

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

表示結果はマスタが参照するテーマエントリと、レイアウトまたはスライドレベルでの背景オーバーライドに依存します。スライドが独自の背景を使用している場合、マスタ背景だけを変更してもそのスライドの外観は変わらないことがあります。継承後の最終背景を知りたい場合は、[Background.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/background/get_effective/) を使用してください。

{{% alert color="warning" title="Warning" %}}
`style_index` をゼロベースのコレクションインデックスとして扱わないでください。また、あるファイルで使用したスタイル番号をハードコードして別ファイルでも同じ外観になると想定しないでください。テーマスタイル定義はプレゼンテーション固有です。
{{% /alert %}}

{{% alert color="info" title="Tip" %}}
直接的な背景書式設定と背景継承については、[Presentation Background](/slides/ja/python-net/presentation-background/) を参照してください。
{{% /alert %}}

## **テーマ効果を更新する**

テーマのフォーマットスキームには、[FormatScheme.fill_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/fill_styles/)、[FormatScheme.line_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/line_styles/)、[FormatScheme.effect_styles](https://reference.aspose.com/slides/python-net/aspose.slides.theme/formatscheme/effect_styles/) の個別コレクションが含まれます。典型的な Office テーマは、視覚的に「微妙」「中程度」「強い」フォーマットに対応する 3 つの主要スタイルエントリを持つことが多いですが、コード側では固定数を仮定せず、各コレクションを検査してください。

![Subtle, moderate, and intense theme effects applied to the same shape](presentation-design_10.png)

Python でこれらのコレクションにアクセスする場合、インデックスはゼロベースです：`[0]` が最初のスタイル、`[2]` が3番目のスタイルです。シェイプの style-reference インデックスは別概念で、[ShapeStyle](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/) によって公開されます。テーマスタイルを変更すると、そのテーマスタイルを参照しているシェイプに影響しますが、直接書式設定されたシェイプは変更されないままです。

次の例は、必要なスタイルエントリが存在することを確認し、最初の線スタイルを変更し、3 番目の塗りつぶしスタイルを変更し、3 番目の効果スタイルに外側の影を有効にして結果を保存します。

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

これらのスロットを参照しているシェイプでは、最初のテーマ線スタイルが赤になり、3 番目のテーマ塗りつぶしスタイルが実線の森林緑になり、3 番目の効果スタイルに距離 10 ポイントの外側の影が追加されます。最終的なビジュアルは、各シェイプがどのスロットを参照しているか、直接書式設定がテーマを上書きしているかに依存します。

![Theme effect styles after changing line, fill, and shadow settings](presentation-design_11.png)

## **シェイプのテーマ塗りつぶしと線スタイルを選択する**

シェイプは [ShapeStyle.fill_style_index](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/fill_style_index/) と [ShapeStyle.line_style_index](https://reference.aspose.com/slides/python-net/aspose.slides/shapestyle/line_style_index/) を使用して、塗りつぶしとアウトラインを個別に選択できます。両プロパティとも、インデックス `1` が対応するテーマコレクションの最初のエントリ（`fill_styles[0]` または `line_styles[0]`）を、インデックス `2` が2番目のエントリを選択します。

次の例は、新しいプレゼンテーションのデフォルトテーマで、2 つの塗りつぶし（金色と空色）と 2 つのアウトライン（6 pt の濃い青、12 pt の濃い赤）を定義し、3 つの段階でスライドを保存して PowerPoint で結果を比較できるようにします。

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

| 初期スタイル | 右側のアウトラインを変更 | 最初のテーマ塗りつぶしを編集 |
|:---:|:---:|:---:|
| ![Gold and sky-blue rectangles with matching thin dark blue outlines](theme-style-initial.png) | ![The sky-blue rectangle now has a thick dark red outline](theme-style-line-changed.png) | ![The left rectangle is now green and both outlines are unchanged](theme-style-fill-changed.png) |

異なる線スタイルを選択すると、右側の矩形のアウトラインだけが変わります。最初のテーマ塗りつぶしを編集すると、それを使用しているすべてのシェイプが更新されます。この例では左側の矩形が緑に変わります。

既存シェイプでは、ローカルの塗りつぶし色、線色、線幅がテーマスタイルのその部分を上書きすることがあります。スタイルインデックスを変更しても視覚的な変化がない場合は、シェイプの [direct formatting](/slides/ja/python-net/shape-formatting/) を確認してください。

## **有効な単色塗りつぶしがテーマカラーを使用しているか判断する**

塗りつぶしはオブジェクトに直接保存されるか、段落、レイアウト、マスタ、テーマスタイル、または他の書式レベルから継承されます。[FillFormat.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/fillformat/get_effective/) を呼び出すと、その階層が不変の [IFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/) に解決されます。まず [IFillFormatEffectiveData.fill_type](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/fill_type/) を確認します。`FillType.SOLID` の場合にのみ、単色塗りつぶしプロパティを読み取ります。

単色塗りつぶしの場合、[IFillFormatEffectiveData.solid_fill_color](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/solid_fill_color/) は継承、テーマ参照、色変換が適用された後の最終的な RGB 値を返します。[IFillFormatEffectiveData.solid_fill_scheme_color](https://reference.aspose.com/slides/python-net/aspose.slides/ifillformateffectivedata/solid_fill_scheme_color/) は対応する論理 [SchemeColor](https://reference.aspose.com/slides/python-net/aspose.slides/schemecolor/) スロット（例: `TEXT1`、`ACCENT6`）を返します。`SchemeColor.NOT_DEFINED` は有効な単色塗りつぶしがスキームカラーに基づいていないことを意味します。テーマカラーまたは直接 RGB 色のいずれかのみが使用されるワークフローでは、この値が直接 RGB 塗りつぶしを識別します。

ローカルの [ColorFormat.scheme_color](https://reference.aspose.com/slides/python-net/aspose.slides/colorformat/scheme_color/) のみで塗りつぶしを分類しないでください。たとえば、テキスト部分にローカルで定義されたスキームカラーがない場合、ローカル値は `NOT_DEFINED` ですが、実際の有効塗りつぶしはテーマカラーを継承して `TEXT1` や `ACCENT6` に解決されることがあります。逆に、`solid_fill_scheme_color` はどの論理テーマスロットが有効色を生成したかを示しますが、そのスロットがオブジェクト、段落、レイアウト、マスタ、または他のレベルから来たかは示しません。

次の例はプレゼンテーションをロードし、シェイプ塗りつぶしとテキスト部分塗りつぶしの両方を監査し、最終的な RGB 値と関連スキームカラーを出力し、テーマカラーの変更に追随しない単色塗りつぶしにフラグを付けます。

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

`NOT_DEFINED` ブランチは、テーマカラー スロットの変更に応答しない単色塗りつぶしの監査リストを提供します。新しいブランド パレットに従う必要があるプレゼンテーションの対象オブジェクトを確認してください。報告された RGB 値は現在の外観を示し、スキーム値はその外観がテーマに接続されているかを説明します。

有効書式オブジェクトはスナップショットです。プレゼンテーションテーマ、テーマオーバーライド、または任意の継承書式を変更した後は、再度 `get_effective` を呼び出し、新しい `IFillFormatEffectiveData` オブジェクトを取得してから色を比較または報告してください。

## **有効なテーマ値を読み取る**

生のテーマオブジェクトは特定レベルで定義された内容を示しますが、有効値は継承とローカルオーバーライドが解決された後にスライドやシェイプが実際に使用するものを示します。スライドの場合は [BaseOverrideThemeManager.create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/create_theme_effective/) を呼び出します。背景の場合は [Background.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/background/get_effective/)、塗りつぶしの場合は [FillFormat.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/fillformat/get_effective/) を使用します。

次の例はスライドから有効テーマ、背景、最初のシェイプ塗りつぶしを読み取ります。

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

有効データはレンダリング診断、検証、比較に使用してください。[Presentation.master_theme](https://reference.aspose.com/slides/python-net/aspose.slides/presentation/master_theme/) だけを検査すると、マスタ、レイアウト、スライド、シェイプのオーバーライドで最終的な外観が変わっている場合に見落とすことがあります。

## **FAQ**

**外部テーマを適用するとプレゼンテーション内のすべてのスライドに影響しますか？**

いいえ。[MasterSlide.apply_external_theme_to_depending_slides](https://reference.aspose.com/slides/python-net/aspose.slides/masterslide/apply_external_theme_to_depending_slides/) は選択されたマスタに依存するスライドのみを再割り当てします。他のマスタを使用しているスライドは既存のテーマを保持します。

**マスタを変更せずに単一のスライドにテーマを適用できますか？**

はい。スライドの [SlideThemeManager](https://reference.aspose.com/slides/python-net/aspose.slides.theme/slidethememanager/) を使用し、オーバーライドテーマを初期化します。変更はそのスライドにローカルに留まり、他のスライドは既存のテーマを継承し続けます。

**テーマを別のプレゼンテーションに安全に持ち込む方法は？**

スライドを移動して元の外観を保持する場合は、[MasterSlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/masterslidecollection/add_clone/) と [SlideCollection.add_clone](https://reference.aspose.com/slides/python-net/aspose.slides/slidecollection/add_clone/) を使用して、ソースマスタとそのスライドを宛先にクローンします。これによりマスタ、レイアウト、テーマが一緒に保持されます。

**継承とオーバーライドの後の有効値はどう確認できますか？**

スライドまたはレイアウトのテーマには [BaseOverrideThemeManager.create_theme_effective](https://reference.aspose.com/slides/python-net/aspose.slides.theme/baseoverridethememanager/create_theme_effective/) を使用し、[Background.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/background/get_effective/) や [FillFormat.get_effective](https://reference.aspose.com/slides/python-net/aspose.slides/fillformat/get_effective/) といった対応する effective-data メソッドを呼び出してください。これらの API は継承とオーバーライドが適用された後の解決済み値を返します。