---
title: Crea e modifica comportamenti di animazione personalizzati in Python tramite Java
linktitle: Animazione personalizzata
type: docs
weight: 151
url: /it/python-java/custom-animation/
keywords:
- animazione personalizzata
- comportamento di animazione
- percorso di movimento
- PowerPoint
- presentazione
- Python
- Java
- Aspose.Slides
description: "Crea, ispeziona e modifica comportamenti di animazione personalizzati e percorsi di movimento modificabili in presentazioni PowerPoint con Aspose.Slides per Python tramite Java."
---
## **Panoramica**

I comportamenti di animazione personalizzati ti consentono di controllare singole operazioni all'interno di un effetto di animazione, come cambiare un colore, ruotare una forma o seguire un percorso di movimento modificabile. Questa guida mostra come creare e combinare i comportamenti, configurare il loro timing, ispezionare e modificare le animazioni esistenti e verificare che le loro proprietà sopravvivano al salvataggio e alla riapertura di una presentazione.

Per gli effetti predefiniti e i trigger di clic, vedi [Animazione delle forme](/slides/it/python-java/shape-animation/).

## **Comprendere il modello di animazione**

Un'animazione è organizzata come **Timeline → Sequence → Effect → Behaviors**:

- Il metodo [getTimeline](https://reference.aspose.com/slides/python-java/aspose.slides/baseslide/#getTimeline) restituisce la timeline della diapositiva, che contiene la sua sequenza principale e le sequenze interattive.
- Una [Sequence](https://reference.aspose.com/slides/python-java/aspose.slides/sequence/) contiene effetti, potenzialmente rivolti a forme diverse.
- Un [Effect](https://reference.aspose.com/slides/python-java/aspose.slides/effect/) identifica una forma target, un preset, un sottotipo e il timing dell'effetto.
- La collezione restituita da [Effect.getBehaviors](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getBehaviors) contiene le operazioni che implementano l'effetto: cambiare colore, spostare, ruotare, impostare una proprietà e così via.

## **Crea comportamenti individuali**

Chiama [Sequence.addEffect](https://reference.aspose.com/slides/python-java/aspose.slides/sequence/#addEffect) per creare un effetto e accedere alla collezione [getBehaviors](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getBehaviors). Un preset può popolare automaticamente questa collezione. Mantieni le sue operazioni quando estendi il preset, o usa [clear](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#clear) quando le sostituisci intenzionalmente.

[BehaviorFactory](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/) crea gli otto tipi di comportamento illustrati di seguito. Il movimento è trattato in [Crea un percorso di movimento](#build-a-motion-path). Ogni frammento include i relativi import e avvia la JVM se necessario. Gli oggetti e gli array di punti Java sono creati tramite JPype dove l'API li richiede. Gli esempi di modifica successivi indicano quale file di output utilizzano.

### **Rotazione**

Usa [createRotationEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createRotationEffect) per creare una rotazione. [getBy](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/#getBy) specifica un angolo relativo in gradi; [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/#getFrom) e [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/#getTo) specificano i punti finali.

L'esempio inizia con un effetto Spin, sostituisce le operazioni del preset con un unico comportamento di rotazione e assegna a tale operazione una durata di due secondi. Un angolo relativo di 90 gradi rappresenta un quarto di giro rispetto all'orientamento iniziale della forma, quindi non è necessario specificare un angolo di partenza.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, EffectSubtype, EffectTriggerType, EffectType, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Spin, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    rotation = factory.createRotationEffect()
    rotation.setBy(90)
    rotation.getTiming().setDuration(2)

    effect.getBehaviors().add(rotation)

    presentation.save("rotation.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

`rotation.pptx` contiene una forma e un comportamento di rotazione. La collezione, il timing e gli esempi di modifica della rotazione di seguito usano questo file.

### **Scala**

Usa [createScaleEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createScaleEffect) con percentuali X/Y: [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/scaleeffect/#getFrom) e [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/scaleeffect/#getTo) descrivono la dimensione iniziale e finale, mentre [getBy](https://reference.aspose.com/slides/python-java/aspose.slides/scaleeffect/#getBy) descrive una variazione relativa. Qui, 100 indica la dimensione originale.

L'esempio aumenta entrambe le dimensioni dal 100 % al 125 % in due secondi. L'uso di percentuali uguali per orizzontale e verticale mantiene le proporzioni della forma; percentuali diverse allungherebbero una dimensione più dell'altra.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, EffectSubtype, EffectTriggerType, EffectType, Presentation, SaveFormat, ShapeType

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.GrowShrink, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    scale = factory.createScaleEffect()
    scale.setFrom(Point2DFloat(100, 100))
    scale.setTo(Point2DFloat(125, 125))
    scale.getTiming().setDuration(2)

    effect.getBehaviors().add(scale)

    presentation.save("scale.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **Colore**

Scegli come PowerPoint interpola tra i colori di riempimento [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#getFrom) e [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#getTo) usando [ColorEffect.setColorSpace](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#setColorSpace). [ColorSpace.RGB](https://reference.aspose.com/slides/python-java/aspose.slides/colorspace/#RGB) interpola i canali rosso, verde e blu. HSL utilizza tonalità, saturazione e luminosità. Per HSL, [ColorEffect.setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#setDirection) seleziona il percorso [clockwise or counterclockwise](https://reference.aspose.com/slides/python-java/aspose.slides/colordirection/) attorno alla ruota delle tonalità. Entrambe le direzioni passano dal colore di partenza a quello finale mentre la forma resta ferma.

L'esempio usa [createColorEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createColorEffect) per animare il riempimento di tre rettangoli da rosso a blu. Tutti e tre partono contemporaneamente e durano sei secondi.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, BehaviorProperty, ColorDirection, ColorSpace, EffectSubtype, EffectTriggerType, EffectType, FillType, Presentation, SaveFormat, ShapeType

Color = jpype.JClass("java.awt.Color")

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    factory = BehaviorFactory()

    labels = ("RGB", "HSL clockwise", "HSL counterclockwise")
    spaces = (ColorSpace.RGB, ColorSpace.HSL, ColorSpace.HSL)
    directions = (ColorDirection.Clockwise, ColorDirection.Clockwise, ColorDirection.CounterClockwise)

    x = 30
    for label, space, direction in zip(labels, spaces, directions):
        shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, x, 190, 210, 120)
        shape.addTextFrame(label)
        shape.getFillFormat().setFillType(FillType.Solid)
        shape.getFillFormat().getSolidFillColor().setColor(Color.RED)

        effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.ChangeFillColor, EffectSubtype.None_, EffectTriggerType.WithPrevious)
        effect.getBehaviors().clear()

        color = factory.createColorEffect()
        color.getProperties().add(BehaviorProperty.getFillColor().getValue())
        color.getFrom().setColor(Color.RED)
        color.getTo().setColor(Color.BLUE)
        color.setColorSpace(space)
        color.setDirection(direction)
        color.getTiming().setDuration(6)
        effect.getBehaviors().add(color)

        x += 225

    presentation.save("color-spaces.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Apri `color-spaces.pptx` in PowerPoint e premi **F5** per avviare la presentazione. Osserva i riempimenti a metà della transizione. Il rettangolo RGB attraversa un viola scuro, quello HSL in senso orario attraversa il verde e quello HSL in senso antiorario attraversa un magenta brillante.

![Tre rettangoli che passano da rosso a blu in PowerPoint attraverso viola scuro, verde e magenta rispettivamente.](color-spaces.gif)

### **Filtro**

Usa [createFilterEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createFilterEffect) per selezionare una cancellazione. [getType](https://reference.aspose.com/slides/python-java/aspose.slides/filtereffect/#getType), [getSubtype](https://reference.aspose.com/slides/python-java/aspose.slides/filtereffect/#getSubtype) e [getReveal](https://reference.aspose.com/slides/python-java/aspose.slides/filtereffect/#getReveal) specificano il filtro, la direzione e se rivelare o nascondere la forma.

Questo esempio configura una cancellazione di due secondi che rivela la forma usando il sottotipo di direzione verso destra. Le impostazioni del filtro appartengono al comportamento all'interno dell'effetto, quindi vengono configurate dopo aver rimosso le operazioni originali del preset.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, EffectSubtype, EffectTriggerType, EffectType, FilterEffectRevealType, FilterEffectSubtype, FilterEffectType, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Wipe, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    filter = factory.createFilterEffect()
    filter.setType(FilterEffectType.Wipe)
    filter.setSubtype(FilterEffectSubtype.Right)
    filter.setReveal(FilterEffectRevealType.In)
    filter.getTiming().setDuration(2)

    effect.getBehaviors().add(filter)

    presentation.save("filter.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **Proprietà**

Usa [createPropertyEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createPropertyEffect) per animare l'opacità. [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getFrom), [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getTo) e [getBy](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getBy) sono stringhe interpretate tramite [getValueType](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getValueType) e [getCalcMode](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getCalcMode). Scegli i punti finali o uno scostamento relativo anziché impostare tutti e tre indiscriminatamente.

Qui, l'attributo selezionato è opacità, e le stringhe numeriche rappresentano una variazione dal 25 % di opacità a opacità completa. L'interpolazione lineare descrive una variazione graduale tra questi valori. Quando adatti questo esempio a un altro attributo, scegli un tipo di valore e valori finali appropriati per quell'attributo.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, BehaviorProperty, EffectSubtype, EffectTriggerType, EffectType, Presentation, PropertyCalcModeType, PropertyValueType, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Fade, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    property = factory.createPropertyEffect()
    property.getProperties().add(BehaviorProperty.getStyleOpacity().getValue())
    property.setValueType(PropertyValueType.Number)
    property.setCalcMode(PropertyCalcModeType.Linear)
    property.setFrom("0.25")
    property.setTo("1")
    property.getTiming().setDuration(2)

    effect.getBehaviors().add(property)

    presentation.save("property.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **Impostazione**

Usa [createSetEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createSetEffect) per assegnare la visibilità tramite [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/seteffect/#getTo). Un comportamento di impostazione non interpola tra i punti finali.

L'esempio seleziona l'attributo visibilità e assegna la stringa `visible` quando il comportamento viene eseguito. Il rettangolo è già visibile in questa presentazione minima, quindi l'assegnazione potrebbe non produrre un cambiamento visivo evidente da sola. Un'operazione del genere è utile come parte di un effetto più ampio che controlla anche quando la forma diventa nascosta o visibile.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, BehaviorProperty, EffectSubtype, EffectTriggerType, EffectType, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.Appear, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    set = factory.createSetEffect()
    set.getProperties().add(BehaviorProperty.getStyleVisibility().getValue())
    set.setTo("visible")

    effect.getBehaviors().add(set)

    presentation.save("set.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **Comando**

Usa [createCommandEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createCommandEffect) e configura [getType](https://reference.aspose.com/slides/python-java/aspose.slides/commandeffect/#getType), [getCommandString](https://reference.aspose.com/slides/python-java/aspose.slides/commandeffect/#getCommandString) e [getShapeTarget](https://reference.aspose.com/slides/python-java/aspose.slides/commandeffect/#getShapeTarget). Posiziona una registrazione WAV chiamata `sample.wav` nella directory di lavoro. Questo esempio la incorpora con [addAudioFrameEmbedded](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAudioFrameEmbedded) e associa un comando di riproduzione al frame audio.

Il frame audio è sia il target dell'effetto sia il target del comando. Questo collega la richiesta di riproduzione alla registrazione incorporata; una stringa di comando da sola non identifica quale oggetto multimediale controllare. L'effetto è configurato per avviarsi al clic durante la presentazione.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from pathlib import Path

from asposeslides.api import BehaviorFactory, CommandEffectType, EffectSubtype, EffectTriggerType, EffectType, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    audio_data = Path("sample.wav").read_bytes()
    audio_bytes = jpype.JArray(jpype.JByte)(audio_data)
    audio = presentation.getAudios().addAudio(audio_bytes)
    audio_frame = slide.getShapes().addAudioFrameEmbedded(100, 100, 40, 40, audio)

    effect = slide.getTimeline().getMainSequence().addEffect(audio_frame, EffectType.MediaPlay, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    command = factory.createCommandEffect()
    command.setType(CommandEffectType.Call)
    command.setCommandString("play")
    command.setShapeTarget(audio_frame)

    effect.getBehaviors().add(command)

    presentation.save("command.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Il salvataggio memorizza il comando in `command.pptx`; non riproduce la registrazione. La riproduzione richiede un lettore di presentazioni che supporti il comando e il suo target multimediale.

## **Gestisci la collezione di comportamenti**

[BehaviorCollection](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/) supporta [add](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#add), [insert](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#insert), [remove](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#remove) e [removeAt](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#removeAt). Questo esempio apre `rotation.pptx`, aggiunge una scala, la sposta prima della rotazione e rimuove la rotazione. Rimuovere e reinserire lo stesso oggetto cambia la sua posizione memorizzata senza crearne una copia.

La sequenza di modifiche cambia la collezione da rotazione–scala a scala–rotazione, poi a sola scala. Gli indici si riferiscono alla collezione corrente, quindi la rimozione usa il nuovo indice della rotazione dopo il riordinamento. L'enumerazione finale conferma quale comportamento verrà salvato.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, Presentation, SaveFormat

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation("rotation.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)
    behaviors = effect.getBehaviors()

    factory = BehaviorFactory()
    scale = factory.createScaleEffect()
    scale.setTo(Point2DFloat(125, 125))
    scale.getTiming().setDuration(2)

    behaviors.add(scale)

    behaviors.remove(scale)
    behaviors.insert(0, scale)
    behaviors.removeAt(1)

    for behavior in behaviors:
        print(behavior.getClass().getSimpleName())

    presentation.save("collection-edited.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

L'output è `ScaleEffect`: rimane solo la scalatura. L'ordine della collezione di per sé non programma i comportamenti uno dopo l'altro. Pulisci la collezione solo quando sostituisci tutte le sue operazioni.

## **Configura il timing del comportamento**

[Behavior.getTiming](https://reference.aspose.com/slides/python-java/aspose.slides/behavior/#getTiming) espone [Timing](https://reference.aspose.com/slides/python-java/aspose.slides/timing/), indipendentemente da [Effect.getTiming](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getTiming). Il timing dell'effetto programma l'effetto contenitore; il timing del comportamento descrive un'operazione al suo interno.

### **Imposta durata, ritardo, ripetizione e accelerazione**

Apri `rotation.pptx` e imposta la durata ([getDuration](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getDuration)) e il ritardo di attivazione ([getTriggerDelayTime](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getTriggerDelayTime)) in secondi, quindi configura il conteggio di ripetizioni tramite [setRepeatCount](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#setRepeatCount). [getAccelerate](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getAccelerate) e [getDecelerate](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getDecelerate) sono frazioni della durata; mantieni la loro somma al massimo pari a 1.

Il file di input è quello creato nell'esempio di rotazione, dove il primo comportamento è noto per essere una rotazione. Questo esempio modifica solo il timing di quel comportamento; il suo angolo di 90 gradi rimane intatto. Tenere separati angolo e timing rende più semplice regolare il ritmo senza ricostruire l'animazione.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RotationEffect, SaveFormat

presentation = Presentation("rotation.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)

    rotation = effect.getBehaviors().get_Item(0)
    rotation.getTiming().setDuration(2)
    rotation.getTiming().setTriggerDelayTime(0.5)
    rotation.getTiming().setRepeatCount(3)
    rotation.getTiming().setAccelerate(0.2)
    rotation.getTiming().setDecelerate(0.2)

    presentation.save("timing.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Il comportamento usa una durata di due secondi, un ritardo di mezzo secondo e un conteggio di ripetizioni pari a 3. Il primo e l'ultimo 20 % della sua durata sono usati per accelerazione e decelerazione.

Altre politiche di ripetizione includono [getRepeatDuration](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getRepeatDuration), [getRepeatUntilEndSlide](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getRepeatUntilEndSlide) e [getRepeatUntilNextClick](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getRepeatUntilNextClick); scegli una politica anziché abilitarle tutte insieme. [getAutoReverse](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getAutoReverse) riproduce l'animazione al contrario dopo il passaggio in avanti. L'accelerazione e la decelerazione si applicano a variazioni continue, non a assegnazioni o comandi discreti.

## **Crea un percorso di movimento**

Usa [createMotionEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createMotionEffect) per creare un movimento. I suoi [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getFrom), [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getTo) e [getBy](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getBy) descrivono coordinate o scostamenti basati su percentuali. Per una rotta modificabile, crea un [MotionPath](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/) e assegnalo con [MotionEffect.setPath](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#setPath). [MotionPath](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/) memorizza i comandi del percorso.

[MotionCommandPathType](https://reference.aspose.com/slides/python-java/aspose.slides/motioncommandpathtype/) seleziona l'operazione:

| Comando | Punti | Significato |
| --- | --- | --- |
| MoveTo | One | Imposta la posizione iniziale. |
| LineTo | One | Si sposta lungo un segmento rettilineo fino al suo punto finale. |
| CurveTo | Three | Segue una curva cubica definita da due punti di controllo e un punto finale. |
| CloseLoop | None | Ritorna alla posizione iniziale. |
| End | None | Termina il percorso. |

[MotionPathPointsType](https://reference.aspose.com/slides/python-java/aspose.slides/motionpathpointstype/) descrive le caratteristiche di modifica dei punti, come punti d'angolo o lisci. Non sostituisce il tipo di comando. Usa un tipo di punto curva per l'esempio della curva sotto, e un tipo di punto angolo per i segmenti rettilinei.

Le coordinate del percorso sono normalizzate alle dimensioni della diapositiva: uno spostamento X di 0,25 rappresenta un quarto della larghezza della diapositiva, non 0,25 punti. Y positivo scorre verso il basso. I comandi assoluti specificano posizioni nel sistema di coordinate del percorso; i comandi relativi specificano scostamenti dalla posizione corrente. Questo è separato da [getOrigin](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getOrigin), che seleziona il frame di riferimento del percorso, e da [getPathEditMode](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getPathEditMode), che controlla come il percorso si muove quando la forma è spostata.

### **Crea un percorso lineare**

Crea un comportamento di movimento con un punto di partenza, un segmento rettilineo e un comando di fine. [MotionPath.add](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/#add) accetta il tipo di comando, i suoi punti, il tipo di punto e un flag di coordinata relativa.

Il comando di partenza stabilisce (0, 0), e la linea termina a (0.25, 0), dando al percorso uno spostamento orizzontale di un quarto della larghezza della diapositiva. Il comando di fine non ha punti di coordinate. Una volta assegnato il percorso, l'aggiunta del comportamento di movimento all'effetto collega quel percorso al rettangolo.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import BehaviorFactory, EffectSubtype, EffectTriggerType, EffectType, MotionCommandPathType, MotionOriginType, MotionPath, MotionPathPointsType, Presentation, SaveFormat, ShapeType

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 100, 100, 160, 80)

    effect = slide.getTimeline().getMainSequence().addEffect(shape, EffectType.PathRight, EffectSubtype.None_, EffectTriggerType.OnClick)
    effect.getBehaviors().clear()

    factory = BehaviorFactory()
    motion = factory.createMotionEffect()
    motion.setOrigin(MotionOriginType.Layout)
    motion.getTiming().setDuration(2)

    path = MotionPath()
    path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0, 0)])
    path.add(MotionCommandPathType.MoveTo, path_points, MotionPathPointsType.Auto, False)
    path_points_2 = jpype.JArray(Point2DFloat)([Point2DFloat(0.25, 0)])
    path.add(MotionCommandPathType.LineTo, path_points_2, MotionPathPointsType.Corner, False)
    path_points_3 = jpype.JArray(Point2DFloat)(0)
    path.add(MotionCommandPathType.End, path_points_3, MotionPathPointsType.None_, False)

    motion.setPath(path)
    effect.getBehaviors().add(motion)

    presentation.save("motion.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

`motion.pptx` contiene un comportamento di movimento con tre comandi di percorso. Gli esempi di modifica del file seguenti usano questa struttura nota.

### **Confronta coordinate assolute e relative**

Questi due oggetti percorso descrivono la stessa rotta. Il comando assoluto termina a (0.3, 0.1); il comando relativo aggiunge (0.1, 0.1) alla posizione corrente, (0.2, 0).

Entrambi i percorsi partono dalla stessa posizione. Per la linea relativa, aggiungi i suoi scostamenti X e Y alla posizione corrente per ottenere il punto finale; per la linea assoluta, leggi direttamente il punto finale. Cambiare il flag senza convertire le coordinate descriverebbe una rotta diversa.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import MotionCommandPathType, MotionPath, MotionPathPointsType

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

absolute_path = MotionPath()
path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0.2, 0)])
absolute_path.add(MotionCommandPathType.MoveTo, path_points, MotionPathPointsType.Auto, False)
path_points_2 = jpype.JArray(Point2DFloat)([Point2DFloat(0.3, 0.1)])
absolute_path.add(MotionCommandPathType.LineTo, path_points_2, MotionPathPointsType.Corner, False)

relative_path = MotionPath()
path_points_3 = jpype.JArray(Point2DFloat)([Point2DFloat(0.2, 0)])
relative_path.add(MotionCommandPathType.MoveTo, path_points_3, MotionPathPointsType.Auto, False)
path_points_4 = jpype.JArray(Point2DFloat)([Point2DFloat(0.1, 0.1)])
relative_path.add(MotionCommandPathType.LineTo, path_points_4, MotionPathPointsType.Corner, True)
```

Assegna uno dei percorsi a un comportamento di movimento per usarlo in una presentazione. L'ultimo argomento booleano seleziona coordinate relative per quel comando.

### **Sostituisci una linea con una curva**

Apri `motion.pptx` e sostituisci il suo comando di linea con una curva cubica. Fornisci prima i due punti di controllo, seguiti dal punto finale.

La posizione di partenza è fornita dal comando precedente. I primi due punti modellano la curva, mentre il terzo è la sua destinazione; non sono tre destinazioni successive. Aggiornare insieme il tipo di comando, il tipo di modifica dei punti e l'array di punti mantiene il segmento coerente con la nuova geometria.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import MotionCommandPathType, MotionPathPointsType, Presentation, SaveFormat

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation("motion.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)
    motion = effect.getBehaviors().get_Item(0)

    path = motion.getPath()
    path.get_Item(1).setCommandType(MotionCommandPathType.CurveTo)
    path.get_Item(1).setPointsType(MotionPathPointsType.CurveSmooth)
    path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0.1, 0), Point2DFloat(0.2, 0.1), Point2DFloat(0.3, 0.1)])
    path.get_Item(1).setPoints(path_points)

    presentation.save("curve.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Il percorso in `curve.pptx` mantiene ancora tre comandi; il suo comando intermedio ora definisce una curva.


<!-- visual-explanation:custom-animation:start -->
[![Il segmento lineare arancione termina a .25,0; la sua sostituzione cubica blu utilizza due punti di controllo etichettati e termina a .3,.1.](visual-custom-animation-b1f00ab59d82.svg)](visual-custom-animation-b1f00ab59d82.svg)

*La linea originale termina a (0.25, 0). La sua sostituzione cubica usa i punti di controllo (0.1, 0) e (0.2, 0.1), poi termina a (0.3, 0.1). Il comando precedente fornisce l'inizio; i punti di controllo non sono destinazioni successive.*
<!-- visual-explanation:custom-animation:end -->

## **Ispeziona e modifica un percorso salvato**

Ogni [MotionCmdPath](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/) espone [getPoints](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#getPoints), [getCommandType](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#getCommandType), [getPointsType](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#getPointsType) e [isRelative](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#isRelative). Gli esempi seguenti usano il percorso a tre comandi noto in `motion.pptx`. Per input arbitrari, individua l'effetto desiderato e controlla i tipi di comando e il conteggio dei punti prima di modificare per indice.

### **Leggi comandi e coordinate**

Leggi il percorso senza modificarlo. I comandi end e close-loop non necessitano di punti, quindi prevedi un array di punti nullo.

L'output associa ogni tipo di comando numerico al suo flag di coordinata relativa prima di elencare i punti. Questo ti consente di distinguere un punto finale da uno scostamento prima di modificare il percorso. Una curva elencerebbe tre punti, mentre la linea retta in questo file ne elenca solo uno.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation

presentation = Presentation("motion.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)
    motion = effect.getBehaviors().get_Item(0)

    path = motion.getPath()
    for segment in path:
        print(f"{segment.getCommandType()}, relative: {segment.isRelative()}")
        if segment.getPoints() is not None:
            for point in segment.getPoints():
                print(f"X={point.x}, Y={point.y}")
finally:
    presentation.dispose()
```

L'elenco contiene un punto di partenza, una linea assoluta che termina a (0.25, 0) e un comando end.

### **Cambia un punto finale**

Apri `motion.pptx` e sostituisci l'array di punti della linea per spostare il suo punto finale.

Nel file di input, l'indice 0 è il comando di partenza e l'indice 1 è la linea. Sostituire il singolo punto della linea cambia la sua destinazione senza alterare il tipo di comando, il timing o la posizione nella collezione. Poiché il comando usa coordinate assolute, la nuova coppia specifica una posizione piuttosto che uno scostamento aggiunto.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation("motion.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)

    motion = effect.getBehaviors().get_Item(0)
    path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0.4, 0.1)])
    motion.getPath().get_Item(1).setPoints(path_points)

    presentation.save("motion-endpoint.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

La linea in `motion-endpoint.pptx` termina a (0.4, 0.1); il file originale rimane invariato.

### **Sostituisci un segmento**

Usa [insert](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/#insert) e [removeAt](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/#removeAt) per sostituire la linea in `motion.pptx`. L'inserimento sposta la vecchia linea all'indice 2.

Questo dimostra la sostituzione di un oggetto comando anziché la modifica delle sue coordinate esistenti. Dopo l'inserimento, la collezione contiene temporaneamente il comando di partenza, la nuova linea, la vecchia linea e il comando end. Rimuovendo l'indice 2 si elimina la vecchia linea e si mantiene il nuovo percorso al suo posto.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import MotionCommandPathType, MotionPathPointsType, Presentation, SaveFormat

Point2DFloat = jpype.JClass("java.awt.geom.Point2D$Float")

presentation = Presentation("motion.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)
    motion = effect.getBehaviors().get_Item(0)

    path = motion.getPath()
    path_points = jpype.JArray(Point2DFloat)([Point2DFloat(0.2, 0.1)])
    path.insert(1, MotionCommandPathType.LineTo, path_points, MotionPathPointsType.Corner, False)
    path.removeAt(2)

    presentation.save("motion-edited.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Il percorso salvato ha ancora tre comandi, con la nuova linea che termina a (0.2, 0.1) e il comando end alla fine.

## **Modifica e verifica un comportamento esistente**

Quando l'indice del comportamento è sconosciuto, selezionalo per tipo. Questo esempio apre `rotation.pptx`, trova il suo [RotationEffect](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/), modifica l'angolo e controlla il valore salvato dopo la riapertura.

Il controllo di tipo consente al ciclo di saltare i comportamenti che non sono rotazioni. Il secondo caricamento legge il file salvato in un oggetto presentazione separato, quindi il confronto verifica i dati persistiti anziché il valore ancora in memoria. Questo esempio presuppone ancora che l'effetto noto sia il primo nella sequenza principale; selezionare un comportamento per tipo non localizza l'effetto corretto in una presentazione arbitraria.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, RotationEffect, SaveFormat

presentation = Presentation("rotation.pptx")
try:
    effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)

    for behavior in effect.getBehaviors():
        if isinstance(behavior, RotationEffect):
            rotation = behavior
            rotation.setBy(180)

    presentation.save("rotation-edited.pptx", SaveFormat.Pptx)

    reopened = Presentation("rotation-edited.pptx")
    try:
        saved_effect = reopened.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0)

        for behavior in saved_effect.getBehaviors():
            if isinstance(behavior, RotationEffect):
                rotation = behavior
                print(f"Rotation preserved: {abs(rotation.getBy() - 180) < 0.001}")
    finally:
        reopened.dispose()
finally:
    presentation.dispose()
```

L'output è `Rotation preserved: True`. Applica lo stesso schema di controllo per tipo ad altri comportamenti. Per un controllo completo della conservazione, confronta la forma target, l'effetto, i tipi e l'ordine dei comportamenti, il timing e i comandi del percorso. Usa una tolleranza numerica per i valori in virgola mobile. Per una presentazione con una disposizione di animazione sconosciuta, vedi [Leggi le animazioni delle forme](/slides/it/python-java/shape-animation/#read-shape-animations) per la traversata delle sequenze principali e interattive.

## **Ordine dei comportamenti, preset e riproduzione**

L'ordine in [BehaviorCollection](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/) è l'ordine memorizzato delle operazioni di un effetto. Non è una playlist in cui ogni comportamento attende automaticamente il precedente. Il timing e l'effetto contenitore determinano la programmazione. I comportamenti possono sovrapporsi, e le operazioni sulla stessa proprietà possono interagire tramite [getAdditive](https://reference.aspose.com/slides/python-java/aspose.slides/behavior/#getAdditive) e [getAccumulate](https://reference.aspose.com/slides/python-java/aspose.slides/behavior/#getAccumulate). Non usare il solo riordino della collezione per programmare “sposta, poi ruota”; utilizza timing esplicito o effetti separati come descritto in [Animazione delle forme](/slides/it/python-java/shape-animation/).

Il [getType](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getType) e il [getSubtype](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getSubtype) dell'effetto descrivono il suo preset. Non costituiscono una descrizione completa di un albero di comportamenti modificato. Scegli il preset e il sottotipo prima di personalizzare i comportamenti: cambiare il preset può ricostruire la collezione e scartare le tue operazioni personalizzate. Per esempio, cambiare un effetto Spin personalizzato in Fade può sostituire il comportamento di rotazione con comportamenti set e filter. Ispeziona nuovamente la collezione dopo aver cambiato un preset o un sottotipo. Pulire i comportamenti del preset può anche rimuovere operazioni di visibilità o di inizializzazione di cui il preset ha bisogno. Gli esempi usano forme visibili e sostituiscono i comportamenti; non ricostruiscono l'implementazione di ogni preset.

## **Compatibilità dei formati**

Un albero di comportamenti preservato non garantisce una riproduzione identica in ogni visualizzatore o motore di esportazione. Verifica separatamente i dati salvati e l'output renderizzato.

| Formato o output | Cosa verificare |
| --- | --- |
| PPTX | Usalo come formato principale per questi esempi. Riaprilo per verificare l'albero di comportamenti modificabile, poi controlla la riproduzione nella versione di PowerPoint prevista. |
| PPT | La rappresentazione binaria legacy può differire da PPTX. Esegui un ciclo separato di salvataggio‑riapertura e verifica la riproduzione; non inferire il supporto per ogni combinazione personalizzata dal solo output PPTX. |
| PDF, PNG, JPEG e altre immagini statiche delle diapositive | Contengono una rappresentazione statica della diapositiva, non una timeline di comportamenti riproducibile né un fotogramma finale garantito dell'animazione. |
| [HTML5](/slides/it/python-java/export-to-html5/) | Può riprodurre le animazioni supportate quando l'animazione delle forme è abilitata nelle opzioni di esportazione. Testa le combinazioni personalizzate nel browser. |
| [Animated GIF](/slides/it/python-java/convert-powerpoint-to-animated-gif/) | Memorizza i fotogrammi renderizzati, non i comportamenti modificabili né l'interazione tramite clic. Controlla il movimento realmente renderizzato. |
| [Video](/slides/it/python-java/convert-powerpoint-to-video/) | Renderizza i fotogrammi dell'animazione e li codifica come video. Il supporto è limitato alle [animazioni e effetti supportati](/slides/it/python-java/convert-powerpoint-to-video/#supported-animations-and-effects); i comandi e gli eventi interattivi non diventano una timeline modificabile. |

## **FAQ**

**Perché il mio effetto contiene comportamenti prima di aggiungerne alcuno?**

La creazione di un effetto predefinito può generare le operazioni sottostanti. Ispezionale prima di decidere se estendere il preset o sostituire i suoi comportamenti.

**Spostare un comportamento all'inizio lo fa riprodurre per primo?**

Non necessariamente. L'ordine della collezione non sostituisce il timing. Controlla ritardi, durate e interazioni tra operazioni sulla stessa proprietà.

**Perché un comando end non ha punti?**

Segna la fine del percorso e non necessita di coordinate. Controlla la presenza di un array di punti nullo quando ispezioni un percorso letto da un file.

**Un round‑trip riuscito è sufficiente a confermare la riproduzione?**

No. Riaprire conferma la conservazione delle proprietà controllate. Testa separatamente il lettore di presentazioni o l'esportazione animata per confermare il comportamento visivo.