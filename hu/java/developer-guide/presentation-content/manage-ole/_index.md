---
title: OLE-objektumok kezelése prezentációkban Java-ban
linktitle: OLE kezelése
type: docs
weight: 40
url: /hu/java/manage-ole/
keywords:
- OLE objektum
- Objektum összekapcsolás és beágyazás
- OLE hozzáadása
- OLE beágyazása
- objektum hozzáadása
- objektum beágyazása
- fájl hozzáadása
- fájl beágyazása
- hivatkozott objektum
- hivatkozott fájl
- OLE módosítása
- OLE ikon
- OLE cím
- OLE kinyerése
- objektum kinyerése
- fájl kinyerése
- PowerPoint
- prezentáció
- Java
- Aspose.Slides
description: "Fájlok beágyazása, Excel-munkafüzetek hivatkozása, OLE előnézetek frissítése és beágyazott fájlok kinyerése PowerPoint-prezentációkból az Aspose.Slides for Java segítségével."
---
## **Introduction**

Az Object Linking and Embedding (OLE) lehetővé teszi, hogy egy PowerPoint-dián egy másik alkalmazásban létrehozott objektum legyen, például egy Excel-munkafüzetből származó diagram. A beágyazott objektum adatait a prezentáció tárolja. A hivatkozott objektum egy külső fájlra mutat.

A PowerPoint megjelenítheti az objektumot ikonként vagy előnézetet mutathat a tartalmáról. Az objektum dupla‑kattintással aktiválható szerkesztéshez, ha a kapcsolódó alkalmazás elérhető. [Aspose.Slides for Java](https://products.aspose.com/slides/java/) a beágyazott és a hivatkozott objektumokat egy [OleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/oleobjectframe/) formájában reprezentálja.

## **Add OLE Object Frames to Slides**

Excel-munkafüzet beágyazásához diagrammal adja át a munkafüzet bájtjait és a `xlsx` kiterjesztést a [OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/)-nek. A kiterjesztés azonosítja a fájltípust, így a PowerPoint kiválaszthatja a megfelelő alkalmazást. Ebben a példában a [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) elhelyezi a munkafüzetet az első dián, és méretezi a keretet a dia lefedésére.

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

### **Add Linked OLE Object Frames**

A [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-java.lang.String-java.lang.String-) hivatkozott változata egy OLE osztályazonosítót és a forrásfájl elérési útját várja. Itt a `Excel.Sheet.12` egy Excel-munkafüzetet azonosít. A példa egy 200 × 150 pont méretű keretet helyez el az első dia bal‑felső sarkától 20 pont távolságra. A munkafüzetnek az elmentett útvonalon elérhetőnek kell maradnia ahhoz, hogy a PowerPoint megnyithassa.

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

## **Access OLE Object Frames**

Használja a [getEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getEmbeddedData--) metódust a beágyazott OLE-keretben tárolt fájl olvasásához. Ez a példa az első dia első alakzatát vizsgálja, és kiírja a fájlkiterjesztést és a bájtok számát, ha beágyazott adat elérhető.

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

### **Access Linked OLE Object Frame Properties**

Hivatkozott keret esetén az [isObjectLink](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#isObjectLink--) true értéket ad, a [getLinkPathLong](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getLinkPathLong--) pedig a forrásfájl elérési útját adja vissza. A példa kiírja az első dia első alakzatának tárolt útvonalát. Egy PPT prezentáció relatív útvonalat is tárolhat, amelyet a [getLinkPathRelative](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getLinkPathRelative--) olvas be, és ha elérhető, kiírja.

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

## **Change OLE Object Data**

{{% alert color="info" title="Note" %}}

Ez a példa a [Aspose.Cells for Java](https://docs.aspose.com/cells/java/) segítségével szerkeszti a beágyazott munkafüzetet.

{{% /alert %}}

A példa egy beágyazott XLSX munkafüzetet vár az első dia első alakzatában. A munkafüzetet memóriából nyitja meg, egy címkét és három értéket ír az E1:E4 cellákba az első munkalapon, majd visszaírja a munkafüzetet memóriába XLSX formátumban. A [setEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) felülírja a keretben tárolt adatot, így a szerkesztett cellák elérhetők a beágyazott munkafüzet megnyitásakor.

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

## **Embed Other File Types in Slides**

HTML-dokumentumokat, PDF‑eket és ZIP‑archívumokat is be lehet ágyazni. Ez a példa a [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) használatával helyez el egy HTML-dokumentumot és egy ZIP‑archívumot külön keretekben az első dián. A [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) `true` értékkel való hívása ikonként jeleníti meg az egyes fájlokat, amelyre a felhasználó dupla‑kattintással megnyithatja a hozzárendelt alkalmazásban.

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

## **Set File Types for Embedded Objects**

Az [OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/) kiterjesztése határozza meg a megadott bájtok formátumát. Ha az első dia első alakzata már egy ZIP‑archívumot tartalmaz helytelen kiterjesztéssel, a [setEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) használatával javítható a típus. A példa kiírja a jelenlegi kiterjesztést, és ugyanazokat a bájtokat menti a `zip` kiterjesztéssel.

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

## **Set Icon Images and Titles for Embedded Objects**

Az beágyazott objektum ikonjának testreszabásához rendelje hozzá a prezentáció képtárából egy képet a [getSubstitutePictureFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getSubstitutePictureFormat--) által visszaadott képformátumon keresztül, és a címet állítsa be a [setSubstitutePictureTitle](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setSubstitutePictureTitle-java.lang.String-) metódussal. A példa egy PNG‑képet használ az első dia első alakzatához, és a [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) `true` értékkel hívja meg, hogy az ikon és a felirat megjelenjen.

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

## **Prevent an OLE Object Frame from Being Resized and Repositioned**

Amikor a PowerPoint frissíti egy hivatkozott objektum előnézetét, a keret elmozdulhat vagy mérete megváltozhat. Hívja meg a [setUpdateAutomatic](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setUpdateAutomatic-boolean-) `false` értékkel, hogy manuális frissítést kérjen az adott hivatkozáshoz. A példa ezt a beállítást alkalmazza az első dia első alakzatára, ha az egy hivatkozott OLE‑keret.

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

## **Extract Embedded Files**

Olvassa a [getEmbeddedFileData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileData--) metódust az eredeti bájtok kinyeréséhez, és a [getEmbeddedFileExtension](https://reference.aspose.com/slides/java/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileExtension--) adja vissza a kimenet kiterjesztését. Ez a példa az első dia felső szintű alakzatait pásztázza, kihagyja a hivatkozott objektumokat, és minden beágyazott fájlt a jelenlegi könyvtárba ír. Az alakzat indexe megkülönbözteti az azonos kiterjesztésű fájlokat.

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

## **List Embedded and Linked OLE Objects**

A [getObjectProgId](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getObjectProgId--) metódus azonosítja az OLE‑objektum típusát, amely egy alkalmazáshoz van társítva. Például a `Word.Document.12` egy Word‑dokumentumot jelöl. A beágyazott fájl kiterjesztése egy külön érték. A ProgID önmagában nem igazolhatja a tárolt adat formátumát vagy érvényességét.

A példa minden diát átnézi a `sample.pptx` fájlban, és az [IGroupShape.getShapes](https://reference.aspose.com/slides/java/com.aspose.slides/igroupshape/#getShapes--) segítségével bejárja a csoportos alakzatokat. Minden [IOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/) esetén kiírja a dia számát, a [shape name](https://reference.aspose.com/slides/java/com.aspose.slides/ishape/#getName--) értékét, az [isObjectLink](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#isObjectLink--) állapotát és az eredeti ProgID‑t. Ismeretlen ProgID esetén a tárolt érték kerül kiírásra. Üres ProgID esetén az utolsó oszlop üres marad. A példa csak metaadatot olvas, nem bontja ki, nyitja meg vagy aktiválja az OLE‑tartalmat.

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

## **FAQ**

**Mi jelenik meg, ha egy OLE‑objektumot PDF‑be vagy képbe exportálok?**

Az export a dián látható ikont vagy előnézeti képet mutatja. A megjelenés szabályozásához exportálás előtt állítson be egy egyéni előnézetet. Ha a beágyazott fájlt PDF‑csatolmányként szeretné szerepeltetni, hívja a [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/java/com.aspose.slides/pdfoptions/#setIncludeOleData-boolean-) `true` értékével. Ez az opció alapértelmezés szerint ki van kapcsolva. Lásd a [Preserve Embedded OLE Files as PDF Attachments](/slides/hu/java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments) részt.

**Hogyan akadályozhatom meg a véletlen módosításokat egy OLE‑kereten a PowerPointban?**

Alkalmazzon [shape-level locks](/slides/hu/java/applying-protection-to-presentation/) beállítást a keret mozgatásának vagy átméretezésének korlátozására.

**Miért mozdul el vagy változik mérete egy hivatkozott Excel‑objektumnak a prezentáció megnyitásakor?**

A PowerPoint a hivatkozott munkalap tartományának méretei alapján frissítheti az előnézetet. A méretek állandósságának biztosításához illessze a keretet a tartományra, vagy méretezze a tartományt egy fix keretre, és biztosítson megfelelő előnézetet. Lásd a [Working Solution for Worksheet Resizing](/slides/hu/java/working-solution-for-worksheet-resizing/) cikket.

**Tárolhat-e egy PPTX‑prezentáció relatív útvonalat egy hivatkozott OLE‑objektumhoz?**

A relatív útvonal csak a régebbi PPT‑formátumban érhető el. PPTX esetén használjon teljes útvonalat, amelyhez a címzett hozzáfér, vagy ágyazza be a fájlt a prezentációba.