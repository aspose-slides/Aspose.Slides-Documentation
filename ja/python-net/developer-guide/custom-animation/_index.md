---
title: Python でカスタム アニメーション ビヘイビアを作成および変更
linktitle: カスタム アニメーション
type: docs
weight: 151
url: /ja/python-net/custom-animation/
keywords:
- カスタム アニメーション
- アニメーション ビヘイビア
- モーション パス
- PowerPoint
- プレゼンテーション
- Python
- Aspose.Slides
description: "Aspose.Slides for Python (.NET 経由) を使用して、PowerPoint プレゼンテーションのカスタム アニメーション ビヘイビアと編集可能なモーション パスを作成、検査、変更します。"
---
## **概要**

カスタム アニメーション ビヘイビアを使用すると、色の変更、シェイプの回転、編集可能なモーション パスの追従など、アニメーション効果内の個々の操作を制御できます。このガイドでは、ビヘイビアの作成と組み合わせ、タイミングの設定、既存のアニメーションの検査と変更、そしてプレゼンテーションの保存と再オープン後もプロパティが維持されることを確認する方法を示します。

For predefined effects and click triggers, see [シェイプ アニメーション](/slides/ja/python-net/shape-animation/).

## **アニメーション モデルを理解する**

アニメーションは **Timeline → Sequence → Effect → Behaviors** の順に構成されます:

- スライドの[timeline](https://reference.aspose.com/slides/python-net/aspose.slides/baseslide/timeline/)は、メイン シーケンスとインタラクティブ シーケンスを含みます。
- [Sequence](https://reference.aspose.com/slides/python-net/aspose.slides.animation/sequence/)はエフェクトを含み、異なるシェイプを対象にすることがあります。
- [Effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/)は対象シェイプ、プリセット、サブタイプ、エフェクトのタイミングを識別します。
- [Effect.behaviors](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/behaviors/)はエフェクトを実装する操作（色の変更、移動、回転、プロパティの設定など）を含みます。

## **個別ビヘイビアの作成**

[Sequence.add_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/sequence/add_effect/) を呼び出してエフェクトを作成し、その [behaviors](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/behaviors/) コレクションにアクセスします。プリセットはこのコレクションを自動的に埋めることができます。プリセットを拡張する場合はその操作を保持し、意図的に置き換える場合は [clear](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/clear/) を使用します。

[BehaviorFactory](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/) は以下に示す 8 種類のビヘイビアを作成します。モーションに関する内容は [モーション パスの作成](#モーション-パスの作成) を参照してください。各作成例は完全なプログラムです。後の編集例では使用する出力ファイルを明示します。

### **回転**

[create_rotation_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_rotation_effect/) を使用して回転を作成します。[by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/by/) は度数での相対角度を指定し、[from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/from_/) と [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/to/) は終点を指定します。

例では Spin エフェクトから開始し、プリセット操作を 1 つの回転ビヘイビアに置き換え、継続時間を 2 秒に設定します。90 度の相対角度はシェイプの開始向きからの 1/4 回転を表すため、明示的な開始角度は不要です。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.SPIN, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    rotation = factory.create_rotation_effect()
    rotation.by = 90
    rotation.timing.duration = 2

    effect.behaviors.add(rotation)

    presentation.save("rotation.pptx", slides.export.SaveFormat.PPTX)
```

`rotation.pptx` には 1 つのシェイプと 1 つの回転ビヘイビアが含まれます。以下のコレクション、タイミング、回転編集例はこのファイルを使用します。

### **スケール**

[create_scale_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_scale_effect/) を X/Y パーセンテージで使用します。[from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/from_/) と [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/to/) は開始サイズと終了サイズを記述し、[by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/by/) は相対変化を記述します。ここで 100 は元のサイズを意味します。

例では 2 秒間で両方の次元を 100% から 125% に拡大します。水平と垂直のパーセンテージを等しくするとシェイプの比例が保たれ、異なるパーセンテージにすると一方の次元がより伸びます。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.GROW_SHRINK, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    scale = factory.create_scale_effect()
    scale.from_ = slides.PointF(100, 100)
    scale.to = slides.PointF(125, 125)
    scale.timing.duration = 2

    effect.behaviors.add(scale)

    presentation.save("scale.pptx", slides.export.SaveFormat.PPTX)
```

### **色**

[ColorEffect.color_space](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/color_space/) で [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/from_/) と [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/to/) の塗りつぶし色間の補間方法を選択します。[ColorSpace.RGB](https://reference.aspose.com/slides/python-net/aspose.slides.animation/colorspace/) は赤・緑・青チャンネルを補間し、HSL は色相・彩度・明度を使用します。HSL の場合、[ColorEffect.direction](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/direction/) で色相ホイール上の [clockwise or counterclockwise](https://reference.aspose.com/slides/python-net/aspose.slides.animation/colordirection/) の経路を選択します。どちらの方向もシェイプは位置を保持したまま開始色から終了色へ再生されます。

例では [create_color_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_color_effect/) を使用し、3 つの矩形の塗りを赤から青へアニメーションさせます。全て同時に開始し、6 秒間実行されます。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    factory = slides.animation.BehaviorFactory()

    settings = [
        ("RGB", slides.animation.ColorSpace.RGB, slides.animation.ColorDirection.CLOCKWISE),
        ("HSL clockwise", slides.animation.ColorSpace.HSL, slides.animation.ColorDirection.CLOCKWISE),
        ("HSL counterclockwise", slides.animation.ColorSpace.HSL, slides.animation.ColorDirection.COUNTER_CLOCKWISE),
    ]

    x = 30
    for label, space, direction in settings:
        shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, x, 190, 210, 120)
        shape.add_text_frame(label)
        shape.fill_format.fill_type = slides.FillType.SOLID
        shape.fill_format.solid_fill_color.color = slides.Color.red

        effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.CHANGE_FILL_COLOR, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.WITH_PREVIOUS)
        effect.behaviors.clear()

        color = factory.create_color_effect()
        color.properties.add(slides.animation.BehaviorProperty.fill_color.value)
        color.from_.color = slides.Color.red
        color.to.color = slides.Color.blue
        color.color_space = space
        color.direction = direction
        color.timing.duration = 6
        effect.behaviors.add(color)

        x += 225

    presentation.save("color-spaces.pptx", slides.export.SaveFormat.PPTX)
```

`color-spaces.pptx` を PowerPoint で開き **F5** キーでスライドショーを開始します。遷移途中の塗りの様子を確認してください。RGB 矩形は濃い紫を経由し、時計回り HSL 矩形は緑を、反時計回り HSL 矩形は明るいマゼンタを通ります。

![赤から青へ変化する 3 つの矩形（それぞれ暗い紫、緑、マゼンタ）。](color-spaces.gif)

### **フィルター**

[create_filter_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_filter_effect/) を使用してワイプを選択します。[type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/type/)、[subtype](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/subtype/)、[reveal](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/reveal/) がフィルター、方向、表示/非表示を指定します。

この例では右方向サブタイプを使用した 2 秒のワイプでシェイプを表示します。フィルター設定はエフェクト内のビヘイビアに属するため、プリセットの元の操作を削除した後に構成します。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.WIPE, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    filter_behavior = factory.create_filter_effect()
    filter_behavior.type = slides.animation.FilterEffectType.WIPE
    filter_behavior.subtype = slides.animation.FilterEffectSubtype.RIGHT
    filter_behavior.reveal = slides.animation.FilterEffectRevealType.IN
    filter_behavior.timing.duration = 2

    effect.behaviors.add(filter_behavior)

    presentation.save("filter.pptx", slides.export.SaveFormat.PPTX)
```

### **プロパティ**

[create_property_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_property_effect/) を使用して不透明度をアニメーションさせます。[from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/from_/)、[to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/to/)、[by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/by/) は文字列で、[value_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/value_type/) と [calc_mode](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/calc_mode/) によって解釈されます。3 つすべてを同時に設定するのではなく、終点または相対オフセットを選択してください。

ここでは属性として不透明度を選び、数値文字列で 25% 不透明度から完全不透明度への変化を表します。線形補間により値間が徐々に変化します。別属性に適用する場合は、その属性に合わせた値タイプと終点を選択してください。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.FADE, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    property_behavior = factory.create_property_effect()
    property_behavior.properties.add(slides.animation.BehaviorProperty.style_opacity.value)
    property_behavior.value_type = slides.animation.PropertyValueType.NUMBER
    property_behavior.calc_mode = slides.animation.PropertyCalcModeType.LINEAR
    property_behavior.from_ = "0.25"
    property_behavior.to = "1"
    property_behavior.timing.duration = 2

    effect.behaviors.add(property_behavior)

    presentation.save("property.pptx", slides.export.SaveFormat.PPTX)
```

### **セット**

[create_set_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_set_effect/) を使用して [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/seteffect/to/) により可視性を割り当てます。セットビヘイビアは終点間を補間しません。

例では可視性属性を選択し、ビヘイビア実行時に文字列 `visible` を割り当てます。最小プレゼンテーションでは矩形はすでに表示されているため、単独では明確な視覚変化は生じません。この操作は、シェイプの表示/非表示を制御する他の効果と組み合わせる際に有用です。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.APPEAR, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    set_behavior = factory.create_set_effect()
    set_behavior.properties.add(slides.animation.BehaviorProperty.style_visibility.value)
    set_behavior.to = "visible"

    effect.behaviors.add(set_behavior)

    presentation.save("set.pptx", slides.export.SaveFormat.PPTX)
```

### **コマンド**

[create_command_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_command_effect/) を使用し、[type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/type/)、[command_string](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/command_string/)、[shape_target](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/shape_target/) を構成します。作業ディレクトリに `sample.wav` という名前の WAV 録音を配置してください。この例では [add_audio_frame_embedded](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_audio_frame_embedded/) で埋め込み、再生コマンドをオーディオフレームに付与します。

オーディオフレームはエフェクトの対象でもあり、コマンドの対象でもあります。これにより再生要求が埋め込み録音に結び付けられ、コマンド文字列だけではどのメディアオブジェクトを制御するかが特定できません。エフェクトはスライドショー中のクリックで開始するように構成します。

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    with open("sample.wav", "rb") as audio_stream:
        audio_frame = slide.shapes.add_audio_frame_embedded(100, 100, 40, 40, audio_stream)

    effect = slide.timeline.main_sequence.add_effect(audio_frame, slides.animation.EffectType.MEDIA_PLAY, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    command = factory.create_command_effect()
    command.type = slides.animation.CommandEffectType.CALL
    command.command_string = "play"
    command.shape_target = audio_frame

    effect.behaviors.add(command)

    presentation.save("command.pptx", slides.export.SaveFormat.PPTX)
```

保存すると `command.pptx` にコマンドが保存されますが、録音は再生されません。再生にはコマンドとメディア対象をサポートするスライドショー プレーヤーが必要です。

## **ビヘイビア コレクションの管理**

[BehaviorCollection](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/) は [add](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/add/)、[insert](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/insert/)、[remove](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/remove/)、[remove_at](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/remove_at/) をサポートします。この例では `rotation.pptx` を開き、拡大縮小を追加し、回転の前に移動し、回転を削除します。同じオブジェクトを削除して再挿入するとコピーは作成されず位置だけが変更されます。

編集の順序はコレクションを回転‑拡大縮小から拡大縮小‑回転、そして拡大縮小のみに変化させます。インデックスは現在のコレクションを指すため、削除は再配置後の回転の新インデックスを使用します。最終列挙で保存されるビヘイビアが確認できます。

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("rotation.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]
    behaviors = effect.behaviors

    factory = slides.animation.BehaviorFactory()
    scale = factory.create_scale_effect()
    scale.to = draw.PointF(125, 125)
    scale.timing.duration = 2

    behaviors.add(scale)
    behaviors.remove(scale)
    behaviors.insert(0, scale)
    behaviors.remove_at(1)

    for behavior in behaviors:
        print(type(behavior).__name__)

    presentation.save("collection-edited.pptx", slides.export.SaveFormat.PPTX)
```

出力は `ScaleEffect` だけで、拡大縮小のみが残ります。コレクションの順序自体はビヘイビアを順番に再生させるスケジュールにはなりません。すべての操作を置き換えるときだけコレクションをクリアしてください。

## **ビヘイビア タイミングの設定**

[Behavior.timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/timing/) は [Effect.timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/timing/) とは独立して [Timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/) を公開します。エフェクトのタイミングはエフェクト全体のスケジュールを決め、ビヘイビアのタイミングはその内部の操作を記述します。

### **期間、遅延、繰り返し、加速の設定**

`rotation.pptx` を開き、[duration](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/duration/) と [trigger_delay_time](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/trigger_delay_time/) を秒単位で設定し、[repeat_count](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_count/) を構成します。[accelerate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/accelerate/) と [decelerate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/decelerate/) は期間の分数で、合計は最大 1 にしてください。

入力ファイルは回転例で作成したものです。最初のビヘイビアが回転であることが分かっています。この例ではそのビヘイビアのタイミングだけを変更し、90 度の角度はそのままです。角度とタイミングを分離しておくと、アニメーションの再構築なしに速度調整が容易になります。

```python
import aspose.slides as slides

with slides.Presentation("rotation.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]

    rotation = effect.behaviors[0]
    rotation.timing.duration = 2
    rotation.timing.trigger_delay_time = 0.5
    rotation.timing.repeat_count = 3
    rotation.timing.accelerate = 0.2
    rotation.timing.decelerate = 0.2

    presentation.save("timing.pptx", slides.export.SaveFormat.PPTX)
```

ビヘイビアは 2 秒の期間、0.5 秒の遅延、繰り返し回数 3 を使用します。期間の最初と最後の 20% が加速と減速に使われます。

他の繰り返しポリシーには [repeat_duration](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_duration/)、[repeat_until_end_slide](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_until_end_slide/)、[repeat_until_next_click](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_until_next_click/) があり、すべてを同時に有効にせず 1 つを選択してください。[auto_reverse](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/auto_reverse/) は前方再生の後に逆再生します。加速と減速は連続的な変化に適用され、離散的な割り当てやコマンドには適用されません。

## **モーション パスの作成**

[create_motion_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_motion_effect/) を使用してモーションを作成します。[from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/from_/)、[to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/to/)、[by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/by/) はパーセンテージベースの座標またはオフセットを記述します。編集可能な経路が必要な場合は [MotionPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/) を作成し、[MotionEffect.path](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/path/) に割り当てます。[MotionPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/) はパスコマンドを格納します。

[MotionCommandPathType](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncommandpathtype/) が操作を選択します:

| コマンド | ポイント数 | 意味 |
| --- | --- | --- |
| MOVE_TO | 1 | 開始位置を設定します。 |
| LINE_TO | 1 | 直線セグメントを終点まで移動します。 |
| CURVE_TO | 3 | 2 つの制御点と終点で定義された三次ベジェ曲線に従います。 |
| CLOSE_LOOP | なし | 開始位置に戻ります。 |
| END | なし | パスを終了します。 |

[MotionPathPointsType](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpathpointstype/) はコーナー点やスムーズ点などの点編集特性を記述しますが、コマンドタイプの代替にはなりません。下の曲線例では曲線点タイプを、直線セグメントではコーナー点タイプを使用してください。

パス座標はスライド寸法に正規化されます。X の 0.25 はスライド幅の 1/4 を表し、0.25 ポイントではありません。Y は下方向が正です。絶対コマンドはパス座標系で位置を指定し、相対コマンドは現在位置からのオフセットを指定します。これは [origin](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/origin/)（パスの基準フレーム）や [path_edit_mode](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/path_edit_mode/)（シェイプ移動時のパス挙動）とは別です。

### **直線パスの作成**

[MotionPath.add](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/add/) はコマンドタイプ、ポイント、点タイプ、相対座標フラグを受け取ります。

開始コマンドで (0, 0) を設定し、線分は (0.25, 0) で終了します。これによりスライド幅の 1/4 の水平変位が得られます。終了コマンドには座標点がありません。パスを割り当てた後、モーションビヘイビアをエフェクトに追加すると、そのルートが矩形に接続されます。

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 160, 80)

    effect = slide.timeline.main_sequence.add_effect(shape, slides.animation.EffectType.PATH_RIGHT, slides.animation.EffectSubtype.NONE, slides.animation.EffectTriggerType.ON_CLICK)
    effect.behaviors.clear()

    factory = slides.animation.BehaviorFactory()
    motion = factory.create_motion_effect()
    motion.origin = slides.animation.MotionOriginType.LAYOUT
    motion.timing.duration = 2

    path = slides.animation.MotionPath()
    path.add(slides.animation.MotionCommandPathType.MOVE_TO, [draw.PointF(0, 0)], slides.animation.MotionPathPointsType.AUTO, False)
    path.add(slides.animation.MotionCommandPathType.LINE_TO, [draw.PointF(0.25, 0)], slides.animation.MotionPathPointsType.CORNER, False)
    path.add(slides.animation.MotionCommandPathType.END, [], slides.animation.MotionPathPointsType.NONE, False)

    motion.path = path
    effect.behaviors.add(motion)

    presentation.save("motion.pptx", slides.export.SaveFormat.PPTX)
```

`motion.pptx` には 3 つのパスコマンドを持つ 1 つのモーションビヘイビアが含まれます。以下のファイル編集例はこの既知の構造を使用します。

### **絶対座標と相対座標の比較**

これら 2 つのパスオブジェクトは同じルートを表します。絶対コマンドは (0.3, 0.1) に終了し、相対コマンドは現在位置に (0.1, 0.1) を加えて (0.2, 0) から (0.3, 0.1) に到達します。

両方のパスは同じ位置から開始します。相対線の場合は現在位置に X と Y のオフセットを加えて終点を求め、絶対線の場合は終点を直接読み取ります。フラグだけを切り替えて座標変換しないと、別のルートになります。

```python
import aspose.pydrawing as draw
import aspose.slides as slides

absolute_path = slides.animation.MotionPath()
absolute_path.add(slides.animation.MotionCommandPathType.MOVE_TO, [draw.PointF(0.2, 0)], slides.animation.MotionPathPointsType.AUTO, False)
absolute_path.add(slides.animation.MotionCommandPathType.LINE_TO, [draw.PointF(0.3, 0.1)], slides.animation.MotionPathPointsType.CORNER, False)

relative_path = slides.animation.MotionPath()
relative_path.add(slides.animation.MotionCommandPathType.MOVE_TO, [draw.PointF(0.2, 0)], slides.animation.MotionPathPointsType.AUTO, False)
relative_path.add(slides.animation.MotionCommandPathType.LINE_TO, [draw.PointF(0.1, 0.1)], slides.animation.MotionPathPointsType.CORNER, True)
```

任意のパスをモーションビヘイビアに割り当ててプレゼンテーションで使用できます。最後の Boolean 引数はそのコマンドに対して相対座標を使用するかどうかを選択します。

<!-- visual-explanation:custom-animation:start -->
[![等価なルートは .2,0 から開始し .3,.1 で終了します。絶対エンドポイントまたは相対オフセット .1,.1 のいずれかを使用します。](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*Both path commands end at (0.3, 0.1). The absolute command specifies that endpoint; the relative command adds (0.1, 0.1) to the current position (0.2, 0). The diagrams show path-coordinate arithmetic, not measured slide pixels.*
<!-- visual-explanation:custom-animation:end -->

### **直線を曲線に置き換える**

`motion.pptx` を開き、直線コマンドを三次曲線に置き換えます。最初に 2 つの制御点を、次に終点を指定してください。

開始位置は前のコマンドで供給されます。最初の 2 点が曲線の形状を決め、3 番目が目的地です。コマンドタイプ、点編集タイプ、点配列を同時に更新すると、新しいジオメトリに合わせてセグメントが一貫します。

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]
    motion = effect.behaviors[0]

    path = motion.path
    path[1].command_type = slides.animation.MotionCommandPathType.CURVE_TO
    path[1].points_type = slides.animation.MotionPathPointsType.CURVE_SMOOTH
    path[1].points = [draw.PointF(0.1, 0), draw.PointF(0.2, 0.1), draw.PointF(0.3, 0.1)]

    presentation.save("curve.pptx", slides.export.SaveFormat.PPTX)
```

`curve.pptx` のパスは依然として 3 つのコマンドを持ちますが、中央コマンドが曲線を定義するようになりました。

## **保存されたパスの検査と編集**

各 [MotionCmdPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/) は [points](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/points/)、[command_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/command_type/)、[points_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/points_type/)、[is_relative](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/is_relative/) を公開します。以下の例は `motion.pptx` の既知の 3 コマンドパスを使用します。任意の入力では、編集前に対象エフェクトを特定し、コマンドタイプとポイント数を確認してください。

### **コマンドと座標の読み取り**

パスを変更せずに読み取ります。終了コマンドとクローズループコマンドはポイントを必要としないため、`None` のポイント配列を想定してください。

出力は各コマンドとその相対座標フラグをペアで示し、続いてポイントを列挙します。これにより、パスを編集する前にエンドポイントとオフセットを区別できます。曲線は 3 点を、直線は 1 点を一覧表示します。

```python
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]
    motion = effect.behaviors[0]

    for segment in motion.path:
        print(f"{segment.command_type}, relative: {segment.is_relative}")
        if segment.points is not None:
            for point in segment.points:
                print(f"X={point.x}, Y={point.y}")
```

一覧には開始点、(0.25, 0) に終わる絶対線、そして終了コマンドが含まれます。

### **エンドポイントの変更**

`motion.pptx` を開き、線分のポイント配列を置き換えてエンドポイントを移動します。

入力ファイルではインデックス 0 が開始コマンド、インデックス 1 が線分です。線分の単一ポイントを置き換えると、コマンドタイプ、タイミング、コレクション内の位置は変わらず、目的地だけが変更されます。絶対座標を使用しているため、新しいペアは位置を指定します。

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]

    motion = effect.behaviors[0]
    motion.path[1].points = [draw.PointF(0.4, 0.1)]

    presentation.save("motion-endpoint.pptx", slides.export.SaveFormat.PPTX)
```

`motion-endpoint.pptx` の線分は (0.4, 0.1) で終了し、元のファイルは変更されていません。

### **セグメントの置き換え**

[insert](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/insert/) と [remove_at](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/remove_at/) を使用して `motion.pptx` の線分を置き換えます。挿入により古い線分はインデックス 2 にシフトします。

このデモは既存座標を編集するのではなく、コマンドオブジェクト自体を置き換える方法を示します。挿入後、コレクションは一時的に開始コマンド、新しい線分、古い線分、終了コマンドの順になります。インデックス 2 を削除すると古い線分が除去され、新しいルートが残ります。

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]
    motion = effect.behaviors[0]

    path = motion.path
    path.insert(1, slides.animation.MotionCommandPathType.LINE_TO, [draw.PointF(0.2, 0.1)], slides.animation.MotionPathPointsType.CORNER, False)
    path.remove_at(2)

    presentation.save("motion-edited.pptx", slides.export.SaveFormat.PPTX)
```

保存されたパスは依然として 3 つのコマンドを持ち、新しい線分は (0.2, 0.1) で終了し、最後に終了コマンドが続きます。

## **既存ビヘイビアの変更と検証**

ビヘイビアのインデックスが不明な場合はタイプで選択します。この例では `rotation.pptx` を開き、[RotationEffect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/) を見つけて角度を変更し、再オープン後に保存された値を確認します。

タイプチェックにより、回転でないビヘイビアはループでスキップされます。2 回目のロードは別のプレゼンテーション オブジェクトに保存ファイルを読み込むため、比較はメモリ上の値ではなく永続化されたデータを対象にします。この例はメインシーケンスの最初のエフェクトが既知であることを前提としています。任意のプレゼンテーションで正しくビヘイビアを特定するには、タイプ選択パターンを他のビヘイビアにも適用してください。

```python
import aspose.slides as slides

with slides.Presentation("rotation.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]

    for behavior in effect.behaviors:
        if isinstance(behavior, slides.animation.RotationEffect):
            behavior.by = 180

    presentation.save("rotation-edited.pptx", slides.export.SaveFormat.PPTX)

with slides.Presentation("rotation-edited.pptx") as reopened:
    saved_effect = reopened.slides[0].timeline.main_sequence[0]

    for behavior in saved_effect.behaviors:
        if isinstance(behavior, slides.animation.RotationEffect):
            print(f"Rotation preserved: {abs(behavior.by - 180) < 0.001}")
```

出力は `Rotation preserved: True` です。同様のタイプチェック パターンを他のビヘイビアにも適用してください。完全な保存確認には、対象シェイプ、エフェクト、ビヘイビアのタイプと順序、タイミング、パスコマンドを比較し、浮動小数点値には数値許容誤差を使用します。アニメーション配置が不明なプレゼンテーションについては、[シェイプ アニメーション](/slides/ja/python-net/shape-animation/#read-shape-animations) のガイドでメインとインタラクティブシーケンスの走査方法をご参照ください。

## **ビヘイビアの順序、プリセット、再生**

[BehaviorCollection](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/) の順序はエフェクトの操作の保存順序です。これは前のビヘイビアを自動的に待機させるプレイリストではありません。スケジューリングはタイミングとエフェクト全体が決定します。ビヘイビアは重複可能で、同一プロパティへの操作は [additive](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/additive/) と [accumulate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/accumulate/) によって相互作用することがあります。単にコレクションの並び替えだけで「移動 → 回転」を実現しようとしないでください。明示的なタイミング設定または別々のエフェクトを使用してください（[シェイプ アニメーション](/slides/ja/python-net/shape-animation/) を参照）。

エフェクトの [type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/type/) と [subtype](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/subtype/) はプリセットを示しますが、編集されたビヘイビア ツリーの完全な記述ではありません。ビヘイビアをカスタマイズする前にプリセットとサブタイプを選択してください。プリセットを変更するとコレクションが再構築されカスタム操作が失われることがあります。たとえば、カスタム Spin エフェクトを Fade に変更すると、回転ビヘイビアがセットやフィルタのビヘイビアに置き換えられます。プリセットやサブタイプを変更した後はコレクションを再度検査してください。プリセットの可視化や初期化操作を削除すると、プリセットが必要とする動作が失われることがあります。例では可視シェイプを使用しビヘイビアを置き換えているため、プリセット全体の実装を再構築してはいません。

## **フォーマット互換性**

保持されたビヘイビア ツリーはすべてのビューアやエクスポート レンダラで同一の再生を保証しません。保存データとレンダリング結果は別々に確認してください。

| フォーマットまたは出力 | 確認項目 |
| --- | --- |
| PPTX | これらの例の主要フォーマットとして使用します。再オープンして編集可能なビヘイビア ツリーを確認し、対象の PowerPoint バージョンで再生をチェックします。 |
| PPT | レガシー バイナリ形式は PPTX と異なる場合があります。別途保存‑再オープンサイクルと再生をテストし、PPTX の成功出力だけで全組み合わせのサポートを推測しないでください。 |
| PDF、PNG、JPEG、その他の静的スライド画像 | 静的なスライド表現であり、再生可能なビヘイビア タイムラインや最終アニメーション フレームの保証はありません。 |
| [HTML5](/slides/ja/python-net/export-to-html5/) | エクスポートオプションでシェイプ アニメーションを有効にすると、サポートされたアニメーションを再生できます。ブラウザでカスタム組み合わせをテストしてください。 |
| [アニメーション GIF](/slides/ja/python-net/convert-powerpoint-to-animated-gif/) | レンダリングされたフレームを格納し、編集可能なビヘイビアやクリックでのインタラクションは含みません。実際のレンダリングされた動きを確認してください。 |
| [ビデオ](/slides/ja/python-net/convert-powerpoint-to-video/) | アニメーション フレームをレンダリングし、ビデオとしてエンコードします。サポートはレンダラの [supported animations and effects](/slides/ja/python-net/convert-powerpoint-to-video/#supported-animations-and-effects) に限定され、コマンドやインタラクティブ イベントは編集可能なタイムラインにはなりません。 |

## **よくある質問**

**なぜエフェクトにビヘイビアが追加される前に含まれているのですか？**

事前定義されたエフェクトを作成すると、その基盤となる操作が自動的に生成されることがあります。ビヘイビアを拡張するか置き換えるかを決める前に、まずこれらを検査してください。

**ビヘイビアを先頭に移動すると最初に再生されますか？**

必ずしもそうではありません。コレクション順序はタイミングの代替にはなりません。遅延、期間、同一プロパティへの操作間の相互作用を確認してください。

**なぜ終了コマンドにポイントがないのですか？**

終了コマンドはパスの終端を示すだけで座標は不要です。ファイルからパスを読み取る際は `None` のポイント配列を想定してください。

**成功したラウンドトリップだけで再生を確認できますか？**

いいえ。再オープンはプロパティの保持を確認しますが、スライドショー プレーヤーやアニメーション エクスポートで実際に視覚的に再生されるかは別途テストが必要です。