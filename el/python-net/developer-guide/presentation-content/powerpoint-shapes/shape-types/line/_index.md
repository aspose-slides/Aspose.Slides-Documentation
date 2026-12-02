---
title: Προσθήκη Σχημάτων Γραμμών σε Παρουσιάσεις με Python
linktitle: Γραμμή
type: docs
weight: 50
url: /el/python-net/line/
keywords:
- γραμμή
- δημιουργία γραμμής
- προσθήκη γραμμής
- απλή γραμμή
- ρύθμιση γραμμής
- προσαρμογή γραμμής
- στυλ παύλας
- άκρη βέλους
- PowerPoint
- παρουσίαση
- Python
- Aspose.Slides
description: "Προσθήκη οριζόντιων γραμμών και βελών σε διαφάνειες PowerPoint με Python χρησιμοποιώντας το Aspose.Slides for Python μέσω .NET. Προσαρμόστε το πλάτος της γραμμής, τα μοτίβα παύλας, τα χρώματα και τις άκρες βέλους."
---
## **Επισκόπηση**

Το Aspose.Slides for Python μέσω .NET σάς επιτρέπει να σχεδιάζετε γραμμές σε διαφάνειες PowerPoint και να τις μορφοποιείτε με Python. Τα παραδείγματα παρακάτω χρησιμοποιούν την ίδια οριζόντια γραμμή για να δείξουν πώς ορίζονται η θέση και το μήκος της και πώς η γραμμή και οι άκρες βέλους αλλάζουν την εμφάνισή της.

## **Δημιουργία Απλής Γραμμής**

Χρησιμοποιήστε [add_auto_shape](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_auto_shape/) με [ShapeType.LINE](https://reference.aspose.com/slides/python-net/aspose.slides/shapetype/) για να σχεδιάσετε μια γραμμή στην πρώτη διαφάνεια. Η γραμμή ξεκινά 50 σημεία από την αριστερή άκρη και 150 σημεία από το πάνω μέρος. Πλάτος 300 σημείων και ύψος μηδέν την κάνουν να εκτείνεται οριζόντια προς τα δεξιά.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", slides.export.SaveFormat.PPTX)
```

## **Δημιουργία Γραμμής Σχήματος Βέλους**

Χρησιμοποιήστε [line_format](https://reference.aspose.com/slides/python-net/aspose.slides/shape/line_format/) για να μορφοποιήσετε τη γραμμή και να ορίσετε τα άκρα της ανεξάρτητα. Σε αυτό το παράδειγμα, ένα μικρό ω oval σηματοδοτεί το αριστερό άκρο και μια μακριά τριγωνική άκρη βέλους δείχνει προς τα δεξιά. Η βαθυκόκκινη γραμμή είναι 10 σημεία πλάτος, με ένα παχύ λωρίδα μεταξύ δύο λεπτών λωρίδων και ένα επαναλαμβανόμενο μοτίβο παύλας-κουκίδας.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    arrow = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, 150, 300, 0)
    line_format = arrow.line_format

    line_format.style = slides.LineStyle.THICK_BETWEEN_THIN
    line_format.width = 10
    line_format.dash_style = slides.LineDashStyle.DASH_DOT
    line_format.fill_format.fill_type = slides.FillType.SOLID
    line_format.fill_format.solid_fill_color.color = "Maroon"

    line_format.begin_arrowhead_style = slides.LineArrowheadStyle.OVAL
    line_format.begin_arrowhead_length = slides.LineArrowheadLength.SHORT
    line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
    line_format.end_arrowhead_length = slides.LineArrowheadLength.LONG

    presentation.save("ArrowLine.pptx", slides.export.SaveFormat.PPTX)
```

## **Σύγκριση Πλάτους Άκρων Βέλους**

[width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/width/) ορίζει το πάχος της γραμμής σε σημεία. Σε κάθε άκρο, το στυλ της άκρης βέλους καθορίζει το σχήμα, το μήκος ορίζει το μέγεθός της κατά μήκος της γραμμής, και το πλάτος ορίζει το μέγεθός της κατά πλάτος της γραμμής. [begin_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/begin_arrowhead_width/) και [end_arrowhead_width](https://reference.aspose.com/slides/python-net/aspose.slides/lineformat/end_arrowhead_width/) κάθε μία παίρνει ένα προκαθορισμένο σχετικό μέγεθος από το [LineArrowheadWidth](https://reference.aspose.com/slides/python-net/aspose.slides/linearrowheadwidth/): `NARROW`, `MEDIUM`, ή `WIDE`. Επιλέξτε ένα ορατό στυλ άκρης βέλους σε κάθε άκρο που θέλετε να μορφοποιήσετε. Με το `NONE`, η ρύθμιση πλάτους δεν έχει ορατή επίδραση σε εκείνο το άκρο.

Αυτό το παράδειγμα σχεδιάζει τέσσερις γραμμές 6 σημείων με τριγωνικές άκρες βέλους μεσαίου μήκους. Μόνο τα πλάτη των άκρων βέλους αλλάζουν. Η τελευταία γραμμή συνδυάζει μια στενή αρχική άκρη βέλους με μια ευρεία τελική άκρη βέλους.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    narrow = slides.LineArrowheadWidth.NARROW
    medium = slides.LineArrowheadWidth.MEDIUM
    wide = slides.LineArrowheadWidth.WIDE
    widths = [(narrow, narrow), (medium, medium), (wide, wide), (narrow, wide)]

    y = 60
    for start_width, end_width in widths:
        line = slide.shapes.add_auto_shape(slides.ShapeType.LINE, 50, y, 300, 0)
        line_format = line.line_format
        line_format.width = 6
        line_format.begin_arrowhead_style = line_format.end_arrowhead_style = slides.LineArrowheadStyle.TRIANGLE
        line_format.begin_arrowhead_length = line_format.end_arrowhead_length = slides.LineArrowheadLength.MEDIUM
        line_format.begin_arrowhead_width = start_width
        line_format.end_arrowhead_width = end_width
        y += 50

    presentation.save("ArrowheadWidths.pptx", slides.export.SaveFormat.PPTX)
```

Από πάνω προς τα κάτω, το PowerPoint εμφανίζει δύο στενές άκρες βέλους, δύο μεσαίες άκρες βέλους, δύο ευρείες άκρες βέλους, και μια στενή αριστερή άκρη βέλους συνδυασμένη με μια ευρεία δεξιά άκρη βέλους.

![Τέσσερις οριζόντιες γραμμές ίσου πάχους με διαφορετικά πλάτη αρχικής και τελικής άκρης βέλους](arrowhead-widths.png)

## **Συχνές Ερωτήσεις**

**Πώς μπορώ να κάνω μια γραμμή να παραμένει συνδεδεμένη με σχηματά όταν αυτά κινούνται;**

Χρησιμοποιήστε έναν [Connector](https://reference.aspose.com/slides/python-net/aspose.slides/connector/) και [συνδέστε τα άκρα της στα σχήματα](/slides/el/python-net/connector/). Μία απλή γραμμή παραμένει στη θέση της όταν τα σχήματα κινούνται.

**Πώς μπορώ να διαβάσω τη μορφοποίηση της γραμμής που εμφανίζει το PowerPoint όταν μια γραμμή κληρονομεί τις ρυθμίσεις θέματος;**

Διαβάστε τις [αποτελεσματικές ιδιότητες](/slides/el/python-net/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilineformateffectivedata/) σας παρέχει τις ανιχνευμένες ρυθμίσεις γραμμής, και [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/python-net/aspose.slides/ilinefillformateffectivedata/) σας παρέχει τις ανιχνευμένες ρυθμίσεις γεμίσματος.

**Μπορώ να αποτρέψω τους χρήστες από τη μετακίνηση ή αλλαγή μεγέθους μιας γραμμής;**

Ναι. Χρησιμοποιήστε το [auto_shape_lock](https://reference.aspose.com/slides/python-net/aspose.slides/autoshape/auto_shape_lock/) για να [κλειδώσετε τη μετακίνηση, την αλλαγή μεγέθους ή και τα δύο](/slides/el/python-net/applying-protection-to-presentation/).