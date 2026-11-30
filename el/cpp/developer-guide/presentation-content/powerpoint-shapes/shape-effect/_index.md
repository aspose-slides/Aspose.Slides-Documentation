---
title: Εφαρμογή εφέ σχήματος σε παρουσιάσεις με C++
linktitle: Εφέ σχήματος
type: docs
weight: 30
url: /el/cpp/shape-effect/
keywords:
- εφέ σχήματος
- εφέ σκιάς
- εφέ αντανακλαστήρα
- εφέ λάμψης
- εφέ απαλών άκρων
- μορφή εφέ
- PowerPoint
- παρουσίαση
- C++
- Aspose.Slides
description: "Μετατρέψτε τα αρχεία PPT και PPTX σας με προχωρημένα εφέ σχήματος χρησιμοποιώντας το Aspose.Slides for C++ — δημιουργήστε εντυπωσιακές, επαγγελματικές διαφάνειες σε δευτερόλεπτα."
---
## **Εισαγωγή**

Ενώ τα εφέ στο PowerPoint μπορούν να χρησιμοποιηθούν για να κάνουν ένα σχήμα να ξεχωρίζει, διαφέρουν από τη [συμπλήρωση](/slides/el/cpp/shape-formatting/#gradient-fill) ή τα περιγράμματα. Χρησιμοποιώντας τα εφέ του PowerPoint, μπορείτε να δημιουργήσετε πειστικές αντανακλάσεις σε ένα σχήμα, να διαχέσετε το φως ενός σχήματος κ.λπ.

![Εφέ σχήματος](shape-effect.png)

Το PowerPoint παρέχει έξι εφέ που μπορούν να εφαρμοστούν σε σχήματα. Μπορείτε να εφαρμόσετε ένα ή περισσότερα εφέ σε ένα σχήμα.

Κάποιες συνδυασμοί εφέ φαίνονται καλύτεροι από άλλους. Για αυτόν το λόγο, το PowerPoint διαθέτει επιλογές στην **Preset**. Οι επιλογές Preset είναι ουσιαστικά ένας συνδυασμός δύο ή περισσότερων εφέ που είναι γνωστό ότι ταιριάζουν καλά μαζί. Με αυτόν τον τρόπο, επιλέγοντας ένα preset, δεν χρειάζεται να σπαταλάτε χρόνο δοκιμάζοντας ή συνδυάζοντας διαφορετικά εφέ για να βρείτε έναν ωραίο συνδυασμό.

Το Aspose.Slides παρέχει ιδιότητες και μεθόδους στην κλάση [EffectFormat](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/) που σας επιτρέπουν να εφαρμόζετε τα ίδια εφέ σε σχήματα σε παρουσιάσεις PowerPoint.

## **Εφαρμογή εφέ σκιάς**

Το Aspose.Slides for C++ υποστηρίζει εξωτερικές και εσωτερικές σκιές για σχήματα. Μπορείτε να προσαρμόσετε το χρώμα, την κατεύθυνση, την απόσταση και την ακτίνα θολώματος ώστε να ταιριάζει με το σχεδιασμό της παρουσίασής σας.

### **Εφαρμογή εξωτερικής σκιάς**

Χρησιμοποιήστε μια εξωτερική σκιά για να κάνετε μια κάρτα ή ένα πάνελ να ξεχωρίζει από το φόντο της διαφάνειας. Η σκιά επεκτείνεται πέρα από τις άκρες του σχήματος, δημιουργώντας την εντύπωση ότι το σχήμα είναι ανάκλθηκε πάνω από τη διαφάνεια. Ρυθμίστε το χρώμα, την κατεύθυνση, την απόσταση και την ακτίνα θολώματος ώστε να ταιριάζει με τον φωτισμό και το στυλ του πρότυπού σας.

Αυτός ο κώδικας C++ δείχνει πώς να εφαρμόσετε το [εφέ εξωτερικής σκιάς](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/get_outershadoweffect/) σε ένα ορθογώνιο:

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

![Εφέ σκιάς](shadow_effect.png)

#### **Έλεγχος κατεύθυνσης σκιάς όταν ένα σχήμα περιστρέφεται**

Από προεπιλογή, μια εξωτερική σκιά περιστρέφεται μαζί με το σχήμα της. Για να φανούν σχήματα με διαφορετικές περιστροφές φωτισμένα από την ίδια κατεύθυνση, καλέστε το [set_RotateShadowWithShape](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ioutershadow/set_rotateshadowwithshape/) με `false` και χρησιμοποιήστε το [set_Direction](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ioutershadow/set_direction/) για να δώσετε στις σκιές τους την ίδια γωνία.

Το παράδειγμα δημιουργεί δύο βέλη με γκρίζες σκιές μετατοπισμένες προς τα δεξιά (0°). Στη συνέχεια διπλασιάζει τη διαφάνεια και περιστρέφει και τα δύο βέλη 90° δεξιόστροφα.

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

Στη δεύτερη διαφάνεια, το αριστερό βέλος ρίχνει τη σκιά του προς τα κάτω, ενώ το δεξιό βέλος εξακολουθεί να ρίχνει τη σκιά του προς τα δεξιά. Η ρυθμισμένη κατεύθυνση παραμένει 0° και για τις δύο σκιές.

![Απόδοση PowerPoint πριν και μετά περιστροφή 90°. Και οι δύο σκιές ξεκινούν στα δεξιά. Μετά την περιστροφή, η σκιά κινείται κάτω από το αριστερό βέλος και παραμένει στα δεξιά του δεξιού βέλους.](arrow-shadow-rotation.png)

### **Εφαρμογή εσωτερικής σκιάς**

Όταν αναπαράγετε το οπτικό στυλ ενός προτύπου, χρησιμοποιήστε μια εσωτερική σκιά για να δώσετε σε μια κάρτα ή ένα πάνελ μια εσομένη εμφάνιση. Μια εξωτερική σκιά επεκτείνεται έξω από το σχήμα και κάνει να φαίνεται ανάκλθηκε, ενώ μια εσωτερική σκιά σκιαδίζει το εσωτερικό των άκρων του.

Καλέστε το [EnableInnerShadowEffect](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/enableinnershadoweffect/), στη συνέχεια διαμορφώστε το [InnerShadowEffect](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/get_innershadoweffect/). Μεγαλύτερες τιμές ακτίνας θολώματος δημιουργούν πιο ήπια άκρα.

Αυτό το παράδειγμα C++ δημιουργεί μια ανοιχτό μπλε κάρτα με μια σκούρα γκρι εσωτερική σκιά και την αποθηκεύει ως αρχείο PPTX:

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

![Ανοιχτό μπλε ορθογώνιο με εσωτερική σκιά](inner_shadow_effect.png)

Για να αφαιρέσετε την εσωτερική σκιά, καλέστε το [DisableInnerShadowEffect](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/disableinnershadoweffect/) στο format εφέ του σχήματος.

### **Εφαρμογή, αλλαγή και αφαίρεση προεπιλεγμένης σκιάς**

Καλέστε το [EnablePresetShadowEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/enablepresetshadoweffect/) και χρησιμοποιήστε το [set_Preset](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ipresetshadow/set_preset/) για να επιλέξετε έναν [PresetShadowType](https://reference.aspose.com/slides/cpp/aspose.slides/presetshadowtype/). Για να αλλάξετε στυλ, τροποποιήστε το preset στο ίδιο σχήμα. Καλέστε το [DisablePresetShadowEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/disablepresetshadoweffect/) για να αφαιρέσετε τη σκιά διατηρώντας τη συμπλήρωση και το περίγραμμα.

Αυτό το παράδειγμα διατηρεί ένα αντίγραφο του ορθογωνίου σε κάθε στάδιο. Και οι δύο σκιές έχουν μετατόπιση 10 σημεία. Μία κατεύθυνση 225° τοποθετεί την πρώτη σκιά πάνω και αριστερά του ορθογωνίου, ενώ η 45° τοποθετεί τη δεύτερη κάτω και δεξιά.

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

| Αρχικό | Πρώτο preset | Δεύτερο preset | Μετά την αφαίρεση |
| :---: | :---: | :---: | :---: |
| ![Χωρίς σκιά](preset_shadow_original.png) | ![Σκιά Πάνω αριστερά](preset_shadow_top_left.png) | ![Σκιά Κάτω δεξιά](preset_shadow_bottom_right.png) | ![Χωρίς σκιά μετά την αφαίρεση](preset_shadow_removed.png) |

## **Εφαρμογή εφέ αντανακλαστήρας**

Για να εφαρμόσετε ένα εφέ αντανακλαστήρας στο Aspose.Slides for C++, μπορείτε να προσθέσετε μια καθρέπτική αντανακλαστήρα σε σχήματα, ρυθμίζοντας παραμέτρους όπως η απόσταση, η διαφάνεια και το μέγεθος. Αυτό το εφέ ενισχύει την αισθητική των παρουσιάσεών σας δίνοντας στα σχήματα μια πιο επεξεργασμένη και εκλεπτυσμένη εμφάνιση. Είναι εύκολο στην υλοποίηση με απλό κώδικα, επιτρέποντας γρήγορη εφαρμογή σε πολλαπλά στοιχεία για συνεπές σχεδιασμό.

Αυτός ο κώδικας C++ δείχνει πώς να εφαρμόσετε το [εφέ αντανακλαστήρα](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/get_reflectioneffect/) σε ένα σχήμα:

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

![Εφέ αντανακλαστήρα](reflection_effect.png)

## **Εφαρμογή εφέ λάμψης**

Για να εφαρμόσετε ένα εφέ λάμψης σε σχήμα στο Aspose.Slides for C++, μπορείτε να προσθέσετε μια ήπια, λαμπερή αύρα γύρω από τα σχήματα, ρυθμίζοντας ιδιότητες όπως το χρώμα και το μέγεθος. Αυτό το εφέ βοηθά τα σχήματα να ξεχωρίζουν και προσθέτει ένα ελκυστικό, όμορφο οπτικό στοιχείο στην παρουσίασή σας. Είναι εύκολο στην υλοποίηση με ελάχιστο κώδικα, βελτιώνοντας τη συνολική εμφάνιση των διαφανειών σας.

Αυτός ο κώδικας C++ δείχνει πώς να εφαρμόσετε το [εφέ λάμψης](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/get_gloweffect/) σε ένα σχήμα:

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

![Εφέ λάμψης](glow_effect.png)

## **Εφαρμογή εφέ απαλών άκρων**

Για να εφαρμόσετε ένα εφέ απαλών άκρων στο Aspose.Slides for C++, μπορείτε να δημιουργήσετε μια ομαλή, θολή μετάβαση γύρω από τις άκρες ενός σχήματος. Αυτό το εφέ προσθέτει μια πιο ήπια και διακριτική εμφάνιση, ιδανική για σχεδιασμούς που απαιτούν απαλό, μαλακό στυλ. Μπορείτε εύκολα να ρυθμίσετε παραμέτρους όπως η ακτίνα για να πετύχετε το επιθυμητό αποτέλεσμα σε διάφορα σχήματα της παρουσίασής σας.

Αυτός ο κώδικας C++ δείχνει πώς να εφαρμόσετε το [απαλά άκρα](https://reference.aspose.com/slides/cpp/aspose.slides/effectformat/get_softedgeeffect/) σε ένα σχήμα:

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

![Εφέ απαλών άκρων](soft_edges_effect.png)

## **Εφαρμογή εφέ θολώματος**

Χρησιμοποιήστε θόλωση σχήματος για να μαλακώσετε τη συμπλήρωση και το περίγραμμα ενός σχήματος διατηρώντας το σχήμα επεξεργάσιμο. Καλέστε το [SetBlurEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/setblureffect/) στο format εφέ του σχήματος. Η ακτίνα μετράται σε σημεία (1/72 ίντσα): χρησιμοποιήστε μη αρνητική τιμή· μεγαλύτερες τιμές δημιουργούν ισχυρότερο θόλωμα. Μια ακτίνα μηδέν διατηρεί την εμφάνιση όπως ήταν.

Η ρύθμιση [Grow](https://reference.aspose.com/slides/cpp/aspose.slides.effects/iblur/get_grow/) ελέγχει τα ορατά όρια του εφέ. Με `false`, το θόλωμα περιορίζεται στα αρχικά βαμμένα όρια, περιλαμβανομένου του περιγράμματος. Με `true`, το θόλωμα μπορεί να επεκταθεί πέρα από αυτά τα όρια. Καμία ρύθμιση δεν αλλάζει τη θέση ή τις διαστάσεις του σχήματος.

Η σύγκριση παρακάτω χρησιμοποιεί την ίδια συμπλήρωση, περίγραμμα και διαστάσεις σχήματος σε όλα τα βήματα. Η πρώτη γραμμή χρησιμοποιεί `grow = false`; η δεύτερη γραμμή χρησιμοποιεί `grow = true`.

![Αρχικό ορθογώνιο συγκρινόμενο με ακτίνες θολώματος 5 και 15 σημείων, με grow ανενεργό και ενεργό](shape_blur_comparison.png)

Αυτό το παράδειγμα C++ δημιουργεί ένα πορτοκαλί ορθογώνιο με σκούρο μπλε περίγραμμα, εφαρμόζει θόλωση 5 σημείων και στη συνέχεια το ενημερώνει σε θόλωση 15 σημείων καλώντας ξανά το [SetBlurEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/setblureffect/). Αποθηκεύει και τις δύο θολωμένες καταστάσεις, κατόπιν καλεί το [DisableBlurEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/disableblureffect/) και αποθηκεύει το σχήμα χωρίς θόλωση.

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

Το θόλωση σχήματος επηρεάζει τη συμπλήρωση και το περίγραμμα μαζί. Ένα εφέ απαλών άκρων φωτίζει τις άκρες του σχήματος, ενώ το θόλωση σκιάς μαλακώνει μόνο τη σκιά. Τα εφέ μετασχηματισμού εικόνας λειτουργούν στο περιεχόμενο της εικόνας· αυτό το παράδειγμα εφαρμόζει θόλωση απευθείας στο format εφέ του σχήματος χωρίς μετατροπή του σχήματος σε εικόνα.

## **Εφαρμογή επικάλυψης συμπλήρωσης**

Η μέθοδος [get_FillFormat](https://reference.aspose.com/slides/cpp/aspose.slides/ishape/get_fillformat/) ενός σχήματος επιστρέφει τη βασική μορφή συμπλήρωσης. Καλέστε το [EnableFillOverlayEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/enablefilloverlayeffect/) για να προσθέσετε μια δεύτερη συμπλήρωση. Χρησιμοποιήστε το [get_FillFormat](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ifilloverlay/get_fillformat/) στην επικάλυψη που επιστρέφει το [get_FillOverlayEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/get_filloverlayeffect/) για να ορίσετε το χρώμα της επικάλυψης. Περάστε μια τιμή [FillBlendMode](https://reference.aspose.com/slides/cpp/aspose.slides/fillblendmode/) στο [set_Blend](https://reference.aspose.com/slides/cpp/aspose.slides.effects/ifilloverlay/set_blend/) για να ελέγξετε πώς συνδυάζονται οι δύο συμπλήρωσεις.

Το παράδειγμα διατηρεί το αρχικό μπλε ορθογώνιο για σύγκριση. Εφαρμόζει μια συμπαγή κοράλια επικάλυψη σε ένα αντίγραφο, μετά αλλάζει μόνο τη λειτουργία ανάμειξης στο επόμενο αντίγραφο. Στο τελευταίο αντίγραφο, το [DisableFillOverlayEffect](https://reference.aspose.com/slides/cpp/aspose.slides/ieffectformat/disablefilloverlayeffect/) αφαιρεί την επικάλυψη για να αποκαλύψει τη βασική συμπλήρωση.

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

Στο PowerPoint, το `Multiply` σκουραίνει το μπλε ορθογώνιο και το `Screen` το φωτίζει. Μετά την αφαίρεση της επικάλυψης, το τελευταίο ορθογώνιο ταιριάζει με το αρχικό.

![Τέσσερα ορθογωνικά στο PowerPoint, από αριστερά προς δεξιά: αρχικό μπλε, σκουραμένο με Multiply, φωτισμένο με Screen, και ξανά μπλε μετά την αφαίρεση της επικάλυψης](fill_overlay_comparison.png)

## **Συχνές ερωτήσεις**

**Μπορώ να εφαρμόσω πολλαπλά εφέ στο ίδιο σχήμα;**

Ναι, μπορείτε να συνδυάσετε διαφορετικά εφέ, όπως σκιά, αντανακλαστήρα και λάμψη, σε ένα μόνο σχήμα για πιο δυναμική εμφάνιση.

**Σε ποια σχήματα μπορώ να εφαρμόσω εφέ;**

Μπορείτε να εφαρμόσετε εφέ σε διάφορα σχήματα, συμπεριλαμβανομένων των αυτόματων σχημάτων, διαγραμμάτων, πινάκων, εικόνων, αντικειμένων SmartArt, αντικειμένων OLE κ.ά.

**Μπορώ να εφαρμόσω εφέ σε ομαδοποιημένα σχήματα;**

Ναι, μπορείτε να εφαρμόσετε εφέ σε ομαδοποιημένα σχήματα. Το εφέ θα εφαρμοστεί σε ολόκληρη την ομάδα.