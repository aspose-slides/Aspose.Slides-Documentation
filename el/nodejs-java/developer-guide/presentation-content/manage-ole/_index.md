---
title: Διαχείριση Αντικειμένων OLE σε Παρουσιάσεις Χρησιμοποιώντας JavaScript
linktitle: Διαχείριση OLE
type: docs
weight: 40
url: /el/nodejs-java/manage-ole/
keywords:
- Αντικείμενο OLE
- Σύνδεση και Ενσωμάτωση Αντικειμένων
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
- Node.js
- JavaScript
- Aspose.Slides
description: "Ενσωμάτωση αρχείων, σύνδεση βιβλίων εργασίας Excel, ενημέρωση προεπισκοπήσεων OLE και εξαγωγή ενσωματωμένων αρχείων από παρουσιάσεις PowerPoint με Aspose.Slides για Node.js μέσω Java."
---
## **Εισαγωγή**

Η σύζευξη και ενσωμάτωση αντικειμένων (OLE) επιτρέπει σε μια διαφάνεια του PowerPoint να περιέχει ένα αντικείμενο που δημιουργήθηκε σε άλλη εφαρμογή, όπως ένα γράφημα από ένα βιβλίο εργασίας του Excel. Ένα ενσωματωμένο αντικείμενο αποθηκεύει τα δεδομένα του στην παρουσίαση. Ένα συνδεδεμένο αντικείμενο αναφέρεται σε εξωτερικό αρχείο.

Το PowerPoint μπορεί να εμφανίζει το αντικείμενο ως εικονίδιο ή να δείχνει μια προεπισκόπηση του περιεχομένου του. Κάνοντας διπλό κλικ στο αντικείμενο το ενεργοποιεί για επεξεργασία όταν η σχετική εφαρμογή είναι διαθέσιμη. [Aspose.Slides για Node.js μέσω Java](https://products.aspose.com/slides/nodejs-java/) αντιπροσωπεύει τόσο τα ενσωματωμένα όσο και τα συνδεδεμένα αντικείμενα ως ένα [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/).

## **Προσθήκη Πλαισίων OLE Αντικειμένων σε Διαφάνειες**

Για την ενσωμάτωση ενός βιβλίου εργασίας Excel με γράφημα, περάστε τα bytes του βιβλίου εργασίας και την επέκταση `xlsx` στο [OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/). Η επέκταση καθορίζει τον τύπο του αρχείου ώστε το PowerPoint να μπορεί να επιλέξει την σχετική εφαρμογή. Σε αυτό το παράδειγμα, το [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) τοποθετεί το βιβλίο εργασίας στην πρώτη διαφάνεια και προσαρμόζει το μέγεθος του πλαισίου ώστε να καλύπτει τη διαφάνεια.

```javascript
const slides = require("aspose.slides.via.java");
const fs = require("fs");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);
    const slideSize = presentation.getSlideSize().getSize();

    const workbookBuffer = fs.readFileSync("book.xlsx");
    const workbookBytes = java.newArray("byte", Array.from(new Int8Array(workbookBuffer)));
    const data = new slides.OleEmbeddedDataInfo(workbookBytes, "xlsx");
    slide.getShapes().addOleObjectFrame(0, 0, slideSize.getWidth(), slideSize.getHeight(), data);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Προσθήκη Συνδεδεμένων Πλαισίων OLE Αντικειμένων**

Η συνδεδεμένη υπερφόρτωση του [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) δέχεται έναν αναγνωριστικό κλάσης OLE και τη διαδρομή του πηγαίου αρχείου. Εδώ, το `Excel.Sheet.12` αναγνωρίζει ένα βιβλίο εργασίας Excel. Το παράδειγμα τοποθετεί ένα πλαίσιο 200 × 150 σημείων 20 σημεία από τα άνω και αριστερά άκρα της πρώτης διαφάνειας. Το βιβλίο εργασίας πρέπει να παραμένει προσβάσιμο στη αποθηκευμένη διαδρομή ώστε το PowerPoint να το ανοίξει.

```javascript
const slides = require("aspose.slides.via.java");
const path = require("path");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const workbookPath = path.resolve("book.xlsx");
    slide.getShapes().addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", workbookPath);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Πρόσβαση σε Πλαίσια OLE Αντικειμένων**

Χρησιμοποιήστε το [getEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getEmbeddedData) για να διαβάσετε το αρχείο που αποθηκεύεται σε ένα ενσωματωμένο πλαίσιο OLE. Αυτό το παράδειγμα ελέγχει το πρώτο σχήμα στην πρώτη διαφάνεια και εκτυπώνει την επέκταση του αρχείου και τον αριθμό των bytes όταν τα ενσωματωμένα δεδομένα είναι διαθέσιμα.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || frame.isObjectLink()) {
        console.log("The first shape is not an embedded OLE object.");
        return;
    }

    const data = frame.getEmbeddedData();
    const bytes = data && data.getEmbeddedFileData();
    if (!bytes || bytes.length === 0) {
        console.log("The frame contains no embedded file data.");
        return;
    }

    console.log(`Embedded file extension: ${data.getEmbeddedFileExtension()}, size: ${bytes.length} bytes.`);
} finally {
    presentation.dispose();
}
```

### **Πρόσβαση σε Ιδιότητες Συνδεδεμένου Πλαισίου OLE Αντικειμένου**

Για ένα συνδεδεμένο πλαίσιο, το [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink) επιστρέφει true και το [getLinkPathLong](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathLong) εντοπίζει το πηγαίο αρχείο. Το παράδειγμα εκτυπώνει την αποθηκευμένη διαδρομή για το πρώτο σχήμα στην πρώτη διαφάνεια. Μια παρουσίαση PPT μπορεί επίσης να αποθηκεύσει σχετική διαδρομή, την οποία το παράδειγμα διαβάζει με το [getLinkPathRelative](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathRelative) και την εκτυπώνει όταν είναι διαθέσιμη.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation("sample.ppt");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || !frame.isObjectLink()) {
        console.log("The first shape is not a linked OLE object.");
        return;
    }

    console.log("Linked file:", frame.getLinkPathLong());
    const relativePath = frame.getLinkPathRelative();
    if (relativePath) {
        console.log("Relative path:", relativePath);
    }
} finally {
    presentation.dispose();
}
```

## **Αλλαγή Δεδομένων OLE Αντικειμένου**

{{% alert color="info" title="Note" %}}
Αυτό το παράδειγμα χρησιμοποιεί το [Aspose.Cells for Java](https://docs.aspose.com/cells/java/) για να επεξεργαστεί το ενσωματωμένο βιβλίο εργασίας. Τοποθετήστε το JAR του Aspose.Cells στον φάκελο εργασίας ως `aspose-cells.jar` ώστε το παράδειγμα να μπορεί να το προσθέσει στο classpath πριν φορτώσει το Aspose.Slides.
{{% /alert %}}

Το παράδειγμα αναμένει ένα ενσωματωμένο βιβλίο εργασίας XLSX στο πρώτο σχήμα της πρώτης διαφάνειας. Ανοίγει το βιβλίο εργασίας από τη μνήμη, γράφει μια ετικέτα και τρεις τιμές στα κελιά E1:E4 του πρώτου φύλλου, και αποθηκεύει το βιβλίο εργασίας ξανά στη μνήμη σε μορφή XLSX. Το [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) αντικαθιστά τα δεδομένα που αποθηκεύονται στο πλαίσιο ώστε τα επεξεργασμένα κελιά να είναι διαθέσιμα όταν το ενσωματωμένο βιβλίο εργασίας ανοίξει.

```javascript
const java = require("java");
const path = require("path");
java.classpath.push(path.resolve("aspose-cells.jar"));
const slides = require("aspose.slides.via.java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || frame.isObjectLink()) {
        console.log("The first shape is not an embedded OLE object.");
        return;
    }

    const data = frame.getEmbeddedData();
    const bytes = data && data.getEmbeddedFileData();
    if (!bytes || bytes.length === 0) {
        console.log("The frame contains no embedded file data.");
        return;
    }

    const extension = data.getEmbeddedFileExtension();
    if (!/^\.?xlsx$/i.test(extension)) {
        console.log("The embedded file is not an XLSX workbook.");
        return;
    }

    const workbookBytes = java.newArray("byte", Array.from(bytes));
    const input = java.newInstanceSync("java.io.ByteArrayInputStream", workbookBytes);
    const workbook = java.newInstanceSync("com.aspose.cells.Workbook", input);
    try {
        const cells = workbook.getWorksheets().get(0).getCells();
        cells.get("E1").putValue("E");
        cells.get("E2").putValue(12);
        cells.get("E3").putValue(14);
        cells.get("E4").putValue(15);

        const output = java.newInstanceSync("java.io.ByteArrayOutputStream");
        const xlsx = java.getStaticFieldValue("com.aspose.cells.SaveFormat", "XLSX");
        workbook.save(output, xlsx);
        const updatedBytes = java.newArray("byte", Array.from(output.toByteArray()));
        const updatedData = new slides.OleEmbeddedDataInfo(updatedBytes, "xlsx");
        frame.setEmbeddedData(updatedData);
    } finally {
        workbook.dispose();
    }

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Ενσωμάτωση Άλλων Τύπων Αρχείων σε Διαφάνειες**

Μπορείτε επίσης να ενσωματώσετε έγγραφα HTML, PDF και αρχεία ZIP. Αυτό το παράδειγμα χρησιμοποιεί το [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) για να τοποθετήσει ένα έγγραφο HTML και ένα αρχείο ZIP σε ξεχωριστά πλαίσια στην πρώτη διαφάνεια. Καλέστε το [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) με `true` για να εμφανίσετε κάθε αρχείο ως εικονίδιο που ο αναγνώστης μπορεί να κάνει διπλό κλικ για να ανοίξει σε μια σχετική εφαρμογή.

```javascript
const slides = require("aspose.slides.via.java");
const fs = require("fs");
const java = require("java");

const presentation = new slides.Presentation();
try {
    const slide = presentation.getSlides().get_Item(0);

    const htmlBuffer = fs.readFileSync("sample.html");
    const htmlBytes = java.newArray("byte", Array.from(new Int8Array(htmlBuffer)));
    const htmlData = new slides.OleEmbeddedDataInfo(htmlBytes, "html");
    const htmlFrame = slide.getShapes().addOleObjectFrame(150, 120, 50, 50, htmlData);
    htmlFrame.setObjectIcon(true);

    const zipBuffer = fs.readFileSync("sample.zip");
    const zipBytes = java.newArray("byte", Array.from(new Int8Array(zipBuffer)));
    const zipData = new slides.OleEmbeddedDataInfo(zipBytes, "zip");
    const zipFrame = slide.getShapes().addOleObjectFrame(150, 220, 50, 50, zipData);
    zipFrame.setObjectIcon(true);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Ορισμός Τύπων Αρχείων για Ενσωματωμένα Αντικείμενα**

Η επέκταση στο [OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/) περιγράφει τη μορφή των παρεχόμενων bytes. Εάν το πρώτο σχήμα στην πρώτη διαφάνεια περιέχει ήδη ένα αρχείο ZIP με λάθος επέκταση, χρησιμοποιήστε το [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) για να διορθώσετε τον τύπο του. Το παράδειγμα εκτυπώνει την τρέχουσα επέκταση και αποθηκεύει τα ίδια bytes του αρχείου με την επέκταση `zip`.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || frame.isObjectLink()) {
        console.log("The first shape is not an embedded OLE object.");
        return;
    }

    const data = frame.getEmbeddedData();
    const bytes = data && data.getEmbeddedFileData();
    if (!bytes || bytes.length === 0) {
        console.log("The frame contains no embedded file data.");
        return;
    }

    console.log("Current embedded file extension:", data.getEmbeddedFileExtension());
    const archiveBytes = java.newArray("byte", Array.from(bytes));
    const archiveData = new slides.OleEmbeddedDataInfo(archiveBytes, "zip");
    frame.setEmbeddedData(archiveData);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Ορισμός Εικόνων Εικονιδίων και Τίτλων για Ενσωματωμένα Αντικείμενα**

Για να προσαρμόσετε το εικονίδιο ενός ενσωματωμένου αντικειμένου, αντιστοιχίστε μια εικόνα από τη συλλογή εικόνων της παρουσίασης μέσω της μορφής εικόνας που επιστρέφει το [getSubstitutePictureFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) και θέστε τη λεζάντα με το [setSubstitutePictureTitle](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle). Το παράδειγμα χρησιμοποιεί μια εικόνα PNG για το πρώτο σχήμα στην πρώτη διαφάνεια και καλεί το [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) με `true` για να εμφανίσει το εικονίδιο και τη λεζάντα.

```javascript
const slides = require("aspose.slides.via.java");
const fs = require("fs");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || frame.isObjectLink()) {
        console.log("The first shape is not an embedded OLE object.");
        return;
    }

    const imageBuffer = fs.readFileSync("image.png");
    const imageBytes = java.newArray("byte", Array.from(new Int8Array(imageBuffer)));
    const iconImage = presentation.getImages().addImage(imageBytes);
    frame.setObjectIcon(true);
    frame.getSubstitutePictureFormat().getPicture().setImage(iconImage);
    frame.setSubstitutePictureTitle("Embedded workbook");

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Αποτροπή Αλλαγής Μεγέθους και Θέσης Πλαισίου OLE Αντικειμένου**

Όταν το PowerPoint ανανεώνει την προεπισκόπηση ενός συνδεδεμένου αντικειμένου, το πλαίσιο μπορεί να μετακινηθεί ή να αλλάξει μέγεθος. Καλέστε το [setUpdateAutomatic](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) με `false` για να ζητήσετε χειροκίνητες ενημερώσεις για αυτόν τον σύνδεσμο. Το παράδειγμα εφαρμόζει αυτή τη ρύθμιση στο πρώτο σχήμα της πρώτης διαφάνειας όταν πρόκειται για ένα συνδεδεμένο πλαίσιο OLE.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    const frame = shapes.size() > 0 ? shapes.get_Item(0) : null;
    if (!frame || !java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || !frame.isObjectLink()) {
        console.log("The first shape is not a linked OLE object.");
        return;
    }

    frame.setUpdateAutomatic(false);

    presentation.save("output.pptx", slides.SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Εξαγωγή Ενσωματωμένων Αρχείων**

Διαβάστε το [getEmbeddedFileData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) για να εξάγετε τα αρχικά bytes και το [getEmbeddedFileExtension](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) για να ονομάσετε το αποτέλεσμα. Αυτό το παράδειγμα εξετάει τα σχήματα ανώτερου επιπέδου στην πρώτη διαφάνεια, παραλείπει τα συνδεδεμένα αντικείμενα και γράφει κάθε ενσωματωμένο αρχείο στον τρέχοντα φάκελο. Ο δείκτης σχήματος διακρίνει αρχεία με την ίδια επέκταση.

```javascript
const slides = require("aspose.slides.via.java");
const fs = require("fs");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    const shapes = presentation.getSlides().get_Item(0).getShapes();

    let extracted = 0;
    for (let index = 0; index < shapes.size(); index++) {
        const frame = shapes.get_Item(index);
        if (!java.instanceOf(frame, "com.aspose.slides.OleObjectFrame") || frame.isObjectLink()) {
            continue;
        }

        const data = frame.getEmbeddedData();
        const bytes = data && data.getEmbeddedFileData();
        if (!bytes || bytes.length === 0) {
            console.log(`Shape ${index} contains no embedded file data.`);
            continue;
        }

        const extension = data.getEmbeddedFileExtension() || "";
        const suffix = extension.replace(/^\.+/, "");
        const fileName = "OLE_object_" + index + (suffix ? "." + suffix : "");
        fs.writeFileSync(fileName, Buffer.from(bytes));
        extracted++;
    }

    console.log(`Extracted ${extracted} embedded files.`);
} finally {
    presentation.dispose();
}
```

## **Λίστα Ενσωματωμένων και Συνδεδεμένων Αντικειμένων OLE**

Η μέθοδος [getObjectProgId](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getObjectProgId) εντοπίζει τον τύπο αντικειμένου OLE που συσχετίζεται με μια εφαρμογή. Για παράδειγμα, το `Word.Document.12` αναγνωρίζει ένα έγγραφο Word. Η επέκταση του ενσωματωμένου αρχείου είναι μια ξεχωριστή τιμή. Το ProgID από μόνο του δεν μπορεί να επιβεβαιώσει τη μορφή ή την εγκυρότητα των αποθηκευμένων δεδομένων.

Το παράδειγμα ελέγχει κάθε διαφάνεια στο `sample.pptx` και ακολουθεί το [GroupShape.getShapes](https://reference.aspose.com/slides/nodejs-java/aspose.slides/groupshape/#getShapes) σε ένθετες ομάδες. Για κάθε [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/), εκτυπώνει τον αριθμό της διαφάνειας, το [shape name](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getName), το [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink) και το αρχικό ProgID. Ένα άγνωστο ProgID εμφανίζεται όπως είναι αποθηκευμένο. Ένα κενό ProgID αφήνει την τελευταία στήλη κενή. Το παράδειγμα διαβάζει μόνο μεταδεδομένα, χωρίς εξαγωγή, άνοιγμα ή ενεργοποίηση του περιεχομένου OLE.

```javascript
const slides = require("aspose.slides.via.java");
const java = require("java");

const presentation = new slides.Presentation("sample.pptx");
try {
    function reportObjects(shapes, slideNumber) {
        for (let index = 0; index < shapes.size(); index++) {
            const shape = shapes.get_Item(index);
            if (java.instanceOf(shape, "com.aspose.slides.OleObjectFrame")) {
                const progId = shape.getObjectProgId() || "";
                console.log(`${slideNumber} | ${shape.getName()} | ${shape.isObjectLink()} | ${progId}`);
            } else if (java.instanceOf(shape, "com.aspose.slides.GroupShape")) {
                reportObjects(shape.getShapes(), slideNumber);
            }
        }
    }

    console.log("Slide | Shape | IsObjectLink | ObjectProgId");
    const slideCollection = presentation.getSlides();
    for (let index = 0; index < slideCollection.size(); index++) {
        const slide = slideCollection.get_Item(index);
        reportObjects(slide.getShapes(), slide.getSlideNumber());
    }
} finally {
    presentation.dispose();
}
```

## **Συχνές Ερωτήσεις**

**Τι εμφανίζεται όταν εξάγω ένα αντικείμενο OLE σε PDF ή εικόνα;**

Η εξαγωγή εμφανίζει το εικονίδιο ή την εικόνα προεπισκόπησης που είναι ορατή στη διαφάνεια. Για να ελέγξετε την εμφάνισή του, ορίστε μια προσαρμοσμένη προεπισκόπηση πριν την εξαγωγή. Για να συμπεριλάβετε το ενσωματωμένο αρχείο ως συνημμένο PDF, καλέστε το [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/pdfoptions/#setIncludeOleData) με `true`. Αυτή η επιλογή είναι απενεργοποιημένη από προεπιλογή. Δείτε το [Διατήρηση Ενσωματωμένων Αρχείων OLE ως Συνημμένα PDF](/slides/el/nodejs-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Πώς μπορώ να αποτρέψω τυχαίες αλλαγές σε ένα πλαίσιο OLE στο PowerPoint;**

Εφαρμόστε τα [κλειδώματα επιπέδου σχήματος](/slides/el/nodejs-java/applying-protection-to-presentation/) για να περιορίσετε ενέργειες όπως η μετακίνηση ή η αλλαγή μεγέθους του πλαισίου.

**Γιατί ένα συνδεδεμένο αντικείμενο Excel μετακινείται ή αλλάζει μέγεθος όταν ανοίγω την παρουσίαση;**

Το PowerPoint μπορεί να ανανεώσει την προεπισκόπηση χρησιμοποιώντας τις διαστάσεις της περιοχής του συνδεδεμένου φύλλου εργασίας. Για να διατηρηθούν οι διαστάσεις σταθερές, προσαρμόστε το πλαίσιο στην περιοχή ή κλιμακώστε την περιοχή σε ένα σταθερό πλαίσιο και παρέχετε μια αντίστοιχη προεπισκόπηση. Δείτε τη [Λύση για την Αλλαγή Μεγέθους Φύλλου Εργασίας](/slides/el/nodejs-java/working-solution-for-worksheet-resizing/).

**Μπορεί μια παρουσίαση PPTX να αποθηκεύσει σχετική διαδρομή για ένα συνδεδεμένο αντικείμενο OLE;**

Η σχετική διαδρομή είναι διαθέσιμη μόνο στην παλαιότερη μορφή PPT. Για PPTX, χρησιμοποιήστε πλήρη διαδρομή που οι παραλήπτες μπορούν να έχουν πρόσβαση ή ενσωματώστε το αρχείο στην παρουσίαση.