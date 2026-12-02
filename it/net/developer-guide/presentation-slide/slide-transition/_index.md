---
title: Gestire le transizioni delle diapositive nelle presentazioni in .NET
linktitle: Transizione diapositiva
type: docs
weight: 90
url: /it/net/slide-transition/
keywords:
- transizione diapositiva
- aggiungi transizione diapositiva
- applica transizione diapositiva
- transizione diapositiva avanzata
- transizione Morph
- tipo di transizione
- effetto di transizione
- PowerPoint
- OpenDocument
- presentazione
- .NET
- C#
- Aspose.Slides
description: "Applica le transizioni delle diapositive, configura l'avanzamento automatico delle diapositive e personalizza Morph e altri effetti di transizione con Aspose.Slides per .NET."
---
## **Panoramica**

Le transizioni delle diapositive controllano come le diapositive appaiono durante una presentazione. Con Aspose.Slides per .NET, è possibile scegliere un effetto di transizione per ogni diapositiva, configurare l'avanzamento mediante clic del mouse o timer e regolare le opzioni specifiche per un effetto. Questo articolo utilizza esempi C# per applicare le transizioni, impostare durate di transizione precise, gestire il tempo delle diapositive e creare una transizione Morph tra due diapositive. Gli esempi mostrano anche come salvare le impostazioni in un file PPTX.

## **Aggiungi transizione diapositiva**

Per applicare una transizione, carica una presentazione con la classe [Presentation](https://reference.aspose.com/slides/net/aspose.slides/presentation/) e accedi alla proprietà [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/) della diapositiva. Imposta il suo [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) a un valore dell'enumerazione [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) e quindi salva la presentazione.

L'esempio seguente applica una transizione Circle alla prima diapositiva e una transizione Comb alla seconda. Usa un file `input.pptx` con almeno due diapositive.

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

## **Transizione ruota**

La proprietà [Spokes](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/spokes/) di [IWheelTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/) controlla il numero di settori radiali che rivelano la diapositiva di destinazione. Imposta la [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) della transizione della diapositiva su Wheel dall'enumerazione [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) prima di accedere a [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/) come [IWheelTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/).

Questo esempio crea due coppie identiche di diapositive: una diapositiva nera seguita da una diapositiva con un rettangolo dorato. Le diapositive di destinazione usano conteggi di raggi di 1 e 8, con la stessa [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) e una [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) esplicita di 8.000 millisecondi per rendere la differenza facile da osservare.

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

Apri la presentazione di output in PowerPoint ed avvia la presentazione. Avanza dalla diapositiva 1 alla diapositiva 2, poi dalla diapositiva 3 alla diapositiva 4. Nella riproduzione di PowerPoint, il conteggio di raggi verificato di 1 rivela la diapositiva con una singola rotazione in senso orario; il conteggio verificato di 8 la rivela tramite otto settori radiali simultaneamente. Il contenuto di destinazione e il tempo della transizione sono identici, quindi la differenza è il numero di settori di rivelazione.

## **Imposta direzione Flythrough e rimbalzo**

Nella diapositiva di destinazione, imposta la [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) della transizione su `TransitionType.Flythrough` prima di accedere a [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/) come [IFlyThroughTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/). Il tipo selezionato determina quali impostazioni sono disponibili. Imposta [Direction](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/direction/) su `In` o `Out` dall'enumerazione [TransitionInOutDirectionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitioninoutdirectiontype/) per scegliere la direzione del percorso. Abilita [HasBounce](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/hasbounce/) per aggiungere un rimbalzo al movimento.

L'esempio crea una diapositiva con un rettangolo e una diapositiva con un cerchio, quindi clona la coppia. Entrambe le transizioni usano la direzione verso l'interno e durano due secondi. Solo la seconda ha un rimbalzo.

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

Apri `flythrough.pptx` in PowerPoint e premi **F5** per avviare la presentazione. Avanza dalla diapositiva 1 alla diapositiva 2 per vedere il movimento senza rimbalzo, poi dalla diapositiva 3 alla diapositiva 4 per vederlo con rimbalzo. Le immagini statiche delle diapositive mostrano solo le forme a riposo.

![Riproduzione PowerPoint fianco a fianco della transizione Flythrough verso l'interno senza rimbalzo a sinistra e con rimbalzo a destra.](flythrough-bounce.gif)

## **Dissolvenza tramite nero con la transizione Reveal**

Imposta il tipo di transizione della diapositiva di destinazione su Reveal, quindi usa [IRevealTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/irevealtransition/) per impostare [ThroughBlack](https://reference.aspose.com/slides/net/aspose.slides.slideshow/irevealtransition/throughblack/). L'esempio crea una diapositiva sorgente teal e una diapositiva di destinazione corallo, quindi clona entrambe in modo da poter confrontare la stessa transizione di due secondi con la dissolvenza disabilitata e abilitata.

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

In una presentazione PowerPoint, avanza dalla diapositiva 1 alla diapositiva 2. Il teal si dissolve direttamente nel corallo. Poi avanza dalla diapositiva 3 alla diapositiva 4. Lo schermo si scurisce brevemente quasi a nero prima che la diapositiva corallo compaia. Entrambe le diapositive mantengono i propri colori di sfondo originali.

Le righe sotto mostrano fotogrammi di PowerPoint a intervalli di mezzo secondo. Confronta il fotogramma centrale in ogni riga per vedere l'effetto dell'impostazione.

![Riproduzione PowerPoint con ThroughBlack disabilitato (in alto) e abilitato (in basso). Solo la riga inferiore passa attraverso quasi il nero.](reveal-through-black.png)

## **Aggiungi transizione avanzata alla diapositiva**

Puoi configurare per quanto tempo una diapositiva rimane sullo schermo e se un clic del mouse avanza la presentazione. Le seguenti proprietà controllano questo comportamento:

- [AdvanceOnClick](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceonclick/) consente allo spettatore di avanzare facendo clic con il mouse.
- [AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/) abilita l'avanzamento automatico.
- [AdvanceAfterTime](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceaftertime/) specifica il ritardo prima dell'avanzamento automatico, in millisecondi.

Abilita sia l'avanzamento tramite clic che quello temporizzato per consentire allo spettatore di procedere con un clic o attendere il timer. Per usare solo il timer, imposta [AdvanceOnClick](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceonclick/) su `false`. Il ritardo controlla quando la presentazione avanza; non imposta la durata dell'effetto di transizione visiva.

Questo esempio assegna effetti diversi alle prime tre diapositive e abilita l'avanzamento automatico dopo 3, 5 e 7 secondi, rispettivamente. I clic del mouse possono anche avanzare queste diapositive. Usa un file `input.pptx` con almeno tre diapositive.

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

Per verificare se l'avanzamento temporizzato è abilitato, leggi [AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/). Un ritardo memorizzato da solo non indica che il timer sia attivo.

Il prossimo esempio apre il file salvato sopra, segnala ogni timer attivo e disabilita l'avanzamento automatico per le diapositive con un ritardo superiore a due secondi. Abilita i clic del mouse per quelle diapositive e salva le impostazioni aggiornate.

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

## **Controlla con precisione il tempo delle transizioni**

Usa [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) per specificare la lunghezza esatta di un effetto di transizione in millisecondi. La proprietà [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/) della diapositiva espone queste impostazioni tramite [ISlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/):

| Proprietà | Scopo |
| --- | --- |
| [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) | Imposta la durata dell'effetto di transizione stesso, in millisecondi. |
| [AdvanceAfterTime](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/advanceaftertime/) | Imposta il ritardo prima che la diapositiva avanzi automaticamente, in millisecondi. Abilita [AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/) per attivare questo timer. |
| [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) | Seleziona una categoria di velocità predefinita da [TransitionSpeed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionspeed/): Slow, Medium o Fast. Viene usata quando non è specificata una durata esatta. |

[Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) controlla solo l'effetto di transizione; non determina per quanto tempo la diapositiva rimane visibile. Configura separatamente il ritardo dell'avanzamento automatico. Quando non è impostata una durata esplicita, Aspose.Slides determina la durata dell'effetto dal tipo di transizione e dal valore [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/).

### **Applica la stessa durata a tutte le diapositive**

Per mantenere un ritmo coerente, applica lo stesso effetto e la stessa durata esatta a tutte le diapositive. Questo esempio carica `input.pptx`, seleziona Fade da [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/), e assegna a ogni transizione una durata di 750 millisecondi. Abilita separatamente l'avanzamento automatico dopo 5.000 millisecondi e disabilita l'avanzamento tramite clic del mouse, quindi salva il risultato come PPTX.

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

    // Configura l'avanzamento automatico in modo indipendente dalla durata dell'effetto.
    transition.AdvanceAfter = true;
    transition.AdvanceAfterTime = 5000;
    transition.AdvanceOnClick = false;
}

presentation.Save("precise-transitions.pptx", SaveFormat.Pptx);
```

### **Imposta durate diverse per diapositive individuali**

Le diapositive possono usare durate di effetto diverse. Ad esempio, usa una transizione breve per una diapositiva titolo e una transizione più lunga per l'introduzione di una sezione. Questo esempio imposta 500 millisecondi per la prima diapositiva e 1.200 millisecondi per la seconda. Usa un file `input.pptx` con almeno due diapositive.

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

### **Coordina le transizioni con l'output animato**

Durante la preparazione di un [animated GIF](/slides/it/net/convert-powerpoint-to-animated-gif/), di una [HTML5 presentation](/slides/it/net/export-to-html5/) o di un [video](/slides/it/net/convert-powerpoint-to-video/), imposta durate di transizione precise prima dell'esportazione per corrispondere al ritmo desiderato. Ad esempio, usa una dissolvenza di 600 millisecondi tra le scene e regola separatamente il ritardo di avanzamento di ciascuna diapositiva per consentire il tempo per la narrazione o il contenuto.

Per GIF e video, coordina la frequenza dei fotogrammi di output con la durata dell'effetto: 600 millisecondi corrispondono a 18 fotogrammi a 30 fotogrammi al secondo. In HTML5, abilita le transizioni animate nelle impostazioni di esportazione. Verifica gli effetti e le opzioni di temporizzazione supportati dal formato di esportazione scelto e visualizza un'anteprima dell'output per confermare la sincronizzazione.

### **Leggi una durata di transizione esistente**

Leggi [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) prima di modificare la transizione per determinare se è memorizzato un valore esplicito. Un valore di `-1` significa che non è impostata alcuna durata esplicita; un valore non negativo specifica la durata memorizzata in millisecondi. Il valore non impostato non è la durata di riproduzione calcolata: Aspose.Slides utilizza il tipo di transizione e [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) per determinare quella durata. Impostare un tipo di transizione può inizializzare una durata, quindi ispeziona prima le impostazioni originali.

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

## **Transizione Morph**

La transizione Morph anima le modifiche tra oggetti su diapositive consecutive. Per creare un effetto Morph semplice, clona una diapositiva, sposta o ridimensiona un oggetto nella copia e applica la transizione Morph alla seconda diapositiva. Questo consente alla transizione di animare gli oggetti corrispondenti tra lo stato originale e quello modificato.

L'esempio seguente crea una diapositiva con un rettangolo di testo, clona la diapositiva e modifica la posizione e le dimensioni del rettangolo nella copia. Seleziona quindi Morph dall'enumerazione [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) per la seconda diapositiva. Apri il file salvato in un visualizzatore di presentazioni che supporta Morph per vedere l'effetto durante una presentazione.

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

## **Tipi di transizione Morph**

L'enumerazione [TransitionMorphType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) controlla come Morph corrisponde e anima il contenuto:

- [ByObject](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) tratta ogni forma come un oggetto intero.
- [ByWord](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) anima il testo corrispondendo parole, se possibile.
- [ByChar](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) anima il testo corrispondendo caratteri, se possibile.

Imposta la [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) della transizione su Morph prima di accedere al suo [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/). Il valore fornisce quindi l'interfaccia [IMorphTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/imorphtransition/), la cui proprietà [MorphType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/imorphtransition/morphtype/) seleziona la modalità di corrispondenza.

Questo esempio apre la presentazione creata nella sezione precedente e configura la seconda diapositiva per utilizzare l'animazione Morph basata su parole.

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
[![Unità di corrispondenza Morph mostrate come forma intera, parole individuali e caratteri individuali.](visual-slide-transition-76bdbee41cb7.svg)](visual-slide-transition-76bdbee41cb7.svg)

*Morph può abbinare forme intere, parole o caratteri dove possibile. Queste caselle identificano le unità di corrispondenza anziché il movimento osservato. L'esempio seleziona ByWord nella seconda diapositiva.*
<!-- visual-explanation:slide-transition:end -->

## **Imposta effetti di transizione**

Alcune transizioni espongono opzioni aggiuntive, come la direzione o se l'effetto inizia da una schermata nera. Le opzioni disponibili dipendono dal [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) di transizione selezionato. Imposta prima il tipo, poi utilizza l'interfaccia appropriata dal suo [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/).

L'esempio seguente applica una transizione Cut alla prima diapositiva di `input.pptx`. Imposta [FromBlack](https://reference.aspose.com/slides/net/aspose.slides.slideshow/ioptionalblacktransition/fromblack/) tramite [IOptionalBlackTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/ioptionalblacktransition/) in modo che la transizione inizi da una schermata nera.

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

**Posso controllare la velocità di riproduzione di una transizione della diapositiva?**

Sì. Preferisci [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) quando hai bisogno di una durata dell'effetto esatta in millisecondi. Usa [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) quando una categoria predefinita di [TransitionSpeed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionspeed/) — Slow, Medium o Fast — è sufficiente e non è impostata una durata esplicita. Queste impostazioni controllano l'effetto di transizione in modo indipendente dal ritardo di avanzamento automatico.

**Posso allegare un audio a una transizione e farlo ripetere in loop?**

Sì. Assegna un audio incorporato a [Sound](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/sound/), imposta [SoundMode](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/soundmode/) su StartSound dall'enumerazione [TransitionSoundMode](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionsoundmode/), e abilita [SoundLoop](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/soundloop/). L'audio si ripete in loop fino al prossimo evento sonoro nella presentazione.

**Qual è il modo più veloce per applicare la stessa transizione a tutte le diapositive?**

Itera la collezione [Slides](https://reference.aspose.com/slides/net/aspose.slides/presentation/slides/) della presentazione e imposta il [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) della transizione di ogni diapositiva sullo stesso valore. Imposta eventuali opzioni di temporizzazione ed effetto nello stesso ciclo per mantenere un comportamento coerente tra le diapositive.

**Come posso verificare quale transizione è attualmente impostata su una diapositiva?**

Leggi la proprietà [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) dalla [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/) della diapositiva. Restituisce un valore dell'enumerazione [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/); None indica che non è applicata alcuna transizione.