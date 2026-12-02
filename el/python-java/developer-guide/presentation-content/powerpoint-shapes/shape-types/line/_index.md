---
title: Προσθήκη σχημάτων γραμμής σε παρουσιάσεις σε Python μέσω Java
linktitle: Γραμμή
type: docs
weight: 50
url: /el/python-java/line/
keywords:
- γραμμή
- δημιουργία γραμμής
- προσθήκη γραμμής
- απλή γραμμή
- ρύθμιση γραμμής
- προσαρμογή γραμμής
- στυλ παύλας
- άκρο βέλους
- PowerPoint
- παρουσίαση
- Python
- Aspose.Slides
description: "Προσθήκη οριζόντιων γραμμών και βελών σε διαφάνειες PowerPoint με Python χρησιμοποιώντας Aspose.Slides for Python μέσω Java. Προσαρμόστε το πλάτος της γραμμής, τα μοτίβα παύλας, τα χρώματα και τα άκρα βέλους."
---
## **Επισκόπηση**

Το Aspose.Slides for Python μέσω Java σας επιτρέπει να σχεδιάζετε γραμμές σε διαφάνειες PowerPoint και να τις μορφοποιείτε σε Python. Τα παραδείγματα παρακάτω χρησιμοποιούν την ίδια οριζόντια γραμμή για να δείξουν πώς ορίζεται η θέση και το μήκος της και πώς η γραμμή και τα βέλη αλλάζουν την εμφάνισή της.

## **Δημιουργία απλής γραμμής**

Χρησιμοποιήστε [addAutoShape](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addAutoShape) με [ShapeType.Line](https://reference.aspose.com/slides/python-java/aspose.slides/shapetype/#Line) για να σχεδιάσετε μια γραμμή στην πρώτη διαφάνεια. Η γραμμή ξεκινά 50 σημεία από την αριστερή άκρη και 150 σημεία από την κορυφή. Ένα πλάτος 300 σημείων και ύψος μηδέν την κάνουν να επεκτείνεται οριζόντια προς τα δεξιά.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0)

    presentation.save("PlainLine.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **Δημιουργία γραμμής με σχήμα βέλους**

Χρησιμοποιήστε [getLineFormat](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getLineFormat) για να μορφοποιήσετε τη γραμμή και να ορίσετε τα άκρα της ανεξάρτητα. Σε αυτό το παράδειγμα, ένα μικρό οβάλ σημειώνει το αριστερό άκρο και ένα μακρύ τριγωνικό βέλος δείχνει προς τα δεξιά. Η βαθυκόκκινη γραμμή είναι 10 σημεία πλάτους, με μια παχύγραμμη λωρίδα ανάμεσα σε δύο λεπτές λωρίδες και ένα επαναλαμβανόμενο μοτίβο παύλας-κουκίδας.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import FillType, LineArrowheadLength, LineArrowheadStyle, LineDashStyle, LineStyle, Presentation, PresetColor, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    arrow = slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0)
    line_format = arrow.getLineFormat()

    line_format.setStyle(LineStyle.ThickBetweenThin)
    line_format.setWidth(10)
    line_format.setDashStyle(LineDashStyle.DashDot)
    line_format.getFillFormat().setFillType(FillType.Solid)
    line_format.getFillFormat().getSolidFillColor().setPresetColor(PresetColor.Maroon)

    line_format.setBeginArrowheadStyle(LineArrowheadStyle.Oval)
    line_format.setBeginArrowheadLength(LineArrowheadLength.Short)
    line_format.setEndArrowheadStyle(LineArrowheadStyle.Triangle)
    line_format.setEndArrowheadLength(LineArrowheadLength.Long)

    presentation.save("ArrowLine.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **Σύγκριση πλάτους άκρων βέλους**

[setWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setWidth) ορίζει το πάχος της γραμμής σε σημεία. Σε κάθε άκρο, το στυλ του βέλους καθορίζει το σχήμα, το μήκος ορίζει το μέγεθός του κατά μήκος της γραμμής, και το πλάτος ορίζει το μέγεθός του κατά το πλάτος της γραμμής. Τα [setBeginArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setBeginArrowheadWidth) και [setEndArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#setEndArrowheadWidth) λαμβάνουν κάθε ένα προ-ορισμένο σχετικό μέγεθος από το [LineArrowheadWidth](https://reference.aspose.com/slides/python-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, ή `Wide`. Επιλέξτε ένα ορατό στυλ βέλους σε κάθε άκρο που θέλετε να μορφοποιήσετε. Με το `None`, η ρύθμιση του πλάτους δεν έχει ορατό αποτέλεσμα σε εκείνο το άκρο.

Αυτό το παράδειγμα σχεδιάζει τέσσερις γραμμές 6 σημείων με μεσαίου μήκους τριγωνικά βέλη. Μόνο τα πλάτη των άκρων βέλους αλλάζουν. Η τελευταία γραμμή συνδυάζει ένα στενό αρχικό άκρο βέλους με ένα ευρύ τελικό άκρο βέλους.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import LineArrowheadLength, LineArrowheadStyle, LineArrowheadWidth, Presentation, SaveFormat, ShapeType

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    narrow = LineArrowheadWidth.Narrow
    medium = LineArrowheadWidth.Medium
    wide = LineArrowheadWidth.Wide
    widths = [(narrow, narrow), (medium, medium), (wide, wide), (narrow, wide)]

    y = 60
    for begin_width, end_width in widths:
        line = slide.getShapes().addAutoShape(ShapeType.Line, 50, y, 300, 0)
        line_format = line.getLineFormat()
        line_format.setWidth(6)
        line_format.setBeginArrowheadStyle(LineArrowheadStyle.Triangle)
        line_format.setEndArrowheadStyle(LineArrowheadStyle.Triangle)
        line_format.setBeginArrowheadLength(LineArrowheadLength.Medium)
        line_format.setEndArrowheadLength(LineArrowheadLength.Medium)
        line_format.setBeginArrowheadWidth(begin_width)
        line_format.setEndArrowheadWidth(end_width)
        y += 50

    presentation.save("ArrowheadWidths.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

Από πάνω προς τα κάτω, το PowerPoint εμφανίζει δύο στενά άκρα βέλους, δύο μεσαία άκρα βέλους, δύο ευρυά άκρα βέλους και ένα στενό αριστερό άκρο βέλους συνδυασμένο με ένα ευρύ δεξί άκρο βέλους.

![Τέσσερις οριζόντιες γραμμές ίδιου πάχους με διαφορετικά πλάτη αρχικών και τελικών άκρων βέλους](arrowhead-widths.png)

## **Συχνές ερωτήσεις**

**Πώς μπορώ να κάνω μια γραμμή να παραμένει συνημμένη σε σχήματα όταν αυτά μετακινούνται;**

Χρησιμοποιήστε έναν [Connector](https://reference.aspose.com/slides/python-java/aspose.slides/connector/) και [συνδέστε τα άκρα του με τα σχήματα](/slides/el/python-java/connector/). Μια απλή γραμμή παραμένει στη θέση της όταν τα σχήματα μετακινούνται.

**Πώς μπορώ να διαβάσω τη μορφοποίηση της γραμμής που εμφανίζει το PowerPoint όταν μια γραμμή κληρονομεί τις ρυθμίσεις θέματος;**

Διαβάστε τις [αποτελεσματικές ιδιότητες](/slides/el/python-java/shape-effective-properties/). [LineFormat.getEffective](https://reference.aspose.com/slides/python-java/aspose.slides/lineformat/#getEffective) επιστρέφει τις επιλύσιμες ρυθμίσεις γραμμής, συμπεριλαμβανομένων των αποτελεσματικών ρυθμίσεων γεμίσματος.

**Μπορώ να αποτρέψω τους χρήστες από το να μετακινούν ή να αλλάζουν το μέγεθος μιας γραμμής;**

Ναι. Χρησιμοποιήστε το [getAutoShapeLock](https://reference.aspose.com/slides/python-java/aspose.slides/autoshape/#getAutoShapeLock) για να [κλειδώστε τη μετακίνηση, την αλλαγή μεγέθους ή και τα δύο](/slides/el/python-java/applying-protection-to-presentation/).