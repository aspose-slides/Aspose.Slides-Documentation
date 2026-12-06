---
title: Aanmaken en wijzigen van aangepaste animatiegedragingen in Python
linktitle: Aangepaste animatie
type: docs
weight: 151
url: /nl/python-net/custom-animation/
keywords:
- aangepaste animatie
- animatiegedrag
- bewegingspad
- PowerPoint
- presentatie
- Python
- Aspose.Slides
description: "Aanmaken, inspecteren en wijzigen van aangepaste animatiegedragingen en bewerkbare bewegingspaden in PowerPoint‑presentaties met Aspose.Slides voor Python via .NET."
---
## **Overzicht**

Aangepaste animatiegedragingen (behaviors) geven u controle over individuele bewerkingen binnen een animatie-effect, zoals het wijzigen van een kleur, het roteren van een vorm of het volgen van een bewerkbaar bewegingspad. Deze gids laat zien hoe u gedragingen maakt en combineert, hun timing configureert, bestaande animaties inspecteert en wijzigt, en verifieert dat hun eigenschappen behouden blijven bij het opslaan en opnieuw openen van een presentatie.

Voor vooraf gedefinieerde effecten en klik‑triggers, zie [Vormanimatie](/slides/nl/python-net/shape-animation/).

## **Begrijp het Animatiemodel**

Een animatie is gestructureerd als **Timeline → Sequence → Effect → Behaviors**:

- De [timeline](https://reference.aspose.com/slides/python-net/aspose.slides/baseslide/timeline/) van de dia bevat de hoofd‑sequence en interactieve sequences.
- Een [Sequence](https://reference.aspose.com/slides/python-net/aspose.slides.animation/sequence/) bevat effecten, mogelijk gericht op verschillende vormen.
- Een [Effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/) identificeert een doelvorm, preset, subtype en effect‑timing.
- [Effect.behaviors](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/behaviors/) bevat de bewerkingen die het effect implementeren: kleur wijzigen, verplaatsen, roteren, een eigenschap instellen, enz.

## **Maak Individuele Gedragingen**

Roep [Sequence.add_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/sequence/add_effect/) aan om een effect te maken en toegang te krijgen tot de [behaviors](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/behaviors/)‑collectie. Een preset kan deze collectie automatisch vullen. Houd de bewerkingen wanneer u de preset uitbreidt, of gebruik [clear](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/clear/) wanneer u ze bewust vervangt.

[BehaviorFactory](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/) maakt de acht gedragingstypen die hieronder geïllustreerd worden. Bewegingspaden worden behandeld in [Maak een Bewegingspad](#build-a-motion-path). Elk creatie‑voorbeeld is een compleet programma; latere bewerkingsvoorbeelden vermelden welk uitvoerbestand ze gebruiken.

### **Rotatie**

Gebruik [create_rotation_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_rotation_effect/) om een rotatie te maken. [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/by/) specificeert een relatieve hoek in graden; [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/from_/) en [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/to/) geven de eindpunten aan.

Het voorbeeld start met een Spin‑effect, vervangt de preset‑bewerkingen door één rotatie‑behavior, en geeft die bewerking een duur van twee seconden. Een relatieve hoek van 90 graden vertegenwoordigt een kwartdraai vanaf de beginnende oriëntatie van de vorm, dus een expliciete starthoek is niet nodig.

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

`rotation.pptx` bevat één vorm en één rotatie‑behavior. De collectie, timing en rotatie‑bewerkingsvoorbeelden hieronder gebruiken dit bestand.

### **Schaal**

Gebruik [create_scale_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_scale_effect/) met X/Y‑percentages: [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/from_/) en [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/to/) beschrijven de beginnende en eindgrootte, terwijl [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/scaleeffect/by/) een relatieve wijziging aangeeft. Hier betekent 100 de oorspronkelijke grootte.

Het voorbeeld vergroot beide dimensies van 100 % naar 125 % over twee seconden. Gelijke horizontale en verticale percentages behouden de verhoudingen van de vorm; verschillende percentages zouden één dimensie meer rekken dan de andere.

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

### **Kleur**

Kies hoe PowerPoint interpolatie uitvoert tussen de [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/from_/) en [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/to/) vullingkleuren met [ColorEffect.color_space](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/color_space/). [ColorSpace.RGB](https://reference.aspose.com/slides/python-net/aspose.slides.animation/colorspace/) interpoleert de rode, groene en blauwe kanalen. HSL gebruikt tint, verzadiging en helderheid. Voor HSL selecteert [ColorEffect.direction](https://reference.aspose.com/slides/python-net/aspose.slides.animation/coloreffect/direction/) de [clockwise or counterclockwise](https://reference.aspose.com/slides/python-net/aspose.slides.animation/colordirection/) route rond het tintwiel. Beide richtingen verlopen van de startkleur naar de eindkleur terwijl de vorm op dezelfde plaats blijft.

Het voorbeeld gebruikt [create_color_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_color_effect/) om de vulling van drie rechthoeken van rood naar blauw te animeren. Alle drie starten ze tegelijk en lopen zes seconden.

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

Open `color-spaces.pptx` in PowerPoint en druk op **F5** om de diavoorstelling te starten. Observeer de vullingen halverwege de overgang. De RGB‑rechthoek gaat door donker paars, de klokwijze HSL‑rechthoek door groen, en de tegen‑klokwijze HSL‑rechthoek door fel magenta.

![Drie rechthoeken die van rood naar blauw veranderen in PowerPoint via respectievelijk donker paars, groen en magenta.](color-spaces.gif)

### **Filter**

Gebruik [create_filter_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_filter_effect/) om een veeg (wipe) te selecteren. [type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/type/), [subtype](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/subtype/), en [reveal](https://reference.aspose.com/slides/python-net/aspose.slides.animation/filtereffect/reveal/) geven het filter, de richting en of de vorm zichtbaar wordt of verdwijnt.

Dit voorbeeld configureert een twee‑seconden‑veeg die de vorm zichtbaar maakt met de subtype‑richting “right”. De filter‑instellingen horen bij de behavior binnen het effect, dus ze worden geconfigureerd nadat de oorspronkelijke bewerkingen van de preset zijn verwijderd.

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

### **Eigenschap**

Gebruik [create_property_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_property_effect/) om de doorzichtigheid (opacity) te animeren. [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/from_/), [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/to/), en [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/by/) zijn strings die geïnterpreteerd worden via [value_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/value_type/) en [calc_mode](https://reference.aspose.com/slides/python-net/aspose.slides.animation/propertyeffect/calc_mode/). Kies eindpunten of een relatieve verschuiving in plaats van alle drie ondoordacht in te stellen.

Hier is het geselecteerde attribuut “opacity”, en de numerieke strings vertegenwoordigen een wijziging van 25 % doorzichtigheid naar volledige doorzichtigheid. Lineaire interpolatie beschrijft een geleidelijke verandering tussen die waarden. Wanneer u dit voorbeeld aanpast voor een ander attribuut, kies dan een waardetype en eindwaarden die bij dat attribuut passen.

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

### **Instellen**

Gebruik [create_set_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_set_effect/) om zichtbaarheid toe te wijzen via [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/seteffect/to/). Een set‑behavior interpoleert niet tussen eindpunten.

Het voorbeeld selecteert het zichtbaarheid‑attribuut en kent de string `visible` toe wanneer de behavior wordt uitgevoerd. De rechthoek is al zichtbaar in deze minimale presentatie, dus de toewijzing veroorzaakt mogelijk geen duidelijke visuele wijziging op zichzelf. Zo’n bewerking is nuttig als onderdeel van een groter effect dat tevens bepaalt wanneer de vorm verborgen of zichtbaar wordt.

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

### **Opdracht**

Gebruik [create_command_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_command_effect/) en configureer [type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/type/), [command_string](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/command_string/), en [shape_target](https://reference.aspose.com/slides/python-net/aspose.slides.animation/commandeffect/shape_target/). Plaats een WAV‑opname met de naam `sample.wav` in de werkmap. Dit voorbeeld embedt die opname met [add_audio_frame_embedded](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_audio_frame_embedded/) en koppelt een afspeel‑opdracht aan het audiokader.

Het audiokader is zowel het doel van het effect als van de opdracht. Hierdoor wordt het afspeel‑verzoek gekoppeld aan de ingebedde opname; een opdracht‑string alleen geeft niet aan welk media‑object moet worden aangestuurd. Het effect wordt geconfigureerd om te starten bij een klik tijdens de diavoorstelling.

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

Opslaan legt de opdracht vast in `command.pptx`; het wordt niet automatisch afgespeeld. Afspelen vereist een diavoorstellingsspeler die de opdracht én het media‑doel ondersteunt.

## **Beheer de Gedragingen‑Collectie**

[BehaviorCollection](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/) ondersteunt [add](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/add/), [insert](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/insert/), [remove](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/remove/), en [remove_at](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/remove_at/). Dit voorbeeld opent `rotation.pptx`, voegt een schaal‑behavior toe, verplaatst deze vóór de rotatie, en verwijdert de rotatie. Verwijderen en opnieuw invoegen van hetzelfde object wijzigt de opgeslagen positie zonder een kopie te maken.

De reeks bewerkingen verandert de collectie van rotatie‑schaal naar schaal‑rotatie, daarna naar alleen schaal. Indexen verwijzen naar de huidige collectie, dus de verwijdering gebruikt de nieuwe index van de rotatie na het herschikken. De laatste enumeratie bevestigt welke behavior wordt opgeslagen.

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

De uitvoer is `ScaleEffect`: alleen de schaal‑behavior blijft over. De volgorde van de collectie plant op zich geen gedrag een na het andere in. Maak de collectie alleen leeg wanneer u alle bewerkingen vervangt.

## **Configureer Gedragingen‑Timing**

[Behavior.timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/timing/) exposeert [Timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/), onafhankelijk van [Effect.timing](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/timing/). Effect‑timing plant het omvattende effect; behavior‑timing beschrijft een bewerking binnen dat effect.

### **Duur, Vertraging, Herhaling en Versnelling Instellen**

Open `rotation.pptx` en stel [duration](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/duration/) en [trigger_delay_time](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/trigger_delay_time/) in seconden in, waarna u [repeat_count](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_count/) configureert. [accelerate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/accelerate/) en [decelerate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/decelerate/) zijn fracties van de duur; houd hun som ≤ 1.

Het invoerbestand is het bestand dat in het rotatie‑voorbeeld werd gemaakt, waarbij de eerste behavior een rotatie is. Dit voorbeeld wijzigt alleen de timing van die behavior; de hoek van 90 graden blijft behouden. Het scheiden van hoek en timing maakt het makkelijker het tempo aan te passen zonder de animatie opnieuw te bouwen.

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

De behavior gebruikt een duur van twee seconden, een vertraging van een halve seconde, en een herhaal‑aantal van 3. De eerste en laatste 20 % van de duur worden gebruikt voor versnelling en vertraging.

Andere herhaal‑opties omvatten [repeat_duration](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_duration/), [repeat_until_end_slide](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_until_end_slide/), en [repeat_until_next_click](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/repeat_until_next_click/); kies één beleid in plaats van ze allemaal tegelijk in te schakelen. [auto_reverse](https://reference.aspose.com/slides/python-net/aspose.slides.animation/timing/auto_reverse/) speelt de animatie achterwaarts af na de voorwaartse doorloop. Versnelling en vertraging gelden voor continue veranderingen, niet voor discrete toewijzingen of opdrachten.

## **Maak een Bewegingspad**

Gebruik [create_motion_effect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorfactory/create_motion_effect/) om beweging te creëren. De [from_](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/from_/), [to](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/to/), en [by](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/by/) beschrijven coördinaten of offsets gebaseerd op percentages. Voor een bewerkbare route maakt u een [MotionPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/) aan en wijst deze toe aan [MotionEffect.path](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/path/). [MotionPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/) slaat de pad‑opdrachten op.

[MotionCommandPathType](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncommandpathtype/) selecteert de operatie:

| Command | Points | Betekenis |
| --- | --- | --- |
| MOVE_TO | One | Stel de startpositie in. |
| LINE_TO | One | Beweeg langs een rechte segment naar het eindpunt. |
| CURVE_TO | Three | Volg een kubieke curve gedefinieerd door twee controle‑punten en een eindpunt. |
| CLOSE_LOOP | None | Keer terug naar de startpositie. |
| END | None | Beëindig het pad. |

[MotionPathPointsType](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpathpointstype/) beschrijft de eigenschappen van punt‑bewerking, zoals hoek‑ of vloeiende punten. Het vervangt niet het commandotype. Gebruik een curve‑punttype voor het curve‑voorbeeld hieronder, en een hoek‑punttype voor de rechte segmenten.

Padcoördinaten zijn genormaliseerd naar de dia‑afmetingen: een X‑verplaatsing van 0.25 staat voor een kwart van de dia‑breedte, niet 0.25 punten. Positieve Y loopt naar beneden. Absolute opdrachten geven posities in het pad‑coördinatensysteem; relatieve opdrachten geven offsets ten opzichte van de huidige positie. Dit staat los van [origin](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/origin/), dat het referentiekader van het pad selecteert, en [path_edit_mode](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioneffect/path_edit_mode/), dat bepaalt hoe het pad beweegt wanneer de vorm wordt verplaatst.

### **Maak een Recht Pad**

Maak een bewegings‑behavior met een startpunt, één rechte segment en een eind‑command. [MotionPath.add](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/add/) neemt het commandotype, de punten, het punt‑type en een relatieve‑coördinaat‑vlag.

Het start‑command stelt (0, 0) in, en de lijn eindigt op (0.25, 0), waardoor het pad een horizontale verplaatsing van een kwart van de dia‑breedte krijgt. Het eind‑command heeft geen coördinaten. Zodra het pad is toegewezen, koppelt het toevoegen van de bewegings‑behavior aan het effect dat pad aan de rechthoek.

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

`motion.pptx` bevat één bewegings‑behavior met drie pad‑commands. De volgende bewerkingsvoorbeelden gebruiken deze bekende structuur.

### **Vergelijk Absolute en Relatieve Coördinaten**

Deze twee pad‑objecten beschrijven dezelfde route. Het absolute command eindigt op (0.3, 0.1); het relatieve command voegt (0.1, 0.1) toe aan de huidige positie, (0.2, 0).

Beide paden starten op dezelfde positie. Voor de relatieve lijn telt u de X‑ en Y‑offsets op bij de huidige positie om het eindpunt te bepalen; voor de absolute lijn leest u het eindpunt direct. Het omwisselen van de vlag zonder de coördinaten te converteren zou een andere route opleveren.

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

Wijs een van de paden toe aan een bewegings‑behavior om deze in een presentatie te gebruiken. Het laatste Booleaanse argument selecteert relatieve coördinaten voor dat command.

<!-- visual-explanation:custom-animation:start -->
[![Equivalent routes start at .2,0 and end at .3,.1, using either an absolute endpoint or a relative .1,.1 offset.](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*Beide pad‑commands eindigen op (0.3, 0.1). Het absolute command specificeert dat eindpunt; het relatieve command voegt (0.1, 0.1) toe aan de huidige positie (0.2, 0). De diagrammen tonen pad‑coördinaataritmetiek, niet gemeten dia‑pixels.*
<!-- visual-explanation:custom-animation:end -->

### **Vervang een Lijn door een Curve**

Open `motion.pptx` en vervang het lijn‑command door een kubieke curve. Voorzie eerst de twee controle‑punten, gevolgd door het eindpunt.

De startpositie wordt geleverd door het voorgaande command. De eerste twee punten vormen de curve, terwijl het derde het eindpunt is; het zijn geen drie opeenvolgende bestemmingen. Het tegelijk bijwerken van commandotype, punt‑bewerkingstype en punt‑array houdt het segment consistent met de nieuwe geometrie.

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

Het pad in `curve.pptx` heeft nog steeds drie commands; het middelste command definieert nu een curve.

## **Inspecteer en Bewerk een Opgeslagen Pad**

Elke [MotionCmdPath](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/) exposeert [points](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/points/), [command_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/command_type/), [points_type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/points_type/), en [is_relative](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motioncmdpath/is_relative/). De volgende voorbeelden gebruiken het bekende drie‑command‑pad in `motion.pptx`. Voor willekeurige invoer, lokaliseer het beoogde effect en controleer commandtypes en punt‑aantallen vóór bewerking op index.

### **Lees Commands en Coördinaten**

Lees het pad zonder het te wijzigen. Eind‑ en close‑loop‑commands hebben geen punten, dus sta een `None` punt‑array toe.

De uitvoer koppelt elk command aan de relatieve‑coördinaat‑vlag voordat de punten worden opgelijst. Zo kunt u een eindpunt van een offset onderscheiden vóór het pad te wijzigen. Een curve zou drie punten tonen, terwijl de rechte lijn in dit bestand er slechts één toont.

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

De lijst bevat een startpunt, een absolute lijn die eindigt op (0.25, 0), en een eind‑command.

### **Wijzig een Eindpunt**

Open `motion.pptx` en vervang de punt‑array van de lijn om het eindpunt te verplaatsen.

In het invoerbestand is index 0 het start‑command en index 1 de lijn. Het vervangen van de enkele punt van de lijn wijzigt de bestemming zonder het commandtype, de timing of de positie in de collectie te veranderen. Omdat het command absolute coördinaten gebruikt, specificeert het nieuwe paar een positie in plaats van een toegevoegde offset.

```python
import aspose.pydrawing as draw
import aspose.slides as slides

with slides.Presentation("motion.pptx") as presentation:
    effect = presentation.slides[0].timeline.main_sequence[0]

    motion = effect.behaviors[0]
    motion.path[1].points = [draw.PointF(0.4, 0.1)]

    presentation.save("motion-endpoint.pptx", slides.export.SaveFormat.PPTX)
```

De lijn in `motion-endpoint.pptx` eindigt op (0.4, 0.1); het oorspronkelijke bestand blijft ongewijzigd.

### **Vervang een Segment**

Gebruik [insert](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/insert/) en [remove_at](https://reference.aspose.com/slides/python-net/aspose.slides.animation/motionpath/remove_at/) om de lijn in `motion.pptx` te vervangen. Inserting verschuift de oude lijn naar index 2.

Dit toont het vervangen van een command‑object in plaats van het bewerken van de bestaande coördinaten. Na invoegen bevat de collectie tijdelijk het start‑command, de nieuwe lijn, de oude lijn, en het eind‑command. Het verwijderen van index 2 verwijdert de oude lijn en laat de nieuwe route staan.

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

Het opgeslagen pad heeft nog steeds drie commands, met de nieuwe lijn die eindigt op (0.2, 0.1) en het eind‑command als laatste.

## **Wijzig en Verifieer een Bestaande Behavior**

Wanneer de index van de behavior onbekend is, selecteer deze op type. Dit voorbeeld opent `rotation.pptx`, vindt de [RotationEffect](https://reference.aspose.com/slides/python-net/aspose.slides.animation/rotationeffect/), wijzigt de hoek, en controleert de opgeslagen waarde na het opnieuw openen.

De type‑controle laat de lus gedragsspecificaties die geen rotaties zijn overslaan. De tweede load leest het opgeslagen bestand in een afzonderlijk presentatie‑object, zodat de vergelijking de persistente data controleert in plaats van de nog in het geheugen aanwezige waarde. Dit voorbeeld gaat nog steeds uit van het bekende effect als eerste in de hoofd‑sequence; selecteren op type vindt niet per se het juiste effect in een willekeurige presentatie.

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

De uitvoer is `Rotation preserved: True`. Pas hetzelfde type‑checkpatroon toe op andere behaviors. Voor een volledige behoud‑check, vergelijk de doelvorm, het effect, de behavior‑types en volgorde, timing, en pad‑commands. Gebruik een numerieke tolerantie voor floating‑point‑waarden. Voor een presentatie met een onbekende animatiestructuur, zie [Read Shape Animations](/slides/nl/python-net/shape-animation/#read-shape-animations) voor traversie van hoofd‑ en interactieve sequences.

## **Behavior‑Volgorde, Presets en Afspelen**

De volgorde in [BehaviorCollection](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behaviorcollection/) is de opgeslagen volgorde van de bewerkingen van een effect. Het is geen afspeellijst waarin elk gedrag automatisch wacht op het voorgaande. Timing en het omvattende effect bepalen de planning. Behaviors kunnen overlappen, en bewerkingen op dezelfde eigenschap kunnen interageren via [additive](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/additive/) en [accumulate](https://reference.aspose.com/slides/python-net/aspose.slides.animation/behavior/accumulate/). Gebruik geen herschikking van de collectie alleen om “verplaatsen, dan roteren” te plannen; gebruik expliciete timing of gescheiden effecten zoals beschreven in [Vormanimatie](/slides/nl/python-net/shape-animation/).

Het [type](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/type/) en [subtype](https://reference.aspose.com/slides/python-net/aspose.slides.animation/effect/subtype/) van het effect beschrijven de preset. Ze vormen geen volledige beschrijving van een bewerkte behavior‑boom. Kies de preset en het subtype vóór het aanpassen van behaviors: het wijzigen van de preset kan de collectie opnieuw opbouwen en uw aangepaste bewerkingen verwijderen. Bijvoorbeeld, het wijzigen van een aangepaste Spin‑effect naar Fade kan de rotatie‑behavior vervangen door set‑ en filter‑behaviors. Inspecteer de collectie opnieuw na het wijzigen van een preset of subtype. Het leegmaken van preset‑behaviors kan ook zichtbaarheid‑ of initialisatie‑bewerkingen verwijderen die de preset nodig heeft. De voorbeelden gebruiken bewust zichtbare vormen en vervangen de behaviors; ze reconstrueren niet elke preset‑implementatie.

## **Formaat‑Compatibiliteit**

Een bewaarde behavior‑boom garandeert geen identieke weergave in iedere viewer of export‑renderer. Controleer de opgeslagen data en de gerenderde output afzonderlijk.

| Formaat of output | Wat te verifiëren |
| --- | --- |
| PPTX | Gebruik als primair formaat voor deze voorbeelden. Open opnieuw om de bewerkbare behavior‑boom te verifiëren, en controleer daarna de weergave in de beoogde PowerPoint‑versie. |
| PPT | De legacy‑binaire representatie kan afwijken van PPTX. Test een aparte opslaan‑en‑heropen‑cyclus en afspelen; trek geen conclusie over ondersteuning van elke aangepaste combinatie op basis van een succesvolle PPTX‑output. |
| PDF, PNG, JPEG en andere statische dia‑afbeeldingen | Bevatten een statische weergave van de dia, geen afspeelbare behavior‑tijdlijn of gegarandeerd eind‑animatie‑frame. |
| [HTML5](/slides/nl/python-net/export-to-html5/) | Kan ondersteunde animaties afspelen wanneer vormanimatie is ingeschakeld in de exportopties. Test aangepaste combinaties in de browser. |
| [Animated GIF](/slides/nl/python-net/convert-powerpoint-to-animated-gif/) | Slaat gerenderde frames op, geen bewerkbare behaviors of klik‑geactiveerde interactie. Controleer de daadwerkelijk gerenderde beweging. |
| [Video](/slides/nl/python-net/convert-powerpoint-to-video/) | Render animatief‑frames en codeer ze als video. Ondersteuning is beperkt tot de renderer’s [supported animations and effects](/slides/nl/python-net/convert-powerpoint-to-video/#supported-animations-and-effects); opdrachten en interactieve gebeurtenissen worden geen bewerkbare tijdlijn. |

## **FAQ**

**Waarom bevat mijn effect al behaviors voordat ik er een toevoeg?**

Het aanmaken van een vooraf gedefinieerd effect kan de onderliggende bewerkingen genereren. Inspecteer ze voordat u beslist of u de preset uitbreidt of de behaviors vervangt.

**Zorgt het verplaatsen van een behavior naar het begin ervoor dat deze eerst wordt afgespeeld?**

Niet per se. De volgorde in de collectie is geen vervanging voor timing. Controleer vertragingen, duur, en interacties tussen bewerkingen op dezelfde eigenschap.

**Waarom heeft een eind‑command geen punten?**

Het markeert het einde van het pad en heeft geen coördinaten nodig. Let op een `None` punt‑array bij het inspecteren van een pad dat uit een bestand is gelezen.

**Is een geslaagde round‑trip voldoende om afspelen te bevestigen?**

Nee. Het heropenen bevestigt alleen het behoud van de gecontroleerde eigenschappen. Test de diavoorstellingsspeler of geanimeerde export apart om het visuele gedrag te bevestigen.