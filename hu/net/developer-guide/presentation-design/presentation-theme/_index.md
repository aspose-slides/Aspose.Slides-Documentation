---
title: Prezentációs témák kezelése .NET-ben
linktitle: Prezentációs téma
type: docs
weight: 10
url: /hu/net/presentation-theme/
keywords:
- PowerPoint téma
- prezentációs téma
- dia téma
- téma beállítása
- téma módosítása
- téma kezelése
- külső téma
- THMX
- téma szín
- kiegészítő paletta
- téma betűtípus
- téma stílus
- téma effektus
- PowerPoint
- OpenDocument
- prezentáció
- .NET
- C#
- Aspose.Slides
description: "Fő prezentációs témák az Aspose.Slides .NET-hez a PowerPoint fájlok létrehozásához, testreszabásához és konvertálásához egységes márkázással."
---
## **Bevezetés**

Egy prezentációs téma egy koordinált szín-, betűtípus-, háttérstílus-, kitöltés-, vonal- és effektuskészletet határoz meg. A témával tudatos objektumok ezekre a megosztott definíciókra hivatkoznak ahelyett, hogy minden vizuális tulajdonságot fix értékként tárolnának, így egy téma módosítása egyszerre több objektumot frissíthet.

In Aspose.Slides, a presentation-level theme is available through the [Presentation.MasterTheme](https://reference.aspose.com/slides/net/aspose.slides/presentation/mastertheme/) property. A presentation can also contain theme overrides at lower levels. A master can override the presentation theme through [MasterThemeManager.OverrideTheme](https://reference.aspose.com/slides/net/aspose.slides.theme/masterthememanager/overridetheme/), a layout can override its inherited theme through [BaseOverrideThemeManager.OverrideTheme](https://reference.aspose.com/slides/net/aspose.slides.theme/baseoverridethememanager/overridetheme/), and an individual slide can do the same. In practice, the effective theme for a slide is resolved through this inheritance chain: presentation theme, master override, layout override, and slide override.

![A téma összetevői: színek, betűtípusok, háttérstílusok és effektek](theme-constituents.png)

Az alábbi szakaszok bemutatják a leggyakoribb téma‑munkafolyamatokat: téma ellenőrzése, színek és betűtípusok módosítása, téma másolása vagy alkalmazása, háttér‑ és effektus‑stílusok frissítése, valamint a hatékony értékek lekérdezése az öröklődés és felülírások feloldása után.

## **Téma ellenőrzése**

A [MasterTheme](https://reference.aspose.com/slides/net/aspose.slides.theme/mastertheme/) objektum a téma [ColorScheme](https://reference.aspose.com/slides/net/aspose.slides.theme/mastertheme/colorscheme/), [FontScheme](https://reference.aspose.com/slides/net/aspose.slides.theme/mastertheme/fontscheme/), és [FormatScheme](https://reference.aspose.com/slides/net/aspose.slides.theme/mastertheme/formatscheme/) elemét teszi elérhetővé. A gyűjtemények ellenőrzése módosítás előtt különösen hasznos, ha a bemutató külső forrásból származik, mivel a stílusbejegyzések száma és tartalma változhat.

A következő példa beolvassa a fő téma tulajdonságait, és jelentést készít arról, hogy hány háttér‑, kitöltés‑, vonal‑ és effektus‑stílus tárolódik a témában:

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("input.pptx");
var theme = presentation.MasterTheme;

Console.WriteLine($"Theme name: {theme.Name}");
Console.WriteLine($"Accent 1: {theme.ColorScheme.Accent1.Color}");
Console.WriteLine($"Major Latin font: {theme.FontScheme.Major.LatinFont.FontName}");
Console.WriteLine($"Minor Latin font: {theme.FontScheme.Minor.LatinFont.FontName}");
Console.WriteLine($"Background fill styles: {theme.FormatScheme.BackgroundFillStyles.Count}");
Console.WriteLine($"Fill styles: {theme.FormatScheme.FillStyles.Count}");
Console.WriteLine($"Line styles: {theme.FormatScheme.LineStyles.Count}");
Console.WriteLine($"Effect styles: {theme.FormatScheme.EffectStyles.Count}");
```

Ha egy fájl több mestert használ, ne feltételezd, hogy minden dia ugyanazzal a hatékony témával rendelkezik. Ellenőrizd a diára vonatkozó mestert, és használd az alább bemutatott hatékony‑téma munkafolyamatot, ha elrendezési vagy dia‑felülírások lehetnek jelen.

### **Hatékony kitöltési és vonalstílusok lekérdezése egy adott színhez**

A téma‑stílusok összehasonlításához anélkül, hogy alakzatokra alkalmaznád őket, hívd a [CreateThemeEffective](https://reference.aspose.com/slides/net/aspose.slides.theme/baseoverridethememanager/createthemeeffective/) metódust a dia témakezelőjén. Használd a kapott téma [FormatScheme](https://reference.aspose.com/slides/net/aspose.slides.theme/ithemeeffectivedata/formatscheme/) elemét a [GetFillStyles](https://reference.aspose.com/slides/net/aspose.slides.theme/iformatschemeeffectivedata/getfillstyles/) és a [GetLineStyles](https://reference.aspose.com/slides/net/aspose.slides.theme/iformatschemeeffectivedata/getlinestyles/) hívásokhoz.

Mindkét metódus a `styleColor` paraméterrel oldja fel a színfüggő értékeket. A téma transzformációkat alkalmazhat, hogy világosabb vagy sötétebb árnyalatokat állítson elő. A rögzített színek változatlanok maradhatnak.

A következő példa összehasonlítja egy új prezentáció alapértelmezett témájának kitöltési és vonalstílusait piros és kék színnel:

```csharp
using System;
using System.Drawing;
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var theme = slide.ThemeManager.CreateThemeEffective();
var scheme = theme.FormatScheme;

foreach (var styleColor in new[] { Color.Red, Color.Blue })
{
    Console.WriteLine($"Style color: {styleColor.Name}");

    foreach (var fill in scheme.GetFillStyles(styleColor))
    {
        Console.WriteLine($"Fill type: {fill.FillType}");

        if (fill.FillType == FillType.Solid)
            Console.WriteLine($"  Color: {fill.SolidFillColor}");
        else if (fill.FillType == FillType.Gradient)
        {
            foreach (var stop in fill.GradientFormat.GradientStops)
                Console.WriteLine($"  Gradient stop color: {stop.Color}");
        }
    }

    foreach (var line in scheme.GetLineStyles(styleColor))
    {
        var fill = line.FillFormat;
        Console.WriteLine($"Line width: {line.Width} pt, fill type: {fill.FillType}");

        if (fill.FillType == FillType.Solid)
            Console.WriteLine($"  Color: {fill.SolidFillColor}");
        else if (fill.FillType == FillType.Gradient)
        {
            foreach (var stop in fill.GradientFormat.GradientStops)
                Console.WriteLine($"  Gradient stop color: {stop.Color}");
        }
    }
}
```

Az alapértelmezett témában a pirosról kékre váltás megváltoztatja a szilárd kitöltési színeket, a színátmenet‑állomás színeket és a vonal színeket. A vonalvastagságok változatlanok maradnak: 0,75, 2 és 3 pont. Más témák más eredményeket adhatnak.

Ezek a metódusok a hatékony téma‑stílusokat vizsgálják anélkül, hogy a témát módosítanák vagy alakzatokra alkalmaznák a stílusokat. A helyi formázás felülírhatja ezeket a stílusokat. Egy alakzat végső megjelenésének ellenőrzéséhez lásd a [Shape Effective Properties](/slides/hu/net/shape-effective-properties/).

## **Téma színeinek módosítása**

A témával tudatos kitöltések, vonalak és szövegek a [SchemeColor](https://reference.aspose.com/slides/net/aspose.slides/schemecolor/) felsorlatból származó logikai színre hivatkozhatnak. Amikor módosítod a megfelelő bejegyzést a téma [IColorScheme](https://reference.aspose.com/slides/net/aspose.slides.theme/icolorscheme/) elemében, minden objektum, amely még mindig a téma színre hivatkozik, az új értéknek megfelelően kerül feloldásra. Az RGB‑színnel közvetlenül megadott objektumok nem változnak a téma‑szín frissítésekor.

A következő végponttól‑végpontig tartó példa egy `Accent4`‑et használó alakzatot hoz létre, a téma `Accent4` színét pirosra állítja, elmenti a prezentációt, újra megnyitja, és kiírja a hatékony kitöltési színt:

```csharp
using System;
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 10, 10, 100, 100);
shape.FillFormat.FillType = FillType.Solid;
shape.FillFormat.SolidFillColor.SchemeColor = SchemeColor.Accent4;

presentation.MasterTheme.ColorScheme.Accent4.Color = Color.Red;
presentation.Save("theme-color.pptx", SaveFormat.Pptx);

using var savedPresentation = new Presentation("theme-color.pptx");
var savedSlide = savedPresentation.Slides[0];
var savedShape = savedSlide.Shapes[0];
var effectiveFill = savedShape.FillFormat.GetEffective();
Console.WriteLine($"Effective fill color: {effectiveFill.SolidFillColor}");
```

Mivel a téglalap továbbra is a `Accent4`‑hez van kapcsolva, a látható színe pirosra változik a téma módosítása után. Ha a sémaszínt közvetlen színre cseréled az alakzaton, a későbbi `Accent4`‑változások már nem befolyásolják azt a kitöltést.

### **Színek használata a kiegészítő palettáról**

A PowerPoint a téma szín alapján világosabb és sötétebb változatokat hoz létre színtranszformációk alkalmazásával. Az Aspose.Slides ezeket a transzformációkat a [ColorTransformOperation](https://reference.aspose.com/slides/net/aspose.slides/colortransformoperation/) segítségével teszi elérhetővé.

![Alap téma színek és a kiegészítő palettáról generált világosabb és sötétebb színek](additional-palette-colors.png)

**1** – Alap téma színek.

**2** – Az alap téma színekből előállított világosabb és sötétebb változatok.

A következő példa hat téglalapot hoz létre `Accent4` alapján, ötön alkalmaz szín‑luminancia transzformációkat, majd elmenti az eredményt:

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var shape1 = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 10, 10, 50, 50);
shape1.FillFormat.FillType = FillType.Solid;
shape1.FillFormat.SolidFillColor.SchemeColor = SchemeColor.Accent4;

var shape2 = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 10, 70, 50, 50);
shape2.FillFormat.FillType = FillType.Solid;
shape2.FillFormat.SolidFillColor.SchemeColor = SchemeColor.Accent4;
shape2.FillFormat.SolidFillColor.ColorTransform.Add(ColorTransformOperation.MultiplyLuminance, 0.2f);
shape2.FillFormat.SolidFillColor.ColorTransform.Add(ColorTransformOperation.AddLuminance, 0.8f);

var shape3 = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 10, 130, 50, 50);
shape3.FillFormat.FillType = FillType.Solid;
shape3.FillFormat.SolidFillColor.SchemeColor = SchemeColor.Accent4;
shape3.FillFormat.SolidFillColor.ColorTransform.Add(ColorTransformOperation.MultiplyLuminance, 0.4f);
shape3.FillFormat.SolidFillColor.ColorTransform.Add(ColorTransformOperation.AddLuminance, 0.6f);

var shape4 = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 10, 190, 50, 50);
shape4.FillFormat.FillType = FillType.Solid;
shape4.FillFormat.SolidFillColor.SchemeColor = SchemeColor.Accent4;
shape4.FillFormat.SolidFillColor.ColorTransform.Add(ColorTransformOperation.MultiplyLuminance, 0.6f);
shape4.FillFormat.SolidFillColor.ColorTransform.Add(ColorTransformOperation.AddLuminance, 0.4f);

var shape5 = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 10, 250, 50, 50);
shape5.FillFormat.FillType = FillType.Solid;
shape5.FillFormat.SolidFillColor.SchemeColor = SchemeColor.Accent4;
shape5.FillFormat.SolidFillColor.ColorTransform.Add(ColorTransformOperation.MultiplyLuminance, 0.75f);

var shape6 = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 10, 310, 50, 50);
shape6.FillFormat.FillType = FillType.Solid;
shape6.FillFormat.SolidFillColor.SchemeColor = SchemeColor.Accent4;
shape6.FillFormat.SolidFillColor.ColorTransform.Add(ColorTransformOperation.MultiplyLuminance, 0.5f);

presentation.Save("theme-color-palette.pptx", SaveFormat.Pptx);
```

Ezek a változatok a téma szín alapján maradnak. Ha a `Accent4` később változik, a transzformált színek az új `Accent4` értékből kerülnek újraszámításra.

### **A `SchemeColor` értékek leképezése az `IColorScheme` helyekre**

A [SchemeColor](https://reference.aspose.com/slides/net/aspose.slides/schemecolor/) felsorlat a `Text1`, `Background1`, `Text2` és `Background2` értékeket használja, míg az [IColorScheme](https://reference.aspose.com/slides/net/aspose.slides.theme/icolorscheme/) ugyanezeket a témahelyeket `Dark1`, `Light1`, `Dark2` és `Light2` néven exponálja. A leképezés rögzített:

* `Text1` = `Dark1`
* `Background1` = `Light1`
* `Text2` = `Dark2`
* `Background2` = `Light2`

Ezek ugyanazoknak a témahelyeknek alternatív nevei; nem dinamikusan átalakított értékek.

## **Téma betűtípusainak módosítása**

Egy téma betűtípus‑sémája fő betűtípus‑készletet tartalmaz a címsorokhoz és kisebb betűtípus‑készletet a törzsszöveghez. A [FontScheme.Major](https://reference.aspose.com/slides/net/aspose.slides.theme/fontscheme/major/) és a [FontScheme.Minor](https://reference.aspose.com/slides/net/aspose.slides.theme/fontscheme/minor/) tulajdonságok ezeknek a készleteknek a hozzáférését biztosítják.

PowerPoint‑kompatibilis téma‑betűtípus azonosítók használhatók a szövegformázásban:

* `+mn-lt` – Body Font Latin (Minor Latin Font)
* `+mj-lt` – Heading Font Latin (Major Latin Font)
* `+mn-ea` – Body Font East Asian (Minor East Asian Font)
* `+mj-ea` – Heading Font East Asian (Major East Asian Font)
* `+mn-cs` – Body Font Complex Script (Minor Complex Script Font)
* `+mj-cs` – Heading Font Complex Script (Major Complex Script Font)

A következő példa egy címsort hoz létre, amely a fő latin téma‑betűtípust használja, és egy törzssorát, amely a kisebb latin téma‑betűtípust használja. Ezután megváltoztatja a téma betűtípusait, és elmenti az eredményt:

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var heading = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 40, 40, 500, 60);
heading.TextFrame.Text = "Theme heading";
heading.TextFrame.Paragraphs[0].Portions[0].PortionFormat.LatinFont = new FontData("+mj-lt");

var body = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 40, 120, 500, 60);
body.TextFrame.Text = "Theme body text";
body.TextFrame.Paragraphs[0].Portions[0].PortionFormat.LatinFont = new FontData("+mn-lt");

presentation.MasterTheme.FontScheme.Major.LatinFont = new FontData("Aptos Display");
presentation.MasterTheme.FontScheme.Minor.LatinFont = new FontData("Arial");

presentation.Save("theme-fonts.pptx", SaveFormat.Pptx);
```

A címsor a fő betűtípust, a törzsszöveg a kisebb betűtípust követi. Az explicit betűtípus‑névvel megadott szöveg nem vált automatikusan, ha a téma betűtípus‑sémája változik.

A fő és kisebb betűtípus‑gyűjtemények tartalmazhatnak betűtípus‑leképezéseket az egyes írásrendszerekhez, például cirill, arab, japán, grúz és thaana. Ezek ellenőrzéséhez, hozzáadásához, cseréjéhez vagy eltávolításához lásd a [Script-Specific Theme Fonts](/slides/hu/net/script-specific-font-mappings/).

{{% alert color="info" title="Tip" %}}
További információk a prezentáció betűtípusairól a [PowerPoint Fonts](/slides/hu/net/powerpoint-fonts/) oldalon találhatók.
{{% /alert %}}

### **Téma betűtípus hivatkozások feloldása**

Szöveg ellenőrzésekor az [IFontData.FontName](https://reference.aspose.com/slides/net/aspose.slides/ifontdata/fontname/) tartalmazhat téma‑hivatkozást, például `+mn-lt`, a betűcsaládnév helyett. Hívd a [IFontData.GetFontName](https://reference.aspose.com/slides/net/aspose.slides/ifontdata/getfontname/) metódust a megfelelő [IThemeEffectiveData](https://reference.aspose.com/slides/net/aspose.slides.theme/ithemeeffectivedata/) segítségével a hivatkozás feloldásához. A `+mj` és `+mn` előtagok a fő illetve kisebb betűtípus‑készleteket választják; a `-lt`, `-ea` és `-cs` utótagok a latin, kelet‑ázsiai és komplex írásrendszer betűtípusaikat.

A hatékony témát a [IThemeable.CreateThemeEffective](https://reference.aspose.com/slides/net/aspose.slides.theme/ithemeable/createthemeeffective/) metódussal nyerheted ki azon objektumon, amelynek a témája a vizsgált szövegre vonatkozik. Általános szöveg egy dián esetén használd a `slide.CreateThemeEffective()`‑t, hogy a kontextus tartalmazza a dia örökölt témáját és helyi felülírásait. Ha egy elrendezést vagy mestert ellenőrzöl, használd annak saját hatékony témáját. Ne feltételezd, hogy az első mester témája minden diára érvényes.

A következő példa egy `+mn-lt` hivatkozással ellátott szövegrészt hoz létre. A diaszerkezet betűtípus‑sémáját az [IOverrideTheme.InitFontSchemeFromInherited](https://reference.aspose.com/slides/net/aspose.slides.theme/ioverridetheme/initfontschemefrominherited/) metódussal inicializálja, és a fő és kisebb latin családokat `Arial`‑ra és `Calibri`‑ra állítja, így a bemenet fájl nélkül is reprodukálható eredményt kapunk.

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var theme = slide.ThemeManager.OverrideTheme;
theme.InitFontSchemeFromInherited();
theme.FontScheme.Major.LatinFont = new FontData("Arial");
theme.FontScheme.Minor.LatinFont = new FontData("Calibri");

var shape = slide.Shapes.AddAutoShape(ShapeType.Rectangle, 20, 20, 400, 60);
shape.TextFrame.Text = "Text using the minor theme font";

var portion = shape.TextFrame.Paragraphs[0].Portions[0];
portion.PortionFormat.LatinFont = new FontData("+mn-lt");

var font = portion.PortionFormat.LatinFont;
var effectiveTheme = slide.CreateThemeEffective();
Console.WriteLine($"{font.FontName} -> {font.GetFontName(effectiveTheme)}");

var explicitFont = new FontData("Verdana");
Console.WriteLine($"{explicitFont.FontName} -> {explicitFont.GetFontName(effectiveTheme)}");
```

A kimenet `+mn-lt -> Calibri` majd `Verdana -> Verdana`. A tárolt hivatkozás változatlan marad, míg egy explicit családnév változatlanul visszatér. Ha a rész `+mj-lt`‑t használt volna, akkor `Arial`‑ra oldódna fel ebben a témában.

A téma‑hivatkozás feloldása meghatározza a téma által megadott betűcsaládot. Nem ellenőrzi a betűk elérhetőségét vagy azt, hogy a renderelés során melyik betűfájl kerül végül felhasználásra. Lásd a [Font Selection Sequence](/slides/hu/net/font-selection-sequence/) és a [Font Substitution](/slides/hu/net/font-substitution/) szekciókat a külön lépésekhez.

## **Téma másolása vagy alkalmazása**

Az alábbi munkafolyamatok különböző téma‑kapcsolatos problémákat oldanak meg.

### **Külső téma alkalmazása a mesterhez tartozó diákra**

Használd a [IMasterSlide.ApplyExternalThemeToDependingSlides](https://reference.aspose.com/slides/net/aspose.slides/imasterslide/applyexternalthemetodependingslides/) metódust, ha egy PowerPoint témafájlt (`.thmx`) szeretnél alkalmazni, és minden olyan diát újra stilizálni, amely egy adott mesterhez tartozik. Válaszd ki a mestert a [Presentation.Masters](https://reference.aspose.com/slides/net/aspose.slides/presentation/masters/) gyűjteményből, amely a [IMasterSlideCollection](https://reference.aspose.com/slides/net/aspose.slides/imasterslidecollection/)‑t valósítja meg, majd add át a téma fájl útvonalát a metódusnak.

A metódus a következő műveleteket hajtja végre:

1. Létrehoz egy új mester‑diát a kiválasztott mester alapján.
1. Alkalmazza a külső témát az új mesterre.
1. Az új mestert hozzárendeli minden diához, amely korábban a kiválasztott mesterhez tartozott.
1. Visszaadja az újonnan létrehozott [IMasterSlide](https://reference.aspose.com/slides/net/aspose.slides/imasterslide/)‑t.

A következő példa egy külső témát alkalmaz a diákra, amelyek az első mesterhez tartoznak, elmenti a prezentációt, majd újra megnyitja az eredményt:

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("presentation.pptx");
var selectedMaster = presentation.Masters[0];

var themedMaster = selectedMaster.ApplyExternalThemeToDependingSlides("corporate-theme.thmx");
Console.WriteLine($"Created master: {themedMaster.Name}");

presentation.Save("presentation-with-external-theme.pptx", SaveFormat.Pptx);
```

Egy érvénytelen, sérült vagy nem támogatott téma [PptxException](https://reference.aspose.com/slides/net/aspose.slides/pptxexception/) vagy valamelyik formátum‑specifikus alosztályt okozhat. Érvényesítsd a felhasználók által megadott elérési úttal, kezeld a fájlrendszer‑hozzáférési hibákat, és csak a téma sikeres alkalmazása után mentsd el a prezentációt.

Csak a kiválasztott mesterhez tartozó diák kerülnek átállításra. Más mesterekhez tartozó diák megtartják meglévő mestereiket és témáikat. A téma‑tudatos színek, betűtípusok, kitöltések, vonalak, háttér‑ és effektus‑elemek az új külső témához igazodnak. A közvetlenül hozzárendelt színek, betűtípusok, kitöltések és egyéb explicit formázások változatlanok maradhatnak. Az elrendezés‑szintű és dia‑szintű felülírások szintén felülírhatják az új mesterből öröklött értékeket.

A téma hivatkozhat olyan betűtípusokra, amelyek nincsenek jelen a futtatási környezetben. A konzisztens megjelenítés és export érdekében telepítsd a szükséges betűtípusokat, biztosítsd őket [egyedi betűtípus‑források](/slides/hu/net/custom-font/) révén, vagy konfiguráld a [betűtípus‑helyettesítést](/slides/hu/net/font-substitution/).

Ez egy közvetlen mester‑szintű munkafolyamat: a metódus egy `.thmx` fájl elérési útját fogadja, és nem igényel manuális dia‑ vagy elrendezés‑szintű téma‑felülírások létrehozását.

### **Különböző külső témák alkalmazása több mesteres prezentációban**

Ha a releváns mester előre nem ismert, szerezd meg egy reprezentatív dia segítségével a [ISlide.LayoutSlide](https://reference.aspose.com/slides/net/aspose.slides/islide/layoutslide/) és a [ILayoutSlide.MasterSlide](https://reference.aspose.com/slides/net/aspose.slides/ilayoutslide/masterslide/) segítségével. Mentsd el az eredeti mester‑hivatkozásokat, mielőtt bármelyik témát alkalmaznád, mivel minden hívás egy új mestert hoz létre a prezentációban.

A következő példa két szakaszból származó diák segítségével megkeresi a mestereket, és mindkét csoporthoz külön‑külön külső témát alkalmaz:

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("multi-master-presentation.pptx");

if (presentation.Slides.Count < 5)
{
    Console.WriteLine("The presentation does not contain the expected representative slides.");
}
else
{
    var firstGroupMaster = presentation.Slides[0].LayoutSlide.MasterSlide;
    var secondGroupMaster = presentation.Slides[4].LayoutSlide.MasterSlide;

    if (ReferenceEquals(firstGroupMaster, secondGroupMaster))
    {
        Console.WriteLine("The representative slides use the same master.");
    }
    else
    {
        var firstThemedMaster = firstGroupMaster.ApplyExternalThemeToDependingSlides("blue-theme.thmx");
        var secondThemedMaster = secondGroupMaster.ApplyExternalThemeToDependingSlides("green-theme.thmx");

        Console.WriteLine($"First themed master: {firstThemedMaster.Name}");
        Console.WriteLine($"Second themed master: {secondThemedMaster.Name}");

        presentation.Save("multi-master-with-external-themes.pptx", SaveFormat.Pptx);
    }
}
```

Az első hívás csak az `firstGroupMaster`‑hez tartozó diákokra hat, a második csak a `secondGroupMaster`‑hez tartozó diákokra. A többi mesterhez tartozó diákok nincsenek újra stilizálva.

### **Forrás téma megőrzése diák mozgatásakor**

Ha egy diát egy másik prezentációba szeretnél áthelyezni, és megőrizni az eredeti dizájnt, klónozd a forrás mestert a célprezentációba az [IMasterSlideCollection.AddClone](https://reference.aspose.com/slides/net/aspose.slides/imasterslidecollection/addclone/) segítségével, majd a diát a [ISlideCollection.AddClone](https://reference.aspose.com/slides/net/aspose.slides/islidecollection/addclone/) és a klónozott mesterrel klónozd. Ez együtt szállítja a mestert, az elrendezéseket és a kapcsolódó témát.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var source = new Presentation("source-theme.pptx");
using var target = new Presentation("target.pptx");

var sourceSlide = source.Slides[0];

var sourceMaster = sourceSlide.LayoutSlide.MasterSlide;
var clonedMaster = target.Masters.AddClone(sourceMaster);
target.Slides.AddClone(sourceSlide, clonedMaster, true);

target.Save("theme-preserved.pptx", SaveFormat.Pptx);
```

Ez a leginkább ajánlott megoldás, ha a forrás dia meg kell, hogy maradjon azonos megjelenésű a célba. A tartalom egyszerű klónozása egy nem kapcsolódó cél‑mesterre megváltoztathatja a téma‑vezérelt színeket, betűtípusokat, háttereket és effekteket.

### **Téma értékek alkalmazása meglévő diára**

Ha a cél‑dia a jelenlegi mesteren és elrendezésen marad, inicializálj egy dia‑szintű felülírást a forrás témából. A [OverrideTheme.InitColorSchemeFrom](https://reference.aspose.com/slides/net/aspose.slides.theme/overridetheme/initcolorschemefrom/), a [OverrideTheme.InitFontSchemeFrom](https://reference.aspose.com/slides/net/aspose.slides.theme/overridetheme/initfontschemefrom/) és a [OverrideTheme.InitFormatSchemeFrom](https://reference.aspose.com/slides/net/aspose.slides.theme/overridetheme/initformatschemefrom/) metódusok a három fő téma‑komponenst másolják a felülírásba.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var source = new Presentation("source-theme.pptx");
using var target = new Presentation("target.pptx");

var targetSlide = target.Slides[0];
var overrideTheme = targetSlide.ThemeManager.OverrideTheme;
overrideTheme.InitColorSchemeFrom(source.MasterTheme.ColorScheme);
overrideTheme.InitFontSchemeFrom(source.MasterTheme.FontScheme);
overrideTheme.InitFormatSchemeFrom(source.MasterTheme.FormatScheme);

target.Save("theme-applied-to-slide.pptx", SaveFormat.Pptx);
```

Ez megváltoztatja a dia által használt témát anélkül, hogy a többi diára öröklött témát módosítaná. A helyi felülírás eltávolításához és az örökölt értékek visszaállításához hívd a [OverrideTheme.Clear](https://reference.aspose.com/slides/net/aspose.slides.theme/overridetheme/clear/)‑t.

### **Téma felülírás alkalmazása az elrendezésre**

Egy elrendezés‑szintű felülírás az arra alapuló diákra hat, hacsak egy adott dia saját felülírást nem tartalmaz. Ugyanezeket az inicializáló metódusokat használhatod az elrendezés [LayoutSlideThemeManager](https://reference.aspose.com/slides/net/aspose.slides.theme/layoutslidethememanager/)‑jén keresztül:

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var source = new Presentation("source-theme.pptx");
using var target = new Presentation("target.pptx");

var targetLayout = target.Slides[0].LayoutSlide;
var overrideTheme = targetLayout.ThemeManager.OverrideTheme;
overrideTheme.InitColorSchemeFrom(source.MasterTheme.ColorScheme);
overrideTheme.InitFontSchemeFrom(source.MasterTheme.FontScheme);
overrideTheme.InitFormatSchemeFrom(source.MasterTheme.FormatScheme);

target.Save("theme-applied-to-layout.pptx", SaveFormat.Pptx);
```

Használj mester‑ vagy prezentáció‑szintű témát, ha sok elrendezésnek és diáknak közös alaptárgyra van szüksége, egy elrendezés‑felülírást, ha egy elrendezés‑családnak más stílusra van szüksége, és csak diákszintű felülírást a valódi kivételekhez. A túlzott diákszintű felülírások megnehezítik a későbbi globális téma‑változtatások előrejelzését.

## **Téma háttérstílusainak frissítése**

A téma háttér‑kitöltései a [FormatScheme.BackgroundFillStyles](https://reference.aspose.com/slides/net/aspose.slides.theme/formatscheme/backgroundfillstyles/)‑ben tárolódnak. A PowerPoint a felhasználói felületen több háttér‑választást mutathat, mint a gyűjteményben fizikailag tárolt kitöltés‑definíciók száma, mivel a UI kombinálhatja a téma‑kitöltéseket téma‑színekkel és egyéb stílus‑hivatkozásokkal.

![PowerPoint háttérstílus galéria egy prezentációs témához](presentation-design_8.png)

Mielőtt háttér‑stílust használnál, ellenőrizd a tárolt gyűjteményt és az aktuális [Background.StyleIndex](https://reference.aspose.com/slides/net/aspose.slides/background/styleindex/)-et. A `StyleIndex` a `0`‑t használja a témamentes kitöltéshez; a pozitív értékek téma‑háttér‑stílus hivatkozások. Ez eltér attól, amikor a .NET gyűjteményt közvetlenül indexelik, ahol a `[0]` az első tárolt elemet jelenti. Ne feltételezd, hogy minden prezentáció ugyanannyi háttér‑kitöltés‑stílussal rendelkezik.

A következő példa a rendelkezésre álló háttér‑kitöltés számát jelenti, egy témaközös háttér‑hivatkozást rendeli az első mesterhez, és elmenti a prezentációt:

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("input.pptx");

var backgroundStyles = presentation.MasterTheme.FormatScheme.BackgroundFillStyles;
Console.WriteLine($"Background fill styles: {backgroundStyles.Count}");

if (backgroundStyles.Count == 0)
{
    throw new InvalidOperationException("The presentation theme does not contain background fill styles.");
}

presentation.Masters[0].Background.Type = BackgroundType.Themed;
presentation.Masters[0].Background.StyleIndex = 1;

presentation.Save("theme-background.pptx", SaveFormat.Pptx);
```

A látható eredmény a mester által hivatkozott téma‑bejegyzéstől és az elrendezés‑ vagy dia‑szintű háttér‑felülírásoktól függ. Ha egy dia saját háttért használ, csak a mester háttérének módosítása nem biztos, hogy megváltoztatja azt. Használd a [Background.GetEffective](https://reference.aspose.com/slides/net/aspose.slides/background/geteffective/)‑t, ha a végső háttérre van szükséged az öröklődés alkalmazása után.

{{% alert color="warning" title="Warning" %}}
Ne kezeld a `StyleIndex`‑et null‑alapú gyűjtemény‑indexként. Kerüld a stílus számának egy fájlból való hard‑kódolását, és annak egy másik fájlban való felhasználását; a téma‑stílus‑definíciók prezentációnként eltérnek.
{{% /alert %}}

{{% alert color="info" title="Tip" %}}
A közvetlen háttér‑formázáshoz és háttér‑öröklődéshez lásd a [Presentation Background](/slides/hu/net/presentation-background/).
{{% /alert %}}

## **Téma effektusainak frissítése**

Egy téma formátum‑sémája külön [FillStyles](https://reference.aspose.com/slides/net/aspose.slides.theme/formatscheme/fillstyles/), [LineStyles](https://reference.aspose.com/slides/net/aspose.slides.theme/formatscheme/linestyles/), és [EffectStyles](https://reference.aspose.com/slides/net/aspose.slides.theme/formatscheme/effectstyles/) gyűjteményt tartalmaz. A tipikus Office‑témák gyakran három fő stílus‑bejegyzést tartalmaznak, amelyek vizuálisan a finom, mérsékelt és intenzív formázásnak felelnek meg, de a kódban mindig ellenőrizd a gyűjteményeket, ne feltételezd a rögzített számot.

![Finom, mérsékelt és intenzív témaeffektek ugyanazon alakzaton alkalmazva](presentation-design_10.png)

C#‑ban a gyűjtemények indexelése null‑alapú: a `[0]` az első tárolt stílus, a `[2]` a harmadik. Egy alakzat stílus‑hivatkozási indexei külön koncepciót képeznek, amelyet az [IShapeStyle](https://reference.aspose.com/slides/net/aspose.slides/ishapestyle/) exponál. Egy téma‑stílus módosítása azokra az alakzatokra hat, amelyek arra hivatkoznak; a közvetlen formázással rendelkező alakzatok változatlanok maradhatnak.

A következő példa ellenőrzi, hogy a szükséges stílus‑bejegyzések léteznek-e, megváltoztatja az első vonal‑stílust, a harmadik kitöltési‑stílust, engedélyezi a külső árnyékot a harmadik effektus‑stílusban, majd elmenti az eredményt:

```csharp
using System;
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("Subtle_Moderate_Intense.pptx");
var formatScheme = presentation.MasterTheme.FormatScheme;

if (formatScheme.LineStyles.Count < 1 || formatScheme.FillStyles.Count < 3 || formatScheme.EffectStyles.Count < 3)
{
    throw new InvalidOperationException("The theme does not contain the style entries required by this example.");
}

formatScheme.LineStyles[0].FillFormat.FillType = FillType.Solid;
formatScheme.LineStyles[0].FillFormat.SolidFillColor.Color = Color.Red;
formatScheme.FillStyles[2].FillType = FillType.Solid;
formatScheme.FillStyles[2].SolidFillColor.Color = Color.ForestGreen;
formatScheme.EffectStyles[2].EffectFormat.EnableOuterShadowEffect();
formatScheme.EffectStyles[2].EffectFormat.OuterShadowEffect.Distance = 10f;

presentation.Save("theme-effects.pptx", SaveFormat.Pptx);
```

A megfelelő slotokra hivatkozó alakzatok esetén az első téma‑vonal‑stílus pirosra változik, a harmadik téma‑kitöltés‑stílus szilárd erdei zöldre, a harmadik effektus‑stílus pedig 10 pont távolságú külső árnyékot kap. A pontos vizuális eredmény továbbra is attól függ, hogy melyik stílus‑slotokra hivatkoznak az alakzatok, és hogy a közvetlen formázás felülírja‑e a témát.

![Témaeffektus‑stílusok a vonal‑, kitöltés‑ és árnyék‑beállítások módosítása után](presentation-design_11.png)

## **Téma kitöltési és vonalstílusainak kiválasztása alakzatra**

Egy alakzat önállóan választhatja ki kitöltését és keretét a [FillStyleIndex](https://reference.aspose.com/slides/net/aspose.slides/ishapestyle/fillstyleindex/) és a [LineStyleIndex](https://reference.aspose.com/slides/net/aspose.slides/ishapestyle/linestyleindex/) segítségével. Mindkét tulajdonság esetén az `1` index az adott téma‑gyűjtemény első bejegyzését (`FillStyles[0]` vagy `LineStyles[0]`) választja, az `2` index a másodikat.

A következő példa két kitöltési‑stílust (arany és égkék) és két vonal‑stílust (sötétkék 6 pt‑vel és sötétvörös 12 pt‑vel) hoz létre az új prezentáció alapértelmezett témájában. A diát három szakaszban menti, hogy PowerPoint‑ban összehasonlíthasd az eredményeket.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var styles = presentation.MasterTheme.FormatScheme;

var goldFill = styles.FillStyles[0];
goldFill.FillType = FillType.Solid;
goldFill.SolidFillColor.Color = Color.Gold;
var blueFill = styles.FillStyles[1];
blueFill.FillType = FillType.Solid;
blueFill.SolidFillColor.Color = Color.SkyBlue;

var thinLine = styles.LineStyles[0];
thinLine.FillFormat.FillType = FillType.Solid;
thinLine.FillFormat.SolidFillColor.Color = Color.DarkBlue;
thinLine.Width = 6;
var thickLine = styles.LineStyles[1];
thickLine.FillFormat.FillType = FillType.Solid;
thickLine.FillFormat.SolidFillColor.Color = Color.DarkRed;
thickLine.Width = 12;

var shapes = presentation.Slides[0].Shapes;
var left = shapes.AddAutoShape(ShapeType.Rectangle, 100, 205, 200, 130);
var right = shapes.AddAutoShape(ShapeType.Rectangle, 420, 205, 200, 130);
left.ShapeStyle.FillStyleIndex = 1;
right.ShapeStyle.FillStyleIndex = 2;
left.ShapeStyle.LineStyleIndex = 1;
right.ShapeStyle.LineStyleIndex = 1;
presentation.Save("01-initial.pptx", SaveFormat.Pptx);

right.ShapeStyle.LineStyleIndex = 2;
presentation.Save("02-line-changed.pptx", SaveFormat.Pptx);

goldFill.SolidFillColor.Color = Color.SeaGreen;
presentation.Save("03-theme-changed.pptx", SaveFormat.Pptx);
```

| Kezdeti stílusok | Jobb keret módosítása | Első téma‑kitöltés szerkesztése |
|:---:|:---:|:---:|
| ![Arany és égkék téglalapok megfelelően vékony sötétkék kerettel](theme-style-initial.png) | ![Az égkék téglalap most vastag sötétvörös kerettel rendelkezik](theme-style-line-changed.png) | ![A bal téglalap most zöld, a keretek változatlanok](theme-style-fill-changed.png) |

Egy másik vonal‑stílus kiválasztása csak a jobb téglalap keretét változtatja. Az első téma‑kitöltés szerkesztése minden olyan alakzatot frissít, amely azt használja. Itt csak a bal téglalap válik zöldre.

Egy meglévő alakzaton a helyi kitöltési szín, vonalszín vagy vonalvastagság felülírhatja a téma‑stílusnak ezt a részét. Ha egy stílus‑index módosítása nem okoz látható változást, ellenőrizd az alakzat [közvetlen formázását](/slides/hu/net/shape-formatting/).

## **Megállapítása, hogy egy hatékony szilárd kitöltés téma színt használ-e**

Egy kitöltés tárolhatja a színt közvetlenül az objektumon, vagy örökölheti egy bekezdésből, elrendezésből, mesterből, téma‑stílusból vagy más formázási szintből. Hívd a [IFillFormat.GetEffective](https://reference.aspose.com/slides/net/aspose.slides/ifillformat/geteffective/)‑t, hogy ezt a hierarchiát egy változhatatlan [IFillFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ifillformateffectivedata/) objektumba oldd fel. Először ellenőrizd az [IFillFormatEffectiveData.FillType](https://reference.aspose.com/slides/net/aspose.slides/ifillformateffectivedata/filltype/)‑t. Csak akkor olvasd a szilárd‑kitöltés tulajdonságait, ha az `FillType.Solid`.

Szilárd kitöltés esetén az [IFillFormatEffectiveData.SolidFillColor](https://reference.aspose.com/slides/net/aspose.slides/ifillformateffectivedata/solidfillcolor/) visszaadja a végső renderelt RGB‑értéket az öröklődés, téma‑lekérdezés és színtranszformációk után. Az [IFillFormatEffectiveData.SolidFillSchemeColor](https://reference.aspose.com/slides/net/aspose.slides/ifillformateffectivedata/solidfillschemecolor/) visszaadja a megfelelő logikai [SchemeColor](https://reference.aspose.com/slides/net/aspose.slides/schemecolor/) slotot, például `Text1` vagy `Accent6`. A `SchemeColor.NotDefined` érték azt jelenti, hogy a hatékony szilárd kitöltés nem egy sémaszínen alapul. Egy olyan munkafolyamatban, ahol a kitöltések csak téma‑színek vagy közvetlen RGB‑színek, ez az érték egy közvetlen RGB‑kitöltést azonosít.

Ne csak a helyi [IColorFormat.SchemeColor](https://reference.aspose.com/slides/net/aspose.slides/icolorformat/schemecolor/) értéket használd az osztályozáshoz. Például egy szövegrésznek lehet nincs helyileg definiált sémaszíne (`NotDefined`), míg a hatékony kitöltése egy téma‑színre öröklődik, és `Text1` vagy `Accent6`‑ra oldódik fel. Ezzel szemben a `SolidFillSchemeColor` megmutatja, hogy mely logikai téma‑slot hozta létre a hatékony színt, de nem jelzi, hogy a slot az objektumból, bekezdésből, elrendezésből, mesterből vagy más szintből származik.

A következő példa betölti a prezentációt, auditálja mind az alakzat‑kitöltéseket, mind a szövegrész‑kitöltéseket, kiírja minden végső RGB‑értéket és a hozzá tartozó sémaszínt, valamint jelzi a szilárd kitöltéseket, amelyek nem követik a téma‑szín‑változásokat:

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("input.pptx");

var slideCount = presentation.Slides.Count;
for (var slideIndex = 0; slideIndex < slideCount; slideIndex++)
{
    var slide = presentation.Slides[slideIndex];

    var shapeCount = slide.Shapes.Count;
    for (var shapeIndex = 0; shapeIndex < shapeCount; shapeIndex++)
    {
        var shape = slide.Shapes[shapeIndex];
        var shapeName = $"Slide {slideIndex + 1}, shape {shapeIndex + 1}";
        AuditFill(shapeName, shape.FillFormat);

        if (shape is IAutoShape autoShape)
        {
            var paragraphCount = autoShape.TextFrame.Paragraphs.Count;
            for (var paragraphIndex = 0; paragraphIndex < paragraphCount; paragraphIndex++)
            {
                var paragraph = autoShape.TextFrame.Paragraphs[paragraphIndex];

                var portionCount = paragraph.Portions.Count;
                for (var portionIndex = 0; portionIndex < portionCount; portionIndex++)
                {
                    var portion = paragraph.Portions[portionIndex];
                    var portionName = $"{shapeName}, paragraph {paragraphIndex + 1}, portion {portionIndex + 1}";
                    AuditFill(portionName, portion.PortionFormat.FillFormat);
                }
            }
        }
    }
}

static void AuditFill(string objectName, IFillFormat localFill)
{
    var effectiveFill = localFill.GetEffective();

    if (effectiveFill.FillType != FillType.Solid)
    {
        Console.WriteLine($"{objectName}: fill type = {effectiveFill.FillType}; not a solid fill.");
        return;
    }

    var rgb = effectiveFill.SolidFillColor;
    var effectiveSchemeColor = effectiveFill.SolidFillSchemeColor;
    var localSchemeColor = localFill.SolidFillColor.SchemeColor;

    Console.WriteLine($"{objectName}: RGB = #{rgb.R:X2}{rgb.G:X2}{rgb.B:X2}");
    Console.WriteLine($"{objectName}: local scheme = {localSchemeColor}, effective scheme = {effectiveSchemeColor}");

    if (effectiveSchemeColor == SchemeColor.NotDefined)
    {
        Console.WriteLine($"{objectName}: direct RGB or another non-scheme fill; audit as theme-independent.");
    }
    else
    {
        Console.WriteLine($"{objectName}: theme-dependent through {effectiveSchemeColor}.");
    }
}
```

A `NotDefined` ág egy auditlistát ad a szilárd kitöltésekről, amelyek nem reagálnak a téma‑szín‑slotok változásaira. Ellenőrizd ezeket az objektumokat, ha egy prezentációnak egy új márkaszín‑palettát kell követnie. A jelentett RGB‑érték a jelenlegi megjelenést mutatja, míg a sémas érték megmagyarázza, hogy a megjelenés kapcsolódik‑e a témához.

A hatékony‑formátum‑objektumok pillanatfelvételek. A prezentáció téma, egy téma‑felülírás vagy bármely örökölt formázás módosítása után hívd újra a `GetEffective`‑et, és olvasd be az új `IFillFormatEffectiveData` objektumot a színek összehasonlítása vagy jelentése előtt.

## **Hatékony téma értékek olvasása**

A nyers téma‑objektumok azt mutatják, hogy mi van definiálva egy adott szinten. A hatékony értékek azt mutatják, hogy egy dia vagy alakzat valójában mit használ az öröklődés és a helyi felülírások feloldása után. Egy diához hívd a [BaseOverrideThemeManager.CreateThemeEffective](https://reference.aspose.com/slides/net/aspose.slides.theme/baseoverridethememanager/createthemeeffective/)-t. Háttérhez használd a [Background.GetEffective](https://reference.aspose.com/slides/net/aspose.slides/background/geteffective/)-t, kitöltéshez pedig a [FillFormat.GetEffective](https://reference.aspose.com/slides/net/aspose.slides/fillformat/geteffective/)-t.

A következő példa beolvassa a hatékony témát, a háttér‑stílust és az első alakzat kitöltését egy diáról:

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("input.pptx");
var slide = presentation.Slides[0];

var effectiveTheme = slide.ThemeManager.CreateThemeEffective();
var effectiveBackground = slide.Background.GetEffective();

Console.WriteLine($"Effective major Latin font: {effectiveTheme.FontScheme.Major.LatinFont.FontName}");
Console.WriteLine($"Effective minor Latin font: {effectiveTheme.FontScheme.Minor.LatinFont.FontName}");
Console.WriteLine($"Effective background fill type: {effectiveBackground.FillFormat.FillType}");

if (slide.Shapes.Count > 0)
{
    var effectiveFill = slide.Shapes[0].FillFormat.GetEffective();
    Console.WriteLine($"First shape effective fill type: {effectiveFill.FillType}");
    if (effectiveFill.FillType == FillType.Solid)
    {
        Console.WriteLine($"First shape effective fill color: {effectiveFill.SolidFillColor}");
    }
}
```

Használd a hatékony adatokat render‑diagnosztikához, érvényesítéshez és összehasonlításhoz. Ha csak a [Presentation.MasterTheme](https://reference.aspose.com/slides/net/aspose.slides/presentation/mastertheme/)‑t ellenőrzöd, kihagyhatsz egy mester, elrendezés, dia vagy alakzat felülírást, amely a végső megjelenést módosítja.

## **GYIK**

**Érint-e egy külső téma alkalmazása minden diát a prezentációban?**

Nem. Az [IMasterSlide.ApplyExternalThemeToDependingSlides](https://reference.aspose.com/slides/net/aspose.slides/imasterslide/applyexternalthemetodependingslides/) csak azokat a diákot rendeli át, amelyek a kiválasztott mesterhez tartoznak. A más mestereket használó diák megtartják a meglévő témáikat.

**Alkalmazhatok-e egy témát egyetlen diára a mester módosítása nélkül?**

Igen. Használd a dia [SlideThemeManager](https://reference.aspose.com/slides/net/aspose.slides.theme/slidethememanager/)‑ját, és inicializáld a felülírási témát. A változás csak az adott diára vonatkozik; a többi dia továbbra is a meglévő témáikat örökli.

**Mi a legbiztonságosabb módja egy téma átvitelének egyik prezentációból a másikba?**

Diák áthelyezése és eredeti megjelenésének megőrzése esetén klónozd a forrás mestert a célba, majd a diát a [IMasterSlideCollection.AddClone](https://reference.aspose.com/slides/net/aspose.slides/imasterslidecollection/addclone/) és a [ISlideCollection.AddClone](https://reference.aspose.com/slides/net/aspose.slides/islidecollection/addclone/) segítségével. Ez a mester, az elrendezések és a téma együtt tartását biztosítja.

**Hogyan láthatom a hatékony értékeket az öröklődés és felülírások után?**

Használd a [BaseOverrideThemeManager.CreateThemeEffective](https://reference.aspose.com/slides/net/aspose.slides.theme/baseoverridethememanager/createthemeeffective/)‑t egy dia vagy elrendezés téma esetén, és a megfelelő hatékony‑adat metódusokat formátum‑objektumok, például a [Background.GetEffective](https://reference.aspose.com/slides/net/aspose.slides/background/geteffective/) és a [FillFormat.GetEffective](https://reference.aspose.com/slides/net/aspose.slides/fillformat/geteffective/) számára. Ezek az API‑k az öröklődés és felülírások alkalmazása után feloldott értékeket adják vissza.