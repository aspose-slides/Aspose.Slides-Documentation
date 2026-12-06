---
title: Javaでプレゼンテーションテーマを管理する
linktitle: プレゼンテーションテーマ
type: docs
weight: 10
url: /ja/java/presentation-theme/
keywords:
- PowerPoint テーマ
- プレゼンテーションテーマ
- スライドテーマ
- テーマを設定
- テーマを変更
- テーマを管理
- 外部テーマ
- THMX
- テーマカラー
- 追加パレット
- テーマフォント
- テーマスタイル
- テーマエフェクト
- PowerPoint
- OpenDocument
- プレゼンテーション
- Java
- Aspose.Slides
description: "Aspose.Slides for Java でマスタープレゼンテーションテーマを使用し、一貫したブランディングで PowerPoint ファイルを作成、カスタマイズ、変換します。"
---
## **はじめに**

プレゼンテーションのテーマは、色、フォント、背景スタイル、塗りつぶし、線、エフェクトの調整されたセットを定義します。テーマ対応オブジェクトは、これらの共有定義を参照し、すべての視覚プロパティを固定値として保持しないため、テーマを変更すると多くのオブジェクトが一度に更新されます。

Aspose.Slides では、プレゼンテーション レベルのテーマは [Presentation.getMasterTheme](https://reference.aspose.com/slides/java/com.aspose.slides/presentation/) から取得できます。プレゼンテーションは、下位レベルでテーマのオーバーライドを保持することもできます。マスターは [MasterThemeManager.getOverrideTheme](https://reference.aspose.com/slides/java/com.aspose.slides/masterthememanager/) を介してプレゼンテーション テーマをオーバーライドでき、レイアウトまたは個々のスライドは [BaseOverrideThemeManager.getOverrideTheme](https://reference.aspose.com/slides/java/com.aspose.slides/baseoverridethememanager/) を介して継承されたテーマをオーバーライドできます。実際には、スライドの有効なテーマは次の継承チェーンで解決されます: プレゼンテーション テーマ → マスター オーバーライド → レイアウト オーバーライド → スライド オーバーライド。

![Theme components: colors, fonts, background styles, and effects](theme-constituents.png)

以下のセクションでは、最も一般的なテーマ ワークフローを示します。テーマの検査、色とフォントの変更、テーマのコピーまたは適用、背景とエフェクト スタイルの更新、継承とオーバーライドが解決された後の有効値の取得です。

## **テーマの検査**

[MasterTheme](https://reference.aspose.com/slides/java/com.aspose.slides/mastertheme/) オブジェクトは、[MasterTheme.getColorScheme](https://reference.aspose.com/slides/java/com.aspose.slides/mastertheme/)、[MasterTheme.getFontScheme](https://reference.aspose.com/slides/java/com.aspose.slides/mastertheme/)、[MasterTheme.getFormatScheme](https://reference.aspose.com/slides/java/com.aspose.slides/mastertheme/) を通じてテーマのカラースキーム、フォントスキーム、フォーマットスキームを公開します。変更前にこれらのコレクションを検査することは、外部ソースから取得したプレゼンテーションの場合に特に有用です。スタイルエントリの数と内容は変わる可能性があります。

次の例は、メイン テーマ プロパティを読み取り、テーマに格納されている背景、塗りつぶし、線、エフェクト スタイルの数を報告します。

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

ファイルが複数のマスターを使用している場合、すべてのスライドが同じ有効テーマを持つとは限りません。スライドに関連付けられたマスターを検査し、レイアウトまたはスライドのオーバーライドが存在する可能性がある場合は、後述の有効テーマ ワークフローを使用してください。

### **特定の色に対する有効な塗りつぶしと線スタイルの取得**

シェイプに適用せずにテーマ スタイルを比較するには、スライドのテーマ マネージャーで [createThemeEffective](https://reference.aspose.com/slides/java/com.aspose.slides/baseoverridethememanager/#createThemeEffective--) を呼び出します。取得したテーマの [getFormatScheme](https://reference.aspose.com/slides/java/com.aspose.slides/ithemeeffectivedata/#getFormatScheme--) を使用して、[getFillStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatschemeeffectivedata/#getFillStyles-java.awt.Color-) と [getLineStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatschemeeffectivedata/#getLineStyles-java.awt.Color-) を呼び出します。

両メソッドは `styleColor` を使用して、提供された値に依存する色を解決します。テーマは変換を適用して明るいまたは暗い色調を生成できます。固定色は変更されません。

次の例は、新しいプレゼンテーションのデフォルト テーマで赤と青を使用して塗りつぶしと線スタイルを比較します。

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

デフォルト テーマでは、赤から青に切り替えると、実線の塗りつぶし色、グラデーションストップ色、線色が変わります。線幅は 0.75、2、3 ポイントのままです。他のテーマでは異なる結果になることがあります。

これらのメソッドはテーマ スタイルを変更したりシェイプにスタイルを割り当てたりせずに有効なテーマ スタイルを検査します。ローカルの書式設定がそれらのスタイルを上書きすることがあります。シェイプの最終的な外観を検査するには、[Shape Effective Properties](/slides/ja/java/shape-effective-properties/) を参照してください。

## **テーマの色の変更**

テーマ対応の塗りつぶし、線、テキストは [SchemeColor](https://reference.aspose.com/slides/java/com.aspose.slides/schemecolor/) 列挙体の論理色を参照できます。対応するエントリを [IColorScheme](https://reference.aspose.com/slides/java/com.aspose.slides/icolorscheme/) で変更すると、まだそのテーマ色を参照しているすべてのオブジェクトが新しい値に再解決されます。直接 RGB 色を使用しているオブジェクトはテーマ色の更新によって変更されません。

次のエンドツーエンドの例は、`Accent4` を使用するシェイプを作成し、テーマの `Accent4` 色を赤に変更し、プレゼンテーションを保存して再度開き、最終的な塗りつぶし色を出力します。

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

長方形は `Accent4` にリンクされたままであるため、テーマが変更されると可視色が赤になります。シェイプ上で直接色に変更した場合、以後の `Accent4` の変更はその塗りつぶしに影響しません。

### **追加パレットから色を使用する**

PowerPoint はテーマ色から明るい・暗いバリエーションを色変換で導出します。Aspose.Slides はこれらの変換を [ColorTransformOperation](https://reference.aspose.com/slides/java/com.aspose.slides/colortransformoperation/) 列挙体で公開しています。

![Main theme colors and lighter and darker colors generated from the additional palette](additional-palette-colors.png)

**1** – メイン テーマ 色。  
**2** – メイン テーマ 色から生成された明るい・暗いバリエーション。

次の例は、`Accent4` に基づく 6 つの長方形を作成し、うち 5 つに輝度変換を適用して結果を保存します。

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

これらのバリエーションはテーマ色に基づいたままです。`Accent4` が後で変更されると、変換された色は新しい `Accent4` の値から再計算されます。

### **`SchemeColor` 値を `IColorScheme` スロットにマップする**

[SchemeColor](https://reference.aspose.com/slides/java/com.aspose.slides/schemecolor/) 列挙体は `Text1`、`Background1`、`Text2`、`Background2` を使用し、[IColorScheme](https://reference.aspose.com/slides/java/com.aspose.slides/icolorscheme/) は同じテーマスロットを `Dark1`、`Light1`、`Dark2`、`Light2` として公開します。マッピングは固定です。

* `Text1` = `Dark1`  
* `Background1` = `Light1`  
* `Text2` = `Dark2`  
* `Background2` = `Light2`

これらは同一スロットの別名であり、動的に変換される値ではありません。

## **テーマのフォントの変更**

テーマ フォント スキームは見出し用のメジャーフォントセットと本文用のマイナーフォントセットを含みます。`[IFontScheme.getMajor](https://reference.aspose.com/slides/java/com.aspose.slides/ifontscheme/)` と `[IFontScheme.getMinor](https://reference.aspose.com/slides/java/com.aspose.slides/ifontscheme/)` メソッドがそれらのセットを公開します。

PowerPoint 互換のテーマ フォント 識別子はテキスト書式設定で使用できます。

* `+mn-lt` – 本文フォント ラテン文字 (Minor Latin Font)  
* `+mj-lt` – 見出しフォント ラテン文字 (Major Latin Font)  
* `+mn-ea` – 本文フォント 東アジア文字 (Minor East Asian Font)  
* `+mj-ea` – 見出しフォント 東アジア文字 (Major East Asian Font)  
* `+mn-cs` – 本文フォント 複合スクリプト (Minor Complex Script Font)  
* `+mj-cs` – 見出しフォント 複合スクリプト (Major Complex Script Font)

次の例は、メジャー ラテン テーマ フォントを使用する見出しと、マイナー ラテン テーマ フォントを使用する本文行を作成し、フォントを変更して結果を保存します。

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

見出しはメジャーフォントに、本文はマイナーフォントに従います。テーマ 識別子ではなく明示的なフォント名が設定されているテキストは、テーマ フォント スキームが変更されても自動的には切り替わりません。

メジャー・マイナー フォント コレクションは、キリル文字、アラビア文字、日本語、ジョージア文字、サーナ文字など、個別の表記システム向けのフォント マッピングも保持できます。これらのマッピングの検査、追加、置換、削除は、[Script-Specific Theme Fonts](/slides/ja/java/script-specific-font-mappings/) を参照してください。

{{% alert color="info" title="Tip" %}}
プレゼンテーション フォントの詳細情報は、[PowerPoint Fonts](/slides/ja/java/powerpoint-fonts/) を参照してください。
{{% /alert %}}

### **テーマ フォント参照の解決**

テキストを検査するとき、`[IFontData.getFontName](https://reference.aspose.com/slides/java/com.aspose.slides/ifontdata/#getFontName--)` は `+mn-lt` などのテーマ参照を返すことがあります。`[IFontData.getFontName](https://reference.aspose.com/slides/java/com.aspose.slides/ifontdata/#getFontName-com.aspose.slides.IThemeEffectiveData-)` に適切な `[IThemeEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ithemeeffectivedata/)` を渡して参照を解決します。`+mj` と `+mn` プレフィックスはメジャー・マイナー フォントセットを選択し、`-lt`、`-ea`、`-cs` サフィックスはそれぞれラテン、東アジア、複合スクリプト フォントを選択します。

対象テキストに適用されているテーマは、`[IThemeable.createThemeEffective](https://reference.aspose.com/slides/java/com.aspose.slides/ithemeable/#createThemeEffective--)` を対象オブジェクトで呼び出すことで取得できます。スライド上の通常テキストの場合はスライド自体で呼び出すと、スライド固有の継承テーマとローカル オーバーライドが含まれます。レイアウトやマスター自体を検査する場合はそれぞれの有効テーマを使用してください。最初のマスターのテーマがすべてのスライドに適用されるとは限りません。

次の例は、マイナー ラテン フォントを明示的に参照するテキスト部分を作成し、`[IOverrideTheme.initFontSchemeFromInherited](https://reference.aspose.com/slides/java/com.aspose.slides/ioverridetheme/#initFontSchemeFromInherited--)` でスライドのフォント スキームを初期化し、メジャー・マイナー ラテン ファミリを `Arial` と `Calibri` に設定して、入力ファイルなしでも再現可能にします。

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

出力は `+mn-lt -> Calibri` に続き `Verdana -> Verdana` となります。格納された参照は変更されず、明示的なファミリ名はそのまま返されます。もし `+mj-lt` を使用していれば、このテーマでは `Arial` に解決されます。

テーマ参照の解決は、テーマが指定したフォント ファミリを特定するだけで、フォントの利用可能性や、レンダリング時のフォント置換・グリフ フォールバックは確認しません。これらの別ステップについては、[Font Selection Sequence](/slides/ja/java/font-selection-sequence/) と [Font Substitution](/slides/ja/java/font-substitution/) を参照してください。

## **テーマのコピーまたは適用**

以下のワークフローは、さまざまなテーマ関連の課題を解決します。

### **外部テーマをマスター依存スライドに適用する**

PowerPoint テーマ ファイル (`.thmx`) があり、特定のマスターに依存するすべてのスライドのスタイルを変更したい場合は、`[IMasterSlide.applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/java/com.aspose.slides/imasterslide/)` を使用します。`[Presentation.getMasters](https://reference.aspose.com/slides/java/com.aspose.slides/presentation/)` コレクションからマスターを選択し（このコレクションは `[IMasterSlideCollection](https://reference.aspose.com/slides/java/com.aspose.slides/imasterslidecollection/)` を実装）、テーマ ファイルのパスをメソッドに渡します。

メソッドは次の操作を実行します。

1. 選択したマスターを基に新しいマスター スライドを作成します。  
2. 外部テーマを新しいマスターに適用します。  
3. 以前に選択したマスターに依存していたすべてのスライドに新しいマスターを割り当てます。  
4. 新しく作成された `[IMasterSlide](https://reference.aspose.com/slides/java/com.aspose.slides/imasterslide/)` を返します。

次の例は、最初のマスターに依存するスライドに外部テーマを適用し、プレゼンテーションを保存します。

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

無効、破損、またはサポートされていないテーマは `[PptxReadException](https://reference.aspose.com/slides/java/com.aspose.slides/pptxreadexception/)` をスローする可能性があります。ユーザーが提供したパスの検証、ファイル システム アクセス失敗のハンドリング、テーマ適用が成功した後にのみプレゼンテーションを保存してください。

選択したマスターに依存していたスライドだけが再割り当てされます。他のマスターに関連付けられたスライドは既存のマスターとテーマを保持します。テーマ対応の色、フォント、塗りつぶし、線、背景、エフェクトは外部テーマに対して解決されます。直接割り当てられた色、フォント、塗りつぶし、その他の明示的書式設定は変更されないままになることがあります。レイアウト レベルおよびスライド レベルのオーバーライドは、新しいマスターから継承された値よりも優先されることがあります。

テーマは実行環境に存在しないフォントを参照することがあります。一貫したレンダリングとエクスポートのために、必要なフォントをインストールするか、[カスタム フォント ソース](/slides/ja/java/custom-font/) を介して提供するか、[フォント置換](/slides/ja/java/font-substitution/) を設定してください。

これは直接的なマスター レベルのワークフローです。メソッドは `.thmx` ファイルへのパスを受け取り、スライド レベルやレイアウト レベルのテーマ オーバーライドを手動で作成する必要はありません。

### **マルチマスター プレゼンテーションで異なる外部テーマを適用する**

対象マスターが事前に分からない場合は、`[ISlide.getLayoutSlide](https://reference.aspose.com/slides/java/com.aspose.slides/islide/)` と `[ILayoutSlide.getMasterSlide](https://reference.aspose.com/slides/java/com.aspose.slides/ilayoutslide/)` を使用して代表的なスライドから取得します。テーマを適用する前に元のマスター参照を保存してください。各呼び出しはプレゼンテーションに新しいマスターを作成します。

次の例は、2 つのセクションのスライドからそれぞれのマスターを特定し、各グループに異なる外部テーマを適用します。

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

最初の呼び出しは `firstGroupMaster` に依存するスライドだけに影響し、2 回目の呼び出しは `secondGroupMaster` に依存するスライドだけに影響します。他のマスターに属するスライドは再スタイル化されません。

### **スライドを移動するときに元のテーマを保持する**

スライドを別のプレゼンテーションに移動し、元のデザインを保持したい場合は、`[IMasterSlideCollection.addClone](https://reference.aspose.com/slides/java/com.aspose.slides/imasterslidecollection/)` でソース マスターをターゲット プレゼンテーションにクローンし、続いて `[ISlideCollection.addClone](https://reference.aspose.com/slides/java/com.aspose.slides/islidecollection/)` でスライドとクローンされたマスターをクローンします。これによりマスター、レイアウト、および関連テーマが一緒にコピーされます。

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

この方法は、ソース スライドが宛先でも同じ外観になることが必要な場合に推奨されます。無関係な宛先マスターにコンテンツだけをクローンすると、テーマ駆動の色、フォント、背景、エフェクトが変わる可能性があります。

### **既存スライドにテーマ値を適用する**

対象スライドが現在のマスターとレイアウトにとどまる必要がある場合は、ソース テーマからスライド レベルのオーバーライドを初期化します。`[OverrideTheme.initColorSchemeFrom](https://reference.aspose.com/slides/java/com.aspose.slides/overridetheme/)`、`[OverrideTheme.initFontSchemeFrom](https://reference.aspose.com/slides/java/com.aspose.slides/overridetheme/)`、`[OverrideTheme.initFormatSchemeFrom](https://reference.aspose.com/slides/java/com.aspose.slides/overridetheme/)` メソッドが 3 つの主要テーマ コンポーネントをオーバーライドにコピーします。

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

この操作により、他のスライドが継承しているテーマは変更せずに、そのスライドだけのテーマが変更されます。ローカル オーバーライドを削除して継承値に戻すには、`[OverrideTheme.clear](https://reference.aspose.com/slides/java/com.aspose.slides/overridetheme/)` を呼び出してください。

### **レイアウトにテーマ オーバーライドを適用する**

レイアウト レベルのオーバーライドは、そのレイアウトを使用するスライドすべてに適用されます（ただし、特定のスライドが独自のオーバーライドを持つ場合は除く）。同じ初期化メソッドは `[LayoutSlideThemeManager](https://reference.aspose.com/slides/java/com.aspose.slides/layoutslidethememanager/)` を通じて使用できます。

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

多くのレイアウトやスライドが同じ基本デザインを共有する必要がある場合はマスターまたはプレゼンテーション レベルのテーマを使用し、特定のレイアウト ファミリだけが異なるスタイルを必要とする場合はレイアウト オーバーライドを、例外的なケースだけはスライド オーバーライドを使用してください。過度のスライド レベル オーバーライドは、後のグローバル テーマ変更を予測しにくくします。

<!-- visual-explanation:presentation-theme:start -->
[![A master theme feeds two layouts; a layout override affects its slides except a slide with a more local override.](visual-presentation-theme-20ad12f2193b.svg)](visual-presentation-theme-20ad12f2193b.svg)

*A layout override applies to slides using that layout unless a slide supplies its own override. Theme-based values follow their resolved scheme; explicitly formatted objects can retain their local appearance. Keep overrides as narrow as the intended design exception.*
<!-- visual-explanation:presentation-theme:end -->

## **テーマの背景スタイルの更新**

テーマの背景塗りつぶしは `[IFormatScheme.getBackgroundFillStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatscheme/)` に格納されています。PowerPoint の UI では、実際にコレクションに格納されている塗りつぶし定義の数よりも多くの背景オプションが提示されることがあります。これは UI がテーマ塗りつぶしとテーマ色やその他のスタイル参照を組み合わせて表示できるためです。

![PowerPoint background style gallery for a presentation theme](presentation-design_8.png)

背景スタイルを使用する前に、格納されたコレクションと現在の `[Background.getStyleIndex](https://reference.aspose.com/slides/java/com.aspose.slides/background/)` を検査してください。インデックス `0` はテーマ塗りつぶしがないことを意味し、正の値はテーマ背景スタイル参照です。これは Java コレクションのインデックスとは異なり、`get_Item(0)` が最初の格納項目を指します。すべてのプレゼンテーションが同じ数の背景塗りつぶしスタイルを持つとは限らないことに注意してください。

次の例は利用可能な背景塗りつぶし数を報告し、最初のマスターにテーマ背景参照を割り当て、プレゼンテーションを保存します。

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

可視結果は、マスターが参照するテーマエントリと、レイアウトまたはスライド レベルの背景オーバーライドの有無に依存します。スライドが独自の背景を使用している場合、マスター背景だけを変更してもそのスライドは変わらない可能性があります。継承後の最終背景が必要なときは `[Background.getEffective](https://reference.aspose.com/slides/java/com.aspose.slides/background/)` を使用してください。

{{% alert color="warning" title="Warning" %}}
インデックスはゼロベースのコレクション インデックスとは異なります。また、あるファイルで使用したスタイル番号を別のファイルでハードコードして同じ外観になると期待しないでください。テーマ スタイル定義はプレゼンテーション固有です。
{{% /alert %}}

{{% alert color="info" title="Tip" %}}
直接的な背景書式設定と背景継承については、[Presentation Background](/slides/ja/java/presentation-background/) を参照してください。
{{% /alert %}}

## **テーマ エフェクトの更新**

テーマ フォーマット スキームには、塗りつぶし、線、エフェクト スタイルの個別コレクションがあり、`[IFormatScheme.getFillStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatscheme/)`、`[IFormatScheme.getLineStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatscheme/)`、`[IFormatScheme.getEffectStyles](https://reference.aspose.com/slides/java/com.aspose.slides/iformatscheme/)` で公開されています。一般的な Office テーマは、微妙、標準、強調の 3 つの主要スタイル エントリを視覚的に提供しますが、コード側では固定数を仮定せずに各コレクションを検査すべきです。

![Subtle, moderate, and intense theme effects applied to the same shape](presentation-design_10.png)

Java でこれらのコレクションにアクセスする場合、コレクション インデックスはゼロベースです。`get_Item(0)` が最初の格納スタイル、`get_Item(2)` が 3 番目です。シェイプのスタイル参照インデックスは別概念で、`[IShapeStyle](https://reference.aspose.com/slides/java/com.aspose.slides/ishapestyle/)` が公開します。テーマ スタイルを変更すると、そのテーマ スタイルを参照しているシェイプに影響しますが、直接書式設定されたシェイプは変わらないことがあります。

次の例は、必要なスタイル エントリが存在するかチェックし、最初の線スタイル、3 番目の塗りつぶしスタイル、3 番目のエフェクト スタイルに外側のシャドウ（距離 10 ポイント）を有効にして結果を保存します。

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

このスロットを参照しているシェイプでは、最初のテーマ線スタイルが赤に、3 番目のテーマ塗りつぶしスタイルが実線のフォレスト グリーンに、3 番目のエフェクト スタイルに外側シャドウが追加されます。最終的な見た目は、各シェイプが参照するスタイル スロットと、直接書式設定がテーマを上書きしているかどうかに依存します。

![Theme effect styles after changing line, fill, and shadow settings](presentation-design_11.png)

## **シェイプ用テーマ 塗りつぶし と 線 スタイルの選択**

シェイプは `[IShapeStyle.setFillStyleIndex](https://reference.aspose.com/slides/java/com.aspose.slides/ishapestyle/#setFillStyleIndex-short-)` と `[IShapeStyle.setLineStyleIndex](https://reference.aspose.com/slides/java/com.aspose.slides/ishapestyle/#setLineStyleIndex-int-)` を使って、塗りつぶしとアウトラインを独立して選択できます。どちらのメソッドでも、インデックス `1` が対応コレクションの最初のエントリ（`get_Item(0)`）を、インデックス `2` が 2 番目（`get_Item(1)`）を選択します。

次の例は、新しいプレゼンテーションのデフォルト テーマで、2 つの塗りつぶしスタイル（金色と空色）と 2 つの線スタイル（6 pt の濃い青、12 pt の濃い赤）を設定し、3 段階でスライドを保存して PowerPoint で結果を比較できるようにします。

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

| 初期スタイル | 右側のアウトラインを変更 | 最初のテーマ塗りつぶしを編集 |
|:---:|:---:|:---:|
| ![Gold and sky-blue rectangles with matching thin dark blue outlines](theme-style-initial.png) | ![The sky-blue rectangle now has a thick dark red outline](theme-style-line-changed.png) | ![The left rectangle is now green and both outlines are unchanged](theme-style-fill-changed.png) |

別の線スタイルを選択すると右側の長方形のアウトラインだけが変わります。最初のテーマ塗りつぶしを編集すると、それを使用しているすべてのシェイプが更新され、左側の長方形が緑に変わります。

既存シェイプでは、ローカルの塗りつぶし色、線色、線幅がテーマ スタイルのその部分を上書きすることがあります。スタイルインデックスを変更しても見た目に変化がない場合は、シェイプの[直接書式設定](/slides/ja/java/shape-formatting/) を確認してください。

## **有効な実線塗りつぶしがテーマ色かどうかの判定**

塗りつぶしはオブジェクトに直接格納されるか、段落、レイアウト、マスター、テーマ スタイル、または別の書式レベルから継承されることがあります。`[IFillFormat.getEffective](https://reference.aspose.com/slides/java/com.aspose.slides/ifillformat/)` を呼び出して階層を解決し、イミュータブルな `[IFillFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ifillformateffectivedata/)` を取得します。まず `[IFillFormatEffectiveData.getFillType](https://reference.aspose.com/slides/java/com.aspose.slides/ifillformateffectivedata/)` を確認し、`FillType.Solid` の場合だけ実線塗りつぶしプロパティを読み取ります。

実線塗りつぶしの場合、`[IFillFormatEffectiveData.getSolidFillColor](https://reference.aspose.com/slides/java/com.aspose.slides/ifillformateffectivedata/)` は継承、テーマ参照、カラー変換が適用された最終的な RGB 値を返します。`[IFillFormatEffectiveData.getSolidFillSchemeColor](https://reference.aspose.com/slides/java/com.aspose.slides/ifillformateffectivedata/)` は対応する論理 `[SchemeColor](https://reference.aspose.com/slides/java/com.aspose.slides/schemecolor/)` スロット（例: `Text1`、`Accent6`）を返します。`SchemeColor.NotDefined` は有効な実線塗りつぶしがスキームカラーに基づいていないことを意味します。テーマ色または直接 RGB 色のいずれかだけを使用するワークフローでは、この値が直接 RGB 塗りつぶしを識別します。

ローカルの `[IColorFormat.getSchemeColor](https://reference.aspose.com/slides/java/com.aspose.slides/icolorformat/)` のみを使用して塗りつぶしを分類しないでください。たとえば、テキスト部分にローカルで定義されたスキームカラーがなくても、効果的な塗りつぶしがテーマ色を継承して `Text1` や `Accent6` に解決されることがあります。逆に、`getSolidFillSchemeColor` はどの論理テーマ スロットが最終色を生成したかを示しますが、そのスロットがオブジェクト、段落、レイアウト、マスター、または別レベルから来たかは教えてくれません。

次の例はプレゼンテーションを読み込み、シェイプ塗りつぶしとテキスト部分塗りつぶしの両方を監査し、最終的な RGB 値と関連スキームカラーを出力し、テーマカラー変更に追従しない実線塗りつぶしをフラグします。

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

`NotDefined` ブランチは、テーマ カラー スロットの変更に応答しない実線塗りつぶしの監査リストを提供します。ブランド パレットの新規適用が必要な場合にこれらのオブジェクトを確認してください。報告された RGB 値は現在の外観を示し、スキーム値はその外観がテーマに接続されているかどうかを説明します。

有効フォーマット オブジェクトはスナップショットです。プレゼンテーション テーマ、テーマ オーバーライド、または継承書式を変更した後は、再度 `getEffective` を呼び出して新しい `IFillFormatEffectiveData` を取得し、色を比較または報告してください。

## **有効なテーマ 値の取得**

生のテーマ オブジェクトは特定レベルで定義されている内容を示します。有効値は、継承とローカル オーバーライドが解決された後、スライドやシェイプが実際に使用しているものを示します。スライドの場合は `[BaseOverrideThemeManager.createThemeEffective](https://reference.aspose.com/slides/java/com.aspose.slides/baseoverridethememanager/)` を呼び出します。背景の場合は `[Background.getEffective](https://reference.aspose.com/slides/java/com.aspose.slides/background/)`、塗りつぶしの場合は `[FillFormat.getEffective](https://reference.aspose.com/slides/java/com.aspose.slides/fillformat/)` を使用します。

次の例はスライドから有効テーマ、背景、最初のシェイプ塗りつぶしを読み取ります。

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

有効データはレンダリング診断、検証、比較に使用してください。`[Presentation.getMasterTheme](https://reference.aspose.com/slides/java/com.aspose.slides/presentation/)` のみを検査すると、マスター、レイアウト、スライド、シェイプのオーバーライドで最終外観が変わることを見落とす可能性があります。

## **FAQ**

**外部テーマを適用するとプレゼンテーション内のすべてのスライドに影響しますか？**

いいえ。`[IMasterSlide.applyExternalThemeToDependingSlides](https://reference.aspose.com/slides/java/com.aspose.slides/imasterslide/)` は選択したマスターに依存するスライドだけを再割り当てします。他のマスターを使用しているスライドは既存のテーマを保持します。

**マスターを変更せずに単一のスライドにテーマを適用できますか？**

はい。スライドの `[SlideThemeManager](https://reference.aspose.com/slides/java/com.aspose.slides/slidethememanager/)` を使用し、オーバーライド テーマを初期化します。この変更はそのスライドにローカルに残り、他のスライドは既存のテーマを継承し続けます。

**あるプレゼンテーションから別のプレゼンテーションへテーマを安全に持ち運ぶ方法は？**

スライドを移動し元の外観を保持する場合は、`[IMasterSlideCollection.addClone](https://reference.aspose.com/slides/java/com.aspose.slides/imasterslidecollection/)` と `[ISlideCollection.addClone](https://reference.aspose.com/slides/java/com.aspose.slides/islidecollection/)` を使ってソース マスターを宛先にクローンし、そのマスターでスライドをクローンします。これによりマスター、レイアウト、テーマが一緒に保持されます。

**継承とオーバーライドの後の有効値はどうやって確認できますか？**

スライドまたはレイアウトのテーマには `[BaseOverrideThemeManager.createThemeEffective](https://reference.aspose.com/slides/java/com.aspose.slides/baseoverridethememanager/)` を使用し、`[Background.getEffective](https://reference.aspose.com/slides/java/com.aspose.slides/background/)` や `[FillFormat.getEffective](https://reference.aspose.com/slides/java/com.aspose.slides/fillformat/)` などの対応する有効データ メソッドを呼び出してください。これらの API は継承とオーバーライドが適用された後の解決済み値を返します。