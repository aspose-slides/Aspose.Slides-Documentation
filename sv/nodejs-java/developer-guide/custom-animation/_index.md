---
title: Skapa och modifiera anpassade animationsbeteenden i JavaScript
linktitle: Anpassad animation
type: docs
weight: 151
url: /sv/nodejs-java/custom-animation/
keywords:
- anpassad animation
- animationsbeteende
- rörelsebana
- PowerPoint
- presentation
- Node.js
- JavaScript
- Aspose.Slides
description: "Skapa, granska och modifiera anpassade animationsbeteenden och redigerbara rörelsebanor i PowerPoint-presentationer med Aspose.Slides för Node.js via Java."
---
## **Översikt**

Anpassade animationsbeteenden låter dig kontrollera enskilda operationer inom en animationseffekt, såsom att ändra en färg, rotera en form eller följa en redigerbar rörelsebana. Denna guide visar hur du skapar och kombinerar beteenden, konfigurerar deras timing, granskar och ändrar befintliga animationer samt verifierar att deras egenskaper överlever vid sparande och öppning av en presentation igen.

För fördefinierade effekter och klickutlösare, se [Formanimation](/slides/sv/nodejs-java/shape-animation/).

## **Förstå Animationsmodellen**

En animation organiseras som **Timeline → Sequence → Effect → Behaviors**:

- Metoden [getTimeline](https://reference.aspose.com/slides/nodejs-java/aspose.slides/baseslide/#getTimeline) returnerar bildens tidslinje, som innehåller dess huvudsekvens och interaktiva sekvenser.
- En [Sequence](https://reference.aspose.com/slides/nodejs-java/aspose.slides/sequence/) innehåller effekter, eventuellt med olika målformer.
- En [Effect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/) identifierar målformen, förinställningen, undertypen och effektens timing.
- Samlingen som returneras av [Effect.getBehaviors](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getBehaviors) innehåller de operationer som implementerar effekten: färgändring, förflyttning, rotation, egenskapsinställning med mera.

## **Skapa Enskilda Beteenden**

Anropa [Sequence.addEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/sequence/#addEffect) för att skapa en effekt och få åtkomst till samlingen [getBehaviors](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getBehaviors). En förinställning kan fylla i den här samlingen automatiskt. Behåll dess operationer när du utökar förinställningen, eller använd [clear](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#clear) när du avsiktligt ersätter dem.

[BehaviorFactory](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/) skapar de åtta beteendetyper som illustreras nedan. Rörelse behandlas i [Bygg en Rörelsebana](#build-a-motion-path). Varje kodsnutt innehåller sina modulimporter och kan köras som ett Node.js‑skript med paketen `aspose.slides.via.java` och `java` installerade. Kör fil‑skapande exemplen innan exemplen som läser deras utdata. Senare redigeringsexempel anger vilken utdatafil de använder.

### **Rotation**

Använd [createRotationEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createRotationEffect) för att skapa en rotation. [getBy](https://reference.aspose.com/slides/nodejs-java/aspose.slides/rotationeffect/#getBy) specificerar en relativ vinkel i grader; [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/rotationeffect/#getFrom) och [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/rotationeffect/#getTo) specificerar ändpunkterna.

Exemplet startar med en Spin‑effekt, ersätter dess förinställda operationer med ett rotationsbeteende och ger den operationen en tvåsekunders varaktighet. En relativ vinkel på 90 grader motsvarar en fjärdedelssväng från formens ursprungliga orientering, så ingen explicit startvinkel behövs.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.Spin, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const rotation = factory.createRotationEffect();
    rotation.setBy(90);
    rotation.getTiming().setDuration(2);

    effect.getBehaviors().add(rotation);

    presentation.save("rotation.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`rotation.pptx` innehåller en form och ett rotationsbeteende. Samlingen, timingen och rotation‑redigeringsexemplen nedan använder denna fil.

### **Skala**

Använd [createScaleEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createScaleEffect) med X/Y‑procent: [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/scaleeffect/#getFrom) och [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/scaleeffect/#getTo) beskriver start‑ och slutstorlek, medan [getBy](https://reference.aspose.com/slides/nodejs-java/aspose.slides/scaleeffect/#getBy) beskriver en relativ förändring. Här betyder 100 den ursprungliga storleken.

Exemplet ökar båda dimensionerna från 100 % till 125 % över två sekunder. Att använda lika horisontella och vertikala procent behåller formens proportioner; olika procent skulle sträcka en dimension mer än den andra.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.GrowShrink, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const scale = factory.createScaleEffect();
    scale.setFrom(java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(100), java.newFloat(100)));
    scale.setTo(java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(125), java.newFloat(125)));
    scale.getTiming().setDuration(2);

    effect.getBehaviors().add(scale);

    presentation.save("scale.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Färg**

Välj hur PowerPoint interpolerar mellan [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/coloreffect/#getFrom) och [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/coloreffect/#getTo) fyllnadsfärger med [ColorEffect.setColorSpace](https://reference.aspose.com/slides/nodejs-java/aspose.slides/coloreffect/#setColorSpace). [ColorSpace.RGB](https://reference.aspose.com/slides/nodejs-java/aspose.slides/colorspace/#RGB) interpolerar de röda, gröna och blå kanalerna. HSL använder nyans, mättnad och ljusstyrka. För HSL väljer [ColorEffect.setDirection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/coloreffect/#setDirection) den [medurs eller moturs](https://reference.aspose.com/slides/nodejs-java/aspose.slides/colordirection/) vägen runt nyanscirkeln. Båda riktningarna går från startfärgen till slutfärgen medan formen förblir på plats.

Exemplet använder [createColorEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createColorEffect) för att animera fyllningen av tre rektanglar från röd till blå. Alla tre startar samtidigt och kör i sex sekunder.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const factory = new aspose.slides.BehaviorFactory();

    const red = java.getStaticFieldValue("java.awt.Color", "RED");
    const blue = java.getStaticFieldValue("java.awt.Color", "BLUE");
    const labels = ["RGB", "HSL clockwise", "HSL counterclockwise"];
    const spaces = [aspose.slides.ColorSpace.RGB, aspose.slides.ColorSpace.HSL, aspose.slides.ColorSpace.HSL];
    const directions = [aspose.slides.ColorDirection.Clockwise, aspose.slides.ColorDirection.Clockwise, aspose.slides.ColorDirection.CounterClockwise];

    let x = 30;
    for (let i = 0; i < labels.length; i++) {
        const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, x, 190, 210, 120);
        shape.addTextFrame(labels[i]);
        shape.getFillFormat().setFillType(java.newByte(aspose.slides.FillType.Solid));
        shape.getFillFormat().getSolidFillColor().setColor(red);

        const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.ChangeFillColor, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.WithPrevious);
        effect.getBehaviors().clear();

        const color = factory.createColorEffect();
        color.getProperties().add(aspose.slides.BehaviorProperty.getFillColor().getValue());
        color.getFrom().setColor(red);
        color.getTo().setColor(blue);
        color.setColorSpace(spaces[i]);
        color.setDirection(directions[i]);
        color.getTiming().setDuration(6);
        effect.getBehaviors().add(color);

        x += 225;
    }

    presentation.save("color-spaces.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Öppna `color-spaces.pptx` i PowerPoint och tryck **F5** för att starta bildspelet. Observera fyllningarna halvvägs genom övergången. RGB‑rektangeln passerar genom mörklila, den medurs HSL‑rektangeln genom grön och den moturs HSL‑rektangeln genom ljusmagenta.

![Tre rektanglar som ändras från röd till blå i PowerPoint genom mörklila, grön och magenta respektive.](color-spaces.gif)

### **Filter**

Använd [createFilterEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createFilterEffect) för att välja en svepning. [getType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filtereffect/#getType), [getSubtype](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filtereffect/#getSubtype) och [getReveal](https://reference.aspose.com/slides/nodejs-java/aspose.slides/filtereffect/#getReveal) specificerar filtret, riktningen och om formen ska avslöjas eller döljas.

Detta exempel konfigurerar en tvåsekunders svepning som avslöjar formen med subtypen som har riktning åt höger. Filterinställningarna tillhör beteendet inom effekten, så de konfigureras efter att de ursprungliga operationerna i förinställningen har tagits bort.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.Wipe, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const filter = factory.createFilterEffect();
    filter.setType(aspose.slides.FilterEffectType.Wipe);
    filter.setSubtype(aspose.slides.FilterEffectSubtype.Right);
    filter.setReveal(aspose.slides.FilterEffectRevealType.In);
    filter.getTiming().setDuration(2);

    effect.getBehaviors().add(filter);

    presentation.save("filter.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Egenskap**

Använd [createPropertyEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createPropertyEffect) för att animera opacitet. [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getFrom), [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getTo) och [getBy](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getBy) är strängar som tolkas med hjälp av [getValueType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getValueType) och [getCalcMode](https://reference.aspose.com/slides/nodejs-java/aspose.slides/propertyeffect/#getCalcMode). Välj slutpunkter eller ett relativt offset snarare än att ställa in alla tre slentligt.

Här är den valda egenskapen opacitet, och de numeriska strängarna representerar en förändring från 25 % opacitet till full opacitet. Linjär interpolation beskriver en gradvis förändring mellan dessa värden. När du anpassar detta exempel till en annan egenskap, välj en värdetyper och slutvärden som passar för den egenskapen.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.Fade, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const property = factory.createPropertyEffect();
    property.getProperties().add(aspose.slides.BehaviorProperty.getStyleOpacity().getValue());
    property.setValueType(aspose.slides.PropertyValueType.Number);
    property.setCalcMode(aspose.slides.PropertyCalcModeType.Linear);
    property.setFrom("0.25");
    property.setTo("1");
    property.getTiming().setDuration(2);

    effect.getBehaviors().add(property);

    presentation.save("property.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Sätt**

Använd [createSetEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createSetEffect) för att tilldela synlighet via [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/seteffect/#getTo). Ett set‑beteende interpolerar inte mellan slutpunkterna.

Exemplet väljer synlighetsegenskapen och tilldelar strängen `visible` när beteendet körs. Rektangeln är redan synlig i denna minimala presentation, så tilldelningen kanske inte ger någon tydlig visuell förändring i sig. En sådan operation är användbar som del av en större effekt som också styr när formen blir dold eller synlig.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.Appear, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const set = factory.createSetEffect();
    set.getProperties().add(aspose.slides.BehaviorProperty.getStyleVisibility().getValue());
    set.setTo("visible");

    effect.getBehaviors().add(set);

    presentation.save("set.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Kommando**

Använd [createCommandEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createCommandEffect) och konfigurera [getType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/commandeffect/#getType), [getCommandString](https://reference.aspose.com/slides/nodejs-java/aspose.slides/commandeffect/#getCommandString) samt [getShapeTarget](https://reference.aspose.com/slides/nodejs-java/aspose.slides/commandeffect/#getShapeTarget). Placera en WAV‑inspelning med namnet `sample.wav` i arbetskatalogen. Detta exempel bäddar in den med [addAudioFrameEmbedded](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addAudioFrameEmbedded) och fäster ett uppspelningskommando på ljudramen.

Ljudramen är både effektens mål och kommandots mål. Detta kopplar uppspelningsbegäran till den inbäddade inspelningen; en kommandosträng i sig identifierar inte vilket mediaobjekt som ska styras. Effekten är konfigurerad att starta på ett klick under bildspelet.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const audioStream = java.newInstanceSync("java.io.FileInputStream", "sample.wav");
    try {
        const audioFrame = slide.getShapes().addAudioFrameEmbedded(100, 100, 40, 40, audioStream);

        const effect = slide.getTimeline().getMainSequence().addEffect(audioFrame, aspose.slides.EffectType.MediaPlay, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
        effect.getBehaviors().clear();

        const factory = new aspose.slides.BehaviorFactory();
        const command = factory.createCommandEffect();
        command.setType(java.newByte(aspose.slides.CommandEffectType.Call));
        command.setCommandString("play");
        command.setShapeTarget(audioFrame);

        effect.getBehaviors().add(command);

        presentation.save("command.pptx", aspose.slides.SaveFormat.Pptx);
    } finally {
        audioStream.close();
    }
} finally {
    presentation.dispose();
}
```

Spara lagrar kommandot i `command.pptx`; det spelar inte upp inspelningen. Uppspelning kräver en bildspelar‑klient som stödjer kommandot och dess mediamål.

## **Hantera Beteendesamlingen**

[BehaviorCollection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/) stödjer [add](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#add), [insert](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#insert), [remove](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#remove) och [removeAt](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/#removeAt). Detta exempel öppnar `rotation.pptx`, lägger till en skalning, flyttar den före rotationen och tar bort rotationen. Att ta bort och återinfoga samma objekt ändrar dess lagrade position utan att göra en kopia.

Redigeringssekvensen ändrar samlingen från rotation–skala till skala–rotation, och sedan till enbart skala. Index refererar till den aktuella samlingen, så borttagningen använder rotationens nya index efter omordning. Den slutgiltiga uppräkningen bekräftar vilket beteende som kommer att sparas.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("rotation.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    const behaviors = effect.getBehaviors();

    const factory = new aspose.slides.BehaviorFactory();
    const scale = factory.createScaleEffect();
    scale.setTo(java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(125), java.newFloat(125)));
    scale.getTiming().setDuration(2);

    behaviors.add(scale);

    behaviors.remove(scale);
    behaviors.insert(0, scale);
    behaviors.removeAt(1);

    for (let i = 0; i < behaviors.getCount(); i++) {
        const behavior = behaviors.get_Item(i);
        console.log(behavior.getClass().getSimpleName());
    }

    presentation.save("collection-edited.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Utdata är `ScaleEffect`: endast skalning återstår. Samlingsordning i sig schemalägger inte beteenden ett efter ett. Rensa samlingen endast när du ersätter alla dess operationer.

## **Konfigurera Beteendetiming**

[Behavior.getTiming](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behavior/#getTiming) exponerar [Timing](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/), oberoende av [Effect.getTiming](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getTiming). Effekt‑timing schemalägger den omgivande effekten; beteendetiming beskriver en operation inuti den.

### **Ställ in Varaktighet, Fördröjning, Upprepning och Acceleration**

Öppna `rotation.pptx` och sätt varaktigheten ([getDuration](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getDuration)) samt trigger‑fördröjning ([getTriggerDelayTime](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getTriggerDelayTime)) i sekunder, konfigurera sedan upprepningsantalet via [setRepeatCount](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#setRepeatCount). [getAccelerate](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getAccelerate) och [getDecelerate](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getDecelerate) är bråkdelar av varaktigheten; håll deras summa högst 1.

Ingångsfilen är den som skapades i rotations‑exemplet, där det första beteendet är känt som en rotation. Detta exempel ändrar endast den beteendets timing; dess 90‑graders vinkel förblir intakt. Att hålla vinkel och timing separata gör det lättare att justera takten utan att bygga om animationen.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("rotation.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    const rotation = effect.getBehaviors().get_Item(0);
    rotation.getTiming().setDuration(2);
    rotation.getTiming().setTriggerDelayTime(java.newFloat(0.5));
    rotation.getTiming().setRepeatCount(3);
    rotation.getTiming().setAccelerate(java.newFloat(0.2));
    rotation.getTiming().setDecelerate(java.newFloat(0.2));

    presentation.save("timing.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Beteendet använder en tvåsekunders varaktighet, en halvs sekunders fördröjning och ett upprepningsantal på 3. De första och sista 20 % av varaktigheten används för acceleration och deceleration.

Andra upprepningspolicyer inkluderar [getRepeatDuration](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getRepeatDuration), [getRepeatUntilEndSlide](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getRepeatUntilEndSlide) och [getRepeatUntilNextClick](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getRepeatUntilNextClick); välj en policy snarare än att aktivera dem alla samtidigt. [getAutoReverse](https://reference.aspose.com/slides/nodejs-java/aspose.slides/timing/#getAutoReverse) spelar animationen baklänges efter framåtpasset. Acceleration och deceleration gäller kontinuerliga förändringar, inte diskreta tilldelningar eller kommandon.

## **Bygg en Rörelsebana**

Använd [createMotionEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorfactory/#createMotionEffect) för att skapa rörelse. Dess [getFrom](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getFrom), [getTo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getTo) och [getBy](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getBy) beskriver procent‑baserade koordinater eller offset. För en redigerbar bana, skapa en [MotionPath](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/) och tilldela den med [MotionEffect.setPath](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#setPath). [MotionPath](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/) lagrar bankommandona.

[MotionCommandPathType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncommandpathtype/) väljer operationen:

| Kommando | Punkter | Betydelse |
| --- | --- | --- |
| MoveTo | En | Ange startpositionen. |
| LineTo | En | Flytta längs ett rakt segment till dess slutpunkt. |
| CurveTo | Tre | Följ en kubisk kurva definierad av två kontrollpunkter och en slutpunkt. |
| CloseLoop | Inga | Återgå till startpositionen. |
| End | Inga | Avsluta banan. |

[MotionPathPointsType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpathpointstype/) beskriver egenskaper för punktredigering, såsom hörn‑ eller mjuka punkter. Det ersätter inte kommandotypen. Använd en kurvpunkttyp för kurvexemplet nedan, och en hörnpunkttyp för de raka segmenten.

Bankoordinater normaliseras till bildens dimensioner: en X‑förflyttning på 0,25 motsvarar en fjärdedel av bildens bredd, inte 0,25 punkter. Positiv Y går nedåt. Absoluta kommandon specificerar positioner i banans koordinatsystem; relativa kommandon specificerar offset från den aktuella positionen. Detta är skilt från [getOrigin](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getOrigin), som väljer banans referensram, samt [getPathEditMode](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioneffect/#getPathEditMode), som styr hur banan rör sig när formen flyttas.

### **Skapa en Raka Banan**

Skapa ett rörelsbeteende med en startpunkt, ett rakt segment och ett slutkommando. [MotionPath.add](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/#add) tar kommandotypen, dess punkter, punkt‑typen och en flagga för relativkoordinat.

Startkommandot etablerar (0, 0), och linjen slutar vid (0,25, 0), vilket ger rutten ett horisontellt förskjutning på en fjärdedel av bildens bredd. Slutkommandot har inga koordinatpunkter. När banan har tilldelats kopplas rörelsbeteendet till effekten och därmed till rektangeln.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const shape = slide.getShapes().addAutoShape(aspose.slides.ShapeType.Rectangle, 100, 100, 160, 80);

    const effect = slide.getTimeline().getMainSequence().addEffect(shape, aspose.slides.EffectType.PathRight, aspose.slides.EffectSubtype.None, aspose.slides.EffectTriggerType.OnClick);
    effect.getBehaviors().clear();

    const factory = new aspose.slides.BehaviorFactory();
    const motion = factory.createMotionEffect();
    motion.setOrigin(aspose.slides.MotionOriginType.Layout);
    motion.getTiming().setDuration(2);

    const path = new aspose.slides.MotionPath();
    path.add(aspose.slides.MotionCommandPathType.MoveTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0), java.newFloat(0))]), aspose.slides.MotionPathPointsType.Auto, false);
    path.add(aspose.slides.MotionCommandPathType.LineTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.25), java.newFloat(0))]), aspose.slides.MotionPathPointsType.Corner, false);
    path.add(aspose.slides.MotionCommandPathType.End, java.newArray("java.awt.geom.Point2D$Float", []), aspose.slides.MotionPathPointsType.None, false);

    motion.setPath(path);
    effect.getBehaviors().add(motion);

    presentation.save("motion.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`motion.pptx` innehåller ett rörelsbeteende med tre ban‑kommandon. Följande fil‑redigeringsexempel använder denna kända struktur.

### **Jämför Absoluta och Relativa Koordinater**

Dessa två ban‑objekt beskriver samma rutt. Det absoluta kommandot slutar vid (0,3, 0,1); det relativa kommandot lägger till (0,1, 0,1) till den aktuella positionen, (0,2, 0).

Båda banorna startar på samma position. För den relativa linjen adderas dess X‑ och Y‑offset till den aktuella positionen för att få slutpunkten; för den absoluta linjen läses slutpunkten direkt. Att byta flaggan utan att konvertera koordinaterna skulle beskriva en annan rutt.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const absolutePath = new aspose.slides.MotionPath();
absolutePath.add(aspose.slides.MotionCommandPathType.MoveTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.2), java.newFloat(0))]), aspose.slides.MotionPathPointsType.Auto, false);
absolutePath.add(aspose.slides.MotionCommandPathType.LineTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.3), java.newFloat(0.1))]), aspose.slides.MotionPathPointsType.Corner, false);

const relativePath = new aspose.slides.MotionPath();
relativePath.add(aspose.slides.MotionCommandPathType.MoveTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.2), java.newFloat(0))]), aspose.slides.MotionPathPointsType.Auto, false);
relativePath.add(aspose.slides.MotionCommandPathType.LineTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.1), java.newFloat(0.1))]), aspose.slides.MotionPathPointsType.Corner, true);
```

Tilldela antingen bana till ett rörelsbeteende för att använda den i en presentation. Det sista booleska argumentet väljer relativa koordinater för det kommandot.

### **Ersätt en Linje med en Kurva**

Öppna `motion.pptx` och ersätt dess linjekommando med en kubisk kurva. Ange först de två kontrollpunkterna, följt av slutpunkten.

Startpositionen levereras av föregående kommando. De två första punkterna formar kurvan, medan den tredje är dess destination; de är inte tre på varandra följande destinationer. Att uppdatera kommandotyp, punkt‑redigeringstyp och punkt‑array samtidigt håller segmentet konsistent med sin nya geometri.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("motion.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    const motion = effect.getBehaviors().get_Item(0);

    const path = motion.getPath();
    path.get_Item(1).setCommandType(aspose.slides.MotionCommandPathType.CurveTo);
    path.get_Item(1).setPointsType(aspose.slides.MotionPathPointsType.CurveSmooth);
    path.get_Item(1).setPoints(java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.1), java.newFloat(0)), java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.2), java.newFloat(0.1)), java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.3), java.newFloat(0.1))]));

    presentation.save("curve.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Banan i `curve.pptx` har fortfarande tre kommandon; dess mellersta kommando definierar nu en kurva.


<!-- visual-explanation:custom-animation:start -->
[![Orange rakt segment slutar vid .25,0; dess blå kubiska ersättning använder två märkta kontrollpunkter och slutar vid .3,.1.](visual-custom-animation-b1f00ab59d82.svg)](visual-custom-animation-b1f00ab59d82.svg)

*Den ursprungliga linjen slutar vid (0,25, 0). Dess kubiska ersättning använder kontrollpunkterna (0,1, 0) och (0,2, 0,1) och slutar sedan vid (0,3, 0,1). Föregående kommando levererar startpunkten; kontrollpunkterna är inte successiva destinationer.*
<!-- visual-explanation:custom-animation:end -->

## **Granska och Redigera en Sparad Bana**

Varje [MotionCmdPath](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/) exponerar [getPoints](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/#getPoints), [getCommandType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/#getCommandType), [getPointsType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/#getPointsType) och [isRelative](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motioncmdpath/#isRelative). Följande exempel använder den kända tre‑kommandobanan i `motion.pptx`. För godtycklig indata, lokalisera den avsedda effekten och kontrollera kommandotyper och punktantal innan du redigerar efter index.

### **Läs Kommandon och Koordinater**

Läs banan utan att ändra den. Slut‑ och close‑loop‑kommandon kräver inga punkter, så tillåt en null‑punktarray.

Utdata parar varje numerisk kommandotyp med dess relativ‑koordinatflagga innan punkterna listas. Detta låter dig särskilja en slutpunkt från ett offset innan du modifierar banan. En kurva skulle lista tre punkter, medan den raka linjen i denna fil bara listar en.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("motion.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    const motion = effect.getBehaviors().get_Item(0);

    const path = motion.getPath();
    for (let i = 0; i < path.getCount(); i++) {
        const segment = path.get_Item(i);
        console.log(segment.getCommandType() + ", relative: " + segment.isRelative());
        const points = segment.getPoints();
        if (points != null) {
            for (const point of points) {
                console.log("X=" + point.getX() + ", Y=" + point.getY());
            }
        }
    }
} finally {
    presentation.dispose();
}
```

Listan innehåller en startpunkt, en absolut linje som slutar vid (0,25, 0) och ett slut‑kommando.

### **Ändra en Slutpunkt**

Öppna `motion.pptx` och ersätt linjens punktarray för att flytta dess slutpunkt.

I indatafilen är index 0 startkommandot och index 1 linjen. Att ersätta linjens enda punkt ändrar dess destination utan att ändra kommandotyp, timing eller position i samlingen. Eftersom kommandot använder absoluta koordinater anger det nya paret en position snarare än ett tillagt offset.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("motion.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    const motion = effect.getBehaviors().get_Item(0);
    motion.getPath().get_Item(1).setPoints(java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.4), java.newFloat(0.1))]));

    presentation.save("motion-endpoint.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Linjen i `motion-endpoint.pptx` slutar vid (0,4, 0,1); den ursprungliga filen är oförändrad.

### **Ersätt ett Segment**

Använd [insert](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/#insert) och [removeAt](https://reference.aspose.com/slides/nodejs-java/aspose.slides/motionpath/#removeAt) för att ersätta linjen i `motion.pptx`. Infogning skjuter den gamla linjen till index 2.

Detta demonstrerar att ersätta ett kommandobjekt snarare än att redigera dess befintliga koordinater. Efter infogning innehåller samlingen tillfälligt startkommandot, den nya linjen, den gamla linjen och slutkommandot. Att ta bort index 2 kastar den gamla linjen och lämnar den nya rutten på plats.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("motion.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);
    const motion = effect.getBehaviors().get_Item(0);

    const path = motion.getPath();
    path.insert(1, aspose.slides.MotionCommandPathType.LineTo, java.newArray("java.awt.geom.Point2D$Float", [java.newInstanceSync("java.awt.geom.Point2D$Float", java.newFloat(0.2), java.newFloat(0.1))]), aspose.slides.MotionPathPointsType.Corner, false);
    path.removeAt(2);

    presentation.save("motion-edited.pptx", aspose.slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Den sparade banan har fortfarande tre kommandon, med den nya linjen som slutar vid (0,2, 0,1) och slut‑kommandot sist.

## **Modifiera och Verifiera ett Befintligt Beteende**

När beteendets index är okänt, välj det efter typ. Detta exempel öppnar `rotation.pptx`, hittar dess [RotationEffect](https://reference.aspose.com/slides/nodejs-java/aspose.slides/rotationeffect/), ändrar vinkeln och kontrollerar det sparade värdet efter återöppning.

Typkontrollen låter loopen hoppa över beteenden som inte är rotationer. Den andra laddningen läser den sparade filen i ett separat presentationsobjekt, så jämförelsen kontrollerar beständiga data snarare än värdet som fortfarande ligger i minnet. Detta exempel förutsätter fortfarande att den kända effekten är först i huvudsekvensen; att välja ett beteende efter typ lokalisera inte rätt effekt i en godtycklig presentation.

```javascript
const aspose = { slides: require("aspose.slides.via.java") };
const java = require("java");

const presentation = new aspose.slides.Presentation("rotation.pptx");
try {
    const effect = presentation.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

    for (let i = 0; i < effect.getBehaviors().getCount(); i++) {
        const behavior = effect.getBehaviors().get_Item(i);
        if (java.instanceOf(behavior, "com.aspose.slides.IRotationEffect")) {
            const rotation = behavior;
            rotation.setBy(180);
        }
    }

    presentation.save("rotation-edited.pptx", aspose.slides.SaveFormat.Pptx);

    const reopened = new aspose.slides.Presentation("rotation-edited.pptx");
    try {
        const savedEffect = reopened.getSlides().get_Item(0).getTimeline().getMainSequence().get_Item(0);

        for (let i = 0; i < savedEffect.getBehaviors().getCount(); i++) {
            const behavior = savedEffect.getBehaviors().get_Item(i);
            if (java.instanceOf(behavior, "com.aspose.slides.IRotationEffect")) {
                const rotation = behavior;
                console.log("Rotation preserved: " + (Math.abs(rotation.getBy() - 180) < 0.001));
            }
        }
    } finally {
        reopened.dispose();
    }
} finally {
    presentation.dispose();
}
```

Utdata är `Rotation preserved: true`. Använd samma typ‑kontrolleringsmönster för andra beteenden. För en komplett bevarandekontroll, jämför målformen, effekt, beteendetyper och ordning, timing samt ban‑kommandon. Använd en numerisk tolerans för flyttalsvärden. För en presentation med okänd animationslayout, se [Läs Formanimationer](/slides/sv/nodejs-java/shape-animation/#read-shape-animations) för traversering av huvud‑ och interaktiva sekvenser.

## **Beteendeordning, Förinställningar och Uppspelning**

Ordningen i [BehaviorCollection](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behaviorcollection/) är den lagrade ordningen för en effekts operationer. Det är inte en spellista där varje beteende automatiskt väntar på det föregående. Timing och den omgivande effekten bestämmer schemaläggning. Beteenden kan överlappa, och operationer på samma egenskap kan interagera via [getAdditive](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behavior/#getAdditive) och [getAccumulate](https://reference.aspose.com/slides/nodejs-java/aspose.slides/behavior/#getAccumulate). Använd inte enbart omordning av samlingen för att schemalägga "flytta, sedan rotera"; använd explicit timing eller separata effekter enligt [Formanimation](/slides/sv/nodejs-java/shape-animation/).

Effektens [getType](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getType) och [getSubtype](https://reference.aspose.com/slides/nodejs-java/aspose.slides/effect/#getSubtype) beskriver dess förinställning. De är inte en fullständig beskrivning av ett redigerat beteendetträd. Välj förinställning och undertyp innan du anpassar beteenden: att ändra förinställningen kan bygga om samlingen och ta bort dina anpassade operationer. Till exempel kan en förändring från en anpassad Spin‑effekt till Fade ersätta dess rotationsbeteende med set‑ och filter‑beteenden. Granska samlingen igen efter att du ändrat en förinställning eller undertyp. Att rensa förinställningsbeteenden kan också ta bort synlighets‑ eller initieringsoperationer som förinställningen behöver. Exemplen använder avsiktligt synliga former och ersätter beteendena; de återskapar inte varje förinställnings implementering.

## **Formatkompatibilitet**

Ett bevarat beteendetträd garanterar inte identisk uppspelning i varje visare eller export‑renderare. Kontrollera sparade data och den renderade utdata separat.

| Format eller utdata | Vad som ska verifieras |
| --- | --- |
| PPTX | Använd som primärt format för dessa exempel. Öppna igen för att verifiera det redigerbara beteendetträdet, och testa sedan uppspelning i den avsedda PowerPoint‑versionen. |
| PPT | Äldre binär representation kan skilja sig från PPTX. Testa en separat spara‑och‑öppna‑cykel och uppspelning; anta inte stöd för varje anpassad kombination bara för att PPTX‑utdata lyckas. |
| PDF, PNG, JPEG och andra statiska bild‑bilder | Innehåller en statisk bildrepresentation, inte en spelbar beteendetidslinje eller en garanterad slutanimation. |
| [HTML5](/slides/sv/nodejs-java/export-to-html5/) | Kan spela stödjade animationer när formanimation är aktiverat i exportalternativen. Testa anpassade kombinationer i webbläsaren. |
| [Animated GIF](/slides/sv/nodejs-java/convert-powerpoint-to-animated-gif/) | Lagrar renderade bildrutor, inte redigerbara beteenden eller klick‑utlösta interaktioner. Kontrollera den faktiska renderade rörelsen. |
| [Video](/slides/sv/nodejs-java/convert-powerpoint-to-video/) | Renderar animations‑rutor och kodar dem som video. Stödet är begränsat till renderarens [stödda animationer och effekter](/slides/sv/nodejs-java/convert-powerpoint-to-video/#supported-animations-and-effects); kommandon och interaktiva händelser blir inte ett redigerbart tidslinje. |

## **Vanliga Frågor (FAQ)**

**Varför innehåller min effekt beteenden innan jag lagt till några?**

Att skapa en fördefinierad effekt kan skapa dess underliggande operationer. Granska dem innan du bestämmer dig för att utöka förinställningen eller ersätta dess beteenden.

**Gör det att flytta ett beteende till början att det spelas först?**

Inte nödvändigtvis. Samlingsordning är ingen ersättning för timing. Kontrollera fördröjningar, varaktigheter och interaktioner mellan operationer på samma egenskap.

**Varför har ett slut‑kommando inga punkter?**

Det markerar banans slut och kräver inga koordinater. Kontrollera en null‑punktarray när du inspekterar en bana som lästs från en fil.

**Är en lyckad runda‑resa tillräcklig för att bekräfta uppspelning?**

Nej. Att återöppna bekräftar bara bevarandet av de egenskaper du kontrollerat. Testa bildspelar‑programmet eller animerad export separat för att bekräfta dess visuella beteende.