---
title: Crea e Modifica Comportamenti di Animazione Personalizzati in Python
linktitle: Animazione Personalizzata
type: docs
weight: 151
url: /it/python-net/custom-animation/
keywords:
- animazione personalizzata
- comportamento di animazione
- percorso di movimento
- PowerPoint
- presentazione
- Python
- Aspose.Slides
description: "Crea, ispeziona e modifica i comportamenti di animazione personalizzati e i percorsi di movimento modificabili nelle presentazioni PowerPoint con Aspose.Slides per Python tramite .NET."
---
## **Panoramica**

I comportamenti di animazione personalizzati consentono di controllare le singole operazioni all’interno di un effetto di animazione, ad esempio modificare un colore, ruotare una forma o seguire un percorso di movimento modificabile. Questa guida mostra come creare e combinare i comportamenti, configurare il loro tempo, ispezionare e modificare le animazioni esistenti e verificare che le loro proprietà rimangano intatte dopo il salvataggio e la riapertura di una presentazione.

Per gli effetti predefiniti e i trigger di clic, vedere [Animazione delle forme](/slides/it/python-net/shape-animation/).

## **Comprendere il modello di animazione**

Un’animazione è organizzata come **Timeline → Sequence → Effect → Behaviors**:

- La [sequenza temporale](https://reference.aspose.com/slides/python-net/aspose.slides/baseslide/timeline/) della diapositiva contiene la sua sequenza principale e le sequenze interattive.
- Una [Sequenza](https://reference.aspose.com/slides/python-net/aspose.slides.animation/sequence/) contiene effetti, potenzialmente rivolti a forme diverse.
- Un [Effetto](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/) identifica la forma di destinazione, il preset, il sottotipo e il tempo dell’effetto.
- [Effect.behaviors](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/behaviors/) contiene le operazioni che implementano l’effetto: modifica del colore, spostamento, rotazione, impostazione di una proprietà e così via.

## **Creare comportamenti individuali**

Chiamare [Sequence.add_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/sequence/add_effect/) per creare un effetto e accedere alla sua collezione di [behaviors](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/behaviors/). Un preset può popolare automaticamente questa collezione. Conserva le sue operazioni quando estendi il preset, oppure usa [clear](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/clear/) quando le sostituisci deliberatamente.

[BehaviorFactory](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/) crea gli otto tipi di comportamento illustrati di seguito. Il movimento è trattato in [Crea un percorso di movimento](#build-a-motion-path). Ogni esempio di creazione è un programma completo; gli esempi di modifica successivi indicano quale file di output utilizzano.

### **Rotazione**

Usa [create_rotation_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_rotation_effect/) per creare una rotazione. [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/by/) specifica un angolo relativo in gradi; [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/from_/) e [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/to/) specificano i punti finali.

L’esempio inizia con un effetto Spin, sostituisce le sue operazioni preset con un unico comportamento di rotazione e assegna a quell’operazione una durata di due secondi. Un angolo relativo di 90 gradi rappresenta un quarto di giro rispetto all’orientamento iniziale della forma, quindi non è necessario specificare un angolo di partenza.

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

`rotation.pptx` contiene una forma e un comportamento di rotazione. La collezione, il tempo e gli esempi di modifica della rotazione di seguito usano questo file.

### **Scala**

Usa [create_scale_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_scale_effect/) con percentuali X/Y: [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/from_/) e [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/to/) descrivono la dimensione di partenza e di arrivo, mentre [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/by/) descrive una variazione relativa. Qui, 100 indica la dimensione originale.

L’esempio aumenta entrambe le dimensioni dal 100 % al 125 % in due secondi. L’uso di percentuali orizzontali e verticali uguali mantiene le proporzioni della forma; percentuali diverse allungherebbero una dimensione più dell’altra.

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

### **Colore**

Scegli come PowerPoint interpola tra i colori di riempimento [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/from_/) e [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/to/) con [ColorEffect.color_space](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/color_space/). [ColorSpace.RGB](https://reference.aspose.com/slides/python-net/aspose.slides.animation/colorspace/) interpola i canali rosso, verde e blu. HSL usa tonalità, saturazione e luminosità. Per HSL, [ColorEffect.direction](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/direction/) seleziona il percorso [orario o antiorario](https://reference.aspose.com/slides/python-net/aspose.slides.animation/colordirection/) intorno alla ruota delle tonalità. Entrambe le direzioni passano dal colore iniziale a quello finale mentre la forma resta ferma.

L’esempio usa [create_color_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_color_effect/) per animare il riempimento di tre rettangoli dal rosso al blu. Tutti e tre partono insieme e durano sei secondi.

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

Apri `color-spaces.pptx` in PowerPoint e premi **F5** per avviare la presentazione. Osserva i riempimenti a metà transizione. Il rettangolo RGB passa per un viola scuro, il rettangolo HSL orario per il verde e il rettangolo HSL antiorario per il magenta brillante.

![Tre rettangoli che cambiano da rosso a blu in PowerPoint passando rispettivamente per viola scuro, verde e magenta.](color-spaces.gif)

### **Filtro**

Usa [create_filter_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_filter_effect/) per selezionare un movimento di tipo “wipe”. [type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/type/), [subtype](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/subtype/), e [reveal](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/reveal/) specificano il filtro, la direzione e se rivelare o nascondere la forma.

Questo esempio configura un “wipe” di due secondi che rivela la forma usando il sottotipo di direzione “right”. Le impostazioni del filtro appartengono al comportamento all’interno dell’effetto, quindi vengono configurate dopo la rimozione delle operazioni originali del preset.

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

### **Proprietà**

Usa [create_property_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_property_effect/) per animare l’opacità. [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/from_/), [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/to/), e [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/by/) sono stringhe interpretate usando [value_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/value_type/) e [calc_mode](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/calc_mode/). Scegli gli estremi o uno spostamento relativo anziché impostare tutti e tre indiscriminatamente.

Qui l’attributo selezionato è l’opacità e le stringhe numeriche rappresentano un cambiamento dal 25 % di opacità all’opacità completa. L’interpolazione lineare descrive una variazione graduale tra questi valori. Quando adatti questo esempio a un altro attributo, scegli un tipo di valore e valori finali adeguati a quell’attributo.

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

### **Imposta**

Usa [create_set_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_set_effect/) per assegnare la visibilità tramite [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/seteffect/to/). Un comportamento “set” non interpola tra gli estremi.

L’esempio seleziona l’attributo visibilità e assegna la stringa `visible` quando il comportamento viene eseguito. Il rettangolo è già visibile in questa presentazione minimale, quindi l’assegnazione potrebbe non produrre una variazione visiva evidente da sola. Un’operazione di questo tipo è utile come parte di un effetto più ampio che controlla anche quando la forma diventa nascosta o visibile.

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

### **Comando**

Usa [create_command_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_command_effect/) e configura [type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/type/), [command_string](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/command_string/), e [shape_target](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/shape_target/). Posiziona una registrazione WAV denominata `sample.wav` nella directory di lavoro. Questo esempio la incorpora con [add_audio_frame_embedded](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_audio_frame_embedded/) e associa un comando di riproduzione al frame audio.

Il frame audio è sia la destinazione dell’effetto sia la destinazione del comando. Questo collega la richiesta di riproduzione alla registrazione incorporata; una stringa di comando da sola non identifica quale oggetto multimediale controllare. L’effetto è configurato per avviarsi con un clic durante la presentazione.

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

Il salvataggio memorizza il comando in `command.pptx`; non riproduce la registrazione. La riproduzione richiede un lettore di presentazioni che supporti il comando e il suo target multimediale.

## **Gestire la collezione di comportamenti**

[BehaviorCollection](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/) supporta [add](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/add/), [insert](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/insert/), [remove](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/remove/), e [remove_at](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/remove_at/). Questo esempio apre `rotation.pptx`, aggiunge una scala, la sposta prima della rotazione e rimuove la rotazione. Rimuovere e reinserire lo stesso oggetto cambia la sua posizione memorizzata senza creare una copia.

La sequenza di modifiche trasforma la collezione da rotazione–scala a scala–rotazione, poi a sola scala. Gli indici si riferiscono alla collezione corrente, quindi la rimozione usa il nuovo indice della rotazione dopo il riordino. L’enumerazione finale conferma quale comportamento verrà salvato.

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

L’output è `ScaleEffect`: resta solo la scala. L’ordine della collezione, da solo, non programma i comportamenti uno dopo l’altro. Cancella la collezione solo quando sostituisci tutte le sue operazioni.

## **Configurare il tempo del comportamento**

[Behavior.timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/timing/) espone [Timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/), indipendentemente da [Effect.timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/timing/). Il tempo dell’effetto programma l’effetto contenitore; il tempo del comportamento descrive un’operazione al suo interno.

### **Impostare durata, ritardo, ripetizione e accelerazione**

Apri `rotation.pptx` e imposta [duration](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/duration/) e [trigger_delay_time](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/trigger_delay_time/) in secondi, poi configura [repeat_count](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_count/). [accelerate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/accelerate/) e [decelerate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/decelerate/) sono frazioni della durata; la loro somma deve essere al massimo 1.

Il file di input è quello creato nell’esempio di rotazione, dove il primo comportamento è noto essere una rotazione. Questo esempio modifica solo il tempo di quel comportamento; il suo angolo di 90 gradi rimane intatto. Tenere separati angolo e tempo facilita la regolazione del ritmo senza ricostruire l’animazione.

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

Il comportamento usa una durata di due secondi, un ritardo di mezzo secondo e un conteggio di ripetizioni pari a 3. Il primo e l’ultimo 20 % della sua durata sono usati per accelerazione e decelerazione.

Altre politiche di ripetizione includono [repeat_duration](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_duration/), [repeat_until_end_slide](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_until_end_slide/), e [repeat_until_next_click](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_until_next_click/); scegli una politica anziché abilitarle tutte insieme. [auto_reverse](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/auto_reverse/) riproduce l’animazione al contrario dopo il passaggio in avanti. L’accelerazione e la decelerazione si applicano a cambi continui, non a assegnazioni discrete o comandi.

## **Crea un percorso di movimento**

Usa [create_motion_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_motion_effect/) per creare un movimento. I suoi parametri [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/from_/), [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/to/), e [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/by/) descrivono coordinate o spostamenti basati su percentuali. Per una rotta modificabile, crea un [MotionPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/) e assegnalo a [MotionEffect.path](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/path/). [MotionPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/) memorizza i comandi del percorso.

[MotionCommandPathType](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncommandpathtype/) seleziona l’operazione:

| Comando | Punti | Significato |
| --- | --- | --- |
| MOVE_TO | Uno | Imposta la posizione di partenza. |
| LINE_TO | Uno | Si sposta lungo un segmento rettilineo fino al suo punto finale. |
| CURVE_TO | Tre | Segue una curva cubica definita da due punti di controllo e un punto finale. |
| CLOSE_LOOP | Nessuno | Ritorna alla posizione di partenza. |
| END | Nessuno | Conclude il percorso. |

[MotionPathPointsType](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpathpointstype/) descrive le caratteristiche di modifica dei punti, come angolo o punto liscio. Non sostituisce il tipo di comando. Usa un tipo di punto curva per l’esempio della curva sotto e un tipo di punto angolo per i segmenti rettilinei.

Le coordinate del percorso sono normalizzate alle dimensioni della diapositiva: uno spostamento X di 0,25 rappresenta un quarto della larghezza della diapositiva, non 0,25 punti. Y positivo scorre verso il basso. I comandi assoluti specificano posizioni nel sistema di coordinate del percorso; i comandi relativi specificano spostamenti rispetto alla posizione corrente. Questo è indipendente da [origin](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/origin/), che seleziona il riferimento del percorso, e da [path_edit_mode](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/path_edit_mode/), che controlla come il percorso si muove quando la forma viene spostata.

### **Crea un percorso rettilineo**

Crea un comportamento di movimento con un punto di partenza, un segmento rettilineo e un comando di fine. [MotionPath.add](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/add/) accetta il tipo di comando, i suoi punti, il tipo di punto e un flag di coordinate relative.

Il comando di partenza stabilisce (0, 0), e la linea termina in (0,25, 0), conferendo al percorso uno spostamento orizzontale di un quarto della larghezza della diapositiva. Il comando di fine non ha punti di coordinate. Una volta assegnato il percorso, aggiungere il comportamento di movimento all’effetto collega quel percorso al rettangolo.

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

`motion.pptx` contiene un comportamento di movimento con tre comandi di percorso. Gli esempi di modifica dei file seguenti usano questa struttura nota.

### **Confronta coordinate assolute e relative**

Questi due oggetti percorso descrivono lo stesso itinerario. Il comando assoluto termina in (0,3, 0,1); il comando relativo aggiunge (0,1, 0,1) alla posizione corrente, (0,2, 0).

Entrambi i percorsi partono dalla stessa posizione. Per la linea relativa, aggiungi i suoi offset X e Y alla posizione corrente per ottenere il punto finale; per la linea assoluta, leggi direttamente il punto finale. Cambiare il flag senza convertire le coordinate descriverebbe un percorso diverso.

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

Assegna uno dei due percorsi a un comportamento di movimento per usarlo in una presentazione. L’ultimo argomento booleano seleziona coordinate relative per quel comando.


<!-- visual-explanation:custom-animation:start -->
[![I percorsi equivalenti iniziano a .2,0 e finiscono a .3,.1, usando sia un punto finale assoluto sia uno spostamento relativo .1,.1.](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*Entrambi i comandi di percorso terminano in (0,3, 0,1). Il comando assoluto lo specifica direttamente; il comando relativo aggiunge (0,1, 0,1) alla posizione corrente (0,2, 0). I diagrammi mostrano l’aritmetica delle coordinate del percorso, non i pixel misurati della diapositiva.*
<!-- visual-explanation:custom-animation:end -->

### **Sostituire una linea con una curva**

Apri `motion.pptx` e sostituisci il suo comando di linea con una curva cubica. Fornisci prima i due punti di controllo, seguiti dal punto finale.

La posizione di partenza è fornita dal comando precedente. I primi due punti modellano la curva, mentre il terzo è la sua destinazione; non sono tre destinazioni successive. Aggiornare contemporaneamente il tipo di comando, il tipo di modifica del punto e l’array di punti mantiene il segmento coerente con la nuova geometria.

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

Il percorso in `curve.pptx` ha ancora tre comandi; il comando intermedio ora definisce una curva.

## **Ispezionare e modificare un percorso salvato**

Ogni [MotionCmdPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/) espone [points](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/points/), [command_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/command_type/), [points_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/points_type/), e [is_relative](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/is_relative/). Gli esempi seguenti usano il percorso noto a tre comandi in `motion.pptx`. Per input arbitrari, individua l’effetto desiderato e controlla i tipi di comando e il numero di punti prima di modificare per indice.

### **Leggere comandi e coordinate**

Leggi il percorso senza modificarlo. I comandi di fine e chiusura non richiedono punti, quindi gestisci un array di punti `None`.

L’output associa ogni comando al suo flag di coordinate relative prima di elencare i punti. Questo consente di distinguere un punto finale da un offset prima di modificare il percorso. Una curva elencerebbe tre punti, mentre la linea retta in questo file ne elenca solo uno.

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

L’elenco contiene un punto di partenza, una linea assoluta che termina in (0,25, 0) e un comando di fine.

### **Modificare un punto finale**

Apri `motion.pptx` e sostituisci l’array di punti della linea per spostarne il punto finale.

Nel file di input, l’indice 0 è il comando di partenza e l’indice 1 è la linea. Sostituire il singolo punto della linea ne cambia la destinazione senza alterare il tipo di comando, il tempo o la posizione nella collezione. Poiché il comando usa coordinate assolute, la nuova coppia specifica una posizione piuttosto che un offset aggiunto.

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]

    motion = effect.behaviors[0]
    motion.path[1].points = [draw.PointF(0.4, 0.1)]

    presentation.save("motion-endpoint.pptx", slides.export.SaveFormat.PPTX)
```

La linea in `motion-endpoint.pptx` termina in (0,4, 0,1); il file originale rimane invariato.

### **Sostituire un segmento**

Usa [insert](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/insert/) e [remove_at](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/remove_at/) per sostituire la linea in `motion.pptx`. L’inserimento sposta la vecchia linea all’indice 2.

Ciò dimostra la sostituzione di un oggetto comando anziché la modifica delle sue coordinate esistenti. Dopo l’inserimento, la collezione contiene temporaneamente il comando di partenza, la nuova linea, la vecchia linea e il comando di fine. Rimuovendo l’indice 2 si elimina la vecchia linea e rimane il nuovo percorso.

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

Il percorso salvato mantiene tre comandi, con la nuova linea che termina in (0,2, 0,1) e il comando di fine alla fine.

## **Modificare e verificare un comportamento esistente**

Quando l’indice del comportamento è sconosciuto, selezionalo per tipo. Questo esempio apre `rotation.pptx`, trova il suo [RotationEffect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/), cambia l’angolo e controlla il valore salvato dopo la riapertura.

Il controllo del tipo consente al ciclo di saltare i comportamenti che non sono rotazioni. Il secondo caricamento legge il file salvato in un oggetto presentazione separato, così il confronto verifica i dati persistiti anziché il valore ancora in memoria. Questo esempio presume che l’effetto noto sia il primo nella sequenza principale; selezionare un comportamento per tipo non individua l’effetto corretto in una presentazione arbitraria.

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

L’output è `Rotation preserved: True`. Applica lo stesso schema di controllo di tipo ad altri comportamenti. Per un controllo di preservazione completo, confronta la forma di destinazione, l’effetto, i tipi e l’ordine dei comportamenti, il tempo e i comandi del percorso. Usa una tolleranza numerica per i valori a virgola mobile. Per una presentazione con un layout di animazione sconosciuto, vedi [Leggi le animazioni di forma](/slides/it/python-net/shape-animation/#read-shape-animations) per l’attraversamento delle sequenze principali e interattive.

## **Ordine dei comportamenti, preset e riproduzione**

L’ordine in [BehaviorCollection](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/) è l’ordine memorizzato delle operazioni di un effetto. Non è una playlist in cui ogni comportamento attende automaticamente quello precedente. Il tempo e l’effetto contenitore determinano la programmazione. I comportamenti possono sovrapporsi e le operazioni sulla stessa proprietà possono interagire tramite [additive](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/additive/) e [accumulate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/accumulate/). Non utilizzare solo il riordino della collezione per programmare “muovi, poi ruota”; usa tempi espliciti o effetti separati come descritto in [Animazione delle forme](/slides/it/python-net/shape-animation/).

Il [type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/type/) e il [subtype](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/subtype/) dell’effetto descrivono il suo preset. Non forniscono una descrizione completa di un albero di comportamenti modificato. Scegli il preset e il sottotipo prima di personalizzare i comportamenti: cambiare il preset può ricostruire la collezione e scartare le operazioni personalizzate. Ad esempio, modificare un effetto Spin personalizzato in Fade può sostituire il suo comportamento di rotazione con comportamenti di set e filtro. Ispeziona nuovamente la collezione dopo aver cambiato preset o sottotipo. Cancellare i comportamenti preset può anche rimuovere operazioni di visibilità o di inizializzazione necessarie al preset. Gli esempi usano intenzionalmente forme visibili e sostituiscono i comportamenti; non ricostruiscono l’intera implementazione di ogni preset.

## **Compatibilità dei formati**

Un albero di comportamenti preservato non garantisce una riproduzione identica in ogni visualizzatore o motore di esportazione. Verifica separatamente i dati salvati e l’output renderizzato.

| Formato o output | Cosa verificare |
| --- | --- |
| PPTX | Usalo come formato principale per questi esempi. Riaprilo per verificare l’albero di comportamenti modificabile, poi controlla la riproduzione nella versione di PowerPoint desiderata. |
| PPT | La rappresentazione binaria legacy può differire da PPTX. Esegui un ciclo di salvataggio‑riapertura separato e la riproduzione; non inferire il supporto per ogni combinazione personalizzata dal solo output PPTX. |
| PDF, PNG, JPEG e altre immagini statiche diapositive | Contengono una rappresentazione statica della diapositiva, non una linea temporale di comportamenti riproducibili né un fotogramma finale garantito. |
| [HTML5](/slides/it/python-net/export-to-html5/) | Può riprodurre le animazioni supportate quando l’animazione di forma è abilitata nelle opzioni di esportazione. Prova le combinazioni personalizzate nel browser. |
| [GIF animato](/slides/it/python-net/convert-powerpoint-to-animated-gif/) | Memorizza i fotogrammi renderizzati, non i comportamenti modificabili né le interazioni attivate da clic. Controlla il movimento effettivamente renderizzato. |
| [Video](/slides/it/python-net/convert-powerpoint-to-video/) | Renderizza i fotogrammi dell’animazione e li codifica come video. Il supporto è limitato alle [animazioni ed effetti supportati](/slides/it/python-net/convert-powerpoint-to-video/#supported-animations-and-effects); i comandi e gli eventi interattivi non diventano una linea temporale modificabile. |

## **FAQ**

**Perché il mio effetto contiene comportamenti prima di aggiungerne altri?**  
La creazione di un effetto predefinito può generare le operazioni sottostanti. Ispezionali prima di decidere se estendere il preset o sostituire i suoi comportamenti.

**Spostare un comportamento all’inizio lo fa riprodurre per primo?**  
Non necessariamente. L’ordine della collezione non sostituisce il timing. Controlla ritardi, durate e interazioni tra operazioni sulla stessa proprietà.

**Perché un comando di fine non ha punti?**  
Segna la conclusione del percorso e non necessita di coordinate. Quando ispezioni un percorso letto da un file, verifica la presenza di un array di punti `None`.

**Un round‑trip riuscito è sufficiente per confermare la riproduzione?**  
No. Riaprire conferma la preservazione delle proprietà controllate. Testa separatamente il lettore di presentazioni o l’esportazione animata per confermare il comportamento visivo.