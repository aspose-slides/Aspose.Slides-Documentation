---
title: 在 PHP 中创建和修改自定义动画行为
linktitle: 自定义动画
type: docs
weight: 151
url: /zh/php-java/custom-animation/
keywords:
- 自定义动画
- 动画行为
- 运动路径
- PowerPoint
- 演示文稿
- PHP
- Aspose.Slides
description: "在 PowerPoint 演示文稿中使用 Aspose.Slides for PHP via Java 创建、检查和修改自定义动画行为及可编辑的运动路径。"
---
## **概述**

自定义动画行为让您能够控制动画效果中的各个操作，例如更改颜色、旋转形状或沿可编辑运动路径移动。本指南展示了如何创建和组合行为、配置其时间、检查和修改现有动画，以及验证其属性在保存并重新打开演示文稿后是否仍然保留。

有关预定义效果和点击触发器，请参阅[形状动画](/slides/zh/php-java/shape-animation/)。

## **了解动画模型**

动画的组织结构为 **Timeline → Sequence → Effect → Behaviors**：

- 每张幻灯片都有一个时间线，包含其主序列和交互序列。
- 一个[Sequence](https://reference.aspose.com/slides/php-java/aspose.slides/sequence/)包含效果，可能针对不同的形状。
- 一个[Effect](https://reference.aspose.com/slides/php-java/aspose.slides/effect/)标识目标形状、预设、子类型以及效果时间。
- 通过[Effect::getBehaviors](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getBehaviors)返回的集合包含实现该效果的操作：更改颜色、移动、旋转、设置属性等。

## **创建单个行为**

调用[Sequence::addEffect](https://reference.aspose.com/slides/php-java/aspose.slides/sequence/#addEffect)创建一个效果并访问[getBehaviors](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getBehaviors)集合。预设可以自动填充此集合。扩展预设时保留其操作，或在有意替换时使用[clear](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#clear)。

[BehaviorFactory](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/)创建下面示例中展示的八种行为类型。运动路径在[构建运动路径](#build-a-motion-path)中说明。每个代码片段都包含其引用，并假设已加载 PHP/Java Bridge 和 Aspose.Slides PHP 库。后续编辑示例会说明使用的输出文件。

### **旋转**

使用[createRotationEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createRotationEffect)创建旋转。[getBy](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/#getBy)指定相对角度（度）；[getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/#getFrom)和[getTo](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/#getTo)指定端点。

示例以 Spin 效果开始，用一个旋转行为替换其预设操作，并将该操作的持续时间设为两秒。90 度的相对角度表示相对于形状起始方向的四分之一转向，因此无需显式指定起始角度。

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

`rotation.pptx` 包含一个形状和一个旋转行为。下面的集合、时间和旋转编辑示例均使用此文件。

### **缩放**

使用[createScaleEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createScaleEffect)并提供 X/Y 百分比：[getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/scaleeffect/#getFrom)和[getTo](https://reference.aspose.com/slides/php-java/aspose.slides/scaleeffect/#getTo)描述起始和结束尺寸，而[getBy](https://reference.aspose.com/slides/php-java/aspose.slides/scaleeffect/#getBy)描述相对变化。这里，100 表示原始尺寸。

示例在两秒内将两个维度从 100% 增长到 125%。使用相等的水平和垂直百分比可保持形状比例；不同的百分比会导致某一维度被拉伸。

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

### **颜色**

使用[ColorEffect::setColorSpace](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#setColorSpace)选择 PowerPoint 在[getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#getFrom)和[getTo](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#getTo)填充颜色之间的插值方式。[ColorSpace::RGB](https://reference.aspose.com/slides/php-java/aspose.slides/colorspace/)对红、绿、蓝通道进行插值。HSL 使用色相、饱和度和亮度。对于 HSL，[ColorEffect::setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#setDirection)选择围绕色相环的[顺时针或逆时针](https://reference.aspose.com/slides/php-java/aspose.slides/colordirection/)路径。两种方向均从起始颜色播放到结束颜色，形状保持在原位。

示例使用[createColorEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createColorEffect)为三个矩形的填充执行从红色到蓝色的动画。三个矩形同时开始，运行六秒。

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

在 PowerPoint 中打开 `color-spaces.pptx` 并按 **F5** 开始放映。观察填充在过渡过程中的中间状态。RGB 矩形经过深紫色，顺时针 HSL 矩形经过绿色，逆时针 HSL 矩形经过亮品红。

![三个矩形在 PowerPoint 中分别从红色通过深紫色、绿色和品红色过渡到蓝色。](color-spaces.gif)

### **滤镜**

使用[createFilterEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createFilterEffect)选择擦除方式。[getType](https://reference.aspose.com/slides/php-java/aspose.slides/filtereffect/#getType)、[getSubtype](https://reference.aspose.com/slides/php-java/aspose.slides/filtereffect/#getSubtype)和[getReveal](https://reference.aspose.com/slides/php-java/aspose.slides/filtereffect/#getReveal)分别指定滤镜、方向以及是显示还是隐藏形状。

本示例配置了一个两秒的擦除，使用右侧方向子类型显示形状。滤镜设置属于效果内部的行为，因此在移除预设的原始操作后进行配置。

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

### **属性**

使用[createPropertyEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createPropertyEffect)为不透明度添加动画。[getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getFrom)、[getTo](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getTo)和[getBy](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getBy)是字符串，需通过[getValueType](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getValueType)和[getCalcMode](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getCalcMode)进行解释。请根据需要选择端点或相对偏移，而不是无差别地同时设置三者。

这里选择的属性是不透明度，数值字符串表示从 25% 不透明度逐渐变化到完全不透明。线性插值描述了这些值之间的渐变。当将本示例改用于其他属性时，请为该属性选择合适的值类型和端点值。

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

### **设置**

使用[createSetEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createSetEffect)通过[getTo](https://reference.aspose.com/slides/php-java/aspose.slides/seteffect/#getTo)赋值可见性。设置行为不在端点之间进行插值。

示例选择可见性属性，并在行为运行时将字符串 `visible` 赋给它。矩形在此最小示例中本已可见，因此单独赋值可能看不出明显的视觉变化。这类操作在更大的效果中很有用，例如同时控制形状何时隐藏或显示。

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

### **命令**

使用[createCommandEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createCommandEffect)并配置[getType](https://reference.aspose.com/slides/php-java/aspose.slides/commandeffect/#getType)、[getCommandString](https://reference.aspose.com/slides/php-java/aspose.slides/commandeffect/#getCommandString)以及[getShapeTarget](https://reference.aspose.com/slides/php-java/aspose.slides/commandeffect/#getShapeTarget)。将名为 `sample.wav` 的 WAV 录音放在工作目录中。示例使用[addAudioFrameEmbedded](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAudioFrameEmbedded)将其嵌入，并为音频帧附加播放命令。

音频帧既是效果的目标也是命令的目标。这将播放请求连接到嵌入的录音；单独的命令字符串并不能指明要控制的媒体对象。效果配置为在放映期间点击时启动。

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

保存后 `command.pptx` 中存储了该命令；它不会自动播放录音。播放需要支持该命令及其媒体目标的放映播放器。

## **管理行为集合**

[BehaviorCollection](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/)支持[add](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#add)、[insert](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#insert)、[remove](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#remove)和[removeAt](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#removeAt)。本示例打开 `rotation.pptx`，添加缩放行为，将其插入到旋转之前，并删除旋转。删除后重新插入同一对象会改变其存储位置而不会产生副本。

编辑顺序将集合从 rotation–scale 改为 scale–rotation，随后仅保留 scale。索引指向当前集合，因此删除使用的是重新排序后旋转的新索引。最终枚举确认了将被保存的行为。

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

输出为 `ScaleEffect`：仅剩缩放。集合顺序本身并不安排行为逐个执行。仅在替换所有操作时才清空集合。

## **配置行为时间**

行为拥有自己的[Timing](https://reference.aspose.com/slides/php-java/aspose.slides/timing/)，独立于[Effect::getTiming](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getTiming)返回的时间。Effect 的时间安排外层效果；行为时间描述其内部的操作。

### **设置持续时间、延迟、重复和加速**

打开 `rotation.pptx`，使用[getDuration](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getDuration)设置持续时间，使用[getTriggerDelayTime](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getTriggerDelayTime)设置触发延迟（秒），然后通过[setRepeatCount](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#setRepeatCount)配置重复次数。[getAccelerate](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getAccelerate)和[getDecelerate](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getDecelerate)是持续时间的分数；它们的总和最多为 1。

输入文件为旋转示例中创建的文件，其中第一个行为已知是旋转。此示例仅修改该行为的时间；其 90 度角保持不变。将角度与时间分离，可在不重建动画的情况下更轻松地调整节奏。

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

该行为使用两秒持续时间、半秒延迟，重复计数为 3。其持续时间的前后各 20% 用于加速和减速。

其他重复策略包括[getRepeatDuration](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getRepeatDuration)、[getRepeatUntilEndSlide](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getRepeatUntilEndSlide)和[getRepeatUntilNextClick](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getRepeatUntilNextClick)；请挑选一种策略，而非同时启用全部。[getAutoReverse](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getAutoReverse)在正向播放后逆向播放。加速和减速适用于连续变化，不适用于离散赋值或命令。

## **构建运动路径**

使用[createMotionEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createMotionEffect)创建运动。其[getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getFrom)、[getTo](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getTo)和[getBy](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getBy)描述基于百分比的坐标或偏移。若需可编辑路径，请创建[MotionPath](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/)并通过[MotionEffect::setPath](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#setPath)进行赋值。[MotionPath](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/)存储路径命令。

[MotionCommandPathType](https://reference.aspose.com/slides/php-java/aspose.slides/motioncommandpathtype/) 选择操作：

| Command | Points | Meaning |
| --- | --- | --- |
| MoveTo | One | Set the starting position. |
| LineTo | One | Move along a straight segment to its endpoint. |
| CurveTo | Three | Follow a cubic curve defined by two control points and an endpoint. |
| CloseLoop | None | Return to the starting position. |
| End | None | Finish the path. |

[MotionPathPointsType](https://reference.aspose.com/slides/php-java/aspose.slides/motionpathpointstype/) 描述点的编辑特性，如拐点或平滑点。它并不替代命令类型。曲线示例使用曲线点类型，直线段使用拐点类型。

路径坐标相对于幻灯片尺寸进行归一化：X 位移 0.25 表示幻灯片宽度的四分之一，而不是 0.25 点。正 Y 方向向下。绝对命令在路径坐标系中指定位置；相对命令指定相对于当前位置的偏移。这与[getOrigin](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getOrigin)（选择路径参考框架）以及[getPathEditMode](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getPathEditMode)（控制形状移动时路径的行为）是分开的。

### **创建直线路径**

创建一个运动行为，包含起始点、一个直线段以及结束命令。[MotionPath::add](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/#add)接受命令类型、其点、点类型以及相对坐标标志。

起始命令建立 (0, 0)，直线命令以 (0.25, 0) 结束，使路径在水平方向上位移幻灯片宽度的四分之一。结束命令没有坐标点。路径分配后，将运动行为添加到效果中即可将该路线连接到矩形。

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

`motion.pptx` 包含一个运动行为和三个路径命令。下面的文件编辑示例均基于该已知结构。

### **比较绝对坐标和相对坐标**

这两个路径对象描述相同的路线。绝对命令以 (0.3, 0.1) 结束；相对命令在当前位姿上加上 (0.1, 0.1)，得到 (0.2, 0)。

两条路径的起始位置相同。对于相对直线，将其 X、Y 偏移量加到当前位姿即可得到终点；对于绝对直线，直接读取终点坐标。若不转换坐标而仅切换标志，则会得到不同的路线。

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

将任意路径分配给运动行为，即可在演示文稿中使用。最后的布尔参数用于为该命令选择相对坐标。

<!-- visual-explanation:custom-animation:start -->
[![等价路径起点为 .2,0，终点为 .3,.1，使用绝对端点或相对 .1,.1 偏移均可实现。](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*两条路径命令均在 (0.3, 0.1) 结束。绝对命令直接指定该端点；相对命令在当前坐标 (0.2, 0) 上加上 (0.1, 0.1)。图示展示的是路径坐标的算术运算，而非幻灯片像素的实际测量。*
<!-- visual-explanation:custom-animation:end -->

### **用曲线替换直线**

打开 `motion.pptx`，将其直线命令替换为三次贝塞尔曲线。先提供两个控制点，随后提供终点。

起始位置由前一命令提供。前两个点决定曲线形状，第三个点为终点；它们不是三个连续的目标点。同步更新命令类型、点编辑类型以及点数组，可使段落与新几何保持一致。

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

`curve.pptx` 中的路径仍保留三个命令，只是其中的中间命令现在定义为曲线。

## **检查并编辑已保存的路径**

每个[MotionCmdPath](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/)都公开[getPoints](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#getPoints)、[getCommandType](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#getCommandType)、[getPointsType](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#getPointsType)和[isRelative](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#isRelative)。以下示例使用 `motion.pptx` 中已知的三命令路径。对于任意输入，请先定位目标效果，并在按索引编辑前检查命令类型和点数。

### **读取命令和坐标**

读取路径而不修改。结束和闭环命令不需要点，因此要允许点数组为 null。

输出在列出点之前，将每个数值型命令类型与其相对坐标标志配对。这使您在修改路径前能够区分端点和偏移。曲线会列出三个点，而本文件中的直线仅列出一个点。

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

该列表包含起始点、一个绝对直线（终点为 (0.25, 0)）以及结束命令。

### **更改端点**

打开 `motion.pptx`，替换直线的点数组以移动其端点。

在输入文件中，索引 0 为起始命令，索引 1 为直线。替换直线的单一点会改变其目的地，而不会改变命令类型、时间或在集合中的位置。由于命令使用绝对坐标，新坐标对指定的是位置而非增量偏移。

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

`motion-endpoint.pptx` 中的直线终点为 (0.4, 0.1)；原文件保持不变。

### **替换段落**

使用[insert](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/#insert)和[removeAt](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/#removeAt)替换 `motion.pptx` 中的直线。插入后原直线会移到索引 2。

此示例演示了替换命令对象而非编辑其已有坐标。插入后，集合临时包含起始命令、新直线、旧直线以及结束命令。移除索引 2 会丢弃旧直线，保留新路线。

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

保存后的路径仍有三个命令，新的直线终点为 (0.2, 0.1)，结束命令仍在最后。

## **修改并验证现有行为**

当行为索引未知时，可按类型选择。本示例打开 `rotation.pptx`，找到其[RotationEffect](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/)，更改角度，并在重新打开后检查保存的值。

类型检查使循环能够跳过非旋转行为。第二次加载将已保存的文件读取到一个单独的演示对象中，从而比较的是持久化数据而非仍在内存中的值。此示例仍假设已知的效果位于主序列的首位；按类型选择行为并不能在任意演示文稿中定位正确的效果。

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

输出为 `Rotation preserved: true`。对其他行为也可使用相同的类型检查模式。若要进行完整的保留检查，请比较目标形状、效果、行为类型及顺序、时间和路径命令。对浮点值使用数值容差。对于动画布局未知的演示文稿，请参阅[读取形状动画](/slides/zh/php-java/shape-animation/#read-shape-animations)以遍历主序列和交互序列。

## **行为顺序、预设和播放**

[BehaviorCollection](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/) 中的顺序是效果操作的存储顺序。它不是一个播放列表，不能保证每个行为自动等待前一个行为完成。时间和外层效果决定调度。行为可以重叠，同一属性的操作可能通过[additive](https://reference.aspose.com/slides/php-java/aspose.slides/behavioradditivetype/)和[accumulation](https://reference.aspose.com/slides/php-java/aspose.slides/behavioraccumulatetype/)设置相互作用。不要仅靠集合重新排序来实现“先移动后旋转”；请使用显式时间或如[形状动画](/slides/zh/php-java/shape-animation/)中所述的独立效果。

效果的[getType](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getType)和[getSubtype](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getSubtype)描述其预设。它们并非已编辑行为树的完整描述。请在自定义行为前先选择预设和子类型：更改预设会重新构建集合并丢弃您的自定义操作。例如，将自定义 Spin 效果改为 Fade 会用设置和滤镜行为替换其旋转行为。更改预设或子类型后请再次检查集合。清除预设行为也可能删除预设所需的可见性或初始化操作。示例刻意使用可见形状并替换行为，而不重新构建每个预设的实现。

## **格式兼容性**

行为树的保留并不保证在所有查看器或导出渲染器中拥有相同的播放效果。请分别检查保存的数据和渲染输出。

| Format or output | What to verify |
| --- | --- |
| PPTX | Use as the primary format for these examples. Reopen it to verify the editable behavior tree, then check playback in the intended PowerPoint version. |
| PPT | Legacy binary representation can differ from PPTX. Test a separate save-and-reopen cycle and playback; do not infer support for every custom combination from successful PPTX output. |
| PDF, PNG, JPEG, and other static slide images | Contain a static slide representation, not a playable behavior timeline or a guaranteed final animation frame. |
| [HTML5](/slides/zh/php-java/export-to-html5/) | Can play supported animations when shape animation is enabled in the export options. Test custom combinations in the browser. |
| [Animated GIF](/slides/zh/php-java/convert-powerpoint-to-animated-gif/) | Stores rendered frames, not editable behaviors or click-triggered interaction. Check the actual rendered motion. |
| [Video](/slides/zh/php-java/convert-powerpoint-to-video/) | Render animation frames and encode them as video. Support is limited to the renderer's [supported animations and effects](/slides/zh/php-java/convert-powerpoint-to-video/#supported-animations-and-effects); commands and interactive events do not become an editable timeline. |

## **常见问题**

**为什么我的效果在未添加任何行为前就已经包含行为？**

创建预定义效果时可能会创建其底层操作。检查它们后再决定是扩展预设还是替换其行为。

**将行为移动到开头会使它先播放吗？**

不一定。集合顺序不能代替时间设置。请检查延迟、持续时间以及同一属性上操作之间的交互。

**为什么结束命令没有点？**

结束命令标记路径的结束，不需要坐标。在检查从文件读取的路径时，请留意点数组可能为 null。

**一次成功的往返保存足以确认播放吗？**

否。重新打开只能确认您检查的属性是否被保留。还需在放映播放器或动画导出中单独测试，以确认其视觉行为。