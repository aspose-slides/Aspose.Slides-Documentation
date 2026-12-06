---
title: PHPでカスタム アニメーション 動作を作成および変更
linktitle: カスタム アニメーション
type: docs
weight: 151
url: /ja/php-java/custom-animation/
keywords:
- カスタム アニメーション
- アニメーション 動作
- モーション パス
- PowerPoint
- プレゼンテーション
- PHP
- Aspose.Slides
description: "Aspose.Slides for PHP via Java を使用して、PowerPoint プレゼンテーション内のカスタム アニメーション 動作と編集可能なモーション パスを作成、検査、変更します。"
---
## **概要**

カスタム アニメーション 動作を使用すると、色の変更、図形の回転、編集可能なモーション パスの追従など、アニメーション効果内の個々の操作を制御できます。このガイドでは、動作の作成と組み合わせ、タイミングの構成、既存のアニメーションの検査と変更、そしてプロパティがプレゼンテーションの保存と再オープン後も保持されることを確認する方法を示します。

事前定義された効果やクリック トリガーについては、[Shape Animation](/slides/ja/php-java/shape-animation/) を参照してください。

## **アニメーション モデルの理解**

アニメーションは **Timeline → Sequence → Effect → Behaviors** の階層で構成されます。

- 各スライドには、メイン シーケンスとインタラクティブ シーケンスを含むタイムラインがあります。
- [Sequence](https://reference.aspose.com/slides/php-java/aspose.slides/sequence/) には、異なる図形を対象にできる効果が含まれます。
- [Effect](https://reference.aspose.com/slides/php-java/aspose.slides/effect/) は対象図形、プリセット、サブタイプ、効果のタイミングを識別します。
- [Effect::getBehaviors](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getBehaviors) が返すコレクションには、色の変更、移動、回転、プロパティ設定など、効果を実装する操作が含まれます。

## **個別の動作の作成**

[Sequence::addEffect](https://reference.aspose.com/slides/php-java/aspose.slides/sequence/#addEffect) を呼び出して効果を作成し、[getBehaviors](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getBehaviors) コレクションにアクセスします。プリセットはこのコレクションを自動的に埋めることができます。プリセットを拡張する場合はその操作を保持し、意図的に置き換える場合は [clear](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#clear) を使用します。

[BehaviorFactory](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/) は以下に示す 8 種類の動作を作成します。モーションは [Build a Motion Path](#build-a-motion-path) で取り上げます。各スニペットにはインポート文が含まれ、PHP/Java Bridge と Aspose.Slides PHP ライブラリがロードされていることを前提としています。後の編集例では使用する出力ファイルを明示しています。

### **回転**

[createRotationEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createRotationEffect) を使用して回転を作成します。[getBy](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/#getBy) で相対角度（度）を指定し、[getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/#getFrom) と [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/#getTo) で端点を指定します。

例では Spin 効果を開始点とし、プリセットの操作を 1 つの回転動作に置き換え、継続時間を 2 秒に設定しています。90 度の相対角度は図形の開始向きから 1/4 回転を表すため、開始角度を明示的に指定する必要はありません。

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::Spin, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $rotation = $factory->createRotationEffect();
    $rotation->setBy(90);
    $rotation->getTiming()->setDuration(2);

    $effect->getBehaviors()->add($rotation);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "rotation.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

`rotation.pptx` には 1 つの図形と 1 つの回転動作が含まれます。以下のコレクション、タイミング、回転編集例はこのファイルを使用します。

### **拡大縮小**

[createScaleEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createScaleEffect) を X/Y パーセンテージで使用します。[getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/scaleeffect/#getFrom) と [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/scaleeffect/#getTo) が開始サイズと終了サイズを示し、[getBy](https://reference.aspose.com/slides/php-java/aspose.slides/scaleeffect/#getBy) が相対変化を示します。ここで 100 は元のサイズを表します。

例では両方の次元を 100% から 125% に 2 秒かけて拡大します。水平・垂直のパーセンテージを同等にすると図形の比率が保たれ、異なるパーセンテージにすると一方の次元がより伸びます。

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::GrowShrink, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $scale = $factory->createScaleEffect();
    $initialSize = new Point2DFloat(100, 100);
    $scale->setFrom($initialSize);
    $targetSize = new Point2DFloat(125, 125);
    $scale->setTo($targetSize);
    $scale->getTiming()->setDuration(2);

    $effect->getBehaviors()->add($scale);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "scale.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **色**

[ColorEffect::setColorSpace](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#setColorSpace) で [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#getFrom) と [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#getTo) の塗りつぶしカラー間の補間方法を選択します。[ColorSpace::RGB](https://reference.aspose.com/slides/php-java/aspose.slides/colorspace/) は赤・緑・青チャンネルを補間します。HSL は色相・彩度・明度を使用します。HSL の場合、[ColorEffect::setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#setDirection) で色相環上の [clockwise or counterclockwise](https://reference.aspose.com/slides/php-java/aspose.slides/colordirection/) の経路を選択します。どちらの方向も、図形は位置を保ったまま開始色から終了色へ変化します。

例では [createColorEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createColorEffect) を使って 3 つの矩形の塗りを赤から青へアニメーションさせます。すべて同時に開始し、6 秒間再生します。

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\BehaviorProperty;
use aspose\slides\ColorDirection;
use aspose\slides\ColorSpace;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\FillType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$red = new Java("java.awt.Color", 255, 0, 0);
$blue = new Java("java.awt.Color", 0, 0, 255);

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $factory = new BehaviorFactory();

    $labels = ["RGB", "HSL clockwise", "HSL counterclockwise"];
    $spaces = [ColorSpace::RGB, ColorSpace::HSL, ColorSpace::HSL];
    $directions = [ColorDirection::Clockwise, ColorDirection::Clockwise, ColorDirection::CounterClockwise];

    $x = 30;
    foreach ($labels as $i => $label) {
        $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, $x, 190, 210, 120);
        $shape->addTextFrame($label);
        $shape->getFillFormat()->setFillType(FillType::Solid);
        $shape->getFillFormat()->getSolidFillColor()->setColor($red);

        $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::ChangeFillColor, EffectSubtype::None, EffectTriggerType::WithPrevious);
        $effect->getBehaviors()->clear();

        $color = $factory->createColorEffect();
        $color->getProperties()->add(BehaviorProperty::getFillColor()->getValue());
        $color->getFrom()->setColor($red);
        $color->getTo()->setColor($blue);
        $color->setColorSpace($spaces[$i]);
        $color->setDirection($directions[$i]);
        $color->getTiming()->setDuration(6);
        $effect->getBehaviors()->add($color);

        $x += 225;
    }

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "color-spaces.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

`color-spaces.pptx` を PowerPoint で開き **F5** キーでスライドショーを開始します。遷移の途中で塗りの変化を確認してください。RGB 矩形は濃い紫を通過し、時計回り HSL 矩形は緑を、反時計回り HSL 矩形は明るいマゼンタを通過します。

![3 つの矩形が PowerPoint でそれぞれ濃い紫、緑、マゼンタを経由して赤から青へ変化する様子](color-spaces.gif)

### **フィルター**

[createFilterEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createFilterEffect) を使用してワイプを選択します。[getType](https://reference.aspose.com/slides/php-java/aspose.slides/filtereffect/#getType)、[getSubtype](https://reference.aspose.com/slides/php-java/aspose.slides/filtereffect/#getSubtype)、[getReveal](https://reference.aspose.com/slides/php-java/aspose.slides/filtereffect/#getReveal) がフィルター、方向、表示または非表示を指定します。

この例では右方向サブタイプの 2 秒ワイプで図形を表示するよう構成します。フィルター設定は効果内部の動作に属するため、プリセットの元の操作を削除した後に設定します。

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\FilterEffectRevealType;
use aspose\slides\FilterEffectSubtype;
use aspose\slides\FilterEffectType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::Wipe, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $filter = $factory->createFilterEffect();
    $filter->setType(FilterEffectType::Wipe);
    $filter->setSubtype(FilterEffectSubtype::Right);
    $filter->setReveal(FilterEffectRevealType::In);
    $filter->getTiming()->setDuration(2);

    $effect->getBehaviors()->add($filter);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "filter.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **プロパティ**

[createPropertyEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createPropertyEffect) を使用して不透明度をアニメーション化します。[getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getFrom)、[getTo](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getTo)、[getBy](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getBy) は文字列で、[getValueType](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getValueType) および [getCalcMode](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getCalcMode) によって解釈されます。3 つすべてを同時に設定するのではなく、開始点・終了点または相対オフセットのいずれかを選択してください。

ここでは属性として不透明度を選び、数値文字列で 25% の不透明度から完全な不透明度への変化を表しています。線形補間によりこれらの値の間を徐々に変化します。他の属性に合わせて使用する場合は、適切な値タイプとエンドポイント値を選択してください。

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\BehaviorProperty;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\Presentation;
use aspose\slides\PropertyCalcModeType;
use aspose\slides\PropertyValueType;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::Fade, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $property = $factory->createPropertyEffect();
    $property->getProperties()->add(BehaviorProperty::getStyleOpacity()->getValue());
    $property->setValueType(PropertyValueType::Number);
    $property->setCalcMode(PropertyCalcModeType::Linear);
    $property->setFrom("0.25");
    $property->setTo("1");
    $property->getTiming()->setDuration(2);

    $effect->getBehaviors()->add($property);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "property.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **設定 (Set)**

[createSetEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createSetEffect) を使用して [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/seteffect/#getTo) で可視性を割り当てます。Set 動作はエンドポイント間を補間しません。

例では可視性属性を選び、動作実行時に文字列 `visible` を割り当てます。この最小プレゼンテーションでは矩形はすでに可視なので、単独では目立った視覚変化はありません。この操作は、図形の表示/非表示を制御する他の効果と組み合わせて使用するのに有用です。

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\BehaviorProperty;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::Appear, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $set = $factory->createSetEffect();
    $set->getProperties()->add(BehaviorProperty::getStyleVisibility()->getValue());
    $set->setTo("visible");

    $effect->getBehaviors()->add($set);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "set.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **コマンド**

[createCommandEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createCommandEffect) を使用し、[getType](https://reference.aspose.com/slides/php-java/aspose.slides/commandeffect/#getType)、[getCommandString](https://reference.aspose.com/slides/php-java/aspose.slides/commandeffect/#getCommandString)、[getShapeTarget](https://reference.aspose.com/slides/php-java/aspose.slides/commandeffect/#getShapeTarget) を構成します。作業ディレクトリに `sample.wav` という名前の WAV 録音ファイルを配置してください。この例では [addAudioFrameEmbedded](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAudioFrameEmbedded) で埋め込み、再生コマンドをオーディオ フレームに付加します。

オーディオ フレームは効果のターゲットでもあり、コマンドのターゲットでもあります。これにより再生要求が埋め込み録音に結び付けられ、コマンド文字列だけではどのメディアオブジェクトを制御するか特定できません。効果はスライドショー中のクリックで開始するよう構成されています。

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\CommandEffectType;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $audioPath = $baseDirectory . DIRECTORY_SEPARATOR . "sample.wav";
    $audioStream = new Java("java.io.FileInputStream", $audioPath);
    try {
        $audioFrame = $slide->getShapes()->addAudioFrameEmbedded(100, 100, 40, 40, $audioStream);

        $effect = $slide->getTimeline()->getMainSequence()->addEffect($audioFrame, EffectType::MediaPlay, EffectSubtype::None, EffectTriggerType::OnClick);
        $effect->getBehaviors()->clear();

        $factory = new BehaviorFactory();
        $command = $factory->createCommandEffect();
        $command->setType(CommandEffectType::Call);
        $command->setCommandString("play");
        $command->setShapeTarget($audioFrame);

        $effect->getBehaviors()->add($command);

        $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "command.pptx", SaveFormat::Pptx);
    } finally {
        $audioStream->close();
    }
} finally {
    $presentation->dispose();
}
```

保存すると `command.pptx` にコマンドが格納されますが、録音は再生されません。再生にはコマンドとメディア ターゲットをサポートするスライドショー プレーヤーが必要です。

## **動作コレクションの管理**

[BehaviorCollection](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/) は [add](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#add)、[insert](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#insert)、[remove](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#remove)、[removeAt](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#removeAt) をサポートします。この例では `rotation.pptx` を開き、スケーリングを追加し、回転の前に移動し、回転を削除します。同一オブジェクトを削除して再挿入するとコピーが作成されず位置だけが変更されます。

編集の順序はコレクションを回転‑スケール → スケール‑回転 → スケール のみへと変化させます。インデックスは現在のコレクションを基準にするため、削除は再配置後の回転の新しいインデックスを使用します。最終的な列挙で保存される動作が確認できます。

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "rotation.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);
    $behaviors = $effect->getBehaviors();

    $factory = new BehaviorFactory();
    $scale = $factory->createScaleEffect();
    $targetSize = new Point2DFloat(125, 125);
    $scale->setTo($targetSize);
    $scale->getTiming()->setDuration(2);

    $behaviors->add($scale);

    $behaviors->remove($scale);
    $behaviors->insert(0, $scale);
    $behaviors->removeAt(1);

    $behaviorCount = java_values($behaviors->getCount());
    for ($i = 0; $i < $behaviorCount; $i++) {
        $behavior = $behaviors->get_Item($i);
        echo java_values($behavior->getClass()->getSimpleName()) . PHP_EOL;
    }

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "collection-edited.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

出力は `ScaleEffect` だけです。コレクションの順序自体は動作を順次実行させるスケジュールにはなりません。すべての操作を置き換える場合にのみコレクションをクリアしてください。

## **動作タイミングの構成**

動作は [Timing](https://reference.aspose.com/slides/php-java/aspose.slides/timing/) を持ち、[Effect::getTiming](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getTiming) が返すタイミングとは独立しています。Effect のタイミングは外側の効果全体をスケジュールし、動作のタイミングはその内部の操作を記述します。

### **期間、遅延、繰り返し、加速の設定**

`rotation.pptx` を開き、秒単位で期間 ([getDuration](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getDuration)) とトリガー遅延 ([getTriggerDelayTime](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getTriggerDelayTime)) を設定し、[setRepeatCount](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#setRepeatCount) で繰り返し回数を構成します。[getAccelerate](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getAccelerate) と [getDecelerate](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getDecelerate) は期間の分数で、合計は最大で 1 にしてください。

入力ファイルは回転例で作成したものです。最初の動作が回転であることが分かっています。この例ではその動作のタイミングだけを変更し、90 度の角度はそのまま保持します。角度とタイミングを分離しておくと、アニメーションを再構築せずにペース調整が容易になります。

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "rotation.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);

    $rotation = $effect->getBehaviors()->get_Item(0);
    $rotation->getTiming()->setDuration(2);
    $rotation->getTiming()->setTriggerDelayTime(0.5);
    $rotation->getTiming()->setRepeatCount(3);
    $rotation->getTiming()->setAccelerate(0.2);
    $rotation->getTiming()->setDecelerate(0.2);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "timing.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

この動作は 2 秒の期間、0.5 秒の遅延、繰り返し回数 3 を使用します。期間の最初と最後の 20% が加速と減速に割り当てられます。

他の繰り返しポリシーとしては [getRepeatDuration](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getRepeatDuration)、[getRepeatUntilEndSlide](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getRepeatUntilEndSlide)、[getRepeatUntilNextClick](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getRepeatUntilNextClick) があり、すべてを同時に有効にするのではなくポリシーを選択してください。[getAutoReverse](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getAutoReverse) は前進パスの後に逆再生します。加速と減速は連続的な変化に適用され、離散的な代入やコマンドには適用されません。

## **モーション パスの構築**

[createMotionEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createMotionEffect) を使用してモーションを作成します。[getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getFrom)、[getTo](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getTo)、[getBy](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getBy) はパーセンテージベースの座標またはオフセットを示します。編集可能なルートを作成するには [MotionPath](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/) を生成し、[MotionEffect::setPath](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#setPath) で割り当てます。[MotionPath](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/) はパス コマンドを保持します。

[MotionCommandPathType](https://reference.aspose.com/slides/php-java/aspose.slides/motioncommandpathtype/) が操作を選択します。

| Command | Points | Meaning |
| --- | --- | --- |
| MoveTo | One | 開始位置を設定します。 |
| LineTo | One | 直線セグメントの終点まで移動します。 |
| CurveTo | Three | 2 つの制御点と終点で定義される三次ベジェ曲線に従います。 |
| CloseLoop | None | 開始位置に戻ります。 |
| End | None | パスを終了します。 |

[MotionPathPointsType](https://reference.aspose.com/slides/php-java/aspose.slides/motionpathpointstype/) はコーナー点やスムーズ点など、点編集の特性を示します。コマンドタイプの代替にはなりません。下の曲線例では曲線点タイプを、直線セグメントではコーナー点タイプを使用してください。

パス座標はスライド寸法に正規化されます。X の変位 0.25 はスライド幅の 1/4 を表し、0.25 ポイントではありません。正の Y は下方向です。絶対コマンドはパス座標系で位置を指定し、相対コマンドは現在位置からのオフセットを指定します。これは [getOrigin](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getOrigin) がパスの基準フレームを選択し、[getPathEditMode](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getPathEditMode) が図形移動時のパスの動作を制御することとは別です。

### **直線パスの作成**

開始点、1 本の直線セグメント、終了コマンドを持つモーション 動作を作成します。[MotionPath::add](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/#add) はコマンドタイプ、点配列、点タイプ、相対座標フラグを受け取ります。

開始コマンドで (0, 0) を設定し、直線は (0.25, 0) で終了します。これによりパスはスライド幅の 1/4 の水平変位を持ちます。終了コマンドには座標点がありません。パスを割り当てたら、モーション 動作を効果に追加して矩形に結び付けます。

```php
use aspose\slides\BehaviorFactory;
use aspose\slides\EffectSubtype;
use aspose\slides\EffectTriggerType;
use aspose\slides\EffectType;
use aspose\slides\MotionCommandPathType;
use aspose\slides\MotionOriginType;
use aspose\slides\MotionPath;
use aspose\slides\MotionPathPointsType;
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$baseDirectory = getcwd();

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

    $effect = $slide->getTimeline()->getMainSequence()->addEffect($shape, EffectType::PathRight, EffectSubtype::None, EffectTriggerType::OnClick);
    $effect->getBehaviors()->clear();

    $factory = new BehaviorFactory();
    $motion = $factory->createMotionEffect();
    $motion->setOrigin(MotionOriginType::Layout);
    $motion->getTiming()->setDuration(2);

    $path = new MotionPath();
    $startPoints = [new Point2DFloat(0, 0)];
    $path->add(MotionCommandPathType::MoveTo, $startPoints, MotionPathPointsType::Auto, false);
    $endPoints = [new Point2DFloat(0.25, 0)];
    $path->add(MotionCommandPathType::LineTo, $endPoints, MotionPathPointsType::Corner, false);
    $path->add(MotionCommandPathType::End, [], MotionPathPointsType::None, false);

    $motion->setPath($path);
    $effect->getBehaviors()->add($motion);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "motion.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

`motion.pptx` には 3 つのパス コマンドを持つ 1 つのモーション 動作が含まれます。以下のファイル編集例はこの既知の構造を使用します。

### **絶対座標と相対座標の比較**

この 2 つのパス オブジェクトは同じルートを表します。絶対コマンドは (0.3, 0.1) で終了し、相対コマンドは現在位置に (0.1, 0.1) を加算して (0.2, 0) から (0.3, 0.1) にします。

両方のパスは同じ開始位置から始まります。相対直線の場合は X と Y のオフセットを現在位置に加えて終点を求め、絶対直線の場合は終点を直接読み取ります。フラグだけを切り替えて座標を変換しないと、異なるルートになります。

```php
use aspose\slides\MotionCommandPathType;
use aspose\slides\MotionPath;
use aspose\slides\MotionPathPointsType;
use aspose\slides\Point2DFloat;

$absolutePath = new MotionPath();
$absoluteStart = [new Point2DFloat(0.2, 0)];
$absolutePath->add(MotionCommandPathType::MoveTo, $absoluteStart, MotionPathPointsType::Auto, false);
$absoluteEnd = [new Point2DFloat(0.3, 0.1)];
$absolutePath->add(MotionCommandPathType::LineTo, $absoluteEnd, MotionPathPointsType::Corner, false);

$relativePath = new MotionPath();
$relativeStart = [new Point2DFloat(0.2, 0)];
$relativePath->add(MotionCommandPathType::MoveTo, $relativeStart, MotionPathPointsType::Auto, false);
$relativeOffset = [new Point2DFloat(0.1, 0.1)];
$relativePath->add(MotionCommandPathType::LineTo, $relativeOffset, MotionPathPointsType::Corner, true);
```

どちらかのパスをモーション 動作に割り当ててプレゼンテーションで使用してください。最後の Boolean 引数はそのコマンドに対して相対座標を使用するかどうかを選択します。

<!-- visual-explanation:custom-animation:start -->
[![等価ルートは .2,0 から開始し .3,.1 で終了します。絶対エンドポイントまたは相対 .1,.1 オフセットのいずれかを使用します。](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*両方のパス コマンドは (0.3, 0.1) で終了します。絶対コマンドはその終点を直接指定し、相対コマンドは現在位置 (0.2, 0) に (0.1, 0.1) を加算します。図はパス座標の算術を示しており、スライド上のピクセル測定ではありません。*
<!-- visual-explanation:custom-animation:end -->

### **直線を曲線に置換**

`motion.pptx` を開き、直線コマンドを三次ベジェ曲線に置換します。最初に 2 つの制御点、その後に終点を指定します。

開始位置は前のコマンドで提供されます。最初の 2 点が曲線の形状を決め、3 番目が目的地です。コマンドタイプ、点編集タイプ、点配列を同時に更新すると、セグメントが新しいジオメトリと一致します。

```php
use aspose\slides\MotionCommandPathType;
use aspose\slides\MotionPathPointsType;
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "motion.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);
    $motion = $effect->getBehaviors()->get_Item(0);

    $path = $motion->getPath();
    $path->get_Item(1)->setCommandType(MotionCommandPathType::CurveTo);
    $path->get_Item(1)->setPointsType(MotionPathPointsType::CurveSmooth);
    $curvePoints = [new Point2DFloat(0.1, 0), new Point2DFloat(0.2, 0.1), new Point2DFloat(0.3, 0.1)];
    $path->get_Item(1)->setPoints($curvePoints);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "curve.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

`curve.pptx` のパスは依然として 3 つのコマンドを持ち、中央のコマンドが曲線に変更されています。

## **保存されたパスの検査と編集**

各 [MotionCmdPath](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/) は [getPoints](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#getPoints)、[getCommandType](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#getCommandType)、[getPointsType](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#getPointsType)、[isRelative](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#isRelative) を公開します。以下の例は `motion.pptx` にある既知の 3 コマンド パスを使用します。任意の入力の場合は、編集前に対象の効果を特定し、コマンドタイプと点数をインデックスで確認してください。

### **コマンドと座標の読み取り**

パスを変更せずに読み取ります。終了コマンドとクローズループコマンドは点が不要なため、null の点配列に対応できるようにします。

出力は各数値コマンドタイプと相対座標フラグのペアを示し、その後に点を列挙します。これにより、パスを変更する前にエンドポイントとオフセットを区別できます。曲線は 3 点をリストし、このファイルの直線は 1 点だけです。

```php
use aspose\slides\Presentation;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "motion.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);
    $motion = $effect->getBehaviors()->get_Item(0);

    $path = $motion->getPath();
    $commandCount = java_values($path->getCount());
    for ($i = 0; $i < $commandCount; $i++) {
        $segment = $path->get_Item($i);
        $commandType = java_values($segment->getCommandType());
        $relative = java_values($segment->isRelative()) ? "true" : "false";
        echo $commandType . ", relative: " . $relative . PHP_EOL;
        $points = $segment->getPoints();
        if (!java_is_null($points)) {
            foreach ($points as $point) {
                echo "X=" . java_values($point->getX()) . ", Y=" . java_values($point->getY()) . PHP_EOL;
            }
        }
    }
} finally {
    $presentation->dispose();
}
```

リストには開始点、(0.25, 0) で終了する絶対直線、終了コマンドが含まれます。

### **エンドポイントの変更**

`motion.pptx` を開き、直線の点配列を置換してエンドポイントを移動します。

入力ファイルではインデックス 0 が開始コマンド、インデックス 1 が直線です。直線の単一点を置換すると、コマンドタイプ、タイミング、コレクション内の位置は変更せずに目的地が変わります。コマンドが絶対座標を使用しているため、新しいペアはオフセットではなく位置を指定します。

```php
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "motion.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);

    $motion = $effect->getBehaviors()->get_Item(0);
    $endPoints = [new Point2DFloat(0.4, 0.1)];
    $motion->getPath()->get_Item(1)->setPoints($endPoints);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "motion-endpoint.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

`motion-endpoint.pptx` の直線は (0.4, 0.1) で終了し、元のファイルは変更されていません。

### **セグメントの置換**

[insert](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/#insert) と [removeAt](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/#removeAt) を使用して `motion.pptx` の直線を置換します。挿入により古い直線はインデックス 2 にシフトします。

この手法は既存の座標を編集せずにコマンド オブジェクトを置換することを示します。挿入後、コレクションは開始コマンド、新しい直線、古い直線、終了コマンドの順に一時的に含まれます。インデックス 2 を削除すると古い直線が除去され、新しいルートが残ります。

```php
use aspose\slides\MotionCommandPathType;
use aspose\slides\MotionPathPointsType;
use aspose\slides\Point2DFloat;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "motion.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);
    $motion = $effect->getBehaviors()->get_Item(0);

    $path = $motion->getPath();
    $replacementPoints = [new Point2DFloat(0.2, 0.1)];
    $path->insert(1, MotionCommandPathType::LineTo, $replacementPoints, MotionPathPointsType::Corner, false);
    $path->removeAt(2);

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "motion-edited.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

保存されたパスは依然として 3 つのコマンドを持ち、新しい直線は (0.2, 0.1) で終了し、終了コマンドが最後にあります。

## **既存の動作の変更と検証**

動作のインデックスが不明な場合はタイプで選択します。この例では `rotation.pptx` を開き、[RotationEffect](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/) を見つけて角度を変更し、再オープン後に保存された値をチェックします。

タイプチェックにより、回転でない動作はループでスキップされます。2 回目のロードでは保存されたファイルを別のプレゼンテーション オブジェクトに読み込み、比較はメモリ上の値ではなく永続化されたデータを確認します。この例は効果がメイン シーケンスの最初にあることを前提としています。任意のプレゼンテーションで正しい効果を特定するには、タイプによる選択だけでは不十分です。

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$baseDirectory = getcwd();

$rotationClass = new JavaClass("com.aspose.slides.IRotationEffect");

$presentation = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "rotation.pptx");
try {
    $effect = $presentation->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);

    $behaviors = $effect->getBehaviors();
    $behaviorCount = java_values($behaviors->getCount());
    for ($i = 0; $i < $behaviorCount; $i++) {
        $behavior = $behaviors->get_Item($i);
        if (java_instanceof($behavior, $rotationClass)) {
            $rotation = $behavior;
            $rotation->setBy(180);
        }
    }

    $presentation->save($baseDirectory . DIRECTORY_SEPARATOR . "rotation-edited.pptx", SaveFormat::Pptx);

    $reopened = new Presentation($baseDirectory . DIRECTORY_SEPARATOR . "rotation-edited.pptx");
    try {
        $savedEffect = $reopened->getSlides()->get_Item(0)->getTimeline()->getMainSequence()->get_Item(0);

        $savedBehaviors = $savedEffect->getBehaviors();
        $savedBehaviorCount = java_values($savedBehaviors->getCount());
        for ($i = 0; $i < $savedBehaviorCount; $i++) {
            $behavior = $savedBehaviors->get_Item($i);
            if (java_instanceof($behavior, $rotationClass)) {
                $rotation = $behavior;
                $preserved = abs(java_values($rotation->getBy()) - 180) < 0.001;
                echo "Rotation preserved: " . ($preserved ? "true" : "false") . PHP_EOL;
            }
        }
    } finally {
        $reopened->dispose();
    }
} finally {
    $presentation->dispose();
}
```

出力は `Rotation preserved: true` です。同様のタイプチェック パターンを他の動作にも適用してください。完全な保持チェックには、対象図形、効果、動作タイプと順序、タイミング、パス コマンドを比較します。浮動小数点値には数値許容誤差を使用してください。アニメーション構成が不明なプレゼンテーションについては、[Read Shape Animations](/slides/ja/php-java/shape-animation/#read-shape-animations) を参照し、メインおよびインタラクティブ シーケンスの走査方法を確認してください。

## **動作の順序、プリセット、再生**

[BehaviorCollection](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/) の順序は効果の操作の保存順です。これは各動作が自動的に前の動作を待つプレイリストではありません。タイミングと外側の効果がスケジューリングを決定します。動作は重複でき、同じプロパティに対する操作は [additive](https://reference.aspose.com/slides/php-java/aspose.slides/behavioradditivetype/) と [accumulation](https://reference.aspose.com/slides/php-java/aspose.slides/behavioraccumulatetype/) 設定で相互作用する可能性があります。コレクションの並び替えだけで「移動→回転」をスケジュールしようとしないでください。明示的なタイミングまたは別々の効果を使用してください（[Shape Animation](/slides/ja/php-java/shape-animation/) を参照）。

効果の [getType](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getType) と [getSubtype](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getSubtype) はプリセットを記述しますが、編集された動作ツリーの完全な説明ではありません。動作をカスタマイズする前にプリセットとサブタイプを選択してください。プリセットを変更するとコレクションが再構築され、カスタム操作が失われる可能性があります。たとえば、カスタム Spin 効果を Fade に変更すると、回転動作が set と filter の動作に置き換わります。プリセットやサブタイプを変更した後はコレクションを再度確認してください。プリセットの動作をクリアすると、プリセットが必要とする可視性や初期化操作も削除されることがあります。例は意図的に可視図形を使用し、動作を置き換えているため、プリセットの実装全体を再構築していません。

## **フォーマット互換性**

保持された動作ツリーはすべてのビューアやエクスポート レンダラで同一の再生を保証しません。保存されたデータとレンダリング結果を個別に確認してください。

| フォーマットまたは出力 | 確認項目 |
| --- | --- |
| PPTX | これらの例の主フォーマットとして使用します。再オープンして編集可能な動作ツリーを確認し、対象の PowerPoint バージョンで再生をチェックしてください。 |
| PPT | レガシー バイナリ表現は PPTX と異なる場合があります。別個の保存‑再オープンサイクルと再生をテストし、PPTX の成功出力からすべてのカスタム組み合わせがサポートされていると推測しないでください。 |
| PDF、PNG、JPEG などの静的スライド画像 | 静的なスライド表現であり、再生可能な動作タイムラインや保証された最終アニメーションフレームは含まれません。 |
| [HTML5](/slides/ja/php-java/export-to-html5/) | エクスポート オプションでシェイプ アニメーションを有効にすれば、サポートされたアニメーションが再生できます。ブラウザでカスタム組み合わせをテストしてください。 |
| [Animated GIF](/slides/ja/php-java/convert-powerpoint-to-animated-gif/) | レンダリングされたフレームを保存しますが、編集可能な動作やクリック トリガーは含まれません。実際のレンダリングされたモーションを確認してください。 |
| [Video](/slides/ja/php-java/convert-powerpoint-to-video/) | アニメーション フレームをレンダリングし、ビデオとしてエンコードします。サポートはレンダラの [supported animations and effects](/slides/ja/php-java/convert-powerpoint-to-video/#supported-animations-and-effects) に限定され、コマンドやインタラクティブ イベントは編集可能なタイムラインにはなりません。 |

## **FAQ**

**なぜ効果に動作が追加されているのですか？**

事前定義された効果を作成すると、基になる操作が自動的に生成されることがあります。プリセットを拡張するか、動作を置き換えるかを決める前にそれらを検査してください。

**動作を先頭に移動すれば最初に再生されますか？**

必ずしもそうではありません。コレクションの順序はタイミングの代替にはなりません。遅延、期間、同じプロパティへの操作間の相互作用を確認してください。

**終了コマンドに点がないのはなぜですか？**

パスの終了を示すだけで座標は不要です。ファイルから読み取ったパスを検査するときは、null の点配列があるかどうかを確認してください。

**ラウンドトリップが成功すれば再生も保証されますか？**

いいえ。再オープンはチェックしたプロパティの保持を確認するだけです。スライドショー プレーヤーやアニメーション エクスポートで別途視覚的な動作をテストしてください。