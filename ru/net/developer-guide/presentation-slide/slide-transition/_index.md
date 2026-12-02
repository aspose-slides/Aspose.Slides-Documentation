---
title: Управление переходами слайдов в презентациях в .NET
linktitle: Переход слайда
type: docs
weight: 90
url: /ru/net/slide-transition/
keywords:
- переход слайда
- добавление перехода слайда
- применение перехода слайда
- расширенный переход слайда
- переход Morph
- тип перехода
- эффект перехода
- PowerPoint
- OpenDocument
- презентация
- .NET
- C#
- Aspose.Slides
description: "Применяйте переходы слайдов, настраивайте автоматическое переключение слайдов и кастомизируйте Morph и другие эффекты переходов с Aspose.Slides для .NET."
---
## **Обзор**

Переходы слайдов управляют тем, как слайды отображаются во время показа. С помощью Aspose.Slides для .NET вы можете выбирать эффект перехода для каждого слайда, настраивать переход по щелчку мыши или таймеру и изменять параметры, специфичные для эффекта. В этой статье используются примеры на C# для применения переходов, установки точной длительности переходов, управления таймингом слайдов и создания перехода Morph между двумя слайдами. Примеры также показывают, как сохранять настройки в файл PPTX.

## **Добавить переход слайда**

Чтобы применить переход, загрузите презентацию с помощью класса [Presentation](https://reference.aspose.com/slides/net/aspose.slides/presentation/) и получите свойство слайда [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/). Установите его [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) в значение из перечисления [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/), затем сохраните презентацию.

В следующем примере применяется переход Circle к первому слайду и переход Comb ко второму. Используйте файл `input.pptx` как минимум с двумя слайдами.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");

if (presentation.Slides.Count >= 2)
{
    presentation.Slides[0].SlideShowTransition.Type = TransitionType.Circle;
    presentation.Slides[1].SlideShowTransition.Type = TransitionType.Comb;

    presentation.Save("slide-transitions.pptx", SaveFormat.Pptx);
}
else
{
    Console.WriteLine("The input presentation must contain at least two slides.");
}
```

## **Переход Wheel**

Свойство [Spokes](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/spokes/) интерфейса [IWheelTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/) управляет количеством радиальных секторов, которые раскрывают целевой слайд. Установите [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) перехода слайда в Wheel из [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/), прежде чем получить [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/) как [IWheelTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/).

В этом примере создаются две идентичные пары слайдов: черный слайд, за которым следует слайд с золотым прямоугольником. Целевые слайды используют количество спиц 1 и 8, при том же [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) и явное [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) 8000 миллисекунд, чтобы разница была легко заметна.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation();
var slideWidth = presentation.SlideSize.Size.Width;
var slideHeight = presentation.SlideSize.Size.Height;

var blackSlide = presentation.Slides[0];
blackSlide.Shapes.Clear();
blackSlide.Background.Type = BackgroundType.OwnBackground;
blackSlide.Background.FillFormat.FillType = FillType.Solid;
blackSlide.Background.FillFormat.SolidFillColor.Color = Color.Black;

var destinationSlide = presentation.Slides.AddClone(blackSlide);
var rectangle = destinationSlide.Shapes.AddAutoShape(ShapeType.Rectangle, 0, 0, slideWidth, slideHeight);
rectangle.FillFormat.FillType = FillType.Solid;
rectangle.FillFormat.SolidFillColor.Color = Color.Gold;
rectangle.TextFrame.Text = "Wheel transition";

presentation.Slides.AddClone(blackSlide);
presentation.Slides.AddClone(destinationSlide);

var spokeCounts = new uint[] { 1, 8 };
for (var i = 0; i < spokeCounts.Length; i++)
{
    var transition = presentation.Slides[i * 2 + 1].SlideShowTransition;
    transition.Type = TransitionType.Wheel;
    var wheelTransition = (IWheelTransition)transition.Value;
    wheelTransition.Spokes = spokeCounts[i];
    transition.Speed = TransitionSpeed.Slow;
    transition.Duration = 8000;
}

presentation.Save("wheel-transitions.pptx", SaveFormat.Pptx);
```

Откройте полученную презентацию в PowerPoint и запустите показ слайдов. Перейдите со слайда 1 на слайд 2, затем со слайда 3 на слайд 4. При воспроизведении в PowerPoint проверенное количество спиц 1 раскрывает слайд одним вращением по часовой стрелке; проверенное количество 8 раскрывает его восемью радиальными секторами одновременно. Содержимое целевого слайда и тайминг перехода одинаковы, поэтому различие состоит в количестве раскрывающих секторов.

## **Установить направление Flythrough и отскок**

На целевом слайде установите [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) перехода в `TransitionType.Flythrough` перед получением [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/) как [IFlyThroughTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/). Выбранный тип определяет доступные параметры. Установите [Direction](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/direction/) в `In` или `Out` из [TransitionInOutDirectionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitioninoutdirectiontype/), чтобы выбрать направление движения. Включите [HasBounce](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/hasbounce/), чтобы добавить отскок к перемещению.

В примере создаются слайд с прямоугольником и слайд с кругом, после чего пара клонируется. Оба перехода используют внутреннее направление и длятся две секунды. Только второй имеет отскок.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation();

var source = presentation.Slides[0];
var destination = presentation.Slides.AddEmptySlide(source.LayoutSlide);
source.Shapes.AddAutoShape(ShapeType.Rectangle, 50, 100, 240, 150);
destination.Shapes.AddAutoShape(ShapeType.Ellipse, 380, 200, 200, 200);

presentation.Slides.AddClone(source);
var destinationWithBounce = presentation.Slides.AddClone(destination);

foreach (var slide in new[] { destination, destinationWithBounce })
{
    var transition = slide.SlideShowTransition;
    transition.Type = TransitionType.Flythrough;
    transition.Duration = 2000;
    
    var flythrough = (IFlyThroughTransition)transition.Value;
    flythrough.Direction = TransitionInOutDirectionType.In;
    flythrough.HasBounce = slide == destinationWithBounce;
}

presentation.Save("flythrough.pptx", SaveFormat.Pptx);
```

Откройте `flythrough.pptx` в PowerPoint и нажмите **F5**, чтобы запустить показ слайдов. Перейдите со слайда 1 на слайд 2, чтобы увидеть перемещение без отскока, затем со слайда 3 на слайд 4, чтобы увидеть его с отскоком. Статические изображения слайдов показывают только неподвижные фигуры.

![Показы PowerPoint рядом: внутренний переход Flythrough без отскока слева и с отскоком справа.](flythrough-bounce.gif)

## **Затухание через черный с переходом Reveal**

Установите тип перехода целевого слайда в Reveal, затем используйте [IRevealTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/irevealtransition/) для установки [ThroughBlack](https://reference.aspose.com/slides/net/aspose.slides.slideshow/irevealtransition/throughblack/). В примере создаются исходный слайд цвета морской волны и целевой слайд цвета коралла, после чего оба клонируются, чтобы можно было сравнить одинаковый двухсекундный переход с отключённым и включённым затемнением.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation();

var source = presentation.Slides[0];
var destination = presentation.Slides.AddClone(source);
StyleSlide(source, Color.Teal, "Source");
StyleSlide(destination, Color.Coral, "Destination");
presentation.Slides.AddClone(source);
presentation.Slides.AddClone(destination);

foreach (var index in new[] { 1, 3 })
{
    var transition = presentation.Slides[index].SlideShowTransition;
    transition.Type = TransitionType.Reveal;
    transition.Speed = TransitionSpeed.Slow;
    transition.Duration = 2000;

    var reveal = (IRevealTransition)transition.Value;
    reveal.Direction = TransitionLeftRightDirectionType.Left;
    reveal.ThroughBlack = index == 3;
}

presentation.Save("reveal-transitions.pptx", SaveFormat.Pptx);

void StyleSlide(ISlide slide, Color background, string label)
{
    slide.Background.Type = BackgroundType.OwnBackground;
    slide.Background.FillFormat.FillType = FillType.Solid;
    slide.Background.FillFormat.SolidFillColor.Color = background;

    var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 160, 180, 400, 130);
    shape.TextFrame.Text = label;
    shape.TextFrame.Paragraphs[0].Portions[0].PortionFormat.FontHeight = 44;
}
```

В показе PowerPoint перейдите со слайда 1 на слайд 2. Цвет морской волны плавно переходит непосредственно в коралл. Затем перейдите со слайда 3 на слайд 4. Экран на мгновение затемняется почти до чёрного перед появлением кораллового слайда. Оба слайда сохраняют свои исходные цвета фона.

Ниже строки показывают кадры из PowerPoint с полусекундным интервалом. Сравните средний кадр в каждой строке, чтобы увидеть воздействие настройки.

![Воспроизведение PowerPoint с отключённым ThroughBlack (верх) и включённым (низ). Только нижняя строка проходит через почти чёрный.](reveal-through-black.png)

## **Добавить расширенный переход слайда**

Вы можете настроить, как долго слайд остаётся на экране и будет ли щелчок мышью переводить показ. Следующие свойства управляют этим поведением:

- [AdvanceOnClick](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceonclick/) позволяет зрителю перейти по щелчку мыши.
- [AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/) включает автоматический переход.
- [AdvanceAfterTime](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceaftertime/) задаёт задержку перед автоматическим переходом, в миллисекундах.

Включите как щелчок, так и таймер, чтобы зритель мог перейти по щелчку или дождаться таймера. Чтобы использовать только таймер, установите [AdvanceOnClick](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceonclick/) в `false`. Задержка управляет моментом перехода, но не определяет длительность визуального эффекта перехода.

В этом примере различным слайдам из первых трёх присваиваются разные эффекты и включён автоматический переход через 3, 5 и 7 секунд соответственно. По щелчку мыши также можно перейти к этим слайдам. Используйте файл `input.pptx` как минимум с тремя слайдами.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");

if (presentation.Slides.Count >= 3)
{
    var firstTransition = presentation.Slides[0].SlideShowTransition;
    firstTransition.Type = TransitionType.Circle;
    firstTransition.AdvanceOnClick = true;
    firstTransition.AdvanceAfter = true;
    firstTransition.AdvanceAfterTime = 3000;

    var secondTransition = presentation.Slides[1].SlideShowTransition;
    secondTransition.Type = TransitionType.Comb;
    secondTransition.AdvanceOnClick = true;
    secondTransition.AdvanceAfter = true;
    secondTransition.AdvanceAfterTime = 5000;

    var thirdTransition = presentation.Slides[2].SlideShowTransition;
    thirdTransition.Type = TransitionType.Zoom;
    thirdTransition.AdvanceOnClick = true;
    thirdTransition.AdvanceAfter = true;
    thirdTransition.AdvanceAfterTime = 7000;

    presentation.Save("advanced-transitions.pptx", SaveFormat.Pptx);
}
else
{
    Console.WriteLine("The input presentation must contain at least three slides.");
}
```

Чтобы проверить, включён ли автоматический переход, прочитайте [AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/). Хранение задержки само по себе не указывает, активен ли таймер.

В следующем примере открывается сохранённый выше файл, выводятся все включённые таймеры и отключается автоматический переход для слайдов с задержкой более двух секунд. Для этих слайдов включается переход по щелчку мыши, после чего настройки сохраняются.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("advanced-transitions.pptx");

foreach (var slide in presentation.Slides)
{
    var transition = slide.SlideShowTransition;

    if (transition.AdvanceAfter)
    {
        Console.WriteLine($"Slide {slide.SlideNumber}: advance after {transition.AdvanceAfterTime} ms.");

        if (transition.AdvanceAfterTime > 2000)
        {
            transition.AdvanceAfter = false;
            transition.AdvanceOnClick = true;
        }
    }
}

presentation.Save("adjusted-transitions.pptx", SaveFormat.Pptx);
```

## **Точно управлять таймингом перехода**

Используйте [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) для указания точной длительности эффекта перехода в миллисекундах. Свойство [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/) слайда раскрывает эти настройки через [ISlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/):

| Свойство | Назначение |
| --- | --- |
| [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) | Устанавливает длительность самого эффекта перехода, в миллисекундах. |
| [AdvanceAfterTime](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/advanceaftertime/) | Задает задержку перед автоматическим переходом слайда, в миллисекундах. Включите [AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/) для активации этого таймера. |
| [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) | Выбирает предопределённую категорию скорости из [TransitionSpeed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionspeed/): Slow, Medium или Fast. Используется, когда точная длительность не указана. |

[Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) контролирует только эффект перехода; он не определяет, как долго слайд остаётся видимым. Задержку автоматического перехода настраивайте отдельно. Если явная длительность не задана, Aspose.Slides определяет длительность эффекта по типу перехода и значению [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/).

### **Применить одинаковую длительность ко всем слайдам**

Для согласованного темпа примените один и тот же эффект и точную длительность ко всем слайдам. В этом примере загружается `input.pptx`, выбирается Fade из [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) и каждой переходу задаётся длительность 750 миллисекунд. Автоматический переход включён через 5 000 мс, а переход по щелчку мыши отключён, после чего результат сохраняется в PPTX.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");

foreach (var slide in presentation.Slides)
{
    var transition = slide.SlideShowTransition;
    transition.Type = TransitionType.Fade;
    transition.Duration = 750;

    // Настройте автоматическое продвижение независимо от длительности эффекта.
    transition.AdvanceAfter = true;
    transition.AdvanceAfterTime = 5000;
    transition.AdvanceOnClick = false;
}

presentation.Save("precise-transitions.pptx", SaveFormat.Pptx);
```

### **Установить разные длительности для отдельных слайдов**

Разные слайды могут использовать разные длительности эффектов. Например, используйте короткий переход для титульного слайда и более длительный для введения раздела. В этом примере задаётся 500 мс для первого слайда и 1 200 мс для второго. Используйте файл `input.pptx` как минимум с двумя слайдами.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");

if (presentation.Slides.Count >= 2)
{
    var firstTransition = presentation.Slides[0].SlideShowTransition;
    firstTransition.Type = TransitionType.Fade;
    firstTransition.Duration = 500;

    var secondTransition = presentation.Slides[1].SlideShowTransition;
    secondTransition.Type = TransitionType.Push;
    secondTransition.Duration = 1200;

    presentation.Save("individual-transition-durations.pptx", SaveFormat.Pptx);
}
else
{
    Console.WriteLine("The input presentation must contain at least two slides.");
}
```

### **Координировать переходы с анимированным выводом**

При подготовке [animated GIF](/slides/ru/net/convert-powerpoint-to-animated-gif/), [HTML5 presentation](/slides/ru/net/export-to-html5/) или [video](/slides/ru/net/convert-powerpoint-to-video/) задавайте точные длительности переходов перед экспортом, чтобы они соответствовали задуманному темпу. Например, используйте затухание 600 мс между сценами и отдельно регулируйте задержку перехода каждого слайда, чтобы обеспечить время для озвучки или содержимого.

Для GIF и видео согласуйте частоту кадров вывода с длительностью эффекта: 600 мс соответствует 18 кадрам при 30 кадрах в секунду. В HTML5 включите анимированные переходы в настройках экспорта. Проверьте поддерживаемые эффекты и параметры тайминга выбранного формата и предварительно просмотрите результат, чтобы убедиться в синхронизации.

### **Прочитать существующую длительность перехода**

Прочитайте [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) до изменения перехода, чтобы определить, хранится ли явное значение. Значение `-1` означает, что явная длительность не задана; неотрицательное значение указывает сохранённую длительность в миллисекундах. Неустановленное значение не является рассчитанной длительностью воспроизведения: Aspose.Slides использует тип перехода и значение [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) для её определения. Установка типа перехода может инициализировать длительность, поэтому сначала проверьте исходные настройки.

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("input.pptx");

foreach (var slide in presentation.Slides)
{
    var transition = slide.SlideShowTransition;
    var duration = transition.Duration;

    if (duration >= 0)
    {
        Console.WriteLine($"Slide {slide.SlideNumber}: stored transition duration is {duration} ms.");
    }
    else
    {
        Console.WriteLine($"Slide {slide.SlideNumber}: no explicit duration; timing depends on {transition.Type} and {transition.Speed}.");
    }
}
```

## **Переход Morph**

Переход Morph анимирует изменения между объектами на последовательных слайдах. Чтобы создать простой эффект Morph, клонируйте слайд, переместите или измените размер объекта в копии и примените переход Morph ко второму слайду. Это даёт переходу соответствующие объекты для анимации между их исходным и изменённым состояниями.

В следующем примере создаётся слайд с текстовым прямоугольником, клонируется, а позиция и размер прямоугольника изменяются в копии. Затем для второго слайда выбирается Morph из перечисления [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/). Откройте сохранённый файл в просмотрщике презентаций, поддерживающем Morph, чтобы увидеть эффект во время показа.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation();

var firstSlide = presentation.Slides[0];
var rectangle = firstSlide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 400, 100);
rectangle.TextFrame.Text = "Morph transition";

var secondSlide = presentation.Slides.AddClone(firstSlide);
var movedRectangle = secondSlide.Shapes[0];
movedRectangle.X += 100;
movedRectangle.Y += 50;
movedRectangle.Width -= 200;
movedRectangle.Height -= 10;

secondSlide.SlideShowTransition.Type = TransitionType.Morph;

presentation.Save("morph-transition.pptx", SaveFormat.Pptx);
```

## **Типы перехода Morph**

Перечисление [TransitionMorphType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) управляет тем, как Morph сопоставляет и анимирует содержимое:

- [ByObject](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) рассматривает каждую форму как единый объект.
- [ByWord](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) анимирует текст, сопоставляя слова, где это возможно.
- [ByChar](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) анимирует текст, сопоставляя символы, где это возможно.

Установите [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) перехода в Morph перед получением его [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/). Затем значение предоставляет интерфейс [IMorphTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/imorphtransition/), чьё свойство [MorphType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/imorphtransition/morphtype/) выбирает режим сопоставления.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("morph-transition.pptx");

if (presentation.Slides.Count >= 2)
{
    var transition = presentation.Slides[1].SlideShowTransition;
    transition.Type = TransitionType.Morph;

    if (transition.Value is IMorphTransition morphTransition)
    {
        morphTransition.MorphType = TransitionMorphType.ByWord;
        presentation.Save("morph-by-word.pptx", SaveFormat.Pptx);
    }
    else
    {
        Console.WriteLine("Morph transition options are unavailable.");
    }
}
else
{
    Console.WriteLine("The input presentation must contain at least two slides.");
}
```

<!-- visual-explanation:slide-transition:start -->
[![Единицы сопоставления Morph показаны как целая форма, отдельные слова и отдельные символы.](visual-slide-transition-76bdbee41cb7.svg)](visual-slide-transition-76bdbee41cb7.svg)

*Morph может сопоставлять целые формы, слова или символы, где это возможно. Эти рамки обозначают сопоставляемые единицы, а не наблюдаемое движение. В примере выбран ByWord на втором слайде.*
<!-- visual-explanation:slide-transition:end -->

## **Установить эффекты перехода**

Некоторые переходы раскрывают дополнительные параметры, такие как направление или начало эффекта с чёрного экрана. Доступные параметры зависят от выбранного перехода [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/). Сначала установите тип, затем используйте соответствующий интерфейс из его [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/).

В следующем примере применяется переход Cut к первому слайду `input.pptx`. Через [IOptionalBlackTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/ioptionalblacktransition/) устанавливается [FromBlack](https://reference.aspose.com/slides/net/aspose.slides.slideshow/ioptionalblacktransition/fromblack/) так, чтобы переход начинался с чёрного экрана.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;
using Aspose.Slides.SlideShow;

using var presentation = new Presentation("input.pptx");
var transition = presentation.Slides[0].SlideShowTransition;
transition.Type = TransitionType.Cut;

if (transition.Value is IOptionalBlackTransition cutTransition)
{
    cutTransition.FromBlack = true;
    presentation.Save("cut-from-black.pptx", SaveFormat.Pptx);
}
else
{
    Console.WriteLine("Cut transition options are unavailable.");
}
```

## **FAQ**

**Могу ли я контролировать скорость воспроизведения перехода слайда?**

Да. Предпочитайте [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/), когда нужна точная длительность эффекта в миллисекундах. Используйте [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/), когда достаточно предопределённой категории [TransitionSpeed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionspeed/): Slow, Medium или Fast, и явная длительность не задаётся. Эти настройки управляют эффектом перехода независимо от задержки автоматического перехода.

**Можно ли прикрепить звук к переходу и заставить его зацикливаться?**

Да. Назначьте встроенный аудиофайл свойству [Sound](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/sound/), установите [SoundMode](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/soundmode/) в `StartSound` из перечисления [TransitionSoundMode](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionsoundmode/) и включите [SoundLoop](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/soundloop/). Звук будет зацикливаться до следующего звукового события в показе.

**Какой самый быстрый способ применить один и тот же переход ко всем слайдам?**

Пройдите по коллекции [Slides](https://reference.aspose.com/slides/net/aspose.slides/presentation/slides/) презентации и установите каждому слайду свойству перехода [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) одно и то же значение. При этом в том же цикле задайте любые параметры тайминга и эффекта, чтобы поведение было одинаковым на всех слайдах.

**Как проверить, какой переход установлен на текущем слайде?**

Прочитайте свойство [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) у [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/) слайда. Оно возвращает значение из перечисления [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/); `None` означает, что переход не задан.