---
title: Προσθήκη Σχημάτων Γραμμής σε Παρουσιάσεις C++
linktitle: Γραμμή
type: docs
weight: 50
url: /el/cpp/line/
keywords:
- γραμμή
- δημιουργία γραμμής
- προσθήκη γραμμής
- απλή γραμμή
- διαμόρφωση γραμμής
- προσαρμογή γραμμής
- μορφή παύσας
- κεφαλή βέλους
- PowerPoint
- παρουσίαση
- C++
- Aspose.Slides
description: "Προσθέστε οριζόντιες γραμμές και βέλη σε διαφάνειες PowerPoint με C++ χρησιμοποιώντας το Aspose.Slides για C++. Προσαρμόστε το πλάτος της γραμμής, τα σχέδια παύσας, τα χρώματα και τις κεφαλές βέλους."
---
## **Επισκόπηση**

Aspose.Slides for C++ σάς επιτρέπει να σχεδιάζετε γραμμές σε διαφάνειες PowerPoint και να τις διαμορφώνετε σε C++. Τα παρακάτω παραδείγματα χρησιμοποιούν την ίδια οριζόντια γραμμή για να δείξουν πώς η θέση και το μήκος της ορίζονται και πώς το περίγραμμα και οι κεφαλές βέλους αλλάζουν την εμφάνισή της.

## **Δημιουργία απλής γραμμής**

Χρησιμοποιήστε [AddAutoShape](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addautoshape/) με [ShapeType::Line](https://reference.aspose.com/slides/cpp/aspose.slides/shapetype/) για να σχεδιάσετε μια γραμμή στην πρώτη διαφάνεια. Η γραμμή αρχίζει 50 σημεία από την αριστερή άκρη και 150 σημεία από το πάνω μέρος. Ένα πλάτος 300 σημείων και ύψος μηδέν την κάνουν να εκτείνεται οριζόντια προς τα δεξιά.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IAutoShape.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

slide->get_Shapes()->AddAutoShape(ShapeType::Line, 50, 150, 300, 0);

presentation->Save(u"PlainLine.pptx", SaveFormat::Pptx);
```

## **Δημιουργία γραμμής με σχήμα βέλους**

Χρησιμοποιήστε [get_LineFormat](https://reference.aspose.com/slides/cpp/aspose.slides/shape/get_lineformat/) για να διαμορφώσετε τη γραμμή και να ορίσετε τα άκρα της ανεξάρτητα. Σε αυτό το παράδειγμα, ένα μικρό ωοειδές σήμα το αριστερό άκρο και ένα μακρύ τριγωνικό βέλος δείχνει προς τα δεξιά. Το σκούρο μοβ περίγραμμα είναι 10 σημεία πλάτος, με μια παχύ λωρίδα ανάμεσα σε δύο λεπτές λωρίδες και ένα επαναλαμβανόμενο μοτίβο παύσας‑τελείας.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IAutoShape.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/LineArrowheadStyle.h>
#include <DOM/LineArrowheadLength.h>
#include <DOM/IColorFormat.h>
#include <DOM/ILineFillFormat.h>
#include <DOM/FillType.h>
#include <DOM/LineStyle.h>
#include <DOM/LineDashStyle.h>
#include <drawing/color.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto arrow = slide->get_Shapes()->AddAutoShape(ShapeType::Line, 50, 150, 300, 0);
auto lineFormat = arrow->get_LineFormat();

lineFormat->set_Style(LineStyle::ThickBetweenThin);
lineFormat->set_Width(10);
lineFormat->set_DashStyle(LineDashStyle::DashDot);
lineFormat->get_FillFormat()->set_FillType(FillType::Solid);
lineFormat->get_FillFormat()->get_SolidFillColor()->set_Color(System::Drawing::Color::get_Maroon());

lineFormat->set_BeginArrowheadStyle(LineArrowheadStyle::Oval);
lineFormat->set_BeginArrowheadLength(LineArrowheadLength::Short);
lineFormat->set_EndArrowheadStyle(LineArrowheadStyle::Triangle);
lineFormat->set_EndArrowheadLength(LineArrowheadLength::Long);

presentation->Save(u"ArrowLine.pptx", SaveFormat::Pptx);
```

## **Σύγκριση πλάτους κεφαλών βέλους**

[set_Width](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_width/) ορίζει το πάχος της γραμμής σε σημεία. Σε κάθε άκρο, το στυλ της κεφαλής βέλους καθορίζει το σχήμα, το μήκος ορίζει το μέγεθός της κατά μήκος της γραμμής και το πλάτος ορίζει το μέγεθός της κατά πλάτος της γραμμής. Τα [set_BeginArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_beginarrowheadwidth/) και [set_EndArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformat/set_endarrowheadwidth/) λαμβάνουν ένα προκαθορισμένο σχετικό μέγεθος από το [LineArrowheadWidth](https://reference.aspose.com/slides/cpp/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` ή `Wide`. Επιλέξτε ένα ορατό στυλ κεφαλής βέλους σε κάθε άκρο που θέλετε να διαμορφώσετε. Με `None`, η ρύθμιση του πλάτους δεν έχει ορατό αποτέλεσμα σε εκείνο το άκρο.

Αυτό το παράδειγμα σχεδιάζει τέσσερις γραμμές 6 σημείων με τριγωνικές κεφαλές βέλους μεσαίου μήκους. Μόνο τα πλάτη των κεφαλών βέλους αλλάζουν. Η τελευταία γραμμή συνδυάζει μια στενή αρχική κεφαλή βέλους με μια ευρεία τελική κεφαλή βέλους.

```cpp
#include <DOM/Presentation.h>
#include <DOM/ISlide.h>
#include <DOM/IShapeCollection.h>
#include <DOM/IAutoShape.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>
#include <DOM/ILineFormat.h>
#include <DOM/LineArrowheadStyle.h>
#include <DOM/LineArrowheadLength.h>
#include <DOM/LineArrowheadWidth.h>
#include <utility>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto narrow = LineArrowheadWidth::Narrow;
auto medium = LineArrowheadWidth::Medium;
auto wide = LineArrowheadWidth::Wide;
const std::pair<LineArrowheadWidth, LineArrowheadWidth> widths[] = {{narrow, narrow}, {medium, medium}, {wide, wide}, {narrow, wide}};

auto y = 60;
for (const auto& width : widths)
{
    auto line = slide->get_Shapes()->AddAutoShape(ShapeType::Line, 50, y, 300, 0);
    auto format = line->get_LineFormat();
    format->set_Width(6);
    format->set_BeginArrowheadStyle(LineArrowheadStyle::Triangle);
    format->set_EndArrowheadStyle(LineArrowheadStyle::Triangle);
    format->set_BeginArrowheadLength(LineArrowheadLength::Medium);
    format->set_EndArrowheadLength(LineArrowheadLength::Medium);
    format->set_BeginArrowheadWidth(width.first);
    format->set_EndArrowheadWidth(width.second);
    y += 50;
}

presentation->Save(u"ArrowheadWidths.pptx", SaveFormat::Pptx);
```

Από πάνω προς τα κάτω, το PowerPoint εμφανίζει δύο στενές κεφαλές βέλους, δύο μεσαίες κεφαλές βέλους, δύο ευρείες κεφαλές βέλους και μια στενή αριστερή κεφαλή βέλους που συνδυάζεται με μια ευρεία δεξιά κεφαλή βέλους.

![Τέσσερις οριζόντιες γραμμές ίσου πάχους με διαφορετικά πλάτη αρχικών και τελικών κεφαλών βέλους](arrowhead-widths.png)

## **Συχνές ερωτήσεις**

**Πώς μπορώ να κάνω μια γραμμή να παραμένει προσαρτημένη σε σχήματα όταν αυτά μετακινούνται;**

Χρησιμοποιήστε έναν [Connector](https://reference.aspose.com/slides/cpp/aspose.slides/connector/) και [συνδέστε τα άκρα του με τα σχήματα](/slides/el/cpp/connector/). Μια απλή γραμμή παραμένει στη θέση της όταν τα σχήματα μετακινούνται.

**Πώς μπορώ να διαβάσω τη μορφοποίηση της γραμμής που εμφανίζει το PowerPoint όταν μια γραμμή κληρονομεί τις ρυθμίσεις θέματος;**

Διαβάστε τις [αποτελεσματικές ιδιότητες](/slides/el/cpp/shape-effective-properties/). Το [ILineFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilineformateffectivedata/) σας παρέχει τις επιλυμένες ρυθμίσεις περιγράμματος, και το [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/cpp/aspose.slides/ilinefillformateffectivedata/) σας παρέχει τις επιλυμένες ρυθμίσεις γεμίσματος.

**Μπορώ να αποτρέψω τους χρήστες από το να μετακινούν ή να αλλάζουν το μέγεθος μιας γραμμής;**

Ναι. Χρησιμοποιήστε [get_AutoShapeLock](https://reference.aspose.com/slides/cpp/aspose.slides/autoshape/get_autoshapelock/) για να [κλειδώσετε τη μετακίνηση, την αλλαγή μεγέθους ή και τα δύο](/slides/el/cpp/applying-protection-to-presentation/).