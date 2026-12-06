---
title: Python via Javaでカスタム アニメーション 動作を作成および変更
linktitle: カスタム アニメーション
type: docs
weight: 151
url: /ja/python-java/custom-animation/
keywords:
- カスタム アニメーション
- アニメーション 動作
- モーション パス
- PowerPoint
- プレゼンテーション
- Python
- Java
- Aspose.Slides
description: "Aspose.Slides for Python via Java を使用して、PowerPoint プレゼンテーションでカスタム アニメーション 動作と編集可能なモーション パスを作成、検査、変更します。"
---
## **概要**

カスタム アニメーション 動作を使用すると、色の変更や図形の回転、編集可能なモーション パスの追従など、アニメーション効果内の個々の操作を制御できます。このガイドでは、動作の作成と結合、タイミングの設定、既存アニメーションの検査と変更、プロパティがプレゼンテーションの保存と再オープン後も保持されることの検証方法を示します。

事前定義された効果やクリック トリガーについては、[Shape Animation](/slides/ja/python-java/shape-animation/) を参照してください。

## **アニメーション モデルの理解**

アニメーションは **Timeline → Sequence → Effect → Behaviors** の階層で構成されます。

- [getTimeline](https://reference.aspose.com/slides/python-java/aspose.slides/baseslide/#getTimeline) メソッドはスライド タイムラインを返し、メイン シーケンスとインタラクティブ シーケンスを含みます。
- [Sequence](https://reference.aspose.com/slides/python-java/aspose.slides/sequence/) は、異なる形状を対象にできる効果を格納します。
- [Effect](https://reference.aspose.com/slides/python-java/aspose.slides/effect/) は対象形状、プリセット、サブタイプ、効果のタイミングを識別します。
- [Effect.getBehaviors](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getBehaviors) が返すコレクションには、色変更、移動、回転、プロパティ設定など、効果を実装する操作が含まれます。

## **個々の動作の作成**

[Sequence.addEffect](https://reference.aspose.com/slides/python-java/aspose.slides/sequence/#addEffect) を呼び出して効果を作成し、[getBehaviors](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getBehaviors) コレクションにアクセスします。プリセットはこのコレクションを自動的に埋めることができます。プリセットを拡張する際はその操作を保持し、意図的に置き換えるときは [clear](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#clear) を使用します。

[BehaviorFactory](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/) は、以下に示す 8 種類の動作を作成します。モーションは [Build a Motion Path](#build-a-motion-path) で扱います。各スニペットはインポートを含み、必要に応じて JVM の起動も行います。Java のポイント オブジェクトや配列は JPype を通じて作成されます。後続の編集例では使用する出力ファイルを示しています。

### **回転**

[createRotationEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createRotationEffect) を使用して回転効果を作成します。[getBy](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/#getBy) は相対角度（度）を指定し、[getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/#getFrom) と [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/#getTo) は開始点と終了点を指定します。

この例は Spin 効果で始め、プリセット操作を 1 つの回転動作に置き換え、継続時間を 2 秒に設定します。90 度の相対角度は形状の開始向きからの 1/4 回転を表すため、開始角度を明示的に指定する必要はありません。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, EffectSubtype, EffectTriggerType, EffectType, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Spin, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    rotation = factory.createRotationEffect()
    rotation.setBy(90)
    rotation.getTiming().setDuration(2)

    effect.getBehaviors().add(rotation)

    presentation.save("rotation.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

`rotation.pptx` には 1 つの形状と 1 つの回転動作が含まれます。以下のコレクション、タイミング、回転編集例はこのファイルを使用します。

### **拡大縮小**

[createScaleEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createScaleEffect) を X/Y パーセンテージで使用します。[getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/scaleeffect/#getFrom) と [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/scaleeffect/#getTo) は開始サイズと終了サイズを記述し、[getBy](https://reference.aspose.com/slides/python-java/aspose.slides/scaleeffect/#getBy) は相対変化を示します。ここで 100 は元のサイズを意味します。

例では 2 秒間で両次元を 100% から 125% に拡大します。水平と垂直のパーセンテージを同じにすれば形状の比率が保たれ、異なるパーセンテージにすると一方が伸びます。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, EffectSubtype, EffectTriggerType, EffectType, Presentation, SaveFormat, ShapeType

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.GrowShrink, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    scale = factory.createScaleEffect()
    scale.setFrom(Point2DFloat(100, 100))
    scale.setTo(Point2DFloat(125, 125))
    scale.getTiming().setDuration(2)

    effect.getBehaviors().add(scale)

    presentation.save("scale.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **色**

[ColorEffect.setColorSpace](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#setColorSpace) で [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#getFrom) と [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#getTo) の塗りつぶし色間の補間方式を選択します。[ColorSpace.RGB](https://reference.aspose.com/slides/python-java/aspose.slides/colorspace/#RGB) は赤・緑・青チャンネルを補間し、HSL は色相・彩度・明度で補間します。HSL の場合、[ColorEffect.setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#setDirection) で色相輪上の [clockwise or counterclockwise](https://reference.aspose.com/slides/python-java/aspose.slides/colordirection/) の方向を選びます。どちらの方向も形状は位置を保ったまま開始色から終了色へと変化します。

例では [createColorEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createColorEffect) を使用し、3 つの長方形の塗りを赤から青へアニメーション化します。すべて同時に開始し、6 秒間再生します。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, BehaviorProperty, ColorDirection, ColorSpace, EffectSubtype, EffectTriggerType, EffectType, FillType, Presentation, SaveFormat, ShapeType

Color = jpype.JClass("java.awt.Color")

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    factory = BehaviorFactory()

    labels = ("RGB", "HSL clockwise", "HSL counterclockwise")
    spaces = (ColorSpace.RGB, ColorSpace.HSL, ColorSpace.HSL)
    directions = (ColorDirection.Clockwise, ColorDirection.Clockwise, ColorDirection.CounterClockwise)

    x = 30
    for label, space, direction in zip(labels, spaces, directions):
        shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 190, 210, 120)
        shape.addTextFrame(label)
        shape.getFillFormat().setFillType(FillType.Solid)
        shape.getFillFormat().getSolidFillColor().setColor(Color.RED)

        effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.ChangeFillColor, EffectSubtype.None_, EffectTriggerType.WithPrevious)
        effect.getBehaviors().clear()

        color = factory.createColorEffect()
        color.getProperties().add(BehaviorProperty.getFillColor().getValue())
        color.getFrom().setColor(Color.RED)
        color.getTo().setColor(Color.BLUE)
        color.setColorSpace(space)
        color.setDirection(direction)
        color.getTiming().setDuration(6)
        effect.getBehaviors().add(color)

        x += 225

    presentation.save("color-spaces.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

`color-spaces.pptx` を PowerPoint で開き **F5** でスライドショーを開始します。遷移の途中で塗りの変化を確認してください。RGB の長方形は濃い紫を通り、時計回り HSL の長方形は緑を通り、反時計回り HSL の長方形は鮮やかなマゼンタを通ります。

![赤から青へ変化する 3 つの長方形（それぞれ暗い紫、緑、マゼンタを経由）](color-spaces.gif)

### **フィルタ**

[createFilterEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createFilterEffect) を使用してワイプを選択します。[getType](https://reference.aspose.com/slides/python-java/aspose.slides/filtereffect/#getType)、[getSubtype](https://reference.aspose.com/slides/python-java/aspose.slides/filtereffect/#getSubtype)、[getReveal](https://reference.aspose.com/slides/python-java/aspose.slides/filtereffect/#getReveal) がフィルタ、方向、表示/非表示を指定します。

この例は右方向サブタイプで形状を表示する 2 秒間のワイプを構成します。フィルタ設定は効果内の動作に属するため、プリセットの元の操作を削除した後に設定します。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, EffectSubtype, EffectTriggerType, EffectType, FilterEffectRevealType, FilterEffectSubtype, FilterEffectType, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Wipe, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    filter = factory.createFilterEffect()
    filter.setType(FilterEffectType.Wipe)
    filter.setSubtype(FilterEffectSubtype.Right)
    filter.setReveal(FilterEffectRevealType.In)
    filter.getTiming().setDuration(2)

    effect.getBehaviors().add(filter)

    presentation.save("filter.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **プロパティ**

[createPropertyEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createPropertyEffect) を使用して不透明度をアニメーション化します。[getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getFrom)、[getTo](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getTo)、[getBy](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getBy) は文字列で、[getValueType](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getValueType) と [getCalcMode](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getCalcMode) によって解釈されます。3 つすべてを無差別に設定するのではなく、開始点・終了点または相対オフセットのいずれかを選択してください。

ここでは属性として不透明度を選び、数値文字列は 25% の不透明度から完全不透明度への変化を表します。線形補間はその間を徐々に変化させます。別の属性に適用する場合は、属性に適した値タイプと端点値を選びます。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, BehaviorProperty, EffectSubtype, EffectTriggerType, EffectType, Presentation, PropertyCalcModeType, PropertyValueType, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Fade, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    property = factory.createPropertyEffect()
    property.getProperties().add(BehaviorProperty.getStyleOpacity().getValue())
    property.setValueType(PropertyValueType.Number)
    property.setCalcMode(PropertyCalcModeType.Linear)
    property.setFrom("0.25")
    property.setTo("1")
    property.getTiming().setDuration(2)

    effect.getBehaviors().add(property)

    presentation.save("property.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **設定**

[createSetEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createSetEffect) を使用して [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/seteffect/#getTo) で可視性を割り当てます。セット 動作は端点間を補間しません。

例では可視性属性を選び、動作実行時に文字列 `visible` を割り当てます。このミニプレゼンテーションでは矩形は既に表示されているため、単独では視覚的な変化は顕著ではありません。大きな効果の一部として、形状の表示/非表示を制御する際に有用です。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, BehaviorProperty, EffectSubtype, EffectTriggerType, EffectType, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Appear, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    set = factory.createSetEffect()
    set.getProperties().add(BehaviorProperty.getStyleVisibility().getValue())
    set.setTo("visible")

    effect.getBehaviors().add(set)

    presentation.save("set.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **コマンド**

[createCommandEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createCommandEffect) を使用し、[getType](https://reference.aspose.com/slides/python-java/aspose.slides/commandeffect/#getType)、[getCommandString](https://reference.aspose.com/slides/python-java/aspose.slides/commandeffect/#getCommandString)、[getShapeTarget](https://reference.aspose.com/slides/python-java/aspose.slides/commandeffect/#getShapeTarget) を設定します。作業ディレクトリに `sample.wav` という WAV 録音ファイルを配置してください。この例は [addAudioFrameEmbedded](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAudioFrameEmbedded) で埋め込み、再生コマンドをオーディオ フレームに付与します。

オーディオ フレームは効果の対象でもありコマンドの対象でもあります。これにより再生要求が埋め込み録音に結び付けられ、コマンド文字列単体ではどのメディア オブジェクトを制御するかが特定できません。効果はスライドショー中のクリックで開始するよう構成されています。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from pathlib import Path

from asposeslides.api import BehaviorFactory, CommandEffectType, EffectSubtype, EffectTriggerType, EffectType, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    audio_data = Path("sample.wav").read_bytes()
    audio_bytes = jpype.JArray(jpype.JByte)(audio_data)
    audio = presentation.getAudios().addAudio(audio_bytes)
    audio_frame = slide.getShapes().addAudioFrameEmbedded(100, 100, 40, 40, audio)

    effect = slide.getTimeline().getMainSequence().addEffect(audio_frame, EffectType.MediaPlay, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    command = factory.createCommandEffect()
    command.setType(CommandEffectType.Call)
    command.setCommandString("play")
    command.setShapeTarget(audio_frame)

    effect.getBehaviors().add(command)

    presentation.save("command.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

保存すると `command.pptx` にコマンドが格納されますが、録音は再生されません。再生にはコマンドとメディア対象をサポートするスライドショー プレイヤーが必要です。

## **動作コレクションの管理**

[BehaviorCollection](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/) は [add](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#add)、[insert](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#insert)、[remove](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#remove)、[removeAt](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#removeAt) をサポートします。この例は `rotation.pptx` を開き、拡大縮小を追加し、回転の前に移動させ、回転を削除します。同一オブジェクトを削除して再挿入するとコピーは作成されず位置だけが変更されます。

編集の順序はコレクションを **回転–拡大縮小** から **拡大縮小–回転**、さらに **拡大縮小のみ** に変えます。インデックスは現在のコレクションを基にするため、再配置後の回転の新しいインデックスを使用して削除します。最終的な列挙で保存される動作が確認できます。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, Presentation, SaveFormat

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation("rotation.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)
    behaviors = effect.getBehaviors()

    factory = BehaviorFactory()
    scale = factory.createScaleEffect()
    scale.setTo(Point2DFloat(125, 125))
    scale.getTiming().setDuration(2)

    behaviors.add(scale)

    behaviors.remove(scale)
    behaviors.insert(0, scale)
    behaviors.removeAt(1)

    for behavior in behaviors:
        print(behavior.getClass().getSimpleName())

    presentation.save("collection-edited.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

出力は `ScaleEffect` のみで、拡大縮小だけが残ります。コレクションの順序自体では動作を順番に実行させるスケジュールにはなりません。すべての操作を置き換えるときだけコレクションをクリアしてください。

## **動作のタイミング設定**

[Behavior.getTiming](https://reference.aspose.com/slides/python-java/aspose.slides/behavior/#getTiming) は [Timing](https://reference.aspose.com/slides/python-java/aspose.slides/timing/) を公開し、[Effect.getTiming](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getTiming) とは独立しています。効果のタイミングは効果全体のスケジュールを決め、動作のタイミングはその内部の操作を記述します。

### **期間、遅延、繰り返し、加速の設定**

`rotation.pptx` を開き、秒単位で期間 ([getDuration](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getDuration)) とトリガー遅延 ([getTriggerDelayTime](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getTriggerDelayTime)) を設定し、[setRepeatCount](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#setRepeatCount) で繰り返し回数を構成します。[getAccelerate](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getAccelerate) と [getDecelerate](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getDecelerate) は期間の分数で、合計は 1 以下に保ちます。

入力ファイルは回転例で作成したものです。最初の動作が回転であることが分かっているので、この例ではその動作のタイミングだけを変更し、90 度の角度はそのまま残します。角度とタイミングを分離しておくことで、アニメーションを再構築せずにペース調整が容易になります。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RotationEffect, SaveFormat

presentation = Presentation("rotation.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)

    rotation = effect.getBehaviors().get_Item(0)
    rotation.getTiming().setDuration(2)
    rotation.getTiming().setTriggerDelayTime(0.5)
    rotation.getTiming().setRepeatCount(3)
    rotation.getTiming().setAccelerate(0.2)
    rotation.getTiming().setDecelerate(0.2)

    presentation.save("timing.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

この動作は 2 秒の期間、0.5 秒の遅延、繰り返し回数 3 を使用します。期間の最初と最後の 20% が加速と減速に使われます。

他の繰り返しポリシーとしては [getRepeatDuration](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getRepeatDuration)、[getRepeatUntilEndSlide](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getRepeatUntilEndSlide)、[getRepeatUntilNextClick](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getRepeatUntilNextClick) があります。すべて同時に有効にするのではなく、目的に応じて 1 つを選択してください。[getAutoReverse](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getAutoReverse) は前方再生の後に逆再生します。加速と減速は連続的な変化に適用され、離散的な代入やコマンドには適用されません。

## **モーション パスの作成**

[createMotionEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createMotionEffect) を使用してモーションを作成します。その [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getFrom)、[getTo](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getTo)、[getBy](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getBy) はパーセンテージベースの座標またはオフセットを記述します。編集可能なルートを作成するには [MotionPath](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/) を作成し、[MotionEffect.setPath](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#setPath) で割り当てます。[MotionPath](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/) はパス コマンドを保持します。

[MotionCommandPathType](https://reference.aspose.com/slides/python-java/aspose.slides/motioncommandpathtype/) が操作を選択します：

| コマンド | ポイント数 | 意味 |
| --- | --- | --- |
| MoveTo | 1 | 開始位置を設定します。 |
| LineTo | 1 | 直線セグメントの終点まで移動します。 |
| CurveTo | 3 | 2 つの制御点と終点で定義された三次ベジェ曲線に従います。 |
| CloseLoop | 0 | 開始位置に戻ります。 |
| End | 0 | パスを終了します。 |

[MotionPathPointsType](https://reference.aspose.com/slides/python-java/aspose.slides/motionpathpointstype/) はコーナー点やスムーズ点など、ポイントの編集特性を記述します。コマンドの種類を置き換えるものではありません。下の曲線例では曲線ポイントタイプ、直線セグメント例ではコーナーポイントタイプを使用します。

パス座標はスライド寸法に正規化されます。X の 0.25 はスライド幅の 1/4 を表し、0.25 ポイントではありません。Y は下方向が正です。絶対コマンドはパス座標系で位置を指定し、相対コマンドは現在位置からのオフセットを指定します。これは [getOrigin](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getOrigin)（パスの基準フレーム選択）や [getPathEditMode](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getPathEditMode)（形状移動時のパスの動き制御）とは別です。

### **直線パスの作成**

開始点、直線セグメント 1 本、終了コマンドで構成されるモーション 動作を作成します。[MotionPath.add](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/#add) はコマンド種別、ポイント配列、ポイント種別、相対座標フラグを受け取ります。

開始コマンドは (0, 0) を設定し、直線は (0.25, 0) で終わります。これによりパスはスライド幅の 1/4 の水平変位となります。終了コマンドは座標ポイントを持ちません。パスを割り当てた後、モーション 動作を効果に追加するとそのルートが矩形に接続されます。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, EffectSubtype, EffectTriggerType, EffectType, MotionCommandPathType, MotionOriginType, MotionPath, MotionPathPointsType, Presentation, SaveFormat, ShapeType

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.PathRight, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    motion = factory.createMotionEffect()
    motion.setOrigin(MotionOriginType.Layout)
    motion.getTiming().setDuration(2)

    path = MotionPath()
    path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0, 0)])
    path.add(MotionCommandPathType.MoveTo, path_points, MotionPathPointsType.Auto, False)
    path_points_2 = jpype.JArray(Point2DFloat)([Point2DFloat(0.25, 0)])
    path.add(MotionCommandPathType.LineTo, path_points_2, MotionPathPointsType.Corner, False)
    path_points_3 = jpype.JArray(Point2DFloat)(0)
    path.add(MotionCommandPathType.End, path_points_3, MotionPathPointsType.None_, False)

    motion.setPath(path)
    effect.getBehaviors().add(motion)

    presentation.save("motion.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

`motion.pptx` には 3 つのパス コマンドを持つ 1 つのモーション 動作が含まれます。以下のファイル編集例はこの構造を前提としています。

### **絶対座標と相対座標の比較**

この 2 つのパス オブジェクトは同じルートを表します。絶対コマンドは (0.3, 0.1) に終わり、相対コマンドは現在位置に (0.1, 0.1) を加えて (0.2, 0) になります。

両パスは同じ開始位置です。相対直線の場合はオフセットを現在位置に加えて終点を求め、絶対直線の場合は直接終点を読むだけです。フラグを変換せずに切り替えると別のルートになります。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import MotionCommandPathType, MotionPath, MotionPathPointsType

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

absolute_path = MotionPath()
path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0.2, 0)])
absolute_path.add(MotionCommandPathType.MoveTo, path_points, MotionPathPointsType.Auto, False)
path_points_2 = jpype.JArray(Point2DFloat)([Point2DFloat(0.3, 0.1)])
absolute_path.add(MotionCommandPathType.LineTo, path_points_2, MotionPathPointsType.Corner, False)

relative_path = MotionPath()
path_points_3 = jpype.JArray(Point2DFloat)([Point2DFloat(0.2, 0)])
relative_path.add(MotionCommandPathType.MoveTo, path_points_3, MotionPathPointsType.Auto, False)
path_points_4 = jpype.JArray(Point2DFloat)([Point2DFloat(0.1, 0.1)])
relative_path.add(MotionCommandPathType.LineTo, path_points_4, MotionPathPointsType.Corner, True)
```

任意のパスをモーション 動作に割り当ててプレゼンテーションで使用できます。最後のブール引数はそのコマンドが相対座標かどうかを指定します。

### **直線を曲線に置き換える**

`motion.pptx` を開き、直線コマンドを三次ベジェ曲線に置き換えます。まず 2 つの制御点を、続いて終点を指定してください。

開始位置は前のコマンドで供給されます。最初の 2 点が曲線を形作り、3 番目が目的地です。3 つの点が連続した目的地になるわけではありません。コマンド種別、ポイント編集種別、ポイント配列を同時に更新すると、セグメントが新しいジオメトリに合致します。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import MotionCommandPathType, MotionPathPointsType, Presentation, SaveFormat

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation("motion.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)
    motion = effect.getBehaviors().get_Item(0)

    path = motion.getPath()
    path.get_Item(1).setCommandType(MotionCommandPathType.CurveTo)
    path.get_Item(1).setPointsType(MotionPathPointsType.CurveSmooth)
    path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0.1, 0), Point2DFloat(0.2, 0.1), Point2DFloat(0.3, 0.1)])
    path.get_Item(1).setPoints(path_points)

    presentation.save("curve.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

`curve.pptx` のパスは依然として 3 つのコマンドを持ちますが、中央コマンドが曲線に変わっています。

<!-- visual-explanation:custom-animation:start -->
[![オレンジの直線セグメントは (0.25,0) で終了し、青の三次ベジェ置換は 2 つのラベル付き制御点を使用して (0.3,0.1) で終了します。](visual-custom-animation-b1f00ab59d82.svg)](visual-custom-animation-b1f00ab59d82.svg)

*元の直線は (0.25, 0) で終了します。置換された三次ベジェは制御点 (0.1, 0) と (0.2, 0.1) を使用し、最終的に (0.3, 0.1) で終了します。開始位置は前のコマンドが供給し、制御点は連続する目的地ではありません。*
<!-- visual-explanation:custom-animation:end -->

## **保存されたパスの検査と編集**

各 [MotionCmdPath](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/) は [getPoints](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#getPoints)、[getCommandType](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#getCommandType)、[getPointsType](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#getPointsType)、[isRelative](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#isRelative) を公開します。以下の例は `motion.pptx` の既知の 3 コマンド パスを使用します。任意の入力の場合は、編集前に対象効果を特定し、インデックスで編集する前にコマンド種別とポイント数を確認してください。

### **コマンドと座標の読み取り**

パスを変更せずに読み取ります。終了コマンドと閉ループコマンドはポイントを必要としないため、null のポイント配列を許容してください。

出力は各数値コマンド種別と相対座標フラグの組を示し、その後にポイントを列挙します。これにより、パスを変更する前にポイントが絶対座標かオフセットかを判別できます。曲線は 3 点を列挙し、このファイルの直線は 1 点だけです。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation

presentation = Presentation("motion.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)
    motion = effect.getBehaviors().get_Item(0)

    path = motion.getPath()
    for segment in path:
        print(f"{segment.getCommandType()}, relative: {segment.isRelative()}")
        if segment.getPoints() is not None:
            for point in segment.getPoints():
                print(f"X={point.x}, Y={point.y}")
finally:
    presentation.dispose()
```

一覧には開始点、(0.25, 0) に終わる絶対直線、終了コマンドが含まれます。

### **終点の変更**

`motion.pptx` を開き、直線のポイント配列を置き換えて終点を移動させます。

入力ファイルではインデックス 0 が開始コマンド、インデックス 1 が直線です。直線の単一ポイントを置き換えることで、コマンド種別、タイミング、コレクション内の位置は変わらず、目的地だけが変更されます。コマンドが絶対座標を使用しているため、新しいペアはオフセットではなく位置を指定します。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation("motion.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)

    motion = effect.getBehaviors().get_Item(0)
    path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0.4, 0.1)])
    motion.getPath().get_Item(1).setPoints(path_points)

    presentation.save("motion-endpoint.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

`motion-endpoint.pptx` の直線は (0.4, 0.1) で終了し、元のファイルは変更されません。

### **セグメントの置き換え**

[insert](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/#insert) と [removeAt](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/#removeAt) を使用して `motion.pptx` の直線を置き換えます。挿入により古い直線はインデックス 2 にシフトします。

これは既存座標を編集するのではなく、コマンド オブジェクト自体を置き換える例です。挿入後、コレクションは開始コマンド、新しい直線、古い直線、終了コマンドの順に一時的に保持されます。インデックス 2 を削除すると古い直線が除かれ、新しいルートが残ります。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import MotionCommandPathType, MotionPathPointsType, Presentation, SaveFormat

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation("motion.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)
    motion = effect.getBehaviors().get_Item(0)

    path = motion.getPath()
    path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0.2, 0.1)])
    path.insert(1, MotionCommandPathType.LineTo, path_points, MotionPathPointsType.Corner, False)
    path.removeAt(2)

    presentation.save("motion-edited.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

保存されたパスは依然として 3 つのコマンドを持ち、新しい直線は (0.2, 0.1) で終わり、終了コマンドが最後に配置されています。

## **既存動作の変更と検証**

動作のインデックスが不明な場合はタイプで選択します。この例は `rotation.pptx` を開き、[RotationEffect](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/) を検出し、角度を変更し、再オープン後に保存された値を確認します。

タイプチェックにより、回転でない動作はループでスキップされます。2 回目のロードは保存されたファイルを別のプレゼンテーション オブジェクトに読み込み、比較はメモリ上の値ではなく永続化されたデータを検証します。この例は効果がメイン シーケンスの先頭にあることを前提としていますが、タイプで動作を選択しても任意のプレゼンテーションで正しい効果を特定できるとは限りません。

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RotationEffect, SaveFormat

presentation = Presentation("rotation.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)

    for behavior in effect.getBehaviors():
        if isinstance(behavior, RotationEffect):
            rotation = behavior
            rotation.setBy(180)

    presentation.save("rotation-edited.pptx", SaveFormat.Pptx)

    reopened = Presentation("rotation-edited.pptx")
    try:
        saved_effect = reopened.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)

        for behavior in saved_effect.getBehaviors():
            if isinstance(behavior, RotationEffect):
                rotation = behavior
                print(f"Rotation preserved: {abs(rotation.getBy() - 180) < 0.001}")
    finally:
        reopened.dispose()
finally:
    presentation.dispose()
```

出力は `Rotation preserved: True` です。同様のタイプチェック パターンを他の動作にも適用してください。完全な保存チェックには、対象形状、効果、動作種別と順序、タイミング、パスコマンドを比較し、浮動小数点値には数値許容誤差を使用します。アニメーション構成が不明なプレゼンテーションについては、[Read Shape Animations](/slides/ja/python-java/shape-animation/#read-shape-animations) を参照し、メイン およびインタラクティブ シーケンスの走査方法を確認してください。

## **動作の順序、プリセット、再生**

[BehaviorCollection](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/) の順序は効果の操作の格納順序です。これは自動的に前の動作の完了を待つプレイリストではありません。スケジューリングはタイミングと囲む効果が決定します。動作は重複可能で、同一プロパティに対する操作は [getAdditive](https://reference.aspose.com/slides/python-java/aspose.slides/behavior/#getAdditive) や [getAccumulate](https://reference.aspose.com/slides/python-java/aspose.slides/behavior/#getAccumulate) を通じて相互作用することがあります。コレクションの並び替えだけで “移動 → 回転” を実現しようとしないでください。明示的なタイミング設定または [Shape Animation](/slides/ja/python-java/shape-animation/) で説明されているように別々の効果を使用してください。

効果の [getType](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getType) と [getSubtype](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getSubtype) はプリセットを記述しますが、編集された動作ツリーの完全な記述ではありません。カスタム 動作を行う前にプリセットとサブタイプを選択してください。プリセットを変更するとコレクションが再構築され、カスタム操作が失われる可能性があります。たとえば、カスタム化した Spin 効果を Fade に変更すると、回転動作がセットやフィルタ 動作に置き換わります。プリセットやサブタイプを変更した後はコレクションを再度検査してください。プリセットの動作をクリアすると、プリセットが必要とする可視化や初期化操作も削除されることがあります。例では意図的に可視形状を使用し、動作を置き換えているため、すべてのプリセット実装を再構築しているわけではありません。

## **形式の互換性**

保存された動作ツリーがすべてのビューアやエクスポート レンダラで同一の再生を保証するわけではありません。保存データとレンダリング結果を個別に確認してください。

| 形式または出力 | 確認項目 |
| --- | --- |
| PPTX | 例の主要形式として使用します。再オープンして編集可能な動作ツリーを確認し、目的の PowerPoint バージョンで再生をチェックしてください。 |
| PPT | レガシーのバイナリ形式は PPTX と異なる動作をすることがあります。別途保存・再オープンサイクルと再生をテストし、PPTX の成功だけですべての組み合わせがサポートされると推測しないでください。 |
| PDF、PNG、JPEG などの静的スライド画像 | 静的なスライド表現であり、再生可能な動作タイムラインや最終フレームを保証しません。 |
| [HTML5](/slides/ja/python-java/export-to-html5/) | エクスポート オプションでシェイプ アニメーションを有効にすると、サポートされるアニメーションを再生できます。ブラウザでカスタム組み合わせをテストしてください。 |
| [Animated GIF](/slides/ja/python-java/convert-powerpoint-to-animated-gif/) | レンダリングされたフレームを格納しますが、編集可能な動作やクリック トリガーは含まれません。実際のレンダリングされた動きを確認してください。 |
| [Video](/slides/ja/python-java/convert-powerpoint-to-video/) | アニメーションフレームをレンダリングし、動画としてエンコードします。サポートはレンダラの [supported animations and effects](/slides/ja/python-java/convert-powerpoint-to-video/#supported-animations-and-effects) に限定され、コマンドやインタラクティブ イベントは編集可能なタイムラインにはなりません。 |

## **FAQ**

**効果に自分で動作を追加する前に動作がすでに含まれているのはなぜですか？**

事前定義された効果を作成すると、その基になる操作が自動的に生成されることがあります。拡張するか置き換えるかを決める前にまず確認してください。

**動作を先頭に移動すれば最初に再生されますか？**

必ずしもそうではありません。コレクション順序はタイミングの代替ではありません。遅延、期間、および同一プロパティ上の操作間の相互作用を確認してください。

**終了コマンドにポイントがないのはなぜですか？**

パスの終了を示すもので、座標は不要です。ファイルからパスを読み取る際に null のポイント配列があるかどうかを確認してください。

**ラウンドトリップが成功すれば再生も保証されますか？**

いいえ。再オープンはプロパティの保持を確認しますが、スライドショー プレイヤーやアニメーション エクスポートでの実際の再生を別途テストする必要があります。