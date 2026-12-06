---
title: Aanmaken en wijzigen van aangepaste animatie‑gedragingen in Python via Java
linktitle: Aangepaste animatie
type: docs
weight: 151
url: /nl/python-java/custom-animation/
keywords:
- aangepaste animatie
- animatiegedrag
- bewegingspad
- PowerPoint
- presentatie
- Python
- Java
- Aspose.Slides
description: "Aanmaken, inspecteren en wijzigen van aangepaste animatie‑gedragingen en bewerkbare bewegingspaden in PowerPoint‑presentaties met Aspose.Slides voor Python via Java."
---
## **Overzicht**

Aangepaste animatie‑gedragingen geven je controle over individuele bewerkingen binnen een animatie‑effect, zoals het wijzigen van een kleur, het roteren van een vorm of het volgen van een bewerkbaar bewegingspad. Deze handleiding laat zien hoe je gedragingen maakt en combineert, hun timing configureert, bestaande animaties inspecteert en wijzigt, en controleert of hun eigenschappen behouden blijven na het opslaan en opnieuw openen van een presentatie.

Voor vooraf gedefinieerde effecten en klik‑triggers, zie [Shape Animation](/slides/nl/python-java/shape-animation/).

## **Begrijp het animatiemodel**

Een animatie is georganiseerd als **Timeline → Sequence → Effect → Behaviors**:

- De [getTimeline](https://reference.aspose.com/slides/python-java/aspose.slides/baseslide/#getTimeline)‑methode geeft de tijdlijn van de dia terug, die de hoofd‑sequence en interactieve sequences bevat.
- Een [Sequence](https://reference.aspose.com/slides/python-java/aspose.slides/sequence/) bevat effecten, eventueel gericht op verschillende vormen.
- Een [Effect](https://reference.aspose.com/slides/python-java/aspose.slides/effect/) identificeert een doelvorm, preset, subtype en effect‑timing.
- De collectie die wordt geretourneerd door [Effect.getBehaviors](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getBehaviors) bevat de bewerkingen die het effect implementeren: kleur wijzigen, verplaatsen, roteren, een eigenschap instellen, enzovoort.

## **Maak individuele gedragingen**

Roep [Sequence.addEffect](https://reference.aspose.com/slides/python-java/aspose.slides/sequence/#addEffect) aan om een effect te maken en krijg toegang tot de [getBehaviors](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getBehaviors)‑collectie. Een preset kan deze collectie automatisch vullen. Houd de bewerkingen wanneer je de preset uitbreidt, of gebruik [clear](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#clear) wanneer je ze bewust wilt vervangen.

[BehaviorFactory](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/) maakt de acht gedragingstypen die hieronder worden geïllustreerd. Beweging wordt behandeld in [Build a Motion Path](#build-a-motion-path). Elk fragment bevat de benodigde imports en start de JVM indien nodig. Java‑puntobjecten en arrays worden via JPype aangemaakt wanneer de API dat vereist. Later bewerken‑voorbeelden geven aan welk uitvoerbestand ze gebruiken.

### **Rotatie**

Gebruik [createRotationEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createRotationEffect) om een rotatie te maken. [getBy](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/#getBy) specificeert een relatieve hoek in graden; [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/#getFrom) en [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/#getTo) geven de eindpunten op.

Het voorbeeld begint met een Spin‑effect, vervangt de preset‑bewerkingen door één rotatie‑gedrag, en geeft die bewerking een duur van twee seconden. Een relatieve hoek van 90 graden vertegenwoordigt een kwart‑draai ten opzichte van de beginsituatie van de vorm, dus een expliciete start‑hoek is niet nodig.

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

`rotation.pptx` bevat één vorm en één rotatie‑gedrag. De collectie, timing en rotatie‑bewerkingsvoorbeelden hieronder gebruiken dit bestand.

### **Schalen**

Gebruik [createScaleEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createScaleEffect) met X/Y‑percentages: [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/scaleeffect/#getFrom) en [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/scaleeffect/#getTo) beschrijven de start‑ en eindgrootte, terwijl [getBy](https://reference.aspose.com/slides/python-java/aspose.slides/scaleeffect/#getBy) een relatieve wijziging aangeeft. Hier betekent 100 de oorspronkelijke grootte.

Het voorbeeld vergroot beide dimensies van 100 % naar 125 % over twee seconden. Het gebruiken van gelijke horizontale en verticale percentages behoudt de verhoudingen van de vorm; verschillende percentages zouden de ene dimensie meer strekken dan de andere.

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

### **Kleur**

Kies hoe PowerPoint interpoleert tussen de [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#getFrom)‑ en [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#getTo)‑opvulkleuren met [ColorEffect.setColorSpace](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#setColorSpace). [ColorSpace.RGB](https://reference.aspose.com/slides/python-java/aspose.slides/colorspace/#RGB) interpoleert de rode, groene en blauwe kanalen. HSL gebruikt tint, verzadiging en lichtheid. Voor HSL selecteert [ColorEffect.setDirection](https://reference.aspose.com/slides/python-java/aspose.slides/coloreffect/#setDirection) het [clockwise or counterclockwise](https://reference.aspose.com/slides/python-java/aspose.slides/colordirection/) pad rond het tintwiel. Beide richtingen spelen van de start‑kleur naar de eind‑kleur terwijl de vorm op zijn plaats blijft.

Het voorbeeld gebruikt [createColorEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createColorEffect) om de opvulling van drie rechthoeken van rood naar blauw te animeren. Alle drie starten tegelijk en duren zes seconden.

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

Open `color-spaces.pptx` in PowerPoint en druk op **F5** om de diavoorstelling te starten. Bekijk de opvullingen halverwege de overgang. Het RGB‑rechthoekje gaat door donkerpaars, het HSL‑rechthoekje met klokrichting door groen, en het HSL‑rechthoekje met tegen‑klokrichting door fel magenta.

![Drie rechthoeken die van rood naar blauw veranderen in PowerPoint via donkerpaars, groen en magenta respectievelijk.](color-spaces.gif)

### **Filter**

Gebruik [createFilterEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createFilterEffect) om een veeg‑filter te selecteren. [getType](https://reference.aspose.com/slides/python-java/aspose.slides/filtereffect/#getType), [getSubtype](https://reference.aspose.com/slides/python-java/aspose.slides/filtereffect/#getSubtype) en [getReveal](https://reference.aspose.com/slides/python-java/aspose.slides/filtereffect/#getReveal) geven respectievelijk het filter, de richting en of de vorm onthuld of verborgen wordt.

Dit voorbeeld configureert een twee‑seconde veeg die de vorm onthult met het subtype rechts‑richting. De filterinstellingen behoren tot het gedrag binnen het effect, dus ze worden geconfigureerd nadat de oorspronkelijke bewerkingen van de preset zijn verwijderd.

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

### **Eigenschap**

Gebruik [createPropertyEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createPropertyEffect) om de ondoorzichtigheid (opacity) te animeren. [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getFrom), [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getTo) en [getBy](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getBy) zijn strings die worden geïnterpreteerd met [getValueType](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getValueType) en [getCalcMode](https://reference.aspose.com/slides/python-java/aspose.slides/propertyeffect/#getCalcMode). Kies eindpunten of een relatieve offset in plaats van alle drie willekeurig in te stellen.

Hier is het geselecteerde attribuut ondoorzichtigheid, en de numerieke strings geven een wijziging van 25 % ondoorzichtigheid naar volledige ondoorzichtigheid weer. Lineaire interpolatie beschrijft een geleidelijke wijziging tussen die waarden. Wanneer je dit voorbeeld aanpast voor een ander attribuut, kies dan een waardetype en eindwaarden die bij dat attribuut passen.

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

### **Set**

Gebruik [createSetEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createSetEffect) om zichtbaarheid toe te wijzen via [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/seteffect/#getTo). Een set‑gedrag interpoleert niet tussen eindpunten.

Het voorbeeld selecteert het zichtbaarheid‑attribuut en kent de string `visible` toe wanneer het gedrag wordt uitgevoerd. De rechthoek is al zichtbaar in deze minimale presentatie, dus de toewijzing kan op zichzelf geen duidelijke visuele verandering veroorzaken. Zo’n bewerking is handig als onderdeel van een groter effect dat ook bepaalt wanneer de vorm verborgen of zichtbaar wordt.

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

### **Command**

Gebruik [createCommandEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createCommandEffect) en configureer [getType](https://reference.aspose.com/slides/python-java/aspose.slides/commandeffect/#getType), [getCommandString](https://reference.aspose.com/slides/python-java/aspose.slides/commandeffect/#getCommandString) en [getShapeTarget](https://reference.aspose.com/slides/python-java/aspose.slides/commandeffect/#getShapeTarget). Plaats een WAV‑opname met de naam `sample.wav` in de werkmap. Dit voorbeeld embedt het met [addAudioFrameEmbedded](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAudioFrameEmbedded) en koppelt een afspeel‑command aan het audio‑frame.

Het audio‑frame is zowel het doel van het effect als van het command. Dit verbindt het afspeel‑verzoek met de embedded opname; een command‑string op zich geeft niet aan welk medi object bestuurd moet worden. Het effect wordt geconfigureerd om te starten bij een klik tijdens de diavoorstelling.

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

Opslaan legt het command vast in `command.pptx`; het speelt de opname niet af. Afspelen vereist een diavoorstellingsspeler die het command en het mediadoel ondersteunt.

## **Beheer de gedragscollectie**

[BehaviorCollection](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/) ondersteunt [add](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#add), [insert](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#insert), [remove](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#remove) en [removeAt](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/#removeAt). Dit voorbeeld opent `rotation.pptx`, voegt schaling toe, verplaatst deze vóór de rotatie, en verwijdert de rotatie. Het verwijderen en opnieuw invoegen van hetzelfde object wijzigt de opgeslagen positie zonder een kopie te maken.

De reeks bewerkingen verandert de collectie van rotatie‑schaling naar schaal‑rotatie, vervolgens naar alleen schaal. Indexen verwijzen naar de huidige collectie, dus bij het verwijderen wordt de nieuwe index van de rotatie gebruikt na het herschikken. De laatste opsomming bevestigt welk gedrag zal worden opgeslagen.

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

De output is `ScaleEffect`: alleen schalen blijft over. De volgorde van de collectie plant op zichzelf geen opeenvolgende uitvoering in. Maak de collectie alleen leeg wanneer je alle bewerkingen wilt vervangen.

## **Configureer gedrag‑timing**

[Behavior.getTiming](https://reference.aspose.com/slides/python-java/aspose.slides/behavior/#getTiming) onthult [Timing](https://reference.aspose.com/slides/python-java/aspose.slides/timing/), onafhankelijk van [Effect.getTiming](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getTiming). Effect‑timing plant het omvattende effect; gedrag‑timing beschrijft een bewerking erin.

### **Duur, vertraging, herhaling en acceleratie instellen**

Open `rotation.pptx` en stel de duur ([getDuration](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getDuration)) en trigger‑vertraging ([getTriggerDelayTime](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getTriggerDelayTime)) in seconden in, waarna je het herhalings‑aantal configureert via [setRepeatCount](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#setRepeatCount). [getAccelerate](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getAccelerate) en [getDecelerate](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getDecelerate) zijn fracties van de duur; houd hun som ≤ 1.

Het invoerbestand is het bestand dat in het rotatie‑voorbeeld is aangemaakt, waarin het eerste gedrag een rotatie is. Dit voorbeeld wijzigt alleen de timing van dat gedrag; de hoek van 90 ° blijft behouden. Het gescheiden houden van hoek en timing maakt het makkelijker om het tempo aan te passen zonder de animatie opnieuw op te bouwen.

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

Het gedrag gebruikt een duur van twee seconden, een vertraging van een halve seconde en een herhalings‑aantal van 3. De eerste en laatste 20 % van de duur worden gebruikt voor acceleratie en deceleratie.

Andere herhalings‑strategieën omvatten [getRepeatDuration](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getRepeatDuration), [getRepeatUntilEndSlide](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getRepeatUntilEndSlide) en [getRepeatUntilNextClick](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getRepeatUntilNextClick); kies één beleidsregel in plaats van ze allemaal tegelijk in te schakelen. [getAutoReverse](https://reference.aspose.com/slides/python-java/aspose.slides/timing/#getAutoReverse) speelt de animatie achterwaarts af na de voorwaartse doorgang. Acceleratie en deceleratie gelden voor continue wijzigingen, niet voor discrete toewijzingen of commands.

## **Bouw een bewegingspad**

Gebruik [createMotionEffect](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorfactory/#createMotionEffect) om beweging te maken. Zijn [getFrom](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getFrom), [getTo](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getTo) en [getBy](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getBy) beschrijven coördinaten of offsets op basis van percentages. Voor een bewerkbare route, maak een [MotionPath](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/) en ken deze toe met [MotionEffect.setPath](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#setPath). Een [MotionPath](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/) slaat de pad‑opdrachten op.

[MotionCommandPathType](https://reference.aspose.com/slides/python-java/aspose.slides/motioncommandpathtype/) selecteert de bewerking:

| Opdracht | Punten | Betekenis |
| --- | --- | --- |
| MoveTo | Een | Bepaalt de startpositie. |
| LineTo | Een | Verplaatst langs een rechte segment tot het eindpunt. |
| CurveTo | Drie | Volgt een kubieke curve gedefinieerd door twee controlepunten en een eindpunt. |
| CloseLoop | Geen | Keert terug naar de startpositie. |
| End | Geen | Beëindigt het pad. |

[MotionPathPointsType](https://reference.aspose.com/slides/python-java/aspose.slides/motionpathpointstype/) beschrijft kenmerken van puntbewerking, zoals hoek‑ of vloeiende punten. Het vervangt niet het opdrachttype. Gebruik een curve‑punttype voor het curve‑voorbeeld hieronder, en een hoek‑punttype voor de rechte segmenten.

Pad‑coördinaten worden genormaliseerd naar de afmetingen van de dia: een X‑verplaatsing van 0,25 staat voor een kwart van de dia‑breedte, niet voor 0,25 punten. Positieve Y loopt omlaag. Absolute opdrachten specificeren posities in het pad‑coördinatensysteem; relatieve opdrachten specificeren offsets ten opzichte van de huidige positie. Dit is los van [getOrigin](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getOrigin), dat het referentiekader van het pad selecteert, en [getPathEditMode](https://reference.aspose.com/slides/python-java/aspose.slides/motioneffect/#getPathEditMode), dat bepaalt hoe het pad beweegt wanneer de vorm wordt verplaatst.

### **Maak een rechte pad**

Creëer een bewegings‑gedrag met een startpunt, één recht segment, en een eind‑opdracht. [MotionPath.add](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/#add) neemt het opdrachttype, de punten, het punttype en een relatieve‑coördinaat‑vlag.

De start‑opdracht zet (0, 0), en de lijn eindigt op (0,25, 0), waardoor de route een horizontale verplaatsing van een kwart van de dia‑breedte krijgt. De eind‑opdracht heeft geen coördinaatpunten. Zodra het pad is toegewezen, verbindt het toevoegen van het bewegings‑gedrag aan het effect die route met de rechthoek.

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

`motion.pptx` bevat één bewegings‑gedrag met drie pad‑opdrachten. De volgende bewerkings‑voorbeelden gebruiken deze bekende structuur.

### **Vergelijk absolute en relatieve coördinaten**

Deze twee pad‑objecten beschrijven dezelfde route. De absolute opdracht eindigt op (0,3, 0,1); de relatieve opdracht voegt (0,1, 0,1) toe aan de huidige positie, (0,2, 0).

Beide paden starten op dezelfde positie. Voor de relatieve lijn tel je de X‑ en Y‑offsets op bij de huidige positie om het eindpunt te verkrijgen; voor de absolute lijn lees je het eindpunt direct. Het verwisselen van de vlag zonder de coördinaten om te rekenen zou een andere route beschrijven.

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

Ken één van de paden toe aan een bewegings‑gedrag om het in een presentatie te gebruiken. Het laatste Boolean‑argument selecteert relatieve coördinaten voor die opdracht.

### **Vervang een lijn door een curve**

Open `motion.pptx` en vervang de lijn‑opdracht door een kubieke curve. Geef eerst de twee controlepunten op, gevolgd door het eindpunt.

De startpositie wordt geleverd door de voorgaande opdracht. De eerste twee punten vormen de curve, terwijl het derde het eindpunt is; ze zijn niet drie opeenvolgende bestemmingen. Het gelijktijdig bijwerken van het opdrachttype, het punt‑bewerkings‑type en de punt‑array houdt het segment consistent met de nieuwe geometrie.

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

Het pad in `curve.pptx` heeft nog steeds drie opdrachten; de middelste opdracht definieert nu een curve.


<!-- visual-explanation:custom-animation:start -->
[![Oranje rechte segment eindigt op .25,0; de blauwe kubieke vervanging gebruikt twee gelabelde controlepunten en eindigt op .3,.1.](visual-custom-animation-b1f00ab59d82.svg)](visual-custom-animation-b1f00ab59d82.svg)

*De oorspronkelijke lijn eindigt op (0,25, 0). De kubieke vervanging gebruikt controlepunten (0,1, 0) en (0,2, 0,1), en eindigt vervolgens op (0,3, 0,1). De voorgaande opdracht levert het startpunt; controlepunten zijn geen opeenvolgende bestemmingen.*
<!-- visual-explanation:custom-animation:end -->

## **Inspecteer en bewerk een opgeslagen pad**

Elke [MotionCmdPath](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/) onthult [getPoints](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#getPoints), [getCommandType](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#getCommandType), [getPointsType](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#getPointsType) en [isRelative](https://reference.aspose.com/slides/python-java/aspose.slides/motioncmdpath/#isRelative). De volgende voorbeelden gebruiken het bekende drie‑opdracht‑pad in `motion.pptx`. Voor willekeurige invoer, lokaliseer het beoogde effect en controleer opdracht‑typen en punt‑aantallen voordat je bewerkt op basis van index.

### **Lees opdrachten en coördinaten**

Lees het pad zonder het te wijzigen. Eind‑ en close‑loop‑opdrachten hebben geen punten nodig, dus houd rekening met een null‑punt‑array.

De output koppelt elk numeriek opdrachttype aan zijn relatieve‑coördinaat‑vlag vóór het weergeven van de punten. Dit stelt je in staat een eindpunt van een offset te onderscheiden voordat je het pad wijzigt. Een curve zou drie punten weergeven, terwijl de rechte lijn in dit bestand er slechts één heeft.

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

De opsomming bevat een startpunt, een absolute lijn die eindigt op (0,25, 0), en een eind‑opdracht.

### **Wijzig een eindpunt**

Open `motion.pptx` en vervang de punt‑array van de lijn om het eindpunt te verplaatsen.

In het invoerbestand is index 0 de start‑opdracht en index 1 de lijn. Het vervangen van de enkele punt van de lijn verandert de bestemming zonder de opdracht‑type, timing of positie in de collectie te wijzigen. Omdat de opdracht absolute coördinaten gebruikt, geeft het nieuwe paar een positie aan in plaats van een toegevoegde offset.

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

De lijn in `motion-endpoint.pptx` eindigt op (0,4, 0,1); het oorspronkelijke bestand blijft ongewijzigd.

### **Vervang een segment**

Gebruik [insert](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/#insert) en [removeAt](https://reference.aspose.com/slides/python-java/aspose.slides/motionpath/#removeAt) om de lijn in `motion.pptx` te vervangen. Invoegen verschuift de oude lijn naar index 2.

Dit demonstreert het vervangen van een opdracht‑object in plaats van het bewerken van bestaande coördinaten. Na invoegen bevat de collectie tijdelijk de start‑opdracht, de nieuwe lijn, de oude lijn en de eind‑opdracht. Het verwijderen van index 2 gooit de oude lijn weg en laat de nieuwe route staan.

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

Het opgeslagen pad heeft nog steeds drie opdrachten, waarbij de nieuwe lijn eindigt op (0,2, 0,1) en de eind‑opdracht laatst staat.

## **Wijzig en verifieer een bestaand gedrag**

Wanneer de index van het gedrag onbekend is, selecteer het op type. Dit voorbeeld opent `rotation.pptx`, vindt de [RotationEffect](https://reference.aspose.com/slides/python-java/aspose.slides/rotationeffect/), wijzigt de hoek, en controleert de opgeslagen waarde na het opnieuw openen.

De type‑controle laat de lus over gedragingen die geen rotaties zijn heen springen. De tweede lading leest het opgeslagen bestand in een apart presentatie‑object, zodat de vergelijking de persistente data controleert en niet de waarde die nog in het geheugen zit. Dit voorbeeld gaat nog steeds uit van het bekende effect als eerste in de hoofd‑sequence; selecteren op type vindt niet per se het juiste effect in een willekeurige presentatie.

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

De output is `Rotation preserved: True`. Pas hetzelfde type‑checkpatroon toe op andere gedragingen. Voor een volledige preservatie‑check, vergelijk de doelvorm, effect, gedragstypen en -volgorde, timing en pad‑opdrachten. Gebruik een numerieke tolerantie voor floating‑point waarden. Voor een presentatie met een onbekende animatie‑structuur, zie [Read Shape Animations](/slides/nl/python-java/shape-animation/#read-shape-animations) voor het doorlopen van hoofd‑ en interactieve sequences.

## **Gedragsvolgorde, presets en afspelen**

De volgorde in [BehaviorCollection](https://reference.aspose.com/slides/python-java/aspose.slides/behaviorcollection/) is de opgeslagen volgorde van de bewerkingen van een effect. Het is geen afspeellijst waarbij elk gedrag automatisch wacht op het voorgaande. Timing en het omvattende effect bepalen de planning. Gedragingen kunnen overlappen, en bewerkingen op dezelfde eigenschap kunnen interageren via [getAdditive](https://reference.aspose.com/slides/python-java/aspose.slides/behavior/#getAdditive) en [getAccumulate](https://reference.aspose.com/slides/python-java/aspose.slides/behavior/#getAccumulate). Gebruik geen collectie‑herordening alleen om “verplaatsen, dan roteren” te plannen; gebruik expliciete timing of losse effecten zoals beschreven in [Shape Animation](/slides/nl/python-java/shape-animation/).

De [getType](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getType) en [getSubtype](https://reference.aspose.com/slides/python-java/aspose.slides/effect/#getSubtype) van het effect beschrijven de preset. Ze vormen geen volledige beschrijving van een bewerkte gedrag‑boom. Kies de preset en subtype vóór het aanpassen van gedragingen: het wijzigen van de preset kan de collectie opnieuw opbouwen en je aangepaste bewerkingen verwijderen. Bijvoorbeeld, het wijzigen van een aangepast Spin‑effect naar Fade kan het rotatie‑gedrag vervangen door set‑ en filter‑gedragingen. Inspecteer de collectie opnieuw na het wijzigen van een preset of subtype. Het leegmaken van preset‑gedragingen kan ook zichtbaarheid‑ of initialisatie‑bewerkingen verwijderen die de preset nodig heeft. De voorbeelden gebruiken bewust zichtbare vormen en vervangen de gedragingen; ze herbouwen niet elke implementatie van een preset.

## **Formaatcompatibiliteit**

Een bewaarde gedrag‑boom garandeert geen identieke weergave in elke viewer of export‑renderer. Controleer de opgeslagen data en de gerenderde output apart.

| Formaat of output | Wat te verifiëren |
| --- | --- |
| PPTX | Gebruik als primair formaat voor deze voorbeelden. Open opnieuw om de bewerkbare gedrag‑boom te verifiëren, en controleer vervolgens de weergave in de beoogde PowerPoint‑versie. |
| PPT | Het oude binaire formaat kan verschillen van PPTX. Test een aparte opslaan‑en‑opnieuw‑open‑cyclus en afspelen; concludeer niet dat elke aangepaste combinatie werkt op basis van een succesvolle PPTX‑output. |
| PDF, PNG, JPEG en andere statische dia‑afbeeldingen | Bevatten een statische weergave van de dia, geen afspeelbare gedrag‑tijdlijn of gegarandeerd eind‑animatie‑frame. |
| [HTML5](/slides/nl/python-java/export-to-html5/) | Kan ondersteunde animaties afspelen wanneer vorm‑animatie is ingeschakeld in de exportopties. Test aangepaste combinaties in de browser. |
| [Animated GIF](/slides/nl/python-java/convert-powerpoint-to-animated-gif/) | Slaat gerenderde frames op, niet bewerkbare gedragingen of klik‑gestuurde interactie. Controleer de daadwerkelijk gerenderde beweging. |
| [Video](/slides/nl/python-java/convert-powerpoint-to-video/) | Rendert animatie‑frames en codeert ze als video. De ondersteuning is beperkt tot de renderer’s [supported animations and effects](/slides/nl/python-java/convert-powerpoint-to-video/#supported-animations-and-effects); commands en interactieve events worden geen bewerkbare tijdlijn. |

## **FAQ**

**Waarom bevat mijn effect al gedragingen voordat ik er zelf iets toevoeg?**

Het aanmaken van een vooraf gedefinieerd effect kan de onderliggende bewerkingen genereren. Inspecteer ze voordat je beslist of je de preset wilt uitbreiden of de gedragingen wilt vervangen.

**Zet het verplaatsen van een gedrag naar het begin het eerst uitvoerbaar?**

Niet per se. De volgorde van de collectie is geen vervanging voor timing. Controleer vertragingen, duur en interacties tussen bewerkingen op dezelfde eigenschap.

**Waarom heeft een eind‑opdracht geen punten?**

Het geeft het einde van het pad aan en heeft geen coördinaten nodig. Houd rekening met een null‑punt‑array bij het inspecteren van een pad dat uit een bestand is gelezen.

**Is een succesvolle round‑trip voldoende om afspelen te bevestigen?**

Nee. Opnieuw openen bevestigt alleen de eigenschappen die je hebt gecontroleerd. Test de diavoorstellingsspeler of de geëxporteerde animatie apart om het visuele gedrag te bevestigen.