---
title: Verwalten von OLE-Objekten in Präsentationen in C++
linktitle: OLE verwalten
type: docs
weight: 40
url: /de/cpp/manage-ole/
keywords:
- OLE-Objekt
- Objektverknüpfung & Einbettung
- OLE hinzufügen
- OLE einbetten
- Objekt hinzufügen
- Objekt einbetten
- Datei hinzufügen
- Datei einbetten
- Verknüpftes Objekt
- Verknüpfte Datei
- OLE ändern
- OLE-Symbol
- OLE-Titel
- OLE extrahieren
- Objekt extrahieren
- Datei extrahieren
- PowerPoint
- Präsentation
- C++
- Aspose.Slides
description: "Dateien einbetten, Excel-Arbeitsmappen verknüpfen, OLE-Vorschauen aktualisieren und eingebettete Dateien aus PowerPoint-Präsentationen mit Aspose.Slides für C++ extrahieren."
---
## **Einführung**

Object Linking and Embedding (OLE) ermöglicht es einer PowerPoint‑Folien, ein in einer anderen Anwendung erstelltes Objekt zu enthalten, z. B. ein Diagramm aus einer Excel‑Arbeitsmappe. Ein eingebettetes Objekt speichert seine Daten in der Präsentation. Ein verknüpftes Objekt verweist auf eine externe Datei.

PowerPoint kann das Objekt als Symbol anzeigen oder eine Vorschau seines Inhalts zeigen. Durch Doppelklicken wird das Objekt zur Bearbeitung aktiviert, sofern die zugehörige Anwendung verfügbar ist. [Aspose.Slides für C++](https://products.aspose.com/slides/cpp/) stellt sowohl eingebettete als auch verknüpfte Objekte als ein [OleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/oleobjectframe/) dar.

## **OLE‑Objekt‑Frames zu Folien hinzufügen**

Um eine Excel‑Arbeitsmappe mit einem Diagramm einzubetten, übergeben Sie die Arbeitsmappendaten und die Erweiterung `xlsx` an [OleEmbeddedDataInfo](https://reference.aspose.com/slides/cpp/aspose.slides.dom.ole/oleembeddeddatainfo/). Die Erweiterung identifiziert den Dateityp, sodass PowerPoint die zugehörige Anwendung auswählen kann. In diesem Beispiel legt [AddOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addoleobjectframe/) die Arbeitsmappe auf der ersten Folie ab und dimensioniert den Frame so, dass er die Folie ausfüllt.

```cpp
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideSize.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Ole/OleEmbeddedDataInfo.h>
#include <drawing/size_f.h>
#include <system/io/file.h>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::DOM::Ole;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::IO;

auto presentation = MakeObject<Presentation>();
auto slideSize = presentation->get_SlideSize()->get_Size();
auto slide = presentation->get_Slide(0);

auto fileData = File::ReadAllBytes(u"book.xlsx");
auto dataInfo = MakeObject<OleEmbeddedDataInfo>(fileData, u"xlsx");
slide->get_Shapes()->AddOleObjectFrame(0, 0, slideSize.get_Width(), slideSize.get_Height(), dataInfo);

presentation->Save(u"output.pptx", SaveFormat::Pptx);
```

### **Verknüpfte OLE‑Objekt‑Frames hinzufügen**

Die verknüpfte Überladung von [AddOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addoleobjectframe/) nimmt einen OLE‑Klassenbezeichner und den Pfad zur Quelldatei entgegen. Hier identifiziert `Excel.Sheet.12` eine Excel‑Arbeitsmappe. Das Beispiel platziert einen 200 × 150‑Punkt‑Frame 20 Punkte vom oberen und linken Rand der ersten Folie entfernt. Die Arbeitsmappe muss am gespeicherten Pfad weiterhin zugänglich sein, damit PowerPoint sie öffnen kann.

```cpp
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <system/io/path.h>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::IO;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto workbookPath = Path::GetFullPath(u"book.xlsx");
slide->get_Shapes()->AddOleObjectFrame(20, 20, 200, 150, u"Excel.Sheet.12", workbookPath);

presentation->Save(u"output.pptx", SaveFormat::Pptx);
```

## **Auf OLE‑Objekt‑Frames zugreifen**

Verwenden Sie [get_EmbeddedData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_embeddeddata/), um die in einem eingebetteten OLE‑Frame gespeicherte Datei zu lesen. Dieses Beispiel untersucht die erste Form auf der ersten Folie und gibt die Dateierweiterung sowie die Byte‑Anzahl aus, wenn eingebettete Daten vorhanden sind.

```cpp
#include <DOM/IOleEmbeddedDataInfo.h>
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <iostream>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace System;

auto presentation = MakeObject<Presentation>(u"sample.pptx");
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto frame = shapes->get_Count() > 0 ? AsCast<IOleObjectFrame>(shapes->idx_get(0)) : nullptr;
if (!frame || frame->get_IsObjectLink())
{
    std::cout << "The first shape is not an embedded OLE object." << std::endl;
    return;
}

auto data = frame->get_EmbeddedData();
auto bytes = data ? data->get_EmbeddedFileData() : nullptr;
if (!bytes || bytes->get_Length() == 0)
{
    std::cout << "The frame contains no embedded file data." << std::endl;
    return;
}

std::wcout << L"Embedded file extension: " << data->get_EmbeddedFileExtension() << L", size: " << bytes->get_Length() << L" bytes." << std::endl;
```

### **Eigenschaften verknüpfter OLE‑Objekt‑Frames abrufen**

Für einen verknüpften Frame gibt [get_IsObjectLink](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_isobjectlink/) `true` zurück und [get_LinkPathLong](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_linkpathlong/) liefert den Quellpfad. Das Beispiel gibt den gespeicherten Pfad für die erste Form auf der ersten Folie aus. Eine PPT‑Präsentation kann auch einen relativen Pfad in [get_LinkPathRelative](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_linkpathrelative/) speichern, den das Beispiel ausgibt, wenn er vorhanden ist.

```cpp
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <iostream>
#include <system/smart_ptr.h>
#include <system/string.h>

using namespace Aspose::Slides;
using namespace System;

auto presentation = MakeObject<Presentation>(u"sample.ppt");
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto frame = shapes->get_Count() > 0 ? AsCast<IOleObjectFrame>(shapes->idx_get(0)) : nullptr;
if (!frame || !frame->get_IsObjectLink())
{
    std::cout << "The first shape is not a linked OLE object." << std::endl;
    return;
}

std::wcout << L"Linked file: " << frame->get_LinkPathLong() << std::endl;
if (!String::IsNullOrEmpty(frame->get_LinkPathRelative()))
{
    std::wcout << L"Relative path: " << frame->get_LinkPathRelative() << std::endl;
}
```

## **OLE‑Objektdaten ändern**

{{% alert color="info" title="Note" %}}
Dieses Beispiel verwendet [Aspose.Cells für C++](https://docs.aspose.com/cells/cpp/), um die eingebettete Arbeitsmappe zu bearbeiten.
{{% /alert %}}

Das Beispiel erwartet eine eingebettete XLSX‑Arbeitsmappe in der ersten Form auf der ersten Folie. Es öffnet die Arbeitsmappe aus dem Speicher, schreibt ein Label und drei Werte in die Zellen E1:E4 im ersten Arbeitsblatt und speichert die Arbeitsmappe wieder im Speicher im XLSX‑Format. [SetEmbeddedData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/setembeddeddata/) ersetzt die im Frame gespeicherten Daten, sodass die bearbeiteten Zellen beim Öffnen der eingebetteten Arbeitsmappe verfügbar sind.

```cpp
#include "Aspose.Cells/Cell.h"
#include "Aspose.Cells/Cells.h"
#include "Aspose.Cells/Initializer.h"
#include "Aspose.Cells/OoxmlSaveOptions.h"
#include "Aspose.Cells/SaveFormat.h"
#include "Aspose.Cells/U16String.h"
#include "Aspose.Cells/Vector.h"
#include "Aspose.Cells/Workbook.h"
#include "Aspose.Cells/Worksheet.h"
#include "Aspose.Cells/WorksheetCollection.h"
#include <DOM/IOleEmbeddedDataInfo.h>
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Ole/OleEmbeddedDataInfo.h>
#include <iostream>
#include <system/smart_ptr.h>
#include <vector>

using namespace Aspose::Slides;
using namespace Aspose::Slides::DOM::Ole;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>(u"sample.pptx");
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto frame = shapes->get_Count() > 0 ? AsCast<IOleObjectFrame>(shapes->idx_get(0)) : nullptr;
if (!frame || frame->get_IsObjectLink())
{
    std::cout << "The first shape is not an embedded OLE object." << std::endl;
    return;
}

auto data = frame->get_EmbeddedData();
auto bytes = data ? data->get_EmbeddedFileData() : nullptr;
if (!bytes || bytes->get_Length() == 0)
{
    std::cout << "The frame contains no embedded file data." << std::endl;
    return;
}

auto extension = data->get_EmbeddedFileExtension().TrimStart(u'.');
if (!extension.Equals(u"xlsx", StringComparison::OrdinalIgnoreCase))
{
    std::cout << "The embedded file is not an XLSX workbook." << std::endl;
    return;
}

Aspose::Cells::Startup();
{
    Aspose::Cells::Vector<uint8_t> input(bytes->data().data(), bytes->get_Length());
    Aspose::Cells::Workbook workbook(input);
    auto cells = workbook.GetWorksheets().Get(0).GetCells();
    cells.Get(0, 4).PutValue(Aspose::Cells::U16String("E"));
    cells.Get(1, 4).PutValue(12);
    cells.Get(2, 4).PutValue(14);
    cells.Get(3, 4).PutValue(15);

    Aspose::Cells::OoxmlSaveOptions options(Aspose::Cells::SaveFormat::Xlsx);
    auto output = workbook.Save(options);
    auto updatedBytes = MakeArray<uint8_t>(std::vector<uint8_t>(output.GetData(), output.GetData() + output.GetLength()));
    auto updatedData = MakeObject<OleEmbeddedDataInfo>(updatedBytes, u"xlsx");
    frame->SetEmbeddedData(updatedData);
}
Aspose::Cells::Cleanup();

presentation->Save(u"output.pptx", SaveFormat::Pptx);
```

## **Andere Dateitypen in Folien einbetten**

Sie können auch HTML‑Dokumente, PDFs und ZIP‑Archive einbetten. Dieses Beispiel verwendet [AddOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addoleobjectframe/), um ein HTML‑Dokument und ein ZIP‑Archiv in separaten Frames auf der ersten Folie zu platzieren. Durch Aufruf von [set_IsObjectIcon](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_isobjecticon/) mit `true` wird jede Datei als Symbol angezeigt, das der Leser per Doppelklick in der zugehörigen Anwendung öffnen kann.

```cpp
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Ole/OleEmbeddedDataInfo.h>
#include <system/io/file.h>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::DOM::Ole;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::IO;

auto presentation = MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

auto htmlData = File::ReadAllBytes(u"sample.html");
auto htmlDataInfo = MakeObject<OleEmbeddedDataInfo>(htmlData, u"html");
auto htmlOleFrame = slide->get_Shapes()->AddOleObjectFrame(150, 120, 50, 50, htmlDataInfo);
htmlOleFrame->set_IsObjectIcon(true);

auto zipData = File::ReadAllBytes(u"sample.zip");
auto zipDataInfo = MakeObject<OleEmbeddedDataInfo>(zipData, u"zip");
auto zipOleFrame = slide->get_Shapes()->AddOleObjectFrame(150, 220, 50, 50, zipDataInfo);
zipOleFrame->set_IsObjectIcon(true);

presentation->Save(u"output.pptx", SaveFormat::Pptx);
```

## **Dateitypen für eingebettete Objekte festlegen**

Die Erweiterung in [OleEmbeddedDataInfo](https://reference.aspose.com/slides/cpp/aspose.slides.dom.ole/oleembeddeddatainfo/) beschreibt das Format der bereitgestellten Bytes. Wenn die erste Form auf der ersten Folie bereits ein ZIP‑Archiv mit falscher Erweiterung enthält, verwenden Sie [SetEmbeddedData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/setembeddeddata/), um den Typ zu korrigieren. Das Beispiel gibt die aktuelle Erweiterung aus und speichert dieselben Archiv‑Bytes mit der Erweiterung `zip`.

```cpp
#include <DOM/IOleEmbeddedDataInfo.h>
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <Ole/OleEmbeddedDataInfo.h>
#include <iostream>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::DOM::Ole;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>(u"sample.pptx");
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto frame = shapes->get_Count() > 0 ? AsCast<IOleObjectFrame>(shapes->idx_get(0)) : nullptr;
if (!frame || frame->get_IsObjectLink())
{
    std::cout << "The first shape is not an embedded OLE object." << std::endl;
    return;
}

auto data = frame->get_EmbeddedData();
auto bytes = data ? data->get_EmbeddedFileData() : nullptr;
if (!bytes || bytes->get_Length() == 0)
{
    std::cout << "The frame contains no embedded file data." << std::endl;
    return;
}

std::wcout << L"Current embedded file extension: " << data->get_EmbeddedFileExtension() << std::endl;
auto archiveData = MakeObject<OleEmbeddedDataInfo>(bytes, u"zip");
frame->SetEmbeddedData(archiveData);

presentation->Save(u"output.pptx", SaveFormat::Pptx);
```

## **Symbolbilder und Titel für eingebettete Objekte festlegen**

Um das Symbol für ein eingebettetes Objekt anzupassen, weisen Sie ein Bild aus der Bildsammlung der Präsentation dem Bild im von [get_SubstitutePictureFormat](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_substitutepictureformat/) zurückgegebenen Format zu und setzen Sie die Beschriftung mit [set_SubstitutePictureTitle](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_substitutepicturetitle/). Das Beispiel verwendet ein PNG‑Bild für die erste Form auf der ersten Folie und ruft [set_IsObjectIcon](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_isobjecticon/) mit `true` auf, um das Symbol und die Beschriftung anzuzeigen.

```cpp
#include <DOM/IImageCollection.h>
#include <DOM/IOleObjectFrame.h>
#include <DOM/IPictureFillFormat.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlidesPicture.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <iostream>
#include <system/io/file.h>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;
using namespace System::IO;

auto presentation = MakeObject<Presentation>(u"sample.pptx");
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto frame = shapes->get_Count() > 0 ? AsCast<IOleObjectFrame>(shapes->idx_get(0)) : nullptr;
if (!frame || frame->get_IsObjectLink())
{
    std::cout << "The first shape is not an embedded OLE object." << std::endl;
    return;
}

auto imageBytes = File::ReadAllBytes(u"image.png");
auto iconImage = presentation->get_Images()->AddImage(imageBytes);
frame->set_IsObjectIcon(true);
frame->get_SubstitutePictureFormat()->get_Picture()->set_Image(iconImage);
frame->set_SubstitutePictureTitle(u"Embedded workbook");

presentation->Save(u"output.pptx", SaveFormat::Pptx);
```

## **Verhindern, dass ein OLE‑Objekt‑Frame skaliert oder verschoben wird**

Wenn PowerPoint die Vorschau eines verknüpften Objekts aktualisiert, kann der Frame verschoben oder in der Größe geändert werden. Rufen Sie [set_UpdateAutomatic](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_updateautomatic/) mit `false` auf, um manuelle Aktualisierungen für diesen Link anzufordern. Das Beispiel wendet diese Einstellung auf die erste Form auf der ersten Folie an, wenn es sich um einen verknüpften OLE‑Frame handelt.

```cpp
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <iostream>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;
using namespace System;

auto presentation = MakeObject<Presentation>(u"sample.pptx");
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto frame = shapes->get_Count() > 0 ? AsCast<IOleObjectFrame>(shapes->idx_get(0)) : nullptr;
if (!frame || !frame->get_IsObjectLink())
{
    std::cout << "The first shape is not a linked OLE object." << std::endl;
    return;
}

frame->set_UpdateAutomatic(false);

presentation->Save(u"output.pptx", SaveFormat::Pptx);
```

## **Eingebettete Dateien extrahieren**

Lesen Sie [get_EmbeddedFileData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleembeddeddatainfo/get_embeddedfiledata/), um die Original‑Bytes zu extrahieren, und [get_EmbeddedFileExtension](https://reference.aspose.com/slides/cpp/aspose.slides/ioleembeddeddatainfo/get_embeddedfileextension/), um den Ausgabedateinamen zu bestimmen. Dieses Beispiel durchsucht die obersten Formen auf der ersten Folie, überspringt verknüpfte Objekte und schreibt jede eingebettete Datei in das aktuelle Verzeichnis. Der Shape‑Index unterscheidet Dateien mit derselben Erweiterung.

```cpp
#include <DOM/IOleEmbeddedDataInfo.h>
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/Presentation.h>
#include <iostream>
#include <system/io/file.h>
#include <system/io/path.h>
#include <system/smart_ptr.h>
#include <system/string.h>

using namespace Aspose::Slides;
using namespace System;
using namespace System::IO;

auto presentation = MakeObject<Presentation>(u"sample.pptx");
auto shapes = presentation->get_Slide(0)->get_Shapes();

auto extracted = 0;
for (auto index = 0; index < shapes->get_Count(); ++index)
{
    auto frame = AsCast<IOleObjectFrame>(shapes->idx_get(index));
    if (!frame || frame->get_IsObjectLink())
        continue;

    auto data = frame->get_EmbeddedData();
    auto bytes = data ? data->get_EmbeddedFileData() : nullptr;
    if (!bytes || bytes->get_Length() == 0)
    {
        std::cout << "Shape " << index << " contains no embedded file data." << std::endl;
        continue;
    }

    auto extension = data->get_EmbeddedFileExtension().TrimStart(u'.');
    auto path = Path::ChangeExtension(String::Format(u"OLE_object_{0}", index), extension);
    File::WriteAllBytes(path, bytes);
    ++extracted;
}

std::cout << "Extracted " << extracted << " embedded files." << std::endl;
```

## **Eingebettete und verknüpfte OLE‑Objekte auflisten**

Die Methode [get_ObjectProgId](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_objectprogid/) identifiziert den OLE‑Objekttyp, der mit einer Anwendung verknüpft ist. Beispiel: `Word.Document.12` identifiziert ein Word‑Dokument. Die Erweiterung der eingebetteten Datei ist ein separater Wert. Der ProgID allein kann das Format oder die Gültigkeit der gespeicherten Daten nicht bestätigen.

Das Beispiel durchsucht jede Folie in `sample.pptx` und folgt [IGroupShape::get_Shapes](https://reference.aspose.com/slides/cpp/aspose.slides/igroupshape/get_shapes/) in verschachtelte Gruppen. Für jedes [IOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/) gibt es die Foliennummer, den [Formnamen](https://reference.aspose.com/slides/cpp/aspose.slides/ishape/get_name/), [get_IsObjectLink](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_isobjectlink/) und die ursprüngliche ProgID aus. Eine unbekannte ProgID wird unverändert angezeigt. Eine leere ProgID lässt die letzte Spalte leer. Das Beispiel liest nur Metadaten, ohne den OLE‑Inhalt zu extrahieren, zu öffnen oder zu aktivieren.

```cpp
#include <DOM/IGroupShape.h>
#include <DOM/IOleObjectFrame.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/Presentation.h>
#include <iostream>
#include <system/smart_ptr.h>

using namespace Aspose::Slides;
using namespace System;

auto presentation = MakeObject<Presentation>(u"sample.pptx");

auto reportObjects = [](const auto& self, const SharedPtr<IShapeCollection>& shapes, int slideNumber) -> void
{
    for (auto index = 0; index < shapes->get_Count(); ++index)
    {
        auto shape = shapes->idx_get(index);
        if (auto frame = AsCast<IOleObjectFrame>(shape))
        {
            std::wcout << slideNumber << L" | " << shape->get_Name() << L" | " << std::boolalpha << frame->get_IsObjectLink() << L" | " << frame->get_ObjectProgId() << std::endl;
        }
        else if (auto group = AsCast<IGroupShape>(shape))
        {
            self(self, group->get_Shapes(), slideNumber);
        }
    }
};

std::wcout << L"Slide | Shape | IsObjectLink | ObjectProgId" << std::endl;
for (auto index = 0; index < presentation->get_Slides()->get_Count(); ++index)
{
    auto slide = presentation->get_Slide(index);
    reportObjects(reportObjects, slide->get_Shapes(), slide->get_SlideNumber());
}
```

## **FAQ**

**Was wird angezeigt, wenn ich ein OLE‑Objekt in PDF oder ein Bild exportiere?**

Der Export zeigt das Symbol oder das Vorschaubild, das auf der Folie sichtbar ist. Um das Erscheinungsbild zu steuern, setzen Sie vor dem Export eine benutzerdefinierte Vorschau. Um die eingebettete Datei als PDF‑Anhang beizufügen, rufen Sie [PdfOptions::set_IncludeOleData](https://reference.aspose.com/slides/cpp/aspose.slides.export/pdfoptions/set_includeoledata/) mit `true` auf. Diese Option ist standardmäßig deaktiviert. Siehe [Preserve Embedded OLE Files as PDF Attachments](/slides/de/cpp/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Wie kann ich verhindern, dass ein OLE‑Frame in PowerPoint versehentlich geändert wird?**

Wenden Sie [formbasierten Schutz](/slides/de/cpp/applying-protection-to-presentation/) an, um Aktionen wie Verschieben oder Skalieren des Frames zu beschränken.

**Warum verschiebt oder ändert ein verknüpftes Excel‑Objekt seine Größe, wenn ich die Präsentation öffne?**

PowerPoint kann die Vorschau anhand der Abmessungen des verknüpften Tabellenblattbereichs aktualisieren. Um die Abmessungen konsistent zu halten, passen Sie den Frame an den Bereich an oder skalieren Sie den Bereich auf einen festen Frame und stellen Sie eine passende Vorschau bereit. Siehe [Working Solution for Worksheet Resizing](/slides/de/cpp/working-solution-for-worksheet-resizing/).

**Kann eine PPTX‑Präsentation einen relativen Pfad für ein verknüpftes OLE‑Objekt speichern?**

Der relative Pfad ist nur im älteren PPT‑Format verfügbar. Für PPTX verwenden Sie einen vollständigen Pfad, auf den Empfänger zugreifen können, oder betten Sie die Datei in die Präsentation ein.