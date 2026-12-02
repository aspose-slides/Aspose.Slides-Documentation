---
title: Διαχείριση Αντικειμένων OLE σε Παρουσιάσεις σε Java
linktitle: Διαχείριση OLE
type: docs
weight: 40
url: /el/java/manage-ole/
keywords:
- αντικείμενο OLE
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
- Java
- Aspose.Slides
description: "Ενσωματώστε αρχεία, συνδέστε βιβλία εργασίας Excel, ενημερώστε τις προεπισκοπήσεις OLE και εξάγετε τα ενσωματωμένα αρχεία από παρουσιάσεις PowerPoint με το Aspose.Slides για Java."
---
## **Εισαγωγή**

Το Object Linking and Embedding (OLE) επιτρέπει σε μια διαφάνεια του PowerPoint να περιέχει ένα αντικείμενο που δημιουργήθηκε σε άλλη εφαρμογή, όπως ένα γράφημα από ένα βιβλίο εργασίας Excel. Ένα ενσωματωμένο αντικείμενο αποθηκεύει τα δεδομένα του στην παρουσίαση. Ένα συνδεδεμένο αντικείμενο αναφέρεται σε ένα εξωτερικό αρχείο.

Το PowerPoint μπορεί να εμφανίσει το αντικείμενο ως εικονίδιο ή να δείξει μια προεπισκόπηση του περιεχομένου του. Διπλό κλικ στο αντικείμενο το ενεργοποιεί για επεξεργασία όταν η σχετική εφαρμογή είναι διαθέσιμη. [Aspose.Slides για Java](https://products.aspose.com/slides/java/) αντιπροσωπεύει τόσο τα ενσωματωμένα όσο και τα συνδεδεμένα αντικείμενα ως ένα [OleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/oleobjectframe/).

## **Προσθήκη Πλαισίων Αντικειμένων OLE σε Διαφάνειες**

Για να ενσωματώσετε ένα βιβλίο εργασίας Excel με γράφημα, περάστε τα bytes του βιβλίου εργασίας και την επέκταση `xlsx` στο [OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/). Η επέκταση προσδιορίζει τον τύπο του αρχείου ώστε το PowerPoint να μπορεί να επιλέξει την σχετική εφαρμογή. Σε αυτό το παράδειγμα, [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) τοποθετεί το βιβλίο εργασίας στην πρώτη διαφάνεια και προσαρμόζει το μέγεθος του πλαισίου ώστε να καλύπτει τη διαφάνεια.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Paths;
import java.awt.geom.Dimension2D;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);
    Dimension2D slideSize = presentation.getSlideSize().getSize();

    byte[] bytes = Files.readAllBytes(Paths.get("book.xlsx"));
    OleEmbeddedDataInfo data = new OleEmbeddedDataInfo(bytes, "xlsx");
    slide.getShapes().addOleObjectFrame(0, 0, (float) slideSize.getWidth(), (float) slideSize.getHeight(), data);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Προσθήκη Συνδεδεμένων Πλαισίων Αντικειμένων OLE**

Η συνδεδεμένη υπερφόρτωση του [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-java.lang.String-java.lang.String-) δέχεται έναν αναγνωριστικό κλάσης OLE και τη διαδρομή στο αρχείο προέλευσης. Εδώ, `Excel.Sheet.12` προσδιορίζει ένα βιβλίο εργασίας Excel. Το παράδειγμα τοποθετεί ένα πλαίσιο 200 × 150 σημείου 20 σημεία από την κορυφή και το αριστερό άκρο της πρώτης διαφάνειας. Το βιβλίο εργασίας πρέπει να παραμένει προσβάσιμο στη διαδρομή που αποθηκεύτηκε για το PowerPoint να το ανοίξει.

```java
import com.aspose.slides.*;
import java.nio.file.Paths;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    String workbookPath = Paths.get("book.xlsx").toAbsolutePath().normalize().toString();
    slide.getShapes().addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", workbookPath);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Πρόσβαση σε Πλαίσια Αντικειμένων OLE**

Χρησιμοποιήστε το [getEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getEmbeddedData--) για να διαβάσετε το αρχείο που αποθηκεύεται σε ένα ενσωματωμένο πλαίσιο OLE. Αυτό το παράδειγμα εξετάζει το πρώτο σχήμα στην πρώτη διαφάνεια και εμφανίζει την επέκταση του αρχείου και το μέγεθος σε bytes όταν τα ενσωματωμένα δεδομένα είναι διαθέσιμα.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (frame.isObjectLink()) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }

    IOleEmbeddedDataInfo data = frame.getEmbeddedData();
    byte[] bytes = data == null ? null : data.getEmbeddedFileData();
    if (bytes == null || bytes.length == 0) {
        System.out.println("The frame contains no embedded file data.");
        return;
    }

    System.out.printf("Embedded file extension: %s, size: %d bytes.%n", data.getEmbeddedFileExtension(), bytes.length);
} finally {
    presentation.dispose();
}
```

### **Πρόσβαση σε Ιδιότητες Συνδεδεμένου Πλαισίου Αντικειμένου OLE**

Για ένα συνδεδεμένο πλαίσιο, το [isObjectLink](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#isObjectLink--) επιστρέφει true και το [getLinkPathLong](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getLinkPathLong--) προσδιορίζει το αρχείο προέλευσης. Το παράδειγμα εμφανίζει τη διαδρομή που αποθηκεύτηκε για το πρώτο σχήμα στην πρώτη διαφάνεια. Μια παρουσίαση PPT μπορεί επίσης να αποθηκεύσει σχετική διαδρομή, την οποία το παράδειγμα διαβάζει με το [getLinkPathRelative](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getLinkPathRelative--) και την εμφανίζει όταν είναι διαθέσιμη.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.ppt");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not a linked OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (!frame.isObjectLink()) {
        System.out.println("The first shape is not a linked OLE object.");
        return;
    }

    System.out.println("Linked file: " + frame.getLinkPathLong());
    String relativePath = frame.getLinkPathRelative();
    if (relativePath != null && !relativePath.isEmpty()) {
        System.out.println("Relative path: " + relativePath);
    }
} finally {
    presentation.dispose();
}
```

## **Αλλαγή Δεδομένων Αντικειμένου OLE**

{{% alert color="info" title="Note" %}}
Αυτό το παράδειγμα χρησιμοποιεί το [Aspose.Cells για Java](https://docs.aspose.com/cells/java/) για να επεξεργαστεί το ενσωματωμένο βιβλίο εργασίας.
{{% /alert %}}

Το παράδειγμα αναμένει ένα ενσωματωμένο βιβλίο εργασίας XLSX στο πρώτο σχήμα της πρώτης διαφάνειας. Ανοίγει το βιβλίο εργασίας από τη μνήμη, γράφει μια ετικέτα και τρεις τιμές στα κελιά E1:E4 του πρώτου φύλλου και αποθηκεύει το βιβλίο πίσω στη μνήμη σε μορφή XLSX. Το [setEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) αντικαθιστά τα δεδομένα που αποθηκεύονται στο πλαίσιο ώστε τα επεξεργασμένα κελιά να είναι διαθέσιμα όταν το ενσωματωμένο βιβλίο εργασίας ανοίξει.

```java
import com.aspose.slides.*;
import com.aspose.cells.Cells;
import com.aspose.cells.Workbook;
import java.io.ByteArrayInputStream;
import java.io.ByteArrayOutputStream;
import com.aspose.cells.FileFormatType;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (frame.isObjectLink()) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }

    IOleEmbeddedDataInfo data = frame.getEmbeddedData();
    byte[] bytes = data == null ? null : data.getEmbeddedFileData();
    if (bytes == null || bytes.length == 0) {
        System.out.println("The frame contains no embedded file data.");
        return;
    }

    String extension = data.getEmbeddedFileExtension();
    if (!"xlsx".equalsIgnoreCase(extension) && !".xlsx".equalsIgnoreCase(extension)) {
        System.out.println("The embedded file is not an XLSX workbook.");
        return;
    }

    ByteArrayInputStream input = new ByteArrayInputStream(bytes);
    Workbook workbook = new Workbook(input);
    try {
        Cells cells = workbook.getWorksheets().get(0).getCells();
        cells.get("E1").putValue("E");
        cells.get("E2").putValue(12);
        cells.get("E3").putValue(14);
        cells.get("E4").putValue(15);

        ByteArrayOutputStream output = new ByteArrayOutputStream();
        workbook.save(output, FileFormatType.XLSX);
        byte[] updatedBytes = output.toByteArray();
        OleEmbeddedDataInfo updatedData = new OleEmbeddedDataInfo(updatedBytes, "xlsx");
        frame.setEmbeddedData(updatedData);
    } finally {
        workbook.dispose();
    }

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Ενσωμάτωση Άλλων Τύπων Αρχείων σε Διαφάνειες**

Μπορείτε επίσης να ενσωματώσετε έγγραφα HTML, PDF και αρχεία ZIP. Αυτό το παράδειγμα χρησιμοποιεί το [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) για να τοποθετήσει ένα έγγραφο HTML και ένα αρχείο ZIP σε ξεχωριστά πλαίσια στην πρώτη διαφάνεια. Καλώντας το [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) με `true` εμφανίζει κάθε αρχείο ως εικονίδιο που ο αναγνώστης μπορεί να κάνει διπλό κλικ για να το ανοίξει στην σχετική εφαρμογή.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Paths;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    byte[] htmlBytes = Files.readAllBytes(Paths.get("sample.html"));
    OleEmbeddedDataInfo htmlData = new OleEmbeddedDataInfo(htmlBytes, "html");
    IOleObjectFrame htmlFrame = slide.getShapes().addOleObjectFrame(150, 120, 50, 50, htmlData);
    htmlFrame.setObjectIcon(true);

    byte[] zipBytes = Files.readAllBytes(Paths.get("sample.zip"));
    OleEmbeddedDataInfo zipData = new OleEmbeddedDataInfo(zipBytes, "zip");
    IOleObjectFrame zipFrame = slide.getShapes().addOleObjectFrame(150, 220, 50, 50, zipData);
    zipFrame.setObjectIcon(true);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Ορισμός Τύπων Αρχείων για Ενσωματωμένα Αντικείμενα**

Η επέκταση στο [OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/) περιγράφει τη μορφή των παρεχόμενων bytes. Εάν το πρώτο σχήμα στην πρώτη διαφάνεια περιέχει ήδη ένα αρχείο ZIP με λανθασμένη επέκταση, χρησιμοποιήστε το [setEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) για να διορθώσετε τον τύπο του. Το παράδειγμα εμφανίζει την τρέχουσα επέκταση και αποθηκεύει τα ίδια bytes του αρχείου με την επέκταση `zip`.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (frame.isObjectLink()) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }

    IOleEmbeddedDataInfo data = frame.getEmbeddedData();
    byte[] bytes = data == null ? null : data.getEmbeddedFileData();
    if (bytes == null || bytes.length == 0) {
        System.out.println("The frame contains no embedded file data.");
        return;
    }

    System.out.println("Current embedded file extension: " + data.getEmbeddedFileExtension());
    OleEmbeddedDataInfo archiveData = new OleEmbeddedDataInfo(bytes, "zip");
    frame.setEmbeddedData(archiveData);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Ορισμός Εικονιδίων και Τίτλων για Ενσωματωμένα Αντικείμενα**

Για να προσαρμόσετε το εικονίδιο ενός ενσωματωμένου αντικειμένου, εκχωρήστε μια εικόνα από τη συλλογή εικόνων της παρουσίασης μέσω της μορφής εικόνας που επιστρέφει το [getSubstitutePictureFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getSubstitutePictureFormat--) και ορίστε τον υπότιτλο με το [setSubstitutePictureTitle](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setSubstitutePictureTitle-java.lang.String-). Το παράδειγμα χρησιμοποιεί μια εικόνα PNG για το πρώτο σχήμα στην πρώτη διαφάνεια και καλεί το [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) με `true` για να εμφανίσει το εικονίδιο και τον τίτλο.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Paths;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (frame.isObjectLink()) {
        System.out.println("The first shape is not an embedded OLE object.");
        return;
    }

    byte[] imageBytes = Files.readAllBytes(Paths.get("image.png"));
    IPPImage iconImage = presentation.getImages().addImage(imageBytes);
    frame.setObjectIcon(true);
    frame.getSubstitutePictureFormat().getPicture().setImage(iconImage);
    frame.setSubstitutePictureTitle("Embedded workbook");

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Αποτροπή Αλλαγής Μεγέθους και Θέσης Πλαισίου Αντικειμένου OLE**

Όταν το PowerPoint ανανεώνει την προεπισκόπηση ενός συνδεδεμένου αντικειμένου, το πλαίσιο μπορεί να μετακινηθεί ή να αλλάξει μέγεθος. Καλέστε το [setUpdateAutomatic](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setUpdateAutomatic-boolean-) με `false` για να ζητήσετε χειροκίνητες ενημερώσεις για αυτό το σύνδεσμο. Το παράδειγμα εφαρμόζει αυτή τη ρύθμιση στο πρώτο σχήμα στην πρώτη διαφάνεια όταν αυτό είναι ένα συνδεδεμένο πλαίσιο OLE.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    if (shapes.size() == 0 || !(shapes.get_Item(0) instanceof IOleObjectFrame)) {
        System.out.println("The first shape is not a linked OLE object.");
        return;
    }
    IOleObjectFrame frame = (IOleObjectFrame) shapes.get_Item(0);
    if (!frame.isObjectLink()) {
        System.out.println("The first shape is not a linked OLE object.");
        return;
    }

    frame.setUpdateAutomatic(false);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Εξαγωγή Ενσωματωμένων Αρχείων**

Διαβάστε το [getEmbeddedFileData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileData--) για να εξάγετε τα αρχικά bytes και το [getEmbeddedFileExtension](https://reference.aspose.com/slides/java/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileExtension--) για να ονομάσετε το αρχείο εξόδου. Αυτό το παράδειγμα σαρώει τα σχήματα του ανώτατου επιπέδου στην πρώτη διαφάνεια, παραλείπτει τα συνδεδεμένα αντικείμενα και γράφει κάθε ενσωματωμένο αρχείο στον τρέχοντα φάκελο. Ο δείκτης σχήματος διακρίνει αρχεία με την ίδια επέκταση.

```java
import com.aspose.slides.*;
import java.nio.file.Files;
import java.nio.file.Paths;

Presentation presentation = new Presentation("sample.pptx");
try {
    IShapeCollection shapes = presentation.getSlides().get_Item(0).getShapes();

    int extracted = 0;
    for (int index = 0; index < shapes.size(); index++) {
        IShape shape = shapes.get_Item(index);
        if (!(shape instanceof IOleObjectFrame)) {
            continue;
        }
        IOleObjectFrame frame = (IOleObjectFrame) shape;
        if (frame.isObjectLink()) {
            continue;
        }

        IOleEmbeddedDataInfo data = frame.getEmbeddedData();
        byte[] bytes = data == null ? null : data.getEmbeddedFileData();
        if (bytes == null || bytes.length == 0) {
            System.out.printf("Shape %d contains no embedded file data.%n", index);
            continue;
        }

        String extension = data.getEmbeddedFileExtension();
        String suffix = extension == null ? "" : extension.replaceFirst("^\\.+", "");
        String fileName = "OLE_object_" + index + (suffix.isEmpty() ? "" : "." + suffix);
        Files.write(Paths.get(fileName), bytes);
        extracted++;
    }

    System.out.printf("Extracted %d embedded files.%n", extracted);
} finally {
    presentation.dispose();
}
```

## **Απαρίθμηση Ενσωματωμένων και Συνδεδεμένων Αντικειμένων OLE**

Η μέθοδος [getObjectProgId](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getObjectProgId--) προσδιορίζει τον τύπο του αντικειμένου OLE που σχετίζεται με μια εφαρμογή. Για παράδειγμα, `Word.Document.12` προσδιορίζει ένα έγγραφο Word. Η επέκταση του ενσωματωμένου αρχείου είναι μια ξεχωριστή τιμή. Το ProgID από μόνο του δεν μπορεί να επιβεβαιώσει τη μορφή ή την εγκυρότητα των αποθηκευμένων δεδομένων.

Το παράδειγμα σαρώει κάθε διαφάνεια στο `sample.pptx` και ακολουθεί το [IGroupShape.getShapes](https://reference.aspose.com/slides/java/com.aspose.slides/igroupshape/#getShapes--) στα εσωτερικά ομάδες. Για κάθε [IOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/), εμφανίζει τον αριθμό της διαφάνειας, το [shape name](https://reference.aspose.com/slides/java/com.aspose.slides/ishape/#getName--), το [isObjectLink](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#isObjectLink--), και το αρχικό ProgID. Ένα άγνωστο ProgID εμφανίζεται όπως είναι αποθηκευμένο. Ένα κενό ProgID αφήνει κενό το τελευταίο πεδίο. Το παράδειγμα διαβάζει μόνο μεταδεδομένα, χωρίς εξαγωγή, άνοιγμα ή ενεργοποίηση του περιεχομένου OLE.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("sample.pptx");
try {
    class ObjectReporter {
        void reportObjects(IShapeCollection shapes, int slideNumber) {
            for (IShape shape : shapes) {
                if (shape instanceof IOleObjectFrame) {
                    IOleObjectFrame frame = (IOleObjectFrame) shape;
                    String progId = frame.getObjectProgId();
                    System.out.printf("%d | %s | %b | %s%n", slideNumber, shape.getName(), frame.isObjectLink(), progId == null ? "" : progId);
                } else if (shape instanceof IGroupShape) {
                    IGroupShape group = (IGroupShape) shape;
                    reportObjects(group.getShapes(), slideNumber);
                }
            }
        }
    }

    System.out.println("Slide | Shape | IsObjectLink | ObjectProgId");
    ObjectReporter reporter = new ObjectReporter();
    for (ISlide slide : presentation.getSlides()) {
        reporter.reportObjects(slide.getShapes(), slide.getSlideNumber());
    }
} finally {
    presentation.dispose();
}
```

## **Συχνές Ερωτήσεις**

**Τι εμφανίζεται όταν εξάγω ένα αντικείμενο OLE σε PDF ή εικόνα;**

Η εξαγωγή εμφανίζει το εικονίδιο ή την προεπισκόπηση που είναι ορατή στη διαφάνεια. Για να ελέγξετε την εμφάνιση, ορίστε μια προσαρμοσμένη προεπισκόπηση πριν την εξαγωγή. Για να συμπεριλάβετε το ενσωματωμένο αρχείο ως συνημμένο PDF, καλέστε το [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/java/com.aspose.slides/pdfoptions/#setIncludeOleData-boolean-) με `true`. Αυτή η επιλογή είναι απενεργοποιημένη από προεπιλογή. Δείτε το [Διατήρηση Ενσωματωμένων Αρχείων OLE ως Συνημμένα PDF](/slides/el/java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Πώς μπορώ να αποτρέψω τυχαίες αλλαγές σε ένα πλαίσιο OLE στο PowerPoint;**

Εφαρμόστε τα [shape-level locks](/slides/el/java/applying-protection-to-presentation/) για να περιορίσετε ενέργειες όπως η μετακίνηση ή η αλλαγή μεγέθους του πλαισίου.

**Γιατί ένα συνδεδεμένο αντικείμενο Excel μετακινείται ή αλλάζει μέγεθος όταν ανοίγω την παρουσίαση;**

Το PowerPoint μπορεί να ανανεώσει την προεπισκόπηση χρησιμοποιώντας τις διαστάσεις της περιοχής του συνδεδεμένου φύλλου εργασίας. Για να διατηρηθούν οι διαστάσεις σταθερές, προσαρμόστε το πλαίσιο στην περιοχή ή κλιμακώστε την περιοχή σε ένα σταθερό πλαίσιο και παρέχετε μια αντίστοιχη προεπισκόπηση. Δείτε τη [Λύση Λειτουργίας για την Αλλαγή Μεγέθους Φύλλου Εργασίας](/slides/el/java/working-solution-for-worksheet-resizing/).

**Μπορεί μια παρουσίαση PPTX να αποθηκεύσει σχετική διαδρομή για ένα συνδεδεμένο αντικείμενο OLE;**

Η σχετική διαδρομή είναι διαθέσιμη μόνο στην παλαιότερη μορφή PPT. Για PPTX, χρησιμοποιήστε πλήρη διαδρομή που οι παραλήπτες μπορούν να έχουν πρόσβαση ή ενσωματώστε το αρχείο στην παρουσίαση.