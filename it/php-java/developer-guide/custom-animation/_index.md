---
title: Crea e modifica comportamenti di animazione personalizzata in PHP
linktitle: Animazione personalizzata
type: docs
weight: 151
url: /it/php-java/custom-animation/
keywords:
- animazione personalizzata
- comportamento di animazione
- percorso di movimento
- PowerPoint
- presentazione
- PHP
- Aspose.Slides
description: "Crea, ispeziona e modifica comportamenti di animazione personalizzata e percorsi di movimento modificabili nelle presentazioni PowerPoint con Aspose.Slides per PHP tramite Java."
---
## **Panoramica**

I comportamenti di animazione personalizzata ti consentono di controllare operazioni individuali all'interno di un effetto di animazione, come la modifica di un colore, la rotazione di una forma o il tracciamento di un percorso di movimento modificabile. Questa guida mostra come creare e combinare comportamenti, configurare il loro timing, ispezionare e modificare le animazioni esistenti e verificare che le loro proprietà sopravvivano al salvataggio e alla riapertura di una presentazione.

Per effetti predefiniti e trigger di click, vedi [Animazione delle forme](/slides/it/php-java/shape-animation/).

## **Comprendere il modello di animazione**

Un'animazione è organizzata come **Timeline → Sequence → Effect → Behaviors**:

- Ogni diapositiva ha una timeline che contiene la sua sequenza principale e le sequenze interattive.
- Una [Sequence](https://reference.aspose.com/slides/php-java/aspose.slides/sequence/) contiene effetti, potenzialmente destinati a forme diverse.
- Un [Effect](https://reference.aspose.com/slides/php-java/aspose.slides/effect/) identifica una forma di destinazione, un preset, un sottotipo e il timing dell'effetto.
- La collezione restituita da [Effect::getBehaviors](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getBehaviors) contiene le operazioni che implementano l'effetto: cambio colore, spostamento, rotazione, impostazione di una proprietà e così via.

## **Creare comportamenti individuali**

Chiama [Sequence::addEffect](https://reference.aspose.com/slides/php-java/aspose.slides/sequence/#addEffect) per creare un effetto e accedere alla collezione [getBehaviors](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getBehaviors). Un preset può popolare automaticamente questa collezione. Mantieni le sue operazioni quando estendi il preset, o usa [clear](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#clear) quando le sostituisci deliberatamente.

[BehaviorFactory](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/) crea gli otto tipi di comportamento illustrati di seguito. Il movimento è trattato in [Costruire un percorso di movimento](#build-a-motion-path). Ogni snippet include le relative importazioni e presume che il PHP/Java Bridge e la libreria Aspose.Slides per PHP siano stati caricati. Gli esempi di modifica successivi indicano quale file di output utilizzano.

### **Rotazione**

Usa [createRotationEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createRotationEffect) per creare una rotazione. [getBy](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/#getBy) specifica un angolo relativo in gradi; [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/#getFrom) e [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/#getTo) specificano i punti finali.

L'esempio parte da un effetto Spin, sostituisce le sue operazioni preset con un unico comportamento di rotazione e assegna a tale operazione una durata di due secondi. Un angolo relativo di 90 gradi esprime un quarto di giro rispetto all'orientamento iniziale della forma, quindi non è necessario specificare un angolo di partenza esplicito.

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

`rotation.pptx` contiene una forma e un comportamento di rotazione. La collezione, il timing e gli esempi di modifica della rotazione qui sotto utilizzano questo file.

### **Scala**

Usa [createScaleEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createScaleEffect) con percentuali X/Y: [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/scaleeffect/#getFrom) e [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/scaleeffect/#getTo) descrivono le dimensioni iniziali e finali, mentre [getBy](https://reference.aspose.com/slides/php-java/aspose.slides/scaleeffect/#getBy) descrive una variazione relativa. Qui, 100 indica la dimensione originale.

L'esempio fa crescere entrambe le dimensioni dal 100 % al 125 % in due secondi. Usare percentuali uguali in orizzontale e verticale mantiene le proporzioni della forma; percentuali diverse allungherebbero una dimensione più dell'altra.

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

### **Colore**

Scegli come PowerPoint interpola tra i colori di riempimento [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#getFrom) e [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#getTo) usando [ColorEffect::setColorSpace](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#setColorSpace). [ColorSpace::RGB](https://reference.aspose.com/slides/php-java/aspose.slides/colorspace/) interpola i canali rosso, verde e blu. HSL usa tonalità, saturazione e luminosità. Per HSL, [ColorEffect::setDirection](https://reference.aspose.com/slides/php-java/aspose.slides/coloreffect/#setDirection) seleziona il percorso [orario o antiorario](https://reference.aspose.com/slides/php-java/aspose.slides/colordirection/) attorno alla ruota dei colori. Entrambe le direzioni passano dal colore iniziale a quello finale mentre la forma rimane ferma.

L'esempio usa [createColorEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createColorEffect) per animare il riempimento di tre rettangoli dal rosso al blu. Tutti e tre partono insieme e durano sei secondi.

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

Apri `color-spaces.pptx` in PowerPoint e premi **F5** per avviare la presentazione. Osserva i riempimenti a metà transizione. Il rettangolo RGB attraversa un viola scuro, il rettangolo HSL in senso orario attraversa il verde e il rettangolo HSL in senso antiorario attraversa un magenta brillante.

![Tre rettangoli che cambiano da rosso a blu in PowerPoint passando rispettivamente per viola scuro, verde e magenta.](color-spaces.gif)

### **Filtro**

Usa [createFilterEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createFilterEffect) per selezionare una transizione. [getType](https://reference.aspose.com/slides/php-java/aspose.slides/filtereffect/#getType), [getSubtype](https://reference.aspose.com/slides/php-java/aspose.slides/filtereffect/#getSubtype) e [getReveal](https://reference.aspose.com/slides/php-java/aspose.slides/filtereffect/#getReveal) specificano il filtro, la direzione e se rivelare o nascondere la forma.

Questo esempio configura una transizione di due secondi che rivela la forma usando il sottotipo di direzione verso destra. Le impostazioni del filtro appartengono al comportamento all'interno dell'effetto, quindi vengono configurate dopo aver rimosso le operazioni originali del preset.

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

### **Proprietà**

Usa [createPropertyEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createPropertyEffect) per animare l'opacità. [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getFrom), [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getTo) e [getBy](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getBy) sono stringhe interpretate tramite [getValueType](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getValueType) e [getCalcMode](https://reference.aspose.com/slides/php-java/aspose.slides/propertyeffect/#getCalcMode). Scegli i punti finali o uno scostamento relativo anziché impostare tutti e tre indiscriminatamente.

Qui, l'attributo selezionato è l'opacità, e le stringhe numeriche rappresentano una variazione dal 25 % di opacità all'opacità completa. L'interpolazione lineare descrive una variazione graduale tra questi valori. Quando adatti questo esempio a un altro attributo, scegli un tipo di valore e valori finali appropriati a quell'attributo.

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

### **Imposta**

Usa [createSetEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createSetEffect) per assegnare la visibilità tramite [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/seteffect/#getTo). Un comportamento di tipo set non interpola tra i punti finali.

L'esempio seleziona l'attributo visibilità e assegna la stringa `visible` quando il comportamento viene eseguito. Il rettangolo è già visibile in questa presentazione minimale, quindi l'assegnazione potrebbe non produrre un cambiamento visivo evidente da sola. Un'operazione del genere è utile all'interno di un effetto più ampio che controlla anche quando la forma diventa nascosta o visibile.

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

### **Comando**

Usa [createCommandEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createCommandEffect) e configura [getType](https://reference.aspose.com/slides/php-java/aspose.slides/commandeffect/#getType), [getCommandString](https://reference.aspose.com/slides/php-java/aspose.slides/commandeffect/#getCommandString) e [getShapeTarget](https://reference.aspose.com/slides/php-java/aspose.slides/commandeffect/#getShapeTarget). Posiziona una registrazione WAV denominata `sample.wav` nella directory di lavoro. Questo esempio la incorpora con [addAudioFrameEmbedded](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAudioFrameEmbedded) e associa un comando di riproduzione al frame audio.

Il frame audio è sia il target dell'effetto sia il target del comando. Questo collega la richiesta di riproduzione alla registrazione incorporata; una stringa di comando da sola non identifica quale oggetto multimediale controllare. L'effetto è configurato per avviarsi con un click durante la presentazione.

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

Il salvataggio memorizza il comando in `command.pptx`; non riproduce la registrazione. La riproduzione richiede un lettore di presentazioni che supporti il comando e il suo oggetto multimediale di destinazione.

## **Gestire la collezione di comportamenti**

[BehaviorCollection](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/) supporta [add](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#add), [insert](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#insert), [remove](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#remove) e [removeAt](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/#removeAt). Questo esempio apre `rotation.pptx`, aggiunge una scala, la sposta prima della rotazione e rimuove la rotazione. Rimuovere e reinserire lo stesso oggetto cambia la sua posizione memorizzata senza creare una copia.

La sequenza di modifiche cambia la collezione da rotazione‑scala a scala‑rotazione, poi a sola scala. Gli indici si riferiscono alla collezione corrente, quindi la rimozione usa il nuovo indice della rotazione dopo il riordino. L'enumerazione finale conferma quale comportamento verrà salvato.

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

L'output è `ScaleEffect`: rimane solo lo scaling. L'ordine della collezione non programma di per sé i comportamenti uno dopo l'altro. Cancella la collezione solo quando sostituisci tutte le sue operazioni.

## **Configurare il timing del comportamento**

Un comportamento ha il proprio [Timing](https://reference.aspose.com/slides/php-java/aspose.slides/timing/), indipendente dal timing restituito da [Effect::getTiming](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getTiming). Il timing dell'effetto programma l'effetto che lo contiene; il timing del comportamento descrive un'operazione al suo interno.

### **Impostare durata, ritardo, ripetizione e accelerazione**

Apri `rotation.pptx` e imposta la durata ([getDuration](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getDuration)) e il ritardo di attivazione ([getTriggerDelayTime](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getTriggerDelayTime)) in secondi, poi configura il conteggio delle ripetizioni tramite [setRepeatCount](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#setRepeatCount). [getAccelerate](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getAccelerate) e [getDecelerate](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getDecelerate) sono frazioni della durata; mantieni la loro somma al massimo pari a 1.

Il file di input è quello creato nell'esempio di rotazione, dove il primo comportamento è noto per essere una rotazione. Questo esempio modifica solo il timing di quel comportamento; il suo angolo di 90 gradi rimane intatto. Tenere separati angolo e timing facilita la regolazione del ritmo senza ricostruire l'animazione.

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

Il comportamento usa una durata di due secondi, un ritardo di mezzo secondo e un conteggio di ripetizione di 3. Il 20 % iniziale e finale della sua durata è usato per accelerazione e decelerazione.

Altre politiche di ripetizione includono [getRepeatDuration](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getRepeatDuration), [getRepeatUntilEndSlide](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getRepeatUntilEndSlide) e [getRepeatUntilNextClick](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getRepeatUntilNextClick); scegli una politica anziché abilitarle tutte insieme. [getAutoReverse](https://reference.aspose.com/slides/php-java/aspose.slides/timing/#getAutoReverse) riproduce l'animazione al contrario dopo la fase in avanti. Accelerazione e decelerazione si applicano a variazioni continue, non a assegnazioni discrete o comandi.

## **Costruire un percorso di movimento**

Usa [createMotionEffect](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorfactory/#createMotionEffect) per creare un movimento. I suoi [getFrom](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getFrom), [getTo](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getTo) e [getBy](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getBy) descrivono coordinate o scostamenti basati su percentuali. Per un percorso modificabile, crea un [MotionPath](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/) e assegnalo con [MotionEffect::setPath](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#setPath). [MotionPath](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/) memorizza i comandi del percorso.

[MotionCommandPathType](https://reference.aspose.com/slides/php-java/aspose.slides/motioncommandpathtype/) seleziona l'operazione:

| Comando | Punti | Significato |
| --- | --- | --- |
| MoveTo | Uno | Imposta la posizione di partenza. |
| LineTo | Uno | Si sposta lungo un segmento rettilineo fino al suo punto finale. |
| CurveTo | Tre | Segue una curva cubica definita da due punti di controllo e un punto finale. |
| CloseLoop | Nessuno | Ritorna alla posizione di partenza. |
| End | Nessuno | Conclude il percorso. |

[MotionPathPointsType](https://reference.aspose.com/slides/php-java/aspose.slides/motionpathpointstype/) descrive le caratteristiche di modifica dei punti, come punti d'angolo o lisci. Non sostituisce il tipo di comando. Usa un tipo di punto curva per l'esempio della curva sotto, e un tipo di punto angolo per i segmenti rettilinei.

Le coordinate del percorso sono normalizzate alle dimensioni della diapositiva: uno spostamento X di 0.25 rappresenta un quarto della larghezza della diapositiva, non 0.25 punti. Y positivo scorre verso il basso. I comandi assoluti specificano posizioni nel sistema di coordinate del percorso; i comandi relativi specificano scostamenti dalla posizione corrente. Questo è separato da [getOrigin](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getOrigin), che seleziona il frame di riferimento del percorso, e da [getPathEditMode](https://reference.aspose.com/slides/php-java/aspose.slides/motioneffect/#getPathEditMode), che controlla come il percorso si muove quando la forma viene spostata.

### **Creare un percorso rettilineo**

Crea un comportamento di movimento con un punto di partenza, un segmento rettilineo e un comando di fine. [MotionPath::add](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/#add) accetta il tipo di comando, i suoi punti, il tipo di punto e un flag di coordinata relativa.

Il comando di partenza stabilisce (0, 0), e la linea termina in (0.25, 0), dando al percorso uno spostamento orizzontale di un quarto della larghezza della diapositiva. Il comando finale non ha punti di coordinate. Una volta assegnato il percorso, aggiungere il comportamento di movimento all'effetto collega tale percorso al rettangolo.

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

`motion.pptx` contiene un comportamento di movimento con tre comandi di percorso. Gli esempi di modifica del file seguenti usano questa struttura nota.

### **Confrontare coordinate assolute e relative**

Questi due oggetti percorso descrivono lo stesso itinerario. Il comando assoluto termina in (0.3, 0.1); il comando relativo aggiunge (0.1, 0.1) alla posizione corrente, (0.2, 0).

Entrambi i percorsi partono dalla stessa posizione. Per la linea relativa, aggiungi i suoi scostamenti X e Y alla posizione corrente per ottenere il punto finale; per la linea assoluta, leggi direttamente il punto finale. Cambiare il flag senza convertire le coordinate descriverebbe un itinerario diverso.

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

Assegna uno dei due percorsi a un comportamento di movimento per usarlo in una presentazione. L'ultimo argomento booleano seleziona coordinate relative per quel comando.


<!-- visual-explanation:custom-animation:start -->
[![Percorsi equivalenti partono da .2,0 e terminano in .3,.1, usando sia un punto finale assoluto sia uno scostamento relativo di .1,.1.](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*Entrambi i comandi di percorso terminano in (0.3, 0.1). Il comando assoluto specifica quel punto finale; il comando relativo aggiunge (0.1, 0.1) alla posizione corrente (0.2, 0). I diagrammi mostrano l'aritmetica delle coordinate del percorso, non i pixel misurati della diapositiva.*
<!-- visual-explanation:custom-animation:end -->

### **Sostituire una linea con una curva**

Apri `motion.pptx` e sostituisci il suo comando di linea con una curva cubica. Fornisci prima i due punti di controllo, seguiti dal punto finale.

La posizione di partenza è fornita dal comando precedente. I primi due punti modellano la curva, mentre il terzo è la destinazione; non sono tre destinazioni successive. Aggiornare contemporaneamente tipo di comando, tipo di modifica del punto e array di punti mantiene il segmento coerente con la nuova geometria.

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

Il percorso in `curve.pptx` ha ancora tre comandi; il suo comando intermedio ora definisce una curva.

## **Ispezionare e modificare un percorso salvato**

Ogni [MotionCmdPath](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/) espone [getPoints](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#getPoints), [getCommandType](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#getCommandType), [getPointsType](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#getPointsType) e [isRelative](https://reference.aspose.com/slides/php-java/aspose.slides/motioncmdpath/#isRelative). Gli esempi seguenti usano il percorso a tre comandi noto in `motion.pptx`. Per input arbitrari, individua l'effetto desiderato e controlla i tipi di comando e il numero di punti prima di modificarli per indice.

### **Leggere comandi e coordinate**

Leggi il percorso senza modificarlo. I comandi di fine e chiusura non richiedono punti, quindi prevedi un array di punti nullo.

L'output associa ogni tipo di comando numerico al suo flag di coordinata relativa prima di elencare i punti. Questo ti consente di distinguere un punto finale da uno scostamento prima di modificare il percorso. Una curva elencerebbe tre punti, mentre la linea rettilinea in questo file ne elenca solo uno.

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

L'elenco contiene un punto di partenza, una linea assoluta che termina in (0.25, 0) e un comando di fine.

### **Cambiare un punto finale**

Apri `motion.pptx` e sostituisci l'array di punti della linea per spostare il suo punto finale.

Nel file di input, l'indice 0 è il comando di partenza e l'indice 1 è la linea. Sostituire il singolo punto della linea cambia la destinazione senza alterare il tipo di comando, il timing o la posizione nella collezione. Poiché il comando usa coordinate assolute, la nuova coppia specifica una posizione anziché uno scostamento aggiunto.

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

La linea in `motion-endpoint.pptx` termina in (0.4, 0.1); il file originale rimane invariato.

### **Sostituire un segmento**

Usa [insert](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/#insert) e [removeAt](https://reference.aspose.com/slides/php-java/aspose.slides/motionpath/#removeAt) per sostituire la linea in `motion.pptx`. L'inserimento sposta la vecchia linea all'indice 2.

Questo dimostra la sostituzione di un oggetto comando anziché la modifica delle sue coordinate esistenti. Dopo l'inserimento, la collezione contiene temporaneamente il comando di partenza, la nuova linea, la vecchia linea e il comando di fine. Rimuovendo l'indice 2 si elimina la vecchia linea lasciando al suo posto il nuovo percorso.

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

Il percorso salvato ha ancora tre comandi, con la nuova linea che termina in (0.2, 0.1) e il comando di fine all'ultimo posto.

## **Modificare e verificare un comportamento esistente**

Quando l'indice del comportamento non è noto, selezionalo per tipo. Questo esempio apre `rotation.pptx`, trova il suo [RotationEffect](https://reference.aspose.com/slides/php-java/aspose.slides/rotationeffect/), cambia l'angolo e controlla il valore salvato dopo la riapertura.

Il controllo del tipo consente al ciclo di saltare i comportamenti che non sono rotazioni. Il secondo caricamento legge il file salvato in un oggetto presentazione separato, così il confronto verifica i dati persistiti anziché il valore ancora in memoria. Questo esempio presuppone ancora che l'effetto noto sia il primo nella sequenza principale; selezionare un comportamento per tipo non individua l'effetto corretto in una presentazione arbitraria.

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

L'output è `Rotation preserved: true`. Applica lo stesso schema di controllo per tipo ad altri comportamenti. Per una verifica completa della conservazione, confronta la forma di destinazione, l'effetto, i tipi e l'ordine dei comportamenti, il timing e i comandi del percorso. Usa una tolleranza numerica per valori a virgola mobile. Per una presentazione con un layout di animazione sconosciuto, vedi [Read Shape Animations](/slides/it/php-java/shape-animation/#read-shape-animations) per l'attraversamento delle sequenze principali e interattive.

## **Ordine dei comportamenti, preset e riproduzione**

L'ordine in [BehaviorCollection](https://reference.aspose.com/slides/php-java/aspose.slides/behaviorcollection/) è l'ordine memorizzato delle operazioni di un effetto. Non è una playlist in cui ogni comportamento attende automaticamente il precedente. Il timing e l'effetto contenitore determinano la programmazione. I comportamenti possono sovrapporsi e le operazioni sulla stessa proprietà possono interagire tramite le impostazioni [additive](https://reference.aspose.com/slides/php-java/aspose.slides/behavioradditivetype/) e [accumulation](https://reference.aspose.com/slides/php-java/aspose.slides/behavioraccumulatetype/). Non usare il solo riordino della collezione per programmare “muovi, poi ruota”; usa timing esplicito o effetti separati come descritto in [Animazione delle forme](/slides/it/php-java/shape-animation/).

Il [getType](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getType) e il [getSubtype](https://reference.aspose.com/slides/php-java/aspose.slides/effect/#getSubtype) dell'effetto descrivono il suo preset. Non costituiscono una descrizione completa di un albero di comportamenti modificato. Scegli il preset e il sottotipo prima di personalizzare i comportamenti: cambiare il preset può ricostruire la collezione e scartare le tue operazioni personalizzate. Ad esempio, cambiare un effetto Spin personalizzato in Fade può sostituire il comportamento di rotazione con comportamenti set e filter. Ispeziona nuovamente la collezione dopo aver modificato un preset o un sottotipo. Cancellare i comportamenti del preset può anche rimuovere operazioni di visibilità o di inizializzazione di cui il preset ha bisogno. Gli esempi usano deliberatamente forme visibili e sostituiscono i comportamenti; non ricostruiscono l'implementazione di ogni preset.

## **Compatibilità dei formati**

Un albero di comportamenti preservato non garantisce una riproduzione identica in ogni visualizzatore o motore di esportazione. Verifica separatamente i dati salvati e l'output renderizzato.

| Formato o output | Cosa verificare |
| --- | --- |
| PPTX | Usalo come formato principale per questi esempi. Riaprilo per verificare l'albero di comportamenti modificabile, poi controlla la riproduzione nella versione di PowerPoint prevista. |
| PPT | La rappresentazione binaria legacy può differire da PPTX. Esegui un ciclo di salvataggio‑riapertura separato e verifica la riproduzione; non inferire il supporto per ogni combinazione personalizzata da un output PPTX riuscito. |
| PDF, PNG, JPEG e altre immagini statiche diapositive | Contengono una rappresentazione statica della diapositiva, non una timeline di comportamenti riproducibili né un fotogramma finale garantito dell'animazione. |
| [HTML5](/slides/it/php-java/export-to-html5/) | Può riprodurre le animazioni supportate quando l'animazione delle forme è abilitata nelle opzioni di esportazione. Prova combinazioni personalizzate nel browser. |
| [Animated GIF](/slides/it/php-java/convert-powerpoint-to-animated-gif/) | Memorizza i fotogrammi renderizzati, non i comportamenti modificabili né l'interazione basata su click. Controlla il movimento effettivamente renderizzato. |
| [Video](/slides/it/php-java/convert-powerpoint-to-video/) | Renderizza i fotogrammi dell'animazione e li codifica come video. Il supporto è limitato alle [animazioni e effetti supportati](/slides/it/php-java/convert-powerpoint-to-video/#supported-animations-and-effects); i comandi e gli eventi interattivi non diventano una timeline modificabile. |

## **FAQ**

**Perché il mio effetto contiene comportamenti prima di aggiungerne alcuno?**

La creazione di un effetto predefinito può generare le operazioni sottostanti. Ispezionale prima di decidere se estendere il preset o sostituirne i comportamenti.

**Spostare un comportamento all'inizio lo fa riprodurre per primo?**

Non necessariamente. L'ordine della collezione non sostituisce il timing. Controlla ritardi, durate e interazioni tra operazioni sulla stessa proprietà.

**Perché un comando di fine non ha punti?**

Segna la conclusione del percorso e non richiede coordinate. Quando ispezioni un percorso letto da un file, verifica la presenza di un array di punti nullo.

**Un round‑trip riuscito è sufficiente a confermare la riproduzione?**

No. Riaprire conferma la conservazione delle proprietà verificate. Testa separatamente il lettore di presentazioni o l'esportazione animata per confermare il comportamento visivo.