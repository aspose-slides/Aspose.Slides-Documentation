---
title: .NET でプレゼンテーションのスライド遷移を管理
linktitle: スライド遷移
type: docs
weight: 90
url: /ja/net/slide-transition/
keywords:
- スライド遷移
- スライド遷移の追加
- スライド遷移の適用
- 高度なスライド遷移
- Morph 遷移
- 遷移タイプ
- 遷移効果
- PowerPoint
- OpenDocument
- プレゼンテーション
- .NET
- C#
- Aspose.Slides
description: "Aspose.Slides for .NET を使用してスライド遷移を適用し、自動スライド進行を設定し、Morph やその他の遷移効果をカスタマイズします。"
---
## **概要**

スライド遷移はスライドショー中のスライドの表示方法を制御します。Aspose.Slides for .NET を使用すると、各スライドに遷移効果を選択し、マウスクリックまたはタイマーによる進行を設定し、効果固有のオプションを調整できます。この記事では C# のサンプルを使って遷移を適用し、正確な遷移時間を設定し、スライドのタイミングを管理し、2 つのスライド間に Morph 遷移を作成する方法を示します。また、設定を PPTX ファイルに保存する方法も示します。

## **スライド遷移の追加**

遷移を適用するには、[Presentation](https://reference.aspose.com/slides/net/aspose.slides/presentation/) クラスでプレゼンテーションを読み込み、スライドの [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/) プロパティにアクセスします。その [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) を [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) 列挙体の値に設定し、プレゼンテーションを保存します。

次の例は、最初のスライドに Circle 遷移を、2 番目のスライドに Comb 遷移を適用します。最低でも 2 枚のスライドがある `input.pptx` ファイルを使用してください。

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");

if (presentation.Slides.Count >= 2)
{
    presentation.Slides[0].SlideShowTransition.Type = TransitionType.Circle;
    presentation.Slides[1].SlideShowTransition.Type = TransitionType.Comb;

    presentation.Save("slide-transitions.pptx", SaveFormat.Pptx);
}
else
{
    Console.WriteLine("The input presentation must contain at least two slides.");
}
```

## **Wheel 遷移**

[IWheelTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/) の [Spokes](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/spokes/) プロパティは、目的スライドを表示する放射状セクタの数を制御します。まずスライドの遷移 [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) を [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) の Wheel に設定し、次に [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/) を [IWheelTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/) として取得します。

この例は、黒いスライドと金色の矩形スライドのペアを 2 つ作成します。目的スライドはそれぞれ 1 と 8 のスポーク数を使用し、同じ [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) と明示的な [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) 8,000 ミリ秒を設定して違いが見やすくしています。

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation();
var slideWidth = presentation.SlideSize.Size.Width;
var slideHeight = presentation.SlideSize.Size.Height;

var blackSlide = presentation.Slides[0];
blackSlide.Shapes.Clear();
blackSlide.Background.Type = BackgroundType.OwnBackground;
blackSlide.Background.FillFormat.FillType = FillType.Solid;
blackSlide.Background.FillFormat.SolidFillColor.Color = Color.Black;

var destinationSlide = presentation.Slides.AddClone(blackSlide);
var rectangle = destinationSlide.Shapes.AddAutoShape(ShapeType.Rectangle, 0, 0, slideWidth, slideHeight);
rectangle.FillFormat.FillType = FillType.Solid;
rectangle.FillFormat.SolidFillColor.Color = Color.Gold;
rectangle.TextFrame.Text = "Wheel transition";

presentation.Slides.AddClone(blackSlide);
presentation.Slides.AddClone(destinationSlide);

var spokeCounts = new uint[] { 1, 8 };
for (var i = 0; i < spokeCounts.Length; i++)
{
    var transition = presentation.Slides[i * 2 + 1].SlideShowTransition;
    transition.Type = TransitionType.Wheel;
    var wheelTransition = (IWheelTransition)transition.Value;
    wheelTransition.Spokes = spokeCounts[i];
    transition.Speed = TransitionSpeed.Slow;
    transition.Duration = 8000;
}

presentation.Save("wheel-transitions.pptx", SaveFormat.Pptx);
```

PowerPoint で出力プレゼンテーションを開き、スライドショーを実行します。スライド 1 から 2、続いてスライド 3 から 4 に進めます。PowerPoint の再生では、スポーク数 1 の場合は時計回りに 1 回の掃き出しでスライドが表示され、スポーク数 8 の場合は 8 本の放射状セクタが同時に表示されます。目的コンテンツと遷移タイミングは同一なので、違いは表示セクタの数だけです。

## **Flythrough の方向とバウンドの設定**

目的スライドで遷移 [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) を `TransitionType.Flythrough` に設定し、[Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/) を [IFlyThroughTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/) として取得します。選択したタイプに応じて利用可能な設定が決まります。[Direction](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/direction/) を `In` または `Out` （[TransitionInOutDirectionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitioninoutdirectiontype/)）で移動方向を選択し、[HasBounce](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/hasbounce/) を有効にするとバウンドが追加されます。

例では矩形スライドと円スライドを作成し、ペアを複製します。両方の遷移は内部方向で、継続時間は 2 秒です。2 番目のペアだけバウンドがあります。

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation();

var source = presentation.Slides[0];
var destination = presentation.Slides.AddEmptySlide(source.LayoutSlide);
source.Shapes.AddAutoShape(ShapeType.Rectangle, 50, 100, 240, 150);
destination.Shapes.AddAutoShape(ShapeType.Ellipse, 380, 200, 200, 200);

presentation.Slides.AddClone(source);
var destinationWithBounce = presentation.Slides.AddClone(destination);

foreach (var slide in new[] { destination, destinationWithBounce })
{
    var transition = slide.SlideShowTransition;
    transition.Type = TransitionType.Flythrough;
    transition.Duration = 2000;
    
    var flythrough = (IFlyThroughTransition)transition.Value;
    flythrough.Direction = TransitionInOutDirectionType.In;
    flythrough.HasBounce = slide == destinationWithBounce;
}

presentation.Save("flythrough.pptx", SaveFormat.Pptx);
```

PowerPoint で `flythrough.pptx` を開き **F5** キーでスライドショーを開始します。スライド 1 から 2 に進めるとバウンドなしの動きを、スライド 3 から 4 に進めるとバウンドありの動きを確認できます。静止画像は形状が静止した状態だけを示しています。

![左側がバウンドなし、右側がバウンドありの内部 Flythrough 遷移の PowerPoint 再生を並べて表示したもの。](flythrough-bounce.gif)

## **Reveal 遷移での黒フェードスルー**

目的スライドの遷移タイプを Reveal に設定し、[IRevealTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/irevealtransition/) を使用して [ThroughBlack](https://reference.aspose.com/slides/net/aspose.slides.slideshow/irevealtransition/throughblack/) を設定します。例ではティールの元スライドとコーラルの目的スライドを作成し、両方を複製してフェード無効と有効の 2 秒遷移を比較できるようにしています。

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation();

var source = presentation.Slides[0];
var destination = presentation.Slides.AddClone(source);
StyleSlide(source, Color.Teal, "Source");
StyleSlide(destination, Color.Coral, "Destination");
presentation.Slides.AddClone(source);
presentation.Slides.AddClone(destination);

foreach (var index in new[] { 1, 3 })
{
    var transition = presentation.Slides[index].SlideShowTransition;
    transition.Type = TransitionType.Reveal;
    transition.Speed = TransitionSpeed.Slow;
    transition.Duration = 2000;

    var reveal = (IRevealTransition)transition.Value;
    reveal.Direction = TransitionLeftRightDirectionType.Left;
    reveal.ThroughBlack = index == 3;
}

presentation.Save("reveal-transitions.pptx", SaveFormat.Pptx);

void StyleSlide(ISlide slide, Color background, string label)
{
    slide.Background.Type = BackgroundType.OwnBackground;
    slide.Background.FillFormat.FillType = FillType.Solid;
    slide.Background.FillFormat.SolidFillColor.Color = background;

    var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 160, 180, 400, 130);
    shape.TextFrame.Text = label;
    shape.TextFrame.Paragraphs[0].Portions[0].PortionFormat.FontHeight = 44;
}
```

PowerPoint のスライドショーで、スライド 1 から 2 に進めるとティールが直接コーラルにフェードします。続いてスライド 3 から 4 に進めると画面が一瞬ほぼ黒に暗くなってからコーラルスライドが表示されます。両スライドとも元の背景色は保持されます。

以下の行は 0.5 秒間隔のフレームを示しています。各行の中央フレームで設定の効果を比較してください。

![上段が ThroughBlack 無効、下段が有効の PowerPoint 再生。下段だけがほぼ黒を通過します。](reveal-through-black.png)

## **高度なスライド遷移の追加**

スライドの表示時間やマウスクリックでの進行の有無を設定できます。次のプロパティがこの動作を制御します。

- [AdvanceOnClick](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceonclick/) はマウスクリックで進めるかどうかを決定します。
- [AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/) は自動進行を有効にします。
- [AdvanceAfterTime](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceaftertime/) は自動進行までの遅延時間（ミリ秒）を指定します。

クリックとタイマーの両方を有効にすると、クリックでもタイマーでもスライドを進められます。タイマーだけを使用したい場合は [AdvanceOnClick](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceonclick/) を `false` に設定します。遅延はスライドショーの進行時期を決めるもので、ビジュアル遷移効果の長さを設定するものではありません。

この例では最初の 3 枚のスライドに異なる効果を割り当て、3、5、7 秒後に自動進行を有効にします。マウスクリックでも進められます。最低でも 3 枚のスライドがある `input.pptx` を使用してください。

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");

if (presentation.Slides.Count >= 3)
{
    var firstTransition = presentation.Slides[0].SlideShowTransition;
    firstTransition.Type = TransitionType.Circle;
    firstTransition.AdvanceOnClick = true;
    firstTransition.AdvanceAfter = true;
    firstTransition.AdvanceAfterTime = 3000;

    var secondTransition = presentation.Slides[1].SlideShowTransition;
    secondTransition.Type = TransitionType.Comb;
    secondTransition.AdvanceOnClick = true;
    secondTransition.AdvanceAfter = true;
    secondTransition.AdvanceAfterTime = 5000;

    var thirdTransition = presentation.Slides[2].SlideShowTransition;
    thirdTransition.Type = TransitionType.Zoom;
    thirdTransition.AdvanceOnClick = true;
    thirdTransition.AdvanceAfter = true;
    thirdTransition.AdvanceAfterTime = 7000;

    presentation.Save("advanced-transitions.pptx", SaveFormat.Pptx);
}
else
{
    Console.WriteLine("The input presentation must contain at least three slides.");
}
```

タイマー進行が有効かどうかを確認するには、[AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/) を読み取ります。遅延だけが保存されていても、タイマーが実際にアクティブかどうかは別です。

次の例は、上記で保存したファイルを開き、各スライドのタイマーが有効か報告し、遅延が 2 秒を超えるスライドの自動進行を無効にし、代わりにマウスクリックを有効にして設定を保存します。

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("advanced-transitions.pptx");

foreach (var slide in presentation.Slides)
{
    var transition = slide.SlideShowTransition;

    if (transition.AdvanceAfter)
    {
        Console.WriteLine($"Slide {slide.SlideNumber}: advance after {transition.AdvanceAfterTime} ms.");

        if (transition.AdvanceAfterTime > 2000)
        {
            transition.AdvanceAfter = false;
            transition.AdvanceOnClick = true;
        }
    }
}

presentation.Save("adjusted-transitions.pptx", SaveFormat.Pptx);
```

## **遷移タイミングを正確に制御する**

[Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) を使用して、遷移効果そのものの長さをミリ秒単位で正確に指定します。スライドの [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/) プロパティは [ISlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/) を通じてこれらの設定にアクセスできます。

| プロパティ | 目的 |
| --- | --- |
| [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) | 遷移効果自体の長さ（ミリ秒）を設定します。 |
| [AdvanceAfterTime](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/advanceaftertime/) | スライドが自動的に進むまでの遅延時間（ミリ秒）を設定します。自動タイマーを有効にするには [AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/) を設定してください。 |
| [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) | [TransitionSpeed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionspeed/) 列挙体の Slow、Medium、Fast のいずれかの事前定義速度カテゴリを選択します。正確な Duration が指定されていない場合に使用されます。 |

[Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) は遷移効果のみを制御し、スライドの表示時間を決定しません。自動進行の遅延は別途設定します。明示的な Duration が設定されていない場合、Aspose.Slides は遷移タイプと [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) の値から効果時間を算出します。

### **すべてのスライドに同じ Duration を適用する**

一定のペースを保つために、すべてのスライドに同じ効果と正確な Duration を適用します。この例は `input.pptx` を読み込み、[TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) の Fade を選択し、各遷移に 750 ミリ秒の Duration を付与します。さらに自動進行を 5,000 ミリ秒に設定し、マウスクリックによる進行を無効にして PPTX として保存します。

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");

foreach (var slide in presentation.Slides)
{
    var transition = slide.SlideShowTransition;
    transition.Type = TransitionType.Fade;
    transition.Duration = 750;

    // 効果の期間とは独立して自動進行を設定します。
    transition.AdvanceAfter = true;
    transition.AdvanceAfterTime = 5000;
    transition.AdvanceOnClick = false;
}

presentation.Save("precise-transitions.pptx", SaveFormat.Pptx);
```

### **スライドごとに異なる Duration を設定する**

スライドごとに異なる効果時間を設定できます。たとえばタイトルスライドは短い遷移、セクション導入スライドは長めの遷移とします。この例は最初のスライドに 500 ミリ秒、2 番目のスライドに 1,200 ミリ秒の Duration を設定します。最低でも 2 枚のスライドがある `input.pptx` を使用してください。

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");

if (presentation.Slides.Count >= 2)
{
    var firstTransition = presentation.Slides[0].SlideShowTransition;
    firstTransition.Type = TransitionType.Fade;
    firstTransition.Duration = 500;

    var secondTransition = presentation.Slides[1].SlideShowTransition;
    secondTransition.Type = TransitionType.Push;
    secondTransition.Duration = 1200;

    presentation.Save("individual-transition-durations.pptx", SaveFormat.Pptx);
}
else
{
    Console.WriteLine("The input presentation must contain at least two slides.");
}
```

### **アニメーション出力と遷移を調整する**

[animated GIF](/slides/ja/net/convert-powerpoint-to-animated-gif/)、[HTML5 プレゼンテーション](/slides/ja/net/export-to-html5/)、または [動画](/slides/ja/net/convert-powerpoint-to-video/) を作成する際は、エクスポート前に正確な遷移 Duration を設定して意図したペースに合わせます。たとえばシーン間に 600 ミリ秒のフェードを使用し、各スライドの進行遅延も別々に設定してナレーションやコンテンツの時間を確保します。

GIF と動画の場合は、効果時間に合わせてフレームレートを調整します。600 ミリ秒は 30 fps で 18 フレームに相当します。HTML5 ではエクスポート設定でアニメーション遷移を有効にします。選択したエクスポート形式がサポートする効果とタイミングオプションを確認し、出力をプレビューして同期を確認してください。

### **既存の遷移 Duration を読む**

遷移を変更する前に [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) を読み取り、明示的な値が保存されているか確認します。`-1` は明示的な Duration が設定されていないことを示し、0 以上の値はミリ秒単位の保存された Duration を示します。未設定の値は再生時間の計算結果ではありません。Aspose.Slides は遷移タイプと [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) から再生時間を算出します。遷移タイプを設定すると Duration が初期化されることがあるため、最初に元の設定を確認してください。

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("input.pptx");

foreach (var slide in presentation.Slides)
{
    var transition = slide.SlideShowTransition;
    var duration = transition.Duration;

    if (duration >= 0)
    {
        Console.WriteLine($"Slide {slide.SlideNumber}: stored transition duration is {duration} ms.");
    }
    else
    {
        Console.WriteLine($"Slide {slide.SlideNumber}: no explicit duration; timing depends on {transition.Type} and {transition.Speed}.");
    }
}
```

## **Morph 遷移**

Morph 遷移は連続するスライド間のオブジェクトの変更をアニメーション化します。シンプルな Morph 効果を作成するには、スライドを複製し、コピー上でオブジェクトを移動またはサイズ変更し、2 枚目のスライドに Morph 遷移を適用します。これにより、元の状態と変更後の状態の間で対応するオブジェクトがアニメーションします。

以下の例はテキスト入り矩形スライドを作成し、スライドを複製してコピー上で矩形の位置とサイズを変更します。その後、2 枚目のスライドの [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) 列挙体で Morph を選択します。Morph をサポートするビューアで保存ファイルを開くとスライドショー中に効果が確認できます。

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation();

var firstSlide = presentation.Slides[0];
var rectangle = firstSlide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 400, 100);
rectangle.TextFrame.Text = "Morph transition";

var secondSlide = presentation.Slides.AddClone(firstSlide);
var movedRectangle = secondSlide.Shapes[0];
movedRectangle.X += 100;
movedRectangle.Y += 50;
movedRectangle.Width -= 200;
movedRectangle.Height -= 10;

secondSlide.SlideShowTransition.Type = TransitionType.Morph;

presentation.Save("morph-transition.pptx", SaveFormat.Pptx);
```

## **Morph 遷移タイプ**

[TransitionMorphType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) 列挙体は Morph がコンテンツをマッチさせてアニメーションする方法を制御します。

- [ByObject](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) は各シェイプ全体をオブジェクトとして扱います。
- [ByWord](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) は可能な場合に単語単位でテキストをアニメーションします。
- [ByChar](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) は可能な場合に文字単位でテキストをアニメーションします。

遷移の [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) を Morph に設定し、[Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/) を取得して [IMorphTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/imorphtransition/) インターフェイスを得ます。その [MorphType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/imorphtransition/morphtype/) プロパティでマッチングモードを選択します。

この例は前節で作成したプレゼンテーションを開き、2 枚目のスライドで単語ベースの Morph アニメーションを設定します。

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("morph-transition.pptx");

if (presentation.Slides.Count >= 2)
{
    var transition = presentation.Slides[1].SlideShowTransition;
    transition.Type = TransitionType.Morph;

    if (transition.Value is IMorphTransition morphTransition)
    {
        morphTransition.MorphType = TransitionMorphType.ByWord;
        presentation.Save("morph-by-word.pptx", SaveFormat.Pptx);
    }
    else
    {
        Console.WriteLine("Morph transition options are unavailable.");
    }
}
else
{
    Console.WriteLine("The input presentation must contain at least two slides.");
}
```

<!-- visual-explanation:slide-transition:start -->
[![Morph のマッチング単位が全体シェイプ、個別単語、個別文字として示されています。](visual-slide-transition-76bdbee41cb7.svg)](visual-slide-transition-76bdbee41cb7.svg)

*Morph は可能な場合に全体シェイプ、単語、または文字単位でマッチさせます。これらのボックスは観測された動きではなくマッチング単位を示しています。例では 2 枚目のスライドで ByWord を選択しています。*
<!-- visual-explanation:slide-transition:end -->

## **遷移効果の設定**

一部の遷移は方向や黒画面から開始するかどうかなどの追加オプションを提供します。利用できるオプションは選択した遷移 [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) に依存します。まずタイプを設定し、次にその [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/) から適切なインターフェイスを使用します。

以下の例は `input.pptx` の最初のスライドに Cut 遷移を適用し、[IOptionalBlackTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/ioptionalblacktransition/) を介して [FromBlack](https://reference.aspose.com/slides/net/aspose.slides.slideshow/ioptionalblacktransition/fromblack/) を設定し、遷移を黒画面から開始させます。

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");
var transition = presentation.Slides[0].SlideShowTransition;
transition.Type = TransitionType.Cut;

if (transition.Value is IOptionalBlackTransition cutTransition)
{
    cutTransition.FromBlack = true;
    presentation.Save("cut-from-black.pptx", SaveFormat.Pptx);
}
else
{
    Console.WriteLine("Cut transition options are unavailable.");
}
```

## **FAQ**

**スライド遷移の再生速度を制御できますか？**

はい。ミリ秒単位で正確な効果時間が必要な場合は [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) を使用してください。事前定義された速度カテゴリ（[TransitionSpeed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionspeed/) の Slow、Medium、Fast）で十分で明示的な Duration を設定しない場合は [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) を使用します。これらの設定は自動進行遅延とは独立して遷移効果を制御します。

**遷移にオーディオを添付してループさせることは可能ですか？**

はい。[Sound](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/sound/) に埋め込みオーディオを割り当て、[SoundMode](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/soundmode/) を [TransitionSoundMode](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionsoundmode/) の StartSound に設定し、[SoundLoop](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/soundloop/) を有効にします。オーディオは次のサウンドイベントが発生するまでループ再生されます。

**すべてのスライドに同じ遷移を適用する最速の方法は？**

プレゼンテーションの [Slides](https://reference.aspose.com/slides/net/aspose.slides/presentation/slides/) コレクションをループし、各スライドの遷移 [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) を同じ値に設定します。同じループ内でタイミングや効果オプションも設定すれば、スライド全体で一貫した動作が得られます。

**スライドに現在設定されている遷移を確認する方法は？**

スライドの [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/) から [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) プロパティを読み取ります。返される値は [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) 列挙体のいずれかで、None は遷移効果が設定されていないことを示します。