---
title: Создание и изменение пользовательских анимационных поведений в PHP
linktitle: Пользовательская анимация
type: docs
weight: 151
url: /ru/php-java/custom-animation/
keywords:
- пользовательская анимация
- поведение анимации
- траектория движения
- PowerPoint
- презентация
- PHP
- Aspose.Slides
description: "Создавайте, просматривайте и изменяйте пользовательские анимационные поведения и редактируемые траектории движения в презентациях PowerPoint с помощью Aspose.Slides для PHP через Java."
---
## **Обзор**

Пользовательские анимационные поведения позволяют управлять отдельными операциями внутри анимационного эффекта, такими как изменение цвета, вращение фигуры или следование по редактируемому траекторному пути. В этом руководстве показано, как создавать и комбинировать поведения, настраивать их синхронизацию, просматривать и изменять существующие анимации, а также проверять, сохраняются ли их свойства после сохранения и повторного открытия презентации.

Для предустановленных эффектов и триггеров щелчков см. [Анимация фигур](/slides/ru/php-java/shape-animation/).

## **Понимание модели анимации**

Анимация организована как **Timeline → Sequence → Effect → Behaviors**:

- Каждый слайд имеет временную шкалу, содержащую его основную последовательность и интерактивные последовательности.  
- [Sequence](https://reference.aspose.com/slides/php-java/aspose.slides/sequence/) содержит эффекты, потенциально направленные на разные фигуры.  
- [Effect](https://reference.aspose.com/slides/php-java/aspose.slides/effect/) определяет целевую фигуру, набор, подтип и синхронизацию эффекта.  
- Коллекция, возвращаемая [Effect::getBehaviors](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getBehaviors), содержит операции, реализующие эффект: изменение цвета, перемещение, вращение, установка свойства и т.д.

## **Создание отдельных поведений**

Вызовите [Sequence::addEffect](https://reference.aspose.com/slides/php-java/aspose.slides/sequence/#addEffect), чтобы создать эффект и получить доступ к коллекции [getBehaviors](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getBehaviors). Предустановка может автоматически заполнить эту коллекцию. Сохраняйте её операции при расширении предустановки или используйте [clear](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#clear), когда намеренно заменяете их.

[BehaviorFactory](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/) создает восемь типов поведений, иллюстрированных ниже. Движение рассматривается в разделе [Build a Motion Path](#build-a-motion-path). Каждый фрагмент кода включает свои импорты и предполагает, что PHP/Java Bridge и библиотека Aspose.Slides PHP уже загружены. Примеры последующего редактирования указывают, какой файл вывода они используют.

### **Поворот**

Используйте [createRotationEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createRotationEffect), чтобы создать вращение. [getBy](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/#getBy) задаёт относительный угол в градусах; [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/#getFrom) и [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/#getTo) задают конечные точки.

В примере используется эффект Spin, заменяется его набор операций одной операцией вращения, которой задаётся длительность в две секунды. Относительный угол 90 градусов представляет четверть оборота от исходного ориентира фигуры, поэтому явный начальный угол не нужен.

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

`rotation.pptx` содержит одну фигуру и одно поведение вращения. Коллекция, синхронизация и примеры редактирования вращения ниже используют этот файл.

### **Масштабирование**

Используйте [createScaleEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createScaleEffect) с процентами X/Y: [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/scaleeffect/#getFrom) и [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/scaleeffect/#getTo) описывают начальный и конечный размер, а [getBy](https://reference.aspose.com/slides/php-java/aspose.slides/scaleeffect/#getBy) описывает относительное изменение. Здесь 100 означает оригинальный размер.

В примере обе размеры увеличиваются с 100 % до 125 % за две секунды. Использование одинаковых горизонтальных и вертикальных процентов сохраняет пропорции фигуры; разные проценты растягивают одну из измерений сильнее.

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

### **Цвет**

Выберите, как PowerPoint будет интерполировать между [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#getFrom) и [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#getTo) цветами заливки, с помощью [ColorEffect::setColorSpace](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#setColorSpace). [ColorSpace::RGB](https://reference.aspose.com/slides/php-java/aspose.slides/colorspace/) интерполирует каналы красного, зелёного и синего. HSL использует оттенок, насыщенность и яркость. Для HSL [ColorEffect::setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#setDirection) выбирает [по часовой стрелке или против часовой стрелки](https://reference.aspose.com/slides/php-java/aspose.slides/colordirection/) путь вокруг цветового круга. Оба направления проходят от начального цвета к конечному, пока фигура остаётся на месте.

В примере используется [createColorEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createColorEffect) для анимации заливки трёх прямоугольников от красного к синему. Все три стартуют одновременно и продолжаются шесть секунд.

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

Откройте `color-spaces.pptx` в PowerPoint и нажмите **F5**, чтобы запустить показ слайдов. Наблюдайте за заливками в середине перехода. Прямоугольник RGB проходит через тёмно‑фиолетовый, прямоугольник HSL по часовой стрелке — через зелёный, а прямоугольник HSL против часовой стрелки — через ярко‑пурпурный.

![Три прямоугольника, меняющие цвет от красного к синему в PowerPoint, проходящие через тёмно‑фиолетовый, зелёный и ярко‑пурпурный соответственно.](color-spaces.gif)

### **Фильтр**

Используйте [createFilterEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createFilterEffect), чтобы выбрать протирание. [getType](https://reference.aspose.com/slides/php-java/aspose.slides/filtereffect/#getType), [getSubtype](https://reference.aspose.com/slides/php-java/aspose.slides/filtereffect/#getSubtype) и [getReveal](https://reference.aspose.com/slides/php-java/aspose.slides/filtereffect/#getReveal) задают фильтр, направление и то, показывать ли фигуру или скрывать её.

В этом примере настраивается двухсекундное протирание, которое раскрывает фигуру используя подтип направления вправо. Параметры фильтра принадлежат поведению внутри эффекта, поэтому они настраиваются после удаления оригинальных операций предустановки.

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

### **Свойство**

Используйте [createPropertyEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createPropertyEffect) для анимации непрозрачности. [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getFrom), [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getTo) и [getBy](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getBy) — строки, интерпретируемые с помощью [getValueType](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getValueType) и [getCalcMode](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getCalcMode). Выбирайте конечные точки или относительное смещение вместо того, чтобы задавать все три без разбору.

Здесь выбранным атрибутом является непрозрачность, а числовые строки представляют изменение от 25 % непрозрачности к полной непрозрачности. Линейная интерполяция описывает постепенное изменение между этими значениями. При адаптации примера к другому атрибуту выберите тип значения и конечные точки, соответствующие этому атрибуту.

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

### **Установка**

Используйте [createSetEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createSetEffect) для назначения видимости через [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/seteffect/#getTo). Поведение типа set не интерполирует между конечными точками.

В примере выбирается атрибут видимости и присваивается строка `visible`, когда поведение выполняется. Прямоугольник уже видим в этой минимальной презентации, поэтому назначение может не вызвать заметного визуального изменения само по себе. Такая операция полезна как часть более крупного эффекта, который также управляет тем, когда фигура становится скрытой или видимой.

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

### **Команда**

Используйте [createCommandEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createCommandEffect) и настройте [getType](https://reference.aspose.com/slides/php-java/aspose.slides/commandeffect/#getType), [getCommandString](https://reference.aspose.com/slides/php-java/aspose.slides/commandeffect/#getCommandString) и [getShapeTarget](https://reference.aspose.com/slides/php-java/aspose.slides/commandeffect/#getShapeTarget). Поместите WAV‑запись с именем `sample.wav` в рабочий каталог. Этот пример встраивает её с помощью [addAudioFrameEmbedded](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAudioFrameEmbedded) и привязывает команду воспроизведения к аудио‑кадру.

Аудио‑кадр является одновременно целевым объектом эффекта и командой. Это связывает запрос воспроизведения с встраиваемой записью; строка команды сама по себе не указывает, какой медиаресурс контролировать. Эффект настроен на запуск по щелчку во время показа слайдов.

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

Сохранение помещает команду в `command.pptx`; запись не будет воспроизводиться. Для воспроизведения требуется плеер слайд‑шоу, поддерживающий команду и её медиаресурс.

## **Управление коллекцией поведений**

[BehaviorCollection](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/) поддерживает [add](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#add), [insert](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#insert), [remove](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#remove) и [removeAt](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#removeAt). В этом примере открывается `rotation.pptx`, добавляется масштабирование, перемещается перед вращением и удаляется вращение. Удаление и повторное вставление одного и того же объекта изменяют его сохранённую позицию без создания копии.

Последовательность правок меняет коллекцию с rotation–scale на scale–rotation, затем только на scale. Индексы относятся к текущей коллекции, поэтому удаление использует новый индекс вращения после переупорядочения. Финальное перечисление подтверждает, какое поведение будет сохранено.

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

Вывод: `ScaleEffect` — осталось только масштабирование. Порядок в коллекции сам по себе не планирует последовательное воспроизведение поведений. Очищать коллекцию следует только при полной замене её операций.

## **Настройка синхронизации поведения**

Поведение имеет собственный [Timing](https://reference.aspose.com/slides/php-java/aspose.slides/timing/), независимый от синхронизации, возвращаемой [Effect::getTiming](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getTiming). Синхронизация эффекта планирует внешний эффект; синхронизация поведения описывает операцию внутри него.

### **Установка длительности, задержки, повторения и ускорения**

Откройте `rotation.pptx` и задайте длительность ([getDuration](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getDuration)) и задержку триггера ([getTriggerDelayTime](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getTriggerDelayTime)) в секундах, затем настройте количество повторов через [setRepeatCount](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#setRepeatCount). [getAccelerate](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getAccelerate) и [getDecelerate](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getDecelerate) — дроби от длительности; их сумма не должна превышать 1.

Входной файл — тот, который был создан в примере вращения, где первое поведение известно как вращение. Этот пример меняет только синхронизацию того поведения; угол в 90 ° остаётся неизменным. Разделение угла и синхронизации упрощает регулирование темпа без пересоздания анимации.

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

Поведение использует длительность в две секунды, задержку в полсекунды и количество повторов 3. Первые и последние 20 % длительности отведены под ускорение и замедление.

Другие политики повторов включают [getRepeatDuration](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getRepeatDuration), [getRepeatUntilEndSlide](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getRepeatUntilEndSlide) и [getRepeatUntilNextClick](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getRepeatUntilNextClick); выбирайте одну политику вместо одновременного включения всех. [getAutoReverse](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getAutoReverse) воспроизводит анимацию в обратном направлении после прямого прохода. Ускорение и замедление применяются к непрерывным изменениям, а не к дискретным назначениям или командам.

## **Создание траекторного пути**

Используйте [createMotionEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createMotionEffect) для создания движения. Его [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getFrom), [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getTo) и [getBy](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getBy) описывают координаты или смещения в процентах. Для редактируемого маршрута создайте [MotionPath](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/) и назначьте его с помощью [MotionEffect::setPath](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#setPath). [MotionPath](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/) хранит команды пути.

[MotionCommandPathType](https://reference.aspose.com/slides/php-java/aspose.slides/motioncommandpathtype/) выбирает операцию:

| Command | Points | Meaning |
| --- | --- | --- |
| MoveTo | One | Устанавливает начальную позицию. |
| LineTo | One | Перемещает по прямому отрезку к его конечной точке. |
| CurveTo | Three | Следует кубической кривой, задаваемой двумя контрольными точками и конечной точкой. |
| CloseLoop | None | Возвращается к начальной позиции. |
| End | None | Завершает путь. |

[MotionPathPointsType](https://reference.aspose.com/slides/php-java/aspose.slides/motionpathpointstype/) описывает характер редактирования точек, например угол или сглаженную точку. Этот тип не заменяет тип команды. Для примера кривой ниже используйте тип точки «кривая», а для прямых отрезков — тип «угол».

Координаты пути нормированы к размерам слайда: смещение X = 0.25 соответствует одной четверти ширины слайда, а не 0.25 pt. Положительное Y идёт вниз. Абсолютные команды указывают позиции в системе координат пути; относительные команды задают смещения от текущей позиции. Это отдельно от [getOrigin](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getOrigin), который выбирает систему отсчёта пути, и [getPathEditMode](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getPathEditMode), который управляет перемещением пути при перемещении фигуры.

### **Создание прямого пути**

Создайте поведение движения с начальной точкой, одним прямым сегментом и командой завершения. [MotionPath::add](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/#add) принимает тип команды, её точки, тип точки и флаг относительных координат.

Команда начала устанавливает (0, 0), а линия заканчивается в (0.25, 0), давая маршруту горизонтальное смещение в одну четверть ширины слайда. Команда завершения не имеет координатных точек. После назначения пути добавление поведения движения к эффекту связывает этот маршрут с прямоугольником.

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

`motion.pptx` содержит одно поведение движения с тремя командами пути. Последующие примеры редактирования файлов используют эту известную структуру.

### **Сравнение абсолютных и относительных координат**

Эти два объекта пути описывают один и тот же маршрут. Абсолютная команда заканчивается в (0.3, 0.1); относительная команда добавляет (0.1, 0.1) к текущей позиции (0.2, 0).

Оба пути начинаются в одинаковой позиции. Для относительной линии добавьте её X и Y смещения к текущей позиции, чтобы получить конечную точку; для абсолютной линии прочтите конечную точку напрямую. Переключение флага без преобразования координат даст иной маршрут.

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

Назначьте любой из путей поведению движения, чтобы использовать его в презентации. Последний булевый аргумент выбирает относительные координаты для этой команды.


<!-- visual-explanation:custom-animation:start -->
[![Эквивалентные маршруты начинаются в .2,0 и заканчиваются в .3,.1, используя либо абсолютную конечную точку, либо относительное смещение .1,.1.](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*Обе команды пути заканчиваются в (0.3, 0.1). Абсолютная команда непосредственно задаёт эту конечную точку; относительная команда добавляет (0.1, 0.1) к текущей позиции (0.2, 0). Диаграммы показывают арифметику координат пути, а не измеренные пиксели слайда.*
<!-- visual-explanation:custom-animation:end -->

### **Замена линии кривой**

Откройте `motion.pptx` и замените её линейную команду кубической кривой. Сначала укажите две контрольные точки, затем конечную точку.

Начальная позиция задаётся предыдущей командой. Первые две точки формируют кривую, а третья — её конечную точку; они не являются тремя последовательными конечными точками. Обновление типа команды, типа редактирования точек и массива точек одновременно сохраняет сегмент согласованным с новой геометрией.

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

Путь в `curve.pptx` всё ещё имеет три команды; его средняя команда теперь определяет кривую.

## **Просмотр и редактирование сохранённого пути**

Каждый [MotionCmdPath](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/) раскрывает [getPoints](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#getPoints), [getCommandType](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#getCommandType), [getPointsType](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#getPointsType) и [isRelative](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#isRelative). Ниже приведённые примеры используют известный трёхкомандный путь в `motion.pptx`. Для произвольного ввода сначала найдите нужный эффект и проверьте типы команд и количество точек перед редактированием по индексу.

### **Чтение команд и координат**

Прочитайте путь без изменения. Команды End и CloseLoop не требуют точек, поэтому допускайте массив точек, равный null.

Вывод сопоставляет каждый числовой тип команды с её флагом относительных координат перед перечислением точек. Это позволяет отличать конечную точку от смещения до изменения пути. Кривая будет перечислять три точки, тогда как в этом файле прямая линия перечисляет только одну.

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

В списке присутствует начальная точка, абсолютная линия, заканчивающаяся в (0.25, 0), и команда End.

### **Изменение конечной точки**

Откройте `motion.pptx` и замените массив точек линии, чтобы переместить её конечную точку.

Во входном файле индекс 0 — команда начала, индекс 1 — линия. Замена единственной точки линии меняет её назначение без изменения типа команды, синхронизации или позиции в коллекции. Поскольку команда использует абсолютные координаты, новая пара задаёт позицию, а не добавочный смещение.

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

Линия в `motion-endpoint.pptx` заканчивается в (0.4, 0.1); оригинальный файл остаётся без изменений.

### **Замена сегмента**

Используйте [insert](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/#insert) и [removeAt](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/#removeAt), чтобы заменить линию в `motion.pptx`. Вставка сдвигает старую линию к индексу 2.

Это демонстрирует замену объекта команды, а не редактирование его текущих координат. После вставки коллекция временно содержит команду начала, новую линию, старую линию и команду End. Удаление индекса 2 устраняет старую линию и оставляет новый маршрут на месте.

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

Сохранённый путь всё ещё содержит три команды, новая линия заканчивается в (0.2, 0.1), а команда End остаётся последней.

## **Модификация и проверка существующего поведения**

Когда индекс поведения неизвестен, выбирайте его по типу. Этот пример открывает `rotation.pptx`, находит его [RotationEffect](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/), изменяет угол и проверяет сохранённое значение после повторного открытия.

Проверка типа позволяет пропустить поведения, которые не являются вращениями. Второе чтение загружает сохранённый файл в отдельный объект презентации, поэтому сравнение проверяет сохранённые данные, а не значение, остающееся в памяти. Пример по‑прежнему предполагает, что известный эффект первый в основной последовательности; выбор поведения по типу не гарантирует нахождение правильного эффекта в произвольной презентации.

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

Вывод: `Rotation preserved: true`. Применяйте тот же шаблон проверки типа к другим поведениями. Для полной проверки сохранения сравните целевую фигуру, эффект, типы и порядок поведений, синхронизацию и команды пути. Используйте числовой допуск для значений с плавающей точкой. Для презентации с неизвестной анимационной раскладкой см. [Read Shape Animations](/slides/ru/php-java/shape-animation/#read-shape-animations) для обхода основных и интерактивных последовательностей.

## **Порядок поведения, предустановки и воспроизведение**

Порядок в [BehaviorCollection](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/) — это сохранённый порядок операций эффекта. Это не плейлист, в котором каждое поведение автоматически ждёт предыдущее. Синхронизация и внешний эффект определяют планирование. Поведения могут перекрываться, а операции над одним и тем же свойством могут взаимодействовать через настройки [additive](https://reference.aspose.com/slides/php-java/aspose.slides/behavioradditivetype/) и [accumulation](https://reference.aspose.com/slides/php-java/aspose.slides/behavioraccumulatetype/). Не используйте только переупорядочивание коллекции, чтобы расписать «переместить, затем повернуть»; используйте явную синхронизацию или отдельные эффекты, как описано в [Анимация фигур](/slides/ru/php-java/shape-animation/).

[Effect::getType](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getType) и [Effect::getSubtype](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getSubtype) описывают предустановку. Это не полное описание отредактированного дерева поведений. Выбирайте предустановку и подтип до настройки поведений: изменение предустановки может пересоздать коллекцию и отбросить ваши пользовательские операции. Например, смена настроенного эффекта Spin на Fade может заменить его поведение вращения на set и filter. После изменения предустановки или подтипа снова просмотрите коллекцию. Очистка предустановленных поведений может также удалить операции видимости или инициализации, необходимые предустановке. Примеры сознательно используют видимые фигуры и заменяют поведения; они не перестраивают реализацию каждой предустановки.

## **Совместимость форматов**

Сохранённое дерево поведений не гарантирует идентичное воспроизведение во всех просмотрщиках или экспортных рендерерах. Проверяйте сохранённые данные и полученный вывод отдельно.

| Format or output | What to verify |
| --- | --- |
| PPTX | Используйте как основной формат для этих примеров. Переоткройте файл, чтобы проверить редактируемое дерево поведения, затем проверьте воспроизведение в целевой версии PowerPoint. |
| PPT | Устаревшее бинарное представление может отличаться от PPTX. Протестируйте отдельный цикл сохранения‑переоткрытия и воспроизведение; не делайте вывод о поддержке каждой пользовательской комбинации только из успешного вывода PPTX. |
| PDF, PNG, JPEG и другие статические изображения слайдов | Содержат статическое представление слайда, а не воспроизводимую временную шкалу поведения или гарантированный конечный кадр анимации. |
| [HTML5](/slides/ru/php-java/export-to-html5/) | Может воспроизводить поддерживаемые анимации, если в опциях экспорта включена анимация фигур. Тестируйте пользовательские комбинации в браузере. |
| [Animated GIF](/slides/ru/php-java/convert-powerpoint-to-animated-gif/) | Сохраняет отрисованные кадры, а не редактируемые поведения или интерактивные события по щелчку. Проверяйте фактическое отрисованное движение. |
| [Video](/slides/ru/php-java/convert-powerpoint-to-video/) | Рендерит кадры анимации и кодирует их в видео. Поддержка ограничена [поддерживаемыми анимациями и эффектами](/slides/ru/php-java/convert-powerpoint-to-video/#supported-animations-and-effects) рендерера; команды и интерактивные события не превращаются в редактируемую временную шкалу. |

## **FAQ**

**Почему мой эффект уже содержит поведения, прежде чем я что‑то добавил?**

Создание предустановленного эффекта может создать его внутренние операции. Просмотрите их, прежде чем решать, расширять предустановку или заменять её поведения.

**Делает ли перемещение поведения в начало список исполнением его первым?**

Не обязательно. Порядок в коллекции не заменяет синхронизацию. Проверяйте задержки, длительности и взаимодействия между операциями над одним свойством.

**Почему у команды End нет точек?**

Она обозначает конец пути и не требует координат. При просмотре пути, считанного из файла, учитывайте возможность null‑массива точек.

**Достаточен ли успешный круговорот сохранения‑переоткрытия для подтверждения воспроизведения?**

Нет. Переоткрытие подтверждает сохранность проверяемых свойств. Тестируйте плеер слайд‑шоу или анимированный экспорт отдельно, чтобы убедиться в визуальном поведении.