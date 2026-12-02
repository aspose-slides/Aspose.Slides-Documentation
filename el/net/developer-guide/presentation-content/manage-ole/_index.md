---
title: Διαχείριση αντικειμένων OLE σε παρουσιάσεις σε .NET
linktitle: Διαχείριση OLE
type: docs
weight: 40
url: /el/net/manage-ole/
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
- .NET
- C#
- Aspose.Slides
description: "Ενσωματώστε αρχεία, συνδέστε βιβλία εργασίας Excel, ενημερώστε τις προεπισκοπήσεις OLE και εξάγετε ενσωματωμένα αρχεία από παρουσιάσεις PowerPoint με το Aspose.Slides για .NET."
---
## **Εισαγωγή**

Η Σύνδεση και Ενσωμάτωση Αντικειμένων (OLE) επιτρέπει σε μια διαφάνεια του PowerPoint να περιέχει ένα αντικείμενο που δημιουργήθηκε σε άλλη εφαρμογή, όπως ένα γράφημα από ένα βιβλίο εργασίας του Excel. Ένα ενσωματωμένο αντικείμενο αποθηκεύει τα δεδομένα του στην παρουσίαση. Ένα συνδεδεμένο αντικείμενο αναφέρεται σε ένα εξωτερικό αρχείο.

Το PowerPoint μπορεί να εμφανίσει το αντικείμενο ως εικονίδιο ή να δείξει μια προεπισκόπηση του περιεχομένου του. Κάνοντας διπλό‑κλικ στο αντικείμενο το ενεργοποιεί για επεξεργασία όταν είναι διαθέσιμη η σχετική εφαρμογή. [Aspose.Slides for .NET](https://products.aspose.com/slides/net/) αντιπροσωπεύει τόσο τα ενσωματωμένα όσο και τα συνδεδεμένα αντικείμενα ως [OleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/oleobjectframe/).

## **Προσθήκη Πλαισίων OLE Αντικειμένων σε Διαφάνειες**

Για να ενσωματώσετε ένα βιβλίο εργασίας Excel με γράφημα, μεταβιβάστε τα bytes του βιβλίου εργασίας και την επέκταση `xlsx` στο [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/). Η επέκταση προσδιορίζει τον τύπο του αρχείου ώστε το PowerPoint να μπορεί να επιλέξει τη σχετική εφαρμογή. Σε αυτό το παράδειγμα, το [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) τοποθετεί το βιβλίο εργασίας στην πρώτη διαφάνεια και προσαρμόζει το πλαίσιο ώστε να καλύπτει τη διαφάνεια.

```csharp
using System.IO;
using Aspose.Slides;
using Aspose.Slides.DOM.Ole;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];
var slideSize = presentation.SlideSize.Size;

var bytes = File.ReadAllBytes("book.xlsx");
var data = new OleEmbeddedDataInfo(bytes, "xlsx");
slide.Shapes.AddOleObjectFrame(0, 0, slideSize.Width, slideSize.Height, data);

presentation.Save("output.pptx", SaveFormat.Pptx);
```

### **Προσθήκη Συνδεδεμένων Πλαισίων OLE Αντικειμένων**

Η υπερφόρτωση συνδεδεμένων του [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) δέχεται ένα αναγνωριστικό κλάσης OLE και τη διαδρομή προς το πηγαίο αρχείο. Εδώ, το `Excel.Sheet.12` προσδιορίζει ένα βιβλίο εργασίας Excel. Το παράδειγμα τοποθετεί ένα πλαίσιο 200 × 150 σημείων, 20 σημεία από την κορυφή και τα αριστερά άκρα της πρώτης διαφάνειας. Το βιβλίο εργασίας πρέπει να παραμένει προσβάσιμο στη αποθηκευμένη διαδρομή ώστε το PowerPoint να το ανοίξει.

```csharp
using System.IO;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var workbookPath = Path.GetFullPath("book.xlsx");
slide.Shapes.AddOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", workbookPath);

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **Πρόσβαση σε Πλαίσια OLE Αντικειμένων**

Χρησιμοποιήστε το [EmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/embeddeddata/) για να διαβάσετε το αρχείο που αποθηκεύεται σε ενσωματωμένο πλαίσιο OLE. Αυτό το παράδειγμα ελέγχει το πρώτο σχήμα στην πρώτη διαφάνεια και εκτυπώνει την επέκταση του αρχείου και τον αριθμό των bytes όταν τα ενσωματωμένα δεδομένα είναι διαθέσιμα.

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not an embedded OLE object.");
    return;
}

var data = frame.EmbeddedData;
if (data?.EmbeddedFileData is not { Length: > 0 } bytes)
{
    Console.WriteLine("The frame contains no embedded file data.");
    return;
}

Console.WriteLine($"Embedded file extension: {data.EmbeddedFileExtension}, size: {bytes.Length} bytes.");
```

### **Πρόσβαση σε Ιδιότητες Συνδεδεμένων Πλαισίων OLE Αντικειμένων**

Για ένα συνδεδεμένο πλαίσιο, το [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/) είναι true και το [LinkPathLong](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathlong/) προσδιορίζει το πηγαίο αρχείο. Το παράδειγμα εκτυπώνει τη αποθηκευμένη διαδρομή για το πρώτο σχήμα στην πρώτη διαφάνεια. Μια παρουσίαση PPT μπορεί επίσης να αποθηκεύσει μια σχετική διαδρομή στο [LinkPathRelative](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/linkpathrelative/), την οποία το παράδειγμα εκτυπώνει όταν είναι διαθέσιμη.

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("sample.ppt");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || !frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not a linked OLE object.");
    return;
}

Console.WriteLine($"Linked file: {frame.LinkPathLong}");
if (!string.IsNullOrEmpty(frame.LinkPathRelative))
{
    Console.WriteLine($"Relative path: {frame.LinkPathRelative}");
}
```

## **Αλλαγή Δεδομένων OLE Αντικειμένου**

{{% alert color="info" title="Note" %}}
Αυτό το παράδειγμα χρησιμοποιεί το [Aspose.Cells for .NET](https://docs.aspose.com/cells/net/) για να επεξεργαστεί το ενσωματωμένο βιβλίο εργασίας.
{{% /alert %}}

Το παράδειγμα αναμένει ένα ενσωματωμένο βιβλίο εργασίας XLSX στο πρώτο σχήμα στην πρώτη διαφάνεια. Ανοίγει το βιβλίο εργασίας από τη μνήμη, γράφει μια ετικέτα και τρεις τιμές στα κελιά E1:E4 του πρώτου φύλλου εργασίας, και αποθηκεύει το βιβλίο εργασίας ξανά στη μνήμη σε μορφή XLSX. Το [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) αντικαθιστά τα δεδομένα που αποθηκεύονται στο πλαίσιο ώστε τα επεξεργασμένα κελιά να είναι διαθέσιμα όταν ανοίξει το ενσωματωμένο βιβλίο εργασίας.

```csharp
using System;
using System.IO;
using Aspose.Slides;
using Aspose.Slides.DOM.Ole;
using Aspose.Slides.Export;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not an embedded OLE object.");
    return;
}

var data = frame.EmbeddedData;
if (data?.EmbeddedFileData is not { Length: > 0 } bytes)
{
    Console.WriteLine("The frame contains no embedded file data.");
    return;
}

if (!string.Equals(data.EmbeddedFileExtension?.TrimStart('.'), "xlsx", StringComparison.OrdinalIgnoreCase))
{
    Console.WriteLine("The embedded file is not an XLSX workbook.");
    return;
}

using var input = new MemoryStream(bytes);
using var workbook = new Aspose.Cells.Workbook(input);
var cells = workbook.Worksheets[0].Cells;
cells["E1"].PutValue("E");
cells["E2"].PutValue(12);
cells["E3"].PutValue(14);
cells["E4"].PutValue(15);

using var output = new MemoryStream();
workbook.Save(output, Aspose.Cells.SaveFormat.Xlsx);
var updatedBytes = output.ToArray();
var updatedData = new OleEmbeddedDataInfo(updatedBytes, "xlsx");
frame.SetEmbeddedData(updatedData);

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **Ενσωμάτωση Άλλων Τύπων Αρχείων σε Διαφάνειες**

Μπορείτε επίσης να ενσωματώσετε έγγραφα HTML, PDF και αρχεία ZIP. Αυτό το παράδειγμα χρησιμοποιεί το [AddOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ishapecollection/addoleobjectframe/) για να τοποθετήσει ένα έγγραφο HTML και ένα αρχείο ZIP σε ξεχωριστά πλαίσια στην πρώτη διαφάνεια. Ορίζοντας το [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) σε `true` εμφανίζει κάθε αρχείο ως εικονίδιο που ο αναγνώστης μπορεί να διπλοκλικάρει για να ανοίξει σε μια σχετική εφαρμογή.

```csharp
using System.IO;
using Aspose.Slides;
using Aspose.Slides.DOM.Ole;
using Aspose.Slides.Export;

using var presentation = new Presentation();
var slide = presentation.Slides[0];

var htmlBytes = File.ReadAllBytes("sample.html");
var htmlData = new OleEmbeddedDataInfo(htmlBytes, "html");
var htmlFrame = slide.Shapes.AddOleObjectFrame(150, 120, 50, 50, htmlData);
htmlFrame.IsObjectIcon = true;

var zipBytes = File.ReadAllBytes("sample.zip");
var zipData = new OleEmbeddedDataInfo(zipBytes, "zip");
var zipFrame = slide.Shapes.AddOleObjectFrame(150, 220, 50, 50, zipData);
zipFrame.IsObjectIcon = true;

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **Ορισμός Τύπων Αρχείων για Ενσωματωμένα Αντικείμενα**

Η επέκταση στο [OleEmbeddedDataInfo](https://reference.aspose.com/slides/net/aspose.slides.dom.ole/oleembeddeddatainfo/) περιγράφει τη μορφή των παρεχόμενων bytes. Εάν το πρώτο σχήμα στην πρώτη διαφάνεια περιέχει ήδη ένα αρχείο ZIP με λανθασμένη επέκταση, χρησιμοποιήστε το [SetEmbeddedData](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/setembeddeddata/) για να διορθώσετε τον τύπο του. Το παράδειγμα εκτυπώνει την τρέχουσα επέκταση και αποθηκεύει τα ίδια bytes του αρχείου με την επέκταση `zip`.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.DOM.Ole;
using Aspose.Slides.Export;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not an embedded OLE object.");
    return;
}

var data = frame.EmbeddedData;
if (data?.EmbeddedFileData is not { Length: > 0 } bytes)
{
    Console.WriteLine("The frame contains no embedded file data.");
    return;
}

Console.WriteLine($"Current embedded file extension: {data.EmbeddedFileExtension}");
var archiveData = new OleEmbeddedDataInfo(bytes, "zip");
frame.SetEmbeddedData(archiveData);

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **Ορισμός Εικόνων Εικονιδίων και Τίτλων για Ενσωματωμένα Αντικείμενα**

Για να προσαρμόσετε το εικονίδιο ενός ενσωματωμένου αντικειμένου, εκχωρήστε μια εικόνα από τη συλλογή εικόνων της παρουσίασης στο [SubstitutePictureFormat](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepictureformat/) και ορίστε τη λεζάντα με το [SubstitutePictureTitle](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/substitutepicturetitle/). Το παράδειγμα χρησιμοποιεί μια εικόνα PNG για το πρώτο σχήμα στην πρώτη διαφάνεια και ενεργοποιεί το [IsObjectIcon](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjecticon/) ώστε να εμφανίζει το εικονίδιο και τη λεζάντα.

```csharp
using System;
using System.IO;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not an embedded OLE object.");
    return;
}

var imageBytes = File.ReadAllBytes("image.png");
var iconImage = presentation.Images.AddImage(imageBytes);
frame.IsObjectIcon = true;
frame.SubstitutePictureFormat.Picture.Image = iconImage;
frame.SubstitutePictureTitle = "Embedded workbook";

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **Αποτροπή Αλλαγής Μεγέθους και Θέσης Πλαισίου OLE Αντικειμένου**

Όταν το PowerPoint ενημερώνει την προεπισκόπηση ενός συνδεδεμένου αντικειμένου, το πλαίσιο μπορεί να μετακινηθεί ή να αλλάξει μέγεθος. Ορίστε το [UpdateAutomatic](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/updateautomatic/) σε `false` για να ζητήσετε χειροκίνητες ενημερώσεις για αυτόν τον σύνδεσμο. Το παράδειγμα εφαρμόζει αυτή τη ρύθμιση στο πρώτο σχήμα στην πρώτη διαφάνεια όταν πρόκειται για ένα συνδεδεμένο πλαίσιο OLE.

```csharp
using System;
using Aspose.Slides;
using Aspose.Slides.Export;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

if (shapes.Count == 0 || shapes[0] is not IOleObjectFrame frame || !frame.IsObjectLink)
{
    Console.WriteLine("The first shape is not a linked OLE object.");
    return;
}

frame.UpdateAutomatic = false;

presentation.Save("output.pptx", SaveFormat.Pptx);
```

## **Εξαγωγή Ενσωματωμένων Αρχείων**

Διαβάστε το [EmbeddedFileData](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfiledata/) για να εξαγάγετε τα αρχικά bytes και το [EmbeddedFileExtension](https://reference.aspose.com/slides/net/aspose.slides/ioleembeddeddatainfo/embeddedfileextension/) για να ονομάσετε το αποτέλεσμα. Αυτό το παράδειγμα σαρώει τα σχήματα ανώτερου επιπέδου στην πρώτη διαφάνεια, παραλείπει τα συνδεδεμένα αντικείμενα και γράφει κάθε ενσωματωμένο αρχείο στον τρέχοντα φάκελο. Ο δείκτης σχήματος διακρίνει αρχεία με την ίδια επέκταση.

```csharp
using System;
using System.IO;
using Aspose.Slides;

using var presentation = new Presentation("sample.pptx");
var shapes = presentation.Slides[0].Shapes;

var extracted = 0;
for (var index = 0; index < shapes.Count; index++)
{
    if (shapes[index] is not IOleObjectFrame frame || frame.IsObjectLink)
        continue;

    var data = frame.EmbeddedData;
    if (data?.EmbeddedFileData is not { Length: > 0 } bytes)
    {
        Console.WriteLine($"Shape {index} contains no embedded file data.");
        continue;
    }

    var extension = data.EmbeddedFileExtension?.TrimStart('.');
    var path = Path.ChangeExtension($"OLE_object_{index}", extension);
    File.WriteAllBytes(path, bytes);
    extracted++;
}

Console.WriteLine($"Extracted {extracted} embedded files.");
```

## **Λίστα Ενσωματωμένων και Συνδεδεμένων OLE Αντικειμένων**

Η ιδιότητα [ObjectProgId](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/objectprogid/) προσδιορίζει τον τύπο αντικειμένου OLE που σχετίζεται με μια εφαρμογή. Για παράδειγμα, το `Word.Document.12` προσδιορίζει ένα έγγραφο Word. Η επέκταση του ενσωματωμένου αρχείου είναι μια ξεχωριστή τιμή. Το ProgID από μόνο του δεν μπορεί να επιβεβαιώσει τη μορφή ή την εγκυρότητα των αποθηκευμένων δεδομένων.

Το παράδειγμα σαρώει κάθε διαφάνεια στο `sample.pptx` και ακολουθεί το [IGroupShape.Shapes](https://reference.aspose.com/slides/net/aspose.slides/igroupshape/shapes/) σε ενσωματωμένες ομάδες. Για κάθε [IOleObjectFrame](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/), εκτυπώνει τον αριθμό της διαφάνειας, το [shape name](https://reference.aspose.com/slides/net/aspose.slides/ishape/name/), το [IsObjectLink](https://reference.aspose.com/slides/net/aspose.slides/ioleobjectframe/isobjectlink/), και το αρχικό ProgID. Ένα άγνωστο ProgID εμφανίζεται όπως είναι αποθηκευμένο. Ένα κενό ProgID αφήνει κενό το τελευταίο πεδίο. Το παράδειγμα διαβάζει μόνο μεταδεδομένα, χωρίς εξαγωγή, άνοιγμα ή ενεργοποίηση του περιεχομένου OLE.

```csharp
using System;
using Aspose.Slides;

using var presentation = new Presentation("sample.pptx");

Console.WriteLine("Slide | Shape | IsObjectLink | ObjectProgId");
foreach (var slide in presentation.Slides)
{
    ReportObjects(slide.Shapes, slide.SlideNumber);
}

static void ReportObjects(IShapeCollection shapes, int slideNumber)
{
    foreach (var shape in shapes)
    {
        if (shape is IOleObjectFrame frame)
        {
            Console.WriteLine($"{slideNumber} | {shape.Name} | {frame.IsObjectLink} | {frame.ObjectProgId}");
        }
        else if (shape is IGroupShape group)
        {
            ReportObjects(group.Shapes, slideNumber);
        }
    }
}
```

## **Συχνές Ερωτήσεις**

**Τι εμφανίζεται όταν εξάγω ένα αντικείμενο OLE σε PDF ή σε εικόνα;**

Η εξαγωγή εμφανίζει το εικονίδιο ή την εικόνα προεπισκόπησης που είναι ορατή στη διαφάνεια. Για να ελέγξετε την εμφάνισή του, ορίστε μια προσαρμοσμένη προεπισκόπηση πριν την εξαγωγή. Για να συμπεριλάβετε το ενσωματωμένο αρχείο ως συνημμένο PDF, ενεργοποιήστε το [PdfOptions.IncludeOleData](https://reference.aspose.com/slides/net/aspose.slides.export/pdfoptions/includeoledata/). Αυτή η επιλογή είναι απενεργοποιημένη από προεπιλογή. Δείτε το [Preserve Embedded OLE Files as PDF Attachments](/slides/el/net/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Πώς μπορώ να αποτρέψω τυχαίες αλλαγές σε ένα πλαίσιο OLE στο PowerPoint;**

Εφαρμόστε [shape-level locks](/slides/el/net/applying-protection-to-presentation/) για να περιορίσετε ενέργειες όπως η μετακίνηση ή η αλλαγή μεγέθους του πλαισίου.

**Γιατί ένα συνδεδεμένο αντικείμενο Excel μετακινείται ή αλλάζει μέγεθος όταν ανοίγω την παρουσίαση;**

Το PowerPoint μπορεί να ενημερώσει την προεπισκόπηση χρησιμοποιώντας τις διαστάσεις της περιοχής του συνδεδεμένου φύλλου εργασίας. Για να διατηρηθούν οι διαστάσεις σταθερές, προσαρμόστε το πλαίσιο στην περιοχή ή κλιμακώστε την περιοχή σε ένα σταθερό πλαίσιο και παρέχετε μια ταιριαστή προεπισκόπηση. Δείτε το [Working Solution for Worksheet Resizing](/slides/el/net/working-solution-for-worksheet-resizing/).

**Μπορεί μια παρουσίαση PPTX να αποθηκεύσει σχετική διαδρομή για ένα συνδεδεμένο αντικείμενο OLE;**

Η σχετική διαδρομή είναι διαθέσιμη μόνο στην παλαιότερη μορφή PPT. Για PPTX, χρησιμοποιήστε πλήρη διαδρομή που οι αποδέκτες μπορούν να προσπελάσουν ή ενσωματώστε το αρχείο στην παρουσίαση.