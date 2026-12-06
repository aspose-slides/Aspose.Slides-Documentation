---
title: Создать и изменить пользовательские анимационные поведения в Python
linktitle: Пользовательская анимация
type: docs
weight: 151
url: /ru/python-net/custom-animation/
keywords:
- пользовательская анимация
- анимационное поведение
- путь движения
- PowerPoint
- презентация
- Python
- Aspose.Slides
description: "Создавайте, просматривайте и изменяйте пользовательские анимационные поведения и редактируемые пути движения в презентациях PowerPoint с помощью Aspose.Slides для Python через .NET."
---
## **Обзор**

Пользовательские анимационные поведения позволяют управлять отдельными операциями внутри анимационного эффекта, например изменением цвета, вращением формы или следованием по редактируемому пути движения. Это руководство показывает, как создавать и комбинировать поведения, настраивать их тайминг, просматривать и изменять существующие анимации, а также проверять, сохраняются ли их свойства при сохранении и повторном открытии презентации.

Для предопределённых эффектов и триггеров щелчка см. [Анимация фигур](/slides/ru/python-net/shape-animation/).

## **Понимание модели анимации**

Анимация организована как **Timeline → Sequence → Effect → Behaviors**:

- Таймлайн слайда [таймлайн](https://reference.aspose.com/slides/python-net/aspose.slides/baseslide/timeline/) содержит его основную последовательность и интерактивные последовательности.
- [Последовательность](https://reference.aspose.com/slides/python-net/aspose.slides.animation/sequence/) содержит эффекты, потенциально ориентированные на разные формы.
- [Эффект](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/) определяет целевую форму, предустановку, подтип и тайминг эффекта.
- [Effect.behaviors](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/behaviors/) содержит операции, реализующие эффект: изменение цвета, перемещение, вращение, установка свойства и т.д.

## **Создание отдельных поведений**

Вызовите [Sequence.add_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/sequence/add_effect/) для создания эффекта и доступа к его [behaviors](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/behaviors/) коллекции. Предустановка может автоматически заполнять эту коллекцию. Сохраняйте её операции при расширении предустановки или используйте [clear](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/clear/) когда намеренно заменяете их.

[BehaviorFactory](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/) создаёт восемь типов поведений, показанных ниже. Движение рассматривается в [Создать путь движения](#build-a-motion-path). Каждый пример создания представляет собой полную программу; последующие примеры редактирования указывают, какой файл вывода они используют.

### **Вращение**

Используйте [create_rotation_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_rotation_effect/) для создания вращения. [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/by/) задаёт относительный угол в градусах; [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/from_/) и [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/to/) указывают конечные точки.

Пример начинается с эффекта Spin, заменяет его предустановленные операции одной операцией вращения и задаёт этой операции продолжительность в две секунды. Относительный угол в 90 градусов соответствует четверти оборота от исходной ориентации формы, поэтому отдельный начальный угол указывать не требуется.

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

`rotation.pptx` содержит одну форму и одно поведение вращения. Коллекция, тайминг и примеры редактирования вращения ниже используют этот файл.

### **Масштабирование**

Используйте [create_scale_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_scale_effect/) с процентами X/Y: [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/from_/) и [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/to/) описывают начальный и конечный размер, а [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/by/) описывает относительное изменение. Здесь 100 означает исходный размер.

Пример увеличивает оба измерения с 100 % до 125 % за две секунды. Использование одинаковых горизонтальных и вертикальных процентов сохраняет пропорции формы; разные проценты растягивают одну из сторон сильнее.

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

### **Цвет**

Выберите, как PowerPoint интерполирует между [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/from_/) и [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/to/) цветами заливки, используя [ColorEffect.color_space](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/color_space/). [ColorSpace.RGB](https://reference.aspose.com/slides/python-net/aspose.slides.animation/colorspace/) интерполирует каналы красного, зелёного и синего. HSL использует оттенок, насыщенность и светлоту. Для HSL [ColorEffect.direction](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/direction/) выбирает [clockwise or counterclockwise](https://reference.aspose.com/slides/python-net/aspose.slides.animation/colordirection/) путь вокруг цветового круга. Оба направления проходят от начального цвета к конечному, пока форма остаётся на месте.

Пример использует [create_color_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_color_effect/) для анимации заливки трёх прямоугольников от красного к синему. Все три запускаются одновременно и продолжаются шесть секунд.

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

Откройте `color-spaces.pptx` в PowerPoint и нажмите **F5**, чтобы запустить показ слайдов. Наблюдайте за заливкой в середине перехода. Прямоугольник RGB проходит через тёмно‑фиолетовый, прямоугольник HSL по часовой стрелке — через зелёный, а против часовой — через ярко‑пурпурный.

![Три прямоугольника, меняющие цвет от красного к синему в PowerPoint, проходя соответственно через тёмно‑фиолетовый, зелёный и пурпурный.](color-spaces.gif)

### **Фильтр**

Используйте [create_filter_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_filter_effect/) для выбора стирания. [type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/type/), [subtype](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/subtype/) и [reveal](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/reveal/) задают фильтр, направление и то, раскрывать ли форму или скрывать её.

Пример настраивает двухсекундное стирание, раскрывающее форму с помощью подтипа «right-direction». Параметры фильтра принадлежат поведению внутри эффекта, поэтому они конфигурируются после удаления оригинальных операций предустановки.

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

### **Свойство**

Используйте [create_property_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_property_effect/) для анимации непрозрачности. [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/from_/), [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/to/) и [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/by/) — строки, интерпретируемые с помощью [value_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/value_type/) и [calc_mode](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/calc_mode/). Выбирайте конечные значения или относительное смещение, а не задавайте все три без разбора.

Здесь выбранным атрибутом является непрозрачность, а числовые строки представляют изменение от 25 % непрозрачности до полной непрозрачности. Линейная интерполяция описывает постепенное изменение между этими значениями. При адаптации примера к другому атрибуту выберите тип значения и конечные значения, соответствующие этому атрибуту.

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

### **Установка**

Используйте [create_set_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_set_effect/) для назначения видимости через [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/seteffect/to/). Поведение установки не интерполирует между конечными точками.

Пример выбирает атрибут видимости и назначает строку `visible` когда поведение выполняется. Прямоугольник уже видим в этой минимальной презентации, поэтому назначение может не дать заметного визуального изменения само по себе. Такая операция полезна как часть более крупного эффекта, который также управляет тем, когда форма скрывается или отображается.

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

### **Команда**

Используйте [create_command_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_command_effect/) и задайте [type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/type/), [command_string](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/command_string/) и [shape_target](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/shape_target/). Поместите WAV‑запись `sample.wav` в рабочий каталог. Пример встраивает её с помощью [add_audio_frame_embedded](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_audio_frame_embedded/) и привязывает команду воспроизведения к аудиокадру.

Аудиокадр одновременно является целью эффекта и целью команды. Это связывает запрос воспроизведения с встроенной записью; строка команды сама по себе не указывает, какой медиаресурс контролировать. Эффект настроен на запуск по щелчку во время показа слайдов.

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

Сохранение хранит команду в `command.pptx`; она не воспроизводит запись. Воспроизведение требует проигрывателя слайдов, поддерживающего команду и её медиаприёмник.

## **Управление коллекцией поведений**

[BehaviorCollection](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/) поддерживает [add](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/add/), [insert](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/insert/), [remove](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/remove/), и [remove_at](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/remove_at/). Этот пример открывает `rotation.pptx`, добавляет масштабирование, перемещает его перед вращением и удаляет вращение. Удаление и повторное вставление того же объекта меняет его сохранённую позицию без создания копии.

Последовательность правок меняет коллекцию с rotation–scale на scale–rotation, а затем только на scale. Индексы относятся к текущей коллекции, поэтому удаление использует новый индекс вращения после переупорядочения. Финальный перебор подтверждает, какое поведение будет сохранено.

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

Результатом является `ScaleEffect`: остаётся только масштабирование. Порядок в коллекции сам по себе не планирует последовательное выполнение. Очищайте коллекцию только когда заменяете все её операции.

## **Настройка тайминга поведения**

[Behavior.timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/timing/) раскрывает [Timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/), независимо от [Effect.timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/timing/). Тайминг эффекта планирует сам эффект; тайминг поведения описывает операцию внутри него.

### **Установить продолжительность, задержку, повторения и ускорение**

Откройте `rotation.pptx` и задайте [duration](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/duration/) и [trigger_delay_time](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/trigger_delay_time/) в секундах, затем настройте [repeat_count](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_count/). [accelerate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/accelerate/) и [decelerate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/decelerate/) — доли от продолжительности; их сумма не должна превышать 1.

Входной файл — тот, что был создан в примере вращения, где первое поведение известно как вращение. Этот пример меняет только тайминг данного поведения; его угол в 90 градусов остаётся прежним. Разделение угла и тайминга упрощает корректировку скорости без перестройки анимации.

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

Поведение использует двухсекундную продолжительность, полусекундную задержку и количество повторений = 3. Первые и последние 20 % его продолжительности отведены под ускорение и замедление.

Другие политики повторения включают [repeat_duration](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_duration/), [repeat_until_end_slide](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_until_end_slide/), и [repeat_until_next_click](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_until_next_click/); выбирайте одну политику, а не включайте их все одновременно. [auto_reverse](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/auto_reverse/) воспроизводит анимацию в обратном порядке после прямого прохода. Ускорение и замедление применяются к непрерывным изменениям, а не к дискретным присваиваниям или командам.

## **Создать путь движения**

Используйте [create_motion_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_motion_effect/) для создания движения. Его [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/from_/), [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/to/) и [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/by/) описывают координаты или смещения в процентах. Для редактируемого маршрута создайте [MotionPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/) и назначьте его свойству [MotionEffect.path](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/path/). [MotionPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/) хранит команды пути.

[MotionCommandPathType](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncommandpathtype/) выбирает операцию:

| Команда | Точки | Значение |
| --- | --- | --- |
| MOVE_TO | Одна | Установить начальную позицию. |
| LINE_TO | Одна | Перейти по прямому отрезку к его конечной точке. |
| CURVE_TO | Три | Следовать кубической кривой, определяемой двумя контрольными точками и конечной точкой. |
| CLOSE_LOOP | Нет | Вернуться к начальной позиции. |
| END | Нет | Завершить путь. |

[MotionPathPointsType](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpathpointstype/) описывает характеристики редактирования точек, такие как угловые или гладкие точки. Это не заменяет тип команды. Для примера с кривой используйте тип точки «curve», а для прямых сегментов — тип «corner».

Координаты пути нормализованы по размерам слайда: смещение X = 0.25 представляет одну четверть ширины слайда, а не 0.25 пунктов. Положительный Y направлен вниз. Абсолютные команды задают позиции в системе координат пути; относительные команды задают смещения от текущей позиции. Это отдельно от [origin](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/origin/), который выбирает базовую систему пути, и [path_edit_mode](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/path_edit_mode/), который управляет тем, как путь перемещается при перемещении формы.

### **Создать прямой путь**

Создайте поведение движения с начальной точкой, одним прямым сегментом и командой завершения. [MotionPath.add](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/add/) принимает тип команды, её точки, тип точки и флаг относительных координат.

Команда начала устанавливает (0, 0), а линия заканчивается в (0.25, 0), задавая путь с горизонтальным смещением в одну четверть ширины слайда. Команда завершения не имеет координатных точек. После назначения пути добавление поведения движения к эффекту связывает этот маршрут с прямоугольником.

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

`motion.pptx` содержит одно поведение движения с тремя командами пути. Последующие примеры редактирования файла используют эту известную структуру.

### **Сравнить абсолютные и относительные координаты**

Эти два объекта пути описывают один и тот же маршрут. Абсолютная команда заканчивается в (0.3, 0.1); относительная команда добавляет (0.1, 0.1) к текущей позиции (0.2, 0).

Оба пути начинаются в одной и той же позиции. Для относительной линии добавьте её X и Y смещения к текущей позиции, чтобы получить конечную точку; для абсолютной линии просто прочитайте конечную точку. Переключение флага без преобразования координат описывает другой маршрут.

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

Назначьте любой из путей поведению движения, чтобы использовать его в презентации. Последний булевый аргумент выбирает относительные координаты для этой команды.


<!-- visual-explanation:custom-animation:start -->
[![Эквивалентные маршруты начинаются в .2,0 и заканчиваются в .3,.1, используя либо абсолютную конечную точку, либо относительное смещение .1,.1.](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*Обе команды пути заканчиваются в (0.3, 0.1). Абсолютная команда указывает эту конечную точку; относительная команда добавляет (0.1, 0.1) к текущей позиции (0.2, 0). Диаграммы показывают арифметику координат пути, а не измеренные пиксели слайда.*
<!-- visual-explanation:custom-animation:end -->

### **Заменить линию кривой**

Откройте `motion.pptx` и замените её команду линии кубической кривой. Сначала укажите две контрольные точки, а затем конечную точку.

Начальная позиция задаётся предыдущей командой. Первые две точки формируют кривую, а третья — её конечную точку; они не являются тремя последовательными конечными точками. Обновление типа команды, типа редактирования точек и массива точек одновременно сохраняет сегмент согласованным с новой геометрией.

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

Путь в `curve.pptx` по‑прежнему имеет три команды; её средняя команда теперь определяет кривую.

## **Просмотр и редактирование сохранённого пути**

Каждый [MotionCmdPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/) раскрывает [points](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/points/), [command_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/command_type/), [points_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/points_type/), и [is_relative](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/is_relative/). Ниже приведённые примеры используют известный трёхкомандный путь в `motion.pptx`. Для произвольного входа найдите нужный эффект и проверьте типы команд и количество точек перед редактированием по индексу.

### **Чтение команд и координат**

Прочитайте путь без изменения. Команды End и Close‑Loop не требуют точек, поэтому допускайте массив точек `None`.

Вывод сопоставляет каждую команду с её флагом относительных координат перед перечислением точек. Это позволяет различать конечную точку и смещение перед изменением пути. Кривая будет выводить три точки, тогда как прямая линия в этом файле выводит лишь одну.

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

Список содержит начальную точку, абсолютную линию, заканчивающуюся в (0.25, 0), и команду End.

### **Изменить конечную точку**

Откройте `motion.pptx` и замените массив точек линии, чтобы переместить её конечную точку.

Во входном файле индекс 0 — начальная команда, индекс 1 — линия. Замена единственной точки линии меняет её назначение без изменения типа команды, тайминга или позиции в коллекции. Поскольку команда использует абсолютные координаты, новая пара указывает позицию, а не добавленное смещение.

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]

    motion = effect.behaviors[0]
    motion.path[1].points = [draw.PointF(0.4, 0.1)]

    presentation.save("motion-endpoint.pptx", slides.export.SaveFormat.PPTX)
```

Линия в `motion-endpoint.pptx` заканчивается в (0.4, 0.1); исходный файл остаётся без изменений.

### **Заменить сегмент**

Используйте [insert](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/insert/) и [remove_at](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/remove_at/) для замены линии в `motion.pptx`. Вставка смещает старую линию на индекс 2.

Это демонстрирует замену объекта команды, а не редактирование её существующих координат. После вставки коллекция временно содержит начальную команду, новую линию, старую линию и команду End. Удаление индекса 2 отбрасывает старую линию, оставляя новый маршрут на месте.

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

Сохранённый путь всё ещё имеет три команды, при этом новая линия заканчивается в (0.2, 0.1), а команда End остаётся последней.

## **Модификация и проверка существующего поведения**

Когда индекс поведения неизвестен, выбирайте его по типу. Этот пример открывает `rotation.pptx`, находит его [RotationEffect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/), меняет угол и проверяет сохранённое значение после повторного открытия.

Проверка типа позволяет пропустить поведения, которые не являются вращениями. Второе загрузка читает сохранённый файл в отдельный объект презентации, так что сравнение проверяет сохранённые данные, а не значение, оставшееся в памяти. Пример по‑прежнему предполагает, что известный эффект находится первым в основной последовательности; выбор поведения по типу не находит правильный эффект в произвольной презентации.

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

Вывод: `Rotation preserved: True`. Применяйте тот же шаблон проверки типов к другим поведениям. Для полного контроля сравнивайте целевую форму, эффект, типы и порядок поведений, тайминг и команды пути. Используйте числовой допуск для значений с плавающей запятой. Для презентации с неизвестной структурой анимации см. [Read Shape Animations](/slides/ru/python-net/shape-animation/#read-shape-animations) для обхода основных и интерактивных последовательностей.

## **Порядок поведения, предустановки и воспроизведение**

Порядок в [BehaviorCollection](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/) — это сохранённый порядок операций эффекта. Это не плейлист, в котором каждое поведение автоматически ждёт предыдущее. Тайминг и окружающий эффект определяют планирование. Поведения могут накладываться, а операции над одним свойством могут взаимодействовать через [additive](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/additive/) и [accumulate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/accumulate/). Не используйте только переупорядочивание коллекции для планирования «переместить, затем вращать»; используйте явный тайминг или отдельные эффекты, как описано в [Анимация фигур](/slides/ru/python-net/shape-animation/).

Тип эффекта [type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/type/) и [subtype](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/subtype/) описывают его предустановку. Они не являются полным описанием отредактированного дерева поведений. Сначала выбирайте предустановку и подтип, а затем настраивайте поведения: изменение предустановки может пересоздать коллекцию и удалить ваши пользовательские операции. Например, изменение настроенного эффекта Spin на Fade может заменить его поведение вращения на поведения set и filter. После изменения предустановки или подтипа снова проверьте коллекцию. Очистка предустановленных поведений также может удалить операции видимости или инициализации, необходимые предустановке. Примеры сознательно используют видимые формы и заменяют поведения; они не воссоздают реализацию каждой предустановки.

## **Совместимость форматов**

Сохранённое дерево поведения не гарантирует идентичное воспроизведение в каждом просмотрщике или экспортном рендерере. Проверяйте сохранённые данные и отрендеренный результат отдельно.

| Формат или вывод | Что проверять |
| --- | --- |
| PPTX | Использовать как основной формат для этих примеров. Открыть его снова, чтобы проверить редактируемое дерево поведения, затем проверить воспроизведение в целевой версии PowerPoint. |
| PPT | Устаревшее бинарное представление может отличаться от PPTX. Тестировать отдельный цикл сохранения‑повторного открытия и воспроизведение; не делайте выводы о поддержке каждой пользовательской комбинации только из успешного вывода PPTX. |
| PDF, PNG, JPEG и другие статические изображения слайдов | Содержат статическое представление слайда, а не воспроизводимую временную шкалу поведения или гарантированный конечный кадр анимации. |
| [HTML5](/slides/ru/python-net/export-to-html5/) | Может воспроизводить поддерживаемые анимации, когда включена анимация фигур в параметрах экспорта. Тестировать пользовательские комбинации в браузере. |
| [Animated GIF](/slides/ru/python-net/convert-powerpoint-to-animated-gif/) | Хранит отрендеренные кадры, а не редактируемые поведения или интерактивные триггеры. Проверять фактическое отрендеренное движение. |
| [Video](/slides/ru/python-net/convert-powerpoint-to-video/) | Рендерит кадры анимации и кодирует их в видео. Поддержка ограничена [поддерживаемыми анимациями и эффектами](/slides/ru/python-net/convert-powerpoint-to-video/#supported-animations-and-effects) рендерера; команды и интерактивные события не становятся редактируемой временной шкалой. |

## **FAQ**

**Почему мой эффект уже содержит поведения, прежде чем я добавил их?**

Создание предопределённого эффекта может создать его базовые операции. Просмотрите их перед тем, как решить, расширять предустановку или заменять её поведения.

**Перемещение поведения в начало заставит его воспроизводиться первым?**

Не обязательно. Порядок в коллекции не заменяет тайминг. Проверяйте задержки, продолжительности и взаимодействия между операциями над одним свойством.

**Почему у команды End нет точек?**

Она обозначает конец пути и не требует координат. При просмотре пути из файла проверяйте наличие массива точек `None`.

**Достаточен ли успешный круговой проход для подтверждения воспроизведения?**

Нет. Повторное открытие подтверждает сохранность проверенных свойств. Тестируйте проигрыватель слайд‑шоу или анимированный экспорт отдельно, чтобы подтвердить визуальное поведение.