---
title: Δημιουργία και Τροποποίηση Προσαρμοσμένων Συμπεριφορών Κίνησης σε C++
linktitle: Προσαρμοσμένη Κίνηση
type: docs
weight: 151
url: /el/cpp/custom-animation/
keywords:
  - προσαρμοσμένη κίνηση
  - συμπεριφορά κίνησης
  - διαδρομή κίνησης
  - PowerPoint
  - παρουσίαση
  - C++
  - Aspose.Slides
description: "Δημιουργήστε, επιθεωρήστε και τροποποιήστε προσαρμοσμένες συμπεριφορές κίνησης και επεξεργάσιμες διαδρομές κίνησης σε παρουσιάσεις PowerPoint με το Aspose.Slides για C++."
---
## **Επισκόπηση**

Οι προσαρμοσμένες συμπεριφορές κίνησης σάς επιτρέπουν να ελέγχετε μεμονωμένες λειτουργίες μέσα σε ένα εφέ κίνησης, όπως η αλλαγή χρώματος, η περιστροφή σχήματος ή η ακολουθία επεξεργάσιμης διαδρομής κίνησης. Αυτός ο οδηγός δείχνει πώς να δημιουργήσετε και να συνδυάσετε συμπεριφορές, να ρυθμίσετε τον χρόνο τους, να επιθεωρήσετε και να τροποποιήσετε υπάρχουσες κινήσεις και να επαληθεύσετε ότι οι ιδιότητές τους παραμένουν μετά την αποθήκευση και το άνοιγμα ξανά μιας παρουσίασης.

Για προ-ορισμένα εφέ και ενεργοποιητές κλικ, δείτε [Κίνηση Σχήματος](/slides/el/cpp/shape-animation/).

## **Κατανόηση του Μοντέλου Κίνησης**

Μια κίνηση οργανώνεται ως **Timeline → Sequence → Effect → Behaviors**:

- Η [get_Timeline](https://reference.aspose.com/slides/cpp/aspose.slides/ibaseslide/get_timeline/) του slide περιέχει την κύρια ακολουθία και τις διαδραστικές ακολουθίες.
- Ένα [ISequence](https://reference.aspose.com/slides/cpp/aspose.slides.animation/isequence/) περιέχει εφέ, ενδεχομένως με στόχο διαφορετικά σχήματα.
- Ένα [IEffect](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ieffect/) προσδιορίζει το σχήμα-στόχο, το προεπιλεγμένο εφέ, το υποτύπο και το χρόνο του εφέ.
- Το [IEffect::get_Behaviors](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ieffect/get_behaviors/) περιέχει τις λειτουργίες που υλοποιούν το εφέ: αλλαγή χρώματος, μετακίνηση, περιστροφή, ορισμός ιδιότητας κ.ά.

## **Δημιουργία Ατομικών Συμπεριφορών**

Κλήστε το [ISequence::AddEffect](https://reference.aspose.com/slides/cpp/aspose.slides.animation/isequence/addeffect/) για να δημιουργήσετε ένα εφέ και να έχετε πρόσβαση στη συλλογή [get_Behaviors](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ieffect/get_behaviors/). Ένα προεπιλεγμένο εφέ μπορεί να γεμίσει αυτόματα αυτή τη συλλογή. Διατηρήστε τις λειτουργίες του όταν επεκτείνετε το προεπιλεγμένο εφέ ή χρησιμοποιήστε το [Clear](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorcollection/clear/) όταν θέλετε να τα αντικαταστήσετε σκόπιμα.

Το [IBehaviorFactory](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorfactory/) δημιουργεί τις οκτώ τύπους συμπεριφορών που απεικονίζονται παρακάτω. Η κίνηση καλύπτεται στο [Δημιουργία Διαδρομής Κίνησης](#build-a-motion-path). Κάθε παράδειγμα δημιουργίας είναι ανεξάρτητος κώδικας που εκτελείται μέσα σε μια συνάρτηση· τα παραδείγματα επεξεργασίας αργότερα αναφέρουν ποιο αρχείο εξόδου χρησιμοποιούν.

### **Περιστροφή**

Χρησιμοποιήστε το [CreateRotationEffect](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorfactory/createrotationeffect/) για να δημιουργήσετε μια περιστροφή. Το [get_By](https://reference.aspose.com/slides/cpp/aspose.slides.animation/irotationeffect/get_by/) καθορίζει μια σχετική γωνία σε μοίρες· τα [get_From](https://reference.aspose.com/slides/cpp/aspose.slides.animation/irotationeffect/get_from/) και [get_To](https://reference.aspose.com/slides/cpp/aspose.slides.animation/irotationeffect/get_to/) ορίζουν τα άκρα.

Το παράδειγμα ξεκινά με ένα εφέ Spin, αντικαθιστά τις προεπιλεγμένες λειτουργίες του με μια συμπεριφορά περιστροφής και δίνει σε αυτήν διάρκεια δύο δευτερολέπτων. Μια σχετική γωνία 90 μποιοντ εκφράζει ένα τέταρτο πλήρους περιστροφής από την αρχική προσανατολισμό του σχήματος, οπότε δεν χρειάζεται ρητή γωνία έναρξης.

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

`rotation.pptx` περιέχει ένα σχήμα και μία συμπεριφορά περιστροφής. Η συλλογή, ο χρόνος και τα παραδείγματα επεξεργασίας περιστροφής πιο κάτω χρησιμοποιούν αυτό το αρχείο.

### **Κλίμακα**

Χρησιμοποιήστε το [CreateScaleEffect](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorfactory/createscaleeffect/) με ποσοστά X/Y: τα [get_From](https://reference.aspose.com/slides/cpp/aspose.slides.animation/iscaleeffect/get_from/) και [get_To](https://reference.aspose.com/slides/cpp/aspose.slides.animation/iscaleeffect/get_to/) περιγράφουν το αρχικό και το τελικό μέγεθος, ενώ το [get_By](https://reference.aspose.com/slides/cpp/aspose.slides.animation/iscaleeffect/get_by/) περιγράφει μια σχετική αλλαγή. Εδώ, 100 σημαίνει το αρχικό μέγεθος.

Το παράδειγμα αυξάνει και τις δύο διαστάσεις από 100 % σε 125 % σε δύο δευτερόλεπτα. Η χρήση ίσων οριζόντιων και κατακόρυφων ποσοστών διατηρεί τις αναλογίες του σχήματος· διαφορετικά ποσοστά θα τραβάνε μια διάσταση περισσότερο από την άλλη.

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

### **Χρώμα**

Επιλέξτε πώς το PowerPoint πραγματοποιεί παρεμβολή μεταξύ των χρωμάτων γεμίσματος [get_From](https://reference.aspose.com/slides/cpp/aspose.slides.animation/icoloreffect/get_from/) και [get_To](https://reference.aspose.com/slides/cpp/aspose.slides.animation/icoloreffect/get_to/) με το [IColorEffect::get_ColorSpace](https://reference.aspose.com/slides/cpp/aspose.slides.animation/icoloreffect/get_colorspace/). Το [ColorSpace::RGB](https://reference.aspose.com/slides/cpp/aspose.slides.animation/colorspace/) παρεμβάλει τα κόκκινα, πράσινα και μπλε κανάλια. Το HSL χρησιμοποιεί απόχρωση, κορεσμό και φωτεινότητα. Για HSL, το [IColorEffect::get_Direction](https://reference.aspose.com/slides/cpp/aspose.slides.animation/icoloreffect/get_direction/) επιλέγει τη [clockwise or counterclockwise](https://reference.aspose.com/slides/cpp/aspose.slides.animation/colordirection/) πορεία γύρω από τον χρονομετρικό τροχό. Και οι δύο κατευθύνσεις ξεκινούν από το αρχικό χρώμα και καταλήγουν στο τελικό ενώ το σχήμα παραμένει στη θέση του.

Το παράδειγμα χρησιμοποιεί το [CreateColorEffect](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorfactory/createcoloreffect/) για να ανιματοποιήσει το γέμισμα τριών ορθογωνίων από κόκκινο σε μπλε. Και τα τρία ξεκινούν ταυτόχρονα και τρέχουν για έξι δευτερόλεπτα.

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

Ανοίξτε το `color-spaces.pptx` στο PowerPoint και πατήστε **F5** για να ξεκινήσει η παρουσίαση. Παρακολουθήστε τα γεμίσματα στη μέση της μετάβασης. Το ορθογώνιο RGB περνάει από σκούρο μωβ, το HSL‑clockwise από πράσινο, και το HSL‑counterclockwise από έντονο ματζέντα.

![Τρία ορθογώνια που αλλάζουν από κόκκινο σε μπλε στο PowerPoint μέσω σκούρου μοβ, πράσινου και ματζέντα αντίστοιχα.](color-spaces.gif)

### **Φίλτρο**

Χρησιμοποιήστε το [CreateFilterEffect](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorfactory/createfiltereffect/) για να επιλέξετε ένα ξέσπασμα. Τα [get_Type](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ifiltereffect/get_type/), [get_Subtype](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ifiltereffect/get_subtype/) και [get_Reveal](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ifiltereffect/get_reveal/) καθορίζουν το φίλτρο, την κατεύθυνση και το αν θα εμφανιστεί ή θα κρυφτεί το σχήμα.

Αυτό το παράδειγμα ρυθμίζει ένα ξέσπασμα διάρκειας δύο δευτερολέπτων που αποκαλύπτει το σχήμα χρησιμοποιώντας τον υποτύπο κατεύθυνσης προς δεξιά. Οι ρυθμίσεις του φίλτρου ανήκουν στη συμπεριφορά μέσα στο εφέ, έτσι ρυθμίζονται μετά την αφαίρεση των αρχικών λειτουργιών του προεπιλεγμένου εφέ.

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

### **Ιδιότητα**

Χρησιμοποιήστε το [CreatePropertyEffect](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorfactory/createpropertyeffect/) για να ανιματοποιήσετε την αδιαφάνεια. Τα [get_From](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ipropertyeffect/get_from/), [get_To](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ipropertyeffect/get_to/) και [get_By](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ipropertyeffect/get_by/) είναι συμβολοσειρές που ερμηνεύονται με τα [get_ValueType](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ipropertyeffect/get_valuetype/) και [get_CalcMode](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ipropertyeffect/get_calcmode/). Επιλέξτε άκρα ή σχετική μετατόπιση αντί να ορίσετε και τα τρία αδόκιμα.

Εδώ, το επιλεγμένο χαρακτηριστικό είναι η αδιαφάνεια, και οι αριθμητικές συμβολοσειρές αντιπροσωπεύουν αλλαγή από 25 % αδιαφάνειας σε πλήρη αδιαφάνεια. Η γραμμική παρεμβολή περιγράφει μια βαθμιαία αλλαγή μεταξύ των τιμών. Όταν προσαρμόζετε αυτό το παράδειγμα σε άλλο χαρακτηριστικό, επιλέξτε τύπο τιμής και τιμές άκρων που ταιριάζουν στο χαρακτηριστικό.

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

### **Ορισμός**

Χρησιμοποιήστε το [CreateSetEffect](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorfactory/createseteffect/) για να ορίσετε την ορατότητα μέσω του [get_To](https://reference.aspose.com/slides/cpp/aspose.slides.animation/iseteffect/get_to/). Μια συμπεριφορά set δεν παρεμβάλλει μεταξύ άκρων.

Το παράδειγμα επιλέγει το χαρακτηριστικό ορατότητας και ορίζει τη συμβολοσειρά `visible` όταν εκτελείται η συμπεριφορά. Στο C++, τυλίξτε τη συμβολοσειρά ως αντικείμενο πριν την αντιστοιχίσετε στη συμπεριφορά set. Το ορθογώνιο είναι ήδη ορατό σε αυτήν την ελάχιστη παρουσίαση, επομένως η εκχώρηση ίσως να μην προκαλέσει εμφανίσιμη αλλαγή από μόνη της. Η λειτουργία αυτή είναι χρήσιμη ως μέρος ενός μεγαλύτερου εφέ που ελέγχει επίσης πότε το σχήμα γίνεται κρυφό ή ορατό.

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

### **Εντολή**

Χρησιμοποιήστε το [CreateCommandEffect](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorfactory/createcommandeffect/) και ρυθμίστε τα [get_Type](https://reference.aspose.com/slides/cpp/aspose.slides.animation/icommandeffect/get_type/), [get_CommandString](https://reference.aspose.com/slides/cpp/aspose.slides.animation/icommandeffect/get_commandstring/), και [get_ShapeTarget](https://reference.aspose.com/slides/cpp/aspose.slides.animation/icommandeffect/get_shapetarget/). Τοποθετήστε μια ηχογράφηση WAV με όνομα `sample.wav` στον τρέχοντα φάκελο. Αυτό το παράδειγμα την ενσωματώνει με το [AddAudioFrameEmbedded](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addaudioframeembedded/) και προσθέτει εντολή αναπαραγωγής στο πλαίσιο ήχου.

Το πλαίσιο ήχου είναι τόσο ο στόχος του εφέ όσο και του εντολής. Αυτό συνδέει το αίτημα αναπαραγωγής με την ενσωματωμένη ηχογράφηση· μια εντολή μόνη της δεν προσδιορίζει ποιο αντικείμενο πολυμέσων ελέγχει. Το εφέ ρυθμίζεται να ξεκινά με κλικ κατά τη διάρκεια της παρουσίασης.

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

Η αποθήκευση αποθηκεύει την εντολή στο `command.pptx`; δεν αναπαράγει την ηχογράφηση. Η αναπαραγωγή απαιτεί έναν αποπαικτή παρουσίασης που υποστηρίζει την εντολή και το πολυμέσο-στόχο της.

## **Διαχείριση της Συλλογής Συμπεριφορών**

Η [IBehaviorCollection](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorcollection/) υποστηρίζει [Add](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorcollection/add/), [Insert](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorcollection/insert/), [Remove](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorcollection/remove/), και [RemoveAt](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorcollection/removeat/). Αυτό το παράδειγμα ανοίγει το `rotation.pptx`, προσθέτει κλίμακα, τη μετακινεί πριν από την περιστροφή και αφαιρεί την περιστροφή. Η αφαίρεση και η επαναεισαγωγή του ίδιου αντικειμένου αλλάζει τη θέση του χωρίς να κάνει αντίγραφο.

Η ακολουθία επεξεργασιών αλλάζει τη συλλογή από rotation–scale σε scale–rotation, και τέλος μόνο σε scale. Οι δείκτες αναφέρονται στην τρέχουσα συλλογή, έτσι η αφαίρεση χρησιμοποιεί το νέο δείκτη της περιστροφής μετά την αναδιάταξη. Η τελική απαρίθμηση επιβεβαιώνει ποια συμπεριφορά θα αποθηκευτεί.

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

Το αποτέλεσμα είναι `ScaleEffect`: παραμένει μόνο η κλιμάκωση. Η σειρά στη συλλογή από μόνη της δεν προγραμματίζει τις συμπεριφορές η μία μετά την άλλη. Καθαρίστε τη συλλογή μόνο όταν αντικαθιστάτε όλες τις λειτουργίες της.

## **Ρύθμιση Χρόνου Συμπεριφοράς**

Το [IBehavior::get_Timing](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehavior/get_timing/) εκθέτει το [ITiming](https://reference.aspose.com/slides/cpp/aspose.slides.animation/itiming/), ανεξάρτητα από το [IEffect::get_Timing](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ieffect/get_timing/). Ο χρόνος του εφέ προγραμματίζει το περιβάλλον εφέ· ο χρόνος της συμπεριφοράς περιγράφει μια λειτουργία μέσα σε αυτό.

### **Ορισμός Διάρκειας, Καθυστέρησης, Επανάληψης και Επιτάχυνσης**

Ανοίξτε το `rotation.pptx` και ορίστε [get_Duration](https://reference.aspose.com/slides/cpp/aspose.slides.animation/itiming/get_duration/) και [get_TriggerDelayTime](https://reference.aspose.com/slides/cpp/aspose.slides.animation/itiming/get_triggerdelaytime/) σε δευτερόλεπτα, έπειτα ρυθμίστε το [get_RepeatCount](https://reference.aspose.com/slides/cpp/aspose.slides.animation/itiming/get_repeatcount/). Τα [get_Accelerate](https://reference.aspose.com/slides/cpp/aspose.slides.animation/itiming/get_accelerate/) και [get_Decelerate](https://reference.aspose.com/slides/cpp/aspose.slides.animation/itiming/get_decelerate/) είναι κλάσματα της διάρκειας· κρατήστε το άθροισμά τους το πολύ 1.

Το αρχείο εισόδου είναι αυτό που δημιουργήθηκε στο παράδειγμα περιστροφής, όπου η πρώτη συμπεριφορά είναι γνωστό ότι είναι περιστροφή. Αυτό το παράδειγμα αλλάζει μόνο το χρόνο αυτής της συμπεριφοράς· η γωνία των 90 μποιοντ παραμένει αμετάβλητη. Η διατήρηση της γωνίας και του χρόνου ξεχωριστά κάνει πιο εύκολο τον έλεγχο του ρυθμού χωρίς επανακατασκευή της κίνησης.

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

Η συμπεριφορά χρησιμοποιεί διάρκεια δύο δευτερολέπτων, καθυστέρηση μισού δευτερολέπτου και επανάληψη 3 φορές. Τα πρώτα και τα τελευταία 20 % της διάρκειας χρησιμοποιούνται για επιτάχυνση και επιβράδυνση.

Άλλες πολιτικές επανάληψης περιλαμβάνουν [get_RepeatDuration](https://reference.aspose.com/slides/cpp/aspose.slides.animation/itiming/get_repeatduration/), [get_RepeatUntilEndSlide](https://reference.aspose.com/slides/cpp/aspose.slides.animation/itiming/get_repeatuntilendslide/), και [get_RepeatUntilNextClick](https://reference.aspose.com/slides/cpp/aspose.slides.animation/itiming/get_repeatuntilnextclick/); επιλέξτε μία πολιτική αντί να τις ενεργοποιήσετε όλες μαζί. Το [get_AutoReverse](https://reference.aspose.com/slides/cpp/aspose.slides.animation/itiming/get_autoreverse/) παίζει την κίνηση αντίστροφα μετά την προώθηση. Η επιτάχυνση και η επιβράδυνση εφαρμόζονται σε συνεχείς αλλαγές, όχι σε διακριτές αναθέσεις ή εντολές.

## **Δημιουργία Διαδρομής Κίνησης**

Χρησιμοποιήστε το [CreateMotionEffect](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorfactory/createmotioneffect/) για να δημιουργήσετε κίνηση. Τα [get_From](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotioneffect/get_from/), [get_To](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotioneffect/get_to/), και [get_By](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotioneffect/get_by/) περιγράφουν συντεταγμένες ή μετατοπίσεις βάσει ποσοστού. Για επεξεργάσιμη διαδρομή, δημιουργήστε ένα [MotionPath](https://reference.aspose.com/slides/cpp/aspose.slides.animation/motionpath/) και αναθέστε το στο [IMotionEffect::get_Path](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotioneffect/get_path/). Το [IMotionPath](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotionpath/) αποθηκεύει τις εντολές της διαδρομής.

Το [MotionCommandPathType](https://reference.aspose.com/slides/cpp/aspose.slides.animation/motioncommandpathtype/) επιλέγει τη λειτουργία:

| Command | Points | Meaning |
| --- | --- | --- |
| MoveTo | One | Ορίζει τη θέση έναρξης. |
| LineTo | One | Μετακινεί κατά ευθεία γραμμή προς το τέλος της. |
| CurveTo | Three | Ακολουθεί μια κυβική καμπύλη ορίζεται από δύο σημεία ελέγχου και ένα σημείο τερματισμού. |
| CloseLoop | None | Επιστρέφει στη θέση έναρξης. |
| End | None | Ολοκληρώνει τη διαδρομή. |

Το [MotionPathPointsType](https://reference.aspose.com/slides/cpp/aspose.slides.animation/motionpathpointstype/) περιγράφει τα χαρακτηριστικά επεξεργασίας σημείων, όπως γωνιακά ή λεια σημεία. Δεν αντικαθιστά τον τύπο εντολής. Χρησιμοποιήστε τύπο σημείου καμπύλης για το παράδειγμα καμπύλης παρακάτω, και τύπο γωνιακού σημείου για τα ευθύμετρα τμήματα.

Οι συντεταγμένες της διαδρομής είναι κανονικοποιημένες στις διαστάσεις του slide: μετατόπιση X 0.25 αντιπροσωπεύει το ένα τέταρτο του πλάτους του slide, όχι 0.25 μονάδες. Θετικό Y τριβάει προς τα κάτω. Οι απόλυτες εντολές ορίζουν θέσεις στο σύστημα συντεταγμένων της διαδρομής· οι σχετικές εντολές ορίζουν μετατοπίσεις από την τρέχουσα θέση. Αυτό είναι ξεχωριστό από το [get_Origin](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotioneffect/get_origin/), που επιλέγει το καρέ αναφοράς της διαδρομής, και το [get_PathEditMode](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotioneffect/get_patheditmode/), που ελέγχει πώς η διαδρομή κινείται όταν το σχήμα κινείται.

### **Δημιουργία Ευθύγραμμης Διαδρομής**

Δημιουργήστε μια συμπεριφορά κίνησης με σημείο έναρξης, ένα ευθύγραμμο τμήμα και εντολή τερματισμού. Το [IMotionPath::Add](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotionpath/add/) παίρνει τον τύπο εντολής, τα σημεία του, τον τύπο σημείου και μια σημαία σχετικής-συντεταγμένης.

Η εντολή έναρξης ορίζει (0, 0), και η γραμμή λήγει στο (0.25, 0), δίνοντας στη διαδρομή οριζόντια μετατόπιση του ενός τέταρτου του πλάτους του slide. Η εντολή τερματισμού δεν έχει σημεία συντεταγμένων. Μόλις η διαδρομή ανατεθεί, η προσθήκη της συμπεριφοράς κίνησης στο εφέ συνδέει αυτή τη διαδρομή με το ορθογώνιο.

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

`motion.pptx` περιέχει μια συμπεριφορά κίνησης με τρεις εντολές διαδρομής. Τα παραδείγματα επεξεργασίας αρχείων που ακολουθούν χρησιμοποιούν αυτή τη δομή.

### **Σύγκριση Απόλυτων και Σχετικών Συντεταγμένων**

Αυτά τα δύο αντικείμενα διαδρομής περιγράφουν την ίδια διαδρομή. Η απόλυτη εντολή λήγει στο (0.3, 0.1); η σχετική εντολή προσθέτει (0.1, 0.1) στη τρέχουσα θέση, (0.2, 0).

Και οι δύο διαδρομές ξεκινούν από την ίδια θέση. Για τη σχετική γραμμή, προσθέστε τα X και Y offset στη τρέχουσα θέση για να βρείτε το τελικό σημείο· για την απόλυτη γραμμή, διαβάστε το τελικό σημείο άμεσα. Η αλλαγή της σημαίας χωρίς μετατροπή των συντεταγμένων θα περιέγραφε διαφορετική διαδρομή.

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

Αναθέστε είτε τη μία είτε τη άλλη διαδρομή σε μια συμπεριφορά κίνησης για χρήση στην παρουσίαση. Το τελικό λογικό όρισμα επιλέγει σχετικές συντεταγμένες για αυτήν την εντολή.

<!-- visual-explanation:custom-animation:start -->
[![Ισοδύναμες διαδρομές ξεκινούν στο .2,0 και λήγουν στο .3,.1, χρησιμοποιώντας είτε απόλυτο τελικό σημείο είτε σχετικό offset .1,.1.](visual-custom-animation-2b5c03cbaedf.svg)](visual-custom-animation-2b5c03cbaedf.svg)

*Και οι δύο εντολές διαδρομής λήγουν στο (0.3, 0.1). Η απόλυτη εντολή ορίζει αυτό το τελικό σημείο· η σχετική προσθέτει (0.1, 0.1) στη τρέχουσα θέση (0.2, 0). Τα διαγράμματα δείχνουν αρίθμηση συντεταγμένων διαδρομής, όχι μετρόμενα pixel του slide.*
<!-- visual-explanation:custom-animation:end -->

### **Αντικατάσταση Γραμμής με Καμπύλη**

Ανοίξτε το `motion.pptx` και αντικαταστήστε την εντολή γραμμής με μια κυβική καμπύλη. Παρέχετε πρώτα τα δύο σημεία ελέγχου, μετά το τελικό σημείο.

Η θέση εκκίνησης παρέχεται από την προηγοούμενη εντολή. Τα πρώτα δύο σημεία διαμορφώνουν την καμπύλη, ενώ το τρίτο είναι ο προορισμός της· δεν είναι τρία διαδοχικά σημεία προορισμού. Η ενημέρωση του τύπου εντολής, του τύπου επεξεργασίας σημείων και του πίνακα σημείων μαζί διατηρεί το τμήμα συνεπές με τη νέα γεωμετρία του.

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

Η διαδρομή στο `curve.pptx` διατηρεί τρεις εντολές· η μεσαία εντολή τώρα ορίζεται ως καμπύλη.

## **Επιθεώρηση και Επεξεργασία Αποθηκευμένης Διαδρομής**

Κάθε [IMotionCmdPath](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotioncmdpath/) εκθέτει τα [get_Points](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotioncmdpath/get_points/), [get_CommandType](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotioncmdpath/get_commandtype/), [get_PointsType](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotioncmdpath/get_pointstype/), και [get_IsRelative](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotioncmdpath/get_isrelative/). Τα παραδείγματα που ακολουθούν χρησιμοποιούν τη γνωστή τρι-εντολών διαδρομή στο `motion.pptx`. Για τυχαία είσοδο, εντοπίστε το επιθυμητό εφέ και ελέγξτε τους τύπους εντολών και τον αριθμό σημείων πριν επεξεργαστείτε κατά δείκτη.

### **Ανάγνωση Εντολών και Συντεταγμένων**

Διαβάστε τη διαδρομή χωρίς να την αλλάξετε. Οι εντολές end και close-loop δεν χρειάζονται σημεία, έτσι επιτρέψτε έναν μηδενικό πίνακα σημείων.

Η έξοδος ζευγάρει κάθε εντολή με τη σημαία σχετικής‑συντεταγμένης πριν παραθέσει τα σημεία της. Αυτό σας επιτρέπει να διακρίνετε ένα άκρο από μια μετατόπιση πριν τροποποιήσετε τη διαδρομή. Μια καμπύλη θα παραθέσει τρία σημεία, ενώ η ευθεία γραμμή σε αυτό το αρχείο παραθέτει μόνο ένα.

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

Η λίστα περιέχει σημείο εκκίνησης, μια απόλυτη γραμμή που λήγει στο (0.25, 0) και εντολή end.

### **Αλλαγή Τελικού Σημείου**

Ανοίξτε το `motion.pptx` και αντικαταστήστε τον πίνακα σημείων της γραμμής για να μετακινήσετε το τέλος της.

Στο αρχείο εισόδου, ο δείκτης 0 είναι η εντολή εκκίνησης και ο δείκτης 1 είναι η γραμμή. Η αντικατάσταση του μοναδικού σημείου της γραμμής αλλάζει τον προορισμό της χωρίς να αλλάξει τον τύπο εντολής, το χρόνο ή τη θέση στη συλλογή. Επειδή η εντολή χρησιμοποιεί απόλυτες συντεταγμένες, το νέο ζεύγος ορίζει θέση αντί για προστιθέμενη μετατόπιση.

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

Η γραμμή στο `motion-endpoint.pptx` λήγει στο (0.4, 0.1); το αρχικό αρχείο παραμένει αμετάβλητο.

### **Αντικατάσταση Τμήματος**

Χρησιμοποιήστε το [Insert](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotionpath/insert/) και το [RemoveAt](https://reference.aspose.com/slides/cpp/aspose.slides.animation/imotionpath/removeat/) για να αντικαταστήσετε τη γραμμή στο `motion.pptx`. Η εισαγωγή μετακινεί την παλιά γραμμή στον δείκτη 2.

Αυτό δείχνει την αντικατάσταση αντικειμένου εντολής αντί για επεξεργασία των υπαρχουσών συντεταγμένων. Μετά την εισαγωγή, η συλλογή περιέχει προσωρινά την εντολή εκκίνησης, τη νέα γραμμή, την παλιά γραμμή και την εντολή end. Η αφαίρεση του δείκτη 2 απορρίπτει την παλιά γραμμή και αφήνει τη νέα διαδρομή στη θέση της.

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

Η αποθηκευμένη διαδρομή εξακολουθεί να έχει τρεις εντολές, με τη νέα γραμμή να λήγει στο (0.2, 0.1) και την εντολή end στο τέλος.

## **Τροποποίηση και Επαλήθευση Υπάρχουσας Συμπεριφοράς**

Όταν ο δείκτης της συμπεριφοράς είναι άγνωστος, επιλέξτε την κατά τύπο. Αυτό το παράδειγμα ανοίγει το `rotation.pptx`, βρίσκει το [IRotationEffect](https://reference.aspose.com/slides/cpp/aspose.slides.animation/irotationeffect/), αλλάζει τη γωνία και ελέγχει την αποθηκευμένη τιμή μετά το ξανά άνοιγμα.

Ο έλεγχος τύπου επιτρέπει στον βρόχο να παραλείψει συμπεριφορές που δεν είναι περιστροφές. Η δεύτερη φόρτωση διαβάζει το αποθηκευμένο αρχείο σε ξεχωριστό αντικείμενο παρουσίασης, έτσι η σύγκριση ελέγχει τα δεδομένα που έχουν αποθηκευτεί και όχι τις τιμές που παραμένουν στη μνήμη. Αυτό το παράδειγμα υποθέτει ότι το γνωστό εφέ είναι πρώτο στην κύρια ακολουθία· η επιλογή συμπεριφοράς κατά τύπο δεν εντοπίζει το σωστό εφέ σε αυθαίρετη παρουσίαση.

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

Η έξοδος είναι `Rotation preserved: True`. Εφαρμόστε το ίδιο μοτίβο ελέγχου τύπου για άλλες συμπεριφορές. Για πλήρη έλεγχο διατήρησης, συγκρίνετε το σχήμα-στόχο, το εφέ, τους τύπους και τη σειρά των συμπεριφορών, το χρόνο, και τις εντολές διαδρομής. Χρησιμοποιήστε αριθμητική ανοχή για τιμές κινητής υποδιαστολής. Για παρουσίαση με άγνωστη δομή κίνησης, δείτε [Read Shape Animations](/slides/el/cpp/shape-animation/#read-shape-animations) για διέλευση των κύριων και διαδραστικών ακολουθιών.

## **Σειρά Συμπεριφορών, Προεπιλογές και Αναπαραγωγή**

Η σειρά στη [IBehaviorCollection](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehaviorcollection/) είναι η αποθηκευμένη σειρά των λειτουργιών ενός εφέ. Δεν είναι λίστα αναπαραγωγής στην οποία κάθε συμπεριφορά περιμένει αυτόματα την προηγούμενη. Ο χρόνος και το περιβάλλον εφέ καθορίζουν το πρόγραμμα. Οι συμπεριφορές μπορούν να επικαλύπτονται, και οι λειτουργίες στην ίδια ιδιότητα μπορεί να αλληλεπιδράσουν μέσω των [get_Additive](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehavior/get_additive/) και [get_Accumulate](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ibehavior/get_accumulate/). Μην χρησιμοποιείτε μόνο την επαναταξινόμηση της συλλογής για να προγραμματίσετε το «μετακίνηση, μετά περιστροφή»· χρησιμοποιήστε ρητό χρόνο ή ξεχωριστά εφέ όπως περιγράφεται στην [Κίνηση Σχήματος](/slides/el/cpp/shape-animation/).

Το [get_Type](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ieffect/get_type/) και το [get_Subtype](https://reference.aspose.com/slides/cpp/aspose.slides.animation/ieffect/get_subtype/) του εφέ περιγράφουν το προεπιλεγμένο εφέ. Δεν είναι πλήρης περιγραφή ενός επεξεργασμένου δέντρου συμπεριφορών. Επιλέξτε το προεπιλεγμένο εφέ και τον υποτύπο πριν προσαρμόσετε τις συμπεριφορές: η αλλαγή του προεπιλεγμένου εφέ μπορεί να ξαναχτίσει τη συλλογή και να διαγράψει τις προσαρμοσμένες λειτουργίες σας. Για παράδειγμα, η αλλαγή ενός προσαρμοσμένου εφέ Spin σε Fade μπορεί να αντικαταστήσει τη συμπεριφορά περιστροφής με set και filter. Ελέγξτε ξανά τη συλλογή μετά την αλλαγή προεπιλογής ή υποτύπου. Η εκκαθάριση των προεπιλεγμένων συμπεριφορών μπορεί επίσης να αφαιρέσει λειτουργίες ορατότητας ή αρχικοποίησης που χρειάζεται το προεπιλεγμένο εφέ. Τα παραδείγματα χρησιμοποιούν ορατά σχήματα και αντικαθιστούν τις συμπεριφορές· δεν ξαναχτίζουν την υλοποίηση κάθε προεπιλογής.

## **Συμβατότητα Μορφής**

Ένα διατηρημένο δέντρο συμπεριφορών δεν εγγυάται ταυτόχρονη αναπαραγωγή σε κάθε προβολέα ή εξαγωγέα. Ελέγξτε τα αποθηκευμένα δεδομένα και το αποδιδόμενο αποτέλεσμα ξεχωριστά.

| Format or output | What to verify |
| --- | --- |
| PPTX | Χρησιμοποιήστε ως κύρια μορφή για αυτά τα παραδείγματα. Ανοίξτε ξανά το αρχείο για να επαληθεύσετε το επεξεργάσιμο δέντρο συμπεριφορών και έπειτα ελέγξτε την αναπαραγωγή στην επιθυμητή έκδοση του PowerPoint. |
| PPT | Η κληρονομική δυαδική αναπαράσταση μπορεί να διαφέρει από το PPTX. Δοκιμάστε ξεχωριστό κύκλο αποθήκευσης‑ανοίγματος και αναπαραγωγής· μη συμπεράνετε υποστήριξη για κάθε προσαρμοσ combination από την επιτυχή έξοδο PPTX. |
| PDF, PNG, JPEG, and other static slide images | Περιέχουν στατική αναπαράσταση του slide, όχι εκτελέσιμο χρονοδιάγραμμα ή εγγυημένο τελικό πλαίσιο κίνησης. |
| [HTML5](/slides/el/cpp/export-to-html5/) | Μπορεί να αναπαράγει υποστηριζόμενες κινήσεις όταν η κίνηση σχήματος είναι ενεργή στις επιλογές εξαγωγής. Δοκιμάστε προσαρμοσμένους συνδυασμούς στον περιηγητή. |
| [Animated GIF](/slides/el/cpp/convert-powerpoint-to-animated-gif/) | Αποθηκεύει αποδιδόμενα πλαίσια, όχι επεξεργάσιμες συμπεριφορές ή αλληλεπιδράσεις κλικ. Ελέγξτε την πραγματική κίνηση που αποδόθηκε. |
| [Video](/slides/el/cpp/convert-powerpoint-to-video/) | Αποδίδει πλαίσια κίνησης και τα κωδικοποιεί ως βίντεο. Η υποστήριξη περιορίζεται στις [supported animations and effects](/slides/el/cpp/convert-powerpoint-to-video/#supported-animations-and-effects) του renderer· οι εντολές και οι διαδραστικές ενέργειες δεν γίνονται επεξεργάσιμο χρονοδιάγραμμα. |

## **Συχνές Ερωτήσεις**

**Γιατί το εφέ μου περιέχει συμπεριφορές πριν προσθέσω κάτι;**

Η δημιουργία ενός προεπιλεγμένου εφέ μπορεί να δημιουργήσει τις υποκείμενες λειτουργίες του. Ελέγξτε τες πριν αποφασίσετε αν θα επεκτείνετε το προεπιλεγμένο εφέ ή θα αντικαταστήσετε τις συμπεριφορές του.

**Τοποθέτηση μιας συμπεριφοράς στην αρχή την κάνει να παίζει πρώτη;**

Όχι απαραίτητα. Η σειρά της συλλογής δεν υποκαθιστά τον χρόνο. Ελέγξτε τις καθυστερήσεις, τις διάρκειες και τις αλληλεπιδράσεις μεταξύ λειτουργιών στην ίδια ιδιότητα.

**Γιατί μια εντολή end δεν έχει σημεία;**

Αντικαθιστά το τέλος της διαδρομής και δεν χρειάζεται συντεταγμένες. Ελέγξτε για μηδενικό πίνακα σημείων όταν εξετάζετε μια διαδρομή που διαβάστηκε από αρχείο.

**Είναι μια επιτυχημένη επιστροφή-κυκλικής διαδρομής επαρκής για την επαλήθευση της αναπαραγωγής;**

Όχι. Το άνοιγμα ξανά επιβεβαιώνει τη διατήρηση των ιδιοτήτων που ελέγξατε. Δοκιμάστε τον προβολέα παρουσίασης ή την έξοδο animation ξεχωριστά για να επιβεβαιώσετε τη συμπεριφορά του οπτικού αποτελέσματος.