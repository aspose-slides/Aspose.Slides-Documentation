---
title: C++-ban a prezentációs témák kezelése
linktitle: Prezentációs téma
type: docs
weight: 10
url: /hu/cpp/presentation-theme/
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
- C++
- Aspose.Slides
description: "Az Aspose.Slides for C++ fő prezentációs témái a PowerPoint fájlok következetes márkázással történő létrehozására, testreszabására és konvertálására."
---
## **Bevezetés**

A prezentációs téma egy összehangolt szín-, betűtípus-, háttérstílus-, kitöltés-, vonal- és effektuskészletet határoz meg. A téma‑tudatos objektumok ezekre a közös definíciókra hivatkoznak, ahelyett, hogy minden vizuális tulajdonságot rögzített értékként tárolnának, így egy téma‑váltás egyszerre sok objektumon frissülhet.

Az Aspose.Slides‑ben az előadás‑szintű téma a [Presentation::get_MasterTheme](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/get_mastertheme/) segítségével érhető el. Egy prezentáció tartalmazhat alacsonyabb szintű téma‑felülírásokat is. A master felülírhatja az előadás témáját a [MasterThemeManager::get_OverrideTheme](https://reference.aspose.com/slides/cpp/aspose.slides.theme/masterthememanager/get_overridetheme/) használatával, míg egy elrendezés vagy egyedi dia a [IOverrideThemeManager::get_OverrideTheme](https://reference.aspose.com/slides/cpp/aspose.slides.theme/ioverridethememanager/get_overridetheme/) segítségével használhatja. Gyakorlatban egy dia hatótémája ezen öröklődési lánc mentén kerül feloldásra: prezentációs téma, master‑felülírás, elrendezés‑felülírás és dia‑felülírás.

![Témaelemek: színek, betűtípusok, háttérstílusok és effektusok](theme-constituents.png)

Az alábbi szakaszok a leggyakoribb téma‑munkafolyamatokat mutatják be: téma vizsgálata, színek és betűtípusok módosítása, téma másolása vagy alkalmazása, háttér‑ és effektusstílusok frissítése, valamint a hatásos értékek kiolvasása az öröklődés és a felülírások feloldása után.

## **Téma vizsgálata**

A [MasterTheme](https://reference.aspose.com/slides/cpp/aspose.slides.theme/mastertheme/) objektum lekéri a téma [get_ColorScheme](https://reference.aspose.com/slides/cpp/aspose.slides.theme/mastertheme/get_colorscheme/), [get_FontScheme](https://reference.aspose.com/slides/cpp/aspose.slides.theme/mastertheme/get_fontscheme/) és [get_FormatScheme](https://reference.aspose.com/slides/cpp/aspose.slides.theme/mastertheme/get_formatscheme/) metódusait. Ezeknek a gyűjteményeknek a vizsgálata a módosításuk előtt különösen hasznos, ha egy prezentáció külső forrásból származik, mivel a stílusbejegyzések száma és tartalma változhat.

Az alábbi példa beolvassa a fő téma‑tulajdonságokat, és jelentést készít arról, hogy hány háttér, kitöltés, vonal és effektusstílus van a témában tárolva:

```cpp
#include <DOM/IColorFormat.h>
#include <DOM/IFonts.h>
#include <DOM/Presentation.h>
#include <DOM/Theme/IColorScheme.h>
#include <DOM/Theme/IEffectStyleCollection.h>
#include <DOM/Theme/IFillFormatCollection.h>
#include <DOM/Theme/IFontScheme.h>
#include <DOM/Theme/IFormatScheme.h>
#include <DOM/Theme/ILineFormatCollection.h>
#include <DOM/Theme/IMasterTheme.h>
#include <system/console.h>

using namespace Aspose::Slides;
using namespace System;

auto presentation = MakeObject<Presentation>(u"input.pptx");

auto theme = presentation->get_MasterTheme();
auto formatScheme = theme->get_FormatScheme();

Console::WriteLine(u"Theme name: {0}", theme->get_Name());
Console::WriteLine(u"Accent 1: {0}", theme->get_ColorScheme()->get_Accent1()->get_Color());
Console::WriteLine(u"Major Latin font: {0}", theme->get_FontScheme()->get_Major()->get_LatinFont()->get_FontName());
Console::WriteLine(u"Minor Latin font: {0}", theme->get_FontScheme()->get_Minor()->get_LatinFont()->get_FontName());
Console::WriteLine(u"Background fill styles: {0}", formatScheme->get_BackgroundFillStyles()->get_Count());
Console::WriteLine(u"Fill styles: {0}", formatScheme->get_FillStyles()->get_Count());
Console::WriteLine(u"Line styles: {0}", formatScheme->get_LineStyles()->get_Count());
Console::WriteLine(u"Effect styles: {0}", formatScheme->get_EffectStyles()->get_Count());
```

Ha egy fájl több master‑t használ, ne feltételezze, hogy minden dia ugyanazzal a hatótéma‑val rendelkezik. Vizsgálja meg a diához tartozó master‑t, és használja a később ebben a cikkben bemutatott hatótéma‑munkafolyamatot, ha elrendezés‑ vagy diafelülírások léteznek.

### **Ható Kitöltés‑ és Vonalstílusok lekérése egy adott színhez**

A téma‑stílusok összehasonlításához anélkül, hogy alakzatokra alkalmazná őket, hívja meg a [CreateThemeEffective](https://reference.aspose.com/slides/cpp/aspose.slides.theme/ithememanager/createthemeeffective/) metódust a dia téma‑kezelőjén. Az eredményül kapott téma [get_FormatScheme](https://reference.aspose.com/slides/cpp/aspose.slides.theme/ithemeeffectivedata/get_formatscheme/) metódusával hívja meg a [GetFillStyles](https://reference.aspose.com/slides/cpp/aspose.slides.theme/iformatschemeeffectivedata/getfillstyles/) és a [GetLineStyles](https://reference.aspose.com/slides/cpp/aspose.slides.theme/iformatschemeeffectivedata/getlinestyles/) metódusokat.

Mindkét metódus a `styleColor`‑t használja a megadott értéktől függő színek feloldásához. A téma könnyebb vagy sötétebb árnyalatok előállításához transzformációkat alkalmazhat. A fix színek változatlanok maradnak.

Az alábbi példa összehasonlítja egy új prezentáció alapértelmezett témájának kitöltés‑ és vonalstílusait piros és kék színnel:

```cpp
#include <DOM/FillType.h>
#include <DOM/IFillFormatEffectiveData.h>
#include <DOM/IGradientFormatEffectiveData.h>
#include <DOM/IGradientStopCollectionEffectiveData.h>
#include <DOM/IGradientStopEffectiveData.h>
#include <DOM/ILineFillFormatEffectiveData.h>
#include <DOM/ILineFormatEffectiveData.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/Theme/IFillFormatCollectionEffectiveData.h>
#include <DOM/Theme/IFormatSchemeEffectiveData.h>
#include <DOM/Theme/ILineFormatCollectionEffectiveData.h>
#include <DOM/Theme/IOverrideThemeManager.h>
#include <DOM/Theme/IThemeEffectiveData.h>
#include <drawing/color.h>
#include <system/console.h>

using namespace Aspose::Slides;
using namespace System;
using namespace System::Drawing;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto theme = slide->get_ThemeManager()->CreateThemeEffective();
auto scheme = theme->get_FormatScheme();

for (auto styleColor : { Color::get_Red(), Color::get_Blue() })
{
    Console::WriteLine(u"Style color: {0}", styleColor.get_Name());

    for (auto fill : scheme->GetFillStyles(styleColor))
    {
        Console::WriteLine(u"Fill type: {0}", fill->get_FillType());

        if (fill->get_FillType() == FillType::Solid)
            Console::WriteLine(u"  Color: {0}", fill->get_SolidFillColor());
        else if (fill->get_FillType() == FillType::Gradient)
        {
            for (auto stop : fill->get_GradientFormat()->get_GradientStops())
                Console::WriteLine(u"  Gradient stop color: {0}", stop->get_Color());
        }
    }

    for (auto line : scheme->GetLineStyles(styleColor))
    {
        auto fill = line->get_FillFormat();
        Console::WriteLine(u"Line width: {0} pt, fill type: {1}", line->get_Width(), fill->get_FillType());

        if (fill->get_FillType() == FillType::Solid)
            Console::WriteLine(u"  Color: {0}", fill->get_SolidFillColor());
        else if (fill->get_FillType() == FillType::Gradient)
        {
            for (auto stop : fill->get_GradientFormat()->get_GradientStops())
                Console::WriteLine(u"  Gradient stop color: {0}", stop->get_Color());
        }
    }
}
```

Az alapértelmezett témában a pirosról kékre váltás módosítja a szilárd kitöltési színeket, a fokozat‑állomás színeket és a vonalszíneket. A vonalvastagságok változatlanok maradnak: 0,75, 2 és 3 pont. Más témák más eredményt adhatnak.

Ezek a metódusok a ható téma‑stílusokat vizsgálják anélkül, hogy a témát módosítanák vagy a stílusokat alakzatokra alkalmaznák. A helyi formázás felülírhatja ezeket a stílusokat. Egy alakzat végső megjelenésének vizsgálatához lásd a [Shape Effective Properties](/slides/hu/cpp/shape-effective-properties/) oldalt.

## **Téma színeinek módosítása**

A téma‑tudatos kitöltések, vonalak és szövegek a [SchemeColor](https://reference.aspose.com/slides/cpp/aspose.slides/schemecolor/) felsorolás logikai színére hivatkozhatnak. Amikor a téma [IColorScheme](https://reference.aspose.com/slides/cpp/aspose.slides.theme/icolorscheme/) megfelelő bejegyzését módosítja, minden objektum, amely továbbra is arra a téma‑színre hivatkozik, az új értékkel lesz feloldva. Azok az objektumok, amelyek közvetlen RGB‑színt használnak, nem változnak a téma‑szín frissítésekor.

Az alábbi végponttól‑végpontig tartó példa egy olyan alakzatot hoz létre, amely a `Accent4`‑et használja, megváltoztatja a téma `Accent4` színét pirosra, menti a prezentációt, újra megnyitja, és kiírja a ható kitöltési színt:

```cpp
#include <DOM/FillType.h>
#include <DOM/IAutoShape.h>
#include <DOM/IColorFormat.h>
#include <DOM/IFillFormat.h>
#include <DOM/IFillFormatEffectiveData.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/SchemeColor.h>
#include <DOM/ShapeType.h>
#include <DOM/Theme/IColorScheme.h>
#include <DOM/Theme/IMasterTheme.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>
#include <system/console.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::Drawing;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 10.0f, 10.0f, 100.0f, 100.0f);
shape->get_FillFormat()->set_FillType(FillType::Solid);
shape->get_FillFormat()->get_SolidFillColor()->set_SchemeColor(SchemeColor::Accent4);

presentation->get_MasterTheme()->get_ColorScheme()->get_Accent4()->set_Color(Color::get_Red());
presentation->Save(u"theme-color.pptx", SaveFormat::Pptx);

auto savedPresentation = MakeObject<Presentation>(u"theme-color.pptx");
auto savedSlide = savedPresentation->get_Slide(0);
auto savedShape = savedSlide->get_Shape(0);
auto effectiveFill = savedShape->get_FillFormat()->GetEffective();
Console::WriteLine(u"Effective fill color: {0}", effectiveFill->get_SolidFillColor());
```

Mivel a téglalap továbbra is a `Accent4`‑hez van kapcsolva, látható színe a téma módosítása után piros lesz. Ha a séma‑színt közvetlen színre cseréli az alakzaton, a későbbi `Accent4`‑változások már nem befolyásolják azt a kitöltést.

### **Színek használata a kiegészítő palettáról**

A PowerPoint a téma‑színből világosabb és sötétebb variánsokat hoz létre színtranszformációk alkalmazásával. Az Aspose.Slides ezeket a transzformációkat a [ColorTransformOperation](https://reference.aspose.com/slides/cpp/aspose.slides/colortransformoperation/) segítségével teszi elérhetővé.

![Alapvető téma‑színek és a kiegészítő palettából generált világosabb és sötétebb színek](additional-palette-colors.png)

**1** – Alapvető téma‑színek.

**2** – Az alapvető téma‑színekből előállított világosabb és sötétebb variánsok.

Az alábbi példa hat téglalapot hoz létre a `Accent4` alapján, ötön szín‑transzformációt alkalmaz, majd elmenti az eredményt:

```cpp
#include <DOM/ColorTransformOperation.h>
#include <DOM/FillType.h>
#include <DOM/IAutoShape.h>
#include <DOM/IColorFormat.h>
#include <DOM/IColorOperationCollection.h>
#include <DOM/IFillFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/SchemeColor.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>();
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto shape1 = shapes->AddAutoShape(ShapeType::Rectangle, 10.0f, 10.0f, 50.0f, 50.0f);
auto fillFormat1 = shape1->get_FillFormat();
fillFormat1->set_FillType(FillType::Solid);
fillFormat1->get_SolidFillColor()->set_SchemeColor(SchemeColor::Accent4);

auto shape2 = shapes->AddAutoShape(ShapeType::Rectangle, 10.0f, 70.0f, 50.0f, 50.0f);
auto fillFormat2 = shape2->get_FillFormat();
auto solidFillColor2 = fillFormat2->get_SolidFillColor();
fillFormat2->set_FillType(FillType::Solid);
solidFillColor2->set_SchemeColor(SchemeColor::Accent4);
solidFillColor2->get_ColorTransform()->Add(ColorTransformOperation::MultiplyLuminance, 0.2f);
solidFillColor2->get_ColorTransform()->Add(ColorTransformOperation::AddLuminance, 0.8f);

auto shape3 = shapes->AddAutoShape(ShapeType::Rectangle, 10.0f, 130.0f, 50.0f, 50.0f);
auto fillFormat3 = shape3->get_FillFormat();
auto solidFillColor3 = fillFormat3->get_SolidFillColor();
fillFormat3->set_FillType(FillType::Solid);
solidFillColor3->set_SchemeColor(SchemeColor::Accent4);
solidFillColor3->get_ColorTransform()->Add(ColorTransformOperation::MultiplyLuminance, 0.4f);
solidFillColor3->get_ColorTransform()->Add(ColorTransformOperation::AddLuminance, 0.6f);

auto shape4 = shapes->AddAutoShape(ShapeType::Rectangle, 10.0f, 190.0f, 50.0f, 50.0f);
auto fillFormat4 = shape4->get_FillFormat();
auto solidFillColor4 = fillFormat4->get_SolidFillColor();
fillFormat4->set_FillType(FillType::Solid);
solidFillColor4->set_SchemeColor(SchemeColor::Accent4);
solidFillColor4->get_ColorTransform()->Add(ColorTransformOperation::MultiplyLuminance, 0.6f);
solidFillColor4->get_ColorTransform()->Add(ColorTransformOperation::AddLuminance, 0.4f);

auto shape5 = shapes->AddAutoShape(ShapeType::Rectangle, 10.0f, 250.0f, 50.0f, 50.0f);
auto fillFormat5 = shape5->get_FillFormat();
auto solidFillColor5 = fillFormat5->get_SolidFillColor();
fillFormat5->set_FillType(FillType::Solid);
solidFillColor5->set_SchemeColor(SchemeColor::Accent4);
solidFillColor5->get_ColorTransform()->Add(ColorTransformOperation::MultiplyLuminance, 0.75f);

auto shape6 = shapes->AddAutoShape(ShapeType::Rectangle, 10.0f, 310.0f, 50.0f, 50.0f);
auto fillFormat6 = shape6->get_FillFormat();
auto solidFillColor6 = fillFormat6->get_SolidFillColor();
fillFormat6->set_FillType(FillType::Solid);
solidFillColor6->set_SchemeColor(SchemeColor::Accent4);
solidFillColor6->get_ColorTransform()->Add(ColorTransformOperation::MultiplyLuminance, 0.5f);

presentation->Save(u"theme-color-palette.pptx", SaveFormat::Pptx);
```

Ezek a variánsok továbbra is a téma‑színen alapulnak. Ha a `Accent4` később megváltozik, az átalakított színek az új `Accent4` értékből lesznek újraszámolva.

### **A `SchemeColor` értékek leképezése az `IColorScheme` helyekre**

A [SchemeColor](https://reference.aspose.com/slides/cpp/aspose.slides/schemecolor/) felsorolás a `Text1`, `Background1`, `Text2` és `Background2` értékeket használja, míg az [IColorScheme](https://reference.aspose.com/slides/cpp/aspose.slides.theme/icolorscheme/) ugyanazokat a téma‑helyeket `Dark1`, `Light1`, `Dark2` és `Light2` néven teszi közzé. A leképezés rögzített:

* `Text1` = `Dark1`
* `Background1` = `Light1`
* `Text2` = `Dark2`
* `Background2` = `Light2`

Ezek ugyanazon téma‑helyek alternatív nevei; nem dinamikus átalakítások eredményei.

## **Téma betűtípusaiban módosítás**

Egy téma‑betűtípus‑séma fő betűkészletet tartalmaz a címekhez és kisebb betűkészletet a törzsszöveghez. A [FontScheme::get_Major](https://reference.aspose.com/slides/cpp/aspose.slides.theme/fontscheme/get_major/) és a [FontScheme::get_Minor](https://reference.aspose.com/slides/cpp/aspose.slides.theme/fontscheme/get_minor/) metódusok ezeknek a készleteknek a lekérését biztosítják.

A PowerPoint‑kompatibilis téma‑betűtípus‑azonosítók a szövegformázásban használhatók:

* `+mn-lt` – Testbetű Latin (Minor Latin Font)
* `+mj-lt` – Címbetű Latin (Major Latin Font)
* `+mn-ea` – Testbetű Kelet‑Ázsiai (Minor East Asian Font)
* `+mj-ea` – Címbetű Kelet‑Ázsiai (Major East Asian Font)
* `+mn-cs` – Testbetű Összetett írásrendszer (Minor Complex Script Font)
* `+mj-cs` – Címbetű Összetett írásrendszer (Major Complex Script Font)

Az alábbi példa egy címet hoz létre, amely a fő Latin téma‑betűtípust használja, valamint egy törzssor egy kisebb Latin téma‑betűtípussal. Ezután módosítja a téma‑betűtípusokat, és elmenti az eredményt:

```cpp
#include <DOM/Fonts/FontData.h>
#include <DOM/IAutoShape.h>
#include <DOM/IFonts.h>
#include <DOM/IParagraph.h>
#include <DOM/IParagraphCollection.h>
#include <DOM/IPortion.h>
#include <DOM/IPortionCollection.h>
#include <DOM/IPortionFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ITextFrame.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <DOM/Theme/IFontScheme.h>
#include <DOM/Theme/IMasterTheme.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto heading = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 40.0f, 40.0f, 500.0f, 60.0f);
heading->get_TextFrame()->set_Text(u"Theme heading");
heading->get_TextFrame()->get_Paragraph(0)->get_Portion(0)->get_PortionFormat()->set_LatinFont(MakeObject<FontData>(u"+mj-lt"));

auto body = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 40.0f, 120.0f, 500.0f, 60.0f);
body->get_TextFrame()->set_Text(u"Theme body text");
body->get_TextFrame()->get_Paragraph(0)->get_Portion(0)->get_PortionFormat()->set_LatinFont(MakeObject<FontData>(u"+mn-lt"));

presentation->get_MasterTheme()->get_FontScheme()->get_Major()->set_LatinFont(MakeObject<FontData>(u"Aptos Display"));
presentation->get_MasterTheme()->get_FontScheme()->get_Minor()->set_LatinFont(MakeObject<FontData>(u"Arial"));
presentation->Save(u"theme-fonts.pptx", SaveFormat::Pptx);
```

A cím a fő betűtípust, a törzsszöveg pedig a kisebb betűtípust követi. Az explicit betűtípus‑névvel ellátott szöveg nem vált automatikusan, ha a téma‑betűtípus‑séma megváltozik.

A fő és a kisebb betűkészletek tartalmazhatnak betűtípus‑leképezéseket is egyedi írásrendszerekhez, például cirill, arab, japán, grúz és thaana. Ezik a leképezések vizsgálatához, hozzáadásához, cseréjéhez vagy eltávolításához lásd a [Script-Specific Theme Fonts](/slides/hu/cpp/script-specific-font-mappings/) oldalt.

{{% alert color="info" title="Tip" %}}
További információkért a prezentáció‑betűtípusokról lásd a [PowerPoint Fonts](/slides/hu/cpp/powerpoint-fonts/) oldalt.
{{% /alert %}}

### **Téma‑betűtípus‑referenciák feloldása**

Szöveg vizsgálatakor az [IFontData::get_FontName](https://reference.aspose.com/slides/cpp/aspose.slides/ifontdata/get_fontname/) tartalmazhat olyan téma‑referenciát, mint a `+mn-lt`, ahelyett, hogy betűcsalád‑nevet adna meg. Hívja meg az [IFontData::GetFontName](https://reference.aspose.com/slides/cpp/aspose.slides/ifontdata/getfontname/) metódust a megfelelő [IThemeEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides.theme/ithemeeffectivedata/) segítségével a referencia feloldásához. A `+mj` és `+mn` előtagok a fő és kisebb betűkészleteket választják; a `-lt`, `-ea` és `-cs` utótagok a latin, kelet‑ázsiai és összetett írásrendszer betűtípusait jelentik.

Szerezze be a ható‑témát az [IThemeable::CreateThemeEffective](https://reference.aspose.com/slides/cpp/aspose.slides.theme/ithemeable/createthemeeffective/) metódussal azon objektumnál, amelynek a téma a vizsgált szövegre vonatkozik. Egy dián lévő normál szöveg esetén használja a `slide->CreateThemeEffective()`-et, hogy a kontextus tartalmazza a dia örökölt témáját és a helyi felülírásokat. Elrendezés vagy master vizsgálatakor használja annak saját ható‑témáját. Ne feltételezze, hogy az első master téma minden diára érvényes.

Az alábbi példa egy szövegrészt hoz létre, amely kifejezetten a kisebb Latin betűtípust hivatkozza. Egy diára vonatkozó betűkészletet inicializál a [IOverrideTheme::InitFontSchemeFromInherited](https://reference.aspose.com/slides/cpp/aspose.slides.theme/ioverridetheme/initfontschemefrominherited/) segítségével, és a fő és kisebb Latin családokat `Arial`‑ra és `Calibri`‑ra állítja, így az eredmény bemeneti fájl nélkül reprodukálható.

```cpp
#include <DOM/Fonts/FontData.h>
#include <DOM/IAutoShape.h>
#include <DOM/IFonts.h>
#include <DOM/IParagraph.h>
#include <DOM/IPortion.h>
#include <DOM/IPortionFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ITextFrame.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <DOM/Theme/IFontScheme.h>
#include <DOM/Theme/IOverrideTheme.h>
#include <DOM/Theme/IOverrideThemeManager.h>
#include <DOM/Theme/IThemeEffectiveData.h>
#include <system/console.h>

using namespace Aspose::Slides;
using namespace System;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto theme = slide->get_ThemeManager()->get_OverrideTheme();
theme->InitFontSchemeFromInherited();
theme->get_FontScheme()->get_Major()->set_LatinFont(MakeObject<FontData>(u"Arial"));
theme->get_FontScheme()->get_Minor()->set_LatinFont(MakeObject<FontData>(u"Calibri"));

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 20.0f, 20.0f, 400.0f, 60.0f);
shape->get_TextFrame()->set_Text(u"Text using the minor theme font");

auto portion = shape->get_TextFrame()->get_Paragraph(0)->get_Portion(0);
portion->get_PortionFormat()->set_LatinFont(MakeObject<FontData>(u"+mn-lt"));

auto font = portion->get_PortionFormat()->get_LatinFont();
auto effectiveTheme = slide->CreateThemeEffective();
auto resolvedFontName = font->GetFontName(effectiveTheme);
Console::WriteLine(u"{0} -> {1}", font->get_FontName(), resolvedFontName);

auto explicitFont = MakeObject<FontData>(u"Verdana");
auto explicitFontName = explicitFont->GetFontName(effectiveTheme);
Console::WriteLine(u"{0} -> {1}", explicitFont->get_FontName(), explicitFontName);
```

A kimenet `+mn-lt -> Calibri`, majd `Verdana -> Verdana`. A tárolt referencia változatlan marad, míg a kifejezett családnév változatlanul visszatér. Ha a rész `+mj-lt`‑t használt volna, akkor ebben a témában az `Arial`‑ra oldódna fel.

A téma‑referencia feloldása megadja a téma által meghatározott betűcsaládot. Nem ellenőrzi a betűkészlet elérhetőségét, és nem határozza meg, hogy a helyettesítés vagy a glyf‑fallback után melyik betűfájl kerül végül felhasználásra. Erről a külön lépésekről lásd a [Font Selection Sequence](/slides/hu/cpp/font-selection-sequence/) és a [Font Substitution](/slides/hu/cpp/font-substitution/) oldalakat.

## **Téma másolása vagy alkalmazása**

Az alábbi munkafolyamatok különböző téma‑kapcsolatos problémákat oldanak meg.

### **Külső téma alkalmazása a master‑függő diákra**

Használja a [IMasterSlide::ApplyExternalThemeToDependingSlides](https://reference.aspose.com/slides/cpp/aspose.slides/imasterslide/applyexternalthemetodependingslides/) metódust, ha egy PowerPoint téma‑fájlt (`.thmx`) szeretne alkalmazni, és minden olyan diát újra formázni kíván, amely egy adott master‑től függ. Válassza ki a master‑t a [Presentation::get_Masters](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/get_masters/) gyűjteményből, amely a [IMasterSlideCollection](https://reference.aspose.com/slides/cpp/aspose.slides/imasterslidecollection/) interfészt valósítja meg, majd adja át a téma‑fájl elérési útját a metódusnak.

A metódus a következő műveleteket végzi:

1. Létrehozza az új master‑diát a kiválasztott master alapján.
1. Alkalmazza a külső témát az új master‑re.
1. Hozzá rendeli az új master‑t minden olyan diához, amely korábban a kiválasztott master‑től függött.
1. Visszaadja a frissen létrehozott [IMasterSlide](https://reference.aspose.com/slides/cpp/aspose.slides/imasterslide/) objektumot.

Az alábbi példa egy külső témát alkalmaz az első master‑től függő diákra, majd elmenti a prezentációt:

```cpp
#include <DOM/IMasterSlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <iostream>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>(u"presentation.pptx");
auto selectedMaster = presentation->get_Master(0);

auto themedMaster = selectedMaster->ApplyExternalThemeToDependingSlides(u"corporate-theme.thmx");
Console::WriteLine(u"Created master: {0}", themedMaster->get_Name());

presentation->Save(u"presentation-with-external-theme.pptx", SaveFormat::Pptx);
```

Érvénytelen, sérült vagy nem támogatott téma [PptxException](https://reference.aspose.com/slides/cpp/aspose.slides/pptxexception/) vagy annak formátum‑specifikus alosztályait eredményezheti. Ellenőrizze a felhasználók által megadott útvonalakat, kezelje a fájlrendszer‑hozzáférési hibákat, és csak akkor mentse a prezentációt, ha a téma sikeresen alkalmazva lett.

Csak a kiválasztott master‑től függő diák kerülnek átállításra. Más master‑khez tartozó diák megtartják meglévő master‑eiket és témáikat. A téma‑tudatos színek, betűtípusok, kitöltések, vonalak, háttér‑ és effektusok a külső témához igazodnak. A közvetlenül megadott színek, betűtípusok, kitöltések és egyéb explicit formázások változatlanok maradhatnak. Az elrendezés‑ és dia‑szintű felülírások is felülbírálhatják az új master‑től öröklött értékeket.

A téma hivatkozhat olyan betűtípusokra, amelyek nincsenek jelen a futási környezetben. A konzisztens renderelés és export érdekében telepítse a szükséges betűtípusokat, biztosítsa őket a [custom font sources](/slides/hu/cpp/custom-font/) révén, vagy konfigurálja a [font substitution](/slides/hu/cpp/font-substitution/) beállításait.

Ez egy közvetlen master‑szintű munkafolyamat: a metódus egy `.thmx` fájl elérési útját várja, és nem igényel kézi slide‑ vagy layout‑szintű téma‑felülírások létrehozását.

### **Különböző külső témák alkalmazása többlettal rendelkező prezentációban**

Ha a releváns master nincs előre meghatározva, szerezze be egy képviselő dia segítségével a [ISlide::get_LayoutSlide](https://reference.aspose.com/slides/cpp/aspose.slides/islide/get_layoutslide/) és a [ILayoutSlide::get_MasterSlide](https://reference.aspose.com/slides/cpp/aspose.slides/ilayoutslide/get_masterslide/) metódusokkal. Tárolja el az eredeti master‑referenciákat a témák alkalmazása előtt, mivel minden hívás egy új master‑t hoz létre a prezentációban.

Az alábbi példa két szekció diáit használja master‑jeik megtalálásához, és mindegyik csoporthoz másik külső témát alkalmaz:

```cpp
#include <DOM/ILayoutSlide.h>
#include <DOM/IMasterSlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <iostream>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>(u"multi-master-presentation.pptx");

if (presentation->get_Slides()->get_Count() < 5)
{
    std::cout << "The presentation does not contain the expected representative slides." << std::endl;
}
else
{
    auto firstGroupMaster = presentation->get_Slide(0)->get_LayoutSlide()->get_MasterSlide();
    auto secondGroupMaster = presentation->get_Slide(4)->get_LayoutSlide()->get_MasterSlide();

    if (firstGroupMaster->get_SlideId() == secondGroupMaster->get_SlideId())
    {
        std::cout << "The representative slides use the same master." << std::endl;
    }
    else
    {
        auto firstThemedMaster = firstGroupMaster->ApplyExternalThemeToDependingSlides(u"blue-theme.thmx");
        auto secondThemedMaster = secondGroupMaster->ApplyExternalThemeToDependingSlides(u"green-theme.thmx");

        Console::WriteLine(u"First themed master: {0}", firstThemedMaster->get_Name());
        Console::WriteLine(u"Second themed master: {0}", secondThemedMaster->get_Name());

        presentation->Save(u"multi-master-with-external-themes.pptx", SaveFormat::Pptx);
    }
}
```

Az első hívás csak a `firstGroupMaster`‑től függő diákra hat, a második pedig csak a `secondGroupMaster`‑től függő diákra. A többi master‑hez tartozó diák nem kap új stílust.

### **Forrástéma megőrzése diák áthelyezésekor**

Ha egy diát egy másik prezentációba szeretne áthelyezni, miközben megőrzi az eredeti megjelenését, klónozza a forrás‑master‑t a cél‑prezentációba a [IMasterSlideCollection::AddClone](https://reference.aspose.com/slides/cpp/aspose.slides/imasterslidecollection/addclone/) segítségével, majd klónozza a diát a [ISlideCollection::AddClone](https://reference.aspose.com/slides/cpp/aspose.slides/islidecollection/addclone/) és a klónozott master használatával. Így a master, az elrendezések és a hozzá tartozó téma együtt kerül átvitelre.

```cpp
#include <DOM/ILayoutSlide.h>
#include <DOM/IMasterSlide.h>
#include <DOM/IMasterSlideCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;

auto source = MakeObject<Presentation>(u"source-theme.pptx");
auto target = MakeObject<Presentation>(u"target.pptx");

auto sourceSlide = source->get_Slide(0);

auto sourceMaster = sourceSlide->get_LayoutSlide()->get_MasterSlide();
auto clonedMaster = target->get_Masters()->AddClone(sourceMaster);
target->get_Slides()->AddClone(sourceSlide, clonedMaster, true);

target->Save(u"theme-preserved.pptx", SaveFormat::Pptx);
```

Ez a preferált munkafolyamat akkor, amikor a forrás‑dia meg kell, hogy maradjon azonos a cél‑prezentációban. Egy nem kapcsolódó cél‑masterre történő tartalomklónozás megváltoztathatja a téma‑vezérelt színeket, betűtípusokat, háttereket és effektusokat.

### **Témaértékek alkalmazása meglévő diára**

Ha a cél‑diának a jelenlegi master‑jén és elrendezésén kell maradnia, inicializáljon egy dia‑szintű felülírást a forrástémából. A [OverrideTheme::InitColorSchemeFrom](https://reference.aspose.com/slides/cpp/aspose.slides.theme/overridetheme/initcolorschemefrom/), a [OverrideTheme::InitFontSchemeFrom](https://reference.aspose.com/slides/cpp/aspose.slides.theme/overridetheme/initfontschemefrom/) és a [OverrideTheme::InitFormatSchemeFrom](https://reference.aspose.com/slides/cpp/aspose.slides.theme/overridetheme/initformatschemefrom/) metódusok a három fő téma‑komponenst másolják a felülírásba.

```cpp
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/Theme/IOverrideTheme.h>
#include <DOM/Theme/IOverrideThemeManager.h>
#include <DOM/Theme/IMasterTheme.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;

auto source = MakeObject<Presentation>(u"source-theme.pptx");
auto target = MakeObject<Presentation>(u"target.pptx");
auto targetSlide = target->get_Slide(0);

auto overrideTheme = targetSlide->get_ThemeManager()->get_OverrideTheme();
overrideTheme->InitColorSchemeFrom(source->get_MasterTheme()->get_ColorScheme());
overrideTheme->InitFontSchemeFrom(source->get_MasterTheme()->get_FontScheme());
overrideTheme->InitFormatSchemeFrom(source->get_MasterTheme()->get_FormatScheme());

target->Save(u"theme-applied-to-slide.pptx", SaveFormat::Pptx);
```

Ez módosítja a diára alkalmazott témát, anélkül hogy a többi diát érintő, örökölt témát megváltoztatná. A helyi felülírás eltávolításához és az örökölt értékek visszaállításához hívja meg az [OverrideTheme::Clear](https://reference.aspose.com/slides/cpp/aspose.slides.theme/overridetheme/clear/) metódust.

### **Téma felülírásának alkalmazása egy elrendezésre**

Az elrendezés‑szintű felülírás azokra a diákra vonatkozik, amelyek ezt az elrendezést használják, hacsak egy adott dia nem rendelkezik saját felülírással. Ugyanezeket az inicializáló metódusokat használhatja az elrendezés [IOverrideThemeManager](https://reference.aspose.com/slides/cpp/aspose.slides.theme/ioverridethememanager/) interfészén keresztül:

```cpp
#include <DOM/ILayoutSlide.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/Theme/IOverrideTheme.h>
#include <DOM/Theme/IOverrideThemeManager.h>
#include <DOM/Theme/IMasterTheme.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;

auto source = MakeObject<Presentation>(u"source-theme.pptx");
auto target = MakeObject<Presentation>(u"target.pptx");
auto targetSlide = target->get_Slide(0);

auto targetLayout = targetSlide->get_LayoutSlide();
auto overrideTheme = targetLayout->get_ThemeManager()->get_OverrideTheme();
overrideTheme->InitColorSchemeFrom(source->get_MasterTheme()->get_ColorScheme());
overrideTheme->InitFontSchemeFrom(source->get_MasterTheme()->get_FontScheme());
overrideTheme->InitFormatSchemeFrom(source->get_MasterTheme()->get_FormatScheme());

target->Save(u"theme-applied-to-layout.pptx", SaveFormat::Pptx);
```

Használjon master‑ vagy prezentáció‑szintű témát, ha sok elrendezésnek és diáknak közös alaptervet kell megosztania, elrendezés‑felülírást, ha egy elrendezés‑családnak eltérő stílusra van szüksége, és dia‑felülírást csak valódi kivételekhez. A túlzott dia‑szintű felülírások nehezebbé teszik a későbbi globális téma‑változtatások előrejelzését.

## **Téma háttérstílusok frissítése**

A téma háttér‑kitöltései a [FormatScheme::get_BackgroundFillStyles](https://reference.aspose.com/slides/cpp/aspose.slides.theme/formatscheme/get_backgroundfillstyles/) metódusban tárolódnak. A PowerPoint a felhasználói felületén több háttér‑választást mutathat, mint amennyi kitöltés‑definíció fizikailag szerepel ebben a gyűjteményben, mivel a UI képes a téma‑kitöltéseket téma‑színekkel és egyéb stílus‑referenciákkal kombinálni.

![PowerPoint háttér‑stílus galéria egy prezentációs témához](presentation-design_8.png)

Mielőtt háttér‑stílust alkalmazna, vizsgálja meg a tárolt gyűjmentet és a jelenlegi [Background::get_StyleIndex](https://reference.aspose.com/slides/cpp/aspose.slides/background/get_styleindex/) értéket. A `StyleIndex` a `0`‑t használja a témamentes kitöltéshez; a pozitív értékek a téma‑háttér‑stílus‑referenciákat jelzik. Ez eltér attól, amikor egy C++ gyűjteményt közvetlenül indexel `idx_get(0)`, ahol a `0` az első tárolt elemet jelenti. Ne feltételezze, hogy minden prezentáció ugyanannyi háttér‑kitöltési stílussal rendelkezik.

Az alábbi példa kiírja a rendelkezésre álló háttér‑kitöltések számát, egy témamentes háttér‑referenciát rendeli az első master‑hez, majd elmenti a prezentációt:

```cpp
#include <DOM/BackgroundType.h>
#include <DOM/IBackground.h>
#include <DOM/IMasterSlide.h>
#include <DOM/Presentation.h>
#include <DOM/Theme/IFillFormatCollection.h>
#include <DOM/Theme/IFormatScheme.h>
#include <DOM/Theme/IMasterTheme.h>
#include <Export/SaveFormat.h>
#include <system/console.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>(u"input.pptx");

auto backgroundStyles = presentation->get_MasterTheme()->get_FormatScheme()->get_BackgroundFillStyles();
Console::WriteLine(u"Background fill styles: {0}", backgroundStyles->get_Count());

if (backgroundStyles->get_Count() > 0)
{
    auto masterSlide = presentation->get_Master(0);
    masterSlide->get_Background()->set_Type(BackgroundType::Themed);
    masterSlide->get_Background()->set_StyleIndex(1);

    presentation->Save(u"theme-background.pptx", SaveFormat::Pptx);
}
```

A látható eredmény a master által hivatkozott téma‑bejegyzéstől, valamint az elrendezés‑ vagy dia‑szintű háttér‑felülírásoktól függ. Ha egy dia saját háttérrel rendelkezik, a csak a master‑háttér módosítása nem feltétlenül változtatja meg azt a diát. Használja a [Background::GetEffective](https://reference.aspose.com/slides/cpp/aspose.slides/background/geteffective/) metódust, ha a végső háttérre van szüksége az öröklődés után.

{{% alert color="warning" title="Warning" %}}
Ne tekintse a `StyleIndex`‑et nullával kezdődő gyűjtemény‑indexnek. Kerülje a egy fájlból származó stílus‑szám hard‑kódolását és annak feltételezését, hogy egy másik fájlban ugyanazt a megjelenést eredményezi; a téma‑stílus‑definíciók prezentáció‑specifikusak.
{{% /alert %}}

{{% alert color="info" title="Tip" %}}
Közvetlen háttér‑formázáshoz és háttér‑öröklődéshez lásd a [Presentation Background](/slides/hu/cpp/presentation-background/) oldalt.
{{% /alert %}}

## **Téma effektusok frissítése**

A téma‑formátumséma külön [FormatScheme::get_FillStyles](https://reference.aspose.com/slides/cpp/aspose.slides.theme/formatscheme/get_fillstyles/), [FormatScheme::get_LineStyles](https://reference.aspose.com/slides/cpp/aspose.slides.theme/formatscheme/get_linestyles/) és [FormatScheme::get_EffectStyles](https://reference.aspose.com/slides/cpp/aspose.slides.theme/formatscheme/get_effectstyles/) gyűjteményeket tartalmaz. A tipikus Office‑témák gyakran három fő stílus‑bejegyzést tartalmaznak, amelyek vizuálisan a finom, közepes és intenzív formázásnak felelnek meg, de a kódnak a gyűjteményeket egyenként kell vizsgálnia, ahelyett, hogy rögzített számot feltételezne.

![Finom, közepes és intenzív téma‑effektusok, amelyeket ugyanarra az alakzatra alkalmaznak](presentation-design_10.png)

C++‑ban a gyűjtemény indexelése nullával kezdődik: az `idx_get(0)` az első tárolt stílust, az `idx_get(2)` a harmadikat adja. Egy alakzat stílus‑referenciái egy külön koncepciót képeznek, amelyet az [IShapeStyle](https://reference.aspose.com/slides/cpp/aspose.slides/ishapestyle/) biztosít. Egy téma‑stílus módosítása hatással van azokra az alakzatokra, amelyek arra a téma‑stílusra hivatkoznak; a közvetlen formázást alkalmazó alakzatok változatlanok maradhatnak.

Az alábbi példa ellenőrzi, hogy a szükséges stílus‑bejegyzések léteznek-e, módosítja az első vonal‑stílust, a harmadik kitöltési‑stílust, egy külső árnyékot aktivál a harmadik effektus‑stílusban, majd elmenti az eredményt:

```cpp
#include <DOM/Effects/IOuterShadow.h>
#include <DOM/FillType.h>
#include <DOM/IColorFormat.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IFillFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/Presentation.h>
#include <DOM/Theme/IEffectStyle.h>
#include <DOM/Theme/IEffectStyleCollection.h>
#include <DOM/Theme/IFillFormatCollection.h>
#include <DOM/Theme/IFormatScheme.h>
#include <DOM/Theme/ILineFormatCollection.h>
#include <DOM/Theme/IMasterTheme.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>
#include <system/console.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::Drawing;

auto presentation = MakeObject<Presentation>(u"Subtle_Moderate_Intense.pptx");
auto formatScheme = presentation->get_MasterTheme()->get_FormatScheme();
auto lineStyles = formatScheme->get_LineStyles();
auto fillStyles = formatScheme->get_FillStyles();
auto effectStyles = formatScheme->get_EffectStyles();

if (lineStyles->get_Count() < 1 || fillStyles->get_Count() < 3 || effectStyles->get_Count() < 3)
{
    Console::WriteLine(u"The theme does not contain the style entries required by this example.");
}
else
{
    auto lineStyle = lineStyles->idx_get(0);
    lineStyle->get_FillFormat()->set_FillType(FillType::Solid);
    lineStyle->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_Red());

    auto fillStyle = fillStyles->idx_get(2);
    fillStyle->set_FillType(FillType::Solid);
    fillStyle->get_SolidFillColor()->set_Color(Color::get_ForestGreen());

    auto effectFormat = effectStyles->idx_get(2)->get_EffectFormat();
    effectFormat->EnableOuterShadowEffect();
    effectFormat->get_OuterShadowEffect()->set_Distance(10.0f);

    presentation->Save(u"theme-effects.pptx", SaveFormat::Pptx);
}
```

Az ezekre a slotokra hivatkozó alakzatok esetén az első téma‑vonal‑stílus pirosra változik, a harmadik téma‑kitöltési‑stílus szilárd erdei zöldre, a harmadik effektus‑stílus pedig egy 10 pont távolságú külső árnyékot kap. A pontos vizuális eredmény továbbra is attól függ, hogy melyik slotra hivatkozik az adott alakzat, és hogy a közvetlen formázás felülírja‑e a témát.

![Téma‑effektus‑stílusok módosítása után: vonal, kitöltés és árnyék változtatása](presentation-design_11.png)

## **Alakzat számára a téma kitöltési és vonal‑stílusainak kiválasztása**

Egy alakzat önállóan választhatja ki a kitöltését és a körvonalát a [IShapeStyle::set_FillStyleIndex](https://reference.aspose.com/slides/cpp/aspose.slides/ishapestyle/set_fillstyleindex/) és a [IShapeStyle::set_LineStyleIndex](https://reference.aspose.com/slides/cpp/aspose.slides/ishapestyle/set_linestyleindex/) segítségével. Mindkét beállító esetén az `1` index a megfelelő téma‑gyűjtemény első bejegyzését (`idx_get(0)`) jelöli, a `2` index a másodikat.

Az alábbi példa két kitöltési‑stílust (arany és égkék) és két vonal‑stílust (sötétkék 6 pt‑ben és sötétvörös 12 pt‑ben) állít be egy új prezentáció alapértelmezett témájában. A diát három szakaszban menti, hogy a PowerPoint‑ban összehasonlíthassa az eredményeket.

```cpp
#include <DOM/FillType.h>
#include <DOM/IAutoShape.h>
#include <DOM/IColorFormat.h>
#include <DOM/IFillFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IShapeStyle.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <DOM/Theme/IFillFormatCollection.h>
#include <DOM/Theme/IFormatScheme.h>
#include <DOM/Theme/ILineFormatCollection.h>
#include <DOM/Theme/IMasterTheme.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::Drawing;

auto presentation = MakeObject<Presentation>();
auto styles = presentation->get_MasterTheme()->get_FormatScheme();

auto goldFill = styles->get_FillStyles()->idx_get(0);
goldFill->set_FillType(FillType::Solid);
goldFill->get_SolidFillColor()->set_Color(Color::get_Gold());
auto blueFill = styles->get_FillStyles()->idx_get(1);
blueFill->set_FillType(FillType::Solid);
blueFill->get_SolidFillColor()->set_Color(Color::get_SkyBlue());

auto thinLine = styles->get_LineStyles()->idx_get(0);
thinLine->get_FillFormat()->set_FillType(FillType::Solid);
thinLine->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_DarkBlue());
thinLine->set_Width(6.0);
auto thickLine = styles->get_LineStyles()->idx_get(1);
thickLine->get_FillFormat()->set_FillType(FillType::Solid);
thickLine->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_DarkRed());
thickLine->set_Width(12.0);

auto shapes = presentation->get_Slide(0)->get_Shapes();
auto left = shapes->AddAutoShape(ShapeType::Rectangle, 100, 205, 200, 130);
auto right = shapes->AddAutoShape(ShapeType::Rectangle, 420, 205, 200, 130);
auto leftStyle = left->get_ShapeStyle();
auto rightStyle = right->get_ShapeStyle();
leftStyle->set_FillStyleIndex(1);
rightStyle->set_FillStyleIndex(2);
leftStyle->set_LineStyleIndex(1);
rightStyle->set_LineStyleIndex(1);
presentation->Save(u"01-initial.pptx", SaveFormat::Pptx);

rightStyle->set_LineStyleIndex(2);
presentation->Save(u"02-line-changed.pptx", SaveFormat::Pptx);

goldFill->get_SolidFillColor()->set_Color(Color::get_SeaGreen());
presentation->Save(u"03-theme-changed.pptx", SaveFormat::Pptx);
```

| Kezdeti stílusok | Jobb körvonal módosítása | Első téma‑kitöltés szerkesztése |
|:---:|:---:|:---:|
| ![Arany és égkék téglalapok illeszkedő vékony sötétkék körvonalakkal](theme-style-initial.png) | ![Az égkék téglalap most vastag sötétvörös körvonallal rendelkezik](theme-style-line-changed.png) | ![A bal téglalap most zöld, a körvonalak változatlanok](theme-style-fill-changed.png) |

Eltérő vonal‑stílus kiválasztása csak a jobb téglalap körvonalát változtatja. Az első téma‑kitöltés szerkesztése minden olyan alakzatot frissít, amely azt használja. Itt csak a bal téglalap vált zöldre.

Egy meglévő alakznál a helyi kitöltési‑szín, vonalszín vagy vonalvastagság felülírhatja a téma‑stílusnak ezt a részét. Ha egy stílus‑index módosítása nem hoz látható hatást, ellenőrizze az alakzat [direct formatting](/slides/hu/cpp/shape-formatting/) beállításait.

## **Annak meghatározása, hogy egy ható szilárd kitöltés téma‑színt használ-e**

Egy kitöltés tárolható közvetlenül egy objektumon, vagy örökölhető egy bekezdésből, elrendezésből, master‑ből, téma‑stílusból vagy egy másik formázási szintről. Hívja meg a [IFillFormat::GetEffective](https://reference.aspose.com/slides/cpp/aspose.slides/ifillformat/geteffective/) metódust, hogy ezt a hierarchiát egy immutable [IFillFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ifillformateffectivedata/) objektumba feloldja. Először ellenőrizze az [IFillFormatEffectiveData::get_FullType](https://reference.aspose.com/slides/cpp/aspose.slides/ifillformateffectivedata/get_filltype/) értékét. Csak akkor, ha `FillType::Solid`, olvassa ki a szilárd‑kitöltés tulajdonságait.

Szilárd kitöltés esetén az [IFillFormatEffectiveData::get_SolidFillColor](https://reference.aspose.com/slides/cpp/aspose.slides/ifillformateffectivedata/get_solidfillcolor/) a végső renderelt RGB‑értéket adja vissza az öröklődés, a téma‑lookup és a szín‑transzformációk alkalmazása után. Az [IFillFormatEffectiveData::get_SolidFillSchemeColor](https://reference.aspose.com/slides/cpp/aspose.slides/ifillformateffectivedata/get_solidfillschemecolor/) a megfelelő logikai [SchemeColor](https://reference.aspose.com/slides/cpp/aspose.slides/schemecolor/) slotot adja vissza, például `Text1` vagy `Accent6`. A `SchemeColor::NotDefined` érték azt jelenti, hogy a ható szilárd kitöltés nem séma‑színen alapul. Egy olyan munkafolyamatban, ahol a kitöltések csak téma‑színek vagy közvetlen RGB‑színek, ez az érték a közvetlen RGB‑kitöltést azonosítja.

Ne csak a helyi [IColorFormat::get_SchemeColor](https://reference.aspose.com/slides/cpp/aspose.slides/icolorformat/get_schemecolor/) értéket használja a kitöltés osztályozásához. Például egy szövegrésznek lehet, hogy nincs helyi séma‑színe (`NotDefined`), míg a ható kitöltése örökölt téma‑színből származik, és `Text1` vagy `Accent6`‑ra oldódik fel. Ezzel szemben a `get_SolidFillSchemeColor` azt mutatja, mely logikai téma‑slot hozta létre a ható színt, de nem mondja meg, hogy ez a slot az objektumtól, bekezdéstől, elrendezéstől, mastertől vagy egy másik szintről származik.

Az alábbi példa betölt egy prezentációt, auditálja mind az alakzat‑kitöltéseket, mind a szövegrész‑kitöltéseket, kiírja minden végső RGB‑értéket és a hozzá tartozó séma‑színt, valamint zászlóval jelzi azokat a szilárd kitöltéseket, amelyek nem követik a téma‑színváltozásokat:

```cpp
#include <DOM/FillType.h>
#include <DOM/IAutoShape.h>
#include <DOM/IColorFormat.h>
#include <DOM/IFillFormat.h>
#include <DOM/IFillFormatEffectiveData.h>
#include <DOM/IParagraph.h>
#include <DOM/IParagraphCollection.h>
#include <DOM/IPortion.h>
#include <DOM/IPortionCollection.h>
#include <DOM/IShape.h>
#include <DOM/ITextFrame.h>
#include <DOM/Presentation.h>
#include <DOM/SchemeColor.h>
#include <system/console.h>
#include <system/object_ext.h>
#include <system/string.h>

using namespace Aspose::Slides;
using namespace System;

auto auditFill = [](const String& objectName, const SharedPtr<IFillFormat>& localFill)
{
    auto effectiveFill = localFill->GetEffective();

    if (effectiveFill->get_FillType() != FillType::Solid)
    {
        Console::WriteLine(u"{0}: fill type = {1}; not a solid fill.", objectName, effectiveFill->get_FillType());
        return;
    }

    auto rgb = effectiveFill->get_SolidFillColor();
    auto effectiveSchemeColor = effectiveFill->get_SolidFillSchemeColor();
    auto localSchemeColor = localFill->get_SolidFillColor()->get_SchemeColor();

    Console::WriteLine(u"{0}: RGB = #{1:X2}{2:X2}{3:X2}", objectName, rgb.get_R(), rgb.get_G(), rgb.get_B());
    Console::WriteLine(u"{0}: local scheme = {1}, effective scheme = {2}", objectName, localSchemeColor, effectiveSchemeColor);

    if (effectiveSchemeColor == SchemeColor::NotDefined)
    {
        Console::WriteLine(u"{0}: direct RGB or another non-scheme fill; audit as theme-independent.", objectName);
    }
    else
    {
        Console::WriteLine(u"{0}: theme-dependent through {1}.", objectName, effectiveSchemeColor);
    }
};

auto presentation = MakeObject<Presentation>(u"input.pptx");

auto slideCount = presentation->get_Slides()->get_Count();
for (int32_t slideIndex = 0; slideIndex < slideCount; slideIndex++)
{
    auto slide = presentation->get_Slide(slideIndex);

    auto shapeCount = slide->get_Shapes()->get_Count();
    for (int32_t shapeIndex = 0; shapeIndex < shapeCount; shapeIndex++)
    {
        auto shape = slide->get_Shape(shapeIndex);
        auto shapeName = String::Format(u"Slide {0}, shape {1}", slideIndex + 1, shapeIndex + 1);
        auditFill(shapeName, shape->get_FillFormat());

        if (ObjectExt::Is<IAutoShape>(shape))
        {
            auto autoShape = ExplicitCast<IAutoShape>(shape);
            auto textFrame = autoShape->get_TextFrame();
            auto paragraphCount = textFrame->get_Paragraphs()->get_Count();
            for (int32_t paragraphIndex = 0; paragraphIndex < paragraphCount; paragraphIndex++)
            {
                auto paragraph = textFrame->get_Paragraph(paragraphIndex);

                auto portionCount = paragraph->get_Portions()->get_Count();
                for (int32_t portionIndex = 0; portionIndex < portionCount; portionIndex++)
                {
                    auto portion = paragraph->get_Portion(portionIndex);
                    auto portionName = String::Format(u"{0}, paragraph {1}, portion {2}", shapeName, paragraphIndex + 1, portionIndex + 1);
                    auditFill(portionName, portion->get_PortionFormat()->get_FillFormat());
                }
            }
        }
    }
}
```

Az `NotDefined` ág egy auditlistát biztosít a szilárd kitöltésekről, amelyek nem reagálnak a téma‑színslot‑változásokra. Tekintse át ezeket az objektumokat, amikor egy prezentációnak új márkaszínpalettát kell követnie. A jelentett RGB‑érték továbbra is a jelenlegi megjelenést mutatja, míg a séma‑érték elmagyarázza, hogy a megjelenés a témához kapcsolódik‑e.

A ható‑formátum‑objektumok pillanatfelvételek. Egy téma‑módosítás, téma‑felülírás vagy bármely örökölt formázás után hívja újra a `GetEffective`‑et, és olvassa ki az új `IFillFormatEffectiveData` objektumot a színek összehasonlítása vagy jelentése előtt.

## **Ható téma‑értékek kiolvasása**

A nyers téma‑objektumok azt mutatják, hogy mi van definiálva egy adott szinten. A ható értékek azt mutatják, hogy egy dia vagy alakzat valójában mit használ az öröklődés és a helyi felülírások feloldása után. Egy dia esetén hívja meg az [IThemeable::CreateThemeEffective](https://reference.aspose.com/slides/cpp/aspose.slides.theme/ithemeable/createthemeeffective/) metódust. Háttérhez használja a [Background::GetEffective](https://reference.aspose.com/slides/cpp/aspose.slides/background/geteffective/), kitöltéshez pedig a [FillFormat::GetEffective](https://reference.aspose.com/slides/cpp/aspose.slides/fillformat/geteffective/) metódust.

Az alábbi példa kiolvassa a ható témát, a háttér‑stílust és az első alakzat kitöltését egy diához:

```cpp
#include <DOM/FillType.h>
#include <DOM/IBackground.h>
#include <DOM/IBackgroundEffectiveData.h>
#include <DOM/IFillFormat.h>
#include <DOM/IFillFormatEffectiveData.h>
#include <DOM/IFontsEffectiveData.h>
#include <DOM/IShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/Theme/IFontSchemeEffectiveData.h>
#include <DOM/Theme/IThemeEffectiveData.h>
#include <system/console.h>

using namespace Aspose::Slides;
using namespace System;

auto presentation = MakeObject<Presentation>(u"input.pptx");
auto slide = presentation->get_Slide(0);

auto effectiveTheme = slide->CreateThemeEffective();
auto effectiveBackground = slide->get_Background()->GetEffective();

Console::WriteLine(u"Effective major Latin font: {0}", effectiveTheme->get_FontScheme()->get_Major()->get_LatinFont()->get_FontName());
Console::WriteLine(u"Effective minor Latin font: {0}", effectiveTheme->get_FontScheme()->get_Minor()->get_LatinFont()->get_FontName());
Console::WriteLine(u"Effective background fill type: {0}", effectiveBackground->get_FillFormat()->get_FillType());

if (slide->get_Shapes()->get_Count() > 0)
{
    auto effectiveFill = slide->get_Shape(0)->get_FillFormat()->GetEffective();
    Console::WriteLine(u"First shape effective fill type: {0}", effectiveFill->get_FillType());
    if (effectiveFill->get_FillType() == FillType::Solid)
    {
        Console::WriteLine(u"First shape effective fill color: {0}", effectiveFill->get_SolidFillColor());
    }
}
```

Használja a ható adatokat renderelési diagnosztikához, validáláshoz és összehasonlításokhoz. Ha csak a [Presentation::get_MasterTheme](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/get_mastertheme/)‑t nézi, lemaradhat egy master, elrendezés, dia vagy alakzat felülírásáról, amely megváltoztatja a végső megjelenést.

## **GYIK**

**A külső téma alkalmazása minden diára hat a prezentációban?**

Nem. Az [IMasterSlide::ApplyExternalThemeToDependingSlides](https://reference.aspose.com/slides/cpp/aspose.slides/imasterslide/applyexternalthemetodependingslides/) csak azoknak a diáknak a master‑t cseréli, amelyek a kiválasztott master‑től függnek. A más master‑k használó diák megtartják meglévő témáikat.

**Alkalmazhatok egy témát egyetlen diára anélkül, hogy a master‑t módosítanám?**

Igen. Használja a dia [IOverrideThemeManager](https://reference.aspose.com/slides/cpp/aspose.slides.theme/ioverridethememanager/)‑ét, és inicializálja a felülírási témát. A változás csak az adott diára vonatkozik; a többi dia a meglévő témáját örökli.

**Mi a legbiztonságosabb módja egy téma átadásának egy prezentációból a másikba?**

Amikor egy diát áthelyez és meg szeretné őrizni a forrás‑megjelenését, klónozza a forrás‑master‑t a cél‑prezentációba, majd a diát a master‑rel együtt a [IMasterSlideCollection::AddClone](https://reference.aspose.com/slides/cpp/aspose.slides/imasterslidecollection/addclone/) és a [ISlideCollection::AddClone](https://reference.aspose.com/slides/cpp/aspose.slides/islidecollection/addclone/) segítségével. Így a master, az elrendezések és a téma együttesen kerülnek átvitelre.

**Hogyan láthatom a ható értékeket az öröklődés és a felülírások után?**

Használja az [IThemeable::CreateThemeEffective](https://reference.aspose.com/slides/cpp/aspose.slides.theme/ithemeable/createthemeeffective/) metódust egy dia vagy elrendezés téma esetén, valamint a megfelelő ható‑adat‑metódusokat a formátum‑objektumokhoz, mint a [Background::GetEffective](https://reference.aspose.com/slides/cpp/aspose.slides/background/geteffective/) és a [FillFormat::GetEffective](https://reference.aspose.com/slides/cpp/aspose.slides/fillformat/geteffective/). Ezek az API‑k a öröklődés és a felülírások alkalmazása után feloldott értékeket adják vissza.