---
title: Utwórz i modyfikuj niestandardowe zachowania animacji w Pythonie
linktitle: Niestandardowa animacja
type: docs
weight: 151
url: /pl/python-net/custom-animation/
keywords:
- niestandardowa animacja
- zachowanie animacji
- ścieżka ruchu
- PowerPoint
- prezentacja
- Python
- Aspose.Slides
description: "Twórz, przeglądaj i modyfikuj niestandardowe zachowania animacji oraz edytowalne ścieżki ruchu w prezentacjach PowerPoint przy użyciu Aspose.Slides dla Pythona w .NET."
---
## **Przegląd**

Niestandardowe zachowania animacji pozwalają kontrolować poszczególne operacje w ramach efektu animacji, takie jak zmiana koloru, obrót kształtu lub podążanie za edytowalną ścieżką ruchu. Ten przewodnik pokazuje, jak tworzyć i łączyć zachowania, konfigurować ich synchronizację, przeglądać i modyfikować istniejące animacje oraz weryfikować, że ich własności przetrwają zapis i ponowne otwarcie prezentacji.

Dla gotowych efektów i wyzwalaczy kliknięcia zobacz [Shape Animation](/slides/pl/python-net/shape-animation/).

## **Zrozumienie modelu animacji**

Animacja jest uporządkowana jako **Timeline → Sequence → Effect → Behaviors**:

- [timeline](https://reference.aspose.com/slides/python-net/aspose.slides/baseslide/timeline/) slajdu zawiera główną sekwencję oraz sekwencje interaktywne.
- [Sequence](https://reference.aspose.com/slides/python-net/aspose.slides.animation/sequence/) zawiera efekty, które mogą odnosić się do różnych kształtów.
- [Effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/) identyfikuje docelowy kształt, preset, podtyp i synchronizację efektu.
- [Effect.behaviors](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/behaviors/) zawiera operacje realizujące efekt: zmianę koloru, przemieszczenie, obrót, ustawienie własności itd.

## **Tworzenie pojedynczych zachowań**

Wywołaj [Sequence.add_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/sequence/add_effect/), aby utworzyć efekt i uzyskać dostęp do jego kolekcji [behaviors](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/behaviors/). Preset może automatycznie wypełnić tę kolekcję. Zachowaj jego operacje przy rozszerzaniu presetu lub użyj [clear](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/clear/) przy celowym ich zastąpieniu.

[BehaviorFactory](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/) tworzy osiem typów zachowań zilustrowanych poniżej. Ruch jest opisany w sekcji [Build a Motion Path](#build-a-motion-path). Każdy przykład tworzenia jest pełnym programem; późniejsze przykłady edycji podają, którego pliku wyjściowego używają.

### **Rotation**

Użyj [create_rotation_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_rotation_effect/), aby utworzyć obrót. [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/by/) określa względny kąt w stopniach; [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/from_/) i [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/to/) określają punkty końcowe.

Przykład rozpoczyna się od efektu Spin, zastępuje jego operacje presetowe jednym zachowaniem obrotu i nadaje temu zachowaniu dwusekundowy czas trwania. Względny kąt 90 stopni oznacza ćwierć obrotu względem początkowej orientacji kształtu, więc nie jest potrzebny jawny kąt początkowy.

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

`rotation.pptx` zawiera jeden kształt i jedno zachowanie obrotu. Kolekcja, synchronizacja i przykłady edycji obrotu poniżej używają tego pliku.

### **Scale**

Użyj [create_scale_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_scale_effect/) z wartościami procentowymi X/Y: [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/from_/) i [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/to/) opisują początkowy i końcowy rozmiar, a [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/by/) opisuje zmianę względną. Tutaj 100 oznacza oryginalny rozmiar.

Przykład zwiększa obie wymiary z 100 % do 125 % w ciągu dwóch sekund. Użycie równych wartości procentowych w poziomie i pionie zachowuje proporcje kształtu; różne wartości rozciągną jedną ze stron bardziej niż drugą.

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

### **Color**

Wybierz, jak PowerPoint interpoluje między wypełnieniami [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/from_/) i [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/to/) przy użyciu [ColorEffect.color_space](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/color_space/). [ColorSpace.RGB](https://reference.aspose.com/slides/python-net/aspose.slides.animation/colorspace/) interpoluje kanały czerwony, zielony i niebieski. HSL używa odcienia, nasycenia i jasności. Dla HSL [ColorEffect.direction](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/direction/) wybiera [clockwise or counterclockwise](https://reference.aspose.com/slides/python-net/aspose.slides.animation/colordirection/) ścieżkę wokół koła odcieni. Oba kierunki odtwarzają od koloru początkowego do końcowego, przy zachowaniu stałego położenia kształtu.

Przykład używa [create_color_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_color_effect/) do animacji wypełnienia trzech prostokątów od czerwieni do niebieskiego. Wszystkie trzy zaczynają jednocześnie i trwają sześć sekund.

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

Otwórz `color-spaces.pptx` w PowerPoint i naciśnij **F5**, aby uruchomić pokaz slajdów. Obserwuj wypełnienia w połowie przejścia. Prostokąt RGB przechodzi przez ciemny fiolet, prostokąt HSL w kierunku zgodnym z ruchem wskazówek zegara przez zielony, a prostokąt HSL w kierunku przeciwnym przez jasny magenta.

![Trzy prostokąty zmieniające kolor z czerwonego na niebieski w PowerPoint, kolejno przez ciemny fiolet, zielony i magenta.](color-spaces.gif)

### **Filter**

Użyj [create_filter_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_filter_effect/), aby wybrać wycieranie. [type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/type/), [subtype](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/subtype/) i [reveal](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/reveal/) określają filtr, kierunek oraz to, czy kształt ma być odsłonięty czy ukryty.

Przykład konfiguruje dwusekundowe wycieranie odsłaniające kształt przy użyciu podtypu right-direction. Ustawienia filtru należą do zachowania wewnątrz efektu, więc są konfigurowane po usunięciu oryginalnych operacji presetu.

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

### **Property**

Użyj [create_property_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_property_effect/), aby animować przezroczystość. [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/from_/), [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/to/), i [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/by/) są łańcuchami interpretowanymi przy użyciu [value_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/value_type/) i [calc_mode](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/calc_mode/). Wybierz punkty końcowe lub przesunięcie względne, zamiast ustawiać wszystkie trzy jednocześnie.

W tym przykładzie wybraną własnością jest przezroczystość, a łańcuchy liczbowe opisują zmianę z 25 % przezroczystości do pełnej nieprzezroczystości. Interpolacja liniowa opisuje stopniową zmianę pomiędzy tymi wartościami. Przy adaptacji przykładu do innej własności wybierz odpowiedni typ wartości oraz wartości końcowe zgodne z tą własnością.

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

### **Set**

Użyj [create_set_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_set_effect/), aby ustawić widoczność przy użyciu [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/seteffect/to/). Zachowanie typu set nie interpoluje pomiędzy punktami końcowymi.

Przykład wybiera własność widoczności i przypisuje łańcuch `visible` w momencie uruchomienia zachowania. Prostokąt jest już widoczny w tej minimalnej prezentacji, więc przypisanie może nie wywołać oczywistej zmiany wizualnej samodzielnie. Taka operacja jest przydatna jako część większego efektu, który również kontroluje, kiedy kształt ma być ukryty lub widoczny.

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

### **Command**

Użyj [create_command_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_command_effect/) i skonfiguruj [type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/type/), [command_string](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/command_string/), oraz [shape_target](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/shape_target/). Umieść plik WAV o nazwie `sample.wav` w katalogu roboczym. Ten przykład osadza go przy użyciu [add_audio_frame_embedded](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_audio_frame_embedded/) i dołącza polecenie odtworzenia do klatki audio.

Klatka audio jest zarówno celem efektu, jak i celem polecenia. Łączy to żądanie odtworzenia z osadzonym nagraniem; sam łańcuch polecenia nie wskazuje, który obiekt multimedialny ma być kontrolowany. Efekt jest skonfigurowany, aby rozpocząć się po kliknięciu podczas pokazu slajdów.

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

Zapis zapisuje polecenie w `command.pptx`; nie odtwarza ono nagrania. Odtwarzanie wymaga odtwarzacza pokazu slajdów, który obsługuje polecenie i jego docelowy plik multimedialny.

## **Zarządzanie kolekcją zachowań**

[BehaviorCollection](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/) obsługuje [add](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/add/), [insert](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/insert/), [remove](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/remove/), oraz [remove_at](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/remove_at/). Ten przykład otwiera `rotation.pptx`, dodaje skalowanie, przenosi je przed obrót i usuwa obrót. Usunięcie i ponowne wstawienie tego samego obiektu zmienia jego zapisane położenie bez tworzenia kopii.

Sekwencja edycji zmienia kolekcję z rotation‑scale na scale‑rotation, a potem do samego scale. Indeksy odnoszą się do bieżącej kolekcji, więc usunięcie używa nowego indeksu obrotu po przestawieniu. Końcowe wyliczenie potwierdza, które zachowanie zostanie zapisane.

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

Wynikiem jest `ScaleEffect`: pozostaje tylko skalowanie. Kolejność w kolekcji nie planuje zachowań jeden po drugim. Czyść kolekcję tylko wtedy, gdy zamierzasz zastąpić wszystkie jej operacje.

## **Konfigurowanie synchronizacji zachowań**

[Behavior.timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/timing/) udostępnia [Timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/), niezależnie od [Effect.timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/timing/). Synchronizacja efektu planuje otaczający efekt; synchronizacja zachowania opisuje operację wewnątrz niego.

### **Ustawienie czasu trwania, opóźnienia, powtórzeń i przyspieszenia**

Otwórz `rotation.pptx` i ustaw [duration](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/duration/) oraz [trigger_delay_time](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/trigger_delay_time/) w sekundach, a następnie skonfiguruj [repeat_count](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_count/). [accelerate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/accelerate/) i [decelerate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/decelerate/) to ułamki czasu trwania; ich suma nie powinna przekraczać 1.

Plik wejściowy to ten utworzony w przykładzie obrotu, w którym pierwsze zachowanie jest znane jako obrót. Ten przykład zmienia tylko synchronizację tego zachowania; kąt 90 stopni pozostaje niezmieniony. Rozdzielenie kąta i synchronizacji ułatwia dostosowanie tempa bez konieczności przebudowy animacji.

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

Zachowanie używa dwusekundowego czasu trwania, półsekundowego opóźnienia i trzykrotnego powtórzenia. Pierwsze i ostatnie 20 % czasu trwania są przeznaczone na przyspieszenie i zwolnienie.

Inne polityki powtórzeń obejmują [repeat_duration](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_duration/), [repeat_until_end_slide](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_until_end_slide/), oraz [repeat_until_next_click](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_until_next_click/); wybierz jedną, zamiast włączać je wszystkie jednocześnie. [auto_reverse](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/auto_reverse/) odtwarza animację wstecz po przebiegu w przód. Przyspieszenie i zwolnienie mają zastosowanie do ciągłych zmian, a nie do dyskretnych przypisań lub poleceń.

## **Tworzenie ścieżki ruchu**

Użyj [create_motion_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_motion_effect/), aby utworzyć ruch. Jego [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/from_/), [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/to/), i [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/by/) opisują współrzędne lub przesunięcia wyrażone w procentach. Dla edytowalnej trasy utwórz [MotionPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/) i przypisz go do [MotionEffect.path](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/path/). [MotionPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/) przechowuje polecenia ścieżki.

[MotionCommandPathType](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncommandpathtype/) wybiera operację:

| Command | Points | Meaning |
| --- | --- | --- |
| MOVE_TO | One | Ustawienie pozycji początkowej. |
| LINE_TO | One | Przemieszczenie wzdłuż prostego odcinka do punktu końcowego. |
| CURVE_TO | Three | Podążanie po krzywej sześciennej określonej dwoma punktami kontrolnymi i punktem końcowym. |
| CLOSE_LOOP | None | Powrót do pozycji początkowej. |
| END | None | Zakończenie ścieżki. |

[MotionPathPointsType](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpathpointstype/) opisuje charakterystykę edytowanych punktów, np. narożne lub wygładzone. Nie zastępuje typu polecenia. Użyj typu punktu krzywej dla przykładu krzywej poniżej oraz typu punktu narożnego dla odcinków prostych.

Współrzędne ścieżki są znormalizowane do wymiarów slajdu: przemieszczenie X = 0,25 oznacza jedną czwartą szerokości slajdu, a nie 0,25 pt. Dodatni Y rośnie w dół. Polecenia absolutne określają pozycje w układzie współrzędnych ścieżki; polecenia względne określają przesunięcia względem bieżącej pozycji. To jest oddzielne od [origin](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/origin/), który wybiera ramę odniesienia ścieżki, oraz [path_edit_mode](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/path_edit_mode/), który kontroluje, jak ścieżka przemieszcza się przy przesuwaniu kształtu.

### **Tworzenie prostej ścieżki**

Utwórz zachowanie ruchu z punktem początkowym, jednym prostym odcinkiem i poleceniem zakończenia. [MotionPath.add](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/add/) przyjmuje typ polecenia, jego punkty, typ punktu i znacznik współrzędnych względnych.

Polecenie początkowe ustanawia (0, 0), a linia kończy się w (0,25, 0), nadając trasie poziome przesunięcie równe jednej czwartej szerokości slajdu. Polecenie końcowe nie ma punktów współrzędnych. Po przypisaniu ścieżki, dodanie zachowania ruchu do efektu łączy tę trasę z prostokątem.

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

`motion.pptx` zawiera jedno zachowanie ruchu z trzema poleceniami ścieżki. Poniższe przykłady edycji pliku używają tej znanej struktury.

### **Porównanie współrzędnych absolutnych i względnych**

Te dwa obiekty ścieżki opisują tę samą trasę. Polecenie absolutne kończy się w (0,3, 0,1); polecenie względne dodaje (0,1, 0,1) do bieżącej pozycji, czyli (0,2, 0).

Obie ścieżki zaczynają w tym samym miejscu. Dla linii względnej dodaj jej przesunięcia X i Y do bieżącej pozycji, aby otrzymać punkt końcowy; dla linii absolutnej odczytaj punkt końcowy bezpośrednio. Przełączenie flagi bez konwersji współrzędnych opisze inną trasę.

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

Przypisz jedną z ścieżek do zachowania ruchu, aby użyć jej w prezentacji. Ostatni argument logiczny wybiera współrzędne względne dla tego polecenia.


<!-- visual-explanation:custom-animation:start -->
[![Równoważne trasy zaczynają się w .2,0 i kończą w .3,.1, używając albo absolutnego punktu końcowego, albo względnego offsetu .1,.1.](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*Oba polecenia ścieżki kończą w (0.3, 0.1). Polecenie absolutne określa ten punkt końcowy; polecenie względne dodaje (0.1, 0.1) do bieżącej pozycji (0.2, 0). Diagramy pokazują arytmetykę współrzędnych ścieżki, a nie zmierzone piksele slajdu.*
<!-- visual-explanation:custom-animation:end -->

### **Zastąpienie linii krzywą**

Otwórz `motion.pptx` i zamień jej polecenie linii na krzywą sześcienną. Najpierw podaj dwa punkty kontrolne, a następnie punkt końcowy.

Pozycja początkowa jest dostarczona przez poprzednie polecenie. Pierwsze dwa punkty kształtują krzywą, a trzeci jest jej docelowym punktem; nie są to trzy kolejne cele. Aktualizacja typu polecenia, typu edycji punktu i tablicy punktów jednocześnie utrzymuje segment spójny z nową geometrią.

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

Ścieżka w `curve.pptx` nadal ma trzy polecenia; jej środkowe polecenie definiuje teraz krzywą.

## **Odczyt i edycja zapisanej ścieżki**

Każdy [MotionCmdPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/) udostępnia [points](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/points/), [command_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/command_type/), [points_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/points_type/), oraz [is_relative](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/is_relative/). Poniższe przykłady używają znanej trójpoleceniowej ścieżki w `motion.pptx`. Dla dowolnych danych wejściowych znajdź docelowy efekt i sprawdź typy poleceń oraz liczbę punktów przed edycją przez indeks.

### **Odczyt poleceń i współrzędnych**

Odczytaj ścieżkę bez jej modyfikacji. Polecenia końcowe i zamykające pętlę nie wymagają punktów, więc należy uwzględnić możliwość tablicy `None`.

Wyjście paruje każde polecenie z jego flagą współrzędnych względnych przed wypisaniem jego punktów. Pozwala to odróżnić punkt końcowy od offsetu przed modyfikacją ścieżki. Krzywa wypisałaby trzy punkty, podczas gdy prosta linia w tym pliku ma tylko jeden.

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

Lista zawiera punkt początkowy, absolutną linię kończącą się w (0.25, 0) oraz polecenie końcowe.

### **Zmiana punktu końcowego**

Otwórz `motion.pptx` i zamień tablicę punktów linii, aby przesunąć jej punkt końcowy.

W pliku wejściowym indeks 0 to polecenie początkowe, a indeks 1 to linia. Zastąpienie jedynego punktu linii zmienia jej docelową pozycję bez zmiany typu polecenia, synchronizacji ani pozycji w kolekcji. Ponieważ polecenie używa współrzędnych absolutnych, nowa para określa pozycję, a nie dodany offset.

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]

    motion = effect.behaviors[0]
    motion.path[1].points = [draw.PointF(0.4, 0.1)]

    presentation.save("motion-endpoint.pptx", slides.export.SaveFormat.PPTX)
```

Linia w `motion-endpoint.pptx` kończy się w (0.4, 0.1); oryginalny plik pozostaje niezmieniony.

### **Zastąpienie segmentu**

Użyj [insert](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/insert/) i [remove_at](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/remove_at/), aby zastąpić linię w `motion.pptx`. Wstawienie przesuwa starą linię do indeksu 2.

To pokazuje zastąpienie obiektu polecenia, a nie edycję jego istniejących współrzędnych. Po wstawieniu kolekcja tymczasowo zawiera polecenie początkowe, nową linię, starą linię i polecenie końcowe. Usunięcie indeksu 2 usuwa starą linię i pozostawia nową trasę.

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

Zapisana ścieżka wciąż ma trzy polecenia, przy czym nowa linia kończy się w (0.2, 0.1), a polecenie końcowe pozostaje ostatnie.

## **Modyfikacja i weryfikacja istniejącego zachowania**

Gdy indeks zachowania jest nieznany, wybierz je według typu. Ten przykład otwiera `rotation.pptx`, znajduje jego [RotationEffect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/), zmienia kąt i sprawdza zapisaną wartość po ponownym otwarciu.

Sprawdzenie typu umożliwia pętli pominięcie zachowań, które nie są obrotami. Drugi odczyt wczytuje zapisany plik do osobnego obiektu prezentacji, więc porównanie sprawdza trwałe dane, a nie wartość wciąż trzymaną w pamięci. Przykład nadal zakłada, że znany efekt jest pierwszy w głównej sekwencji; wybieranie zachowania według typu nie lokalizuje właściwego efektu w dowolnej prezentacji.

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

Wynik to `Rotation preserved: True`. Zastosuj ten sam wzorzec sprawdzania typu do innych zachowań. Dla pełnej weryfikacji zachowania porównaj docelowy kształt, efekt, typy i kolejność zachowań, synchronizację oraz polecenia ścieżki. Użyj tolerancji numerycznej dla wartości zmiennoprzecinkowych. Dla prezentacji o nieznanej strukturze animacji zobacz [Read Shape Animations](/slides/pl/python-net/shape-animation/#read-shape-animations) w celu przeglądania głównych i interaktywnych sekwencji.

## **Kolejność zachowań, presety i odtwarzanie**

Kolejność w [BehaviorCollection](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/) odzwierciedla zapisany porządek operacji efektu. Nie jest to odtwarzalna lista, w której każde zachowanie automatycznie czeka na poprzednie. Synchronizacja i otaczający efekt określają harmonogram. Zachowania mogą się na siebie nakładać, a operacje na tej samej własności mogą oddziaływać poprzez [additive](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/additive/) i [accumulate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/accumulate/). Nie używaj samego przestawiania kolejności w kolekcji, aby zaplanować „przesuń, potem obróć”; użyj wyraźnej synchronizacji lub oddzielnych efektów, jak opisano w [Shape Animation](/slides/pl/python-net/shape-animation/).

[ type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/type/) i [subtype](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/subtype/) efektu opisują jego preset. Nie stanowią one pełnego opisu edytowanego drzewa zachowań. Wybierz preset i podtyp przed dostosowaniem zachowań: zmiana presetu może odbudować kolekcję i usunąć Twoje niestandardowe operacje. Na przykład zamiana spersonalizowanego efektu Spin na Fade może zastąpić jego zachowanie obrotu zachowaniami set i filter. Po zmianie presetu lub podtypu sprawdź kolekcję ponownie. Czyszczenie zachowań presetu może również usunąć operacje widoczności lub inicjalizacji, które preset wymaga. Przykłady celowo używają widocznych kształtów i zastępują zachowania; nie rekonstruują pełnej implementacji każdego presetu.

## **Zgodność formatów**

Zachowane drzewo zachowań nie gwarantuje identycznego odtwarzania we wszystkich przeglądarkach lub silnikach eksportu. Sprawdź osobno zapisane dane i wygenerowany wynik.

| Format lub wyjście | Co zweryfikować |
| --- | --- |
| PPTX | Używaj jako głównego formatu dla tych przykładów. Otwórz ponownie, aby zweryfikować edytowalne drzewo zachowań, a potem sprawdź odtwarzanie w docelowej wersji PowerPoint. |
| PPT | Starsza binarna reprezentacja może różnić się od PPTX. Przetestuj osobny cykl zapisu‑odczytu i odtwarzania; nie wnioskuj o wsparciu każdej niestandardowej kombinacji na podstawie udanego wyniku PPTX. |
| PDF, PNG, JPEG i inne statyczne obrazy slajdów | Zawierają statyczną reprezentację slajdu, nie odtwarzalną oś czasu zachowań ani gwarantowaną ostateczną klatkę animacji. |
| [HTML5](/slides/pl/python-net/export-to-html5/) | Może odtwarzać obsługiwane animacje, gdy w opcjach eksportu włączono animację kształtów. Testuj niestandardowe kombinacje w przeglądarce. |
| [Animated GIF](/slides/pl/python-net/convert-powerpoint-to-animated-gif/) | Zapisuje wyrenderowane klatki, nie edytowalne zachowania ani interakcje wyzwalane kliknięciem. Sprawdź rzeczywisty wyrenderowany ruch. |
| [Video](/slides/pl/python-net/convert-powerpoint-to-video/) | Renderuje klatki animacji i koduje je jako wideo. Wsparcie jest ograniczone do [supported animations and effects](/slides/pl/python-net/convert-powerpoint-to-video/#supported-animations-and-effects); polecenia i zdarzenia interaktywne nie stają się edytowalną osią czasu. |

## **FAQ**

**Dlaczego mój efekt zawiera zachowania, zanim coś dodałem?**

Tworzenie gotowego efektu może utworzyć jego podstawowe operacje. Przejrzyj je przed podjęciem decyzji, czy rozszerzyć preset, czy zastąpić jego zachowania.

**Czy przeniesienie zachowania na początek sprawi, że odtworzy się jako pierwsze?**

Niekoniecznie. Kolejność w kolekcji nie zastępuje synchronizacji. Sprawdź opóźnienia, czasy trwania i interakcje pomiędzy operacjami na tej samej własności.

**Dlaczego polecenie końcowe nie ma punktów?**

Oznacza koniec ścieżki i nie wymaga współrzędnych. Podczas przeglądania ścieżki odczytanej z pliku sprawdzaj, czy tablica punktów jest `None`.

**Czy udany cykl zapisu‑odczytu wystarczy, aby potwierdzić odtwarzanie?**

Nie. Otworzenie ponownie potwierdza zachowanie sprawdzonych własności. Przetestuj odtwarzacz pokazu slajdów lub eksport animacji osobno, aby potwierdzić zachowanie wizualne.