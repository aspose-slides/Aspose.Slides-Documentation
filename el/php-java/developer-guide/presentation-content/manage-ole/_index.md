---
title: Διαχείριση αντικειμένων OLE σε παρουσιάσεις χρησιμοποιώντας PHP
linktitle: Διαχείριση OLE
type: docs
weight: 40
url: /el/php-java/manage-ole/
keywords:
- αντικείμενο OLE
- Σύνδεση & Ενσωμάτωση αντικειμένων
- προσθήκη OLE
- ενσωμάτωση OLE
- προσθήκη αντικειμένου
- ενσωμάτωση αντικειμένου
- προσθήκη αρχείου
- ενσωμάτωση αρχείου
- συνδεδεμένο αντικείμενο
- συνδεδεμένο αρχείο
- αλλαγή OLE
- εικονίδιο OLE
- τίτλος OLE
- εξαγωγή OLE
- εξαγωγή αντικειμένου
- εξαγωγή αρχείου
- PowerPoint
- παρουσίαση
- PHP
- Aspose.Slides
description: "Ενσωμάτωση αρχείων, σύνδεση βιβλίων εργασίας Excel, ενημέρωση προεπισκοπήσεων OLE και εξαγωγή ενσωματωμένων αρχείων από παρουσιάσεις PowerPoint με Aspose.Slides για PHP μέσω Java."
---
## **Εισαγωγή**

Η Σύνδεση και Ενσωμάτωση Αντικειμένων (OLE) επιτρέπει σε μια διαφάνεια του PowerPoint να περιέχει ένα αντικείμενο που δημιουργήθηκε σε άλλη εφαρμογή, όπως ένα διάγραμμα από ένα βιβλίο εργασίας του Excel. Ένα ενσωματωμένο αντικείμενο αποθηκεύει τα δεδομένα του στην παρουσίαση. Ένα συνδεδεμένο αντικείμενο αναφέρεται σε εξωτερικό αρχείο.

Το PowerPoint μπορεί να εμφανίσει το αντικείμενο ως εικονίδιο ή να δείξει μια προεπισκόπηση του περιεχομένου του. Κάνοντας διπλό κλικ στο αντικείμενο το ενεργοποιεί για επεξεργασία όταν η σχετική εφαρμογή είναι διαθέσιμη. [Aspose.Slides for PHP via Java](https://products.aspose.com/slides/php-java/) αντιπροσωπεύει τόσο ενσωματωμένα όσο και συνδεδεμένα αντικείμενα ως ένα [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/).

## **Προσθήκη πλαισίων αντικειμένων OLE σε διαφάνειες**

Για να ενσωματώσετε ένα βιβλίο εργασίας του Excel με ένα διάγραμμα, περάστε τα bytes του βιβλίου εργασίας και την επέκταση `xlsx` στο [OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/). Η επέκταση προσδιορίζει τον τύπο του αρχείου ώστε το PowerPoint να μπορεί να επιλέξει την σχετική εφαρμογή. Σε αυτό το παράδειγμα, το [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) τοποθετεί το βιβλίο εργασίας στην πρώτη διαφάνεια και προσαρμόζει το μέγεθος του πλαισίου ώστε να καλύπτει τη διαφάνεια.

```php
use aspose\slides\OleEmbeddedDataInfo;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);
    $slideSize = $presentation->getSlideSize()->getSize();

    $files = new JavaClass("java.nio.file.Files");
    $workbookFile = new Java("java.io.File", "book.xlsx");
    $workbookBytes = $files->readAllBytes($workbookFile->toPath());
    $data = new OleEmbeddedDataInfo($workbookBytes, "xlsx");
    $slide->getShapes()->addOleObjectFrame(0, 0, $slideSize->getWidth(), $slideSize->getHeight(), $data);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

### **Προσθήκη συνδεδεμένων πλαισίων αντικειμένων OLE**

Η συνδεδεμένη υπερφόρτωση του [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) δέχεται έναν αναγνωριστικό κλάσης OLE και τη διαδρομή του αρχικού αρχείου. Εδώ, το `Excel.Sheet.12` προσδιορίζει ένα βιβλίο εργασίας του Excel. Το παράδειγμα τοποθετεί ένα πλαίσιο 200 × 150 σημεία 20 σημεία από την κορυφή και τα αριστερά άκρα της πρώτης διαφάνειας. Το βιβλίο εργασίας πρέπει να παραμένει προσβάσιμο στη αποθηκευμένη διαδρομή ώστε το PowerPoint να το ανοίξει.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $workbookPath = realpath("book.xlsx");
    if ($workbookPath === false) {
        echo "Cannot locate book.xlsx." . PHP_EOL;
        return;
    }
    $slide->getShapes()->addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", $workbookPath);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Πρόσβαση σε πλαίσια αντικειμένων OLE**

Χρησιμοποιήστε το [getEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getEmbeddedData) για να διαβάσετε το αρχείο που αποθηκεύεται σε ένα ενσωματωμένο πλαίσιο OLE. Αυτό το παράδειγμα εξετάζει το πρώτο σχήμα στην πρώτη διαφάνεια και εμφανίζει την επέκταση του αρχείου και το πλήθος των bytes όταν είναι διαθέσιμα ενσωματωμένα δεδομένα.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }

    $data = $frame->getEmbeddedData();
    $bytes = java_is_null($data) ? null : $data->getEmbeddedFileData();
    $array = new JavaClass("java.lang.reflect.Array");
    if (java_is_null($bytes) || java_values($array->getLength($bytes)) == 0) {
        echo "The frame contains no embedded file data." . PHP_EOL;
        return;
    }

    printf("Embedded file extension: %s, size: %d bytes.\n", $data->getEmbeddedFileExtension(), java_values($array->getLength($bytes)));
} finally {
    $presentation->dispose();
}
```

### **Πρόσβαση στις ιδιότητες συνδεδεμένου πλαισίου αντικειμένου OLE**

Για ένα συνδεδεμένο πλαίσιο, το [isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink) επιστρέφει true και το [getLinkPathLong](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathLong) προσδιορίζει το αρχικό αρχείο. Το παράδειγμα εκτυπώνει τη αποθηκευμένη διαδρομή για το πρώτο σχήμα στην πρώτη διαφάνεια. Μια παρουσίαση PPT μπορεί επίσης να αποθηκεύσει σχετική διαδρομή, την οποία το παράδειγμα διαβάζει με το [getLinkPathRelative](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getLinkPathRelative) και εμφανίζει όταν είναι διαθέσιμη.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("sample.ppt");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not a linked OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || !java_values($frame->isObjectLink())) {
        echo "The first shape is not a linked OLE object." . PHP_EOL;
        return;
    }

    echo "Linked file: " . $frame->getLinkPathLong() . PHP_EOL;
    $relativePath = java_values($frame->getLinkPathRelative());
    if ($relativePath !== null && $relativePath !== "") {
        echo "Relative path: " . $relativePath . PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

## **Αλλαγή δεδομένων αντικειμένου OLE**

{{% alert color="info" title="Note" %}}
Αυτό το παράδειγμα χρησιμοποιεί το [Aspose.Cells for PHP via Java](https://docs.aspose.com/cells/php-java/) για να επεξεργαστεί το ενσωματωμένο βιβλίο εργασίας.
{{% /alert %}}

Το παράδειγμα αναμένει ένα ενσωματωμένο βιβλίο εργασίας XLSX στο πρώτο σχήμα στην πρώτη διαφάνεια. Ανοίγει το βιβλίο εργασίας από τη μνήμη, γράφει μια ετικέτα και τρεις τιμές στα κελιά E1:E4 του πρώτου φύλλου, και αποθηκεύει το βιβλίο εργασίας ξανά στη μνήμη σε μορφή XLSX. Το [setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData) αντικαθιστά τα δεδομένα που αποθηκεύονται στο πλαίσιο ώστε τα επεξεργασμένα κελιά να είναι διαθέσιμα όταν ανοίξει το ενσωματωμένο βιβλίο εργασίας.

```php
use aspose\cells\FileFormatType;
use aspose\cells\Workbook;
use aspose\slides\OleEmbeddedDataInfo;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }

    $data = $frame->getEmbeddedData();
    $bytes = java_is_null($data) ? null : $data->getEmbeddedFileData();
    $array = new JavaClass("java.lang.reflect.Array");
    if (java_is_null($bytes) || java_values($array->getLength($bytes)) == 0) {
        echo "The frame contains no embedded file data." . PHP_EOL;
        return;
    }

    $extension = (string) $data->getEmbeddedFileExtension();
    if (!in_array(strtolower($extension), ["xlsx", ".xlsx"], true)) {
        echo "The embedded file is not an XLSX workbook." . PHP_EOL;
        return;
    }

    $input = new Java("java.io.ByteArrayInputStream", $bytes);
    $workbook = new Workbook($input);
    try {
        $cells = $workbook->getWorksheets()->get(0)->getCells();
        $cells->get("E1")->putValue("E");
        $cells->get("E2")->putValue(12);
        $cells->get("E3")->putValue(14);
        $cells->get("E4")->putValue(15);

        $output = new Java("java.io.ByteArrayOutputStream");
        $workbook->save($output, FileFormatType::XLSX);
        $updatedBytes = $output->toByteArray();
        $updatedData = new OleEmbeddedDataInfo($updatedBytes, "xlsx");
        $frame->setEmbeddedData($updatedData);
    } finally {
        $workbook->dispose();
    }

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Ενσωμάτωση άλλων τύπων αρχείων σε διαφάνειες**

Μπορείτε επίσης να ενσωματώσετε έγγραφα HTML, PDFs και αρχεία ZIP. Αυτό το παράδειγμα χρησιμοποιεί το [addOleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/shapecollection/#addOleObjectFrame) για να τοποθετήσει ένα έγγραφο HTML και ένα αρχείο ZIP σε ξεχωριστά πλαίσια στην πρώτη διαφάνεια. Καλώντας το [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) με `true` εμφανίζει κάθε αρχείο ως εικονίδιο που ο αναγνώστης μπορεί να κάνει διπλό κλικ για να ανοίξει σε μια σχετική εφαρμογή.

```php
use aspose\slides\OleEmbeddedDataInfo;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);
    $files = new JavaClass("java.nio.file.Files");

    $htmlFile = new Java("java.io.File", "sample.html");
    $htmlBytes = $files->readAllBytes($htmlFile->toPath());
    $htmlData = new OleEmbeddedDataInfo($htmlBytes, "html");
    $htmlFrame = $slide->getShapes()->addOleObjectFrame(150, 120, 50, 50, $htmlData);
    $htmlFrame->setObjectIcon(true);

    $zipFile = new Java("java.io.File", "sample.zip");
    $zipBytes = $files->readAllBytes($zipFile->toPath());
    $zipData = new OleEmbeddedDataInfo($zipBytes, "zip");
    $zipFrame = $slide->getShapes()->addOleObjectFrame(150, 220, 50, 50, $zipData);
    $zipFrame->setObjectIcon(true);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Ορισμός τύπων αρχείων για ενσωματωμένα αντικείμενα**

Η επέκταση στο [OleEmbeddedDataInfo](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/) περιγράφει τη μορφή των παρεχόμενων bytes. Εάν το πρώτο σχήμα στην πρώτη διαφάνεια περιέχει ήδη ένα αρχείο ZIP με λανθασμένη επέκταση, χρησιμοποιήστε το [setEmbeddedData](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setEmbeddedData) για να δο

διορθώσετε τον τύπο του. Το παράδειγμα εμφανίζει την τρέχουσα επέκταση και αποθηκεύει τα ίδια bytes του αρχείου με την επέκταση `zip`.

```php
use aspose\slides\OleEmbeddedDataInfo;
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }

    $data = $frame->getEmbeddedData();
    $bytes = java_is_null($data) ? null : $data->getEmbeddedFileData();
    $array = new JavaClass("java.lang.reflect.Array");
    if (java_is_null($bytes) || java_values($array->getLength($bytes)) == 0) {
        echo "The frame contains no embedded file data." . PHP_EOL;
        return;
    }

    echo "Current embedded file extension: " . $data->getEmbeddedFileExtension() . PHP_EOL;
    $archiveData = new OleEmbeddedDataInfo($bytes, "zip");
    $frame->setEmbeddedData($archiveData);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Ορισμός εικόνων εικονιδίων και τίτλων για ενσωματωμένα αντικείμενα**

Για να προσαρμόσετε το εικονίδιο ενός ενσωματωμένου αντικειμένου, εκχωρήστε μια εικόνα από τη συλλογή εικόνων της παρουσίασης μέσω της μορφής εικόνας που επιστρέφει το [getSubstitutePictureFormat](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) και ορίστε τη λεζάντα με το [setSubstitutePictureTitle](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle). Το παράδειγμα χρησιμοποιεί μια εικόνα PNG για το πρώτο σχήμα στην πρώτη διαφάνεια και καλεί το [setObjectIcon](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setObjectIcon) με `true` για να εμφανίσει το εικονίδιο και τη λεζάντα.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
        echo "The first shape is not an embedded OLE object." . PHP_EOL;
        return;
    }

    $files = new JavaClass("java.nio.file.Files");
    $imageFile = new Java("java.io.File", "image.png");
    $imageBytes = $files->readAllBytes($imageFile->toPath());
    $iconImage = $presentation->getImages()->addImage($imageBytes);
    $frame->setObjectIcon(true);
    $frame->getSubstitutePictureFormat()->getPicture()->setImage($iconImage);
    $frame->setSubstitutePictureTitle("Embedded workbook");

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Αποφυγή αλλαγής μεγέθους και μετακίνησης πλαισίου OLE αντικειμένου**

Όταν το PowerPoint ανανεώνει την προεπισκόπηση ενός συνδεδεμένου αντικειμένου, το πλαίσιο μπορεί να μετακινηθεί ή να αλλάξει μέγεθος. Καλέστε το [setUpdateAutomatic](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) με `false` για να ζητήσετε χειροκίνητες ενημερώσεις για αυτόν τον σύνδεσμο. Το παράδειγμα εφαρμόζει αυτή τη ρύθμιση στο πρώτο σχήμα στην πρώτη διαφάνεια όταν είναι ένα συνδεδεμένο πλαίσιο OLE.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    if (java_values($shapes->size()) == 0) {
        echo "The first shape is not a linked OLE object." . PHP_EOL;
        return;
    }
    $frame = $shapes->get_Item(0);
    if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || !java_values($frame->isObjectLink())) {
        echo "The first shape is not a linked OLE object." . PHP_EOL;
        return;
    }

    $frame->setUpdateAutomatic(false);

    $presentation->save("output.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Εξαγωγή ενσωματωμένων αρχείων**

Διαβάστε το [getEmbeddedFileData](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) για να εξαγάγετε τα αρχικά bytes και το [getEmbeddedFileExtension](https://reference.aspose.com/slides/php-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) για να ονομάσετε το αποτέλεσμα. Αυτό το παράδειγμα σαρώει τα σχήματα του ανώτερου επιπέδου στην πρώτη διαφάνεια, παραλείπει τα συνδεδεμένα αντικείμενα και γράφει κάθε ενσωματωμένο αρχείο στον τρέχοντα φάκελο. Ο δείκτης σχήματος διακρίνει αρχεία με την ίδια επέκταση.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("sample.pptx");
try {
    $shapes = $presentation->getSlides()->get_Item(0)->getShapes();

    $extracted = 0;
    $shapeCount = java_values($shapes->size());
    $array = new JavaClass("java.lang.reflect.Array");
    for ($index = 0; $index < $shapeCount; $index++) {
        $frame = $shapes->get_Item($index);
        if (!java_instanceof($frame, new JavaClass("com.aspose.slides.OleObjectFrame")) || java_values($frame->isObjectLink())) {
            continue;
        }

        $data = $frame->getEmbeddedData();
        $bytes = java_is_null($data) ? null : $data->getEmbeddedFileData();
        if (java_is_null($bytes) || java_values($array->getLength($bytes)) == 0) {
            printf("Shape %d contains no embedded file data.\n", $index);
            continue;
        }

        $extension = (string) java_values($data->getEmbeddedFileExtension());
        $suffix = ltrim($extension, ".");
        $fileName = "OLE_object_" . $index . ($suffix === "" ? "" : "." . $suffix);
        $output = new Java("java.io.FileOutputStream", $fileName);
        try {
            $output->write($bytes);
        } finally {
            $output->close();
        }
        $extracted++;
    }

    printf("Extracted %d embedded files.\n", $extracted);
} finally {
    $presentation->dispose();
}
```

## **Καταγραφή ενσωματωμένων και συνδεδεμένων αντικειμένων OLE**

Η μέθοδος [getObjectProgId](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#getObjectProgId) προσδιορίζει τον τύπο αντικειμένου OLE που σχετίζεται με μια εφαρμογή. Για παράδειγμα, το `Word.Document.12` προσδιορίζει ένα έγγραφο Word. Η επέκταση του ενσωματωμένου αρχείου είναι μια ξεχωριστή τιμή. Το μόνο ProgID δεν μπορεί να επιβεβαιώσει τη μορφή ή την εγκυρότητα των αποθηκευμένων δεδομένων.

Το παράδειγμα σαρώνει κάθε διαφάνεια στο `sample.pptx` και ακολουθεί το [GroupShape::getShapes](https://reference.aspose.com/slides/php-java/aspose.slides/groupshape/#getShapes) σε ένθετες ομάδες. Για κάθε [OleObjectFrame](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/), εκτυπώνει τον αριθμό της διαφάνειας, το [shape name](https://reference.aspose.com/slides/php-java/aspose.slides/shape/#getName), το [isObjectLink](https://reference.aspose.com/slides/php-java/aspose.slides/oleobjectframe/#isObjectLink) και το αρχικό ProgID. Ένα άγνωστο ProgID εμφανίζεται όπως είναι αποθηκευμένο. Ένα κενό ProgID αφήνει κενό το τελευταίο πεδίο. Το παράδειγμα διαβάζει μόνο μεταδεδομένα, χωρίς εξαγωγή, άνοιγμα ή ενεργοποίηση του περιεχομένου OLE.

```php
use aspose\slides\Presentation;

$presentation = new Presentation("sample.pptx");
try {
    $reportObjects = function ($shapes, $slideNumber) use (&$reportObjects) {
        $shapeCount = java_values($shapes->size());
        for ($i = 0; $i < $shapeCount; $i++) {
            $shape = $shapes->get_Item($i);
            if (java_instanceof($shape, new JavaClass("com.aspose.slides.OleObjectFrame"))) {
                $progId = java_values($shape->getObjectProgId());
                $linked = java_values($shape->isObjectLink());
                printf("%d | %s | %s | %s\n", $slideNumber, $shape->getName(), $linked ? "true" : "false", $progId ?? "");
            } elseif (java_instanceof($shape, new JavaClass("com.aspose.slides.GroupShape"))) {
                $reportObjects($shape->getShapes(), $slideNumber);
            }
        }
    };

    echo "Slide | Shape | IsObjectLink | ObjectProgId" . PHP_EOL;
    $slides = $presentation->getSlides();
    $slideCount = java_values($slides->size());
    for ($i = 0; $i < $slideCount; $i++) {
        $slide = $slides->get_Item($i);
        $reportObjects($slide->getShapes(), java_values($slide->getSlideNumber()));
    }
} finally {
    $presentation->dispose();
}
```

## **Συχνές ερωτήσεις**

**Τι εμφανίζεται όταν εξάγω ένα αντικείμενο OLE σε PDF ή σε εικόνα;**

Η εξαγωγή εμφανίζει το εικονίδιο ή την εικόνα προεπισκόπησης που είναι ορατή στη διαφάνεια. Για να ελέγξετε την εμφάνισή του, ορίστε μια προσαρμοσμένη προεπισκόπηση πριν την εξαγωγή. Για να συμπεριλάβετε το ενσωματωμένο αρχείο ως συνημμένο PDF, καλέστε το [PdfOptions::setIncludeOleData](https://reference.aspose.com/slides/php-java/aspose.slides/pdfoptions/#setIncludeOleData) με `true`. Αυτή η επιλογή είναι απενεργοποιημένη εξ ορισμού. Δείτε το [Preserve Embedded OLE Files as PDF Attachments](/slides/el/php-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Πώς μπορώ να αποτρέψω τυχαίες αλλαγές σε ένα πλαίσιο OLE στο PowerPoint;**

Εφαρμόστε τα [shape-level locks](/slides/el/php-java/applying-protection-to-presentation/) για να περιορίσετε ενέργειες όπως η μετακίνηση ή η αλλαγή μεγέθους του πλαισίου.

**Γιατί ένα συνδεδεμένο αντικείμενο Excel μετακινείται ή αλλάζει μέγεθος όταν ανοίγω την παρουσίαση;**

Το PowerPoint μπορεί να ανανεώσει την προεπισκόπηση χρησιμοποιώντας τις διαστάσεις του συνδεδεμένου εύρους φύλλου εργασίας. Για να διατηρήσετε τις διαστάσεις σταθερές, προσαρμόστε το πλαίσιο στο εύρος ή κλιμακώστε το εύρος σε ένα σταθερό πλαίσιο και παρέχετε μια αντίστοιχη προεπισκόπηση. Δείτε τη [Working Solution for Worksheet Resizing](/slides/el/php-java/working-solution-for-worksheet-resizing/).

**Μπορεί μια παρουσίαση PPTX να αποθηκεύσει σχετική διαδρομή για ένα συνδεδεμένο αντικείμενο OLE;**

Η σχετική διαδρομή είναι διαθέσιμη μόνο στην παλαιότερη μορφή PPT. Για PPTX, χρησιμοποιήστε μια πλήρη διαδρομή που οι παραλήπτες μπορούν να προσπελάσουν ή ενσωματώστε το αρχείο στην παρουσίαση.