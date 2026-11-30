---
title: Alakzat hatások alkalmazása prezentációkban C++ használatával
linktitle: Alakzat hatás
type: docs
weight: 30
url: /hu/cpp/shape-effect/
keywords:
- alakzat hatás
- árnyékhatás
- reflexióhatás
- fénylő hatás
- lágy élek hatása
- hatásformátum
- PowerPoint
- prezentáció
- C++
- Aspose.Slides
description: "Alakítsa át PPT és PPTX fájljait fejlett alakzati hatásokkal az Aspose.Slides for C++ segítségével — készítsen látványos, professzionális diákat percek alatt."
---
## **Bevezetés**

Miközben a PowerPoint hatásait arra lehet használni, hogy egy alakzat kitűnjön, különböznek a [kitöltésektől](/slides/hu/cpp/shape-formatting/#gradient-fill) vagy a vonalvázaktól. A PowerPoint hatásainak használatával meggyőző tükröződéseket hozhatunk létre egy alakzaton, szórhatjuk az alakzat fénylődését stb.

![Alakzati hatás](shape-effect.png)

A PowerPoint hat hatást biztosít, amelyeket alakzatokra lehet alkalmazni. Egy vagy több hatást is alkalmazhat egy alakzatra.

Néhány hatáskombináció jobban néz ki, mint mások. Emiatt a PowerPointnek vannak lehetőségei a **Preset** alatt. A Preset opciók lényegében két vagy több egymással jól kombinálható hatás kombinációja. Így egy preset kiválasztásával nem kell időt vesztegetni a különböző hatások tesztelésével vagy kombinálásával a megfelelő kombináció megtalálásához.

Az Aspose.Slides a [EffectFormat](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/) osztály alatt olyan tulajdonságokat és metódusokat biztosít, amelyek lehetővé teszik ugyanazoknak a hatásoknak az alkalmazását PowerPoint prezentációk alakzataira.

## **Árnyékhatás alkalmazása**

Az Aspose.Slides for C++ külső és belső árnyékokat támogat a alakzatokhoz. Színét, irányát, távolságát és elmosódási sugarát testre szabhatja, hogy illeszkedjen a prezentációja tervezéséhez.

### **Külső árnyék alkalmazása**

Használjon külső árnyékot, hogy egy kártya vagy panel kiemelkedjen a dia háttérből. Az árnyék a alakzat szélei túlra nyúlik, így a benyomást kelti, mintha az alakzat a dia felett lenne felemelve. Állítsa be a színét, irányát, távolságát és elmosódási sugarát, hogy illeszkedjen a sablon megvilágításához és stílusához.

Ez a C++ kód bemutatja, hogyan lehet alkalmazni a [külső árnyék hatását](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/get_outershadoweffect/) egy téglalapra:

```cpp
#include <DOM/Effects/IOuterShadow.h>
#include <DOM/IAutoShape.h>
#include <DOM/IColorFormat.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::RoundCornerRectangle, 20.0f, 20.0f, 200.0f, 100.0f);
auto effectFormat = shape->get_EffectFormat();
effectFormat->EnableOuterShadowEffect();
auto outerShadowEffect = effectFormat->get_OuterShadowEffect();
outerShadowEffect->get_ShadowColor()->set_Color(Color::get_DarkGray());
outerShadowEffect->set_Distance(10);
outerShadowEffect->set_Direction(45.0f);

presentation->Save(u"shadow_effect.pptx", SaveFormat::Pptx);
```

![Árnyék hatás](shadow_effect.png)

#### **Az árnyék irányának vezérlése, amikor egy alakzat forog**

Alapértelmezés szerint egy külső árnyék a saját alakzatával együtt forog. Azonban, ha különböző forgatással rendelkező alakzatok árnyékát ugyanabból az irányból szeretnénk megvilágítani, hívja a [set_RotateShadowWithShape](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ioutershadow/set_rotateshadowwithshape/) metódust `false` értékkel, és használja a [set_Direction](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ioutershadow/set_direction/) metódust, hogy az árnyékok ugyanazzal a szöggel rendelkezzenek.

A példa két nyilat hoz létre szürke árnyékokkal, amelyek jobbra vannak eltolva (0°). Ezután duplikálja a diát, és mindkét nyilat 90°-kal óramutató járásával megegyező irányba forgatja.

```cpp
#include <DOM/Effects/IOuterShadow.h>
#include <DOM/FillType.h>
#include <DOM/IAutoShape.h>
#include <DOM/IColorFormat.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IFillFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
auto before = presentation->get_Slide(0);

auto left = before->get_Shapes()->AddAutoShape(ShapeType::RightArrow, 55, 130, 110, 60);
left->get_FillFormat()->set_FillType(FillType::Solid);
left->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_SteelBlue());
left->get_LineFormat()->get_FillFormat()->set_FillType(FillType::NoFill);

left->get_EffectFormat()->EnableOuterShadowEffect();
auto shadow = left->get_EffectFormat()->get_OuterShadowEffect();
shadow->get_ShadowColor()->set_Color(Color::get_Gray());
shadow->set_Direction(0);
shadow->set_Distance(42);
shadow->set_BlurRadius(0);
shadow->set_RotateShadowWithShape(true);

auto right = before->get_Shapes()->AddClone(left);
right->set_X(395);
right->get_EffectFormat()->get_OuterShadowEffect()->set_RotateShadowWithShape(false);

auto after = presentation->get_Slides()->AddClone(before);
for (auto i = 0; i < after->get_Shapes()->get_Count(); ++i)
{
    after->get_Shape(i)->set_Rotation(90);
}

presentation->Save(u"arrow_shadows.pptx", SaveFormat::Pptx);
```

A második dián a bal nyíl árnyéka lefelé vetül, míg a jobb nyíl árnyéka továbbra is jobbra mutat. A beállított irány mindkét árnyék esetén 0° marad.

![PowerPoint megjelenítés 90° forgatás előtt és után. Mindkét árnyék a jobb oldalon kezdődik. Forgatás után az árnyék a bal nyíl alá kerül, a jobb nyíl jobb oldalán marad.](arrow-shadow-rotation.png)

### **Belső árnyék alkalmazása**

Egy sablon vizuális stílusának reprodukálásakor használjon belső árnyékot, hogy a kártya vagy panel recesszív megjelenést kapjon. A külső árnyék a alakzat kívülére nyúlik, és azt emeltnek mutatja, míg a belső árnyék az élek belsejét árnyékolja.

Hívja meg a [EnableInnerShadowEffect](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/enableinnershadoweffect/) metódust, majd konfigurálja a [InnerShadowEffect](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/get_innershadoweffect/) beállításait. A nagyobb elmosódási sugárértékek lágyabb éleket eredményeznek.

Ez a C++ példa egy világoskék kártyát hoz létre sötétszürke belső árnyékkal, és PPTX fájlként menti:

```cpp
#include <DOM/Effects/IInnerShadow.h>
#include <DOM/IAutoShape.h>
#include <DOM/IColorFormat.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IFillFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/FillType.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 20.0f, 20.0f, 200.0f, 100.0f);
shape->get_FillFormat()->set_FillType(FillType::Solid);
shape->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_LightBlue());
shape->get_LineFormat()->get_FillFormat()->set_FillType(FillType::NoFill);

shape->get_EffectFormat()->EnableInnerShadowEffect();
auto shadow = shape->get_EffectFormat()->get_InnerShadowEffect();
shadow->get_ShadowColor()->set_Color(Color::get_DimGray());
shadow->set_Direction(225);
shadow->set_Distance(7);
shadow->set_BlurRadius(6);

presentation->Save(u"inner_shadow_effect.pptx", SaveFormat::Pptx);
```

![Világoskék téglalap belső árnyékkal](inner_shadow_effect.png)

A belső árnyék eltávolításához hívja meg a [DisableInnerShadowEffect](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/disableinnershadoweffect/) metódust az alakzat effektusformátumán.

### **Előre beállított árnyék alkalmazása, módosítása és eltávolítása**

Hívja meg a [EnablePresetShadowEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/enablepresetshadoweffect/) metódust, és használja a [set_Preset](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ipresetshadow/set_preset/) metódust egy [PresetShadowType](https://reference.aspose.com/slides/cpp/aspose.slides/presetshadowtype/) kiválasztásához. A stílusok váltásához módosítsa a presetet ugyanazon az alakzaton. Hívja a [DisablePresetShadowEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/disablepresetshadoweffect/) metódust az árnyék eltávolításához, miközben megőrzi a kitöltést és a vonalvázat.

Ez a példa a téglalap egy példányát megtartja minden lépésben. Mindkét árnyék 10 ponttal van eltolva. A 225° irányú árnyék a téglalap fölé és balra kerül, míg a 45°-os irányú a téglalap alá és jobbra.

```cpp
#include <DOM/Effects/IPresetShadow.h>
#include <DOM/FillType.h>
#include <DOM/IAutoShape.h>
#include <DOM/IColorFormat.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IFillFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/IParagraph.h>
#include <DOM/IParagraphFormat.h>
#include <DOM/IPortionFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideSize.h>
#include <DOM/ITextFrame.h>
#include <DOM/Presentation.h>
#include <DOM/PresetShadowType.h>
#include <DOM/ShapeType.h>
#include <DOM/SlideSizeScaleType.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>
#include <system/enum.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
presentation->get_SlideSize()->SetSize(800, 120, SlideSizeScaleType::DoNotScale);
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto shape = shapes->AddAutoShape(ShapeType::Rectangle, 15, 30, 170, 60);
shape->get_FillFormat()->set_FillType(FillType::Solid);
shape->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_SteelBlue());
auto outline = shape->get_LineFormat()->get_FillFormat();
outline->set_FillType(FillType::Solid);
outline->get_SolidFillColor()->set_Color(Color::get_DarkBlue());
auto textFrame = shape->get_TextFrame();
textFrame->set_Text(u"No shadow");
textFrame->get_Paragraph(0)->get_ParagraphFormat()->get_DefaultPortionFormat()->set_FontHeight(14);
shapes->AddClone(shape);

shape->set_X(shape->get_X() + 200);
auto effectFormat = shape->get_EffectFormat();
effectFormat->EnablePresetShadowEffect();
auto shadow = effectFormat->get_PresetShadowEffect();
shadow->set_Preset(PresetShadowType::TopLeftDropShadow);
shadow->set_Distance(10);
shadow->set_Direction(225);
textFrame->set_Text(System::Enum<PresetShadowType>::GetName(shadow->get_Preset()));
shapes->AddClone(shape);

shape->set_X(shape->get_X() + 200);
shadow->set_Preset(PresetShadowType::BottomRightDropShadow);
shadow->set_Direction(45);
textFrame->set_Text(System::Enum<PresetShadowType>::GetName(shadow->get_Preset()));
shapes->AddClone(shape);

shape->set_X(shape->get_X() + 200);
effectFormat->DisablePresetShadowEffect();
textFrame->set_Text(u"No shadow");

presentation->Save(u"preset_shadows.pptx", SaveFormat::Pptx);
```

| Eredeti | Első előre beállítás | Második előre beállítás | Eltávolítás után |
| :---: | :---: | :---: | :---: |
| ![Nincs árnyék](preset_shadow_original.png) | ![Bal felső vetett árnyék](preset_shadow_top_left.png) | ![Jobb alsó vetett árnyék](preset_shadow_bottom_right.png) | ![Nincs árnyék eltávolítás után](preset_shadow_removed.png) |

## **Reflexióhatás alkalmazása**

Az Aspose.Slides for C++-ban egy reflexióhatás alkalmazásához tükröződő reflexiót adhat a alakzatokhoz, és módosíthatja a távolság, átlátszóság és méret paramétereit. Ez a hatás fokozza a prezentációk esztétikáját, elegáns és kifinomult megjelenést kölcsönözve az alakzatoknak. Egyszerű kóddal könnyen megvalósítható, lehetővé téve a gyors alkalmazást több elemre a konzisztens dizájn érdekében.

Ez a C++ kód bemutatja, hogyan lehet alkalmazni a [reflexióhatást](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/get_reflectioneffect/) egy alakzatra:

```cpp
#include <DOM/Effects/IReflection.h>
#include <DOM/IAutoShape.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/RectangleAlignment.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::RoundCornerRectangle, 20.0f, 20.0f, 200.0f, 100.0f);
auto effectFormat = shape->get_EffectFormat();
effectFormat->EnableReflectionEffect();
auto reflectionEffect = effectFormat->get_ReflectionEffect();
reflectionEffect->set_RectangleAlign(RectangleAlignment::Bottom);
reflectionEffect->set_Direction(90.0f);
reflectionEffect->set_Distance(40);
reflectionEffect->set_BlurRadius(2);

presentation->Save(u"reflection_effect.pptx", SaveFormat::Pptx);
```

![Reflexióhatás](reflection_effect.png)

## **Fénylő hatás alkalmazása**

Az Aspose.Slides for C++-ban egy fénylő hatás alkalmazásához lágy, ragyogó aurát adhat a alakzatok köré, és módosíthatja a szín és méret tulajdonságait. Ez a hatás segít kiemelni az alakzatokat, és vonzó, szemet gyönyörködtető vizuális elemet ad a prezentációhoz. Minimális kóddal könnyen megvalósítható, javítva a diákat.

Ez a C++ kód bemutatja, hogyan lehet alkalmazni a [fénylő hatást](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/get_gloweffect/) egy alakzatra:

```cpp
#include <DOM/Effects/IGlow.h>
#include <DOM/IAutoShape.h>
#include <DOM/IColorFormat.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::RoundCornerRectangle, 20.0f, 20.0f, 200.0f, 100.0f);
auto effectFormat = shape->get_EffectFormat();
effectFormat->EnableGlowEffect();
auto glowEffect = effectFormat->get_GlowEffect();
glowEffect->get_Color()->set_Color(Color::get_Magenta());
glowEffect->set_Radius(15);

presentation->Save(u"glow_effect.pptx", SaveFormat::Pptx);
```

![Fénylő hatás](glow_effect.png)

## **Lágy élek hatása**

Az Aspose.Slides for C++-ban a lágy élek hatás alkalmazásához sima, elmosódott átmenetet hozhat létre az alakzat élei körül. Ez a hatás finomabb és kifinomultabb megjelenést ad, tökéletes olyan tervekhez, amelyeknek gyengéd, lágyabb megjelenésre van szükségük. Könnyen módosíthatja a paramétereket, például a sugarat, hogy a kívánt hatást elérje a prezentáció különböző alakzatai között.

Ez a C++ kód bemutatja, hogyan lehet alkalmazni a [lágy éleket](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/get_softedgeeffect/) egy alakzatra:

```cpp
#include <DOM/Effects/ISoftEdge.h>
#include <DOM/IAutoShape.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::RoundCornerRectangle, 20.0f, 20.0f, 200.0f, 150.0f);
auto effectFormat = shape->get_EffectFormat();
effectFormat->EnableSoftEdgeEffect();
auto softEdgeEffect = effectFormat->get_SoftEdgeEffect();
softEdgeEffect->set_Radius(8);

presentation->Save(u"soft_edges_effect.pptx", SaveFormat::Pptx);
```

![Lágy élek hatása](soft_edges_effect.png)

## **Elmosódás hatása**

Használja a alakzat elmosódását a kitöltés és a vonalváz lágyításához, miközben az alakzat szerkeszthető marad. Hívja meg a [SetBlurEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/setblureffect/) metódust az alakzat effektusformátumán. A sugár pontban (1/72 hüvelyk) mérhető: használjon nem negatív értéket, nagyobb értékek erősebb elmosódást eredményeznek. A nulla sugár változatlan megjelenést hagy.

A [Grow](https://reference.aspose.com/slides/cpp/aspose.slides.effects/iblur/get_grow/) beállítás vezérli a hatás látható határait. `false` esetén az elmosódás az eredeti festett határokra, beleértve a vonalvázat, van vágva. `true` esetén az elmosódás kiterjedhet ezen határokon túl. Egyik beállítás sem változtatja meg az alakzat pozícióját vagy méreteit.

Az alábbi összehasonlítás ugyanazt a kitöltést, vonalvazat és alakzati méreteket használja mindenhol. A felső sor `grow = false` értéket használ; az alsó sor `grow = true` értéket.

![Eredeti téglalap összehasonlítva 5 és 15 pont elmosódási sugarakkal, a grow letiltott és engedélyezett állapotban](shape_blur_comparison.png)

Ez a C++ példa egy narancssárga téglalapot hoz létre sötétkék vonalvázval, alkalmaz 5 pontos elmosódást, majd újra meghívva a [SetBlurEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/setblureffect/) metódust 15 pontos elmosódásra frissíti. Mindkét elmosódott állapotot menti, majd meghívja a [DisableBlurEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/disableblureffect/) metódust, és menti az árnyék nélküli alakzatot.

```cpp
#include <DOM/IAutoShape.h>
#include <DOM/IColorFormat.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IFillFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/FillType.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 100.0f, 80.0f, 160.0f, 100.0f);
shape->get_FillFormat()->set_FillType(FillType::Solid);
shape->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_Orange());
shape->get_LineFormat()->get_FillFormat()->set_FillType(FillType::Solid);
shape->get_LineFormat()->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_DarkBlue());
shape->get_LineFormat()->set_Width(8);

shape->get_EffectFormat()->SetBlurEffect(5, false);
presentation->Save(u"shape_blur_5.pptx", SaveFormat::Pptx);

shape->get_EffectFormat()->SetBlurEffect(15, true);
presentation->Save(u"shape_blur_15.pptx", SaveFormat::Pptx);

shape->get_EffectFormat()->DisableBlurEffect();
presentation->Save(u"shape_blur_removed.pptx", SaveFormat::Pptx);
```

Az alakzat elmosódása a kitöltést és a vonalvázat együtt befolyásolja. A lágy élek hatás az alakzat éleit halványítja, míg az árnyék elmosódása csak az árnyékot lágyítja. A képátalakító hatások a kép tartalmán működnek; ez a példa közvetlenül az alakzat effektusformátumára alkalmaz elmosódást anélkül, hogy az alakzatot képpé konvertálná.

## **Kitöltés átlapolás alkalmazása**

Az alakzat [get_FillFormat](https://reference.aspose.com/slides/cpp/aspose.slides/ishape/get_fillformat/) metódusa visszaadja az alap kitöltés formátumát. Hívja meg a [EnableFillOverlayEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/enablefilloverlayeffect/) metódust egy második kitöltés hozzáadásához. Használja a [get_FillFormat](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ifilloverlay/get_fillformat/) metódust az átfedésen, amelyet a [get_FillOverlayEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/get_filloverlayeffect/) visszaad, az átfedés színének beállításához. Adjon át egy [FillBlendMode](https://reference.aspose.com/slides/cpp/aspose.slides/fillblendmode/) értéket a [set_Blend](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ifilloverlay/set_blend/) metódusnak, hogy szabályozza a két kitöltés kombinációját.

A példa az eredeti kék téglalapot megtartja összehasonlításként. Egy másolatra szilárd korall átfedést alkalmaz, majd a következő másolaton csak a keverési módot módosítja. Az utolsó másolaton a [DisableFillOverlayEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/disablefilloverlayeffect/) eltávolítja az átfedést, így láthatóvá válik az alap kitöltés.

```cpp
#include <DOM/Effects/IFillOverlay.h>
#include <DOM/FillBlendMode.h>
#include <DOM/FillType.h>
#include <DOM/IAutoShape.h>
#include <DOM/IColorFormat.h>
#include <DOM/IEffectFormat.h>
#include <DOM/IFillFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System::Drawing;

auto presentation = System::MakeObject<Presentation>();
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto original = shapes->AddAutoShape(ShapeType::Rectangle, 10, 15, 140, 90);
original->get_FillFormat()->set_FillType(FillType::Solid);
original->get_FillFormat()->get_SolidFillColor()->set_Color(Color::FromArgb(80, 140, 200));
original->get_LineFormat()->get_FillFormat()->set_FillType(FillType::NoFill);

auto multiply = shapes->AddClone(original);
multiply->set_X(170);
multiply->get_EffectFormat()->EnableFillOverlayEffect();
auto overlay = multiply->get_EffectFormat()->get_FillOverlayEffect();
overlay->get_FillFormat()->set_FillType(FillType::Solid);
overlay->get_FillFormat()->get_SolidFillColor()->set_Color(Color::FromArgb(200, 100, 80));
overlay->set_Blend(FillBlendMode::Multiply);

auto screen = shapes->AddClone(multiply);
screen->set_X(330);
screen->get_EffectFormat()->get_FillOverlayEffect()->set_Blend(FillBlendMode::Screen);

auto removed = shapes->AddClone(multiply);
removed->set_X(490);
removed->get_EffectFormat()->DisableFillOverlayEffect();

presentation->Save(u"fill_overlay.pptx", SaveFormat::Pptx);
```

PowerPointban a `Multiply` sötétíti a kék téglalapot, a `Screen` pedig világosítja. Az átfedés eltávolítása után az utolsó téglalap megegyezik az eredetivel.

![Négy téglalap a PowerPointban, balról jobbra: eredeti kék, Multiply-szal sötétítve, Screen-nel világosítva, és ismét kék az átfedés eltávolítása után](fill_overlay_comparison.png)

## **GYIK**

**Alkalmazhatok több hatást ugyanarra az alakzatra?**

Igen, különböző hatásokat, például árnyékot, reflexiót és fénylőt kombinálhat egyetlen alakzaton, hogy dinamikusabb megjelenést érjen el.

**Milyen alakzatokra alkalmazhatok hatásokat?**

Különféle alakzatokra alkalmazhat hatásokat, többek között autóalakzatokra, diagramokra, táblázatokra, képekre, SmartArt objektumokra, OLE objektumokra és egyebekre.

**Alkalmazhatok hatásokat csoportos alakzatokra?**

Igen, csoportos alakzatokra is alkalmazhat hatásokat. A hatás az egész csoportra lesz érvényes.