---
title: Προσθήκη Σχημάτων Γραμμών σε Παρουσιάσεις σε Java
linktitle: Γραμμή
type: docs
weight: 50
url: /el/java/line/
aliases:
  - /el/java/Line/
keywords:
- γραμμή
- δημιουργία γραμμής
- προσθήκη γραμμής
- απλή γραμμή
- διαμόρφωση γραμμής
- προσαρμογή γραμμής
- στυλ παύσης
- κεφαλή βέλους
- PowerPoint
- παρουσίαση
- Java
- Aspose.Slides
description: "Προσθέστε οριζόντιες γραμμές και βέλη σε διαφάνειες PowerPoint σε Java με το Aspose.Slides for Java. Προσαρμόστε το πλάτος της γραμμής, τα μοτίβα παύσεων, τα χρώματα και τις κεφαλές βέλους."
---
## **Επισκόπηση**

Aspose.Slides for Java σας επιτρέπει να σχεδιάζετε γραμμές σε διαφάνειες PowerPoint και να τις μορφοποιείτε σε Java. Τα παρακάτω παραδείγματα χρησιμοποιούν την ίδια οριζόντια γραμμή για να δείξουν πώς ορίζεται η θέση και το μήκος της και πώς η γραμμή και οι κεφαλές βέλους αλλάζουν την εμφάνιση της.

## **Δημιουργία Απλής Γραμμής**

Χρησιμοποιήστε [addAutoShape](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addAutoShape-int-float-float-float-float-) με [ShapeType.Line](https://reference.aspose.com/slides/java/com.aspose.slides/shapetype/#Line) για να σχεδιάσετε μια γραμμή στην πρώτη διαφάνειας. Η γραμμή ξεκινά 50 points από την αριστερή άκρη και 150 points από την κορυφή. Ένα πλάτος 300 points και ύψος μηδέν την κάνουν να εκτείνεται οριζόντια προς τα δεξιά.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0);

    presentation.save("PlainLine.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Δημιουργία Γραμμής σε Σχήμα Βέλους**

Χρησιμοποιήστε [getLineFormat](https://reference.aspose.com/slides/java/com.aspose.slides/shape/#getLineFormat--) για να μορφοποιήσετε τη γραμμή και να ορίσετε τα άκρα της ανεξάρτητα. Σε αυτό το παράδειγμα, ένα σύντομο ω oval σηματοδοτεί το αριστερό άκρο και μια μακριά τριγωνική κεφαλή βέλους δείχνει προς τα δεξιά. Η σκούρο κόκκινο γραμμή είναι 10 points πλάτος, με μια παχιά λωρίδα μεταξύ δύο λεπτών λωρίδων και ένα επαναλαμβανόμενο μοτίβο dash‑dot.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    IAutoShape arrow = slide.getShapes().addAutoShape(ShapeType.Line, 50, 150, 300, 0);
    ILineFormat lineFormat = arrow.getLineFormat();

    lineFormat.setStyle(LineStyle.ThickBetweenThin);
    lineFormat.setWidth(10);
    lineFormat.setDashStyle(LineDashStyle.DashDot);
    lineFormat.getFillFormat().setFillType(FillType.Solid);
    lineFormat.getFillFormat().getSolidFillColor().setPresetColor(PresetColor.Maroon);

    lineFormat.setBeginArrowheadStyle(LineArrowheadStyle.Oval);
    lineFormat.setBeginArrowheadLength(LineArrowheadLength.Short);
    lineFormat.setEndArrowheadStyle(LineArrowheadStyle.Triangle);
    lineFormat.setEndArrowheadLength(LineArrowheadLength.Long);

    presentation.save("ArrowLine.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Σύγκριση Πλατών Κεφαλών Βέλους**

[setWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setWidth-double-) ορίζει το πάχος της γραμμής σε points. Στο κάθε άκρο, το στυλ της κεφαλής βέλους καθορίζει το σχήμα, το μήκος ορίζει το μέγεθός της κατά μήκος της γραμμής, και το πλάτος ορίζει το μέγεθός της κατά πλάτος της γραμμής. [setBeginArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setBeginArrowheadWidth-byte-) και [setEndArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformat/#setEndArrowheadWidth-byte-) λαμβάνουν κάθε μία προεπιλεγμένο σχετικό μέγεθος από [LineArrowheadWidth](https://reference.aspose.com/slides/java/com.aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` ή `Wide`. Επιλέξτε ένα ορατό στυλ κεφαλής βέλους σε κάθε άκρο που θέλετε να μορφοποιήσετε. Με `None`, η ρύθμιση πλάτους δεν έχει ορατό αποτέλεσμα σε εκείνο το άκρο.

Αυτό το παράδειγμα σχεδιάζει τέσσερις γραμμές 6 points με τριγωνικές κεφαλές βέλους μεσαίου μήκους. Μόνο τα πλάτη των κεφαλών βέλους αλλάζουν. Η τελευταία γραμμή συνδυάζει μια στενή αρχική κεφαλή βέλους με μια πλατιά τελική κεφαλή βέλους.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    byte narrow = LineArrowheadWidth.Narrow;
    byte medium = LineArrowheadWidth.Medium;
    byte wide = LineArrowheadWidth.Wide;
    byte[][] widths = { { narrow, narrow }, { medium, medium }, { wide, wide }, { narrow, wide } };

    int y = 60;
    for (byte[] pair : widths) {
        IAutoShape line = slide.getShapes().addAutoShape(ShapeType.Line, 50, y, 300, 0);
        ILineFormat format = line.getLineFormat();
        format.setWidth(6);
        format.setBeginArrowheadStyle(LineArrowheadStyle.Triangle);
        format.setEndArrowheadStyle(LineArrowheadStyle.Triangle);
        format.setBeginArrowheadLength(LineArrowheadLength.Medium);
        format.setEndArrowheadLength(LineArrowheadLength.Medium);
        format.setBeginArrowheadWidth(pair[0]);
        format.setEndArrowheadWidth(pair[1]);
        y += 50;
    }

    presentation.save("ArrowheadWidths.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Από πάνω προς τα κάτω, το PowerPoint εμφανίζει δύο στενές κεφαλές βέλους, δύο μεσαίες κεφαλές βέλους, δύο πλατιές κεφαλές βέλους, και μια στενή αριστερή κεφαλή βέλους συνδυασμένη με μια πλατιά δεξιά κεφαλή βέλους.

![Τέσσερις οριζόντιες γραμμές ίσου πάχους με διαφορετικά πλάτη αρχικής και τελικής κεφαλής βέλους](arrowhead-widths.png)

## **Συχνές Ερωτήσεις**

**Πώς μπορώ να κάνω μια γραμμή να παραμένει επισυναπτόμενη στα σχήματα όταν μετακινούνται;**

Χρησιμοποιήστε ένα [Connector](https://reference.aspose.com/slides/java/com.aspose.slides/connector/) και [attach its endpoints to the shapes](/slides/el/java/connector/). Μια απλή γραμμή παραμένει στη θέση της όταν τα σχήματα μετακινούνται.

**Πώς μπορώ να διαβάσω τη μορφοποίηση της γραμμής που εμφανίζει το PowerPoint όταν μια γραμμή κληρονομεί τις ρυθμίσεις θέματος;**

Διαβάστε τις [effective properties](/slides/el/java/shape-effective-properties/). [ILineFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilineformateffectivedata/) σας παρέχει τις αναπτυχθείσες ρυθμίσεις γραμμής, και [ILineFillFormatEffectiveData](https://reference.aspose.com/slides/java/com.aspose.slides/ilinefillformateffectivedata/) σας παρέχει τις αναπτυχθείσες ρυθμίσεις γεμίσματος.

**Μπορώ να εμποδίσω τους χρήστες από το να μετακινούν ή να αλλάζουν το μέγεθος μιας γραμμής;**

Ναι. Χρησιμοποιήστε [getAutoShapeLock](https://reference.aspose.com/slides/java/com.aspose.slides/autoshape/#getAutoShapeLock--) για να [κλειδώσετε τη μετακίνηση, την αλλαγή μεγέθους ή και τα δύο](/slides/el/java/applying-protection-to-presentation/).