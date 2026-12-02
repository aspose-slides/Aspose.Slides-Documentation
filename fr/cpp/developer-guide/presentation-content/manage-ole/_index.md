---
title: Gérer les objets OLE dans les présentations en C++
linktitle: Gérer OLE
type: docs
weight: 40
url: /fr/cpp/manage-ole/
keywords:
- objet OLE
- Liaison et incorporation d'objets
- ajouter OLE
- incorporer OLE
- ajouter objet
- incorporer objet
- ajouter fichier
- incorporer fichier
- objet lié
- fichier lié
- modifier OLE
- icône OLE
- titre OLE
- extraire OLE
- extraire objet
- extraire fichier
- PowerPoint
- présentation
- C++
- Aspose.Slides
description: "Incorporez des fichiers, liez des classeurs Excel, mettez à jour les aperçus OLE et extrayez les fichiers incorporés des présentations PowerPoint avec Aspose.Slides pour C++."
---
## **Introduction**

Object Linking and Embedding (OLE) permet à une diapositive PowerPoint de contenir un objet créé dans une autre application, comme un graphique provenant d’un classeur Excel. Un objet incorporé stocke ses données dans la présentation. Un objet lié fait référence à un fichier externe.

PowerPoint peut afficher l’objet sous forme d’icône ou afficher un aperçu de son contenu. Un double‑clic sur l’objet l’active pour l’édition lorsque l’application associée est disponible. [Aspose.Slides for C++](https://products.aspose.com/slides/cpp/) représente à la fois les objets incorporés et liés sous la forme d’un [OleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/oleobjectframe/).

## **Ajouter des cadres d’objet OLE aux diapositives**

Pour incorporer un classeur Excel contenant un graphique, transmettez les octets du classeur et l’extension `xlsx` à [OleEmbeddedDataInfo](https://reference.aspose.com/slides/cpp/aspose.slides.dom.ole/oleembeddeddatainfo/). L’extension identifie le type de fichier afin que PowerPoint puisse sélectionner l’application associée. Dans cet exemple, [AddOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addoleobjectframe/) place le classeur sur la première diapositive et ajuste la taille du cadre pour couvrir la diapositive.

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

### **Ajouter des cadres d’objet OLE liés**

La surcharge liée de [AddOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addoleobjectframe/) accepte un identifiant de classe OLE et le chemin du fichier source. Ici, `Excel.Sheet.12` identifie un classeur Excel. L’exemple place un cadre de 200 × 150 points à 20 points du bord supérieur et du bord gauche de la première diapositive. Le classeur doit rester accessible au chemin stocké pour que PowerPoint puisse l’ouvrir.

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

## **Accéder aux cadres d’objet OLE**

Utilisez [get_EmbeddedData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_embeddeddata/) pour lire le fichier stocké dans un cadre OLE incorporé. Cet exemple examine la première forme de la première diapositive et affiche l’extension du fichier ainsi que le nombre d’octets lorsque les données incorporées sont disponibles.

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

### **Accéder aux propriétés du cadre d’objet OLE lié**

Pour un cadre lié, [get_IsObjectLink](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_isobjectlink/) renvoie `true` et [get_LinkPathLong](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_linkpathlong/) identifie le fichier source. L’exemple affiche le chemin stocké pour la première forme de la première diapositive. Une présentation PPT peut également stocker un chemin relatif dans [get_LinkPathRelative](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_linkpathrelative/), que l’exemple affiche lorsqu’il est disponible.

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

## **Modifier les données d’objet OLE**

{{% alert color="info" title="Note" %}}
Cet exemple utilise [Aspose.Cells for C++](https://docs.aspose.com/cells/cpp/) pour modifier le classeur incorporé.
{{% /alert %}}

L’exemple suppose qu’un classeur XLSX incorporé se trouve dans la première forme de la première diapositive. Il ouvre le classeur depuis la mémoire, écrit une étiquette et trois valeurs dans les cellules E1 :E4 de la première feuille de calcul, puis enregistre le classeur de nouveau en mémoire au format XLSX. [SetEmbeddedData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/setembeddeddata/) remplace les données stockées dans le cadre afin que les cellules modifiées soient disponibles lorsque le classeur incorporé est ouvert.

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

## **Incorporer d’autres types de fichiers dans les diapositives**

Vous pouvez également incorporer des documents HTML, des PDF et des archives ZIP. Cet exemple utilise [AddOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ishapecollection/addoleobjectframe/) pour placer un document HTML et une archive ZIP dans des cadres séparés sur la première diapositive. En appelant [set_IsObjectIcon](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_isobjecticon/) avec `true`, chaque fichier est affiché comme une icône que le lecteur peut double‑cliquer pour ouvrir dans l’application associée.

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

## **Définir les types de fichiers pour les objets incorporés**

L’extension dans [OleEmbeddedDataInfo](https://reference.aspose.com/slides/cpp/aspose.slides.dom.ole/oleembeddeddatainfo/) décrit le format des octets fournis. Si la première forme de la première diapositive contient déjà une archive ZIP avec une extension incorrecte, utilisez [SetEmbeddedData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/setembeddeddata/) pour corriger son type. L’exemple affiche l’extension actuelle et enregistre les mêmes octets d’archive avec l’extension `zip`.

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

## **Définir les images d’icône et les titres pour les objets incorporés**

Pour personnaliser l’icône d’un objet incorporé, attribuez une image de la collection d’images de la présentation à la picture au format renvoyé par [get_SubstitutePictureFormat](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_substitutepictureformat/) et définissez la légende avec [set_SubstitutePictureTitle](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_substitutepicturetitle/). L’exemple utilise une image PNG pour la première forme de la première diapositive et appelle [set_IsObjectIcon](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_isobjecticon/) avec `true` pour afficher l’icône et la légende.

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

## **Empêcher le redimensionnement et le repositionnement d’un cadre d’objet OLE**

Lorsque PowerPoint actualise l’aperçu d’un objet lié, le cadre peut se déplacer ou changer de taille. Appelez [set_UpdateAutomatic](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/set_updateautomatic/) avec `false` pour demander des mises à jour manuelles de ce lien. L’exemple applique ce réglage à la première forme de la première diapositive lorsqu’il s’agit d’un cadre OLE lié.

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

## **Extraire les fichiers incorporés**

Lisez [get_EmbeddedFileData](https://reference.aspose.com/slides/cpp/aspose.slides/ioleembeddeddatainfo/get_embeddedfiledata/) pour extraire les octets d’origine et [get_EmbeddedFileExtension](https://reference.aspose.com/slides/cpp/aspose.slides/ioleembeddeddatainfo/get_embeddedfileextension/) pour nommer le fichier de sortie. Cet exemple parcourt les formes de niveau supérieur sur la première diapositive, ignore les objets liés et écrit chaque fichier incorporé dans le répertoire courant. L’index de forme distingue les fichiers ayant la même extension.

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

## **Lister les objets OLE incorporés et liés**

La méthode [get_ObjectProgId](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_objectprogid/) identifie le type d’objet OLE associé à une application. Par exemple, `Word.Document.12` identifie un document Word. L’extension du fichier incorporé est une valeur distincte. Le ProgID seul ne peut pas confirmer le format ou la validité des données stockées.

L’exemple parcourt chaque diapositive de `sample.pptx` et suit [IGroupShape::get_Shapes](https://reference.aspose.com/slides/cpp/aspose.slides/igroupshape/get_shapes/) dans les groupes imbriqués. Pour chaque [IOleObjectFrame](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/), il affiche le numéro de diapositive, le [shape name](https://reference.aspose.com/slides/cpp/aspose.slides/ishape/get_name/), [get_IsObjectLink](https://reference.aspose.com/slides/cpp/aspose.slides/ioleobjectframe/get_isobjectlink/) et le ProgID d’origine. Un ProgID inconnu apparaît tel quel. Un ProgID vide laisse la dernière colonne vide. L’exemple ne lit que les métadonnées, sans extraire, ouvrir ou activer le contenu OLE.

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

**Que se passe-t-il lorsqu’on exporte un objet OLE en PDF ou en image ?**

L’export montre l’icône ou l’image d’aperçu visible sur la diapositive. Pour contrôler son apparence, définissez un aperçu personnalisé avant d’exporter. Pour inclure le fichier incorporé en tant que pièce jointe PDF, appelez [PdfOptions::set_IncludeOleData](https://reference.aspose.com/slides/cpp/aspose.slides.export/pdfoptions/set_includeoledata/) avec `true`. Cette option est désactivée par défaut. Voir [Preserve Embedded OLE Files as PDF Attachments](/slides/fr/cpp/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Comment empêcher les modifications accidentelles d’un cadre OLE dans PowerPoint ?**

Appliquez les [shape-level locks](/slides/fr/cpp/applying-protection-to-presentation/) pour restreindre des actions telles que le déplacement ou le redimensionnement du cadre.

**Pourquoi un objet Excel lié se déplace‑t‑il ou change‑t‑il de taille lorsque j’ouvre la présentation ?**

PowerPoint peut actualiser l’aperçu en utilisant les dimensions de la plage de la feuille de calcul liée. Pour garder les dimensions cohérentes, adaptez le cadre à la plage ou redimensionnez la plage à un cadre fixe et fournissez un aperçu correspondant. Voir [Working Solution for Worksheet Resizing](/slides/fr/cpp/working-solution-for-worksheet-resizing/).

**Une présentation PPTX peut‑elle stocker un chemin relatif pour un objet OLE lié ?**

Le chemin relatif n’est disponible que dans l’ancien format PPT. Pour PPTX, utilisez un chemin complet accessible aux destinataires ou incorporez le fichier dans la présentation.