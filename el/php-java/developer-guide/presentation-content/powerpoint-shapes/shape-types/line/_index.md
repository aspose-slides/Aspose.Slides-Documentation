---
title: Προσθήκη Σχημάτων Γραμμών σε Παρουσιάσεις σε PHP
linktitle: Γραμμή
type: docs
weight: 50
url: /el/php-java/line/
aliases:
  - /el/php-java/Line/
keywords:
- γραμμή
- δημιουργία γραμμής
- προσθήκη γραμμής
- απλή γραμμή
- διαμόρφωση γραμμής
- προσαρμογή γραμμής
- στυλ παύλας
- κεφαλή βέλους
- PowerPoint
- παρουσίαση
- PHP
- Aspose.Slides
description: "Προσθέστε οριζόντιες γραμμές και βέλη σε διαφάνειες PowerPoint σε PHP με το Aspose.Slides for PHP μέσω Java. Προσαρμόστε το πλάτος της γραμμής, τα μοτίβα παύλας, τα χρώματα και τις κεφαλές βέλους."
---
## **Επισκόπηση**

Το Aspose.Slides for PHP μέσω Java σας επιτρέπει να σχεδιάζετε γραμμές σε διαφάνειες PowerPoint και να τις μορφοποιείτε σε PHP. Τα παραδείγματα παρακάτω χρησιμοποιούν την ίδια οριζόντια γραμμή για να δείξουν πώς ορίζεται η θέση και το μήκος της και πώς το στυλ της γραμμής και οι κεφαλές βέλους αλλάζουν την εμφάνιση.

## **Δημιουργία Απλής Γραμμής**

Χρησιμοποιήστε [addAutoShape](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addAutoShape) με [ShapeType::Line](https://reference.aspose.com/slides/php-java/aspose.slides/shapetype/#Line) για να σχεδιάσετε μια γραμμή στη πρώτη διαφάνεια. Η γραμμή ξεκινά 50 σημεία από την αριστερή άκρη και 150 σημεία από την κορυφή. Πλάτος 300 σημείων και ύψος μηδέν την κάνουν να εκτείνεται οριζόντια προς τα δεξιά.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $slide->getShapes()->addAutoShape(ShapeType::Line, 50, 150, 300, 0);

    $presentation->save("PlainLine.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Δημιουργία Γραμμής με Σχήμα Βέλους**

Χρησιμοποιήστε [getLineFormat](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getLineFormat) για να μορφοποιήσετε τη γραμμή και να ορίσετε ανεξάρτητα τα άκρα της. Σε αυτό το παράδειγμα, ένα μικρό όμιλο σηματοδοτεί το αριστερό άκρο και μια μακριά τριγωνική κεφαλή βέλους δείχνει προς τα δεξιά. Το σκούρο κόκκινο στίλβωμα έχει πλάτος 10 σημείων, με μια παχιά λωρίδα ανάμεσα σε δύο λεπτές λωρίδες και ένα επαναλαμβανόμενο μοτίβο παύλας‑κουκκίδας.

```php
use aspose\slides\FillType;
use aspose\slides\LineArrowheadLength;
use aspose\slides\LineArrowheadStyle;
use aspose\slides\LineDashStyle;
use aspose\slides\LineStyle;
use aspose\slides\Presentation;
use aspose\slides\PresetColor;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $arrow = $slide->getShapes()->addAutoShape(ShapeType::Line, 50, 150, 300, 0);
    $lineFormat = $arrow->getLineFormat();

    $lineFormat->setStyle(LineStyle::ThickBetweenThin);
    $lineFormat->setWidth(10);
    $lineFormat->setDashStyle(LineDashStyle::DashDot);
    $lineFormat->getFillFormat()->setFillType(FillType::Solid);
    $lineFormat->getFillFormat()->getSolidFillColor()->setPresetColor(PresetColor::Maroon);

    $lineFormat->setBeginArrowheadStyle(LineArrowheadStyle::Oval);
    $lineFormat->setBeginArrowheadLength(LineArrowheadLength::Short);
    $lineFormat->setEndArrowheadStyle(LineArrowheadStyle::Triangle);
    $lineFormat->setEndArrowheadLength(LineArrowheadLength::Long);

    $presentation->save("ArrowLine.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Σύγκριση Πλάτους Κεφαλών Βέλους**

[setWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setWidth) ορίζει το πάχος της γραμμής σε σημεία. Σε κάθε άκρο, το στυλ της κεφαλής βέλους καθορίζει το σχήμα, το μήκος ορίζει το μέγεθός της κατά μήκος της γραμμής, και το πλάτος ορίζει το μέγεθός της κατά πλάτος της γραμμής. [setBeginArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setBeginArrowheadWidth) και [setEndArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#setEndArrowheadWidth) λαμβάνουν καθορισμένο σχετικό μέγεθος από το [LineArrowheadWidth](https://reference.aspose.com/slides/php-java/aspose.slides/linearrowheadwidth/): `Narrow`, `Medium` ή `Wide`. Επιλέξτε ένα ορατό στυλ κεφαλής βέλους σε κάθε άκρο που θέλετε να μορφοποιήσετε. Με `None`, η ρύθμιση του πλάτους δεν έχει ορατό αποτέλεσμα σε εκείνο το άκρο.

Αυτό το παράδειγμα σχεδιάζει τέσσερις γραμμές 6 σημείων με τριγωνικές κεφαλές βέλους μεσαίου μήκους. Μόνο το πλάτος των κεφαλών βέλους αλλάζει. Η τελευταία γραμμή συνδυάζει μια στενή αρχική κεφαλή βέλους με μια ευρεία τελική κεφαλή βέλους.

```php
use aspose\slides\LineArrowheadLength;
use aspose\slides\LineArrowheadStyle;
use aspose\slides\LineArrowheadWidth;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $narrow = LineArrowheadWidth::Narrow;
    $medium = LineArrowheadWidth::Medium;
    $wide = LineArrowheadWidth::Wide;
    $widths = [[$narrow, $narrow], [$medium, $medium], [$wide, $wide], [$narrow, $wide]];

    $y = 60;
    foreach ($widths as $pair) {
        $line = $slide->getShapes()->addAutoShape(ShapeType::Line, 50, $y, 300, 0);
        $format = $line->getLineFormat();
        $format->setWidth(6);
        $format->setBeginArrowheadStyle(LineArrowheadStyle::Triangle);
        $format->setEndArrowheadStyle(LineArrowheadStyle::Triangle);
        $format->setBeginArrowheadLength(LineArrowheadLength::Medium);
        $format->setEndArrowheadLength(LineArrowheadLength::Medium);
        $format->setBeginArrowheadWidth($pair[0]);
        $format->setEndArrowheadWidth($pair[1]);
        $y += 50;
    }

    $presentation->save("ArrowheadWidths.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

Από πάνω προς τα κάτω, το PowerPoint εμφανίζει δύο στενές κεφαλές βέλους, δύο μεσαίες κεφαλές βέλους, δύο ευρείς κεφαλές βέλου και μια στενή αριστερή κεφαλή βέλους συνδυασμένη με μια ευρεία δεξιά κεφαλή βέλου.

![Τέσσερις οριζόντιες γραμμές ίσου πάχους με διαφορετικά πλάτη αρχικών και τελικών κεφαλών βέλου](arrowhead-widths.png)

## **Συχνές Ερωτήσεις**

**Πώς μπορώ να κάνω μια γραμμή να παραμένει συνδεδεμένη με τα σχήματα όταν αυτά κινούνται;**

Χρησιμοποιήστε έναν [Connector](https://reference.aspose.com/slides/php-java/aspose.slides/connector/) και [συνδέστε τα άκρα του στα σχήματα](/slides/el/php-java/connector/). Μια απλή γραμμή παραμένει στη θέση της όταν τα σχήματα κινούνται.

**Πώς μπορώ να διαβάσω τη μορφοποίηση της γραμμής που εμφανίζει το PowerPoint όταν μια γραμμή κληρονομεί τις ρυθμίσεις θέματος;**

Διαβάστε τις [αποτελεσματικές ιδιότητες](/slides/el/php-java/shape-effective-properties/). Καλείτε το [getEffective](https://reference.aspose.com/slides/php-java/aspose.slides/lineformat/#getEffective) στο format της γραμμής για να διαβάσετε τις επιλυμένες ρυθμίσεις του στίλβου, στη συνέχεια διαβάστε το format γεμίσματος για τις επιλυμένες ρυθμίσεις γεμίσματος.

**Μπορώ να εμποδίσω τους χρήστες από το να μετακινούν ή να αλλάζουν το μέγεθος μιας γραμμής;**

Ναι. Χρησιμοποιήστε το [getAutoShapeLock](https://reference.aspose.com/slides/php-java/aspose.slides/autoshape/#getAutoShapeLock) για να [κλειδώσετε τη μετακίνηση, την αλλαγή μεγέθους ή και τα δύο](/slides/el/php-java/applying-protection-to-presentation/).