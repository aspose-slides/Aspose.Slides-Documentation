---
title: Java を使用してプレゼンテーションのスライド トランジションを管理
linktitle: スライド トランジション
type: docs
weight: 80
url: /ja/java/slide-transition/
keywords:
- スライド トランジション
- スライド トランジションの追加
- スライド トランジションの適用
- 高度なスライド トランジション
- Morph トランジション
- トランジション タイプ
- トランジション 効果
- PowerPoint
- OpenDocument
- プレゼンテーション
- Java
- Aspose.Slides
description: "Aspose.Slides for Java を使用してスライド トランジションを適用し、自動スライド進行を設定し、Morph やその他のトランジション効果をカスタマイズします。"
---
## **概要**

スライド トランジションは、スライドショー中にスライドがどのように表示されるかを制御します。Aspose.Slides for Java を使用すると、各スライドにトランジション効果を選択し、マウスクリックまたはタイマーによる進行を設定し、効果固有のオプションを調整できます。この記事では、Java のサンプルを使用してトランジションを適用し、正確なトランジション時間を設定し、スライドのタイミングを管理し、2 つのスライド間に Morph トランジションを作成する方法を示します。サンプルは設定を PPTX ファイルに保存する方法も示しています。

## **スライド トランジションの追加**

トランジションを適用するには、[Presentation](https://reference.aspose.com/slides/java/com.aspose.slides/presentation/) クラスでプレゼンテーションをロードし、[getSlideShowTransition](https://reference.aspose.com/slides/java/com.aspose.slides/ibaseslide/#getSlideShowTransition--) を介してスライドのトランジション設定にアクセスします。[setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-) に [TransitionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitiontype/) 列挙体の値を指定し、プレゼンテーションを保存します。

次の例は、最初のスライドに Circle トランジション、2 番目のスライドに Comb トランジションを適用します。少なくとも 2 枚のスライドがある `input.pptx` ファイルを使用してください。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    if (presentation.getSlides().size() >= 2) {
        presentation.getSlides().get_Item(0).getSlideShowTransition().setType(TransitionType.Circle);
        presentation.getSlides().get_Item(1).getSlideShowTransition().setType(TransitionType.Comb);

        presentation.save("slide-transitions.pptx", SaveFormat.Pptx);
    } else {
        System.out.println("The input presentation must contain at least two slides.");
    }
} finally {
    presentation.dispose();
}
```

## **Wheel トランジション**

[IWheelTransition](https://reference.aspose.com/slides/java/com.aspose.slides/iwheeltransition/) の [setSpokes](https://reference.aspose.com/slides/java/com.aspose.slides/iwheeltransition/#setSpokes-long-) メソッドは、目的のスライドを表示する放射状セクタの数を制御します。[TransitionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitiontype/) から Wheel を [setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-) で設定し、[IWheelTransition](https://reference.aspose.com/slides/java/com.aspose.slides/iwheeltransition/) として [getValue](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getValue--) にアクセスします。

この例では、黒いスライドと金色の長方形があるスライドの 2 つの同一ペアを作成します。目的のスライドは、スポーク数が 1 と 8 のものを使用し、同じ速度を [setSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSpeed-int-) で設定し、[setDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setDuration-int-) で 8,000 ミリ秒の明示的な期間を設定して違いが観察しやすくしています。

```java
import java.awt.Color;
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    float slideWidth = (float) presentation.getSlideSize().getSize().getWidth();
    float slideHeight = (float) presentation.getSlideSize().getSize().getHeight();

    ISlide blackSlide = presentation.getSlides().get_Item(0);
    blackSlide.getShapes().clear();
    blackSlide.getBackground().setType(BackgroundType.OwnBackground);
    blackSlide.getBackground().getFillFormat().setFillType(FillType.Solid);
    blackSlide.getBackground().getFillFormat().getSolidFillColor().setColor(Color.BLACK);

    ISlide destinationSlide = presentation.getSlides().addClone(blackSlide);
    IAutoShape rectangle = destinationSlide.getShapes().addAutoShape(ShapeType.Rectangle, 0, 0, slideWidth, slideHeight);
    rectangle.getFillFormat().setFillType(FillType.Solid);
    Color gold = new Color(255, 215, 0);
    rectangle.getFillFormat().getSolidFillColor().setColor(gold);
    rectangle.getTextFrame().setText("Wheel transition");

    presentation.getSlides().addClone(blackSlide);
    presentation.getSlides().addClone(destinationSlide);

    long[] spokeCounts = { 1, 8 };
    for (int i = 0; i < spokeCounts.length; i++) {
        ISlideShowTransition transition = presentation.getSlides().get_Item(i * 2 + 1).getSlideShowTransition();
        transition.setType(TransitionType.Wheel);
        IWheelTransition wheelTransition = (IWheelTransition) transition.getValue();
        wheelTransition.setSpokes(spokeCounts[i]);
        transition.setSpeed(TransitionSpeed.Slow);
        transition.setDuration(8000);
    }

    presentation.save("wheel-transitions.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

PowerPoint で出力プレゼンテーションを開き、スライドショーを実行します。スライド 1 から 2、続いてスライド 3 から 4 に進みます。PowerPoint の再生では、スポーク数 1 が時計回りの 1 回の掃きでスライドを表示し、スポーク数 8 が同時に 8 つの放射状セクタで表示します。目的のコンテンツとトランジションのタイミングは同一なので、違いは表示セクタの数だけです。

## **Flythrough の方向とバウンスの設定**

目的のスライドで [setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-) に `TransitionType.Flythrough` を指定し、[getValue](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getValue--) の結果を [IFlyThroughTransition](https://reference.aspose.com/slides/java/com.aspose.slides/iflythroughtransition/) にキャストします。選択したタイプに応じて利用可能な設定が決まります。[TransitionInOutDirectionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitioninoutdirectiontype/) から `In` または `Out` を [setDirection](https://reference.aspose.com/slides/java/com.aspose.slides/iflythroughtransition/#setDirection-int-) に渡して移動方向を選択します。[setBounce](https://reference.aspose.com/slides/java/com.aspose.slides/iflythroughtransition/#setBounce-boolean-) に `true` を渡すとバウンスが追加されます。

この例は、長方形があるスライドと円があるスライドを作成し、ペアをクローンします。両方のトランジションは内向き方向で 2 秒間持続し、2 番目だけがバウンスを持ちます。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide source = presentation.getSlides().get_Item(0);
    ISlide destination = presentation.getSlides().addEmptySlide(source.getLayoutSlide());
    source.getShapes().addAutoShape(ShapeType.Rectangle, 50, 100, 240, 150);
    destination.getShapes().addAutoShape(ShapeType.Ellipse, 380, 200, 200, 200);

    presentation.getSlides().addClone(source);
    ISlide destinationWithBounce = presentation.getSlides().addClone(destination);

    for (ISlide slide : new ISlide[] { destination, destinationWithBounce }) {
        ISlideShowTransition transition = slide.getSlideShowTransition();
        transition.setType(TransitionType.Flythrough);
        transition.setDuration(2000);

        IFlyThroughTransition flythrough = (IFlyThroughTransition) transition.getValue();
        flythrough.setDirection(TransitionInOutDirectionType.In);
        flythrough.setBounce(slide == destinationWithBounce);
    }

    presentation.save("flythrough.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

PowerPoint で `flythrough.pptx` を開き、**F5** キーでスライドショーを開始します。スライド 1 から 2 に進んでバウンスなしの動きを確認し、スライド 3 から 4 に進んでバウンスありの動きを確認します。静止画像は形状が止まっている様子のみを示します。

![左側がバウンスなし、右側がバウンスありの Inward Flythrough トランジションの PowerPoint 再生例。](flythrough-bounce.gif)

## **Reveal トランジションによるブラックフェード**

目的のスライドのトランジションタイプを Reveal に設定し、[IRevealTransition](https://reference.aspose.com/slides/java/com.aspose.slides/irevealtransition/) の [setThroughBlack](https://reference.aspose.com/slides/java/com.aspose.slides/irevealtransition/#setThroughBlack-boolean-) を呼び出します。この例は、ティールのソーススライドとコーラルの目的スライドを作成し、両方をクローンします。各ペアは同じ 2 秒の Reveal トランジションを使用し、2 番目のペアだけがブラックフェードを有効にします。

```java
import java.awt.Color;
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide source = presentation.getSlides().get_Item(0);
    ISlide destination = presentation.getSlides().addClone(source);
    ISlide[] slides = { source, destination };
    Color[] backgrounds = { new Color(0, 128, 128), new Color(255, 127, 80) };
    String[] labels = { "Source", "Destination" };

    for (int i = 0; i < slides.length; i++) {
        ISlide slide = slides[i];
        slide.getBackground().setType(BackgroundType.OwnBackground);
        slide.getBackground().getFillFormat().setFillType(FillType.Solid);
        slide.getBackground().getFillFormat().getSolidFillColor().setColor(backgrounds[i]);

        IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 160, 180, 400, 130);
        shape.getTextFrame().setText(labels[i]);
        shape.getTextFrame().getParagraphs().get_Item(0).getPortions().get_Item(0).getPortionFormat().setFontHeight(44);
    }

    presentation.getSlides().addClone(source);
    ISlide clonedDestination = presentation.getSlides().addClone(destination);
    for (ISlide slide : new ISlide[] { destination, clonedDestination }) {
        ISlideShowTransition transition = slide.getSlideShowTransition();
        transition.setType(TransitionType.Reveal);
        transition.setSpeed(TransitionSpeed.Slow);
        transition.setDuration(2000);

        IRevealTransition reveal = (IRevealTransition) transition.getValue();
        reveal.setDirection(TransitionLeftRightDirectionType.Left);
        reveal.setThroughBlack(slide == clonedDestination);
    }

    presentation.save("reveal-transitions.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

保存したプレゼンテーションを PowerPoint で開き、スライドショーを開始します。スライド 1 から 2 に進んでティールが直接コーラルにフェードする様子を確認し、続いてスライド 3 から 4 に進みます。画面は一瞬ほぼ黒に暗くなってからコーラルのスライドが表示されます。両スライドは元の背景色を保持します。

下の行は PowerPoint の 0.5 秒間隔のフレームを示しています。各行の中央フレームを比較して効果を確認してください。

![上段がブラックフェード無効、下段が有効の PowerPoint 再生例。下段のみがほぼ黒を通過します。](reveal-through-black.png)

## **高度なスライド トランジションの追加**

スライドが画面に表示される時間やマウスクリックでスライドショーを進めるかどうかを構成できます。以下のメソッドでこの動作を制御します。

- [setAdvanceOnClick](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceOnClick-boolean-) は、マウスクリックで進めることを許可します。
- [setAdvanceAfter](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceAfter-boolean-) は、自動的に進めることを有効にします。
- [setAdvanceAfterTime](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceAfterTime-long-) は、自動進行までの遅延時間（ミリ秒）を指定します。

クリックとタイマーの両方の進行を有効にすると、クリックで進めるかタイマー待ちで進めるか選択できます。タイマーのみを使用する場合は、[setAdvanceOnClick](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceOnClick-boolean-) に `false` を渡します。遅延はスライドショーが進むタイミングを制御しますが、視覚的トランジション効果の長さは設定しません。

この例は、最初の 3 枚のスライドに異なる効果を割り当て、3、5、7 秒後に自動進行するように設定します。マウスクリックでもこれらのスライドは進められます。少なくとも 3 枚のスライドがある `input.pptx` を使用してください。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    if (presentation.getSlides().size() >= 3) {
        ISlideShowTransition firstTransition = presentation.getSlides().get_Item(0).getSlideShowTransition();
        firstTransition.setType(TransitionType.Circle);
        firstTransition.setAdvanceOnClick(true);
        firstTransition.setAdvanceAfter(true);
        firstTransition.setAdvanceAfterTime(3000);

        ISlideShowTransition secondTransition = presentation.getSlides().get_Item(1).getSlideShowTransition();
        secondTransition.setType(TransitionType.Comb);
        secondTransition.setAdvanceOnClick(true);
        secondTransition.setAdvanceAfter(true);
        secondTransition.setAdvanceAfterTime(5000);

        ISlideShowTransition thirdTransition = presentation.getSlides().get_Item(2).getSlideShowTransition();
        thirdTransition.setType(TransitionType.Zoom);
        thirdTransition.setAdvanceOnClick(true);
        thirdTransition.setAdvanceAfter(true);
        thirdTransition.setAdvanceAfterTime(7000);

        presentation.save("advanced-transitions.pptx", SaveFormat.Pptx);
    } else {
        System.out.println("The input presentation must contain at least three slides.");
    }
} finally {
    presentation.dispose();
}
```

タイマー進行が有効か確認するには、[getAdvanceAfter](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getAdvanceAfter--) を呼び出します。遅延が保存されているだけではタイマーがアクティブであることを示しません。

次の例は、上記で保存したファイルを開き、各有効なタイマーを報告し、2 秒以上の遅延があるスライドの自動進行を無効にします。そのスライドに対してはクリック進行を有効にし、更新された設定を保存します。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("advanced-transitions.pptx");
try {
    for (ISlide slide : presentation.getSlides()) {
        ISlideShowTransition transition = slide.getSlideShowTransition();

        if (transition.getAdvanceAfter()) {
            System.out.println("Slide " + slide.getSlideNumber() + ": advance after " + transition.getAdvanceAfterTime() + " ms.");

            if (transition.getAdvanceAfterTime() > 2000) {
                transition.setAdvanceAfter(false);
                transition.setAdvanceOnClick(true);
            }
        }
    }

    presentation.save("adjusted-transitions.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **トランジション タイミングの正確な制御**

[setDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setDuration-int-) を使用して、トランジション効果の正確な長さ（ミリ秒）を指定します。スライドの [getSlideShowTransition](https://reference.aspose.com/slides/java/com.aspose.slides/ibaseslide/#getSlideShowTransition--) メソッドは、これらの設定を [ISlideShowTransition](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/) を通じて公開します。

| メソッド | 目的 |
| --- | --- |
| [setDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setDuration-int-) | トランジション効果自体の期間（ミリ秒）を設定します。 |
| [setAdvanceAfterTime](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceAfterTime-long-) | スライドが自動的に進むまでの遅延（ミリ秒）を設定します。タイマーを有効にするには [setAdvanceAfter](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setAdvanceAfter-boolean-) に `true` を渡してください。 |
| [setSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSpeed-int-) | [TransitionSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/transitionspeed/) 列挙体の事前定義された速度カテゴリ（Slow、Medium、Fast）を選択します。正確な期間が指定されていない場合に使用されます。 |

[setDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setDuration-int-) はトランジション効果だけを制御し、スライドが表示され続ける時間は決定しません。自動進行の遅延は別途設定してください。明示的な期間が設定されていない場合、Aspose.Slides はトランジションタイプと [getSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getSpeed--) の値から効果時間を算出します。

<!-- visual-explanation:slide-transition:start -->
[![750 ms のトランジション期間と 5 000 ms の自動進行設定を個別のバーで示しています。](visual-slide-transition-1f705a740cf6.svg)](visual-slide-transition-1f705a740cf6.svg)

*この共通サンプルは各スライドに 750 ms の Fade トランジションを設定し、別途 5 000 ms の自動進行を有効にしています。トランジション期間は効果を制御し、進行はスライドから離れるタイミングを制御します。これらのバーは実測されたタイムラインではなく、設定を示す概略です。*
<!-- visual-explanation:slide-transition:end -->

### **すべてのスライドに同一期間を適用する**

一定のペースを維持するために、すべてのスライドに同じ効果と正確な期間を適用します。この例は `input.pptx` を読み込み、[TransitionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitiontype/) から Fade を選択し、各トランジションに 750 ミリ秒の期間を設定します。自動進行は 5 000 ミリ秒後に有効にし、マウスクリックによる進行は無効にして、結果を PPTX として保存します。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    for (ISlide slide : presentation.getSlides()) {
        ISlideShowTransition transition = slide.getSlideShowTransition();
        transition.setType(TransitionType.Fade);
        transition.setDuration(750);

        // 効果の期間とは独立して自動進行を設定します。
        transition.setAdvanceAfter(true);
        transition.setAdvanceAfterTime(5000);
        transition.setAdvanceOnClick(false);
    }

    presentation.save("precise-transitions.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **個別スライドに異なる期間を設定する**

スライドごとに異なる効果期間を使用できます。たとえば、タイトルスライドには短いトランジションを、セクション導入スライドには長いトランジションを設定します。この例は最初のスライドに 500 ミリ秒、2 番目のスライドに 1 200 ミリ秒を設定します。`input.pptx` に少なくとも 2 枚のスライドが必要です。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    if (presentation.getSlides().size() >= 2) {
        ISlideShowTransition firstTransition = presentation.getSlides().get_Item(0).getSlideShowTransition();
        firstTransition.setType(TransitionType.Fade);
        firstTransition.setDuration(500);

        ISlideShowTransition secondTransition = presentation.getSlides().get_Item(1).getSlideShowTransition();
        secondTransition.setType(TransitionType.Push);
        secondTransition.setDuration(1200);

        presentation.save("individual-transition-durations.pptx", SaveFormat.Pptx);
    } else {
        System.out.println("The input presentation must contain at least two slides.");
    }
} finally {
    presentation.dispose();
}
```

### **アニメーション出力とトランジションを連携させる**

[animated GIF](/slides/ja/java/convert-powerpoint-to-animated-gif/)、[HTML5 プレゼンテーション](/slides/ja/java/export-to-html5/)、または [video](/slides/ja/java/convert-powerpoint-to-video/) を作成する際は、エクスポート前に正確なトランジション期間を設定して意図したペースに合わせます。たとえば、シーン間に 600 ミリ秒のフェードを使用し、各スライドの進行遅延を個別に調整してナレーションやコンテンツの時間を確保します。

GIF やビデオの場合は、フレームレートと効果期間を合わせます。600 ミリ秒は 30 fps の場合 18 フレームに相当します。HTML5 では、エクスポート設定でアニメーション トランジションを有効にします。使用するエクスポート形式がサポートする効果とタイミング オプションを確認し、出力をプレビューして同期を確認してください。

### **既存のトランジション期間を読み取る**

トランジションを変更する前に [getDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getDuration--) を呼び出して、明示的な値が保存されているか確認します。`-1` は明示的な期間が設定されていないことを意味し、非負の値はミリ秒単位の保存期間を示します。未設定の値は再生時に計算された期間ではありません。Aspose.Slides はトランジションタイプと [getSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getSpeed--) の値から期間を算出します。トランジションタイプを設定すると期間が初期化されることがあるので、まず元の設定を確認してください。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    for (ISlide slide : presentation.getSlides()) {
        ISlideShowTransition transition = slide.getSlideShowTransition();
        int duration = transition.getDuration();

        if (duration >= 0) {
            System.out.println("Slide " + slide.getSlideNumber() + ": stored transition duration is " + duration + " ms.");
        } else {
            System.out.println("Slide " + slide.getSlideNumber() + ": no explicit duration; timing depends on transition type " + transition.getType() + " and speed " + transition.getSpeed() + ".");
        }
    }
} finally {
    presentation.dispose();
}
```

## **Morph トランジション**

Morph トランジションは、連続するスライド間のオブジェクトの変化をアニメーション化します。シンプルな Morph 効果を作成するには、スライドをクローンし、クローン上のオブジェクトを移動またはサイズ変更し、2 枚目のスライドに Morph トランジションを適用します。これにより、元の状態と変更後の状態の間で対応するオブジェクトがアニメーションされます。

次の例は、テキストの長方形があるスライドを作成し、スライドをクローンしてクローン上の長方形の位置とサイズを変更します。2 枚目のスライドの [TransitionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitiontype/) 列挙体で Morph を選択します。Morph をサポートするプレゼンテーション ビューアで保存ファイルを開くと、スライドショー中に効果が確認できます。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide firstSlide = presentation.getSlides().get_Item(0);
    IAutoShape rectangle = firstSlide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 400, 100);
    rectangle.getTextFrame().setText("Morph transition");

    ISlide secondSlide = presentation.getSlides().addClone(firstSlide);
    IShape movedRectangle = secondSlide.getShapes().get_Item(0);
    movedRectangle.setX(movedRectangle.getX() + 100);
    movedRectangle.setY(movedRectangle.getY() + 50);
    movedRectangle.setWidth(movedRectangle.getWidth() - 200);
    movedRectangle.setHeight(movedRectangle.getHeight() - 10);

    secondSlide.getSlideShowTransition().setType(TransitionType.Morph);

    presentation.save("morph-transition.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Morph トランジションのタイプ**

[TransitionMorphType](https://reference.aspose.com/slides/java/com.aspose.slides/transitionmorphtype/) 列挙体は、Morph がコンテンツを照合しアニメーション化する方法を制御します。

- [ByObject](https://reference.aspose.com/slides/java/com.aspose.slides/transitionmorphtype/#ByObject) は各形状を全体として扱います。
- [ByWord](https://reference.aspose.com/slides/java/com.aspose.slides/transitionmorphtype/#ByWord) は可能な場合に単語単位でテキストを照合してアニメーション化します。
- [ByChar](https://reference.aspose.com/slides/java/com.aspose.slides/transitionmorphtype/#ByChar) は可能な場合に文字単位でテキストを照合してアニメーション化します。

[setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-) で Morph を選択し、[getValue](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getValue--) にアクセスして取得した値から [IMorphTransition](https://reference.aspose.com/slides/java/com.aspose.slides/imorphtransition/) インターフェイスを取得し、[setMorphType](https://reference.aspose.com/slides/java/com.aspose.slides/imorphtransition/#setMorphType-int-) メソッドで照合モードを選択します。

この例は、前節で作成したプレゼンテーションを開き、2 枚目のスライドで単語ベースの Morph アニメーションを設定します。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("morph-transition.pptx");
try {
    if (presentation.getSlides().size() >= 2) {
        ISlideShowTransition transition = presentation.getSlides().get_Item(1).getSlideShowTransition();
        transition.setType(TransitionType.Morph);
        ITransitionValueBase transitionValue = transition.getValue();

        if (transitionValue instanceof IMorphTransition) {
            IMorphTransition morphTransition = (IMorphTransition) transitionValue;
            morphTransition.setMorphType(TransitionMorphType.ByWord);
            presentation.save("morph-by-word.pptx", SaveFormat.Pptx);
        } else {
            System.out.println("Morph transition options are unavailable.");
        }
    } else {
        System.out.println("The input presentation must contain at least two slides.");
    }
} finally {
    presentation.dispose();
}
```

## **トランジション効果の設定**

一部のトランジションは、方向やブラックスクリーンから開始するかどうかなど、追加オプションを公開します。利用可能なオプションは、[setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-) で選択したトランジションに依存します。タイプを最初に設定し、[getValue](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getValue--) から適切なインターフェイスを使用します。

次の例は、`input.pptx` の最初のスライドに Cut トランジションを適用します。[IOptionalBlackTransition](https://reference.aspose.com/slides/java/com.aspose.slides/ioptionalblacktransition/) を介して [setFromBlack](https://reference.aspose.com/slides/java/com.aspose.slides/ioptionalblacktransition/#setFromBlack-boolean-) を呼び出し、トランジションをブラック画面から開始させます。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    ISlideShowTransition transition = presentation.getSlides().get_Item(0).getSlideShowTransition();
    transition.setType(TransitionType.Cut);
    ITransitionValueBase transitionValue = transition.getValue();

    if (transitionValue instanceof IOptionalBlackTransition) {
        IOptionalBlackTransition cutTransition = (IOptionalBlackTransition) transitionValue;
        cutTransition.setFromBlack(true);
        presentation.save("cut-from-black.pptx", SaveFormat.Pptx);
    } else {
        System.out.println("Cut transition options are unavailable.");
    }
} finally {
    presentation.dispose();
}
```

## **FAQ**

**スライド トランジションの再生速度を制御できますか？**

はい。ミリ秒単位で正確な効果時間が必要な場合は、[setDuration](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setDuration-int-) を使用してください。事前定義された [TransitionSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/transitionspeed/) カテゴリ（Slow、Medium、Fast）で十分で、明示的な期間が設定されていない場合は、[setSpeed](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSpeed-int-) を使用します。これらの設定は自動進行遅延とは無関係にトランジション効果を制御します。

**トランジションにオーディオを添付してループ再生できますか？**

はい。[setSound](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSound-com.aspose.slides.IAudio-) で埋め込みオーディオを設定し、[TransitionSoundMode](https://reference.aspose.com/slides/java/com.aspose.slides/transitionsoundmode/) 列挙体の StartSound を [setSoundMode](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSoundMode-int-) に渡し、[setSoundLoop](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setSoundLoop-boolean-) に `true` を設定してループを有効にします。オーディオはスライドショー内の次のサウンド イベントまでループします。

**すべてのスライドに同じトランジションを適用する最も簡単な方法は？**

プレゼンテーションの [getSlides](https://reference.aspose.com/slides/java/com.aspose.slides/presentation/#getSlides--) コレクションをループし、各スライドのトランジションに同じ値で [setType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#setType-int-) を呼び出します。タイミングや効果オプションも同じループ内で設定すれば、スライド全体で一貫した動作が保たれます。

**スライド上で現在設定されているトランジションを確認するには？**

スライドの [getSlideShowTransition](https://reference.aspose.com/slides/java/com.aspose.slides/ibaseslide/#getSlideShowTransition--) の結果に対して [getType](https://reference.aspose.com/slides/java/com.aspose.slides/islideshowtransition/#getType--) を呼び出します。返されるのは [TransitionType](https://reference.aspose.com/slides/java/com.aspose.slides/transitiontype/) 列挙体の値です。None はトランジション効果が適用されていないことを意味します。