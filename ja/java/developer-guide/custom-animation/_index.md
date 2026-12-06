---
title: "Java でカスタム アニメーション 動作を作成および変更"
linktitle: "カスタム アニメーション"
type: docs
weight: 151
url: /ja/java/custom-animation/
keywords:
- カスタム アニメーション
- アニメーション 動作
- モーション パス
- PowerPoint
- プレゼンテーション
- Java
- Aspose.Slides
description: "Aspose.Slides for Java を使用して、PowerPoint プレゼンテーション内のカスタム アニメーション 動作と編集可能なモーション パスを作成、検査、変更します。"
---
## **概要**

カスタム アニメーション 動作を使用すると、色の変更、図形の回転、編集可能なモーション パスの追従など、アニメーション効果内の個々の操作を制御できます。本ガイドでは、動作の作成と組み合わせ、タイミングの構成、既存アニメーションの検査と修正、プレゼンテーションの保存と再読み込み後にプロパティが保持されていることの確認方法を示します。

事前定義された効果やクリック トリガーについては、[シェイプ アニメーション](/slides/ja/java/shape-animation/) を参照してください。

## **アニメーション モデルの理解**

アニメーションは **Timeline → Sequence → Effect → Behaviors** の階層で構成されます。

- [getTimeline](https://reference.aspose.com/slides/java/com.aspose.slides/ibaseslide/#getTimeline--) メソッドはスライド タイムラインを返し、メイン シーケンスとインタラクティブ シーケンスを含みます。
- [ISequence](https://reference.aspose.com/slides/java/com.aspose.slides/isequence/) は、異なる図形を対象にできる効果を保持します。
- [IEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/) は対象図形、プリセット、サブタイプ、効果のタイミングを識別します。
- [IEffect.getBehaviors](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getBehaviors--) が返すコレクションには、色の変更、移動、回転、プロパティ設定など、効果を実装する操作が含まれます。

## **個別動作の作成**

[ISequence.addEffect](https://reference.aspose.com/slides/java/com.aspose.slides/isequence/#addEffect-com.aspose.slides.IShape-int-int-int-) を呼び出して効果を作成し、[getBehaviors](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getBehaviors--) コレクションにアクセスします。プリセットを使用するとこのコレクションが自動的に埋められます。プリセットを拡張する場合はその操作を保持し、意図的に置き換える場合は [clear](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#clear--) を使用します。

[IBehaviorFactory](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/) は以下に示す 8 種類の動作を作成します。モーションは [Build a Motion Path](#build-a-motion-path) で取り上げます。各スニペットにはインポート文が含まれます。実行可能なステートメントはメソッド内に配置してください。後続の編集例では使用する出力ファイルを示します。

### **回転**

[createRotationEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createRotationEffect--) で回転を作成します。[getBy](https://reference.aspose.com/slides/java/com.aspose.slides/irotationeffect/#getBy--) は角度（度）で相対指定し、[getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/irotationeffect/#getFrom--) と [getTo](https://reference.aspose.com/slides/java/com.aspose.slides/irotationeffect/#getTo--) は始点と終点を指定します。

例では Spin 効果を開始点とし、プリセット操作を 1 つの回転動作に置き換え、継続時間を 2 秒に設定しています。90 度の相対角度は図形の開始向きから 1/4 回転を表すため、開始角度を明示的に指定する必要はありません。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Spin, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IRotationEffect rotation = factory.createRotationEffect();
    rotation.setBy(90f);
    rotation.getTiming().setDuration(2f);

    effect.getBehaviors().add(rotation);

    presentation.save("rotation.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`rotation.pptx` には 1 つの図形と 1 つの回転動作が含まれます。以下のコレクション、タイミング、回転編集例はこのファイルを使用します。

### **拡大縮小**

[createScaleEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createScaleEffect--) を X/Y パーセンテージで使用します。[getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/iscaleeffect/#getFrom--) と [getTo](https://reference.aspose.com/slides/java/com.aspose.slides/iscaleeffect/#getTo--) は開始サイズと終了サイズを記述し、[getBy](https://reference.aspose.com/slides/java/com.aspose.slides/iscaleeffect/#getBy--) は相対変化を記述します。ここで 100 は元のサイズを意味します。

例では両方の寸法を 100% から 125% に 2 秒かけて拡大します。水平・垂直のパーセンテージを同等にすると図形の比率が保たれ、異なるパーセンテージにすると一方の寸法が伸びます。

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.GrowShrink, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IScaleEffect scale = factory.createScaleEffect();
    scale.setFrom(new Point2D.Float(100, 100));
    scale.setTo(new Point2D.Float(125, 125));
    scale.getTiming().setDuration(2f);

    effect.getBehaviors().add(scale);

    presentation.save("scale.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **色**

[ IColorEffect.setColorSpace](https://reference.aspose.com/slides/java/com.aspose.slides/icoloreffect/#setColorSpace-int-) で [getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/icoloreffect/#getFrom--) と [getTo](https://reference.aspose.com/slides/java/com.aspose.slides/icoloreffect/#getTo--) の塗りつぶし色間の補間方法を選択します。[ColorSpace.RGB](https://reference.aspose.com/slides/java/com.aspose.slides/colorspace/#RGB) は赤・緑・青チャンネルを補間し、HSL は色相・彩度・明度を使用します。HSL の場合、[IColorEffect.setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/icoloreffect/#setDirection-int-) で色相環上の [時計回りまたは反時計回り](https://reference.aspose.com/slides/java/com.aspose.slides/colordirection/) を選択します。どちらの方向でも、図形は位置を変えずに開始色から終了色へ変化します。

例では [createColorEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createColorEffect--) を使用し、3 つの矩形の塗りつぶしを赤から青へアニメーションさせます。3 つは同時に開始し、6 秒間実行されます。

```java
import com.aspose.slides.*;
import java.awt.Color;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IBehaviorFactory factory = new BehaviorFactory();

    String[] labels = { "RGB", "HSL clockwise", "HSL counterclockwise" };
    int[] spaces = { ColorSpace.RGB, ColorSpace.HSL, ColorSpace.HSL };
    int[] directions = { ColorDirection.Clockwise, ColorDirection.Clockwise, ColorDirection.CounterClockwise };

    int x = 30;
    for (int i = 0; i < labels.length; i++) {
        IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 190, 210, 120);
        shape.addTextFrame(labels[i]);
        shape.getFillFormat().setFillType(FillType.Solid);
        shape.getFillFormat().getSolidFillColor().setColor(Color.RED);

        IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.ChangeFillColor, EffectSubtype.None, EffectTriggerType.WithPrevious);
        effect.getBehaviors().clear();

        IColorEffect color = factory.createColorEffect();
        color.getProperties().add(BehaviorProperty.getFillColor().getValue());
        color.getFrom().setColor(Color.RED);
        color.getTo().setColor(Color.BLUE);
        color.setColorSpace(spaces[i]);
        color.setDirection(directions[i]);
        color.getTiming().setDuration(6f);
        effect.getBehaviors().add(color);

        x += 225;
    }

    presentation.save("color-spaces.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`color-spaces.pptx` を PowerPoint で開き **F5** キーでスライドショーを開始します。変化の途中で塗りつぶしを確認してください。RGB 矩形は濃い紫を通り、時計回り HSL 矩形は緑を通り、反時計回り HSL 矩形は明るいマゼンタを通ります。

![赤から青への変化を示す 3 つの矩形（それぞれ暗い紫、緑、マゼンタ）](color-spaces.gif)

### **フィルタ**

[createFilterEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createFilterEffect--) でワイプ効果を選択します。[getType](https://reference.aspose.com/slides/java/com.aspose.slides/ifiltereffect/#getType--)、[getSubtype](https://reference.aspose.com/slides/java/com.aspose.slides/ifiltereffect/#getSubtype--)、[getReveal](https://reference.aspose.com/slides/java/com.aspose.slides/ifiltereffect/#getReveal--) がフィルタ、方向、表示/非表示を指定します。

この例では右方向サブタイプで図形を表示する 2 秒間のワイプを設定します。フィルタ設定は効果内の動作に属するため、プリセットの元の操作を削除した後に構成します。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Wipe, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IFilterEffect filter = factory.createFilterEffect();
    filter.setType(FilterEffectType.Wipe);
    filter.setSubtype(FilterEffectSubtype.Right);
    filter.setReveal(FilterEffectRevealType.In);
    filter.getTiming().setDuration(2f);

    effect.getBehaviors().add(filter);

    presentation.save("filter.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **プロパティ**

[createPropertyEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createPropertyEffect--) を使用して不透明度をアニメーション化します。[getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getFrom--)、[getTo](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getTo--)、[getBy](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getBy--) は文字列で、[getValueType](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getValueType--) と [getCalcMode](https://reference.aspose.com/slides/java/com.aspose.slides/ipropertyeffect/#getCalcMode--) により解釈されます。3 つすべてを同時に設定するのではなく、終点または相対オフセットを選択してください。

ここでは属性として不透明度を選び、文字列で 25% から 100% への変化を表します。線形補間により徐々に変化します。この例を別の属性に適用する場合は、その属性に適した値タイプと終点を選びます。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Fade, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IPropertyEffect property = factory.createPropertyEffect();
    property.getProperties().add(BehaviorProperty.getStyleOpacity().getValue());
    property.setValueType(PropertyValueType.Number);
    property.setCalcMode(PropertyCalcModeType.Linear);
    property.setFrom("0.25");
    property.setTo("1");
    property.getTiming().setDuration(2f);

    effect.getBehaviors().add(property);

    presentation.save("property.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **設定**

[createSetEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createSetEffect--) を使用して [getTo](https://reference.aspose.com/slides/java/com.aspose.slides/iseteffect/#getTo--) により可視性を設定します。設定動作は終点間を補間しません。

例では可視性属性を選び、動作実行時に文字列 `visible` を割り当てます。この最小プレゼンテーションでは矩形は既に可視のため、単体では目立った変化は見られません。隠す・表示するタイミングを制御する大きな効果の一部として有用です。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Appear, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    ISetEffect set = factory.createSetEffect();
    set.getProperties().add(BehaviorProperty.getStyleVisibility().getValue());
    set.setTo("visible");

    effect.getBehaviors().add(set);

    presentation.save("set.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **コマンド**

[createCommandEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createCommandEffect--) を使用し、[getType](https://reference.aspose.com/slides/java/com.aspose.slides/icommandeffect/#getType--)、[getCommandString](https://reference.aspose.com/slides/java/com.aspose.slides/icommandeffect/#getCommandString--)、[getShapeTarget](https://reference.aspose.com/slides/java/com.aspose.slides/icommandeffect/#getShapeTarget--) を構成します。作業ディレクトリに `sample.wav` という WAV 録音を配置してください。この例では [addAudioFrameEmbedded](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addAudioFrameEmbedded-float-float-float-float-java.io.InputStream-) で埋め込み、再生コマンドをオーディオ フレームに付与します。

オーディオ フレームは効果のターゲットでもコマンドのターゲットでもあります。これにより再生要求が埋め込み録音に結び付けられ、コマンド文字列だけではどのメディアオブジェクトを制御するか特定できません。効果はスライドショー中のクリックで開始するよう構成されています。

```java
import com.aspose.slides.*;
import java.io.FileInputStream;
import java.io.IOException;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    try (FileInputStream audioStream = new FileInputStream("sample.wav")) {
        IAudioFrame audioFrame = slide.getShapes().addAudioFrameEmbedded(100, 100, 40, 40, audioStream);

        IEffect effect = slide.getTimeline().getMainSequence().addEffect(audioFrame, EffectType.MediaPlay, EffectSubtype.None, EffectTriggerType.OnClick);
        effect.getBehaviors().clear();

        IBehaviorFactory factory = new BehaviorFactory();
        ICommandEffect command = factory.createCommandEffect();
        command.setType(CommandEffectType.Call);
        command.setCommandString("play");
        command.setShapeTarget(audioFrame);

        effect.getBehaviors().add(command);

        presentation.save("command.pptx", SaveFormat.Pptx);
    } catch (IOException exception) {
        System.out.println("Unable to read sample.wav: " + exception.getMessage());
    }
} finally {
    presentation.dispose();
}
```

保存するとコマンドは `command.pptx` に格納されますが、録音は自動再生されません。再生にはコマンドとメディアターゲットをサポートするスライドショー プレーヤーが必要です。

## **動作コレクションの管理**

[IBehaviorCollection](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/) は [add](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#add-com.aspose.slides.IBehavior-)、[insert](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#insert-int-com.aspose.slides.IBehavior-)、[remove](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#remove-com.aspose.slides.IBehavior-)、[removeAt](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/#removeAt-int-) をサポートします。この例では `rotation.pptx` を開き、拡大縮小を追加し、回転の前に配置し、回転を削除します。削除と再挿入を同じオブジェクトで行うとコピーを作らずに格納位置が変更されます。

編集のシーケンスによりコレクションは回転‑拡大縮小 → 拡大縮小‑回転 → 拡大縮小 の順に変化します。インデックスは現在のコレクションを基準にするため、再配置後の回転の新しいインデックスで削除が行われます。最終列挙で保存される動作が確認できます。

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("rotation.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IBehaviorCollection behaviors = effect.getBehaviors();

    IBehaviorFactory factory = new BehaviorFactory();
    IScaleEffect scale = factory.createScaleEffect();
    scale.setTo(new Point2D.Float(125, 125));
    scale.getTiming().setDuration(2f);

    behaviors.add(scale);

    behaviors.remove(scale);
    behaviors.insert(0, scale);
    behaviors.removeAt(1);

    for (IBehavior behavior : behaviors)
        System.out.println(behavior.getClass().getSimpleName());

    presentation.save("collection-edited.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

出力は `ScaleEffect` だけです。コレクションの順序自体は動作を連続して実行させるスケジュールにはなりません。すべての操作を置き換える場合のみコレクションをクリアしてください。

## **動作タイミングの構成**

[IBehavior.getTiming](https://reference.aspose.com/slides/java/com.aspose.slides/ibehavior/#getTiming--) は [IEffect.getTiming](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getTiming--) とは独立して [ITiming](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/) を公開します。効果のタイミングは囲む効果全体をスケジュールし、動作のタイミングはその内部の操作を記述します。

### **期間、遅延、繰り返し、加速の設定**

`rotation.pptx` を開き、期間 ([getDuration](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getDuration--)) とトリガー遅延 ([getTriggerDelayTime](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getTriggerDelayTime--)) を秒単位で設定し、[setRepeatCount](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#setRepeatCount-float-) で繰り返し回数を構成します。[getAccelerate](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getAccelerate--) と [getDecelerate](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getDecelerate--) は期間の分数で、合計が 1 を超えないようにしてください。

入力ファイルは回転例で作成したものです。最初の動作が回転であることが分かっています。この例はその動作のタイミングだけを変更し、90 度の角度はそのままです。角度とタイミングを分離しておくと、アニメーション全体を再構築せずにペース調整が容易になります。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("rotation.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    IRotationEffect rotation = (IRotationEffect)effect.getBehaviors().get_Item(0);
    rotation.getTiming().setDuration(2f);
    rotation.getTiming().setTriggerDelayTime(0.5f);
    rotation.getTiming().setRepeatCount(3f);
    rotation.getTiming().setAccelerate(0.2f);
    rotation.getTiming().setDecelerate(0.2f);

    presentation.save("timing.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

この動作は期間 2 秒、遅延 0.5 秒、繰り返し回数 3 回です。期間の最初と最後の 20% が加速と減速に使用されます。

他の繰り返しポリシーとして [getRepeatDuration](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getRepeatDuration--)、[getRepeatUntilEndSlide](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getRepeatUntilEndSlide--)、[getRepeatUntilNextClick](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getRepeatUntilNextClick--) があり、すべて同時に有効にしないでポリシーを選択してください。[getAutoReverse](https://reference.aspose.com/slides/java/com.aspose.slides/itiming/#getAutoReverse--) は前方再生後に逆再生を行います。加速・減速は連続変化に適用され、離散的な代入やコマンドには適用されません。

## **モーション パスの作成**

[createMotionEffect](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorfactory/#createMotionEffect--) でモーションを作成します。[getFrom](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getFrom--)、[getTo](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getTo--)、[getBy](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getBy--) はパーセンテージベースの座標またはオフセットを記述します。編集可能なルートを作成するには [MotionPath](https://reference.aspose.com/slides/java/com.aspose.slides/motionpath/) を生成し、[IMotionEffect.setPath](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#setPath-com.aspose.slides.IMotionPath-) で割り当てます。[IMotionPath](https://reference.aspose.com/slides/java/com.aspose.slides/imotionpath/) はパス コマンドを保持します。

[MotionCommandPathType](https://reference.aspose.com/slides/java/com.aspose.slides/motioncommandpathtype/) が操作を選択します。

| コマンド | ポイント数 | 意味 |
| --- | --- | --- |
| MoveTo | One | 開始位置を設定します。 |
| LineTo | One | 直線セグメントを終点まで移動します。 |
| CurveTo | Three | 2 つの制御点と終点で定義される三次ベジェ曲線に従います。 |
| CloseLoop | None | 開始位置に戻ります。 |
| End | None | パスを終了します。 |

[MotionPathPointsType](https://reference.aspose.com/slides/java/com.aspose.slides/motionpathpointstype/) はコーナー点やスムーズ点などのポイント編集特性を記述し、コマンドタイプの代替にはなりません。曲線例では曲線ポイントタイプ、直線セグメント例ではコーナーポイントタイプを使用してください。

パス座標はスライド寸法に正規化されます。X の 0.25 はスライド幅の 1/4 を表し、0.25 ポイントではありません。Y は下方向が正です。絶対コマンドはパス座標系で位置を指定し、相対コマンドは現在位置からのオフセットを指定します。これは [getOrigin](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getOrigin--) がパスの基準フレームを選択し、[getPathEditMode](https://reference.aspose.com/slides/java/com.aspose.slides/imotioneffect/#getPathEditMode--) が図形移動時のパス移動方法を制御することとは別です。

### **直線パスの作成**

開始点、1 本の直線セグメント、終了コマンドからなるモーション動作を作成します。[IMotionPath.add](https://reference.aspose.com/slides/java/com.aspose.slides/imotionpath/#add-int-java.awt.geom.Point2D.Float---int-boolean-) はコマンドタイプ、ポイント、ポイントタイプ、相対座標フラグを受け取ります。

開始コマンドは (0, 0) を設定し、直線は (0.25, 0) に終了し、スライド幅の 1/4 の水平変位を与えます。終了コマンドには座標ポイントはありません。パスを割り当てた後、モーション動作を効果に追加するとそのルートが矩形に接続されます。

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

    IEffect effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.PathRight, EffectSubtype.None, EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    IBehaviorFactory factory = new BehaviorFactory();
    IMotionEffect motion = factory.createMotionEffect();
    motion.setOrigin(MotionOriginType.Layout);
    motion.getTiming().setDuration(2f);

    IMotionPath path = new MotionPath();
    path.add(MotionCommandPathType.MoveTo, new Point2D.Float[] { new Point2D.Float(0, 0) }, MotionPathPointsType.Auto, false);
    path.add(MotionCommandPathType.LineTo, new Point2D.Float[] { new Point2D.Float(0.25f, 0) }, MotionPathPointsType.Corner, false);
    path.add(MotionCommandPathType.End, new Point2D.Float[0], MotionPathPointsType.None, false);

    motion.setPath(path);
    effect.getBehaviors().add(motion);

    presentation.save("motion.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`motion.pptx` には 3 つのパス コマンドを持つ 1 つのモーション動作が含まれます。以下のファイル編集例はこの構造を前提にしています。

### **絶対座標と相対座標の比較**

この 2 つのパス オブジェクトは同じルートを表します。絶対コマンドは (0.3, 0.1) に終了し、相対コマンドは現在位置に (0.1, 0.1) を加えて (0.2, 0) に終了します。

両パスは同じ開始位置です。相対直線では X と Y のオフセットを現在位置に加えて終点を求め、絶対直線では終点を直接読取ります。フラグだけを切り替えて座標を変換しないと別のルートになります。

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

MotionPath absolutePath = new MotionPath();
absolutePath.add(MotionCommandPathType.MoveTo, new Point2D.Float[] { new Point2D.Float(0.2f, 0) }, MotionPathPointsType.Auto, false);
absolutePath.add(MotionCommandPathType.LineTo, new Point2D.Float[] { new Point2D.Float(0.3f, 0.1f) }, MotionPathPointsType.Corner, false);

MotionPath relativePath = new MotionPath();
relativePath.add(MotionCommandPathType.MoveTo, new Point2D.Float[] { new Point2D.Float(0.2f, 0) }, MotionPathPointsType.Auto, false);
relativePath.add(MotionCommandPathType.LineTo, new Point2D.Float[] { new Point2D.Float(0.1f, 0.1f) }, MotionPathPointsType.Corner, true);
```

どちらかのパスをモーション動作に割り当ててプレゼンテーションで使用できます。最後の Boolean 引数はそのコマンドが相対座標かどうかを選択します。

### **直線を曲線に置換**

`motion.pptx` を開き、直線コマンドを三次ベジェ曲線に置き換えます。先に 2 つの制御点、続いて終点を指定します。

開始位置は前のコマンドが提供します。最初の 2 点が曲線を形作り、3 点目が終点です。3 つは連続した終点ではありません。コマンドタイプ、ポイント編集タイプ、ポイント配列を同時に更新すると、セグメントが新しいジオメトリに一致します。

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    path.get_Item(1).setCommandType(MotionCommandPathType.CurveTo);
    path.get_Item(1).setPointsType(MotionPathPointsType.CurveSmooth);
    path.get_Item(1).setPoints(new Point2D.Float[] { new Point2D.Float(0.1f, 0), new Point2D.Float(0.2f, 0.1f), new Point2D.Float(0.3f, 0.1f) });

    presentation.save("curve.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`curve.pptx` のパスは依然として 3 つのコマンドを持ち、真ん中のコマンドが曲線に変わります。


<!-- visual-explanation:custom-animation:start -->
[![オレンジの直線セグメントは .25,0 で終了し、青い三次曲線置換は 2 つのラベル付き制御点を使用し .3,.1 で終了します。](visual-custom-animation-b1f00ab59d82.svg)](visual-custom-animation-b1f00ab59d82.svg)

*元の直線は (0.25, 0) で終了します。三次置換は制御点 (0.1, 0) と (0.2, 0.1) を使用し、最後に (0.3, 0.1) で終了します。前のコマンドが開始点を供給し、制御点は連続した終点ではありません。*
<!-- visual-explanation:custom-animation:end -->

## **保存されたパスの検査と編集**

各 [IMotionCmdPath](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/) は [getPoints](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/#getPoints--)、[getCommandType](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/#getCommandType--)、[getPointsType](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/#getPointsType--)、[isRelative](https://reference.aspose.com/slides/java/com.aspose.slides/imotioncmdpath/#isRelative--) を公開します。以下の例は `motion.pptx` の既知の 3 コマンド パスを使用します。任意の入力の場合は、編集前に対象効果を特定し、コマンドタイプとポイント数をインデックスで確認してください。

### **コマンドと座標の読み取り**

パスを変更せずに読み取ります。終了コマンドとクローズループコマンドはポイントを不要とするため、null のポイント配列に備えてください。

出力は各数値コマンドタイプと相対座標フラグをペアで表示し、その後にポイントを列挙します。これにより、パスを変更する前に終点とオフセットを区別できます。曲線は 3 点を列挙し、ここでは直線は 1 点だけです。

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    for (IMotionCmdPath segment : path)
    {
        System.out.println(segment.getCommandType() + ", relative: " + segment.isRelative());
        if (segment.getPoints() != null)
            for (Point2D.Float point : segment.getPoints())
                System.out.println("X=" + point.x + ", Y=" + point.y);
    }
} finally {
    presentation.dispose();
}
```

リストには開始点、(0.25, 0) に終了する絶対直線、終了コマンドが含まれます。

### **終点の変更**

`motion.pptx` を開き、直線のポイント配列を置き換えて終点を移動します。

入力ファイルではインデックス 0 が開始コマンド、インデックス 1 が直線です。直線の単一ポイントを置換すると、コマンドタイプ、タイミング、コレクション内位置は変わらずに目的地が変更されます。コマンドは絶対座標なので、新しいペアは位置を示します。

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);
    motion.getPath().get_Item(1).setPoints(new Point2D.Float[] { new Point2D.Float(0.4f, 0.1f) });

    presentation.save("motion-endpoint.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`motion-endpoint.pptx` の直線は (0.4, 0.1) に終了し、元のファイルは変更されません。

### **セグメントの置換**

[insert](https://reference.aspose.com/slides/java/com.aspose.slides/imotionpath/#insert-int-int-java.awt.geom.Point2D.Float---int-boolean-) と [removeAt](https://reference.aspose.com/slides/java/com.aspose.slides/imotionpath/#removeAt-int-) を使用して `motion.pptx` の直線を置換します。挿入により古い直線はインデックス 2 にシフトします。

これは既存座標を編集せずにコマンドオブジェクト自体を置換する例です。挿入後、コレクションは開始コマンド、新しい直線、古い直線、終了コマンドの順に一時的に含まれます。インデックス 2 を削除すると古い直線が除かれ、新しいルートが残ります。

```java
import com.aspose.slides.*;
import java.awt.geom.Point2D;

Presentation presentation = new Presentation("motion.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    IMotionEffect motion = (IMotionEffect)effect.getBehaviors().get_Item(0);

    IMotionPath path = motion.getPath();
    path.insert(1, MotionCommandPathType.LineTo, new Point2D.Float[] { new Point2D.Float(0.2f, 0.1f) }, MotionPathPointsType.Corner, false);
    path.removeAt(2);

    presentation.save("motion-edited.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

保存されたパスは依然として 3 つのコマンドを持ち、新しい直線は (0.2, 0.1) に終了し、最後に End コマンドが続きます。

## **既存動作の修正と検証**

インデックスが不明な場合はタイプで選択します。この例は `rotation.pptx` を開き、[IRotationEffect](https://reference.aspose.com/slides/java/com.aspose.slides/irotationeffect/) を見つけて角度を変更し、再読み込み後の保存値を確認します。

タイプチェックにより回転でない動作はスキップされます。2 回目のロードでは保存されたファイルを別のプレゼンテーション オブジェクトに読み込み、メモリ上の値ではなく永続化されたデータを比較します。この例はメイン シーケンスの最初の効果が既知であることを前提としています。タイプで動作を選択しても、任意のプレゼンテーションで正しい効果が見つかるとは限りません。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("rotation.pptx");
try {
    IEffect effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    for (IBehavior behavior : effect.getBehaviors())
    {
        if (behavior instanceof IRotationEffect) {
            IRotationEffect rotation = (IRotationEffect) behavior;
            rotation.setBy(180f);
        }
    }

    presentation.save("rotation-edited.pptx", SaveFormat.Pptx);

    Presentation reopened = new Presentation("rotation-edited.pptx");
    try {
        IEffect savedEffect = reopened.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

        for (IBehavior behavior : savedEffect.getBehaviors())
        {
            if (behavior instanceof IRotationEffect) {
                IRotationEffect rotation = (IRotationEffect) behavior;
                System.out.println("Rotation preserved: " + (Math.abs(rotation.getBy() - 180f) < 0.001f));
            }
        }
    } finally {
        reopened.dispose();
    }
} finally {
    presentation.dispose();
}
```

出力は `Rotation preserved: true` です。同様のタイプチェック パターンを他の動作にも適用してください。完全な保存確認には、対象図形、効果、動作タイプと順序、タイミング、パス コマンドを比較し、浮動小数点値には数値許容誤差を使用します。アニメーション構成が不明なプレゼンテーションについては、[Read Shape Animations](/slides/ja/java/shape-animation/#read-shape-animations) でメインおよびインタラクティブ シーケンスの走査方法を参照してください。

## **動作の順序、プリセット、再生**

[IBehaviorCollection](https://reference.aspose.com/slides/java/com.aspose.slides/ibehaviorcollection/) の順序は効果の操作が保存される順序であり、各動作が自動的に前の動作を待つプレイリストではありません。スケジュールはタイミングと囲む効果が決定します。動作は重複でき、同一プロパティへの操作は [getAdditive](https://reference.aspose.com/slides/java/com.aspose.slides/ibehavior/#getAdditive--) と [getAccumulate](https://reference.aspose.com/slides/java/com.aspose.slides/ibehavior/#getAccumulate--) によって相互作用することがあります。コレクションの並び替えだけで「移動→回転」を実現しようとせず、[Shape Animation](/slides/ja/java/shape-animation/) で説明されているように明示的なタイミングまたは別効果を使用してください。

効果の [getType](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getType--) と [getSubtype](https://reference.aspose.com/slides/java/com.aspose.slides/ieffect/#getSubtype--) はプリセットを示し、編集された動作ツリーの完全な説明ではありません。プリセットとサブタイプは動作をカスタマイズする前に選択してください。プリセットを変更するとコレクションが再構築され、カスタム操作が失われる可能性があります。たとえば、カスタマイズした Spin 効果を Fade に変更すると、回転動作が設定およびフィルタ動作に置き換えられます。プリセットやサブタイプを変更した後はコレクションを再度確認してください。プリセットの可視性や初期化操作を削除すると、プリセットが必要とする動作が失われることがあります。この例では可視な図形を使用し、動作を置き換えているため、すべてのプリセット実装を再構築してはいません。

## **形式互換性**

保存された動作ツリーがすべてのビューアやエクスポート レンダラで同一の再生を保証するわけではありません。保存データとレンダリング結果を個別に確認してください。

| 形式または出力 | 確認項目 |
| --- | --- |
| PPTX | 本例の主要形式として使用します。再度開いて編集可能な動作ツリーを確認し、目的の PowerPoint バージョンで再生をチェックしてください。 |
| PPT | レガシー バイナリ形式は PPTX と異なる場合があります。別途保存‑再読込みサイクルと再生をテストし、PPTX の成功だけで全組み合わせのサポートを推測しないでください。 |
| PDF、PNG、JPEG などの静的スライド画像 | 静的なスライド表現であり、再生可能なタイムラインや最終フレームは保証されません。 |
| [HTML5](/slides/ja/java/export-to-html5/) | エクスポート オプションでシェイプ アニメーションを有効にすればサポートされたアニメーションが再生できます。ブラウザでカスタム組み合わせをテストしてください。 |
| [Animated GIF](/slides/ja/java/convert-powerpoint-to-animated-gif/) | レンダリングされたフレームを保存します。編集可能な動作やクリック トリガーはありません。実際のモーションを確認してください。 |
| [Video](/slides/ja/java/convert-powerpoint-to-video/) | アニメーション フレームをレンダリングし、ビデオとしてエンコードします。サポートはレンダラの [supported animations and effects](/slides/ja/java/convert-powerpoint-to-video/#supported-animations-and-effects) に限定され、コマンドやインタラクティブ イベントは編集可能なタイムラインになりません。 |

## **FAQ**

**効果に動作が何も追加していないのに含まれているのはなぜですか？**

事前定義された効果を作成すると、その基礎となる操作が自動的に生成されることがあります。拡張するか置き換えるかを決める前にそれらを検査してください。

**動作を先頭に移動すれば最初に再生されますか？**

必ずしもそうではありません。コレクション順序はタイミングの代替にはなりません。遅延、期間、同一プロパティへの操作間の相互作用を確認してください。

**終了コマンドにポイントがないのはなぜですか？**

終了コマンドはパスの終端を示すだけで座標は不要です。ファイルから読み取ったパスを検査する際は、ポイント配列が null であることを確認してください。

**ラウンドトリップが成功すれば再生も保証されますか？**

いいえ。再読込みでプロパティ保存が確認できても、スライドショー プレーヤーやアニメーション エクスポートでの実際の再生を別途テストしてください。