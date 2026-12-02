---
title: Διαχείριση αντικειμένων OLE σε παρουσιάσεις με Python
linktitle: Διαχείριση OLE
type: docs
weight: 40
url: /el/python-java/manage-ole/
keywords:
- αντικείμενο OLE
- Σύνδεση & Ενσωμάτωση Αντικειμένων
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
- Python
- Java
- Aspose.Slides
description: "Ενσωματώστε αρχεία, συνδέστε βιβλία εργασίας Excel, ενημερώστε τις προεπισκοπήσεις OLE και εξάγετε ενσωματωμένα αρχεία από παρουσιάσεις PowerPoint με Aspose.Slides για Python μέσω Java."
---
## **Εισαγωγή**

Η Σύνδεση και Ενσωμάτωση Αντικειμένων (OLE) επιτρέπει σε μια διαφάνεια του PowerPoint να περιέχει ένα αντικείμενο που δημιουργήθηκε σε άλλη εφαρμογή, όπως ένα γράφημα από ένα βιβλίο εργασίας του Excel. Ένα ενσωματωμένο αντικείμενο αποθηκεύει τα δεδομένα του στην παρουσίαση. Ένα συνδεδεμένο αντικείμενο αναφέρεται σε εξωτερικό αρχείο.

Το PowerPoint μπορεί να εμφανίσει το αντικείμενο ως εικονίδιο ή να δείξει μια προεπισκόπηση του περιεχομένου του. Διπλό κλικ στο αντικείμενο το ενεργοποιεί για επεξεργασία όταν η συσχετισμένη εφαρμογή είναι διαθέσιμη. [Aspose.Slides for Python via Java](https://products.aspose.com/slides/python-java/) αντιπροσωπεύει τόσο τα ενσωματωμένα όσο και τα συνδεδεμένα αντικείμενα ως [OleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/).

## **Προσθήκη Πλαισίων OLE Αντικειμένων σε Διαφάνειες**

Για να ενσωματώσετε ένα βιβλίο εργασίας Excel με γράφημα, περάστε τα byte του βιβλίου εργασίας και την επέκταση `xlsx` στο [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/). Η επέκταση ταυτοποιεί τον τύπο του αρχείου ώστε το PowerPoint να μπορεί να επιλέξει την σχετική εφαρμογή. Σε αυτό το παράδειγμα, το [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) τοποθετεί το βιβλίο εργασίας στην πρώτη διαφάνεια και προσαρμόζει το μέγεθος του πλαισίου ώστε να καλύπτει τη διαφάνεια.

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleEmbeddedDataInfo, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)
    slide_size = presentation.getSlideSize().getSize()

    file_data = Path("book.xlsx").read_bytes()
    file_data = jpype.JArray(jpype.JByte)(file_data)
    data_info = OleEmbeddedDataInfo(file_data, "xlsx")
    frame_width = jpype.JFloat(slide_size.getWidth())
    frame_height = jpype.JFloat(slide_size.getHeight())
    slide.getShapes().addOleObjectFrame(0, 0, frame_width, frame_height, data_info)

    presentation.save("output.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

### **Προσθήκη Συνδεδεμένων Πλαισίων OLE Αντικειμένων**

Η συνδεδεμένη υπερφόρτωση του [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) δέχεται έναν αναγνωριστικό κλάσης OLE και τη διαδρομή προς το αρχείο προέλευσης. Εδώ, το `Excel.Sheet.12` προσδιορίζει ένα βιβλίο εργασίας Excel. Το παράδειγμα τοποθετεί ένα πλαίσιο 200 × 150 πόντων 20 πόντους από τις άνω και αριστερές άκρες της πρώτης διαφάνειας. Το βιβλίο εργασίας πρέπει να παραμένει προσβάσιμο στη αποθηκευμένη διαδρομή για να το ανοίξει το PowerPoint.

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    workbook_path = str(Path("book.xlsx").resolve())
    slide.getShapes().addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", workbook_path)

    presentation.save("output.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **Πρόσβαση σε Πλαίσια OLE Αντικειμένων**

Χρησιμοποιήστε το [getEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getEmbeddedData) για να διαβάσετε το αρχείο που είναι αποθηκευμένο σε ένα ενσωματωμένο πλαίσιο OLE. Αυτό το παράδειγμα εξετάζει το πρώτο σχήμα στην πρώτη διαφάνεια και εκτυπώνει την επέκταση του αρχείου και τον αριθμό byte όταν τα ενσωματωμένα δεδομένα είναι διαθέσιμα.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation


def describe_embedded_file(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
        print("The first shape is not an embedded OLE object.")
        return

    data = frame.getEmbeddedData()
    file_data = data.getEmbeddedFileData() if data is not None else None
    if file_data is None or len(file_data) == 0:
        print("The frame contains no embedded file data.")
        return

    print(f"Embedded file extension: {data.getEmbeddedFileExtension()}, size: {len(file_data)} bytes.")


presentation = Presentation("sample.pptx")
try:
    describe_embedded_file(presentation)
finally:
    presentation.dispose()
```

### **Πρόσβαση σε Ιδιότητες Συνδεδεμένου Πλαισίου OLE Αντικειμένου**

Για ένα συνδεδεμένο πλαίσιο, το [isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink) επιστρέφει true και το [getLinkPathLong](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathLong) προσδιορίζει το αρχείο προέλευσης. Το παράδειγμα εκτυπώνει την αποθηκευμένη διαδρομή για το πρώτο σχήμα στην πρώτη διαφάνεια. Μια παρουσίαση PPT μπορεί επίσης να αποθηκεύει σχετική διαδρομή, την οποία το παράδειγμα διαβάζει με το [getLinkPathRelative](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getLinkPathRelative) και την εκτυπώνει όταν είναι διαθέσιμη.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation


def print_link_paths(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or not frame.isObjectLink():
        print("The first shape is not a linked OLE object.")
        return

    print(f"Linked file: {frame.getLinkPathLong()}")
    relative_path = frame.getLinkPathRelative()
    if relative_path:
        print(f"Relative path: {relative_path}")


presentation = Presentation("sample.ppt")
try:
    print_link_paths(presentation)
finally:
    presentation.dispose()
```

## **Αλλαγή Δεδομένων OLE Αντικειμένου**

{{% alert color="info" title="Note" %}}
Αυτό το παράδειγμα χρησιμοποιεί [Aspose.Cells for Python via Java](https://docs.aspose.com/cells/python-java/) για να επεξεργαστεί το ενσωματωμένο βιβλίο εργασίας.
{{% /alert %}}

Το παράδειγμα αναμένει ένα ενσωματωμένο βιβλίο εργασίας XLSX στο πρώτο σχήμα της πρώτης διαφάνειας. Ανοίγει το βιβλίο εργασίας από τη μνήμη, γράφει μια ετικέτα και τρεις τιμές στα κελιά E1:E4 του πρώτου φύλλου, και αποθηκεύει το βιβλίο εργασίας ξανά στη μνήμη σε μορφή XLSX. Το [setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData) αντικαθιστά τα δεδομένα που είναι αποθηκευμένα στο πλαίσιο ώστε τα επεξεργασμένα κελιά να είναι διαθέσιμα όταν ανοίγει το ενσωματωμένο βιβλίο εργασίας.

```python
import jpype
import asposeslides
import asposecells

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleEmbeddedDataInfo, OleObjectFrame, Presentation, SaveFormat
from asposecells.api import Workbook
from asposecells.api import SaveFormat as CellsSaveFormat
from java.io import ByteArrayInputStream, ByteArrayOutputStream


def update_workbook(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
        print("The first shape is not an embedded OLE object.")
        return

    data = frame.getEmbeddedData()
    file_data = data.getEmbeddedFileData() if data is not None else None
    if file_data is None or len(file_data) == 0:
        print("The frame contains no embedded file data.")
        return

    extension = data.getEmbeddedFileExtension()
    if str(extension).lower() not in ("xlsx", ".xlsx"):
        print("The embedded file is not an XLSX workbook.")
        return

    input_stream = ByteArrayInputStream(file_data)
    workbook = Workbook(input_stream)
    try:
        cells = workbook.getWorksheets().get(0).getCells()
        cells.get("E1").putValue("E")
        cells.get("E2").putValue(jpype.JInt(12))
        cells.get("E3").putValue(jpype.JInt(14))
        cells.get("E4").putValue(jpype.JInt(15))

        output_stream = ByteArrayOutputStream()
        workbook.save(output_stream, CellsSaveFormat.XLSX)
        updated_bytes = output_stream.toByteArray()
        updated_data = OleEmbeddedDataInfo(updated_bytes, "xlsx")
        frame.setEmbeddedData(updated_data)
    finally:
        workbook.dispose()

    presentation.save("output.pptx", SaveFormat.Pptx)


presentation = Presentation("sample.pptx")
try:
    update_workbook(presentation)
finally:
    presentation.dispose()
```

## **Ενσωμάτωση Άλλων Τύπων Αρχείων σε Διαφάνειες**

Μπορείτε επίσης να ενσωματώσετε έγγραφα HTML, PDF και αρχεία ZIP. Αυτό το παράδειγμα χρησιμοποιεί το [addOleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/shapecollection/#addOleObjectFrame) για να τοποθετήσει ένα έγγραφο HTML και ένα αρχείο ZIP σε ξεχωριστά πλαίσια στην πρώτη διαφάνεια. Η κλήση του [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon) με `True` εμφανίζει κάθε αρχείο ως εικονίδιο που ο αναγνώστης μπορεί να διπλοκλικάρει για να το ανοίξει σε μια σχετική εφαρμογή.

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleEmbeddedDataInfo, Presentation, SaveFormat

presentation = Presentation()
try:
    slide = presentation.getSlides().get_Item(0)

    html_data = Path("sample.html").read_bytes()
    html_data = jpype.JArray(jpype.JByte)(html_data)
    html_data_info = OleEmbeddedDataInfo(html_data, "html")
    html_frame = slide.getShapes().addOleObjectFrame(150, 120, 50, 50, html_data_info)
    html_frame.setObjectIcon(True)

    zip_data = Path("sample.zip").read_bytes()
    zip_data = jpype.JArray(jpype.JByte)(zip_data)
    zip_data_info = OleEmbeddedDataInfo(zip_data, "zip")
    zip_frame = slide.getShapes().addOleObjectFrame(150, 220, 50, 50, zip_data_info)
    zip_frame.setObjectIcon(True)

    presentation.save("output.pptx", SaveFormat.Pptx)
finally:
    presentation.dispose()
```

## **Ορισμός Τύπων Αρχείων για Ενσωματωμένα Αντικείμενα**

Η επέκταση στο [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/) περιγράφει τη μορφή των παρεχόμενων byte. Εάν το πρώτο σχήμα στην πρώτη διαφάνεια περιέχει ήδη ένα αρχείο ZIP με λανθασμένη επέκταση, χρησιμοποιήστε το [setEmbeddedData](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setEmbeddedData) για να διορθώσετε τον τύπο του. Το παράδειγμα εκτυπώνει την τρέχουσα επέκταση και αποθηκεύει τα ίδια byte του αρχείου με την επέκταση `zip`.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleEmbeddedDataInfo, OleObjectFrame, Presentation, SaveFormat


def correct_archive_extension(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
        print("The first shape is not an embedded OLE object.")
        return

    data = frame.getEmbeddedData()
    file_data = data.getEmbeddedFileData() if data is not None else None
    if file_data is None or len(file_data) == 0:
        print("The frame contains no embedded file data.")
        return

    print(f"Current embedded file extension: {data.getEmbeddedFileExtension()}")
    archive_data = OleEmbeddedDataInfo(file_data, "zip")
    frame.setEmbeddedData(archive_data)

    presentation.save("output.pptx", SaveFormat.Pptx)


presentation = Presentation("sample.pptx")
try:
    correct_archive_extension(presentation)
finally:
    presentation.dispose()
```

## **Ορισμός Εικόνων Εικονιδίων και Τίτλων για Ενσωματωμένα Αντικείμενα**

Για να προσαρμόσετε το εικονίδιο για ένα ενσωματωμένο αντικείμενο, εκχωρήστε μια εικόνα από τη συλλογή εικόνων της παρουσίασης μέσω του μορφότυπου εικόνας που επιστρέφει το [getSubstitutePictureFormat](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat), και ορίστε τη λεζάντα με το [setSubstitutePictureTitle](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle). Το παράδειγμα χρησιμοποιεί μια εικόνα PNG για το πρώτο σχήμα στην πρώτη διαφάνεια και καλεί το [setObjectIcon](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setObjectIcon) με `True` για να εμφανίσει το εικονίδιο και τη λεζάντα.

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation, SaveFormat


def set_workbook_icon(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
        print("The first shape is not an embedded OLE object.")
        return

    image_data = Path("image.png").read_bytes()
    image_bytes = jpype.JArray(jpype.JByte)(image_data)
    icon_image = presentation.getImages().addImage(image_bytes)
    frame.setObjectIcon(True)
    frame.getSubstitutePictureFormat().getPicture().setImage(icon_image)
    frame.setSubstitutePictureTitle("Embedded workbook")

    presentation.save("output.pptx", SaveFormat.Pptx)


presentation = Presentation("sample.pptx")
try:
    set_workbook_icon(presentation)
finally:
    presentation.dispose()
```

## **Αποτροπή Αλλαγής Μεγέθους και Θέσης Πλαισίου OLE Αντικειμένου**

Όταν το PowerPoint ανανεώνει την προεπισκόπηση ενός συνδεδεμένου αντικειμένου, το πλαίσιο μπορεί να μετακινηθεί ή να αλλάξει μέγεθος. Καλέστε το [setUpdateAutomatic](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) με `False` για να ζητήσετε χειροκίνητες ενημερώσεις για αυτό το σύνδεσμο. Το παράδειγμα εφαρμόζει αυτή τη ρύθμιση στο πρώτο σχήμα στην πρώτη διαφάνεια όταν πρόκειται για ένα συνδεδεμένο πλαίσιο OLE.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation, SaveFormat


def set_manual_updates(presentation):
    shapes = presentation.getSlides().get_Item(0).getShapes()
    frame = shapes.get_Item(0) if shapes.size() else None

    if not isinstance(frame, OleObjectFrame) or not frame.isObjectLink():
        print("The first shape is not a linked OLE object.")
        return

    frame.setUpdateAutomatic(False)

    presentation.save("output.pptx", SaveFormat.Pptx)


presentation = Presentation("sample.pptx")
try:
    set_manual_updates(presentation)
finally:
    presentation.dispose()
```

## **Εξαγωγή Ενσωματωμένων Αρχείων**

Αναγνώστε το [getEmbeddedFileData](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) για να εξάγετε τα αρχικά byte και το [getEmbeddedFileExtension](https://reference.aspose.com/slides/python-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) για να ονομάσετε το αρχείο εξόδου. Αυτό το παράδειγμα σαρώει τα σχήματα πρώτου επιπέδου στην πρώτη διαφάνεια, παραλείπει τα συνδεδεμένα αντικείμενα και γράφει κάθε ενσωματωμένο αρχείο στον τρέχοντα φάκελο. Ο δείκτης σχήματος διακρίνει τα αρχεία με την ίδια επέκταση.

```python
from pathlib import Path

import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import OleObjectFrame, Presentation

presentation = Presentation("sample.pptx")
try:
    shapes = presentation.getSlides().get_Item(0).getShapes()

    extracted = 0
    for index in range(shapes.size()):
        frame = shapes.get_Item(index)
        if not isinstance(frame, OleObjectFrame) or frame.isObjectLink():
            continue

        data = frame.getEmbeddedData()
        file_data = data.getEmbeddedFileData() if data is not None else None
        if file_data is None or len(file_data) == 0:
            print(f"Shape {index} contains no embedded file data.")
            continue

        extension = data.getEmbeddedFileExtension()
        suffix = str(extension or "").lstrip(".")
        file_name = f"OLE_object_{index}" + (f".{suffix}" if suffix else "")
        Path(file_name).write_bytes(bytes(file_data))
        extracted += 1

    print(f"Extracted {extracted} embedded files.")
finally:
    presentation.dispose()
```

## **Καταγραφή Ενσωματωμένων και Συνδεδεμένων OLE Αντικειμένων**

Η μέθοδος [getObjectProgId](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#getObjectProgId) προσδιορίζει τον τύπο OLE αντικειμένου που είναι συνδεδεμένος με μια εφαρμογή. Για παράδειγμα, το `Word.Document.12` προσδιορίζει ένα έγγραφο Word. Η επέκταση του ενσωματωμένου αρχείου είναι ξεχωριστή τιμή. Η μόνη ProgID δεν μπορεί να επιβεβαιώσει τη μορφή ή την εγκυρότητα των αποθηκευμένων δεδομένων.

Το παράδειγμα σαρώει κάθε διαφάνεια στο `sample.pptx` και ακολουθεί το [GroupShape.getShapes](https://reference.aspose.com/slides/python-java/aspose.slides/groupshape/#getShapes) σε ένθετες ομάδες. Για κάθε [OleObjectFrame](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/), εκτυπώνει τον αριθμό της διαφάνειας, το [shape name](https://reference.aspose.com/slides/python-java/aspose.slides/shape/#getName), το [isObjectLink](https://reference.aspose.com/slides/python-java/aspose.slides/oleobjectframe/#isObjectLink), και το αρχικό ProgID. Ένα άγνωστο ProgID εμφανίζεται όπως είναι αποθηκευμένο. Ένα κενό ProgID αφήνει κενή την τελευταία στήλη. Το παράδειγμα διαβάζει μόνο μεταδεδομένα, χωρίς εξαγωγή, άνοιγμα ή ενεργοποίηση του περιεχομένου OLE.

```python
import jpype
import asposeslides

if not jpype.isJVMStarted():
    jpype.startJVM()

from asposeslides.api import GroupShape, OleObjectFrame, Presentation


def report_objects(shapes, slide_number):
    for shape in shapes:
        if isinstance(shape, OleObjectFrame):
            prog_id = shape.getObjectProgId()
            print(f"{slide_number} | {shape.getName()} | {shape.isObjectLink()} | {prog_id or ''}")
        elif isinstance(shape, GroupShape):
            report_objects(shape.getShapes(), slide_number)


presentation = Presentation("sample.pptx")
try:
    print("Slide | Shape | IsObjectLink | ObjectProgId")
    for slide in presentation.getSlides():
        report_objects(slide.getShapes(), slide.getSlideNumber())
finally:
    presentation.dispose()
```

## **Συχνές Ερωτήσεις**

**Τι εμφανίζεται όταν εξάγω ένα OLE αντικείμενο σε PDF ή σε εικόνα;**

Η εξαγωγή εμφανίζει το εικονίδιο ή την εικόνα προεπισκόπησης που είναι ορατή στη διαφάνεια. Για να ελέγξετε την εμφάνισή του, ορίστε μια προσαρμοσμένη προεπισκόπηση πριν από την εξαγωγή. Για να συμπεριλάβετε το ενσωματωμένο αρχείο ως συνημμένο PDF, καλέστε το [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/python-java/aspose.slides/pdfoptions/#setIncludeOleData) με `True`. Αυτή η επιλογή είναι απενεργοποιημένη από προεπιλογή. Δείτε το [Διατήρηση Ενσωματωμένων Αρχείων OLE ως Συνημμένα PDF](/slides/el/python-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Πώς μπορώ να αποτρέψω ακούσιες αλλαγές σε ένα πλαίσιο OLE στο PowerPoint;**

Εφαρμόστε τα [shape-level locks](/slides/el/python-java/applying-protection-to-presentation/) για να περιορίσετε ενέργειες όπως η μετακίνηση ή η αλλαγή μεγέθους του πλαισίου.

**Γιατί ένα συνδεδεμένο αντικείμενο Excel μετακινείται ή αλλάζει μέγεθος όταν ανοίγω την παρουσίαση;**

Το PowerPoint μπορεί να ανανεώσει την προεπισκόπηση χρησιμοποιώντας τις διαστάσεις του συνδεδεμένου εύρους φύλλου εργασίας. Για να διατηρηθούν οι διαστάσεις σταθερές, προσαρμόστε το πλαίσιο στο εύρος ή κλιμακώστε το εύρος σε σταθερό πλαίσιο και παρέχετε μια αντιστοιχη προεπισκόπηση. Δείτε τη [Λύση Εργασίας για Αλλαγή Μεγέθους Φύλλου Εργασίας](/slides/el/python-java/working-solution-for-worksheet-resizing/).

**Μπορεί μια παρουσίαση PPTX να αποθηκεύσει σχετική διαδρομή για ένα συνδεδεμένο αντικείμενο OLE;**

Η σχετική διαδρομή είναι διαθέσιμη μόνο στην παλαιότερη μορφή PPT. Για PPTX, χρησιμοποιήστε πλήρη διαδρομή που οι παραλήπτες μπορούν να έχουν πρόσβαση ή ενσωματώστε το αρχείο στην παρουσίαση.