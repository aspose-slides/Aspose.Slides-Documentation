---
title: .NET でカスタム アニメーション ビヘイビアを作成および変更
linktitle: カスタム アニメーション
type: docs
weight: 151
url: /ja/net/custom-animation/
keywords:
- カスタム アニメーション
- アニメーション ビヘイビア
- モーション パス
- PowerPoint
- プレゼンテーション
- .NET
- C#
- Aspose.Slides
description: "Aspose.Slides for .NET を使用して、PowerPoint プレゼンテーションでカスタム アニメーション ビヘイビアと編集可能なモーション パスを作成、検査、変更します。"
---
## **概要**

カスタム アニメーション ビヘイビアを使用すると、色の変更、シェイプの回転、編集可能なモーション パスの追従など、アニメーション効果内の個々の操作を制御できます。このガイドでは、ビヘイビアの作成と組み合わせ、タイミングの構成、既存アニメーションの検査と変更、そしてプロパティがプレゼンテーションの保存と再オープンを経ても保持されることを確認する方法を示します。

事前定義済みの効果やクリック トリガーについては、[シェイプアニメーション](/slides/ja/net/shape-animation/)をご参照ください。

## **アニメーション モデルの理解**

- スライドの[Timeline](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/timeline/)は、メインシーケンスとインタラクティブ シーケンスを保持します。  
- [ISequence](https://reference.aspose.com/slides/net/aspose.slides.animation/isequence/)は、複数のシェイプを対象にした効果を保持します。  
- [IEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/)は、対象シェイプ、プリセット、サブタイプ、効果のタイミングを識別します。  
- [IEffect.Behaviors](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/behaviors/)は、色変更、移動、回転、プロパティ設定など、効果を実装する操作を保持します。

## **個別のビヘイビアを作成する**

[ISequence.AddEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/isequence/addeffect/) を呼び出して効果を作成し、その[Behaviors](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/behaviors/)コレクションにアクセスします。プリセットはこのコレクションを自動的に埋めることができます。プリセットを拡張する場合は既存の操作を保持し、意図的に置き換える場合は[Clear](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/clear/) を使用します。

[IBehaviorFactory](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/) は下記に示す 8 種類のビヘイビアを生成します。モーションに関しては[Build a Motion Path](#build-a-motion-path)をご覧ください。各作成例は完結したプログラムです。後述の編集例では使用する出力ファイルを明記します。

### **回転**

[CreateRotationEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createrotationeffect/) を使用して回転ビヘイビアを作成します。[By](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/by/) は度数で相対角度を指定し、[From](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/from/) と [To](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/to/) は端点を指定します。

この例は Spin 効果で開始し、プリセットの操作を 1 つの回転ビヘイビアに置き換え、2 秒間の継続時間を設定します。90 度の相対角度はシェイプの開始向きから 1/4 回転を表すため、開始角度を明示的に指定する必要はありません。

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Spin, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var rotation = factory.CreateRotationEffect();
rotation.By = 90f;
rotation.Timing.Duration = 2f;

effect.Behaviors.Add(rotation);

presentation.Save("rotation.pptx", SaveFormat.Pptx);
```

`rotation.pptx` には 1 つのシェイプと 1 つの回転ビヘイビアが含まれます。以下のコレクション、タイミング、回転編集例はこのファイルを使用します。

### **スケール**

[CreateScaleEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createscaleeffect/) を X/Y パーセンテージで使用します。[From](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/from/) と [To](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/to/) は開始サイズと終了サイズを表し、[By](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/by/) は相対的な変化を表します。ここで 100 は元のサイズを意味します。

この例では、2 秒間で両次元を 100% から 125% に拡大します。水平と垂直のパーセンテージを同じにするとシェイプの比例が保たれ、異なるパーセンテージにすると一方の次元がより伸びます。

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.GrowShrink, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var scale = factory.CreateScaleEffect();
scale.From = new PointF(100, 100);
scale.To = new PointF(125, 125);
scale.Timing.Duration = 2f;

effect.Behaviors.Add(scale);

presentation.Save("scale.pptx", SaveFormat.Pptx);
```

### **色**

[From](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/from/) と [To](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/to/) の塗りつぶし色の補間方法を [IColorEffect.ColorSpace](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/colorspace/) で選択します。[ColorSpace.RGB](https://reference.aspose.com/slides/net/aspose.slides.animation/colorspace/) は赤・緑・青チャネルを補間し、HSL は色相・彩度・明度で補間します。HSL の場合、[IColorEffect.Direction](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/direction/) が色相環上の[時計回りまたは反時計回り](https://reference.aspose.com/slides/net/aspose.slides.animation/colordirection/) の経路を選択します。どちらの方向もシェイプは位置を変えずに開始色から終了色へ遷移します。

この例では [CreateColorEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createcoloreffect/) を使用し、3 つの長方形の塗りを赤から青へアニメーションさせます。すべてが同時に開始し、6 秒間実行されます。

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

IBehaviorFactory factory = new BehaviorFactory();

var settings = new[]
{
    ("RGB", ColorSpace.RGB, ColorDirection.Clockwise),
    ("HSL clockwise", ColorSpace.HSL, ColorDirection.Clockwise),
    ("HSL counterclockwise", ColorSpace.HSL, ColorDirection.CounterClockwise)
};

int x = 30;
foreach (var (label, space, direction) in settings)
{
    var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, x, 190, 210, 120);
    shape.AddTextFrame(label);
    shape.FillFormat.FillType = FillType.Solid;
    shape.FillFormat.SolidFillColor.Color = Color.Red;

    var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.ChangeFillColor, EffectSubtype.None, EffectTriggerType.WithPrevious);
    effect.Behaviors.Clear();

    var color = factory.CreateColorEffect();
    color.Properties.Add(BehaviorProperty.FillColor);
    color.From.Color = Color.Red;
    color.To.Color = Color.Blue;
    color.ColorSpace = space;
    color.Direction = direction;
    color.Timing.Duration = 6f;
    effect.Behaviors.Add(color);
    
    x += 225;
}

presentation.Save("color-spaces.pptx", SaveFormat.Pptx);
```

PowerPoint で `color-spaces.pptx` を開き **F5** キーでスライドショーを開始します。遷移の途中で塗りの変化を確認してください。RGB の四角形は濃い紫を通り、時計回り HSL の四角形は緑を通り、反時計回り HSL の四角形は明るいマゼンタを通ります。

![赤から青への変化を示す3つの長方形（それぞれ暗い紫、緑、明るいマゼンタ）](color-spaces.gif)

### **フィルタ**

[CreateFilterEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createfiltereffect/) を使用してワイプを選択します。[Type](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/type/)、[Subtype](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/subtype/)、[Reveal](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/reveal/) がフィルタ、方向、シェイプを表示または非表示にするかを指定します。

この例は、右方向サブタイプを使用してシェイプを表示する 2 秒間のワイプを構成します。フィルタ設定は効果内のビヘイビアに属するため、プリセットの元の操作を削除した後に設定します。

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Wipe, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var filter = factory.CreateFilterEffect();
filter.Type = FilterEffectType.Wipe;
filter.Subtype = FilterEffectSubtype.Right;
filter.Reveal = FilterEffectRevealType.In;
filter.Timing.Duration = 2f;

effect.Behaviors.Add(filter);

presentation.Save("filter.pptx", SaveFormat.Pptx);
```

### **プロパティ**

[CreatePropertyEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createpropertyeffect/) を使用して不透明度をアニメーションします。[From](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/from/)、[To](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/to/)、[By](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/by/) は文字列で、[ValueType](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/valuetype/) と [CalcMode](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/calcmode/) に基づいて解釈されます。3 つすべてを同時に設定するのではなく、終点または相対オフセットのいずれかを選択してください。

この例では属性として不透明度を選択し、文字列「25%」から「100%」への変化を表す数値文字列を使用します。線形補間により、これらの値間を徐々に変化させます。別の属性に適用する場合は、その属性に適した値タイプと終点値を選択してください。

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Fade, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var property = factory.CreatePropertyEffect();
property.Properties.Add(BehaviorProperty.StyleOpacity);
property.ValueType = PropertyValueType.Number;
property.CalcMode = PropertyCalcModeType.Linear;
property.From = "0.25";
property.To = "1";
property.Timing.Duration = 2f;

effect.Behaviors.Add(property);

presentation.Save("property.pptx", SaveFormat.Pptx);
```

### **設定**

[CreateSetEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createseteffect/) を使用して [To](https://reference.aspose.com/slides/net/aspose.slides.animation/iseteffect/to/) により可視性を割り当てます。セット ビヘイビアは終点間を補間しません。

この例は可視性属性を選択し、ビヘイビアが実行されると文字列 `visible` を割り当てます。最小限のプレゼンテーションでは矩形はすでに表示されているため、単独では目立った視覚変化は生じない場合があります。この操作は、シェイプの非表示/表示を制御する他のビヘイビアと組み合わせる際に有用です。

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Appear, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var set = factory.CreateSetEffect();
set.Properties.Add(BehaviorProperty.StyleVisibility);
set.To = "visible";

effect.Behaviors.Add(set);

presentation.Save("set.pptx", SaveFormat.Pptx);
```

### **コマンド**

[CreateCommandEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createcommandeffect/) を使用し、[Type](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/type/)、[CommandString](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/commandstring/)、[ShapeTarget](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/shapetarget/) を設定します。作業ディレクトリに `sample.wav` という名前の WAV 録音ファイルを配置してください。この例は [AddAudioFrameEmbedded](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addaudioframeembedded/) で埋め込み、再生コマンドをオーディオ フレームに付与します。

オーディオ フレームは効果の対象でもあり、コマンドの対象でもあります。これにより再生要求が埋め込み録音に結び付けられ、単なるコマンド文字列だけではどのメディア オブジェクトを制御するか特定できません。効果はスライドショー中のクリックで開始するよう構成されています。

```csharp
using System.IO;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

using var audioStream = File.OpenRead("sample.wav");
var audioFrame = slide.Shapes.AddAudioFrameEmbedded(100, 100, 40, 40, audioStream);

var effect = slide.Timeline.MainSequence.AddEffect(audioFrame, EffectType.MediaPlay, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var command = factory.CreateCommandEffect();
command.Type = CommandEffectType.Call;
command.CommandString = "play";
command.ShapeTarget = audioFrame;

effect.Behaviors.Add(command);

presentation.Save("command.pptx", SaveFormat.Pptx);
```

保存すると `command.pptx` にコマンドが格納されますが、録音は再生されません。再生には、コマンドとそのメディア対象をサポートするスライドショー プレーヤーが必要です。

## **ビヘイビアコレクションの管理**

[IBehaviorCollection](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/) は [Add](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/add/)、[Insert](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/insert/)、[Remove](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/remove/)、[RemoveAt](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/removeat/) をサポートします。この例では `rotation.pptx` を開き、スケーリングを追加し、回転の前に移動させ、回転を削除します。削除して再挿入すると、コピーを作成せずに格納位置が変更されます。

編集の順序によりコレクションは回転–スケール → スケール–回転 → スケール の順に変化します。インデックスは現在のコレクションを指すため、再順序付け後の回転の新しいインデックスを使用して削除します。最終的な列挙で保存されるビヘイビアが確認できます。

```csharp
using System;
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("rotation.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var behaviors = effect.Behaviors;

IBehaviorFactory factory = new BehaviorFactory();
var scale = factory.CreateScaleEffect();
scale.To = new PointF(125, 125);
scale.Timing.Duration = 2f;

behaviors.Add(scale);

behaviors.Remove(scale);
behaviors.Insert(0, scale);
behaviors.RemoveAt(1);

foreach (var behavior in behaviors)
    Console.WriteLine(behavior.GetType().Name);

presentation.Save("collection-edited.pptx", SaveFormat.Pptx);
```

出力は `ScaleEffect` だけで、スケーリングのみが残ります。コレクション順序自体はビヘイビアを連続再生させるスケジューラではありません。すべての操作を置き換える場合にのみ Clear を使用してください。

## **ビヘイビアのタイミング構成**

[IBehavior.Timing](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/timing/) は [ITiming](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/) を公開し、[IEffect.Timing](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/timing/) とは独立しています。効果のタイミングは囲む効果全体をスケジュールし、ビヘイビアのタイミングはその内部の操作を記述します。

### **継続時間、遅延、繰り返し、加速の設定**

`rotation.pptx` を開き、[Duration](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/duration/) と [TriggerDelayTime](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/triggerdelaytime/) を秒単位で設定し、[RepeatCount](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatcount/) を構成します。[Accelerate](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/accelerate/) と [Decelerate](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/decelerate/) は継続時間の分数で、合計は最大 1 に保ちます。

入力ファイルは回転例で作成したものです。最初のビヘイビアが回転であることが分かっています。この例はそのビヘイビアのタイミングのみを変更し、90 度の角度はそのままです。角度とタイミングを分離しておくと、アニメーション全体を再構築せずに速度調整が容易になります。

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("rotation.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];

var rotation = (IRotationEffect)effect.Behaviors[0];
rotation.Timing.Duration = 2f;
rotation.Timing.TriggerDelayTime = 0.5f;
rotation.Timing.RepeatCount = 3f;
rotation.Timing.Accelerate = 0.2f;
rotation.Timing.Decelerate = 0.2f;

presentation.Save("timing.pptx", SaveFormat.Pptx);
```

このビヘイビアは 2 秒間の継続時間、0.5 秒の遅延、繰り返し回数 3 を使用します。継続時間の最初と最後の 20% が加速と減速に使われます。

他の繰り返しポリシーには [RepeatDuration](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatduration/)、[RepeatUntilEndSlide](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatuntilendslide/)、[RepeatUntilNextClick](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatuntilnextclick/) があり、すべてを同時に有効にするのではなくポリシーを選択してください。[AutoReverse](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/autoreverse/) は前方向の再生後に逆方向で再生します。加速と減速は連続的な変化に適用され、離散的な代入やコマンドには適用されません。

## **モーション パスの作成**

[CreateMotionEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createmotioneffect/) を使用してモーションを作成します。[From](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/from/)、[To](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/to/)、[By](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/by/) はパーセンテージベースの座標またはオフセットを表します。編集可能な経路が必要な場合は [MotionPath](https://reference.aspose.com/slides/net/aspose.slides.animation/motionpath/) を作成し、[IMotionEffect.Path](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/path/) に割り当てます。[IMotionPath](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/) はパスコマンドを保存します。

[MotionCommandPathType](https://reference.aspose.com/slides/net/aspose.slides.animation/motioncommandpathtype/) は操作を選択します。

| コマンド | ポイント | 意味 |
| --- | --- | --- |
| MoveTo | One | 開始位置を設定します。 |
| LineTo | One | 直線セグメントを終点まで移動します。 |
| CurveTo | Three | 2 つの制御点と終点で定義された三次ベジェ曲線に従います。 |
| CloseLoop | None | 開始位置に戻ります。 |
| End | None | パスを終了します。 |

[MotionPathPointsType](https://reference.aspose.com/slides/net/aspose.slides.animation/motionpathpointstype/) はコーナー点やスムーズ点など、点の編集特性を示します。コマンドタイプを置き換えるものではありません。以下の曲線例では曲線ポイントタイプを、直線セグメントではコーナーポイントタイプを使用します。

パス座標はスライド寸法に正規化されます。X の 0.25 はスライド幅の 1/4 を表し、0.25 ポイントではありません。Y の正方向は下向きです。Absolute コマンドはパス座標系で位置を指定し、Relative コマンドは現在位置からのオフセットを指定します。これは [Origin](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/origin/)（パスの参照フレーム選択）や [PathEditMode](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/patheditmode/)（シェイプ移動時のパスの挙動制御）とは別です。

### **直線パスの作成**

開始点、1 本の直線セグメント、終了コマンドで構成されるモーション ビヘイビアを作成します。[IMotionPath.Add](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/add/) はコマンドタイプ、点の配列、点タイプ、相対座標フラグを受け取ります。

開始コマンドは (0, 0) を設定し、直線は (0.25, 0) で終わります。これによりパスはスライド幅の 1/4 の水平変位を持ちます。終了コマンドには座標点がありません。パスを割り当てたら、モーション ビヘイビアを効果に追加して矩形に結び付けます。

```csharp
using System;
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.PathRight, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var motion = factory.CreateMotionEffect();
motion.Origin = MotionOriginType.Layout;
motion.Timing.Duration = 2f;

var path = new MotionPath();
path.Add(MotionCommandPathType.MoveTo, new[] { new PointF(0, 0) }, MotionPathPointsType.Auto, false);
path.Add(MotionCommandPathType.LineTo, new[] { new PointF(0.25f, 0) }, MotionPathPointsType.Corner, false);
path.Add(MotionCommandPathType.End, Array.Empty<PointF>(), MotionPathPointsType.None, false);

motion.Path = path;
effect.Behaviors.Add(motion);

presentation.Save("motion.pptx", SaveFormat.Pptx);
```

`motion.pptx` には 3 つのパスコマンドを持つ 1 つのモーション ビヘイビアが含まれます。以下のファイル編集例はこの構造を前提とします。

### **絶対座標と相対座標の比較**

この 2 つのパスオブジェクトは同じ経路を示します。絶対コマンドは (0.3, 0.1) に終点を持ち、相対コマンドは現在位置に (0.1, 0.1) を加えて同じ終点になります。

両パスは同じ位置から開始します。相対直線の場合は X と Y のオフセットを現在位置に加えて終点を求め、絶対直線の場合は直接終点を読むだけです。フラグだけを切り替えて座標を変換しないと別の経路になります。

```csharp
using System.Drawing;
using Aspose.Slides.Animation;

var absolutePath = new MotionPath();
absolutePath.Add(MotionCommandPathType.MoveTo, new[] { new PointF(0.2f, 0) }, MotionPathPointsType.Auto, false);
absolutePath.Add(MotionCommandPathType.LineTo, new[] { new PointF(0.3f, 0.1f) }, MotionPathPointsType.Corner, false);

var relativePath = new MotionPath();
relativePath.Add(MotionCommandPathType.MoveTo, new[] { new PointF(0.2f, 0) }, MotionPathPointsType.Auto, false);
relativePath.Add(MotionCommandPathType.LineTo, new[] { new PointF(0.1f, 0.1f) }, MotionPathPointsType.Corner, true);
```

いずれかのパスをモーション ビヘイビアに割り当ててプレゼンテーションで使用します。最後の Boolean 引数はそのコマンドに対して相対座標を使用するかどうかを指定します。

<!-- visual-explanation:custom-animation:start -->
[![赤から青への変化を示す3つの長方形（それぞれ暗い紫、緑、明るいマゼンタ）](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*両方のパスコマンドは (0.3, 0.1) で終了します。絶対コマンドはその終点を直接指定し、相対コマンドは現在位置 (0.2, 0) に (0.1, 0.1) を加えます。図はスライドピクセルではなくパス座標の演算を示しています。*
<!-- visual-explanation:custom-animation:end -->

### **直線を曲線に置き換える**

`motion.pptx` を開き、直線コマンドを三次ベジェ曲線に置き換えます。最初に 2 つの制御点を、次に終点を指定します。

開始位置は前のコマンドで供給されます。最初の 2 点が曲線を形作り、3 番目が目的地です。3 つの点が連続した目的地点ではないことに注意してください。コマンドタイプ、点編集タイプ、点配列を同時に更新することで、セグメントが新しいジオメトリに整合します。

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var motion = (IMotionEffect)effect.Behaviors[0];

var path = motion.Path;
path[1].CommandType = MotionCommandPathType.CurveTo;
path[1].PointsType = MotionPathPointsType.CurveSmooth;
path[1].Points = new[] { new PointF(0.1f, 0), new PointF(0.2f, 0.1f), new PointF(0.3f, 0.1f) };

presentation.Save("curve.pptx", SaveFormat.Pptx);
```

`curve.pptx` のパスは依然として 3 つのコマンドを持ちますが、真ん中のコマンドが曲線に変更されています。

## **保存されたパスの検査と編集**

各 [IMotionCmdPath](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/) は [Points](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/points/)、[CommandType](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/commandtype/)、[PointsType](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/pointstype/)、[IsRelative](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/isrelative/) を公開します。以下の例は `motion.pptx` の既知の 3 コマンド パスを使用します。任意の入力に対しては、編集前に対象効果を特定し、コマンドタイプと点数をインデックスで確認してください。

### **コマンドと座標の読み取り**

パスを変更せずに読み取ります。終了コマンドと閉ループコマンドは点を必要としないため、null の点配列に対応できるようにします。

出力は各コマンドとその相対座標フラグをペアで表示し、続いて点を列挙します。これにより、パスを変更する前に終点とオフセットを区別できます。曲線は 3 点を一覧表示し、直線は 1 点だけを表示します。

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Animation;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var motion = (IMotionEffect)effect.Behaviors[0];

var path = motion.Path;
foreach (var segment in path)
{
    Console.WriteLine($"{segment.CommandType}, relative: {segment.IsRelative}");
    if (segment.Points != null)
        foreach (var point in segment.Points)
            Console.WriteLine($"X={point.X}, Y={point.Y}");
}
```

一覧には開始点、(0.25, 0) で終わる絶対直線、終了コマンドが含まれます。

### **終点の変更**

`motion.pptx` を開き、直線の点配列を置き換えて終点を移動します。

入力ファイルではインデックス 0 が開始コマンド、インデックス 1 が直線です。直線の単一点を置き換えることで、コマンドタイプ、タイミング、コレクション内の位置は変更せずに目的地だけを変更できます。コマンドが絶対座標を使用しているため、新しいペアはオフセットではなく位置を指定します。

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];

var motion = (IMotionEffect)effect.Behaviors[0];
motion.Path[1].Points = new[] { new PointF(0.4f, 0.1f) };

presentation.Save("motion-endpoint.pptx", SaveFormat.Pptx);
```

`motion-endpoint.pptx` の直線は (0.4, 0.1) に終わります。元のファイルは変更されません。

### **セグメントの置き換え**

[Insert](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/insert/) と [RemoveAt](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/removeat/) を使用して `motion.pptx` の直線を置き換えます。挿入により古い直線はインデックス 2 にシフトします。

この操作は既存座標を編集するのではなく、コマンド オブジェクト自体を置き換えることを示しています。挿入後、コレクションは「開始コマンド、 新しい直線、 古い直線、 終了コマンド」の順に一時的に含まれます。インデックス 2 を削除すると古い直線が除去され、新しい経路が残ります。

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var motion = (IMotionEffect)effect.Behaviors[0];

var path = motion.Path;
path.Insert(1, MotionCommandPathType.LineTo, new[] { new PointF(0.2f, 0.1f) }, MotionPathPointsType.Corner, false);
path.RemoveAt(2);

presentation.Save("motion-edited.pptx", SaveFormat.Pptx);
```

保存されたパスは依然として 3 つのコマンドを持ち、新しい直線は (0.2, 0.1) に終わり、終了コマンドが最後に配置されています。

## **既存ビヘイビアの変更と検証**

ビヘイビアのインデックスが不明な場合はタイプで選択します。この例は `rotation.pptx` を開き、[IRotationEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/) を見つけて角度を変更し、再オープン後に保存された値を確認します。

タイプチェックにより、回転でないビヘイビアはループでスキップされます。2 回目のロードではファイルを別のプレゼンテーション オブジェクトに読み込み、比較はメモリ上の値ではなく永続化されたデータを対象とします。この例は効果がメインシーケンスの最初にあることを前提としていますが、タイプでビヘイビアを選択しても任意のプレゼンテーションで正しい効果を特定できるわけではありません。

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("rotation.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];

foreach (var behavior in effect.Behaviors)
{
    if (behavior is IRotationEffect rotation)
        rotation.By = 180f;
}

presentation.Save("rotation-edited.pptx", SaveFormat.Pptx);

using var reopened = new Presentation("rotation-edited.pptx");
var savedEffect = reopened.Slides[0].Timeline.MainSequence[0];

foreach (var behavior in savedEffect.Behaviors)
{
    if (behavior is IRotationEffect rotation)
        Console.WriteLine($"Rotation preserved: {Math.Abs(rotation.By - 180f) < 0.001f}");
}
```

出力は `Rotation preserved: True` です。同様のタイプチェック パターンを他のビヘイビアにも適用してください。完全な保存チェックを行うには、対象シェイプ、効果、ビヘイビアのタイプと順序、タイミング、パスコマンドを比較し、浮動小数点値には数値許容誤差を使用します。アニメーション構成が不明なプレゼンテーションについては、[シェイプ アニメーションの読み取り](/slides/ja/net/shape-animation/#read-shape-animations) を参照し、メインシーケンスとインタラクティブ シーケンスの走査方法をご確認ください。

## **ビヘイビアの順序、プリセット、再生**

[IBehaviorCollection](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/) の順序は効果の操作の保存順序です。これは自動的に前のビヘイビアが完了するまで待つプレイリストではありません。タイミングと囲む効果がスケジューリングを決定します。ビヘイビアは重複して再生でき、同一プロパティへの操作は [Additive](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/additive/) や [Accumulate](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/accumulate/) を通じて相互作用することがあります。単にコレクションの順序変更だけで「移動 → 回転」をスケジュールしようとしないでください。明示的なタイミングまたは別個の効果を使用してください（[シェイプアニメーション](/slides/ja/net/shape-animation/) を参照）。

効果の [Type](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/type/) と [Subtype](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/subtype/) はプリセットを記述しますが、編集されたビヘイビア ツリー全体を表すものではありません。ビヘイビアをカスタマイズする前にプリセットとサブタイプを選択してください。プリセットを変更するとコレクションが再構築され、カスタム操作が失われる可能性があります。たとえば、カスタム Spin 効果を Fade に変更すると、回転ビヘイビアがセットやフィルタ ビヘイビアに置き換えられます。プリセットやサブタイプを変更した後はコレクションを再度確認してください。プリセットのビヘイビアをクリアすると、プリセットが必要とする可視性や初期化操作も削除されることがあります。例では可視シェイプを使用し、ビヘイビアを置き換えているため、すべてのプリセット実装を再構築してはいません。

## **形式互換性**

保存されたビヘイビア ツリーがすべてのビューアやエクスポート レンダラで同一の再生を保証するわけではありません。保存データとレンダリング結果を個別に確認してください。

| 形式または出力 | 確認すべき点 |
| --- | --- |
| PPTX | 例の主要形式として使用してください。再オープンして編集可能なビヘイビア ツリーを確認し、目的の PowerPoint バージョンで再生をチェックします。 |
| PPT | 古いバイナリ形式は PPTX と異なる場合があります。別途保存‑再オープンサイクルと再生をテストし、PPTX の成功だけで全組み合わせのサポートを推測しないでください。 |
| PDF、PNG、JPEG などの静的スライド画像 | 静的スライド表現であり、再生可能なビヘイビア タイムラインや最終アニメーションフレームは保証されません。 |
| [HTML5](/slides/ja/net/export-to-html5/) | エクスポートオプションでシェイプ アニメーションを有効にすれば、サポートされたアニメーションを再生できます。ブラウザでカスタム組み合わせをテストしてください。 |
| [Animated GIF](/slides/ja/net/convert-powerpoint-to-animated-gif/) | レンダリングされたフレームを保存しますが、編集可能なビヘイビアやクリック トリガーはありません。実際のモーションが期待通りか確認してください。 |
| [Video](/slides/ja/net/convert-powerpoint-to-video/) | アニメーションフレームをレンダリングし、動画としてエンコードします。サポートはレンダラの[サポート対象アニメーションと効果](/slides/ja/net/convert-powerpoint-to-video/#supported-animations-and-effects) に限定され、コマンドやインタラクティブ イベントは編集可能なタイムラインにはなりません。 |

## **FAQ**

**効果にビヘイビアが何も追加していないのに含まれているのはなぜですか？**

事前定義済みの効果を作成すると、その基礎となる操作が自動的に生成されることがあります。拡張するか置き換えるかを決める前にそれらを検査してください。

**ビヘイビアを先頭に移動すれば最初に再生されますか？**

必ずしもそうではありません。コレクション順序はタイミングの代替ではありません。遅延、継続時間、同一プロパティへの操作間の相互作用を確認してください。

**終了コマンドに点がないのはなぜですか？**

パスの終了を示すだけで座標は不要です。ファイルから読み取ったパスを検査する際は、点配列が null であることをチェックしてください。

**ラウンドトリップが成功すれば再生も保証されますか？**

いいえ。再オープンはプロパティの保持を確認しますが、スライドショー プレーヤーやアニメーションのエクスポートで実際の再生を別途テストする必要があります。