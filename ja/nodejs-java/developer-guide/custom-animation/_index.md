---
title: JavaScriptでカスタム アニメーション 動作を作成および修正
linktitle: カスタム アニメーション
type: docs
weight: 151
url: /ja/nodejs-java/custom-animation/
keywords:
- カスタム アニメーション
- アニメーション 動作
- モーション パス
- PowerPoint
- プレゼンテーション
- Node.js
- JavaScript
- Aspose.Slides
description: "Aspose.Slides for Node.js via Java を使用して、PowerPoint プレゼンテーション内のカスタム アニメーション 動作と編集可能なモーション パスを作成、検査、修正します。"
---
## **概要**

カスタム アニメーション 動作により、色の変更、図形の回転、編集可能なモーション パスの追従など、アニメーション効果内の個々の操作を制御できます。このガイドでは、動作の作成と結合、タイミングの設定、既存のアニメーションの検査と修正、そしてプレゼンテーションの保存と再オープン後にもプロパティが保持されていることの確認方法を示します。

事前定義されたエフェクトやクリック トリガーについては、[シェイプ アニメーション](/slides/ja/nodejs-java/shape-animation/) を参照してください。

## **アニメーション モデルの理解**

アニメーションは **Timeline → Sequence → Effect → Behaviors** の構造で編成されます:

- [getTimeline](https://reference.aspose.com/slides/nodejs-java/aspose.slides/baseslide/#getTimeline) メソッドはスライド タイムラインを返し、メイン シーケンスとインタラクティブ シーケンスを含みます。
- [Sequence](https://reference.aspose.com/slides/nodejs-java/aspose.slides/sequence/) はエフェクトを含み、異なるシェイプを対象にすることがあります。
- [Effect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/) は対象シェイプ、プリセット、サブタイプ、エフェクトのタイミングを識別します。
- [Effect.getBehaviors](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getBehaviors) が返すコレクションには、エフェクトを実装する操作が含まれます：色の変更、移動、回転、プロパティの設定、など。

## **個別の動作の作成**

[Sequence.addEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/sequence/#addEffect) を呼び出してエフェクトを作成し、[getBehaviors](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getBehaviors) コレクションにアクセスします。プリセットはこのコレクションを自動的に設定できます。プリセットを拡張する場合はその操作を保持し、意図的に置き換える場合は [clear](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#clear) を使用します。

[BehaviorFactory](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/) は以下に示す 8 つの動作タイプを作成します。モーションは [モーション パスの構築](#build-a-motion-path) で取り上げられています。各スニペットにはモジュールのインポートが含まれ、`aspose.slides.via.java` と `java` パッケージがインストールされていれば Node.js スクリプトとして実行できます。出力を読む例より先にファイル作成例を実行してください。後続の編集例では使用する出力ファイルを示しています。

### **回転**

[createRotationEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createRotationEffect) を使用して回転を作成します。[getBy](https://reference.aspose.com/slides/nodejs-java/aspose.slides/rotationeffect/#getBy) は相対角度（度）を指定し、[getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/rotationeffect/#getFrom) と [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/rotationeffect/#getTo) はエンドポイントを指定します。

この例は Spin エフェクトで開始し、プリセットの操作を 1 つの回転動作に置き換え、継続時間を 2 秒に設定します。90 度の相対角度はシェイプの開始向きから 1/4 回転を表すため、明示的な開始角度は不要です。

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.Spin, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const rotation = factory.createRotationEffect();
    rotation.setBy(90);
    rotation.getTiming().setDuration(2);

    effect.getBehaviors().add(rotation);

    presentation.save("rotation.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`rotation.pptx` には 1 つのシェイプと 1 つの回転動作が含まれます。以下のコレクション、タイミング、回転編集例はこのファイルを使用します。

### **拡大縮小**

[createScaleEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createScaleEffect) を X/Y パーセントで使用します。[getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/scaleeffect/#getFrom) と [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/scaleeffect/#getTo) は開始サイズと終了サイズを表し、[getBy](https://reference.aspose.com/slides/nodejs-java/aspose.slides/scaleeffect/#getBy) は相対変化を表します。ここで 100 は元のサイズです。

この例は両方の次元を 100% から 125% に 2 秒間で拡大します。水平・垂直のパーセンテージを同じにするとシェイプの比率が保たれ、異なるパーセンテージにすると一方の次元がより伸びます。

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.GrowShrink, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const scale = factory.createScaleEffect();
    scale.setFrom(java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(100), java.newFloat(100)));
    scale.setTo(java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(125), java.newFloat(125)));
    scale.getTiming().setDuration(2);

    effect.getBehaviors().add(scale);

    presentation.save("scale.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **カラー**

[ColorEffect.setColorSpace](https://reference.aspose.com/slides/nodejs-java/aspose.slides/coloreffect/#setColorSpace) で [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/coloreffect/#getFrom) と [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/coloreffect/#getTo) の塗りつぶしカラー間の補間方法を選択します。[ColorSpace.RGB](https://reference.aspose.com/slides/nodejs-java/aspose.slides/colorspace/#RGB) は赤・緑・青チャネルを補間し、HSL は色相・彩度・明度を使用します。HSL の場合、[ColorEffect.setDirection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/coloreffect/#setDirection) で色相輪上の [clockwise or counterclockwise](https://reference.aspose.com/slides/nodejs-java/aspose.slides/colordirection/) の経路を選びます。どちらの方向もシェイプはその場に留まり、開始色から終了色へ再生します。

この例は [createColorEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createColorEffect) を使って 3 つの長方形の塗りを赤から青へアニメーションします。すべて同時に開始し、6 秒間再生します。

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const factory = new aspose.slides.BehaviorFactory();

    const red = java.getStaticFieldValue("java.awt.Color", "RED");
    const blue = java.getStaticFieldValue("java.awt.Color", "BLUE");
    const labels = ["RGB", "HSL clockwise", "HSL counterclockwise"];
    const spaces = [aspose.slides.ColorSpace.RGB, aspose.slides.ColorSpace.HSL, aspose.slides.ColorSpace.HSL];
    const directions = [aspose.slides.ColorDirection.Clockwise, aspose.slides.ColorDirection.Clockwise, aspose.slides.ColorDirection.CounterClockwise];

    let x = 30;
    for (let i = 0; i < labels.length; i++) {
        const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, x, 190, 210, 120);
        shape.addTextFrame(labels[i]);
        shape.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
        shape.getFillFormat().getSolidFillColor().setColor(red);

        const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.ChangeFillColor, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.WithPrevious);
        effect.getBehaviors().clear();

        const color = factory.createColorEffect();
        color.getProperties().add(aspose.slides.BehaviorProperty.getFillColor().getValue());
        color.getFrom().setColor(red);
        color.getTo().setColor(blue);
        color.setColorSpace(spaces[i]);
        color.setDirection(directions[i]);
        color.getTiming().setDuration(6);
        effect.getBehaviors().add(color);

        x += 225;
    }

    presentation.save("color-spaces.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`color-spaces.pptx` を PowerPoint で開き **F5** キーでスライドショーを開始してください。トランジション途中の塗りの様子を確認します。RGB 長方形は濃い紫を通り、時計回り HSL 長方形は緑を通り、反時計回り HSL 長方形は明るいマゼンタを通ります。

![Three rectangles changing from red to blue in PowerPoint through dark purple, green, and magenta respectively.](color-spaces.gif)

### **フィルタ**

[createFilterEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createFilterEffect) を使用してワイプを選択します。[getType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filtereffect/#getType)、[getSubtype](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filtereffect/#getSubtype)、[getReveal](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filtereffect/#getReveal) がフィルタ、方向、表示/非表示を指定します。

この例は右方向サブタイプでシェイプを表示する 2 秒のワイプを構成します。フィルタ設定はエフェクト内部の動作に属するため、プリセットの元の操作を除去した後に設定します。

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.Wipe, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const filter = factory.createFilterEffect();
    filter.setType(aspose.slides.FilterEffectType.Wipe);
    filter.setSubtype(aspose.slides.FilterEffectSubtype.Right);
    filter.setReveal(aspose.slides.FilterEffectRevealType.In);
    filter.getTiming().setDuration(2);

    effect.getBehaviors().add(filter);

    presentation.save("filter.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **プロパティ**

[createPropertyEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createPropertyEffect) を使用して不透明度をアニメーションします。[getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getFrom)、[getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getTo)、[getBy](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getBy) は文字列で、[getValueType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getValueType) と [getCalcMode](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getCalcMode) により解釈されます。3 つすべてを無差別に設定するのではなく、エンドポイントまたは相対オフセットを選択してください。

ここでは属性として不透明度を選び、数値文字列は 25% の不透明度から完全不透明へ変化させます。線形補間により徐々に変化します。この例を他の属性に適用する場合は、属性に適した値タイプとエンドポイント値を選択してください。

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.Fade, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const property = factory.createPropertyEffect();
    property.getProperties().add(aspose.slides.BehaviorProperty.getStyleOpacity().getValue());
    property.setValueType(aspose.slides.PropertyValueType.Number);
    property.setCalcMode(aspose.slides.PropertyCalcModeType.Linear);
    property.setFrom("0.25");
    property.setTo("1");
    property.getTiming().setDuration(2);

    effect.getBehaviors().add(property);

    presentation.save("property.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **設定**

[createSetEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createSetEffect) を使用して [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/seteffect/#getTo) により可視性を設定します。設定動作はエンドポイント間を補間しません。

この例は可視性属性を選択し、動作実行時に文字列 `visible` を割り当てます。最小限のプレゼンテーションで矩形はすでに可視のため、単体では顕著な視覚変化はありません。より大きなエフェクトの一部として、シェイプの非表示/表示タイミングを制御する際に有用です。

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.Appear, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const set = factory.createSetEffect();
    set.getProperties().add(aspose.slides.BehaviorProperty.getStyleVisibility().getValue());
    set.setTo("visible");

    effect.getBehaviors().add(set);

    presentation.save("set.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **コマンド**

[createCommandEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createCommandEffect) を使用し、[getType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/commandeffect/#getType)、[getCommandString](https://reference.aspose.com/slides/nodejs-java/aspose.slides/commandeffect/#getCommandString)、[getShapeTarget](https://reference.aspose.com/slides/nodejs-java/aspose.slides/commandeffect/#getShapeTarget) を構成します。作業ディレクトリに `sample.wav` という名前の WAV 録音を配置してください。この例は [addAudioFrameEmbedded](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addAudioFrameEmbedded) で埋め込み、再生コマンドをオーディオフレームに付与します。

オーディオフレームはエフェクトのターゲットでもありコマンドのターゲットでもあります。これにより再生要求が埋め込み録音に結び付けられ、単なるコマンド文字列だけではどのメディアオブジェクトを制御するかが特定できません。エフェクトはスライドショー中のクリックで開始するように構成されています。

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const audioStream = java.newInstanceSync("java.io.FileInputStream", "sample.wav");
    try {
        const audioFrame = slide.getShapes().addAudioFrameEmbedded(100, 100, 40, 40, audioStream);

        const effect = slide.getTimeline().getMainSequence().addEffect(audioFrame, aspose.slides.EffectType.MediaPlay, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
        effect.getBehaviors().clear();

        const factory = new aspose.slides.BehaviorFactory();
        const command = factory.createCommandEffect();
        command.setType(java.newByte(aspose.slides.CommandEffectType.Call));
        command.setCommandString("play");
        command.setShapeTarget(audioFrame);

        effect.getBehaviors().add(command);

        presentation.save("command.pptx", aspose.slides.SaveFormat.Pptx);
    } finally {
        audioStream.close();
    }
} finally {
    presentation.dispose();
}
```

保存するとコマンドは `command.pptx` に格納されますが、録音は再生されません。再生にはコマンドとメディア対象をサポートするスライドショー プレイヤーが必要です。

## **動作コレクションの管理**

[BehaviorCollection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/) は [add](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#add)、[insert](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#insert)、[remove](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#remove)、[removeAt](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#removeAt) をサポートします。この例は `rotation.pptx` を開き、スケールを追加し、回転の前に移動させ、回転を削除します。同一オブジェクトを削除して再挿入するとコピーは作成されず位置だけが変更されます。

編集の順序はコレクションを回転‑スケール → スケール‑回転 → スケール のみへと変化させます。インデックスは現在のコレクションを基準とするため、再配置後の回転の新しいインデックスが削除に使用されます。最終的な列挙で保存される動作が確認できます。

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("rotation.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    const behaviors = effect.getBehaviors();

    const factory = new aspose.slides.BehaviorFactory();
    const scale = factory.createScaleEffect();
    scale.setTo(java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(125), java.newFloat(125)));
    scale.getTiming().setDuration(2);

    behaviors.add(scale);

    behaviors.remove(scale);
    behaviors.insert(0, scale);
    behaviors.removeAt(1);

    for (let i = 0; i < behaviors.getCount(); i++) {
        const behavior = behaviors.get_Item(i);
        console.log(behavior.getClass().getSimpleName());
    }

    presentation.save("collection-edited.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

出力は `ScaleEffect` だけで、スケーリングのみが残ります。コレクションの順序だけでは動作を連続再生させるスケジューリングにはなりません。すべての操作を置き換える場合だけコレクションをクリアしてください。

## **動作タイミングの設定**

[Behavior.getTiming](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behavior/#getTiming) は [Timing](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/) を公開し、[Effect.getTiming](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getTiming) とは独立しています。エフェクトのタイミングはエフェクト全体をスケジュールし、動作のタイミングはその内部の操作を記述します。

### **期間、遅延、繰り返し、加速の設定**

`rotation.pptx` を開き、秒単位で期間 ([getDuration](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getDuration)) とトリガー遅延 ([getTriggerDelayTime](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getTriggerDelayTime)) を設定し、[setRepeatCount](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#setRepeatCount) で繰り返し回数を構成します。[getAccelerate](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getAccelerate) と [getDecelerate](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getDecelerate) は期間の分数で、合計が 1 以下になるようにします。

入力ファイルは回転例で作成したもので、最初の動作が回転であることが分かっています。この例はその動作のタイミングだけを変更し、90 度の角度はそのまま保持します。角度とタイミングを分離しておくと、アニメーションを再構築せずにペース調整が容易になります。

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("rotation.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    const rotation = effect.getBehaviors().get_Item(0);
    rotation.getTiming().setDuration(2);
    rotation.getTiming().setTriggerDelayTime(java.newFloat(0.5));
    rotation.getTiming().setRepeatCount(3);
    rotation.getTiming().setAccelerate(java.newFloat(0.2));
    rotation.getTiming().setDecelerate(java.newFloat(0.2));

    presentation.save("timing.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

この動作は 2 秒の期間、0.5 秒の遅延、繰り返し回数 3 で構成されます。期間の最初と最後の 20% が加速および減速に使用されます。

その他の繰り返しポリシーには [getRepeatDuration](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getRepeatDuration)、[getRepeatUntilEndSlide](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getRepeatUntilEndSlide)、[getRepeatUntilNextClick](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getRepeatUntilNextClick) があり、すべて同時に有効にせずに 1 つを選択してください。[getAutoReverse](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getAutoReverse) は前方再生の後に逆再生を行います。加速と減速は連続的な変化に適用され、離散的な代入やコマンドには適用されません。

## **モーション パスの構築**

[createMotionEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createMotionEffect) を使用してモーションを作成します。[getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getFrom)、[getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getTo)、[getBy](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getBy) はパーセンテージベースの座標またはオフセットを示します。編集可能なルートが必要な場合は [MotionPath](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/) を作成し、[MotionEffect.setPath](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#setPath) で割り当てます。[MotionPath](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/) はパスコマンドを保持します。

[MotionCommandPathType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncommandpathtype/) は操作を選択します:

| コマンド | ポイント | 意味 |
| --- | --- | --- |
| MoveTo | One | 開始位置を設定します。 |
| LineTo | One | 直線セグメントの終点まで移動します。 |
| CurveTo | Three | 2 つの制御点と終点で定義された三次ベジェ曲線に従います。 |
| CloseLoop | None | 開始位置に戻ります。 |
| End | None | パスを終了します。 |

[MotionPathPointsType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpathpointstype/) はコーナー点やスムーズ点など、点の編集特性を示します。コマンドタイプを置き換えるものではありません。下の曲線例では曲線点タイプを、直線セグメントではコーナー点タイプを使用してください。

パス座標はスライド寸法に正規化されます。X の 0.25 はスライド幅の 1/4 を表し、0.25 ポイントではありません。Y は下方向が正です。絶対コマンドはパス座標系で位置を指定し、相対コマンドは現在位置からのオフセットを指定します。これは [getOrigin](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getOrigin) がパスの基準フレームを選択し、[getPathEditMode](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getPathEditMode) がシェイプ移動時のパスの動作を制御することとは別です。

### **直線パスの作成**

開始点、1 本の直線セグメント、終了コマンドからなるモーション動作を作成します。[MotionPath.add](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/#add) はコマンドタイプ、点配列、点タイプ、相対座標フラグを受け取ります。

開始コマンドは (0, 0) を設定し、直線は (0.25, 0) で終わり、スライド幅の 1/4 の水平変位になります。終了コマンドには座標点はありません。パスを割り当てた後、モーション動作をエフェクトに追加すると、そのルートが矩形に接続されます。

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.PathRight, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const motion = factory.createMotionEffect();
    motion.setOrigin(aspose.slides.MotionOriginType.Layout);
    motion.getTiming().setDuration(2);

    const path = new aspose.slides.MotionPath();
    path.add(aspose.slides.MotionCommandPathType.MoveTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0), java.newFloat(0))]), aspose.slides.MotionPathPointsType.Auto, false);
    path.add(aspose.slides.MotionCommandPathType.LineTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.25), java.newFloat(0))]), aspose.slides.MotionPathPointsType.Corner, false);
    path.add(aspose.slides.MotionCommandPathType.End, java.newArray("java.awt.geom.Point2D$Float", []), aspose.slides.MotionPathPointsType.None, false);

    motion.setPath(path);
    effect.getBehaviors().add(motion);

    presentation.save("motion.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`motion.pptx` には 3 つのパスコマンドを持つ 1 つのモーション動作が含まれます。以下のファイル編集例はこの構造を前提にしています。

### **絶対座標と相対座標の比較**

この 2 つのパスオブジェクトは同じルートを表します。絶対コマンドは (0.3, 0.1) で終了し、相対コマンドは現在位置に (0.1, 0.1) を加えて (0.2, 0) となります。

両方のパスは同じ開始位置です。相対直線の場合は現在位置に X と Y のオフセットを加えて終点を求め、絶対直線の場合は直接終点を読むだけです。フラグだけを切り替えて座標を変換しないと別のルートになってしまいます。

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const absolutePath = new aspose.slides.MotionPath();
absolutePath.add(aspose.slides.MotionCommandPathType.MoveTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.2), java.newFloat(0))]), aspose.slides.MotionPathPointsType.Auto, false);
absolutePath.add(aspose.slides.MotionCommandPathType.LineTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.3), java.newFloat(0.1))]), aspose.slides.MotionPathPointsType.Corner, false);

const relativePath = new aspose.slides.MotionPath();
relativePath.add(aspose.slides.MotionCommandPathType.MoveTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.2), java.newFloat(0))]), aspose.slides.MotionPathPointsType.Auto, false);
relativePath.add(aspose.slides.MotionCommandPathType.LineTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.1), java.newFloat(0.1))]), aspose.slides.MotionPathPointsType.Corner, true);
```

いずれかのパスをモーション動作に割り当ててプレゼンテーションで使用してください。最後の Boolean 引数はそのコマンドの相対座標使用を選択します。

### **直線を曲線に置き換える**

`motion.pptx` を開き、直線コマンドを三次ベジェ曲線に置き換えます。まず 2 つの制御点を提供し、続いて終点を指定します。

開始位置は前のコマンドが提供します。最初の 2 点が曲線を形作り、3 番目が目的地です。3 番目は連続した目的地ではありません。コマンドタイプ、点編集タイプ、点配列を同時に更新すると、新しいジオメトリに合わせてセグメントが一貫します。

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("motion.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    const motion = effect.getBehaviors().get_Item(0);

    const path = motion.getPath();
    path.get_Item(1).setCommandType(aspose.slides.MotionCommandPathType.CurveTo);
    path.get_Item(1).setPointsType(aspose.slides.MotionPathPointsType.CurveSmooth);
    path.get_Item(1).setPoints(java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.1), java.newFloat(0)), java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.2), java.newFloat(0.1)), java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.3), java.newFloat(0.1))]));

    presentation.save("curve.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`curve.pptx` のパスは依然として 3 つのコマンドを持ち、中央コマンドが曲線になっています。

<!-- visual-explanation:custom-animation:start -->
[![Orange straight segment ends at .25,0; its blue cubic replacement uses two labelled control points and ends at .3,.1.](visual-custom-animation-b1f00ab59d82.svg)](visual-custom-animation-b1f00ab59d82.svg)

*元の直線は (0.25, 0) で終わります。その青い曲線置換は制御点 (0.1, 0) と (0.2, 0.1) を使用し、最終的に (0.3, 0.1) で終了します。前のコマンドが開始位置を供給し、制御点は連続した終点ではありません。*
<!-- visual-explanation:custom-animation:end -->

## **保存されたパスの検査と編集**

各 [MotionCmdPath](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/) は [getPoints](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/#getPoints)、[getCommandType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/#getCommandType)、[getPointsType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/#getPointsType)、[isRelative](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/#isRelative) を公開します。以下の例は `motion.pptx` の既知の 3 コマンドパスを使用します。任意の入力に対しては、編集前に対象エフェクトを特定し、コマンドタイプと点数をインデックスで確認してください。

### **コマンドと座標の読み取り**

パスを変更せずに読み取ります。終了コマンドや閉ループコマンドは点が不要なため、null の点配列に備えてください。

出力は各数値コマンドタイプと相対座標フラグをペアで示し、続いて点を列挙します。これにより、パスを変更する前にエンドポイントとオフセットを区別できます。曲線は 3 点を、ここでは直線は 1 点だけを列挙します。

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("motion.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    const motion = effect.getBehaviors().get_Item(0);

    const path = motion.getPath();
    for (let i = 0; i < path.getCount(); i++) {
        const segment = path.get_Item(i);
        console.log(segment.getCommandType() + ", relative: " + segment.isRelative());
        const points = segment.getPoints();
        if (points != null) {
            for (const point of points) {
                console.log("X=" + point.getX() + ", Y=" + point.getY());
            }
        }
    }
} finally {
    presentation.dispose();
}
```

リストには開始点、絶対直線 (0.25, 0) および終了コマンドが含まれます。

### **エンドポイントの変更**

`motion.pptx` を開き、直線の点配列を置き換えてエンドポイントを移動します。

入力ファイルではインデックス 0 が開始コマンド、インデックス 1 が直線です。直線の単一点を置き換えることで、コマンドタイプ、タイミング、コレクション内位置を変えずに目的地だけを変更できます。コマンドは絶対座標を使用しているため、新しいペアは位置を指定します。

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("motion.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    const motion = effect.getBehaviors().get_Item(0);
    motion.getPath().get_Item(1).setPoints(java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.4), java.newFloat(0.1))]));

    presentation.save("motion-endpoint.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`motion-endpoint.pptx` の直線は (0.4, 0.1) で終わり、元ファイルは変更されません。

### **セグメントの置き換え**

[insert](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/#insert) と [removeAt](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/#removeAt) を使用して `motion.pptx` の直線を置き換えます。挿入により古い直線はインデックス 2 にシフトします。

これは既存座標を編集するのではなく、コマンドオブジェクト自体を置き換える例です。挿入後、コレクションは開始コマンド、新しい直線、古い直線、終了コマンドの順に一時的に含まれます。インデックス 2 を削除すると古い直線が除去され、新しいルートが残ります。

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("motion.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    const motion = effect.getBehaviors().get_Item(0);

    const path = motion.getPath();
    path.insert(1, aspose.slides.MotionCommandPathType.LineTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.2), java.newFloat(0.1))]), aspose.slides.MotionPathPointsType.Corner, false);
    path.removeAt(2);

    presentation.save("motion-edited.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

保存されたパスは依然として 3 つのコマンドを持ち、新しい直線は (0.2, 0.1) で終わり、終了コマンドが最後に位置します。

## **既存動作の修正と検証**

動作のインデックスが不明な場合はタイプで選択します。この例は `rotation.pptx` を開き、[RotationEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/rotationeffect/) を見つけて角度を変更し、再オープン後に保存された値を確認します。

タイプチェックにより、回転でない動作はループでスキップされます。2 回目のロードは保存されたファイルを別のプレゼンテーション オブジェクトに読み込み、比較はメモリ上の値ではなく永続化データを確認します。この例は既知のエフェクトがメインシーケンスの最初にあることを前提としていますが、タイプで動作を選択しても任意のプレゼンテーションで正しいエフェクトが見つかるとは限りません。

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("rotation.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    for (let i = 0; i < effect.getBehaviors().getCount(); i++) {
        const behavior = effect.getBehaviors().get_Item(i);
        if (java.instanceOf(behavior, "com.aspose.slides.IRotationEffect")) {
            const rotation = behavior;
            rotation.setBy(180);
        }
    }

    presentation.save("rotation-edited.pptx", aspose.slides.SaveFormat.Pptx);

    const reopened = new aspose.slides.Presentation("rotation-edited.pptx");
    try {
        const savedEffect = reopened.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

        for (let i = 0; i < savedEffect.getBehaviors().getCount(); i++) {
            const behavior = savedEffect.getBehaviors().get_Item(i);
            if (java.instanceOf(behavior, "com.aspose.slides.IRotationEffect")) {
                const rotation = behavior;
                console.log("Rotation preserved: " + (Math.abs(rotation.getBy() - 180) < 0.001));
            }
        }
    } finally {
        reopened.dispose();
    }
} finally {
    presentation.dispose();
}
```

出力は `Rotation preserved: true` です。その他の動作でも同様のタイプチェック パターンを適用してください。完全な保存確認には、対象シェイプ、エフェクト、動作タイプと順序、タイミング、パスコマンドを比較し、浮動小数点値には数値許容誤差を使用します。アニメーションレイアウトが不明なプレゼンテーションについては、[Read Shape Animations](/slides/ja/nodejs-java/shape-animation/#read-shape-animations) でメインおよびインタラクティブシーケンスの走査方法を参照してください。

## **動作の順序、プリセット、再生**

[BehaviorCollection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/) の順序はエフェクトの操作が保存される順序です。これ自体が「前の動作が終わるまで待つ」プレイリストではなく、タイミングとエフェクトがスケジューリングを決定します。動作は重なり合うことができ、同一プロパティへの操作は [getAdditive](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behavior/#getAdditive) や [getAccumulate](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behavior/#getAccumulate) を介して相互作用します。「移動→回転」のようにコレクション順序だけでスケジュールしようとしないでください。明示的なタイミング設定または [Shape Animation](/slides/ja/nodejs-java/shape-animation/) で説明されているように別エフェクトを使用してください。

エフェクトの [getType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getType) と [getSubtype](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getSubtype) はプリセットを記述しますが、編集された動作ツリーの完全な記述ではありません。カスタマイズ前にプリセットとサブタイプを選択してください。プリセットを変更するとコレクションが再構築され、カスタム操作が失われる可能性があります。たとえば、カスタム Spin エフェクトを Fade に変更すると回転動作が set と filter に置き換えられます。プリセットやサブタイプを変更した後はコレクションを再度確認してください。プリセットの動作をクリアすると、プリセットが必要とする可視化や初期化操作も削除される可能性があります。例では明示的に可視シェイプを使用し、動作を置き換えているため、すべてのプリセット実装を再構築しているわけではありません。

## **フォーマット互換性**

保存された動作ツリーがすべてのビューアやエクスポートレンダラで同一に再生されることは保証されません。保存データとレンダリング結果は別々に確認してください。

| フォーマットまたは出力 | 確認項目 |
| --- | --- |
| PPTX | これらの例の主要フォーマットとして使用します。再オープンして編集可能な動作ツリーを確認し、目的の PowerPoint バージョンで再生をチェックしてください。 |
| PPT | レガシー バイナリ表現は PPTX と異なる場合があります。別途保存‑再オープンサイクルと再生をテストし、PPTX の成功だけですべてのカスタム組み合わせがサポートされると推測しないでください。 |
| PDF、PNG、JPEG などの静的スライド画像 | 静的スライドの表現であり、再生可能な動作タイムラインや最終アニメーションフレームの保証はありません。 |
| [HTML5](/slides/ja/nodejs-java/export-to-html5/) | エクスポートオプションでシェイプ アニメーションを有効にするとサポートされたアニメーションが再生できます。ブラウザでカスタム組み合わせをテストしてください。 |
| [Animated GIF](/slides/ja/nodejs-java/convert-powerpoint-to-animated-gif/) | レンダリングされたフレームを保存しますが、編集可能な動作やクリックトリガーはありません。実際のレンダリングされた動きを確認してください。 |
| [Video](/slides/ja/nodejs-java/convert-powerpoint-to-video/) | アニメーションフレームをレンダリングし、ビデオとしてエンコードします。サポートはレンダラの [supported animations and effects](/slides/ja/nodejs-java/convert-powerpoint-to-video/#supported-animations-and-effects) に限定され、コマンドやインタラクティブ イベントは編集可能なタイムラインに変換されません。 |

## **FAQ**

**エフェクトに動作が何も追加していないのに含まれているのはなぜですか？**

事前定義エフェクトを作成すると、その基礎となる操作が生成されることがあります。拡張するか置き換えるかを決める前にそれらを検査してください。

**動作を先頭に移動すると最初に再生されますか？**

必ずしもそうではありません。コレクション順序はタイミングの代わりにはなりません。遅延、期間、同一プロパティへの操作間の相互作用を確認してください。

**終了コマンドに点がないのはなぜですか？**

終了コマンドはパスの終端を示すだけで座標は不要です。ファイルから読み取ったパスを検査する際は、null の点配列があるか確認してください。

**ラウンドトリップが成功すれば再生が保証されますか？**

いいえ。再オープンはプロパティの保持を確認しますが、スライドショー プレイヤーやアニメーションのエクスポートで実際の再生を別途テストする必要があります。