---
title: Διαχείριση αντικειμένων OLE σε παρουσιάσεις χρησιμοποιώντας Python
linktitle: Διαχείριση OLE
type: docs
weight: 40
url: /el/python-net/manage-ole/
keywords:
- αντικείμενο OLE
- Σύνδεση & ενσωμάτωση αντικειμένων
- προσθήκη OLE
- ενσωμάτωση OLE
- πρόσθεση αντικειμένου
- ενσωμάτωση αντικειμένου
- πρόσθεση αρχείου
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
- Aspose.Slides
description: "Ενσωματώστε αρχεία, συνδέστε βιβλία εργασίας Excel, ενημερώστε τις προεπισκοπήσεις OLE και εξάγετε ενσωματωμένα αρχεία από παρουσιάσεις PowerPoint με το Aspose.Slides για Python μέσω .NET."
---
## **Εισαγωγή**

Το Object Linking and Embedding (OLE) επιτρέπει σε μια διαφάνεια του PowerPoint να περιέχει ένα αντικείμενο που δημιουργήθηκε σε άλλη εφαρμογή, όπως ένα γράφημα από ένα βιβλίο εργασίας του Excel. Ένα ενσωματωμένο αντικείμενο αποθηκεύει τα δεδομένα του στην παρουσίαση. Ένα συνδεδεμένο αντικείμενο αναφέρεται σε ένα εξωτερικό αρχείο.

Το PowerPoint μπορεί να εμφανίσει το αντικείμενο ως εικονίδιο ή να δείξει μια προεπισκόπηση των περιεχομένων του. Κάνοντας διπλό κλικ στο αντικείμενο το ενεργοποιεί για επεξεργασία όταν η σχετική εφαρμογή είναι διαθέσιμη. [Aspose.Slides for Python via .NET](https://products.aspose.com/slides/python-net/) παρουσιάζει τόσο τα ενσωματωμένα όσο και τα συνδεδεμένα αντικείμενα ως ένα [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/).

## **Προσθήκη Πλαισίων OLE Αντικειμένων στις Διαφάνειες**

Για να ενσωματώσετε ένα βιβλίο εργασίας του Excel με ένα γράφημα, περάστε τα byte του βιβλίου εργασίας και την επέκταση `xlsx` στην [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/). Η επέκταση καθορίζει τον τύπο του αρχείου ώστε το PowerPoint να μπορεί να επιλέξει τη σχετική εφαρμογή. Σε αυτό το παράδειγμα, η [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) τοποθετεί το βιβλίο εργασίας στην πρώτη διαφάνεια και ορίζει το μέγεθος του πλαισίου ώστε να καλύπτει τη διαφάνεια.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]
    slide_size = presentation.slide_size.size

    file_bytes = Path("book.xlsx").read_bytes()
    data = slides.dom.ole.OleEmbeddedDataInfo(file_bytes, "xlsx")
    slide.shapes.add_ole_object_frame(0, 0, slide_size.width, slide_size.height, data)

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

### **Προσθήκη Συνδεδεμένων Πλαισίων OLE Αντικειμένων**

Η συνδεδεμένη υπερφόρτωση της [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) παίρνει ένα αναγνωριστικό κλάσης OLE και τη διαδρομή προς το αρχείο προέλευσης. Εδώ, το `Excel.Sheet.12` εντοπίζει ένα βιβλίο εργασίας του Excel. Το παράδειγμα τοποθετεί ένα πλαίσιο 200 × 150 σημεία 20 σημεία από την επάνω και αριστερή άκρη της πρώτης διαφάνειας. Το βιβλίο εργασίας πρέπει να παραμένει προσβάσιμο στη αποθηκευμένη διαδρομή ώστε το PowerPoint να το ανοίξει.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    workbook_path = str(Path("book.xlsx").resolve())
    slide.shapes.add_ole_object_frame(20, 20, 200, 150, "Excel.Sheet.12", workbook_path)

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Πρόσβαση σε Πλαίσια OLE Αντικειμένων**

Χρησιμοποιήστε το [embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/embedded_data/) για να διαβάσετε το αρχείο που αποθηκεύεται σε ένα ενσωματωμένο πλαίσιο OLE. Αυτό το παράδειγμα εξετάζει το πρώτο σχήμα στην πρώτη διαφάνεια και εκτυπώνει την επέκταση του αρχείου και τον αριθμό των byte όταν τα ενσωματωμένα δεδομένα είναι διαθέσιμα.

```python
import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or frame.is_object_link:
        print("The first shape is not an embedded OLE object.")
    else:
        data = frame.embedded_data
        file_bytes = data.embedded_file_data if data is not None else None
        if not file_bytes:
            print("The frame contains no embedded file data.")
        else:
            print(f"Embedded file extension: {data.embedded_file_extension}, size: {len(file_bytes)} bytes.")
```

### **Πρόσβαση σε Ιδιότητες Συνδεδεμένων Πλαισίων OLE Αντικειμένων**

Για ένα συνδεδεμένο πλαίσιο, το [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/) είναι `True` και το [link_path_long](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_long/) εντοπίζει το αρχείο προέλευσης. Το παράδειγμα εκτυπώνει τη αποθηκευμένη διαδρομή για το πρώτο σχήμα στην πρώτη διαφάνεια. Μια παρουσίαση PPT μπορεί επίσης να αποθηκεύσει μια σχετική διαδρομή στο [link_path_relative](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/link_path_relative/), την οποία το παράδειγμα εκτυπώνει όταν είναι διαθέσιμη.

```python
import aspose.slides as slides

with slides.Presentation("sample.ppt") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or not frame.is_object_link:
        print("The first shape is not a linked OLE object.")
    else:
        print(f"Linked file: {frame.link_path_long}")
        if frame.link_path_relative:
            print(f"Relative path: {frame.link_path_relative}")
```

## **Αλλαγή Δεδομένων OLE Αντικειμένου**

{{% alert color="info" title="Note" %}}
Αυτό το παράδειγμα χρησιμοποιεί το [Aspose.Cells for Python via .NET](https://docs.aspose.com/cells/python-net/) για να επεξεργαστεί το ενσωματωμένο βιβλίο εργασίας.
{{% /alert %}}

Το παράδειγμα περιμένει ένα ενσωματωμένο βιβλίο εργασίας XLSX στο πρώτο σχήμα της πρώτης διαφάνειας. Ανοίγει το βιβλίο εργασίας από τη μνήμη, γράφει μια ετικέτα και τρεις τιμές στα κελιά E1:E4 στο πρώτο φύλλο εργασίας, και αποθηκεύει το βιβλίο εργασίας ξανά στη μνήμη σε μορφή XLSX. Το [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) αντικαθιστά τα δεδομένα που αποθηκεύονται στο πλαίσιο ώστε τα επεξεργασμένα κελιά να είναι διαθέσιμα όταν το ενσωματωμένο βιβλίο εργασίας ανοίξει.

```python
from io import BytesIO

import aspose.cells as cells
import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or frame.is_object_link:
        print("The first shape is not an embedded OLE object.")
    else:
        data = frame.embedded_data
        file_bytes = data.embedded_file_data if data is not None else None
        if not file_bytes:
            print("The frame contains no embedded file data.")
        elif (data.embedded_file_extension or "").lstrip(".").lower() != "xlsx":
            print("The embedded file is not an XLSX workbook.")
        else:
            workbook = cells.Workbook(BytesIO(file_bytes))
            worksheet_cells = workbook.worksheets[0].cells
            worksheet_cells.get("E1").put_value("E")
            worksheet_cells.get("E2").put_value(12)
            worksheet_cells.get("E3").put_value(14)
            worksheet_cells.get("E4").put_value(15)

            output = BytesIO()
            workbook.save(output, cells.SaveFormat.XLSX)
            updated_bytes = output.getvalue()
            updated_data = slides.dom.ole.OleEmbeddedDataInfo(updated_bytes, "xlsx")
            frame.set_embedded_data(updated_data)

            presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Ενσωμάτωση Άλλων Τύπων Αρχείων σε Διαφάνειες**

Μπορείτε επίσης να ενσωματώσετε έγγραφα HTML, PDF και αρχεία ZIP. Αυτό το παράδειγμα χρησιμοποιεί το [add_ole_object_frame](https://reference.aspose.com/slides/python-net/aspose.slides/shapecollection/add_ole_object_frame/) για να τοποθετήσει ένα έγγραφο HTML και ένα αρχείο ZIP σε ξεχωριστά πλαίσια στην πρώτη διαφάνεια. Ορίζοντας το [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) σε `True` εμφανίζει κάθε αρχείο ως εικονίδιο που ο αναγνώστης μπορεί να κάνει διπλό κλικ για να ανοίξει στη σχετική εφαρμογή.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    html_bytes = Path("sample.html").read_bytes()
    html_data = slides.dom.ole.OleEmbeddedDataInfo(html_bytes, "html")
    html_frame = slide.shapes.add_ole_object_frame(150, 120, 50, 50, html_data)
    html_frame.is_object_icon = True

    zip_bytes = Path("sample.zip").read_bytes()
    zip_data = slides.dom.ole.OleEmbeddedDataInfo(zip_bytes, "zip")
    zip_frame = slide.shapes.add_ole_object_frame(150, 220, 50, 50, zip_data)
    zip_frame.is_object_icon = True

    presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Ορισμός Τύπων Αρχείων για Ενσωματωμένα Αντικείμενα**

Η επέκταση στην [OleEmbeddedDataInfo](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/) περιγράφει τη μορφή των παρεχόμενων byte. Αν το πρώτο σχήμα στην πρώτη διαφάνεια περιέχει ήδη ένα αρχείο ZIP με λανθασμένη επέκταση, χρησιμοποιήστε το [set_embedded_data](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/set_embedded_data/) για να διορθώσετε τον τύπο του. Το παράδειγμα εκτυπώνει την τρέχουσα επέκταση και αποθηκεύει τα ίδια byte του αρχείου με την επέκταση `zip`.

```python
import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or frame.is_object_link:
        print("The first shape is not an embedded OLE object.")
    else:
        data = frame.embedded_data
        file_bytes = data.embedded_file_data if data is not None else None
        if not file_bytes:
            print("The frame contains no embedded file data.")
        else:
            print(f"Current embedded file extension: {data.embedded_file_extension}")
            archive_data = slides.dom.ole.OleEmbeddedDataInfo(file_bytes, "zip")
            frame.set_embedded_data(archive_data)

            presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Ορισμός Εικόνων Εικονιδίων και Τίτλων για Ενσωματωμένα Αντικείμενα**

Για να προσαρμόσετε το εικονίδιο ενός ενσωματωμένου αντικειμένου, εκχωρήστε μια εικόνα από τη συλλογή εικόνων της παρουσίασης στο [substitute_picture_format](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_format/) και ορίστε τη λεζάντα με το [substitute_picture_title](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/substitute_picture_title/). Το παράδειγμα χρησιμοποιεί μια εικόνα PNG για το πρώτο σχήμα στην πρώτη διαφάνεια και ενεργοποιεί το [is_object_icon](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_icon/) για να εμφανίσει το εικονίδιο και τη λεζάντα.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or frame.is_object_link:
        print("The first shape is not an embedded OLE object.")
    else:
        image_bytes = Path("image.png").read_bytes()
        icon_image = presentation.images.add_image(image_bytes)
        frame.is_object_icon = True
        frame.substitute_picture_format.picture.image = icon_image
        frame.substitute_picture_title = "Embedded workbook"

        presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Αποτροπή Αλλαγής Μεγέθους και Θέσης Πλαισίου OLE Αντικειμένου**

Όταν το PowerPoint ανανεώνει την προεπισκόπηση ενός συνδεδεμένου αντικειμένου, το πλαίσιο μπορεί να μετακινηθεί ή να αλλάξει μέγεθος. Ορίστε το [update_automatic](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/update_automatic/) σε `False` για να ζητήσετε χειροκίνητες ενημερώσεις για αυτόν τον σύνδεσμο. Το παράδειγμα εφαρμόζει αυτή τη ρύθμιση στο πρώτο σχήμα στην πρώτη διαφάνεια όταν είναι ένα συνδεδεμένο πλαίσιο OLE.

```python
import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes
    frame = shapes[0] if len(shapes) else None

    if not isinstance(frame, slides.OleObjectFrame) or not frame.is_object_link:
        print("The first shape is not a linked OLE object.")
    else:
        frame.update_automatic = False

        presentation.save("output.pptx", slides.export.SaveFormat.PPTX)
```

## **Εξαγωγή Ενσωματωμένων Αρχείων**

Διαβάστε το [embedded_file_data](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_data/) για να εξαγάγετε τα αρχικά byte και το [embedded_file_extension](https://reference.aspose.com/slides/python-net/aspose.slides.dom.ole/oleembeddeddatainfo/embedded_file_extension/) για να ονομάσετε το αρχείο εξόδου. Αυτό το παράδειγμα ελέγχει τα σχήματα κορυφαίου επιπέδου στην πρώτη διαφάνεια, παραλείπει τα συνδεδεμένα αντικείμενα και γράφει κάθε ενσωματωμένο αρχείο στον τρέχοντα φάκελο. Ο δείκτης σχήματος διακρίνει αρχεία με την ίδια επέκταση.

```python
from pathlib import Path

import aspose.slides as slides

with slides.Presentation("sample.pptx") as presentation:
    shapes = presentation.slides[0].shapes

    extracted = 0
    for index, frame in enumerate(shapes):
        if not isinstance(frame, slides.OleObjectFrame) or frame.is_object_link:
            continue

        data = frame.embedded_data
        file_bytes = data.embedded_file_data if data is not None else None
        if not file_bytes:
            print(f"Shape {index} contains no embedded file data.")
            continue

        extension = (data.embedded_file_extension or "").lstrip(".")
        filename = f"OLE_object_{index}.{extension}" if extension else f"OLE_object_{index}"
        Path(filename).write_bytes(file_bytes)
        extracted += 1

    print(f"Extracted {extracted} embedded files.")
```

## **Λίστα Ενσωματωμένων και Συνδεδεμένων OLE Αντικειμένων**

Η ιδιότητα [object_prog_id](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/object_prog_id/) αναγνωρίζει τον τύπο του OLE αντικειμένου που συνδέεται με μια εφαρμογή. Για παράδειγμα, το `Word.Document.12` εντοπίζει ένα έγγραφο Word. Η επέκταση του ενσωματωμένου αρχείου είναι μια ξεχωριστή τιμή. Η μόνο η ProgID δεν μπορεί να επιβεβαιώσει τη μορφή ή την εγκυρότητα των αποθηκευμένων δεδομένων.

Το παράδειγμα ελέγχει κάθε διαφάνεια στο `sample.pptx` και ακολουθεί το [GroupShape.shapes](https://reference.aspose.com/slides/python-net/aspose.slides/groupshape/shapes/) σε ένθετες ομάδες. Για κάθε [OleObjectFrame](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/), εκτυπώνει τον αριθμό της διαφάνειας, το [shape name](https://reference.aspose.com/slides/python-net/aspose.slides/shape/name/), το [is_object_link](https://reference.aspose.com/slides/python-net/aspose.slides/oleobjectframe/is_object_link/), και το αρχικό ProgID. Ένα άγνωστο ProgID εμφανίζεται όπως είναι αποθηκευμένο. Ένα κενό ProgID αφήνει κενή την τελευταία στήλη. Το παράδειγμα διαβάζει μόνο τα μεταδεδομένα, χωρίς να εξάγει, ανοίγει ή ενεργοποιεί το περιεχόμενο OLE.

```python
import aspose.slides as slides


def report_objects(shapes, slide_number):
    for shape in shapes:
        if isinstance(shape, slides.OleObjectFrame):
            print(f"{slide_number} | {shape.name} | {shape.is_object_link} | {shape.object_prog_id or ''}")
        elif isinstance(shape, slides.GroupShape):
            report_objects(shape.shapes, slide_number)


with slides.Presentation("sample.pptx") as presentation:
    print("Slide | Shape | is_object_link | object_prog_id")
    for slide in presentation.slides:
        report_objects(slide.shapes, slide.slide_number)
```

## **Συχνές Ερωτήσεις**

**Τι εμφανίζεται όταν εξάγω ένα OLE αντικείμενο σε PDF ή εικόνα;**

Η εξαγωγή εμφανίζει το εικονίδιο ή την προεπισκόπηση εικόνας που είναι ορατά στη διαφάνεια. Για να ελέγξετε την εμφάνισή του, ορίστε μια προσαρμοσμένη προεπισκόπηση πριν την εξαγωγή. Για να συμπεριλάβετε το ενσωματωμένο αρχείο ως συνημμένο PDF, ενεργοποιήστε το [PdfOptions.include_ole_data](https://reference.aspose.com/slides/python-net/aspose.slides.export/pdfoptions/include_ole_data/). Αυτή η επιλογή είναι απενεργοποιημένη εξ προεπιλογής. Δείτε το [Preserve Embedded OLE Files as PDF Attachments](/slides/el/python-net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Πώς μπορώ να αποτρέψω τυχαίες αλλαγές σε ένα πλαίσιο OLE στο PowerPoint;**

Εφαρμόστε τα [shape-level locks](/slides/el/python-net/applying-protection-to-presentation/) για να περιορίσετε ενέργειες όπως η μετακίνηση ή η αλλαγή μεγέθους του πλαισίου.

**Γιατί ένα συνδεδεμένο αντικείμενο Excel μετακινείται ή αλλάζει μέγεθος όταν ανοίγω την παρουσίαση;**

Το PowerPoint μπορεί να ανανεώσει την προεπισκόπηση χρησιμοποιώντας τις διαστάσεις του συνδεδεμένου εύρους του φύλλου εργασίας. Για να διατηρηθούν οι διαστάσεις σταθερές, προσαρμόστε το πλαίσιο στο εύρος ή κλιμακώστε το εύρος σε ένα σταθερό πλαίσιο και παρέχετε μια αντιστοιχική προεπισκόπηση. Δείτε τη [Working Solution for Worksheet Resizing](/slides/el/python-net/working-solution-for-worksheet-resizing/).

**Μπορεί μια παρουσίαση PPTX να αποθηκεύσει σχετική διαδρομή για ένα συνδεδεμένο αντικείμενο OLE;**

Η σχετική διαδρομή είναι διαθέσιμη μόνο στην παλιά μορφή PPT. Για PPTX, χρησιμοποιήστε μια πλήρη διαδρομή που οι παραλήπτες μπορούν να έχουν πρόσβαση ή ενσωματώστε το αρχείο στην παρουσίαση.