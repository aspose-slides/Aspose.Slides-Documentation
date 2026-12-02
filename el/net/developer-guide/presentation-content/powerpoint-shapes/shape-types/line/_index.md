---
title: Προσθήκη σχημάτων γραμμής σε παρουσιάσεις σε .NET
linktitle: Γραμμή
type: docs
weight: 50
url: /el/net/line/
aliases:
  - /el/net/Line/
keywords:
- γραμμή
- δημιουργία γραμμής
- προσθήκη γραμμής
- απλή γραμμή
- διαμόρφωση γραμμής
- προσαρμογή γραμμής
- στυλ παύλας
- άκρη βέλους
- PowerPoint
- παρουσίαση
- .NET
- C#
- Aspose.Slides
description: "Προσθέστε οριζόντιες γραμμές και βέλη σε διαφάνειες PowerPoint σε C# με το Aspose.Slides για .NET. Προσαρμόστε το πλάτος της γραμμής, τα μοτίβα παύλας, τα χρώματα και τις άκρες βέλους."
---
## **Επισκόπηση**

Το Aspose.Slides for .NET σας επιτρέπει να σχεδιάζετε γραμμές σε διαφάνειες PowerPoint και να τις μορφοποιείτε σε C#. Τα παρακάτω παραδείγματα χρησιμοποιούν την ίδια οριζόντια γραμμή για να δείξουν πώς ρυθμίζεται η θέση και το μήκος της και πώς η γραμμή και οι άκρες βέλους αλλάζουν την εμφάνισή της.

## **Δημιουργία μιας απλής γραμμής**

Χρησιμοποιήστε [AddAutoShape](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addautoshape/) με [ShapeType.Line](https://reference.aspose.com/slides/net/aspose.slides/shapetype/) για να σχεδιάσετε μια γραμμή στην πρώτη διαφάνεια. Η γραμμή ξεκινά 50 σημεία από την αριστερή άκρη και 150 σημεία από την πάνω. Ένα πλάτος 300 σημείων και ύψος μηδέν την κάνουν να εκτείνεται οριζόντια προς τα δεξιά.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);

presentation.Save("PlainLine.pptx", SaveFormat.Pptx);
```

## **Δημιουργία γραμμής με σχήμα βέλους**

Χρησιμοποιήστε [LineFormat](https://reference.aspose.com/slides/net/aspose.slides/shape/lineformat/) για να μορφοποιήσετε τη γραμμή και να ορίσετε τα άκρα της ανεξάρτητα. Σε αυτό το παράδειγμα, ένα μικρό ωοειδές σηματοδοτεί το αριστερό άκρο και μια μακριά τριγωνική άκρη βέλους δείχνει προς τα δεξιά. Η γραμμή σε χρώμα μαρούν είναι 10 σημεία πλάτος, με μια παχιά λωρίδα μεταξύ δύο λεπτών λωρίδων και ένα επαναλαμβανόμενο μοτίβο παύλα‑τελεία.

```csharp
using System.Drawing;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var arrow = slide.Shapes.AddAutoShape(ShapeType.Line, 50, 150, 300, 0);
var lineFormat = arrow.LineFormat;

lineFormat.Style = LineStyle.ThickBetweenThin;
lineFormat.Width = 10;
lineFormat.DashStyle = LineDashStyle.DashDot;
lineFormat.FillFormat.FillType = FillType.Solid;
lineFormat.FillFormat.SolidFillColor.Color = Color.Maroon;

lineFormat.BeginArrowheadStyle = LineArrowheadStyle.Oval;
lineFormat.BeginArrowheadLength = LineArrowheadLength.Short;
lineFormat.EndArrowheadStyle = LineArrowheadStyle.Triangle;
lineFormat.EndArrowheadLength = LineArrowheadLength.Long;

presentation.Save("ArrowLine.pptx", SaveFormat.Pptx);
```

## **Σύγκριση Πλάτους Άκρων Βέλους**

[Width](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/width/) ορίζει το πάχος της γραμμής σε σημεία. Σε κάθε άκρο, το στυλ της άκρης βέλους καθορίζει το σχήμα, το μήκος ορίζει το μέγεθός της κατά μήκος της γραμμής, και το πλάτος ορίζει το μέγεθός της κατά πλάτος της γραμμής. [BeginArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/beginarrowheadwidth/) και [EndArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/ilineformat/endarrowheadwidth/) λαμβάνουν καθορισμένο σχετικό μέγεθος από το [LineArrowheadWidth](https://reference.aspose.com/slides/net/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, ή `Wide`. Επιλέξτε ένα ορατό στυλ άκρης βέλους σε κάθε άκρο που θέλετε να μορφοποιήσετε. Με `None`, η ρύθμιση πλάτους δεν έχει ορατό αποτέλεσμα σε εκείνο το άκρο.

Αυτό το παράδειγμα σχεδιάζει τέσσερις γραμμές 6 σημείου με τριγωνικές άκρες βέλους μεσαίου μήκους. Μόνο το πλάτος των άκρων βέλους αλλάζει. Η τελευταία γραμμή συνδυάζει μια στενή αρχική άκρη βέλους με μια ευρεία τελική άκρη βέλους.

```csharp
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var narrow = LineArrowheadWidth.Narrow;
var medium = LineArrowheadWidth.Medium;
var wide = LineArrowheadWidth.Wide;
var widths = new[] { (narrow, narrow), (medium, medium), (wide, wide), (narrow, wide) };

var y = 60;
foreach (var (startWidth, endWidth) in widths)
{
    var line = slide.Shapes.AddAutoShape(ShapeType.Line, 50, y, 300, 0);
    var format = line.LineFormat;
    format.Width = 6;
    format.BeginArrowheadStyle = format.EndArrowheadStyle = LineArrowheadStyle.Triangle;
    format.BeginArrowheadLength = format.EndArrowheadLength = LineArrowheadLength.Medium;
    format.BeginArrowheadWidth = startWidth;
    format.EndArrowheadWidth = endWidth;
    y += 50;
}

presentation.Save("ArrowheadWidths.pptx", SaveFormat.Pptx);
```

Από πάνω προς τα κάτω, το PowerPoint εμφανίζει δύο στενές άκρες βέλους, δύο μεσαίες άκρες βέλους, δύο ευρείες άκρες βέλους και μια στενή αριστερή άκρη βέλους συνδυασμένη με μια ευρεία δεξιά άκρη βέλους.

![Τέσσερις οριζόντιες γραμμές ίσου πάχους με διαφορετικά πλάτη αρχικών και τελικών άκρων βέλους](arrowhead-widths.png)

## **Συχνές ερωτήσεις**

**Πώς μπορώ να κάνω μια γραμμή να παραμένει προσαρτημένη στα σχήματα όταν αυτά μετακινούνται;**

Χρησιμοποιήστε ένα [Connector](https://reference.aspose.com/slides/net/aspose.slides/connector/) και [συνδέστε τα άκρα του στα σχήματα](/slides/el/net/connector/). Μια απλή γραμμή παραμένει στη θέση της όταν τα σχήματα μετακινούνται.

**Πώς μπορώ να διαβάσω τη μορφοποίηση της γραμμής που εμφανίζει το PowerPoint όταν μια γραμμή κληρονομεί τις ρυθμίσεις θέματος;**

Διαβάστε τις [εφαρμοστές ιδιότητες](/slides/el/net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilineformateffectivedata/) σας παρέχει τις επιλυμένες ρυθμίσεις γραμμής, και [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/net/aspose.slides/ilinefillformateffectivedata/) σας παρέχει τις επιλυμένες ρυθμίσεις γεμίσματος.

**Μπορώ να εμποδίσω τους χρήστες από το να μετακινούν ή να αλλάζουν το μέγεθος μιας γραμμής;**

Ναι. Χρησιμοποιήστε το [AutoShapeLock](https://reference.aspose.com/slides/net/aspose.slides/autoshape/autoshapelock/) για να [κλειδώσετε τη μετακίνηση, την αλλαγή μεγέθους ή και τα δύο](/slides/el/net/applying-protection-to-presentation/).