---
title: Android でのプレゼンテーションのスライド遷移の管理
linktitle: スライド遷移
type: docs
weight: 80
url: /ja/androidjava/slide-transition/
keywords:
- スライド遷移
- スライド遷移の追加
- スライド遷移の適用
- 高度なスライド遷移
- モーフ遷移
- 遷移タイプ
- 遷移効果
- PowerPoint
- OpenDocument
- プレゼンテーション
- Android
- Java
- Aspose.Slides
description: "Aspose.Slides for Android via Java を使用してスライド遷移を適用し、自動スライド進行を構成し、Morph やその他の遷移効果をカスタマイズします。"
---
## **概要**

スライド遷移はスライドショー中にスライドがどのように表示されるかを制御します。Aspose.Slides for Android via Java を使用すると、各スライドに遷移効果を選択し、マウスクリックまたはタイマーによる進行を設定し、効果固有のオプションを調整できます。この記事では、Java のサンプルを使用して遷移を適用し、正確な遷移時間を設定し、スライドのタイミングを管理し、2 つのスライド間で Morph 遷移を作成する方法を示します。サンプルは設定を PPTX ファイルに保存する方法も示しています。

## **スライド遷移の追加**

遷移を適用するには、[Presentation](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presentation/) クラスでプレゼンテーションを読み込み、[getSlideShowTransition](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibaseslide/#getSlideShowTransition--) でスライドの遷移設定にアクセスします。[setType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#setType-int-) に [TransitionType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/transitiontype/) 列挙体から値を指定し、プレゼンテーションを保存します。

次の例は、最初のスライドに Circle 遷移を、2 番目のスライドに Comb 遷移を適用します。`input.pptx` ファイルは少なくとも 2 枚のスライドが必要です。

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

## **ホイール遷移**

[IWheelTransition](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iwheeltransition/) の [setSpokes](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iwheeltransition/#setSpokes-long-) メソッドは、目的スライドを表示する放射状セクタの数を制御します。まず [TransitionType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/transitiontype/) から Wheel を選び、[setType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#setType-int-) でスライドの遷移タイプを設定し、続いて [getValue](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#getValue--) を [IWheelTransition](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iwheeltransition/) として取得します。

この例は、黒いスライドと金色の矩形スライドの 2 組を作成します。目的スライドはそれぞれスポーク数 1 と 8 を使用し、同じ速度を [setSpeed](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#setSpeed-int-) で設定し、[setDuration](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#setDuration-int-) で 8,000 ミリ秒の明示的な期間を設定して差異が分かりやすくしています。

```java
import android.graphics.Color;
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
    int gold = Color.rgb(255, 215, 0);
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

出力されたプレゼンテーションを PowerPoint で開き、スライドショーを実行します。スライド 1 から 2、続いてスライド 3 から 4 に進めます。PowerPoint の再生では、スポーク数 1 の場合は時計回りに 1 回のスイープでスライドが表示され、スポーク数 8 の場合は同時に 8 つの放射状セクタで表示されます。目的コンテンツと遷移のタイミングは同一なので、違いは表示セクタの数だけです。

## **フライトスルー方向とバウンスの設定**

目的スライドで [setType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#setType-int-) に `TransitionType.Flythrough` を指定し、[getValue](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#getValue--) の結果を [IFlyThroughTransition](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iflythroughtransition/) にキャストします。選択したタイプに応じて利用できる設定が決まります。[TransitionInOutDirectionType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/transitioninoutdirectiontype/) から `In` または `Out` を [setDirection](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iflythroughtransition/#setDirection-int-) に渡して移動方向を決め、[setBounce](https://reference.aspose.com/slides/androidjava/com.aspose.slides/iflythroughtransition/#setBounce-boolean-) に `true` を渡すとバウンスが追加されます。

例では、矩形スライドと円スライドを作成し、ペアを複製します。両方の遷移は内部方向で、長さは 2 秒です。2 番目のペアだけがバウンス付きです。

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

`flythrough.pptx` を PowerPoint で開き **F5** キーでスライドショーを開始します。スライド 1 から 2 に進めるとバウンスなしの動きを、スライド 3 から 4 に進めるとバウンス付きの動きを確認できます。静止画像は形状が静止しているだけです。

![左側がバウンスなし、右側がバウンスありの内部フライトスルー遷移の PowerPoint 再生](flythrough-bounce.gif)

## **Reveal 遷移でのブラックフェード**

目的スライドの遷移タイプを Reveal に設定し、[IRevealTransition](https://reference.aspose.com/slides/androidjava/com.aspose.slides/irevealtransition/) の設定で [setThroughBlack](https://reference.aspose.com/slides/androidjava/com.aspose.slides/irevealtransition/#setThroughBlack-boolean-) を呼び出します。例では、ティールの元スライドとコーラルの目的スライドを作成し、両方を複製します。各ペアは同じ 2 秒の Reveal 遷移を使用し、2 番目のペアだけがブラックフェードを行います。

```java
import android.graphics.Color;
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide source = presentation.getSlides().get_Item(0);
    ISlide destination = presentation.getSlides().addClone(source);
    ISlide[] slides = { source, destination };
    int[] backgrounds = { Color.rgb(0, 128, 128), Color.rgb(255, 127, 80) };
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

保存されたプレゼンテーションを PowerPoint で開き、スライドショーを開始します。スライド 1 → 2 ではティールが直接コーラルにフェードします。続いてスライド 3 → 4 へ進めると、画面が一瞬ほぼ黒くなってからコーラルが表示されます。両方のスライドは元の背景色を保持します。

下の行は 0.5 秒間隔でキャプチャしたフレームです。各行の中央フレームを比較して効果を確認してください。

![上段がブラックフェード無効、下段が有効の PowerPoint 再生。下段のみがほぼ黒を通過します](reveal-through-black.png)

## **高度なスライド遷移の追加**

スライドが画面に表示される時間やマウスクリックでスライドショーを進めるかどうかを設定できます。以下のメソッドでこの動作を制御します。

- [setAdvanceOnClick](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#setAdvanceOnClick-boolean-) はマウスクリックで進められるようにします。
- [setAdvanceAfter](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#setAdvanceAfter-boolean-) は自動進行を有効にします。
- [setAdvanceAfterTime](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#setAdvanceAfterTime-long-) は自動進行までの遅延時間（ミリ秒）を指定します。

クリックとタイマーの両方を有効にすると、クリックでもタイマーでもスライドを進められます。タイマーだけを使用する場合は [setAdvanceOnClick](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#setAdvanceOnClick-boolean-) に `false` を渡します。遅延はスライドショーが進むタイミングを決めるもので、視覚的な遷移効果の長さは設定しません。

この例は最初の 3 スライドに異なる効果を割り当て、3、5、7 秒後に自動進行するように設定します。マウスクリックでもこれらのスライドは進められます。`input.pptx` は少なくとも 3 枚のスライドが必要です。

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

タイマー進行が有効かチェックするには [getAdvanceAfter](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#getAdvanceAfter--) を呼びます。遅延が保存されているだけではタイマーがアクティブであることを意味しません。

次の例は上記で保存したファイルを開き、各スライドのタイマーが有効か報告し、2 秒以上の遅延が設定されたスライドの自動進行を無効にし、代わりにクリック進行を有効にして設定を保存します。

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

## **遷移タイミングを正確に制御する**

[setDuration](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#setDuration-int-) を使用して遷移効果の正確な長さ（ミリ秒）を指定します。スライドの [getSlideShowTransition](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibaseslide/#getSlideShowTransition--) メソッドを通じて、これらの設定は [ISlideShowTransition](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/) で取得できます。

| Method | Purpose |
| --- | --- |
| [setDuration](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#setDuration-int-) | 遷移効果そのものの長さ（ミリ秒）を設定します。 |
| [setAdvanceAfterTime](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#setAdvanceAfterTime-long-) | スライドが自動的に進むまでの遅延時間（ミリ秒）を設定します。タイマーを有効にするには [setAdvanceAfter](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#setAdvanceAfter-boolean-) に `true` を渡します。 |
| [setSpeed](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#setSpeed-int-) | [TransitionSpeed](https://reference.aspose.com/slides/androidjava/com.aspose.slides/transitionspeed/) の列挙体から速度カテゴリ（Slow、Medium、Fast）を選択します。正確な期間が指定されていない場合に使用されます。 |

[setDuration](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#setDuration-int-) は遷移効果だけを制御し、スライドが画面に表示され続ける時間は決定しません。自動進行の遅延は別途設定します。明示的な期間が設定されていない場合、Aspose.Slides は遷移タイプと [getSpeed](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#getSpeed--) の値から効果の長さを算出します。

<!-- visual-explanation:slide-transition:start -->
[![750 ms の遷移期間と 5 000 ms の自動進行設定を示す個別のバー。](visual-slide-transition-1f705a740cf6.svg)](visual-slide-transition-1f705a740cf6.svg)

*この例は各スライドに 750 ms の Fade 遷移を設定し、別途自動進行を 5 000 ms 後に有効にしています。遷移期間は効果を制御し、進行はスライドを離れるタイミングを制御します。これらのバーは実測タイムラインではなく概念的な設定を示しています。*
<!-- visual-explanation:slide-transition:end -->

### **すべてのスライドに同じ期間を適用する**

一定のリズムを保つために、すべてのスライドに同じ効果と正確な期間を適用します。この例は `input.pptx` を読み込み、[TransitionType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/transitiontype/) から Fade を選択し、各遷移に 750 ミリ秒の期間を設定します。自動進行は 5 000 ミリ秒後に有効にし、マウスクリックによる進行は無効にして PPTX として保存します。

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("input.pptx");
try {
    for (ISlide slide : presentation.getSlides()) {
        ISlideShowTransition transition = slide.getSlideShowTransition();
        transition.setType(TransitionType.Fade);
        transition.setDuration(750);

        // エフェクトの期間とは独立して自動進行を設定します。
        transition.setAdvanceAfter(true);
        transition.setAdvanceAfterTime(5000);
        transition.setAdvanceOnClick(false);
    }

    presentation.save("precise-transitions.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **スライドごとに異なる期間を設定する**

スライドごとに異なる効果期間を設定できます。例として、タイトルスライドには短い遷移、セクション導入スライドには長い遷移を使用します。この例は最初のスライドに 500 ミリ秒、2 番目のスライドに 1 200 ミリ秒の期間を設定します。`input.pptx` は少なくとも 2 枚のスライドが必要です。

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

### **アニメーション出力と遷移を連携させる**

[animated GIF](/slides/ja/androidjava/convert-powerpoint-to-animated-gif/) や [HTML5 プレゼンテーション](/slides/ja/androidjava/export-to-html5/)、[ビデオ](/slides/ja/androidjava/convert-powerpoint-to-video/) を作成する際は、エクスポート前に正確な遷移期間を設定して意図したリズムに合わせます。例として、シーン間に 600 ミリ秒のフェードを使用し、各スライドの進行遅延はナレーションやコンテンツに合わせて個別に調整します。

GIF とビデオの場合は、フレームレートと効果期間を合わせます。600 ミリ秒は 30 fps で 18 フレームに相当します。HTML5 ではエクスポート設定でアニメーション遷移を有効にします。使用するエクスポート形式がサポートする効果とタイミングオプションを確認し、出力をプレビューして同期を確認してください。

### **既存の遷移期間を読み取る**

遷移を変更する前に [getDuration](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#getDuration--) を呼び出して、明示的な値が保存されているか確認します。`-1` は明示的な期間が設定されていないことを示し、0 以上の値はミリ秒単位の保存期間を示します。未設定の値は再生時に計算された期間ではなく、Aspose.Slides は遷移タイプと [getSpeed](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#getSpeed--) の値から期間を算出します。遷移タイプを設定すると期間が初期化されることがあるため、元の設定をまず確認してください。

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

## **Morph 遷移**

Morph 遷移は連続するスライド間のオブジェクト変更をアニメーション化します。シンプルな Morph 効果を作成するには、スライドを複製し、複製スライド上のオブジェクトを移動またはサイズ変更し、2 番目のスライドに Morph 遷移を適用します。これにより、元の状態と変更後の状態の間で対応するオブジェクトがアニメーションします。

以下の例はテキスト矩形を含むスライドを作成し、スライドを複製して複製上の矩形の位置とサイズを変更します。その後、2 番目のスライドの [TransitionType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/transitiontype/) 列挙体から Morph を選択します。Morph をサポートするプレゼンテーションビューアで保存ファイルを開くと、スライドショー中に効果を確認できます。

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

## **Morph 遷移タイプ**

[TransitionMorphType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/transitionmorphtype/) 列挙体は Morph がコンテンツを一致させアニメーション化する方法を制御します。

- [ByObject](https://reference.aspose.com/slides/androidjava/com.aspose.slides/transitionmorphtype/#ByObject) は各シェイプを全体のオブジェクトとして扱います。
- [ByWord](https://reference.aspose.com/slides/androidjava/com.aspose.slides/transitionmorphtype/#ByWord) は可能な限り単語単位でテキストを一致させてアニメーションします。
- [ByChar](https://reference.aspose.com/slides/androidjava/com.aspose.slides/transitionmorphtype/#ByChar) は可能な限り文字単位でテキストを一致させてアニメーションします。

Morph を選択するには、[setType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#setType-int-) で Morph を設定し、[getValue](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#getValue--) で取得した値を [IMorphTransition](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imorphtransition/) インターフェイスにキャストします。その後、[setMorphType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/imorphtransition/#setMorphType-int-) メソッドで一致モードを選択します。

この例は前節で作成したプレゼンテーションを開き、2 番目のスライドで単語ベースの Morph アニメーションを設定します。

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

## **遷移効果の設定**

一部の遷移は方向や黒画面から開始するかどうかなど、追加オプションを提供します。利用できるオプションは [setType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#setType-int-) で選択した遷移に依存します。まずタイプを設定し、続いて [getValue](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#getValue--) から取得した適切なインターフェイスを使用します。

以下の例は `input.pptx` の最初のスライドに Cut 遷移を適用します。[IOptionalBlackTransition](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioptionalblacktransition/) を介して [setFromBlack](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioptionalblacktransition/#setFromBlack-boolean-) を呼び出し、遷移を黒画面から開始するようにします。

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

**スライド遷移の再生速度を制御できますか？**

はい。ミリ秒単位で正確な効果時間が必要な場合は [setDuration](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#setDuration-int-) を使用してください。事前定義された [TransitionSpeed](https://reference.aspose.com/slides/androidjava/com.aspose.slides/transitionspeed/) カテゴリ（Slow、Medium、Fast）で十分な場合は、明示的な期間が設定されていないときに [setSpeed](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#setSpeed-int-) を使用します。これらの設定は自動進行遅延とは独立して遷移効果を制御します。

**遷移にオーディオを添付してループさせることはできますか？**

はい。[setSound](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#setSound-com.aspose.slides.IAudio-) で埋め込みオーディオを割り当て、[TransitionSoundMode](https://reference.aspose.com/slides/androidjava/com.aspose.slides/transitionsoundmode/) 列挙体の StartSound を [setSoundMode](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#setSoundMode-int-) に渡し、[setSoundLoop](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#setSoundLoop-boolean-) に `true` を設定します。オーディオは次のサウンドイベントが発生するまでループします。

**すべてのスライドに同じ遷移を適用する最速の方法は？**

プレゼンテーションの [getSlides](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presentation/#getSlides--) コレクションをループし、各スライドの遷移に対して同じ値で [setType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#setType-int-) を呼び出します。同じループ内でタイミングや効果オプションも設定すると、スライド全体で動作が一貫します。

**スライドに現在設定されている遷移を確認するには？**

スライドの [getSlideShowTransition](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ibaseslide/#getSlideShowTransition--) の結果に対して [getType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/islideshowtransition/#getType--) を呼び出します。戻り値は [TransitionType](https://reference.aspose.com/slides/androidjava/com.aspose.slides/transitiontype/) 列挙体の値で、None は遷移効果が適用されていないことを示します。