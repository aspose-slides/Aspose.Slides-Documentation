---
title: Skapa och ändra anpassade animeringsbeteenden i C++
linktitle: Anpassad animering
type: docs
weight: 151
url: /sv/cpp/custom-animation/
keywords:
- anpassad animering
- animeringsbeteende
- rörelsebana
- PowerPoint
- presentation
- C++
- Aspose.Slides
description: "Skapa, granska och ändra anpassade animeringsbeteenden samt redigerbara rörelsebanor i PowerPoint-presentationer med Aspose.Slides för C++."
---
## **Översikt**

Anpassade animeringsbeteenden låter dig kontrollera enskilda operationer inom en animeringseffekt, såsom att ändra en färg, rotera en form eller följa en redigerbar rörelsebana. Denna guide visar hur du skapar och kombinerar beteenden, konfigurerar deras timing, granskar och modifierar befintliga animeringar samt verifierar att deras egenskaper överlever när en presentation sparas och öppnas igen.

För fördefinierade effekter och klickutlösare, se [Formanimation](/slides/sv/cpp/shape-animation/).

## **Förstå animationsmodellen**

En animation är organiserad som **Timeline → Sequence → Effect → Behaviors**:

- Bildens [get_Timeline](https://reference.aspose.com/slides/cpp/aspose.slides/ibaseslide/get_timeline/) innehåller dess huvudsekvens och interaktiva sekvenser.
- En [ISequence](https://reference.aspose.com/slides/cpp/aspose.slides.animation/isequence/) innehåller effekter, eventuellt med olika målformer.
- En [IEffect](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ieffect/) identifierar målformen, förinställning, undertyp och effekttiming.
- [IEffect::get_Behaviors](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ieffect/get_behaviors/) innehåller de operationer som implementerar effekten: färgändring, förflyttning, rotation, sättning av en egenskap osv.

## **Skapa enskilda beteenden**

Anropa [ISequence::AddEffect](https://reference.aspose.com/slides/cpp/aspose.slides.animation/isequence/addeffect/) för att skapa en effekt och få åtkomst till dess [get_Behaviors](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ieffect/get_behaviors/)‑samling. En förinställning kan fylla i denna samling automatiskt. Behåll dess operationer när du utökar förinställningen, eller använd [Clear](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorcollection/clear/) när du medvetet ersätter dem.

[IBehaviorFactory](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorfactory/) skapar de åtta beteendetyper som illustreras nedan. Rörelse täcks i [Bygg en rörelsestråle](#build-a-motion-path). Varje skapandeexempel är självständig kod som körs i en funktion; senare redigeringsexempel anger vilken utdatafil de använder.

### **Rotation**

Använd [CreateRotationEffect](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorfactory/createrotationeffect/) för att skapa en rotation. [get_By](https://reference.aspose.com/slides/cpp/aspose.slides.animation/irotationeffect/get_by/) specificerar en relativ vinkel i grader; [get_From](https://reference.aspose.com/slides/cpp/aspose.slides.animation/irotationeffect/get_from/) och [get_To](https://reference.aspose.com/slides/cpp/aspose.slides.animation/irotationeffect/get_to/) specificerar ändpunkterna.

Exemplet börjar med en Spin‑effekt, ersätter dess förinställda operationer med ett rotationsbeteende, och ger den operationen en tvåsekunders varaktighet. En relativ vinkel på 90 grader innebär en kvartsvängning från figurens startorientering, så ingen explicit startvinkel behövs.

```cpp
#include <DOM/Animation/BehaviorFactory.h>
#include <DOM/Animation/EffectSubtype.h>
#include <DOM/Animation/EffectTriggerType.h>
#include <DOM/Animation/EffectType.h>
#include <DOM/Animation/IBehaviorCollection.h>
#include <DOM/Animation/IEffect.h>
#include <DOM/Animation/IRotationEffect.h>
#include <DOM/Animation/ISequence.h>
#include <DOM/Animation/ITiming.h>
#include <DOM/IAnimationTimeLine.h>
#include <DOM/IAutoShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Animation;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

auto effect = slide->get_Timeline()->get_MainSequence()->AddEffect(shape, EffectType::Spin, EffectSubtype::None, EffectTriggerType::OnClick);
effect->get_Behaviors()->Clear();

auto factory = MakeObject<BehaviorFactory>();
auto rotation = factory->CreateRotationEffect();
rotation->set_By(90.0f);
rotation->get_Timing()->set_Duration(2.0f);

effect->get_Behaviors()->Add(rotation);

presentation->Save(u"rotation.pptx", SaveFormat::Pptx);

presentation->Dispose();
```

`rotation.pptx` innehåller en form och ett rotationsbeteende. Samlingen, timingen och rotation‑redigerings­exemplen nedan använder den här filen.

### **Skala**

Använd [CreateScaleEffect](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorfactory/createscaleeffect/) med X/Y‑procent: [get_From](https://reference.aspose.com/slides/cpp/aspose.slides.animation/iscaleeffect/get_from/) och [get_To](https://reference.aspose.com/slides/cpp/aspose.slides.animation/iscaleeffect/get_to/) beskriver start‑ respektive slutstorlek, medan [get_By](https://reference.aspose.com/slides/cpp/aspose.slides.animation/iscaleeffect/get_by/) beskriver en relativ förändring. Här betyder 100 originalstorleken.

Exemplet ökar båda dimensionerna från 100 % till 125 % under två sekunder. Att använda lika horisontella och vertikala procent håller figurens proportioner; olika procent skulle sträcka den ena dimensionen mer än den andra.

```cpp
#include <DOM/Animation/BehaviorFactory.h>
#include <DOM/Animation/EffectSubtype.h>
#include <DOM/Animation/EffectTriggerType.h>
#include <DOM/Animation/EffectType.h>
#include <DOM/Animation/IBehaviorCollection.h>
#include <DOM/Animation/IEffect.h>
#include <DOM/Animation/IScaleEffect.h>
#include <DOM/Animation/ISequence.h>
#include <DOM/Animation/ITiming.h>
#include <DOM/IAnimationTimeLine.h>
#include <DOM/IAutoShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <drawing/point_f.h>
#include <system/array.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Animation;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::Drawing;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

auto effect = slide->get_Timeline()->get_MainSequence()->AddEffect(shape, EffectType::GrowShrink, EffectSubtype::None, EffectTriggerType::OnClick);
effect->get_Behaviors()->Clear();

auto factory = MakeObject<BehaviorFactory>();
auto scale = factory->CreateScaleEffect();
scale->set_From(PointF(100, 100));
scale->set_To(PointF(125, 125));
scale->get_Timing()->set_Duration(2.0f);

effect->get_Behaviors()->Add(scale);

presentation->Save(u"scale.pptx", SaveFormat::Pptx);

presentation->Dispose();
```

### **Färg**

Välj hur PowerPoint interpolerar mellan [get_From](https://reference.aspose.com/slides/cpp/aspose.slides.animation/icoloreffect/get_from/) och [get_To](https://reference.aspose.com/slides/cpp/aspose.slides.animation/icoloreffect/get_to/) fyllnadsfärger med [IColorEffect::get_ColorSpace](https://reference.aspose.com/slides/cpp/aspose.slides.animation/icoloreffect/get_colorspace/). [ColorSpace::RGB](https://reference.aspose.com/slides/cpp/aspose.slides.animation/colorspace/) interpolerar de röda, gröna och blå kanalerna. HSL använder nyans, mättnad och ljusstyrka. För HSL väljer [IColorEffect::get_Direction](https://reference.aspose.com/slides/cpp/aspose.slides.animation/icoloreffect/get_direction/) den [medurs eller moturs](https://reference.aspose.com/slides/cpp/aspose.slides.animation/colordirection/) vägen runt nyanscirkeln. Båda riktningarna spelar från startfärgen till slutfärgen medan figuren förblir på plats.

Exemplet använder [CreateColorEffect](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorfactory/createcoloreffect/) för att animera fyllningen av tre rektanglar från röd till blå. Alla tre startar samtidigt och kör i sex sekunder.

```cpp
#include <DOM/Animation/BehaviorFactory.h>
#include <DOM/Animation/BehaviorProperty.h>
#include <DOM/Animation/ColorDirection.h>
#include <DOM/Animation/ColorSpace.h>
#include <DOM/Animation/EffectSubtype.h>
#include <DOM/Animation/EffectTriggerType.h>
#include <DOM/Animation/EffectType.h>
#include <DOM/Animation/IBehaviorCollection.h>
#include <DOM/Animation/IBehaviorPropertyCollection.h>
#include <DOM/Animation/IColorEffect.h>
#include <DOM/Animation/IEffect.h>
#include <DOM/Animation/ISequence.h>
#include <DOM/Animation/ITiming.h>
#include <DOM/FillType.h>
#include <DOM/IAnimationTimeLine.h>
#include <DOM/IAutoShape.h>
#include <DOM/IColorFormat.h>
#include <DOM/IFillFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <drawing/color.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Animation;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::Drawing;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto factory = MakeObject<BehaviorFactory>();

struct ColorSetting
{
    String label;
    ColorSpace space;
    ColorDirection direction;
};
const ColorSetting settings[] =
{
    {u"RGB", ColorSpace::RGB, ColorDirection::Clockwise},
    {u"HSL clockwise", ColorSpace::HSL, ColorDirection::Clockwise},
    {u"HSL counterclockwise", ColorSpace::HSL, ColorDirection::CounterClockwise}
};

auto x = 30;
for (const auto& setting : settings)
{
    auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, x, 190, 210, 120);
    shape->AddTextFrame(setting.label);
    shape->get_FillFormat()->set_FillType(FillType::Solid);
    shape->get_FillFormat()->get_SolidFillColor()->set_Color(Color::get_Red());

    auto effect = slide->get_Timeline()->get_MainSequence()->AddEffect(shape, EffectType::ChangeFillColor, EffectSubtype::None, EffectTriggerType::WithPrevious);
    effect->get_Behaviors()->Clear();

    auto color = factory->CreateColorEffect();
    color->get_Properties()->Add(BehaviorProperty::get_FillColor()->get_Value());
    color->get_From()->set_Color(Color::get_Red());
    color->get_To()->set_Color(Color::get_Blue());
    color->set_ColorSpace(setting.space);
    color->set_Direction(setting.direction);
    color->get_Timing()->set_Duration(6.0f);
    effect->get_Behaviors()->Add(color);

    x += 225;
}

presentation->Save(u"color-spaces.pptx", SaveFormat::Pptx);

presentation->Dispose();
```

Öppna `color-spaces.pptx` i PowerPoint och tryck **F5** för att starta bildspelet. Observera fyllningarna halvvägs genom övergången. RGB‑rektangeln passerar genom mörkt lila, den medurs HSL‑rektangeln genom grönt och den moturs HSL‑rektangeln genom ljust magenta.

![Tre rektanglar som förändras från röd till blå i PowerPoint via mörkt lila, grönt och magenta respektive.](color-spaces.gif)

### **Filter**

Använd [CreateFilterEffect](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorfactory/createfiltereffect/) för att välja ett svep. [get_Type](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ifiltereffect/get_type/), [get_Subtype](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ifiltereffect/get_subtype/), och [get_Reveal](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ifiltereffect/get_reveal/) specificerar filtret, riktningen och huruvida figuren ska avslöjas eller döljas.

Detta exempel konfigurerar ett tvåsekunders svep som avslöjar figuren med undertypen för högerriktning. Filterinställningarna tillhör beteendet inom effekten, så de konfigureras efter att de ursprungliga operationerna i förinställningen har tagits bort.

```cpp
#include <DOM/Animation/BehaviorFactory.h>
#include <DOM/Animation/EffectSubtype.h>
#include <DOM/Animation/EffectTriggerType.h>
#include <DOM/Animation/EffectType.h>
#include <DOM/Animation/FilterEffectRevealType.h>
#include <DOM/Animation/FilterEffectSubtype.h>
#include <DOM/Animation/FilterEffectType.h>
#include <DOM/Animation/IBehaviorCollection.h>
#include <DOM/Animation/IEffect.h>
#include <DOM/Animation/IFilterEffect.h>
#include <DOM/Animation/ISequence.h>
#include <DOM/Animation/ITiming.h>
#include <DOM/IAnimationTimeLine.h>
#include <DOM/IAutoShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Animation;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

auto effect = slide->get_Timeline()->get_MainSequence()->AddEffect(shape, EffectType::Wipe, EffectSubtype::None, EffectTriggerType::OnClick);
effect->get_Behaviors()->Clear();

auto factory = MakeObject<BehaviorFactory>();
auto filter = factory->CreateFilterEffect();
filter->set_Type(FilterEffectType::Wipe);
filter->set_Subtype(FilterEffectSubtype::Right);
filter->set_Reveal(FilterEffectRevealType::In);
filter->get_Timing()->set_Duration(2.0f);

effect->get_Behaviors()->Add(filter);

presentation->Save(u"filter.pptx", SaveFormat::Pptx);

presentation->Dispose();
```

### **Egenskap**

Använd [CreatePropertyEffect](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorfactory/createpropertyeffect/) för att animera opacitet. [get_From](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ipropertyeffect/get_from/), [get_To](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ipropertyeffect/get_to/), och [get_By](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ipropertyeffect/get_by/) är strängar som tolkas med [get_ValueType](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ipropertyeffect/get_valuetype/) och [get_CalcMode](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ipropertyeffect/get_calcmode/). Välj slutpunkter eller en relativ offset snarare än att sätta alla tre okontrollerat.

Här är den valda attributen opacitet, och de numeriska strängarna representerar en förändring från 25 % opacitet till full opacitet. Linjär interpolation beskriver en gradvis förändring mellan dessa värden. När du anpassar detta exempel till en annan attribut, välj en värdetyp och slutvärden som passar den attributen.

```cpp
#include <DOM/Animation/BehaviorFactory.h>
#include <DOM/Animation/BehaviorProperty.h>
#include <DOM/Animation/EffectSubtype.h>
#include <DOM/Animation/EffectTriggerType.h>
#include <DOM/Animation/EffectType.h>
#include <DOM/Animation/IBehaviorCollection.h>
#include <DOM/Animation/IBehaviorPropertyCollection.h>
#include <DOM/Animation/IEffect.h>
#include <DOM/Animation/IPropertyEffect.h>
#include <DOM/Animation/ISequence.h>
#include <DOM/Animation/ITiming.h>
#include <DOM/Animation/PropertyCalcModeType.h>
#include <DOM/Animation/PropertyValueType.h>
#include <DOM/IAnimationTimeLine.h>
#include <DOM/IAutoShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Animation;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

auto effect = slide->get_Timeline()->get_MainSequence()->AddEffect(shape, EffectType::Fade, EffectSubtype::None, EffectTriggerType::OnClick);
effect->get_Behaviors()->Clear();

auto factory = MakeObject<BehaviorFactory>();
auto property = factory->CreatePropertyEffect();
property->get_Properties()->Add(BehaviorProperty::get_StyleOpacity()->get_Value());
property->set_ValueType(PropertyValueType::Number);
property->set_CalcMode(PropertyCalcModeType::Linear);
property->set_From(u"0.25");
property->set_To(u"1");
property->get_Timing()->set_Duration(2.0f);

effect->get_Behaviors()->Add(property);

presentation->Save(u"property.pptx", SaveFormat::Pptx);

presentation->Dispose();
```

### **Sätt**

Använd [CreateSetEffect](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorfactory/createseteffect/) för att tilldela synlighet via [get_To](https://reference.aspose.com/slides/cpp/aspose.slides.animation/iseteffect/get_to/). Ett set‑beteende interpolerar inte mellan slutpunkter.

Exemplet väljer synlighetsattributet och tilldelar strängen `visible` när beteendet körs. I C++ bör strängen först packas in i ett objekt innan den tilldelas set‑beteendet. Rektangeln är redan synlig i denna minimala presentation, så tilldelningen kanske inte ger någon uppenbar visuell förändring i sig. En sådan operation är användbar som del av en större effekt som också styr när figuren blir dold eller synlig.

```cpp
#include <DOM/Animation/BehaviorFactory.h>
#include <DOM/Animation/BehaviorProperty.h>
#include <DOM/Animation/EffectSubtype.h>
#include <DOM/Animation/EffectTriggerType.h>
#include <DOM/Animation/EffectType.h>
#include <DOM/Animation/IBehaviorCollection.h>
#include <DOM/Animation/IBehaviorPropertyCollection.h>
#include <DOM/Animation/IEffect.h>
#include <DOM/Animation/ISequence.h>
#include <DOM/Animation/ISetEffect.h>
#include <DOM/IAnimationTimeLine.h>
#include <DOM/IAutoShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <system/object_ext.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Animation;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

auto effect = slide->get_Timeline()->get_MainSequence()->AddEffect(shape, EffectType::Appear, EffectSubtype::None, EffectTriggerType::OnClick);
effect->get_Behaviors()->Clear();

auto factory = MakeObject<BehaviorFactory>();
auto set = factory->CreateSetEffect();
set->get_Properties()->Add(BehaviorProperty::get_StyleVisibility()->get_Value());
auto visibility = ObjectExt::Box<String>(u"visible");
set->set_To(visibility);

effect->get_Behaviors()->Add(set);

presentation->Save(u"set.pptx", SaveFormat::Pptx);

presentation->Dispose();
```

### **Kommando**

Använd [CreateCommandEffect](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorfactory/createcommandeffect/) och konfigurera [get_Type](https://reference.aspose.com/slides/cpp/aspose.slides.animation/icommandeffect/get_type/), [get_CommandString](https://reference.aspose.com/slides/cpp/aspose.slides.animation/icommandeffect/get_commandstring/), och [get_ShapeTarget](https://reference.aspose.com/slides/cpp/aspose.slides.animation/icommandeffect/get_shapetarget/). Placera en WAV‑inspelning med namnet `sample.wav` i arbetskatalogen. Detta exempel bäddar in den med [AddAudioFrameEmbedded](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addaudioframeembedded/) och kopplar ett spel‑kommando till ljudramen.

Ljudramen är både effektens mål och kommandots mål. Detta kopplar spel‑begäran till den inbäddade inspelningen; en kommandosträng i sig identifierar inte vilket mediaobjekt som ska kontrolleras. Effekten är konfigurerad att starta på ett musklick under bildspelet.

```cpp
#include <DOM/Animation/BehaviorFactory.h>
#include <DOM/Animation/CommandEffectType.h>
#include <DOM/Animation/EffectSubtype.h>
#include <DOM/Animation/EffectTriggerType.h>
#include <DOM/Animation/EffectType.h>
#include <DOM/Animation/IBehaviorCollection.h>
#include <DOM/Animation/ICommandEffect.h>
#include <DOM/Animation/IEffect.h>
#include <DOM/Animation/ISequence.h>
#include <DOM/IAnimationTimeLine.h>
#include <DOM/IAudioFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <system/io/file.h>
#include <system/io/file_stream.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Animation;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto audioStream = IO::File::OpenRead(u"sample.wav");
auto audioFrame = slide->get_Shapes()->AddAudioFrameEmbedded(100, 100, 40, 40, audioStream);

auto effect = slide->get_Timeline()->get_MainSequence()->AddEffect(audioFrame, EffectType::MediaPlay, EffectSubtype::None, EffectTriggerType::OnClick);
effect->get_Behaviors()->Clear();

auto factory = MakeObject<BehaviorFactory>();
auto command = factory->CreateCommandEffect();
command->set_Type(CommandEffectType::Call);
command->set_CommandString(u"play");
command->set_ShapeTarget(audioFrame);

effect->get_Behaviors()->Add(command);

presentation->Save(u"command.pptx", SaveFormat::Pptx);

audioStream->Close();

presentation->Dispose();
```

Spara lagrar kommandot i `command.pptx`; det spelar inte upp inspelningen. Uppspelning kräver en bildspelsspelare som stödjer kommandot och dess mediamål.

## **Hantera beteendesamlingen**

[IBehaviorCollection](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorcollection/) stödjer [Add](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorcollection/add/), [Insert](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorcollection/insert/), [Remove](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorcollection/remove/), och [RemoveAt](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorcollection/removeat/). Detta exempel öppnar `rotation.pptx`, lägger till skalning, flyttar den före rotation och tar bort rotationen. Att ta bort och återinfoga samma objekt ändrar dess lagrade position utan att skapa en kopia.

Redigeringen ändrar samlingen från rotation‑skala till skala‑rotation och slutligen till bara skala. Index refererar till den aktuella samlingen, så borttagningen använder rotationens nya index efter omordning. Den slutgiltiga uppräkningen bekräftar vilket beteende som kommer att sparas.

```cpp
#include <DOM/Animation/BehaviorFactory.h>
#include <DOM/Animation/IBehaviorCollection.h>
#include <DOM/Animation/IEffect.h>
#include <DOM/Animation/IScaleEffect.h>
#include <DOM/Animation/ISequence.h>
#include <DOM/Animation/ITiming.h>
#include <DOM/IAnimationTimeLine.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <drawing/point_f.h>
#include <system/array.h>
#include <system/console.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Animation;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::Drawing;

auto presentation = MakeObject<Presentation>(u"rotation.pptx");
auto effect = presentation->get_Slide(0)->get_Timeline()->get_MainSequence()->idx_get(0);
auto behaviors = effect->get_Behaviors();

auto factory = MakeObject<BehaviorFactory>();
auto scale = factory->CreateScaleEffect();
scale->set_To(PointF(125, 125));
scale->get_Timing()->set_Duration(2.0f);

behaviors->Add(scale);

behaviors->Remove(scale);
behaviors->Insert(0, scale);
behaviors->RemoveAt(1);

for (auto behavior : behaviors)
    Console::WriteLine(behavior->GetType().get_Name());

presentation->Save(u"collection-edited.pptx", SaveFormat::Pptx);

presentation->Dispose();
```

Utdata är `ScaleEffect`: endast skalning återstår. Samlingsordning i sig schemalägger inte beteenden ett efter ett. Rensa samlingen endast när du ersätter alla dess operationer.

## **Konfigurera beteendetiming**

[IBehavior::get_Timing](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehavior/get_timing/) exponerar [ITiming](https://reference.aspose.com/slides/cpp/aspose.slides.animation/itiming/), oberoende av [IEffect::get_Timing](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ieffect/get_timing/). Effekttiming schemalägger den omgivande effekten; beteendetiming beskriver en operation inom den.

### **Ställ in varaktighet, fördröjning, upprepning och acceleration**

Öppna `rotation.pptx` och sätt [get_Duration](https://reference.aspose.com/slides/cpp/aspose.slides.animation/itiming/get_duration/) samt [get_TriggerDelayTime](https://reference.aspose.com/slides/cpp/aspose.slides.animation/itiming/get_triggerdelaytime/) i sekunder, konfigurera sedan [get_RepeatCount](https://reference.aspose.com/slides/cpp/aspose.slides.animation/itiming/get_repeatcount/). [get_Accelerate](https://reference.aspose.com/slides/cpp/aspose.slides.animation/itiming/get_accelerate/) och [get_Decelerate](https://reference.aspose.com/slides/cpp/aspose.slides.animation/itiming/get_decelerate/) är andelar av varaktigheten; håll deras summa högst 1.

Ingångsfilen är den som skapades i rotations‑exemplet, där det första beteendet är känt som en rotation. Detta exempel ändrar endast den beteendets timing; dess 90‑graders vinkel förblir intakt. Att hålla vinkel och timing separata gör det lättare att justera tempot utan att bygga om animeringen.

```cpp
#include <DOM/Animation/IBehaviorCollection.h>
#include <DOM/Animation/IEffect.h>
#include <DOM/Animation/IRotationEffect.h>
#include <DOM/Animation/ISequence.h>
#include <DOM/Animation/ITiming.h>
#include <DOM/IAnimationTimeLine.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <system/object_ext.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Animation;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>(u"rotation.pptx");
auto effect = presentation->get_Slide(0)->get_Timeline()->get_MainSequence()->idx_get(0);

auto rotation = ExplicitCast<IRotationEffect>(effect->get_Behaviors()->idx_get(0));
rotation->get_Timing()->set_Duration(2.0f);
rotation->get_Timing()->set_TriggerDelayTime(0.5f);
rotation->get_Timing()->set_RepeatCount(3.0f);
rotation->get_Timing()->set_Accelerate(0.2f);
rotation->get_Timing()->set_Decelerate(0.2f);

presentation->Save(u"timing.pptx", SaveFormat::Pptx);

presentation->Dispose();
```

Beteendet använder en tvåsekunders varaktighet, en halvsekunders fördröjning och en upprepningsräkning på 3. De första och sista 20 % av varaktigheten används för acceleration respektive deceleration.

Andra upprepningspolicyer inkluderar [get_RepeatDuration](https://reference.aspose.com/slides/cpp/aspose.slides.animation/itiming/get_repeatduration/), [get_RepeatUntilEndSlide](https://reference.aspose.com/slides/cpp/aspose.slides.animation/itiming/get_repeatuntilendslide/), och [get_RepeatUntilNextClick](https://reference.aspose.com/slides/cpp/aspose.slides.animation/itiming/get_repeatuntilnextclick/); välj en policy snarare än att aktivera dem alla samtidigt. [get_AutoReverse](https://reference.aspose.com/slides/cpp/aspose.slides.animation/itiming/get_autoreverse/) spelar animeringen baklänges efter framsprånget. Acceleration och deceleration gäller kontinuerliga förändringar, inte diskreta tilldelningar eller kommandon.

## **Bygg en rörelsestråle**

Använd [CreateMotionEffect](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorfactory/createmotioneffect/) för att skapa rörelse. Dess [get_From](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotioneffect/get_from/), [get_To](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotioneffect/get_to/), och [get_By](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotioneffect/get_by/) beskriver procentbaserade koordinater eller offset. För en redigerbar bana, skapa en [MotionPath](https://reference.aspose.com/slides/cpp/aspose.slides.animation/motionpath/) och tilldela den till [IMotionEffect::get_Path](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotioneffect/get_path/). [IMotionPath](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotionpath/) lagrar bana‑kommandona.

[MotionCommandPathType](https://reference.aspose.com/slides/cpp/aspose.slides.animation/motioncommandpathtype/) väljer operationen:

| Kommando | Punkter | Betydelse |
| --- | --- | --- |
| MoveTo | One | Sätt startpositionen. |
| LineTo | One | Flytta längs ett rakt segment till dess slutpunkt. |
| CurveTo | Three | Följ en kubisk kurva definierad av två kontrollpunkter och en slutpunkt. |
| CloseLoop | None | Återvänd till startpositionen. |
| End | None | Avsluta banan. |

[MotionPathPointsType](https://reference.aspose.com/slides/cpp/aspose.slides.animation/motionpathpointstype/) beskriver punktredigeringskarakteristik, såsom hörn‑ eller släta punkter. Det ersätter inte kommandotypen. Använd en kurvpunkttyp för kurvexemplet nedan, och en hörnpunkttyp för de raka segmenten.

Banakordinater normaliseras till bildens dimensioner: en X‑förflyttning på 0,25 representerar en fjärdedel av bildbredden, inte 0,25 punkter. Positiv Y går nedåt. Absoluta kommandon specificerar positioner i bana‑koordinatsystemet; relativa kommandon specificerar offset från nuvarande position. Detta är skilt från [get_Origin](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotioneffect/get_origin/), som väljer banans referensram, och [get_PathEditMode](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotioneffect/get_patheditmode/), som styr hur banan rör sig när figuren flyttas.

### **Skapa en rak bana**

Skapa ett rörelsesbeteende med en startpunkt, ett rakt segment och ett slut‑kommando. [IMotionPath::Add](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotionpath/add/) tar kommandotyp, dess punkter, punkttypen och en flagga för relativ‑koordinat.

Startkommandot etablerar (0, 0), och linjen slutar vid (0,25, 0), vilket ger banan ett horisontellt förskjutning på en fjärdedel av bildbredden. Slut‑kommandot har inga koordinatpunkter. När banan är tilldelad länkas rörelsesbeteendet till effekten och därmed till rektangeln.

```cpp
#include <DOM/Animation/BehaviorFactory.h>
#include <DOM/Animation/EffectSubtype.h>
#include <DOM/Animation/EffectTriggerType.h>
#include <DOM/Animation/EffectType.h>
#include <DOM/Animation/IBehaviorCollection.h>
#include <DOM/Animation/IEffect.h>
#include <DOM/Animation/IMotionCmdPath.h>
#include <DOM/Animation/IMotionEffect.h>
#include <DOM/Animation/IMotionPath.h>
#include <DOM/Animation/ISequence.h>
#include <DOM/Animation/ITiming.h>
#include <DOM/Animation/MotionCommandPathType.h>
#include <DOM/Animation/MotionOriginType.h>
#include <DOM/Animation/MotionPath.h>
#include <DOM/Animation/MotionPathPointsType.h>
#include <DOM/IAnimationTimeLine.h>
#include <DOM/IAutoShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <drawing/point_f.h>
#include <system/array.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Animation;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::Drawing;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 100, 100, 160, 80);

auto effect = slide->get_Timeline()->get_MainSequence()->AddEffect(shape, EffectType::PathRight, EffectSubtype::None, EffectTriggerType::OnClick);
effect->get_Behaviors()->Clear();

auto factory = MakeObject<BehaviorFactory>();
auto motion = factory->CreateMotionEffect();
motion->set_Origin(MotionOriginType::Layout);
motion->get_Timing()->set_Duration(2.0f);

auto path = MakeObject<MotionPath>();
auto startPoints = MakeArray<PointF>({ PointF(0, 0) });
path->Add(MotionCommandPathType::MoveTo, startPoints, MotionPathPointsType::Auto, false);
auto linePoints = MakeArray<PointF>({ PointF(0.25f, 0) });
path->Add(MotionCommandPathType::LineTo, linePoints, MotionPathPointsType::Corner, false);
auto endPoints = MakeArray<PointF>(0);
path->Add(MotionCommandPathType::End, endPoints, MotionPathPointsType::None, false);

motion->set_Path(path);
effect->get_Behaviors()->Add(motion);

presentation->Save(u"motion.pptx", SaveFormat::Pptx);

presentation->Dispose();
```

`motion.pptx` innehåller ett rörelsesbeteende med tre bana‑kommandon. Följande fil‑redigeringsexempel använder denna kända struktur.

### **Jämför absoluta och relativa koordinater**

Dessa två bana‑objekt beskriver samma rutt. Det absoluta kommandot slutar vid (0,3, 0,1); det relativa kommandot lägger till (0,1, 0,1) till den nuvarande positionen, (0,2, 0).

Båda banorna startar på samma position. För den relativa linjen adderas X‑ och Y‑offsetarna till den nuvarande positionen för att erhålla slutpunkten; för den absoluta linjen läses slutpunkten direkt. Att byta flagga utan att konvertera koordinaterna skulle beskriva en annan rutt.

```cpp
#include <DOM/Animation/IMotionCmdPath.h>
#include <DOM/Animation/IMotionPath.h>
#include <DOM/Animation/MotionCommandPathType.h>
#include <DOM/Animation/MotionPath.h>
#include <DOM/Animation/MotionPathPointsType.h>
#include <drawing/point_f.h>
#include <system/array.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Animation;
using namespace System;
using namespace System::Drawing;

auto absolutePath = MakeObject<MotionPath>();
auto startPoints = MakeArray<PointF>({ PointF(0.2f, 0) });
absolutePath->Add(MotionCommandPathType::MoveTo, startPoints, MotionPathPointsType::Auto, false);
auto absoluteEndPoints = MakeArray<PointF>({ PointF(0.3f, 0.1f) });
absolutePath->Add(MotionCommandPathType::LineTo, absoluteEndPoints, MotionPathPointsType::Corner, false);

auto relativePath = MakeObject<MotionPath>();
auto relativeStartPoints = MakeArray<PointF>({ PointF(0.2f, 0) });
relativePath->Add(MotionCommandPathType::MoveTo, relativeStartPoints, MotionPathPointsType::Auto, false);
auto relativeOffsets = MakeArray<PointF>({ PointF(0.1f, 0.1f) });
relativePath->Add(MotionCommandPathType::LineTo, relativeOffsets, MotionPathPointsType::Corner, true);
```

Tilldela antingen bana till ett rörelsesbeteende för att använda den i en presentation. Det sista booleska argumentet väljer relativa koordinater för det kommandot.


<!-- visual-explanation:custom-animation:start -->
[![Ekvivalenta rutter startar vid .2,0 och slutar vid .3,.1, med antingen en absolut slutpunkt eller en relativ .1,.1 offset.](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*Båda bana‑kommandona slutar vid (0,3, 0,1). Det absoluta kommandot specificerar den slutpunkten; det relativa kommandot adderar (0,1, 0,1) till den nuvarande positionen (0,2, 0). Diagrammen visar bana‑koordinataritmetik, inte uppmätt bildpixel.*
<!-- visual-explanation:custom-animation:end -->

### **Ersätt en linje med en kurva**

Öppna `motion.pptx` och ersätt dess linjekommando med en kubisk kurva. Ange först de två kontrollpunkterna, följt av slutpunkten.

Startpositionen levereras av föregående kommando. De två första punkterna formar kurvan, medan den tredje är dess destination; de är inte tre successiva destinationer. Att uppdatera kommandotyp, punktredigeringstyp och punktarray samtidigt håller segmentet konsekvent med sin nya geometri.

```cpp
#include <DOM/Animation/IBehaviorCollection.h>
#include <DOM/Animation/IEffect.h>
#include <DOM/Animation/IMotionCmdPath.h>
#include <DOM/Animation/IMotionEffect.h>
#include <DOM/Animation/IMotionPath.h>
#include <DOM/Animation/ISequence.h>
#include <DOM/Animation/MotionCommandPathType.h>
#include <DOM/Animation/MotionPathPointsType.h>
#include <DOM/IAnimationTimeLine.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <drawing/point_f.h>
#include <system/array.h>
#include <system/object_ext.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Animation;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::Drawing;

auto presentation = MakeObject<Presentation>(u"motion.pptx");
auto effect = presentation->get_Slide(0)->get_Timeline()->get_MainSequence()->idx_get(0);
auto motion = ExplicitCast<IMotionEffect>(effect->get_Behaviors()->idx_get(0));

auto path = motion->get_Path();
path->idx_get(1)->set_CommandType(MotionCommandPathType::CurveTo);
path->idx_get(1)->set_PointsType(MotionPathPointsType::CurveSmooth);
auto curvePoints = MakeArray<PointF>({ PointF(0.1f, 0), PointF(0.2f, 0.1f), PointF(0.3f, 0.1f) });
path->idx_get(1)->set_Points(curvePoints);

presentation->Save(u"curve.pptx", SaveFormat::Pptx);

presentation->Dispose();
```

Banan i `curve.pptx` har fortfarande tre kommandon; dess mellankommando definierar nu en kurva.

## **Granska och redigera en sparad bana**

Varje [IMotionCmdPath](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotioncmdpath/) exponerar [get_Points](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotioncmdpath/get_points/), [get_CommandType](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotioncmdpath/get_commandtype/), [get_PointsType](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotioncmdpath/get_pointstype/), och [get_IsRelative](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotioncmdpath/get_isrelative/). Följande exempel använder den kända tre‑kommandobanan i `motion.pptx`. För godtycklig indata, lokalisera den avsedda effekten och kontrollera kommandotyper och punktantal innan du redigerar efter index.

### **Läs kommandon och koordinater**

Läs banan utan att ändra den. Slut‑ och close‑loop‑kommandon kräver inga punkter, så tillåt en null‑punktarray.

Utdata parar varje kommando med dess relativ‑koordinat‑flagga innan punkterna listas. Detta låter dig skilja en slutpunkt från en offset innan du modifierar banan. En kurva skulle lista tre punkter, medan den raka linjen i den här filen listar endast en.

```cpp
#include <DOM/Animation/IBehaviorCollection.h>
#include <DOM/Animation/IEffect.h>
#include <DOM/Animation/IMotionCmdPath.h>
#include <DOM/Animation/IMotionEffect.h>
#include <DOM/Animation/IMotionPath.h>
#include <DOM/Animation/ISequence.h>
#include <DOM/Animation/MotionCommandPathType.h>
#include <DOM/IAnimationTimeLine.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <drawing/point_f.h>
#include <system/array.h>
#include <system/console.h>
#include <system/object_ext.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Animation;
using namespace System;

auto presentation = MakeObject<Presentation>(u"motion.pptx");
auto effect = presentation->get_Slide(0)->get_Timeline()->get_MainSequence()->idx_get(0);
auto motion = ExplicitCast<IMotionEffect>(effect->get_Behaviors()->idx_get(0));

auto path = motion->get_Path();
for (auto segment : path)
{
    Console::WriteLine(u"{0}, relative: {1}", segment->get_CommandType(), segment->get_IsRelative());
    if (segment->get_Points() != nullptr)
        for (auto point : segment->get_Points())
            Console::WriteLine(u"X={0}, Y={1}", point.get_X(), point.get_Y());
}

presentation->Dispose();
```

Listan innehåller en startpunkt, en absolut linje som slutar vid (0,25, 0), och ett slut‑kommando.

### **Ändra en slutpunkt**

Öppna `motion.pptx` och ersätt linjens punktarray för att flytta dess slutpunkt.

I indatafilen är index 0 startkommandot och index 1 linjen. Att ersätta linjens enda punkt ändrar dess destination utan att ändra kommandotyp, timing eller position i samlingen. Eftersom kommandot använder absoluta koordinater specificerar det nya paret en position snarare än en tillagd offset.

```cpp
#include <DOM/Animation/IBehaviorCollection.h>
#include <DOM/Animation/IEffect.h>
#include <DOM/Animation/IMotionCmdPath.h>
#include <DOM/Animation/IMotionEffect.h>
#include <DOM/Animation/IMotionPath.h>
#include <DOM/Animation/ISequence.h>
#include <DOM/IAnimationTimeLine.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <drawing/point_f.h>
#include <system/array.h>
#include <system/object_ext.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Animation;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::Drawing;

auto presentation = MakeObject<Presentation>(u"motion.pptx");
auto effect = presentation->get_Slide(0)->get_Timeline()->get_MainSequence()->idx_get(0);

auto motion = ExplicitCast<IMotionEffect>(effect->get_Behaviors()->idx_get(0));
auto endpointPoints = MakeArray<PointF>({ PointF(0.4f, 0.1f) });
motion->get_Path()->idx_get(1)->set_Points(endpointPoints);

presentation->Save(u"motion-endpoint.pptx", SaveFormat::Pptx);

presentation->Dispose();
```

Linjen i `motion-endpoint.pptx` slutar vid (0,4, 0,1); originalfilen förblir oförändrad.

### **Ersätt ett segment**

Använd [Insert](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotionpath/insert/) och [RemoveAt](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotionpath/removeat/) för att ersätta linjen i `motion.pptx`. Infogning flyttar den gamla linjen till index 2.

Detta demonstrerar att ersätta ett kommandoobjekt snarare än att redigera dess befintliga koordinater. Efter infogning innehåller samlingen tillfälligt startkommandot, den nya linjen, den gamla linjen och slut‑kommandot. Att ta bort index 2 kastar den gamla linjen och lämnar den nya rutten på plats.

```cpp
#include <DOM/Animation/IBehaviorCollection.h>
#include <DOM/Animation/IEffect.h>
#include <DOM/Animation/IMotionCmdPath.h>
#include <DOM/Animation/IMotionEffect.h>
#include <DOM/Animation/IMotionPath.h>
#include <DOM/Animation/ISequence.h>
#include <DOM/Animation/MotionCommandPathType.h>
#include <DOM/Animation/MotionPathPointsType.h>
#include <DOM/IAnimationTimeLine.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <drawing/point_f.h>
#include <system/array.h>
#include <system/object_ext.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Animation;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::Drawing;

auto presentation = MakeObject<Presentation>(u"motion.pptx");
auto effect = presentation->get_Slide(0)->get_Timeline()->get_MainSequence()->idx_get(0);
auto motion = ExplicitCast<IMotionEffect>(effect->get_Behaviors()->idx_get(0));

auto path = motion->get_Path();
auto linePoints = MakeArray<PointF>({ PointF(0.2f, 0.1f) });
path->Insert(1, MotionCommandPathType::LineTo, linePoints, MotionPathPointsType::Corner, false);
path->RemoveAt(2);

presentation->Save(u"motion-edited.pptx", SaveFormat::Pptx);

presentation->Dispose();
```

Den sparade banan har fortfarande tre kommandon, med den nya linjen som slutar vid (0,2, 0,1) och slut‑kommandot sist.

## **Modifiera och verifiera ett befintligt beteende**

När beteendets index är okänt, välj det efter typ. Detta exempel öppnar `rotation.pptx`, hittar dess [IRotationEffect](https://reference.aspose.com/slides/cpp/aspose.slides.animation/irotationeffect/), ändrar vinkeln och kontrollerar det sparade värdet efter en ny öppning.

Typkontrollen gör att loopen kan hoppa över beteenden som inte är rotationer. Den andra laddningen läser den sparade filen i ett separat presentationsobjekt, så jämförelsen kontrollerar beständiga data snarare än värdet som fortfarande hålls i minnet. Detta exempel förutsätter fortfarande att den kända effekten är den första i huvudsekvensen; att välja ett beteende efter typ hittar inte alltid rätt effekt i en godtycklig presentation.

```cpp
#include <DOM/Animation/IBehaviorCollection.h>
#include <DOM/Animation/IEffect.h>
#include <DOM/Animation/IRotationEffect.h>
#include <DOM/Animation/ISequence.h>
#include <DOM/IAnimationTimeLine.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <cmath>
#include <system/console.h>
#include <system/object_ext.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Animation;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>(u"rotation.pptx");
auto effect = presentation->get_Slide(0)->get_Timeline()->get_MainSequence()->idx_get(0);

for (auto behavior : effect->get_Behaviors())
{
    auto rotation = DynamicCast<IRotationEffect>(behavior);
    if (rotation != nullptr)
        rotation->set_By(180.0f);
}

presentation->Save(u"rotation-edited.pptx", SaveFormat::Pptx);

auto reopened = MakeObject<Presentation>(u"rotation-edited.pptx");
auto savedEffect = reopened->get_Slide(0)->get_Timeline()->get_MainSequence()->idx_get(0);

for (auto behavior : savedEffect->get_Behaviors())
{
    auto rotation = DynamicCast<IRotationEffect>(behavior);
    if (rotation != nullptr)
        Console::WriteLine(u"Rotation preserved: {0}", std::abs(rotation->get_By() - 180.0f) < 0.001f);
}

presentation->Dispose();
reopened->Dispose();
```

Utdata är `Rotation preserved: True`. Använd samma typkontrollsmönster för andra beteenden. För en fullständig bevarande‑kontroll, jämför målformen, effekten, beteendetyper och -ordning, timing samt bana‑kommandon. Använd en numerisk tolerans för flyttalsvärden. För en presentation med okänt animeringslayout, se [Read Shape Animations](/slides/sv/cpp/shape-animation/#read-shape-animations) för traversal av huvud‑ och interaktiva sekvenser.

## **Beteendeordning, förinställningar och uppspelning**

Ordningen i [IBehaviorCollection](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorcollection/) är den lagrade ordningen för en effekt's operationer. Det är inte en spellista där varje beteende automatiskt väntar på det föregående. Timing och den omslutande effekten bestämmer schemaläggning. Beteenden kan överlappa, och operationer på samma egenskap kan interagera via [get_Additive](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehavior/get_additive/) och [get_Accumulate](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehavior/get_accumulate/). Använd inte bara omordning av samlingen för att schemalägga ”flytta, sedan rotera”; använd explicit timing eller separata effekter enligt beskrivningen i [Formanimation](/slides/sv/cpp/shape-animation/).

Effektens [get_Type](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ieffect/get_type/) och [get_Subtype](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ieffect/get_subtype/) beskriver dess förinställning. De är inte en komplett beskrivning av ett redigerat beteendeträd. Välj förinställning och undertyp innan du anpassar beteenden: att ändra förinställningen kan bygga om samlingen och kasta dina anpassade operationer. Till exempel kan en förändring från en anpassad Spin‑effekt till Fade ersätta dess rotationsbeteende med set‑ och filter‑beteenden. Granska samlingen igen efter att du ändrat förinställning eller undertyp. Att rensa förinställningsbeteenden kan också ta bort synlighets‑ eller initieringsoperationer som förinställningen behöver. Exemplen använder avsiktligt synliga former och ersätter beteendena; de rekonstruerar inte varje förinställnings implementation.

## **Formatkompatibilitet**

Ett bevarat beteendeträd garanterar inte identisk uppspelning i varje visare eller export‑renderare. Kontrollera sparade data och den renderade utdata separat.

| Format eller utdata | Vad som bör verifieras |
| --- | --- |
| PPTX | Använd som primärt format för dessa exempel. Öppna igen för att verifiera det redigerbara beteendeträdet, och kontrollera sedan uppspelning i den avsedda PowerPoint‑versionen. |
| PPT | Äldre binär representation kan skilja sig från PPTX. Testa en separat spara‑och‑öppna‑cykel och uppspelning; dra inte slutsatsen att varje anpassad kombination stöds bara för att PPTX‑utdata lyckas. |
| PDF, PNG, JPEG och andra statiska bildformat | Innehåller en statisk bildrepresentation, inte en spelbar beteendetidslinje eller en garanterad slut‑animationsram. |
| [HTML5](/slides/sv/cpp/export-to-html5/) | Kan spela stödde animeringar när formanimation är aktiverad i exportalternativen. Testa anpassade kombinationer i webbläsaren. |
| [Animated GIF](/slides/sv/cpp/convert-powerpoint-to-animated-gif/) | Lagrar renderade ramar, inte redigerbara beteenden eller klick‑utlösta interaktioner. Kontrollera den faktiska renderade rörelsen. |
| [Video](/slides/sv/cpp/convert-powerpoint-to-video/) | Renderar animationsramar och kodar dem som video. Stödet är begränsat till renderarens [supported animations and effects](/slides/sv/cpp/convert-powerpoint-to-video/#supported-animations-and-effects); kommandon och interaktiva händelser blir inte en redigerbar tidslinje. |

## **FAQ**

**Varför innehåller min effekt beteenden innan jag lagt till några?**

Att skapa en fördefinierad effekt kan skapa dess underliggande operationer. Granska dem innan du bestämmer dig för att utöka förinställningen eller ersätta dess beteenden.

**Gör det att flytta ett beteende till början att det spelas först?**

Inte nödvändigtvis. Samlingsordning är ingen ersättning för timing. Kontrollera fördröjningar, varaktigheter och interaktioner mellan operationer på samma egenskap.

**Varför har ett slut‑kommando inga punkter?**

Det markerar banans slut och kräver inga koordinater. Kontrollera en null‑punktarray när du granskar en bana läst från en fil.

**Är en lyckad runda‑trip tillräcklig för att bekräfta uppspelning?**

Nej. En omöppning bekräftar bevarandet av de egenskaper du kontrollerade. Testa bildspelaren eller den animerade exporten separat för att bekräfta dess visuella beteende.