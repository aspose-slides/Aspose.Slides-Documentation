---
title: Aanmaken en wijzigen van aangepaste animatiegedragingen in .NET
linktitle: Aangepaste animatie
type: docs
weight: 151
url: /nl/net/custom-animation/
keywords:
- aangepaste animatie
- animatiegedrag
- bewegingspad
- PowerPoint
- presentatie
- .NET
- C#
- Aspose.Slides
description: "Aanmaken, inspecteren en wijzigen van aangepaste animatiegedragingen en bewerkbare bewegingspaden in PowerPoint-presentaties met Aspose.Slides voor .NET."
---
## **Overzicht**

Aangepaste animatiegedragingen laten u individuele bewerkingen binnen een animatie‑effect beheersen, zoals het wijzigen van een kleur, het roteren van een vorm of het volgen van een bewerkbaar bewegingspad. Deze gids laat zien hoe u gedragingen maakt en combineert, hun timing configureert, bestaande animaties inspecteert en wijzigt, en verifieert dat hun eigenschappen bewaard blijven bij het opslaan en opnieuw openen van een presentatie.

Voor vooraf gedefinieerde effecten en klik‑triggers, zie [Vormanimatie](/slides/nl/net/shape-animation/).

## **Begrijp het animatiemodel**

Een animatie is georganiseerd als **Timeline → Sequence → Effect → Behaviors**:

- De dia's [Timeline](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/timeline/) bevat de hoofd‑sequentie en interactieve sequenties.  
- Een [ISequence](https://reference.aspose.com/slides/net/aspose.slides.animation/isequence/) bevat effecten, die eventueel verschillende vormen targeten.  
- Een [IEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/) identificeert een doelvorm, preset, subtype en effect‑timing.  
- [IEffect.Behaviors](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/behaviors/) bevat de bewerkingen die het effect implementeren: kleur wijzigen, verplaatsen, roteren, een eigenschap instellen, enzovoort.

## **Maak individuele gedragingen**

Roep [ISequence.AddEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/isequence/addeffect/) aan om een effect te maken en toegang te krijgen tot de [Behaviors](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/behaviors/)‑verzameling. Een preset kan deze verzameling automatisch vullen. Bewaar de bewerkingen wanneer u het preset uitbreidt, of gebruik [Clear](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/clear/) wanneer u ze bewust vervangt.

[IBehaviorFactory](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/) maakt de acht getoonde gedragstypen. Beweging wordt behandeld in [Build a Motion Path](#build-a-motion-path). Elk creatie‑voorbeeld is een volledig programma; latere bewerkingsvoorbeelden vermelden welk uitvoerbestand ze gebruiken.

### **Rotatie**

Gebruik [CreateRotationEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createrotationeffect/) om een rotatie te maken. [By](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/by/) specificeert een relatieve hoek in graden; [From](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/from/) en [To](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/to/) geven de eindpunten.

Het voorbeeld start met een Spin‑effect, vervangt de preset‑bewerkingen door één roterende gedrag en stelt die bewerking in op een duur van twee seconden. Een relatieve hoek van 90 graden vertegenwoordigt een kwartslag vanaf de beginnende oriëntatie van de vorm, dus een expliciete beginnende hoek is niet nodig.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Spin, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var rotation = factory.CreateRotationEffect();
rotation.By = 90f;
rotation.Timing.Duration = 2f;

effect.Behaviors.Add(rotation);

presentation.Save("rotation.pptx", SaveFormat.Pptx);
```

`rotation.pptx` bevat één vorm en één roterende gedrag. De collectie, timing en rotatie‑bewerkingsvoorbeelden hieronder gebruiken dit bestand.

### **Schalen**

Gebruik [CreateScaleEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createscaleeffect/) met X/Y‑percentages: [From](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/from/) en [To](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/to/) beschrijven de begin‑ en eindgrootte, terwijl [By](https://reference.aspose.com/slides/net/aspose.slides.animation/iscaleeffect/by/) een relatieve wijziging beschrijft. Hier betekent 100 de oorspronkelijke grootte.

Het voorbeeld vergroot beide dimensies van 100 % naar 125 % over twee seconden. Gelijke horizontale en verticale percentages behouden de verhoudingen van de vorm; verschillende percentages zouden één dimensie meer rekken dan de andere.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.GrowShrink, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var scale = factory.CreateScaleEffect();
scale.From = new PointF(100, 100);
scale.To = new PointF(125, 125);
scale.Timing.Duration = 2f;

effect.Behaviors.Add(scale);

presentation.Save("scale.pptx", SaveFormat.Pptx);
```

### **Kleur**

Kies hoe PowerPoint interpoleert tussen de [From](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/from/) en [To](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/to/) vulkleuren met [IColorEffect.ColorSpace](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/colorspace/). [ColorSpace.RGB](https://reference.aspose.com/slides/net/aspose.slides.animation/colorspace/) interpoleert de rode, groene en blauwe kanalen. HSL gebruikt tint, verzadiging en lichtheid. Voor HSL selecteert [IColorEffect.Direction](https://reference.aspose.com/slides/net/aspose.slides.animation/icoloreffect/direction/) het [clockwise or counterclockwise](https://reference.aspose.com/slides/net/aspose.slides.animation/colordirection/) pad rond het tintwiel. Beide richtingen spelen van de startkleur naar de eindkleur terwijl de vorm op dezelfde plaats blijft.

Het voorbeeld gebruikt [CreateColorEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createcoloreffect/) om de vulling van drie rechthoeken te animeren van rood naar blauw. Alle drie starten tegelijk en duren zes seconden.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

IBehaviorFactory factory = new BehaviorFactory();

var settings = new[]
{
    ("RGB", ColorSpace.RGB, ColorDirection.Clockwise),
    ("HSL clockwise", ColorSpace.HSL, ColorDirection.Clockwise),
    ("HSL counterclockwise", ColorSpace.HSL, ColorDirection.CounterClockwise)
};

int x = 30;
foreach (var (label, space, direction) in settings)
{
    var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, x, 190, 210, 120);
    shape.AddTextFrame(label);
    shape.FillFormat.FillType = FillType.Solid;
    shape.FillFormat.SolidFillColor.Color = Color.Red;

    var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.ChangeFillColor, EffectSubtype.None, EffectTriggerType.WithPrevious);
    effect.Behaviors.Clear();

    var color = factory.CreateColorEffect();
    color.Properties.Add(BehaviorProperty.FillColor);
    color.From.Color = Color.Red;
    color.To.Color = Color.Blue;
    color.ColorSpace = space;
    color.Direction = direction;
    color.Timing.Duration = 6f;
    effect.Behaviors.Add(color);
    
    x += 225;
}

presentation.Save("color-spaces.pptx", SaveFormat.Pptx);
```

Open `color-spaces.pptx` in PowerPoint en druk op **F5** om de diavoorstelling te starten. Let op de vullingen halverwege de overgang. De RGB‑rechthoek gaat door donkerpaars, de klokwijs HSL‑rechthoek door groen, en de tegen‑de‑klok HSL‑rechthoek door fel magenta.

![Drie rechthoeken die van rood naar blauw veranderen in PowerPoint via respectievelijk donkerpaars, groen en magenta.](color-spaces.gif)

### **Filter**

Gebruik [CreateFilterEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createfiltereffect/) om een veeg te selecteren. [Type](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/type/), [Subtype](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/subtype/), en [Reveal](https://reference.aspose.com/slides/net/aspose.slides.animation/ifiltereffect/reveal/) geven respectievelijk het filter, de richting en of de vorm wordt onthuld of verborgen op.

Dit voorbeeld configureert een twee‑seconden veeg die de vorm onthult met het subtype “right‑direction”. De filterinstellingen behoren tot het gedrag binnen het effect, dus ze worden geconfigureerd nadat de oorspronkelijke bewerkingen van het preset zijn verwijderd.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Wipe, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var filter = factory.CreateFilterEffect();
filter.Type = FilterEffectType.Wipe;
filter.Subtype = FilterEffectSubtype.Right;
filter.Reveal = FilterEffectRevealType.In;
filter.Timing.Duration = 2f;

effect.Behaviors.Add(filter);

presentation.Save("filter.pptx", SaveFormat.Pptx);
```

### **Eigenschap**

Gebruik [CreatePropertyEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createpropertyeffect/) om de opacity te animeren. [From](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/from/), [To](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/to/), en [By](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/by/) zijn strings die worden geïnterpreteerd met [ValueType](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/valuetype/) en [CalcMode](https://reference.aspose.com/slides/net/aspose.slides.animation/ipropertyeffect/calcmode/). Kies eindpunten of een relatieve offset in plaats van alle drie ondoordacht in te stellen.

Hier is het geselecteerde attribuut opacity, en de numerieke strings vertegenwoordigen een wijziging van 25 % opacity naar volledige opacity. Lineaire interpolatie beschrijft een geleidelijke wijziging tussen die waarden. Bij het aanpassen van dit voorbeeld naar een ander attribuut, kies een value‑type en eindwaarden die passen bij dat attribuut.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Fade, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var property = factory.CreatePropertyEffect();
property.Properties.Add(BehaviorProperty.StyleOpacity);
property.ValueType = PropertyValueType.Number;
property.CalcMode = PropertyCalcModeType.Linear;
property.From = "0.25";
property.To = "1";
property.Timing.Duration = 2f;

effect.Behaviors.Add(property);

presentation.Save("property.pptx", SaveFormat.Pptx);
```

### **Set**

Gebruik [CreateSetEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createseteffect/) om zichtbaarheid toe te wijzen via [To](https://reference.aspose.com/slides/net/aspose.slides.animation/iseteffect/to/). Een set‑gedrag interpoleert niet tussen eindpunten.

Het voorbeeld selecteert het zichtbaarheidsattribuut en kent de string `visible` toe wanneer het gedrag wordt uitgevoerd. De rechthoek is al zichtbaar in deze minimale presentatie, dus de toewijzing zal mogelijk geen duidelijke visuele verandering opleveren. Zo’n bewerking is nuttig als onderdeel van een groter effect dat ook regelt wanneer de vorm verborgen of zichtbaar wordt.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.Appear, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var set = factory.CreateSetEffect();
set.Properties.Add(BehaviorProperty.StyleVisibility);
set.To = "visible";

effect.Behaviors.Add(set);

presentation.Save("set.pptx", SaveFormat.Pptx);
```

### **Command**

Gebruik [CreateCommandEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createcommandeffect/) en configureer [Type](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/type/), [CommandString](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/commandstring/), en [ShapeTarget](https://reference.aspose.com/slides/net/aspose.slides.animation/icommandeffect/shapetarget/). Plaats een WAV‑opname genaamd `sample.wav` in de werkmap. Dit voorbeeld embedt deze met [AddAudioFrameEmbedded](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addaudioframeembedded/) en koppelt een afspeel‑command aan het audio‑frame.

Het audio‑frame is zowel het doel van het effect als het doel van het command. Dit verbindt het afspeelverzoek met de ingebedde opname; een command‑string alleen identificeert niet welk media‑object moet worden aangestuurd. Het effect is geconfigureerd om te starten bij een klik tijdens de diavoorstelling.

```csharp
using System.IO;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

using var audioStream = File.OpenRead("sample.wav");
var audioFrame = slide.Shapes.AddAudioFrameEmbedded(100, 100, 40, 40, audioStream);

var effect = slide.Timeline.MainSequence.AddEffect(audioFrame, EffectType.MediaPlay, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var command = factory.CreateCommandEffect();
command.Type = CommandEffectType.Call;
command.CommandString = "play";
command.ShapeTarget = audioFrame;

effect.Behaviors.Add(command);

presentation.Save("command.pptx", SaveFormat.Pptx);
```

Opslaan legt het command vast in `command.pptx`; het speelt de opname niet af. Afspelen vereist een diavoorstelling‑speler die zowel het command als het mediadoel ondersteunt.

## **Beheer de gedragssamling**

[IBehaviorCollection](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/) ondersteunt [Add](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/add/), [Insert](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/insert/), [Remove](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/remove/), en [RemoveAt](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/removeat/). Dit voorbeeld opent `rotation.pptx`, voegt schalen toe, verplaatst het vóór rotatie, en verwijdert de rotatie. Verwijderen en opnieuw invoegen van hetzelfde object wijzigt de opgeslagen positie zonder een kopie te maken.

De reeks bewerkingen verandert de collectie van rotatie‑schalen naar schaal‑rotatie, daarna naar alleen schaal. Indexen verwijzen naar de huidige collectie, dus het verwijderen gebruikt de nieuwe index van de rotatie na het herschikken. De uiteindelijke enumeratie bevestigt welk gedrag wordt bewaard.

```csharp
using System;
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("rotation.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var behaviors = effect.Behaviors;

IBehaviorFactory factory = new BehaviorFactory();
var scale = factory.CreateScaleEffect();
scale.To = new PointF(125, 125);
scale.Timing.Duration = 2f;

behaviors.Add(scale);

behaviors.Remove(scale);
behaviors.Insert(0, scale);
behaviors.RemoveAt(1);

foreach (var behavior in behaviors)
    Console.WriteLine(behavior.GetType().Name);

presentation.Save("collection-edited.pptx", SaveFormat.Pptx);
```

De output is `ScaleEffect`: alleen schalen blijft over. De volgorde van de collectie bepaalt op zichzelf niet dat gedragingen één na de ander worden uitgevoerd. Wis de collectie alleen wanneer u alle bewerkingen vervangt.

## **Configureer gedragstiming**

[IBehavior.Timing](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/timing/) exposeert [ITiming](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/), onafhankelijk van [IEffect.Timing](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/timing/). Effect‑timing plant het omvattende effect; gedragstiming beschrijft een bewerking binnen dat effect.

### **Stel duur, vertraging, herhaling en versnelling in**

Open `rotation.pptx` en stel [Duration](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/duration/) en [TriggerDelayTime](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/triggerdelaytime/) in seconden in, stel vervolgens [RepeatCount](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatcount/) in. [Accelerate](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/accelerate/) en [Decelerate](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/decelerate/) zijn fracties van de duur; houd hun som ≤ 1.

Het invoerbestand is het bestand dat in het rotatie‑voorbeeld is aangemaakt, waarbij de eerste gedrag bekend is als een rotatie. Dit voorbeeld wijzigt alleen de timing van dat gedrag; de hoek van 90 grad blijft ongewijzigd. Het apart houden van hoek en timing maakt het makkelijker het tempo aan te passen zonder de animatie opnieuw te bouwen.

```csharp
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("rotation.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];

var rotation = (IRotationEffect)effect.Behaviors[0];
rotation.Timing.Duration = 2f;
rotation.Timing.TriggerDelayTime = 0.5f;
rotation.Timing.RepeatCount = 3f;
rotation.Timing.Accelerate = 0.2f;
rotation.Timing.Decelerate = 0.2f;

presentation.Save("timing.pptx", SaveFormat.Pptx);
```

Het gedrag gebruikt een duur van twee seconden, een vertraging van een halve seconde, en een herhalingsaantal van 3. De eerste en laatste 20 % van de duur worden gebruikt voor versnelling en vertraging.

Andere herhaal‑policy’s omvatten [RepeatDuration](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatduration/), [RepeatUntilEndSlide](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatuntilendslide/), en [RepeatUntilNextClick](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/repeatuntilnextclick/); kies één policy in plaats van ze allemaal tegelijk in te schakelen. [AutoReverse](https://reference.aspose.com/slides/net/aspose.slides.animation/itiming/autoreverse/) speelt de animatie achterwaarts af na de voorwaartse doorgang. Versnelling en vertraging gelden voor continue veranderingen, niet voor discrete toewijzingen of commando’s.

## **Bouw een bewegingspad**

Gebruik [CreateMotionEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorfactory/createmotioneffect/) om beweging te maken. Zijn [From](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/from/), [To](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/to/), en [By](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/by/) beschrijven procent‑gebaseerde coördinaten of offsets. Voor een bewerkbare route, maak een [MotionPath](https://reference.aspose.com/slides/net/aspose.slides.animation/motionpath/) aan en wijs die toe aan [IMotionEffect.Path](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/path/). [IMotionPath](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/) slaat de pad‑commando’s op.

[MotionCommandPathType](https://reference.aspose.com/slides/net/aspose.slides.animation/motioncommandpathtype/) selecteert de bewerking:

| Command | Points | Meaning |
| --- | --- | --- |
| MoveTo | One | Stel de startpositie in. |
| LineTo | One | Verplaats langs een rechte segment naar het eindpunt. |
| CurveTo | Three | Volg een kubieke kromme gedefinieerd door twee controlepunten en een eindpunt. |
| CloseLoop | None | Keer terug naar de startpositie. |
| End | None | Beëindig het pad. |

[MotionPathPointsType](https://reference.aspose.com/slides/net/aspose.slides.animation/motionpathpointstype/) beschrijft eigenschappen van puntbewerking, zoals hoek‑ of gladde punten. Het vervangt niet het commandtype. Gebruik een curve‑punttype voor het curve‑voorbeeld hieronder, en een hoek‑punttype voor de rechte segmenten.

Pad‑coördinaten worden genormaliseerd naar dia‑afmetingen: een X‑verplaatsing van 0,25 staat voor een kwart van de dia‑breedte, niet 0,25 punten. Positieve Y loopt naar beneden. Absolute commando’s specificeren posities in het pad‑coördinatensysteem; relatieve commando’s specificeren offsets ten opzichte van de huidige positie. Dit staat los van [Origin](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/origin/), dat het referentiekader van het pad kiest, en [PathEditMode](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioneffect/patheditmode/), dat bepaalt hoe het pad beweegt wanneer de vorm wordt verplaatst.

### **Maak een recht pad**

Maak een bewegingsgedrag met een startpunt, één recht segment, en een eind‑command. [IMotionPath.Add](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/add/) neemt het commandtype, de punten, het punttype en een relatieve‑coördinaat‑vlag.

Het start‑command legt (0, 0) vast, en de lijn eindigt op (0.25, 0), waardoor de route een horizontale verplaatsing van een kwart van de dia‑breedte krijgt. Het eind‑command heeft geen coördinaten. Zodra het pad is toegewezen, koppelt het toevoegen van het bewegingsgedrag aan het effect die route aan de rechthoek.

```csharp
using System;
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 100, 100, 160, 80);

var effect = slide.Timeline.MainSequence.AddEffect(shape, EffectType.PathRight, EffectSubtype.None, EffectTriggerType.OnClick);
effect.Behaviors.Clear();

IBehaviorFactory factory = new BehaviorFactory();
var motion = factory.CreateMotionEffect();
motion.Origin = MotionOriginType.Layout;
motion.Timing.Duration = 2f;

var path = new MotionPath();
path.Add(MotionCommandPathType.MoveTo, new[] { new PointF(0, 0) }, MotionPathPointsType.Auto, false);
path.Add(MotionCommandPathType.LineTo, new[] { new PointF(0.25f, 0) }, MotionPathPointsType.Corner, false);
path.Add(MotionCommandPathType.End, Array.Empty<PointF>(), MotionPathPointsType.None, false);

motion.Path = path;
effect.Behaviors.Add(motion);

presentation.Save("motion.pptx", SaveFormat.Pptx);
```

`motion.pptx` bevat één bewegingsgedrag met drie pad‑commando’s. De volgende bewerkingsvoorbeelden gebruiken deze bekende structuur.

### **Vergelijk absolute en relatieve coördinaten**

Deze twee pad‑objecten beschrijven dezelfde route. Het absolute command eindigt op (0.3, 0.1); het relatieve command voegt (0.1, 0.1) toe aan de huidige positie, (0.2, 0).

Beide paden starten op dezelfde positie. Voor de relatieve lijn voeg je de X‑ en Y‑offsets toe aan de huidige positie om het eindpunt te verkrijgen; voor de absolute lijn lees je het eindpunt direct. Het wisselen van de vlag zonder de coördinaten om te zetten, zou een andere route beschrijven.

```csharp
using System.Drawing;
using Aspose.Slides.Animation;

var absolutePath = new MotionPath();
absolutePath.Add(MotionCommandPathType.MoveTo, new[] { new PointF(0.2f, 0) }, MotionPathPointsType.Auto, false);
absolutePath.Add(MotionCommandPathType.LineTo, new[] { new PointF(0.3f, 0.1f) }, MotionPathPointsType.Corner, false);

var relativePath = new MotionPath();
relativePath.Add(MotionCommandPathType.MoveTo, new[] { new PointF(0.2f, 0) }, MotionPathPointsType.Auto, false);
relativePath.Add(MotionCommandPathType.LineTo, new[] { new PointF(0.1f, 0.1f) }, MotionPathPointsType.Corner, true);
```

Wijs een van beide paden toe aan een bewegingsgedrag om het in een presentatie te gebruiken. Het laatste Boolean‑argument selecteert relatieve coördinaten voor dat command.


<!-- visual-explanation:custom-animation:start -->
[![Gelijke routes starten bij .2,0 en eindigen bij .3,.1, gebruikmakend van een absoluut eindpunt of een relatieve .1,.1 offset.](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*Beide pad‑commando’s eindigen op (0.3, 0.1). Het absolute command specificeert dat eindpunt; het relatieve command voegt (0.1, 0.1) toe aan de huidige positie (0.2, 0). De diagrammen tonen pad‑coördinaatarithmetiek, niet gemeten dia‑pixels.*
<!-- visual-explanation:custom-animation:end -->

### **Vervang een lijn door een curve**

Open `motion.pptx` en vervang het lijn‑command door een kubieke curve. Geef eerst de twee controlepunten op, gevolgd door het eindpunt.

De startpositie wordt geleverd door het voorgaande command. De eerste twee punten vormen de curve, terwijl het derde punt de bestemming is; het zijn geen drie opeenvolgende bestemmingen. Het tegelijk bijwerken van commandtype, punt‑bewerkingstype en punt‑array houdt het segment consistent met de nieuwe geometrie.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var motion = (IMotionEffect)effect.Behaviors[0];

var path = motion.Path;
path[1].CommandType = MotionCommandPathType.CurveTo;
path[1].PointsType = MotionPathPointsType.CurveSmooth;
path[1].Points = new[] { new PointF(0.1f, 0), new PointF(0.2f, 0.1f), new PointF(0.3f, 0.1f) };

presentation.Save("curve.pptx", SaveFormat.Pptx);
```

Het pad in `curve.pptx` heeft nog steeds drie commando’s; het middelste command definieert nu een curve.

## **Inspecteer en bewerk een opgeslagen pad**

Elke [IMotionCmdPath](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/) exposeert [Points](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/points/), [CommandType](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/commandtype/), [PointsType](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/pointstype/), en [IsRelative](https://reference.aspose.com/slides/net/aspose.slides.animation/imotioncmdpath/isrelative/). De volgende voorbeelden gebruiken het bekende drie‑command pad in `motion.pptx`. Voor willekeurige invoer, zoek het bedoelde effect en controleer command‑types en punt‑aantallen vóór bewerking op index.

### **Lees commando’s en coördinaten**

Lees het pad zonder het te wijzigen. Eind‑ en close‑loop‑commando’s hebben geen punten nodig, dus sta een null‑punt‑array toe.

De output koppelt elk command aan de relatieve‑coördinaat‑vlag voordat de punten worden opgesomd. Dit laat u een eindpunt onderscheiden van een offset vóór het aanpassen van het pad. Een curve zou drie punten opsommen, terwijl de rechte lijn in dit bestand er slechts één heeft.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Animation;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var motion = (IMotionEffect)effect.Behaviors[0];

var path = motion.Path;
foreach (var segment in path)
{
    Console.WriteLine($"{segment.CommandType}, relative: {segment.IsRelative}");
    if (segment.Points != null)
        foreach (var point in segment.Points)
            Console.WriteLine($"X={point.X}, Y={point.Y}");
}
```

De opsomming bevat een startpunt, een absolute lijn die eindigt op (0.25, 0), en een eind‑command.

### **Wijzig een eindpunt**

Open `motion.pptx` en vervang de punt‑array van de lijn om het eindpunt te verplaatsen.

In het invoerbestand is index 0 het start‑command en index 1 de lijn. Het vervangen van de enkele punt van de lijn wijzigt de bestemming zonder het commandtype, de timing of de positie in de collectie te wijzigen. Omdat het command absolute coördinaten gebruikt, specificeert het nieuwe paar een positie in plaats van een toegevoegde offset.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];

var motion = (IMotionEffect)effect.Behaviors[0];
motion.Path[1].Points = new[] { new PointF(0.4f, 0.1f) };

presentation.Save("motion-endpoint.pptx", SaveFormat.Pptx);
```

De lijn in `motion-endpoint.pptx` eindigt op (0.4, 0.1); het originele bestand blijft ongewijzigd.

### **Vervang een segment**

Gebruik [Insert](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/insert/) en [RemoveAt](https://reference.aspose.com/slides/net/aspose.slides.animation/imotionpath/removeat/) om de lijn in `motion.pptx` te vervangen. Invoegen verschuift de oude lijn naar index 2.

Dit toont het vervangen van een command‑object in plaats van het bewerken van de bestaande coördinaten. Na invoegen bevat de collectie tijdelijk het start‑command, de nieuwe lijn, de oude lijn, en het eind‑command. Het verwijderen van index 2 verwijdert de oude lijn en laat de nieuwe route bestaan.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("motion.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];
var motion = (IMotionEffect)effect.Behaviors[0];

var path = motion.Path;
path.Insert(1, MotionCommandPathType.LineTo, new[] { new PointF(0.2f, 0.1f) }, MotionPathPointsType.Corner, false);
path.RemoveAt(2);

presentation.Save("motion-edited.pptx", SaveFormat.Pptx);
```

Het opgeslagen pad heeft nog steeds drie commando’s, met de nieuwe lijn die eindigt op (0.2, 0.1) en het eind‑command als laatste.

## **Wijzig en verifieer een bestaand gedrag**

Wanneer de index van het gedrag onbekend is, selecteer het op type. Dit voorbeeld opent `rotation.pptx`, vindt de [IRotationEffect](https://reference.aspose.com/slides/net/aspose.slides.animation/irotationeffect/), wijzigt de hoek, en controleert de opgeslagen waarde na opnieuw openen.

De type‑controle laat de lus gedrag dat geen rotaties zijn overslaan. De tweede load leest het opgeslagen bestand in een apart presentatie‑object, zodat de vergelijking de gepersistente data controleert in plaats van de waarde die nog in het geheugen zit. Dit voorbeeld gaat er nog steeds van uit dat het bekende effect eerste in de hoofd‑sequentie staat; selecteren op type vindt niet per se het juiste effect in een willekeurige presentatie.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Animation;
using Aspose.Slides.Export;

using var presentation = new Presentation("rotation.pptx");
var effect = presentation.Slides[0].Timeline.MainSequence[0];

foreach (var behavior in effect.Behaviors)
{
    if (behavior is IRotationEffect rotation)
        rotation.By = 180f;
}

presentation.Save("rotation-edited.pptx", SaveFormat.Pptx);

using var reopened = new Presentation("rotation-edited.pptx");
var savedEffect = reopened.Slides[0].Timeline.MainSequence[0];

foreach (var behavior in savedEffect.Behaviors)
{
    if (behavior is IRotationEffect rotation)
        Console.WriteLine($"Rotation preserved: {Math.Abs(rotation.By - 180f) < 0.001f}");
}
```

De output is `Rotation preserved: True`. Pas hetzelfde type‑check‑patroon toe op andere gedragingen. Voor een volledige bewaar‑controle, vergelijk de doelvorm, het effect, gedragstypen en volgorde, timing, en pad‑commando’s. Gebruik een numerieke tolerantie voor floating‑point waarden. Voor een presentatie met een onbekende animatie‑structuur, zie [Read Shape Animations](/slides/nl/net/shape-animation/#read-shape-animations) voor het doorlopen van hoofd‑ en interactieve sequenties.

## **Gedragvolgorde, presets en weergave**

De volgorde in [IBehaviorCollection](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehaviorcollection/) is de opgeslagen volgorde van de bewerkingen van een effect. Het is geen afspeellijst waarbij elk gedrag automatisch wacht op het voorgaande. Timing en het omvattende effect bepalen de planning. Gedragingen kunnen overlappen, en bewerkingen op dezelfde eigenschap kunnen interageren via [Additive](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/additive/) en [Accumulate](https://reference.aspose.com/slides/net/aspose.slides.animation/ibehavior/accumulate/). Gebruik geen herschikking van de collectie alleen om “verplaats, dan roteer” te plannen; gebruik expliciete timing of aparte effecten zoals beschreven in [Vormanimatie](/slides/nl/net/shape-animation/).

Het [Type](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/type/) en [Subtype](https://reference.aspose.com/slides/net/aspose.slides.animation/ieffect/subtype/) van het effect beschrijven het preset. Ze vormen geen volledige beschrijving van een bewerkt gedrag‑boom. Kies het preset en subtype voordat u gedragingen personaliseert: het wijzigen van het preset kan de collectie opnieuw opbouwen en uw aangepaste bewerkingen weggooien. Bijvoorbeeld, het wijzigen van een aangepaste Spin‑effect naar Fade kan het roterende gedrag vervangen door set‑ en filter‑gedragingen. Inspecteer de collectie opnieuw na het wijzigen van een preset of subtype. Het wissen van preset‑gedragingen kan ook zichtbaarheid‑ of initialisatie‑operaties verwijderen die het preset nodig heeft. De voorbeelden gebruiken opzettelijk zichtbare vormen en vervangen de gedragingen; ze reconstrueren niet elke preset‑implementatie.

## **Formaatcompatibiliteit**

Een bewaarde gedrag‑boom garandeert geen identieke weergave in elke viewer of export‑renderer. Controleer de opgeslagen data en de gerenderde output afzonderlijk.

| Formaat of output | Wat te verifiëren |
| --- | --- |
| PPTX | Gebruik als primair formaat voor deze voorbeelden. Open opnieuw om de bewerkbare gedrag‑boom te verifiëren, controleer daarna de weergave in de beoogde PowerPoint‑versie. |
| PPT | Legacy‑binaire representatie kan afwijken van PPTX. Test een aparte opslaan‑en‑heropen‑cyclus en weergave; concludeer niet dat elke aangepaste combinatie werkt op basis van een geslaagde PPTX‑output. |
| PDF, PNG, JPEG en andere statische dia‑afbeeldingen | Bevatten een statische weergave van de dia, geen afspeelbare gedrag‑tijdlijn of gegarandeerd eindframe van de animatie. |
| [HTML5](/slides/nl/net/export-to-html5/) | Kan ondersteunde animaties afspelen wanneer vormanimatie is ingeschakeld in de export‑opties. Test aangepaste combinaties in de browser. |
| [Animated GIF](/slides/nl/net/convert-powerpoint-to-animated-gif/) | Slaat gerenderde frames op, niet bewerkbare gedragingen of klik‑geactiveerde interactie. Controleer de werkelijk gerenderde beweging. |
| [Video](/slides/nl/net/convert-powerpoint-to-video/) | Rendert animatie‑frames en codeert deze als video. Ondersteuning is beperkt tot de renderer‑[supported animations and effects](/slides/nl/net/convert-powerpoint-to-video/#supported-animations-and-effects); commando’s en interactieve gebeurtenissen worden niet een bewerkbare tijdlijn. |

## **FAQ**

**Waarom bevat mijn effect gedragingen voordat ik er iets aan toevoeg?**

Het aanmaken van een vooraf gedefinieerd effect kan de onderliggende bewerkingen creëren. Inspecteer ze voordat u beslist om het preset uit te breiden of de gedragingen te vervangen.

**Zorgt het verplaatsen van een gedrag naar het begin ervoor dat het als eerste wordt afgespeeld?**

Niet per se. De volgorde van de collectie vervangt de timing niet. Controleer vertragingen, duur en interacties tussen bewerkingen op dezelfde eigenschap.

**Waarom heeft een eind‑command geen punten?**

Het markeert het einde van het pad en heeft geen coördinaten nodig. Controleer op een null‑punt‑array wanneer u een pad inspecteert dat uit een bestand is gelezen.

**Is een geslaagde rondreis voldoende om weergave te bevestigen?**

Nee. Heropenen bevestigt alleen de bewaarde eigenschappen die u hebt gecontroleerd. Test de diavoorstelling‑speler of geanimeerde export afzonderlijk om het visuele gedrag te bevestigen.