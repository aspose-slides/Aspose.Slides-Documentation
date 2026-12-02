---
title: JavaScript を使用してプレゼンテーションのスライド トランジションを管理する
linktitle: スライド トランジション
type: docs
weight: 80
url: /ja/nodejs-java/slide-transition/
keywords:
- スライド トランジション
- スライド トランジションの追加
- スライド トランジションの適用
- 高度なスライド トランジション
- モーフ トランジション
- トランジション タイプ
- トランジション 効果
- PowerPoint
- OpenDocument
- プレゼンテーション
- Node.js
- JavaScript
- Aspose.Slides
description: "Aspose.Slides for Node.js via Java を使用して、スライド トランジションを適用し、自動スライド進行を構成し、Morph やその他のトランジション効果をカスタマイズします。"
---
## **概要**

スライド トランジションは、スライドショー中にスライドが表示される方法を制御します。Aspose.Slides for Node.js via Java を使用すると、各スライドにトランジション効果を選択し、マウスクリックまたはタイマーによる進行を設定し、効果固有のオプションを調整できます。本記事では、JavaScript のサンプルを使用してトランジションを適用し、正確なトランジション時間を設定し、スライドタイミングを管理し、2 つのスライド間にモーフ トランジションを作成します。サンプルは設定を PPTX ファイルに保存する方法も示しています。

## **スライド トランジションの追加**

トランジションを適用するには、[Presentation](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presentation/) クラスでプレゼンテーションを読み込み、[getSlideShowTransition](https://reference.aspose.com/slides/nodejs-java/aspose.slides/baseslide/#getSlideShowTransition) を介してスライドのトランジション設定にアクセスします。[TransitionType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/transitiontype/) 列挙体の値とともに [setType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setType) を使用し、プレゼンテーションを保存します。

以下の例は、最初のスライドに Circle トランジションを、2 番目のスライドに Comb トランジションを適用します。少なくとも 2 枚のスライドがある `input.pptx` ファイルを使用してください。

```javascript
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation("input.pptx");
try {
    if (presentation.getSlides().size() >= 2) {
        presentation.getSlides().get_Item(0).getSlideShowTransition().setType(slides.TransitionType.Circle);
        presentation.getSlides().get_Item(1).getSlideShowTransition().setType(slides.TransitionType.Comb);

        presentation.save("slide-transitions.pptx", slides.SaveFormat.Pptx);
    } else {
        console.log("The input presentation must contain at least two slides.");
    }
} finally {
    presentation.dispose();
}
```

## **ホイール トランジション**

[WheelTransition](https://reference.aspose.com/slides/nodejs-java/aspose.slides/wheeltransition/) の [setSpokes](https://reference.aspose.com/slides/nodejs-java/aspose.slides/wheeltransition/#setSpokes) メソッドは、目的のスライドを表示する放射状セクタの数を制御します。まず、[TransitionType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/transitiontype/) から [setType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setType) を使用してスライドのトランジションタイプを Wheel に設定し、次に [WheelTransition](https://reference.aspose.com/slides/nodejs-java/aspose.slides/wheeltransition/) として [getValue](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#getValue) にアクセスします。

この例では、黒いスライドの後に金色の長方形があるスライドという 2 つの同一ペアを作成します。目的スライドはスピーク数 1 と 8 を使用し、[setSpeed](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setSpeed) で同じ速度を設定し、[setDuration](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setDuration) で 8,000 ミリ秒の明示的な期間を設定して差異を観察しやすくしています。

```javascript
const java = require("java");
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation();
try {
    const slideWidth = presentation.getSlideSize().getSize().getWidth();
    const slideHeight = presentation.getSlideSize().getSize().getHeight();

    const blackSlide = presentation.getSlides().get_Item(0);
    blackSlide.getShapes().clear();
    blackSlide.getBackground().setType(java.newByte(slides.BackgroundType.OwnBackground));
    blackSlide.getBackground().getFillFormat().setFillType(java.newByte(slides.FillType.Solid));
    const black = java.newInstanceSync("java.awt.Color", 0, 0, 0);
    blackSlide.getBackground().getFillFormat().getSolidFillColor().setColor(black);

    const destinationSlide = presentation.getSlides().addClone(blackSlide);
    const rectangle = destinationSlide.getShapes().addAutoShape(slides.ShapeType.Rectangle, 0, 0, slideWidth, slideHeight);
    rectangle.getFillFormat().setFillType(java.newByte(slides.FillType.Solid));
    const gold = java.newInstanceSync("java.awt.Color", 255, 215, 0);
    rectangle.getFillFormat().getSolidFillColor().setColor(gold);
    rectangle.getTextFrame().setText("Wheel transition");

    presentation.getSlides().addClone(blackSlide);
    presentation.getSlides().addClone(destinationSlide);

    const spokeCounts = [1, 8];
    for (let i = 0; i < spokeCounts.length; i++) {
        const transition = presentation.getSlides().get_Item(i * 2 + 1).getSlideShowTransition();
        transition.setType(slides.TransitionType.Wheel);
        const wheelTransition = transition.getValue();
        wheelTransition.setSpokes(java.newLong(spokeCounts[i]));
        transition.setSpeed(slides.TransitionSpeed.Slow);
        transition.setDuration(8000);
    }

    presentation.save("wheel-transitions.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

PowerPoint で出力プレゼンテーションを開き、スライドショーを実行します。スライド 1 からスライド 2、続いてスライド 3 からスライド 4 に進みます。PowerPoint の再生では、スピーク数 1 が時計回りの 1 回のスイープでスライドを表示し、スピーク数 8 が 8 本の放射状セクタで同時に表示します。目的のコンテンツとトランジションのタイミングは同一なので、違いは表示セクタの数だけです。

## **Flythrough の方向とバウンスの設定**

目的スライドで、[setType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setType) に `slides.TransitionType.Flythrough` を渡してから [getValue](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#getValue) で [FlyThroughTransition](https://reference.aspose.com/slides/nodejs-java/aspose.slides/flythroughtransition/) 設定にアクセスします。選択したタイプに応じて利用可能な設定が決まります。[TransitionInOutDirectionType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/transitioninoutdirectiontype/) の `In` または `Out` を [setDirection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/flythroughtransition/#setDirection) に渡して移動方向を選択します。`true` を [setBounce](https://reference.aspose.com/slides/nodejs-java/aspose.slides/flythroughtransition/#setBounce) に渡すとバウンスが追加されます。

この例では、長方形があるスライドと円があるスライドを作成し、ペアをクローンします。両方のトランジションは内部方向で、2 秒間持続します。2 番目だけバウンスがあります。

```javascript
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation();
try {
    const source = presentation.getSlides().get_Item(0);
    const destination = presentation.getSlides().addEmptySlide(source.getLayoutSlide());
    source.getShapes().addAutoShape(slides.ShapeType.Rectangle, 50, 100, 240, 150);
    destination.getShapes().addAutoShape(slides.ShapeType.Ellipse, 380, 200, 200, 200);

    presentation.getSlides().addClone(source);
    const destinationWithBounce = presentation.getSlides().addClone(destination);

    for (const slide of [destination, destinationWithBounce]) {
        const transition = slide.getSlideShowTransition();
        transition.setType(slides.TransitionType.Flythrough);
        transition.setDuration(2000);

        const flythrough = transition.getValue();
        flythrough.setDirection(slides.TransitionInOutDirectionType.In);
        flythrough.setBounce(slide === destinationWithBounce);
    }

    presentation.save("flythrough.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`flythrough.pptx` を PowerPoint で開き、**F5** キーでスライドショーを開始します。スライド 1 からスライド 2 に進むとバウンスなしの動きを、スライド 3 からスライド 4 に進むとバウンス付きの動きを確認できます。静止画像は形状が止まっているだけです。

![左側がバウンスなし、右側がバウンスありの内部 Flythrough トランジションの PowerPoint 再生を並べて表示したもの。](flythrough-bounce.gif)

## **Reveal トランジションによるブラックフェードスルー**

目的スライドのトランジションタイプを Reveal に設定し、[RevealTransition](https://reference.aspose.com/slides/nodejs-java/aspose.slides/revealtransition/) 設定の上で [setThroughBlack](https://reference.aspose.com/slides/nodejs-java/aspose.slides/revealtransition/#setThroughBlack) を呼び出します。この例では、ターコイズのソーススライドとコーラルの目的スライドを作成し、両方をクローンします。各ペアは同じ 2 秒間の Reveal トランジションを使用しますが、2 番目のペアだけがブラックフェードを行います。

```javascript
const java = require("java");
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation();
try {
    const source = presentation.getSlides().get_Item(0);
    const destination = presentation.getSlides().addClone(source);
    const teal = java.newInstanceSync("java.awt.Color", 0, 128, 128);
    const coral = java.newInstanceSync("java.awt.Color", 255, 127, 80);

    for (const [slide, color, label] of [[source, teal, "Source"], [destination, coral, "Destination"]]) {
        slide.getBackground().setType(java.newByte(slides.BackgroundType.OwnBackground));
        const fill = slide.getBackground().getFillFormat();
        fill.setFillType(java.newByte(slides.FillType.Solid));
        fill.getSolidFillColor().setColor(color);

        const shape = slide.getShapes().addAutoShape(slides.ShapeType.Rectangle, 160, 180, 400, 130);
        const textFrame = shape.getTextFrame();
        textFrame.setText(label);
        textFrame.getParagraphs().get_Item(0).getPortions().get_Item(0).getPortionFormat().setFontHeight(44);
    }

    presentation.getSlides().addClone(source);
    const clonedDestination = presentation.getSlides().addClone(destination);
    for (const slide of [destination, clonedDestination]) {
        const transition = slide.getSlideShowTransition();
        transition.setType(slides.TransitionType.Reveal);
        transition.setSpeed(slides.TransitionSpeed.Slow);
        transition.setDuration(2000);

        const reveal = transition.getValue();
        reveal.setDirection(slides.TransitionLeftRightDirectionType.Left);
        reveal.setThroughBlack(slide === clonedDestination);
    }

    presentation.save("reveal-transitions.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

保存したプレゼンテーションを PowerPoint で開き、スライドショーを開始します。スライド 1 からスライド 2 に進むとターコイズが直接コーラルにフェードします。続いてスライド 3 からスライド 4 に進むと、画面が一瞬ほぼブラックに暗転してからコーラルスライドが表示されます。両スライドは元の背景色を保持します。

以下の行は PowerPoint で 0.5 秒間隔のフレームを示しています。各行の中央フレームを比較して効果を確認してください。

![上段がブラックフェード無効、下段が有効の PowerPoint 再生。下段だけがほぼブラックを通過します。](reveal-through-black.png)

## **高度なスライド トランジションの追加**

スライドが画面に留まる時間や、マウスクリックでスライドショーを進めるかどうかを構成できます。以下のメソッドでこの動作を制御します。

- [setAdvanceOnClick](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setAdvanceOnClick) は、マウスクリックで進めるかを設定します。
- [setAdvanceAfter](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setAdvanceAfter) は自動進行を有効にします。
- [setAdvanceAfterTime](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setAdvanceAfterTime) は自動進行までの遅延（ミリ秒）を指定します。

クリックとタイマーの両方を有効にすると、クリックで進めることも、タイマー待ちで進めることもできます。タイマーのみを使用する場合は、[setAdvanceOnClick](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setAdvanceOnClick) に `false` を渡します。遅延はスライドショーが進むタイミングを決めるもので、ビジュアルなトランジション効果の期間を設定するものではありません。

この例では、最初の 3 枚のスライドに異なる効果を割り当て、3 秒、5 秒、7 秒後に自動進行するように設定します。マウスクリックでもこれらのスライドは進められます。`input.pptx` に少なくとも 3 枚のスライドが必要です。

```javascript
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation("input.pptx");
try {
    if (presentation.getSlides().size() >= 3) {
        const firstTransition = presentation.getSlides().get_Item(0).getSlideShowTransition();
        firstTransition.setType(slides.TransitionType.Circle);
        firstTransition.setAdvanceOnClick(true);
        firstTransition.setAdvanceAfter(true);
        firstTransition.setAdvanceAfterTime(3000);

        const secondTransition = presentation.getSlides().get_Item(1).getSlideShowTransition();
        secondTransition.setType(slides.TransitionType.Comb);
        secondTransition.setAdvanceOnClick(true);
        secondTransition.setAdvanceAfter(true);
        secondTransition.setAdvanceAfterTime(5000);

        const thirdTransition = presentation.getSlides().get_Item(2).getSlideShowTransition();
        thirdTransition.setType(slides.TransitionType.Zoom);
        thirdTransition.setAdvanceOnClick(true);
        thirdTransition.setAdvanceAfter(true);
        thirdTransition.setAdvanceAfterTime(7000);

        presentation.save("advanced-transitions.pptx", slides.SaveFormat.Pptx);
    } else {
        console.log("The input presentation must contain at least three slides.");
    }
} finally {
    presentation.dispose();
}
```

タイマーが有効かどうかを確認するには、[getAdvanceAfter](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#getAdvanceAfter) を呼び出します。遅延だけが保存されていても、タイマーが動作しているとは限りません。

次の例では、上記で保存したファイルを開き、各スライドのタイマーが有効かを報告し、2 秒以上の遅延があるスライドの自動進行を無効にします。そのスライドはクリックで進められるようにし、設定を保存します。

```javascript
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation("advanced-transitions.pptx");
try {
    for (let i = 0; i < presentation.getSlides().size(); i++) {
        const slide = presentation.getSlides().get_Item(i);
        const transition = slide.getSlideShowTransition();

        if (transition.getAdvanceAfter()) {
            console.log("Slide " + slide.getSlideNumber() + ": advance after " + transition.getAdvanceAfterTime() + " ms.");

            if (transition.getAdvanceAfterTime() > 2000) {
                transition.setAdvanceAfter(false);
                transition.setAdvanceOnClick(true);
            }
        }
    }

    presentation.save("adjusted-transitions.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **トランジション タイミングの正確な制御**

[setDuration](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setDuration) を使用して、トランジション効果そのものの長さをミリ秒単位で正確に指定します。スライドの [getSlideShowTransition](https://reference.aspose.com/slides/nodejs-java/aspose.slides/baseslide/#getSlideShowTransition) メソッドは、これらの設定を [SlideShowTransition](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/) を介して公開します。

| メソッド | 目的 |
| --- | --- |
| [setDuration](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setDuration) | トランジション効果そのものの期間をミリ秒で設定します。 |
| [setAdvanceAfterTime](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setAdvanceAfterTime) | スライドが自動的に進むまでの遅延をミリ秒で設定します。タイマーを有効にするには、[setAdvanceAfter](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setAdvanceAfter) に `true` を渡します。 |
| [setSpeed](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setSpeed) | [TransitionSpeed](https://reference.aspose.com/slides/nodejs-java/aspose.slides/transitionspeed/) 列挙体の事前定義された速度カテゴリ（Slow、Medium、Fast）を選択します。正確な期間が指定されていない場合に使用されます。 |

[setDuration](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setDuration) はトランジション効果のみを制御し、スライドが画面に残る時間は決定しません。自動進行の遅延は別途設定してください。明示的な期間が設定されていない場合、Aspose.Slides はトランジションタイプと [getSpeed](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#getSpeed) の値から効果の期間を算出します。

<!-- visual-explanation:slide-transition:start -->
[![750ミリ秒のトランジション期間と5,000ミリ秒の自動進行設定を示す分離バー。](visual-slide-transition-1f705a740cf6.svg)](visual-slide-transition-1f705a740cf6.svg)

*共有サンプルは各スライドに 750 ms の Fade トランジションを与え、別途 5,000 ms の自動進行を有効にしています。トランジション期間は効果を制御し、進行はスライドを離れるタイミングを制御します。これらのバーは測定された総合タイムラインではなく、概念的な設定を示すものです。*
<!-- visual-explanation:slide-transition:end -->

### **すべてのスライドに同じ期間を適用する**

一定のペースを保つために、すべてのスライドに同じ効果と正確な期間を適用します。この例では `input.pptx` を読み込み、[TransitionType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/transitiontype/) から Fade を選択し、各トランジションに 750 ミリ秒の期間を設定します。自動進行は 5,000 ミリ秒後に有効にし、マウスクリックによる進行は無効にして結果を PPTX として保存します。

```javascript
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation("input.pptx");
try {
    for (let i = 0; i < presentation.getSlides().size(); i++) {
        const slide = presentation.getSlides().get_Item(i);
        const transition = slide.getSlideShowTransition();
        transition.setType(slides.TransitionType.Fade);
        transition.setDuration(750);

        // 効果の期間とは独立して自動進行を設定します。
        transition.setAdvanceAfter(true);
        transition.setAdvanceAfterTime(5000);
        transition.setAdvanceOnClick(false);
    }

    presentation.save("precise-transitions.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **個々のスライドに異なる期間を設定する**

スライドごとに異なる効果期間を使用できます。たとえば、タイトルスライドには短いトランジションを、セクション紹介スライドには長いトランジションを設定します。この例では、最初のスライドに 500 ミリ秒、2 番目のスライドに 1,200 ミリ秒を設定します。`input.pptx` に少なくとも 2 枚のスライドが必要です。

```javascript
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation("input.pptx");
try {
    if (presentation.getSlides().size() >= 2) {
        const firstTransition = presentation.getSlides().get_Item(0).getSlideShowTransition();
        firstTransition.setType(slides.TransitionType.Fade);
        firstTransition.setDuration(500);

        const secondTransition = presentation.getSlides().get_Item(1).getSlideShowTransition();
        secondTransition.setType(slides.TransitionType.Push);
        secondTransition.setDuration(1200);

        presentation.save("individual-transition-durations.pptx", slides.SaveFormat.Pptx);
    } else {
        console.log("The input presentation must contain at least two slides.");
    }
} finally {
    presentation.dispose();
}
```

### **アニメーション出力とトランジションを連携させる**

[animated GIF](/slides/ja/nodejs-java/convert-powerpoint-to-animated-gif/)、[HTML5 プレゼンテーション](/slides/ja/nodejs-java/export-to-html5/)、または [video](/slides/ja/nodejs-java/convert-powerpoint-to-video/) を作成する際は、エクスポート前に正確なトランジション期間を設定して意図したペースに合わせます。たとえば、シーン間に 600 ミリ秒のフェードを使用し、各スライドの進行遅延を個別に調整してナレーションやコンテンツの時間を確保します。

GIF とビデオの場合は、フレームレートと効果期間を合わせます。600 ミリ秒は 30 fps で 18 フレームに相当します。HTML5 では、エクスポート設定でアニメーション トランジションを有効にします。選択したエクスポート形式がサポートする効果とタイミングオプションを確認し、出力をプレビューして同期を確認してください。

### **既存のトランジション期間を読み取る**

トランジションを変更する前に [getDuration](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#getDuration) を呼び出して、明示的な値が格納されているか確認します。`-1` は明示的な期間が設定されていないことを意味し、0 以上の値はミリ秒単位の格納期間を示します。未設定の値は再生時間の計算結果ではなく、Aspose.Slides はトランジションタイプと [getSpeed](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#getSpeed) の値から期間を算出します。トランジションタイプを設定すると期間が初期化されることがあるため、最初に元の設定を検査してください。

```javascript
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation("input.pptx");
try {
    for (let i = 0; i < presentation.getSlides().size(); i++) {
        const slide = presentation.getSlides().get_Item(i);
        const transition = slide.getSlideShowTransition();
        const duration = transition.getDuration();

        if (duration >= 0) {
            console.log("Slide " + slide.getSlideNumber() + ": stored transition duration is " + duration + " ms.");
        } else {
            console.log("Slide " + slide.getSlideNumber() + ": no explicit duration; timing depends on transition type " + transition.getType() + " and speed " + transition.getSpeed() + ".");
        }
    }
} finally {
    presentation.dispose();
}
```

## **モーフ トランジション**

モーフ トランジションは、連続するスライド上のオブジェクト間の変化をアニメーション化します。シンプルなモーフ 効果を作成するには、スライドをクローンし、クローン上のオブジェクトを移動またはサイズ変更し、2 番目のスライドにモーフ トランジションを適用します。これにより、元の状態と変更後の状態の間でオブジェクトがアニメーションします。

以下の例では、テキストが入った長方形を持つスライドを作成し、スライドをクローンしてクローン上の長方形の位置とサイズを変更します。その後、2 番目のスライドの [TransitionType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/transitiontype/) 列挙体で Morph を選択します。モーフ に対応したプレゼンテーション ビューアで保存ファイルを開くと、スライドショー中に効果が確認できます。

```javascript
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation();
try {
    const firstSlide = presentation.getSlides().get_Item(0);
    const rectangle = firstSlide.getShapes().addAutoShape(slides.ShapeType.Rectangle, 100, 100, 400, 100);
    rectangle.getTextFrame().setText("Morph transition");

    const secondSlide = presentation.getSlides().addClone(firstSlide);
    const movedRectangle = secondSlide.getShapes().get_Item(0);
    movedRectangle.setX(movedRectangle.getX() + 100);
    movedRectangle.setY(movedRectangle.getY() + 50);
    movedRectangle.setWidth(movedRectangle.getWidth() - 200);
    movedRectangle.setHeight(movedRectangle.getHeight() - 10);

    secondSlide.getSlideShowTransition().setType(slides.TransitionType.Morph);

    presentation.save("morph-transition.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **モーフ トランジションの種類**

[TransitionMorphType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/transitionmorphtype/) 列挙体は、モーフ がコンテンツをどのようにマッチさせてアニメーション化するかを制御します。

- [ByObject](https://reference.aspose.com/slides/nodejs-java/aspose.slides/transitionmorphtype/#ByObject) は各シェイプ全体をオブジェクトとして扱います。
- [ByWord](https://reference.aspose.com/slides/nodejs-java/aspose.slides/transitionmorphtype/#ByWord) は可能な場合に単語単位でテキストをアニメーション化します。
- [ByChar](https://reference.aspose.com/slides/nodejs-java/aspose.slides/transitionmorphtype/#ByChar) は可能な場合に文字単位でテキストをアニメーション化します。

[setType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setType) で Morph を選択し、[getValue](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#getValue) で取得した値は [MorphTransition](https://reference.aspose.com/slides/nodejs-java/aspose.slides/morphtransition/) オブジェクトを提供します。このオブジェクトの [setMorphType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/morphtransition/#setMorphType) メソッドでマッチングモードを選択します。

この例では、前節で作成したプレゼンテーションを開き、2 番目のスライドに単語ベースのモーフ アニメーションを設定します。

```javascript
const java = require("java");
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation("morph-transition.pptx");
try {
    if (presentation.getSlides().size() >= 2) {
        const transition = presentation.getSlides().get_Item(1).getSlideShowTransition();
        transition.setType(slides.TransitionType.Morph);
        const transitionValue = transition.getValue();

        if (java.instanceOf(transitionValue, "com.aspose.slides.IMorphTransition")) {
            transitionValue.setMorphType(slides.TransitionMorphType.ByWord);
            presentation.save("morph-by-word.pptx", slides.SaveFormat.Pptx);
        } else {
            console.log("Morph transition options are unavailable.");
        }
    } else {
        console.log("The input presentation must contain at least two slides.");
    }
} finally {
    presentation.dispose();
}
```

## **トランジション効果の設定**

一部のトランジションは、方向や黒画面から開始するかどうかなどの追加オプションを提供します。利用可能なオプションは、[setType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setType) で選択したトランジションに依存します。まずタイプを設定し、次に [getValue](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#getValue) で取得した適切なトランジション オブジェクトを使用します。

以下の例は、`input.pptx` の最初のスライドに Cut トランジションを適用します。[OptionalBlackTransition](https://reference.aspose.com/slides/nodejs-java/aspose.slides/optionalblacktransition/) を介して [setFromBlack](https://reference.aspose.com/slides/nodejs-java/aspose.slides/optionalblacktransition/#setFromBlack) を呼び出し、トランジションが黒画面から開始するようにします。

```javascript
const java = require("java");
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation("input.pptx");
try {
    const transition = presentation.getSlides().get_Item(0).getSlideShowTransition();
    transition.setType(slides.TransitionType.Cut);
    const transitionValue = transition.getValue();

    if (java.instanceOf(transitionValue, "com.aspose.slides.IOptionalBlackTransition")) {
        transitionValue.setFromBlack(true);
        presentation.save("cut-from-black.pptx", slides.SaveFormat.Pptx);
    } else {
        console.log("Cut transition options are unavailable.");
    }
} finally {
    presentation.dispose();
}
```

## **FAQ**

**スライド トランジションの再生速度を制御できますか？**

はい。ミリ秒単位で正確な効果期間が必要な場合は [setDuration](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setDuration) を使用してください。事前定義された [TransitionSpeed](https://reference.aspose.com/slides/nodejs-java/aspose.slides/transitionspeed/) カテゴリ（Slow、Medium、Fast）で十分で、明示的な期間が設定されていない場合は [setSpeed](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setSpeed) を使用します。これらの設定は自動進行遅延とは独立してトランジション効果を制御します。

**トランジションに音声を添付してループさせることはできますか？**

はい。[setSound](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setSound) で埋め込み音声を割り当て、[TransitionSoundMode](https://reference.aspose.com/slides/nodejs-java/aspose.slides/transitionsoundmode/) 列挙体の StartSound を [setSoundMode](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setSoundMode) に渡し、[setSoundLoop](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setSoundLoop) に `true` を設定してループさせます。音声はスライドショー内の次のサウンド イベントが発生するまでループします。

**すべてのスライドに同じトランジションを適用する最速の方法は？**

プレゼンテーションの [getSlides](https://reference.aspose.com/slides/nodejs-java/aspose.slides/presentation/#getSlides) コレクションをループし、各スライドのトランジションに対して同じ値で [setType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#setType) を呼び出します。同じループ内でタイミングや効果オプションも設定すれば、スライド間で動作を一貫させることができます。

**現在スライドに設定されているトランジションはどのように確認できますか？**

スライドの [getSlideShowTransition](https://reference.aspose.com/slides/nodejs-java/aspose.slides/baseslide/#getSlideShowTransition) の結果に対して [getType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/slideshowtransition/#getType) を呼び出します。返される値は [TransitionType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/transitiontype/) 列挙体の一つで、None はトランジション効果が適用されていないことを示します。