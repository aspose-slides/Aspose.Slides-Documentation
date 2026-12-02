---
title: OLE objektumok kezelése prezentációkban Androidon
linktitle: OLE kezelése
type: docs
weight: 40
url: /hu/androidjava/manage-ole/
keywords:
- OLE objektum
- Objektum-hivatkozás és beágyazás
- OLE hozzáadása
- OLE beágyazása
- objektum hozzáadása
- objektum beágyazása
- fájl hozzáadása
- fájl beágyazása
- linkelt objektum
- linkelt fájl
- OLE módosítása
- OLE ikon
- OLE cím
- OLE kinyerése
- objektum kinyerése
- fájl kinyerése
- PowerPoint
- prezentáció
- Android
- Java
- Aspose.Slides
description: "Fájlok beágyazása, Excel-munkafüzetek linkelése, OLE előnézetek frissítése, és beágyazott fájlok kinyerése PowerPoint prezentációkból az Aspose.Slides for Android via Java használatával."
---
## **Bevezetés**

Az Object Linking and Embedding (OLE) lehetővé teszi, hogy egy PowerPoint-diára egy másik alkalmazásban létrehozott objektum kerüljön, például egy Excel-munkafüzetből származó diagram. A beágyazott objektum az adatokat a prezentációban tárolja. A linkelt objektum egy külső fájlra hivatkozik.

A PowerPoint megjelenítheti az objektumot ikonként vagy mutathat egy előnézetet a tartalmáról. Az objektum duplán kattintva aktiválódik szerkesztésre, ha a kapcsolódó alkalmazás elérhető. [Aspose.Slides for Android via Java](https://products.aspose.com/slides/androidjava/) a beágyazott és a linkelt objektumokat egyaránt [OleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleobjectframe/) formájában ábrázolja.

## **OLE objektumkeretek hozzáadása diákhoz**

Egy diagrammal ellátott Excel-munkafüzet beágyazásához adja át a munkafüzet bájtjait és az `xlsx` kiterjesztést a [OleEmbeddedDataInfo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleembeddeddatainfo/) számára. A kiterjesztés azonosítja a fájltípust, hogy a PowerPoint kiválaszthassa a megfelelő alkalmazást. Ebben a példában a [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) a munkafüzetet az első diára helyezi, és a keretet úgy méretezi, hogy lefedje a diát.

```java
import com.aspose.slides.*;
import java.io.DataInputStream;
import java.io.File;
import java.io.FileInputStream;
import com.aspose.slides.android.SizeF;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);
    SizeF slideSize = presentation.getSlideSize().getSize();

    File bookFile = new File("book.xlsx");
    byte[] bytes = new byte[(int) bookFile.length()];
    try (DataInputStream input = new DataInputStream(new FileInputStream(bookFile))) {
        input.readFully(bytes);
    }
    OleEmbeddedDataInfo data = new OleEmbeddedDataInfo(bytes, "xlsx");
    slide.getShapes().addOleObjectFrame(0, 0, slideSize.getWidth(), slideSize.getHeight(), data);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

### **Linkelt OLE objektumkeretek hozzáadása**

A [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-java.lang.String-java.lang.String-) linkelt változata OLE osztályazonosítót és a forrásfájl útvonalát várja. Itt a `Excel.Sheet.12` egy Excel-munkafüzetet azonosít. A példa egy 200 × 150 pontos keretet helyez el, amely 20 ponttal van a felső és bal szélétől az első dián. A munkafüzetnek hozzáférhetőnek kell maradnia a tárolt útvonalon, hogy a PowerPoint megnyithassa.

```java
import com.aspose.slides.*;
import java.io.File;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    String workbookPath = new File("book.xlsx").getCanonicalPath();
    slide.getShapes().addOleObjectFrame(20, 20, 200, 150, "Excel.Sheet.12", workbookPath);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **OLE objektumkeretek elérése**

Használja a [getEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getEmbeddedData--) metódust beágyazott OLE keretben tárolt fájl olvasásához. Ez a példa az első dián az első alakzatot vizsgálja, és kiírja a fájl kiterjesztését és a bájtok számát, ha beágyazott adat elérhető.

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

### **Linkelt OLE objektumkeret tulajdonságainak elérése**

Egy linkelt keret esetén a [isObjectLink](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#isObjectLink--) true értéket ad vissza, és a [getLinkPathLong](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getLinkPathLong--) azonosítja a forrásfájlt. A példa kiírja az első dián az első alakzat tárolt útvonalát. Egy PPT prezentáció relatív útvonalat is tárolhat, amelyet a példa a [getLinkPathRelative](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getLinkPathRelative--) segítségével olvas, és ha elérhető, kiír.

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

## **OLE objektum adatainak módosítása**

{{% alert color="info" title="Note" %}}
Ez a példa a [Aspose.Cells for Android via Java](https://docs.aspose.com/cells/androidjava/) használatával szerkeszti a beágyazott munkafüzetet.
{{% /alert %}}

A példa egy beágyazott XLSX munkafüzetet vár az első dián az első alakzatban. A munkafüzetet memóriából nyitja meg, egy címkét és három értéket ír a E1:E4 cellákba az első munkalapon, majd visszaírja a munkafüzetet memóriába XLSX formátumban. A [setEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) lecseréli a keretben tárolt adatot, hogy a szerkesztett cellák elérhetőek legyenek a beágyazott munkafüzet megnyitásakor.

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

## **Más fájltípusok beágyazása diákba**

HTML dokumentumokat, PDF-eket és ZIP archívumokat is be lehet ágyazni. Ez a példa a [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) használatával helyez el egy HTML dokumentumot és egy ZIP archívumot külön keretekben az első dián. A [setObjectIcon](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) `true` értékkel történő meghívása minden fájlt ikonként jelenít meg, amelyet a felhasználó duplán kattintva megnyithat a kapcsolódó alkalmazásban.

```java
import com.aspose.slides.*;
import java.io.DataInputStream;
import java.io.File;
import java.io.FileInputStream;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    File htmlFile = new File("sample.html");
    byte[] htmlBytes = new byte[(int) htmlFile.length()];
    try (DataInputStream input = new DataInputStream(new FileInputStream(htmlFile))) {
        input.readFully(htmlBytes);
    }
    OleEmbeddedDataInfo htmlData = new OleEmbeddedDataInfo(htmlBytes, "html");
    IOleObjectFrame htmlFrame = slide.getShapes().addOleObjectFrame(150, 120, 50, 50, htmlData);
    htmlFrame.setObjectIcon(true);

    File zipFile = new File("sample.zip");
    byte[] zipBytes = new byte[(int) zipFile.length()];
    try (DataInputStream input = new DataInputStream(new FileInputStream(zipFile))) {
        input.readFully(zipBytes);
    }
    OleEmbeddedDataInfo zipData = new OleEmbeddedDataInfo(zipBytes, "zip");
    IOleObjectFrame zipFrame = slide.getShapes().addOleObjectFrame(150, 220, 50, 50, zipData);
    zipFrame.setObjectIcon(true);

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Fájltípusok beállítása beágyazott objektumokhoz**

Az [OleEmbeddedDataInfo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleembeddeddatainfo/) kiterjesztése leírja a megadott bájtok formátumát. Ha az első dián az első alakzat már egy ZIP archívumot tartalmaz helytelen kiterjesztéssel, a [setEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) használatával javítható a típus. A példa kiírja a jelenlegi kiterjesztést, és ugyanazt az archívumot `zip` kiterjesztéssel menti.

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

## **Ikonképek és címek beállítása beágyazott objektumokhoz**

A beágyazott objektum ikonjának testreszabásához rendeljen egy képet a prezentáció képgyűjteményéből a [getSubstitutePictureFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getSubstitutePictureFormat--) által visszaadott képformátumon keresztül, és állítsa be a feliratot a [setSubstitutePictureTitle](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setSubstitutePictureTitle-java.lang.String-) segítségével. A példa egy PNG képet használ az első dián az első alakzatra, és a [setObjectIcon](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) `true` hívásával jeleníti meg az ikont és a feliratot.

```java
import com.aspose.slides.*;
import java.io.DataInputStream;
import java.io.File;
import java.io.FileInputStream;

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

    File imageFile = new File("image.png");
    byte[] imageBytes = new byte[(int) imageFile.length()];
    try (DataInputStream input = new DataInputStream(new FileInputStream(imageFile))) {
        input.readFully(imageBytes);
    }
    IPPImage iconImage = presentation.getImages().addImage(imageBytes);
    frame.setObjectIcon(true);
    frame.getSubstitutePictureFormat().getPicture().setImage(iconImage);
    frame.setSubstitutePictureTitle("Embedded workbook");

    presentation.save("output.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Olyan módon megakadályozni egy OLE keret átméretezését és áthelyezését**

Amikor a PowerPoint frissíti egy linkelt objektum előnézetét, a keret elmozdulhat vagy átmérő változhat. A [setUpdateAutomatic](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setUpdateAutomatic-boolean-) `false` értékkel való meghívása manuális frissítést kér a linkhez. A példa ezt a beállítást alkalmazza az első dián az első alakzatra, ha az egy linkelt OLE keret.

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

## **Beágyazott fájlok kinyerése**

Olvassa a [getEmbeddedFileData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileData--) metódust az eredeti bájtok kinyeréséhez, és a [getEmbeddedFileExtension](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileExtension--) segítségével adja meg a kimenet nevét. Ez a példa az első dián a legfelső szintű alakzatokat vizsgálja, kihagyja a linkelt objektumokat, és minden beágyazott fájlt a jelenlegi könyvtárba ír. Az alakzat indexe megkülönbözteti az azonos kiterjesztésű fájlokat.

```java
import com.aspose.slides.*;
import java.io.FileOutputStream;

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
        try (FileOutputStream output = new FileOutputStream(fileName)) {
            output.write(bytes);
        }
        extracted++;
    }

    System.out.printf("Extracted %d embedded files.%n", extracted);
} finally {
    presentation.dispose();
}
```

## **Beágyazott és linkelt OLE objektumok felsorolása**

A [getObjectProgId](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getObjectProgId--) metódus azonosítja az alkalmazáshoz kapcsolódó OLE objektum típusát. Például a `Word.Document.12` egy Word dokumentumot azonosít. A beágyazott fájl kiterjesztése egy külön érték. A ProgID önmagában nem tudja megerősíteni a tárolt adat formátumát vagy érvényességét.

A példa minden diát átvizsgál a `sample.pptx` fájlban, és a [IGroupShape.getShapes](https://reference.aspose.com/slides/androidjava/com.aspose.slides/igroupshape/#getShapes--) segítségével bejárja a beágyazott csoportokat. Minden [IOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/) esetén kiírja a diaszámot, a [shape name](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishape/#getName--) értékét, az [isObjectLink](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#isObjectLink--) állapotát, és az eredeti ProgID-t. Egy ismeretlen ProgID úgy jelenik meg, ahogy tárolva van. Egy üres ProgID esetén az utolsó oszlop üres marad. A példa csak a metaadatokat olvassa, nem nyeri ki, nyitja meg vagy aktiválja az OLE tartalmat.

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

**Mi jelenik meg, amikor OLE objektumot exportálok PDF-be vagy képre?**

Az exportálás a dián látható ikont vagy előnézeti képet jeleníti meg. A megjelenés szabályozásához exportálás előtt állítson be egy egyéni előnézetet. A beágyazott fájl PDF mellékletként való belefoglalásához hívja meg a [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/pdfoptions/#setIncludeOleData-boolean-) metódust `true` értékkel. Ez a beállítás alapértelmezés szerint le van tiltva. Lásd a [Preserve Embedded OLE Files as PDF Attachments](/slides/hu/androidjava/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments) cikket.

**Hogyan akadályozhatom meg a véletlen változtatásokat egy OLE kereten a PowerPointban?**

Alkalmazzon [alakzat szintű zárolásokat](/slides/hu/androidjava/applying-protection-to-presentation/), hogy korlátozza a keret mozgatását vagy átméretezését.

**Miért mozdul el vagy változik a mérete egy linkelt Excel objektumnak, amikor megnyitom a prezentációt?**

A PowerPoint a linkelt munkalap tartomány méretei alapján frissítheti az előnézetet. A méretek konzisztens megtartásához illessze a keretet a tartományhoz, vagy méretezze a tartományt egy rögzített keretre, és biztosítson hozzá illeszkedő előnézetet. Lásd a [Working Solution for Worksheet Resizing](/slides/hu/androidjava/working-solution-for-worksheet-resizing/) cikket.

**Tárolhat egy PPTX prezentáció relatív útvonalat egy linkelt OLE objektumhoz?**

A relatív útvonal csak a régebbi PPT formátumban érhető el. PPTX esetén használjon teljes útvonalat, amelyhez a címzettek hozzáférhetnek, vagy ágyazza be a fájlt a prezentációba.