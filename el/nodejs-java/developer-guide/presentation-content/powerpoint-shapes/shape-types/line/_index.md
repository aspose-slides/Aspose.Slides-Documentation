---
title: Προσθήκη Σχημάτων Γραμμών σε Παρουσιάσεις με JavaScript
linktitle: Γραμμή
type: docs
weight: 50
url: /el/nodejs-java/line/
keywords:
- γραμμή
- δημιουργία γραμμής
- προσθήκη γραμμής
- απλή γραμμή
- ρύθμιση γραμμής
- προσαρμογή γραμμής
- στυλ παύλας
- κεφαλή βέλους
- PowerPoint
- παρουσίαση
- Node.js
- JavaScript
- Aspose.Slides
description: "Προσθέστε οριζόντιες γραμμές και βέλη σε διαφάνειες PowerPoint με JavaScript χρησιμοποιώντας Aspose.Slides για Node.js μέσω Java. Προσαρμόστε το πλάτος της γραμμής, τα μοτίβα παύλας, τα χρώματα και τις κεφαλές βέλους."
---
## **Επισκόπηση**

Το Aspose.Slides for Node.js μέσω Java σας επιτρέπει να σχεδιάζετε γραμμές σε διαφάνειες PowerPoint και να τις μορφοποιείτε στη JavaScript. Τα παρακάτω παραδείγματα χρησιμοποιούν την ίδια οριζόντια γραμμή για να δείξουν πώς ορίζονται η θέση και το μήκος της και πώς το στυλ γραμμής και τα βελάκια αλλάζουν την εμφάνιση της.

## **Δημιουργία Απλής Γραμμής**

Χρησιμοποιήστε [addAutoShape](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addAutoShape) με [ShapeType.Line](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapetype/#Line) για να σχεδιάσετε μια γραμμή στην πρώτη διαφάνεια. Η γραμμή αρχίζει 50 σημεία από την αριστερή άκρη και 150 σημεία από την κορυφή. Πλάτος 300 σημείων και ύψος μηδέν την κάνουν να επεκτείνεται οριζόντια προς τα δεξιά.

```javascript
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, 150, 300, 0);

    presentation.save("PlainLine.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Δημιουργία Γραμμής Με Σχήμα Βέλους**

Χρησιμοποιήτε​[getLineFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getLineFormat) για να μορφοποιήσετε τη γραμμή και να ορίσετε τα άκρα της ανεξάρτητα. Σε αυτό το παράδειγμα, ένα μικρό οβάλ σημειώνει το αριστερό άκρο και μια μακριά τριγωνική κεφαλή βέλους δείχνει προς τα δεξιά. Το σκούρο κόκκινο στυλ γραμμής έχει πλάτος 10 σημείων, με μια παχιά λωρίδα μεταξύ δύο λεπτών λωρίδων και ένα επαναλαμβανόμενο μοτίβο παύλα‑κουκκίδα.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const arrow = slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, 150, 300, 0);
    const lineFormat = arrow.getLineFormat();

    lineFormat.setStyle(java.newByte(slides.LineStyle.ThickBetweenThin));
    lineFormat.setWidth(10);
    lineFormat.setDashStyle(java.newByte(slides.LineDashStyle.DashDot));
    lineFormat.getFillFormat().setFillType(java.newByte(slides.FillType.Solid));
    lineFormat.getFillFormat().getSolidFillColor().setPresetColor(java.newByte(slides.PresetColor.Maroon));

    lineFormat.setBeginArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Oval));
    lineFormat.setBeginArrowheadLength(java.newByte(slides.LineArrowheadLength.Short));
    lineFormat.setEndArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
    lineFormat.setEndArrowheadLength(java.newByte(slides.LineArrowheadLength.Long));

    presentation.save("ArrowLine.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Σύγκριση Πλάτους Κεφαλών Βελών**

[setWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setWidth) ορίζει το πάχος της γραμμής σε σημεία. Σε κάθε άκρο, το στυλ της κεφαλής βέλους καθορίζει το σχήμα, το μήκος ορίζει το μέγεθός της κατά μήκος της γραμμής, και το πλάτος ορίζει το μέγεθός της κατά το πλάτος της γραμμής. [setBeginArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setBeginArrowheadWidth) και [setEndArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#setEndArrowheadWidth) παίρνουν καθένα προεπιλεγμένο σχετικό μέγεθος από [LineArrowheadWidth](https://reference.aspose.com/slides/nodejs-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium`, or `Wide`. Επιλέξτε ένα ορατό στυλ κεφαλής βέλους σε κάθε άκρο που θέλετε να μορφοποιήσετε. Με `None`, η ρύθμιση πλάτους δεν έχει ορατό αποτέλεσμα σε εκείνο το άκρο.

Αυτό το παράδειγμα σχεδιάζει τέσσερις γραμμές 6 σημείων με τριγωνικές κεφαλές βέλους μετρίου μήκους. Μόνο το πλάτος των κεφαλών βέλους αλλάζει. Η τελευταία γραμμή συνδυάζει μια στενή αρχική κεφαλή βέλους με μια ευρεία τελική κεφαλή βέλους.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const narrow = slides.LineArrowheadWidth.Narrow;
    const medium = slides.LineArrowheadWidth.Medium;
    const wide = slides.LineArrowheadWidth.Wide;
    const widths = [[narrow, narrow], [medium, medium], [wide, wide], [narrow, wide]];

    let y = 60;
    for (const pair of widths) {
        const line = slide.getShapes().addAutoShape(slides.ShapeType.Line, 50, y, 300, 0);
        const format = line.getLineFormat();
        format.setWidth(6);
        format.setBeginArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
        format.setEndArrowheadStyle(java.newByte(slides.LineArrowheadStyle.Triangle));
        format.setBeginArrowheadLength(java.newByte(slides.LineArrowheadLength.Medium));
        format.setEndArrowheadLength(java.newByte(slides.LineArrowheadLength.Medium));
        format.setBeginArrowheadWidth(java.newByte(pair[0]));
        format.setEndArrowheadWidth(java.newByte(pair[1]));
        y += 50;
    }

    presentation.save("ArrowheadWidths.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

Από πάνω προς τα κάτω, το PowerPoint εμφανίζει δύο στενές κεφαλές βέλους, δύο μεσαίες κεφαλές βέλους, δύο ευρείες κεφαλές βέλους και μια στενή αριστερή κεφαλή βέλους ζευγαρωμένη με μια ευρεία δεξιά κεφαλή βέλους.

![Τέσσερις οριζόντιες γραμμές ίδιου πάχους με διαφορετικά πλάτη αρχικών και τελικών κεφαλών βέλους](arrowhead-widths.png)

## **Συχνές Ερωτήσεις**

**Πώς μπορώ να κάνω μια γραμμή να παραμένει συνδεδεμένη με σχήματα όταν αυτά κινούνται;**

Χρησιμοποιήστε έναν [Connector](https://reference.aspose.com/slides/nodejs-java/aspose.slides/connector/) και [συνδέστε τα άκρα της με τα σχήματα](/slides/el/nodejs-java/connector/). Μια απλή γραμμή παραμένει στη θέση της όταν τα σχήματα μετακινούνται.

**Πώς μπορώ να διαβάσω τη μορφοποίηση της γραμμής που εμφανίζει το PowerPoint όταν η γραμμή κληρονομεί τις ρυθμίσεις θέματος;**

Διαβάστε τις [αποτελεσματικές ιδιότητες](/slides/el/nodejs-java/shape-effective-properties/). [LineFormatEffectiveData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/lineformat/#getEffective) σας παρέχει τις επιλυμένες ρυθμίσεις του στυλ γραμμής, και `LineFillFormatEffectiveData` σας παρέχει τις επιλυμένες ρυθμίσεις γεμίσματος.

**Μπορώ να εμποδίσω τους χρήστες από το να μετακινούν ή να αλλάζουν το μέγεθος μιας γραμμής;**

Ναι. Χρησιμοποιήστε το [getAutoShapeLock](https://reference.aspose.com/slides/nodejs-java/aspose.slides/autoshape/#getAutoShapeLock) για να [κλειδώσετε τη μετακίνηση, την αλλαγή μεγέθους ή και τα δύο](/slides/el/nodejs-java/applying-protection-to-presentation/).