---
title: Diaátmenetek kezelése prezentációkban .NET-ben
linktitle: Diaátmenet
type: docs
weight: 90
url: /hu/net/slide-transition/
keywords:
- diaátmenet
- diaátmenet hozzáadása
- diaátmenet alkalmazása
- fejlett diaátmenet
- Morph átmenet
- átmenet típusa
- átmeneti hatás
- PowerPoint
- OpenDocument
- prezentáció
- .NET
- C#
- Aspose.Slides
description: "Alkalmazza a diaátmeneteket, állítsa be az automatikus dia előrehaladást, és testre szabja a Morph és egyéb átmeneti hatásokat az Aspose.Slides for .NET segítségével."
---
## **Áttekintés**

A diavetítési átmenetek szabályozzák, hogyan jelennek meg a diák a diavetítés során. Az Aspose.Slides for .NET segítségével minden diához kiválaszthat egy átmeneti hatást, beállíthatja a haladást egérkattintással vagy időzítővel, és módosíthatja az adott hatáshoz tartozó beállításokat. Ez a cikk C# példákat használ az átmenetek alkalmazására, a pontos átmeneti időtartamok beállítására, a diák időzítésének kezelésére és egy Morph átmenet létrehozására két dia között. A példák bemutatják, hogyan menthetők a beállítások PPTX fájlba.

## **Diaátmenet hozzáadása**

Az átmenet alkalmazásához töltse be a bemutatót a [Presentation](https://reference.aspose.com/slides/net/aspose.slides/presentation/) osztállyal, és érje el a dia [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/) tulajdonságát. Állítsa be a [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) értékét a [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) felsorolás egyik értékére, majd mentse a bemutatót.

Az alábbi példa kör (Circle) átmenetet alkalmaz az első diára és fűrész (Comb) átmenetet a másodikra. Használjon egy `input.pptx` fájlt, amely legalább két diát tartalmaz.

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

## **Kerék átmenet**

Az [Spokes](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/spokes/) tulajdonság az [IWheelTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/) esetén szabályozza, hogy hány sugárirányú szektor fedje fel a cél diát. Állítsa a dia átmenet [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) értékét Wheel-re a [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) listából, mielőtt a [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/) elérésére [IWheelTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iwheeltransition/) formájában hivatkozik.

Ez a példa két azonos diapárt hoz létre: egy fekete diát, amelyet egy arany téglalapos dia követ. A cél diák 1 és 8 sugárszámmal rendelkeznek, ugyanazzal a [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) és egy 8 000 ezredmásodperces explicit [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) értékkel, hogy a különbség könnyen megfigyelhető legyen.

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

Nyissa meg a kimeneti bemutatót a PowerPointban, és indítsa el a diavetítést. Haladjon az 1. diáról a 2.-ra, majd a 3.-ról a 4.-re. A PowerPoint lejátszás során az 1-es sugárszám egy óramutató járásával megegyező mozdulattal fed fel; a 8-as szám nyolc sugárszektorral egyszerre. A cél tartalom és az átmenet időzítése azonos, így a különbség a felfedési szektorok száma.

## **Flythrough irányának és visszapattanásának beállítása**

Az cél dián állítsa be az átmenet [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) értékét `TransitionType.Flythrough`-ra, mielőtt a [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/) [IFlyThroughTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/) formában elérné. A kiválasztott típus határozza meg, mely beállítások állnak rendelkezésre. Állítsa a [Direction](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/direction/) értékét `In` vagy `Out`-ra a [TransitionInOutDirectionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitioninoutdirectiontype/) segítségével, hogy kiválassza az irányt. Engedélyezze a [HasBounce](https://reference.aspose.com/slides/net/aspose.slides.slideshow/iflythroughtransition/hasbounce/) beállítást, hogy a mozgás visszapattanást kapjon.

A példa egy téglalappal és egy körrel ellátott diát hoz létre, majd a párt klónozza. Mindkét átmenet az befelé irányt használja, és két másodpercig tart. Csak a második rendelkezik visszapattanással.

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

Nyissa meg a `flythrough.pptx` fájlt a PowerPointban, és nyomja meg a **F5**-öt a diavetítés indításához. Haladjon az 1. diáról a 2.-ra, hogy a visszapattanás nélküli mozgást lássa, majd a 3.-ról a 4.-re a visszapattanással együtt. A statikus dia képek csak a nyugalmi alakzatokat mutatják.

![Bal oldalon a befelé irányú Flythrough átmenet visszapattanás nélkül, jobb oldalon visszapattanással.](flythrough-bounce.gif)

## **Áttűnés feketén keresztül a Reveal átmenettel**

A cél dia átmenet típusát állítsa Reveal-re, majd a [IRevealTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/irevealtransition/) segítségével állítsa be a [ThroughBlack](https://reference.aspose.com/slides/net/aspose.slides.slideshow/irevealtransition/throughblack/) értékét. A példa egy türkiz színű forrás diát és egy korall színű cél diát hoz létre, majd mindkettőt klónozza, hogy össze tudja hasonlítani ugyanazt a kétmásodperces átmenetet a halványítás ki- és bekapcsolt állapotban.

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

Egy PowerPoint diavetítésben haladjon az 1. diáról a 2.-ra. A türkiz közvetlenül a korall színre tűnik el. Majd haladjon a 3. diáról a 4.-ra. A képernyő röviden majdnem feketévé válik, mielőtt a korall dia megjelenik. Mindkét dia megtartja eredeti háttérszínét.

Az alábbi sorok a PowerPointból származó képkockákat mutatják fél másodperces intervallumokban. Hasonlítsa össze minden sor középső képkockáját, hogy lássa a beállítás hatását.

![PowerPoint lejátszás ThroughBlack letiltva (felül) és engedélyezve (alul). Csak az alsó sor halad át közel feketébe.](reveal-through-black.png)

## **Speciális diaátmenet hozzáadása**

Beállíthatja, mennyi ideig marad a dia a képernyőn, és hogy egérkattintás előrehoz-e a diavetítést. A következő tulajdonságok szabályozzák ezt a viselkedést:

- [AdvanceOnClick](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceonclick/) lehetővé teszi a nézőnek, hogy egérkattintással lépjen előre.
- [AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/) automatikus előrehaladást engedélyez.
- [AdvanceAfterTime](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceaftertime/) meghatározza a késleltetést automatikus előrehaladás előtt, ezredmásodpercben.

Engedélyezze mind a kattintásos, mind az időzített előrehaladást, hogy a néző kattintással vagy a várakozással léphessen tovább. Ha csak az időzítőt akarja használni, állítsa a [AdvanceOnClick](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceonclick/) értékét `false`-ra. A késleltetés szabályozza, mikor lép előre a diavetítés; nem a vizuális átmeneti hatás időtartamát állítja be.

Ez a példa különböző hatásokat rendel az első három diához, és automatikus előrehaladást engedélyez 3, 5 és 7 másodperc után. Egérkattintással is előre lehet lépni ezeken a diákon. Használjon egy `input.pptx` fájlt, amely legalább három diát tartalmaz.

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

Ahhoz, hogy ellenőrizze, engedélyezve van-e az időzített előrehaladás, olvassa a [AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/) értékét. A tárolt késleltetés önmagában nem jelzi, hogy az időzítő aktív.

A következő példa megnyitja a fent mentett fájlt, jelentést készít minden engedélyezett időzítőről, és letiltja az automatikus előrehaladást azoknál a diákoknál, amelyek késleltetése több mint két másodperc. Engedélyezi a kattintást ezeken a diákon, és elmenti a frissített beállításokat.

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

## **Az átmeneti időzítés pontos szabályozása**

A [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) segítségével adhatja meg egy átmeneti hatás pontos hosszát ezredmásodpercben. A dia [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/) tulajdonsága ezeket a beállításokat a [ISlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/) révén teszi elérhetővé:

| Tulajdonság | Cél |
| --- | --- |
| [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) | Beállítja az átmeneti hatás időtartamát ezredmásodpercben. |
| [AdvanceAfterTime](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/advanceaftertime/) | Beállítja a késleltetést, mielőtt a dia automatikusan előrehalad, ezredmásodpercben. Az [AdvanceAfter](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/advanceafter/) engedélyezése aktiválja ezt az időzítőt. |
| [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) | Egy előre definiált sebességkategóriát választ a [TransitionSpeed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionspeed/): Lassú, Közepes vagy Gyors. Akkor használatos, ha nem adunk meg pontos időtartamot. |

A [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) csak az átmeneti hatást szabályozza; nem határozza meg, mennyi ideig látható a dia. Állítsa be külön az automatikus előrehaladási késleltetést. Ha nincs explicit időtartam megadva, az Aspose.Slides a hatás hosszát a átmenet típusa és a [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) értéke alapján határozza meg.

### **Azonos időtartam alkalmazása minden diára**

A következetes tempó érdekében alkalmazzon ugyanazt a hatást és pontos időtartamot minden diára. Ez a példa betölti a `input.pptx`-t, a [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) közül a Fade-et választja, és minden átmenetnek 750 ezredmásodperces időtartamot ad. Külön engedélyezi az automatikus előrehaladást 5 000 ezredmásodperc után, és letiltja az egérkattintásos előrehaladást, majd menti az eredményt PPTX-ként.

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

    // Állítsa be az automatikus előrehaladást a hatás időtartamától függetlenül.
    transition.AdvanceAfter = true;
    transition.AdvanceAfterTime = 5000;
    transition.AdvanceOnClick = false;
}

presentation.Save("precise-transitions.pptx", SaveFormat.Pptx);
```

### **Különböző időtartamok beállítása egyedi diákhoz**

Különböző diák különböző hatásidőtartamokat használhatnak. Például egy rövid átmenetet a címdiára és egy hosszabbat a szakasz bevezetőjére. Ez a példa 500 ezredmásodpercet állít be az első diára, és 1 200 ezredmásodpercet a másodikra. Használjon egy `input.pptx` fájlt, amely legalább két diát tartalmaz.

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

### **Átmenetek összehangolása animált kimenettel**

Animált [GIF](/slides/hu/net/convert-powerpoint-to-animated-gif/), [HTML5 prezentáció](/slides/hu/net/export-to-html5/) vagy [videó](/slides/hu/net/convert-powerpoint-to-video/) készítésekor állítsa be a pontos átmeneti időtartamokat exportálás előtt, hogy megfeleljenek a kívánt tempónak. Például használjon 600 ezredmásodperces halványítást a jelenetek között, és állítsa be minden dia előrehaladási késleltetését külön, hogy elegendő idő legyen a narrációnak vagy a tartalomnak.

GIF és videó esetén koherálja a kimeneti képkockasebességet a hatás időtartamával: 600 ezredmásodperc 30 fps mellett 18 képkockának felel meg. HTML5-ben engedélyezze a animált átmeneteket az export beállításokban. Ellenőrizze a kiválasztott export formátum által támogatott hatásokat és időzítési lehetőségeket, és tekintse meg az előzetes kimenetet a szinkronizáció biztosításához.

### **Létező átmeneti időtartam olvasása**

Olvassa be a [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) értékét, mielőtt módosítaná az átmenetet, hogy megállapítsa, van-e tárolt explicit érték. A `-1` érték azt jelenti, hogy nincs explicit időtartam; egy nem negatív érték a tárolt időtartamot ezredmásodpercben adja meg. A beállítatlan érték nem a számított lejátszási idő: az Aspose.Slides a átmenet típusát és a [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) értékét használja az időtartam meghatározásához. Egy átmenet típusának beállítása inicializálhat egy időtartamot, ezért először vizsgálja meg az eredeti beállításokat.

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

## **Morph átmenet**

A Morph átmenet animálja az egymást követő diákon lévő objektumok közti változásokat. Egy egyszerű Morph hatás létrehozásához klónozzon egy diát, mozgassa vagy átméretezze az objektumot a klónon, és alkalmazza a Morph átmenetet a második diához. Ez lehetővé teszi, hogy az átmenet a megfelelő objektumokat animálja az eredeti és módosított állapot között.

Az alábbi példa létrehoz egy téglalapot szöveggel, klónozza a diát, és megváltoztatja a téglalap helyét és méretét a klónon. Ezután a [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) felsorolásból a Morph-ot választja a második diához. Nyissa meg a mentett fájlt egy olyan prezentációs nézőben, amely támogatja a Morph-ot, hogy lássa a hatást egy diavetítés során.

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

## **Morph átmenet típusok**

A [TransitionMorphType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) felsorolás szabályozza, hogy a Morph hogyan párosítja és animálja a tartalmat:

- [ByObject](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) úgy kezeli, mintha minden alakzat egy önálló objektum lenne.
- [ByWord](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) szöveget animálja szavak szerint, ahol lehetséges.
- [ByChar](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionmorphtype/) szöveget animálja karakterek szerint, ahol lehetséges.

Állítsa be az átmenet [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) értékét Morph-ra, mielőtt a [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/) elérése megtörténik. Ezután a [IMorphTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/imorphtransition/) interfész áll rendelkezésre, amelynek a [MorphType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/imorphtransition/morphtype/) tulajdonsága választja ki a párosítási módot.

Ez a példa megnyitja az előző szakaszban létrehozott prezentációt, és a második diát úgy állítja be, hogy szavak alapján animálja a Morph-ot.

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
[![Morph egyező egységek ábrázolva egész alakzatként, egyes szavakként és egyes karakterekként.](visual-slide-transition-76bdbee41cb7.svg)](visual-slide-transition-76bdbee41cb7.svg)

*The Morph can match whole shapes, words or characters where possible. These boxes identify matching units rather than observed motion. The example selects ByWord on the second slide.*  
*Morph akár egész alakzatokat, szavakat vagy karaktereket is párosíthat, ahol lehetséges. Ezek a dobozok a párosítási egységeket jelölik, nem a látható mozgást. A példa a ByWord-ot választja a második diához.*

## **Átmeneti hatások beállítása**

Néhány átmenet további beállításokat kínál, például irányt vagy azt, hogy a hatás fekete képernyőn indul-e. A rendelkezésre álló opciók a választott átmenet [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) értékétől függenek. Előbb állítsa be a típust, majd használja a megfelelő interfészt a [Value](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/value/) segítségével.

Az alábbi példa egy Cut átmenetet alkalmaz az `input.pptx` első diájára. A [FromBlack](https://reference.aspose.com/slides/net/aspose.slides.slideshow/ioptionalblacktransition/fromblack/) beállítást az [IOptionalBlackTransition](https://reference.aspose.com/slides/net/aspose.slides.slideshow/ioptionalblacktransition/) segítségével állítja be, hogy az átmenet fekete képernyőről induljon.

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

## **GYIK**

**Megg tudom szabályozni egy diaátmenet lejátszási sebességét?**

Igen. Ha pontos hatásidőre van szüksége ezredmásodpercben, használja a [Duration](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/duration/) értéket. Ha egy előre definiált [TransitionSpeed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionspeed/) kategória—Lassú, Közepes vagy Gyors—elég, és nincs explicit időtartam megadva, használja a [Speed](https://reference.aspose.com/slides/net/aspose.slides.slideshow/slideshowtransition/speed/) értékét. Ezek a beállítások függetlenül szabályozzák az átmeneti hatást az automatikus előrehaladási késleltetéstől.

**Csatolhatok hangot egy átmenethez, és beállíthatom, hogy ismétlődjön?**

Igen. Rendeljen beágyazott hangot a [Sound](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/sound/) tulajdonsághoz, állítsa a [SoundMode](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/soundmode/) értékét StartSound-ra a [TransitionSoundMode](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitionsoundmode/) felsorolásból, és engedélyezze a [SoundLoop](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/soundloop/) lehetőséget. A hang addig ismétlődik, amíg a következő hangesemény a diavetítésben nem következik be.

**Mi a leggyorsabb módja annak, hogy ugyanazt az átmenetet alkalmazzam minden diára?**

Böngéssze végig a prezentáció [Slides](https://reference.aspose.com/slides/net/aspose.slides/presentation/slides/) gyűjteményét, és állítsa minden dia átmenet [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) értékét ugyanarra a értékre. Állítson be minden időzítési és hatás beállítást ugyanabban a ciklusban, hogy a viselkedés konzisztens maradjon a diák között.

**Hogyan ellenőrizhetem, melyik átmenet van jelenleg beállítva egy dián?**

Olvassa el a [Type](https://reference.aspose.com/slides/net/aspose.slides/islideshowtransition/type/) tulajdonságot a dia [SlideShowTransition](https://reference.aspose.com/slides/net/aspose.slides/ibaseslide/slideshowtransition/) értékéből. Ez egy [TransitionType](https://reference.aspose.com/slides/net/aspose.slides.slideshow/transitiontype/) felsorolás értékét adja vissza; a None azt jelenti, hogy nincs alkalmazva átmeneti hatás.