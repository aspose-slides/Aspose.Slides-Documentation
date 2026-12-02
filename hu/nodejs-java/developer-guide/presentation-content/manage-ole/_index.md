---
title: OLE objektumok kezelése prezentációkban JavaScript segítségével
linktitle: OLE kezelése
type: docs
weight: 40
url: /hu/nodejs-java/manage-ole/
keywords:
- OLE objektum
- Objektum hivatkozás és beágyazás
- OLE hozzáadása
- OLE beágyazása
- objektum hozzáadása
- objektum beágyazása
- fájl hozzáadása
- fájl beágyazása
- kapcsolt objektum
- kapcsolt fájl
- OLE módosítása
- OLE ikon
- OLE cím
- OLE kinyerése
- objektum kinyerése
- fájl kinyerése
- PowerPoint
- prezentáció
- Node.js
- JavaScript
- Aspose.Slides
description: "Fájlok beágyazása, Excel munkafüzetek hivatkozása, OLE előnézetek frissítése, és beágyazott fájlok kinyerése PowerPoint prezentációkból az Aspose.Slides for Node.js via Java segítségével."
---
## **Bevezetés**

Az Object Linking and Embedding (OLE) lehetővé teszi, hogy egy PowerPoint-diára egy másik alkalmazásban (például egy Excel-munkafüzetből származó diagram) létrehozott objektum kerüljön. A beágyazott objektum adatait a bemutató tárolja. A kapcsolt objektum egy külső fájlra hivatkozik.

A PowerPoint megjelenítheti az objektumot ikonként vagy előnézeti képként. Az objektum dupla kattintással szerkeszthetővé válik, ha a hozzátartozó alkalmazás elérhető. **[Aspose.Slides for Node.js via Java](https://products.aspose.com/slides/nodejs-java/)** a beágyazott és a kapcsolt objektumokat **[OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/)**‑ként reprezentálja.

## **OLE objektumkeretek hozzáadása a diákhoz**

Egy diagramot tartalmazó Excel-munkafüzet beágyazásához adja át a munkafüzet bájtjait és az `xlsx` kiterjesztést a **[OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/)**‑nek. A kiterjesztés határozza meg a fájltípust, így a PowerPoint a megfelelő alkalmazást tudja kiválasztani. Ebben a példában a **[addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame)** az első diára helyezi a munkafüzetet, és a keretet úgy méretezi, hogy lefedje a diát.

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

### **Kapcsolt OLE objektumkeretek hozzáadása**

A **[addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame)** kapcsolt túlterhelése OLE osztályazonosítót és a forrásfájl útvonalát várja. Itt a `Excel.Sheet.12` egy Excel-munkafüzetet azonosít. A példa egy 200 × 150 pont méretű keretet helyez el 20 pont távolságra a felső és bal szélétől az első dián. A munkafüzettel a megadott útvonalon folyamatosan hozzáférhetőnek kell maradnia ahhoz, hogy a PowerPoint megnyithassa.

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

## **OLE objektumkeretek elérése**

A **[getEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getEmbeddedData)**‑t használva olvasható a beágyazott OLE-keretben tárolt fájl. Ez a példa az első dián lévő első alakzatot vizsgálja, és kiírja a fájl kiterjesztését és bájtszámát, ha beágyazott adat érhető el.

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

### **Kapcsolt OLE objektumkeret tulajdonságainak elérése**

Kapcsolt keret esetén a **[isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink)** igazat ad vissza, a **[getLinkPathLong](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathLong)** pedig megadja a forrásfájl elérési útját. A példa kiírja az első dián lévő első alakzat tárolt útvonalát. A PPT bemutató relatív útvonalat is tárolhat, amelyet a **[getLinkPathRelative](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathRelative)** olvas be, ha rendelkezésre áll.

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

## **OLE objektum adatának módosítása**

{{% alert color="info" title="Note" %}}
Ez a példa a **[Aspose.Cells for Java](https://docs.aspose.com/cells/java/)**‑t használja a beágyazott munkafüzet szerkesztéséhez. Helyezze a **aspose-cells.jar** fájlt a munkakönyvtárba, hogy a példa hozzá tudja adni a classpath‑hoz, mielőtt betölti az Aspose.Slides‑t.
{{% /alert %}}

A példa egy beágyazott XLSX munkafüzetet vár az első dián lévő első alakzaton. A munkafüzetet memóriából nyitja meg, az első munkalap E1:E4 celláiba ír egy címkét és három értéket, majd visszaírja a munkafüzetet memóriába XLSX formátumban. A **[setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData)** felülírja a keretben tárolt adatot, így a szerkesztett cellák elérhetők lesznek, amikor a beágyazott munkafüzetet megnyitják.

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

## **Más fájltípusok beágyazása a diákba**

Beágyazhat HTML-dokumentumokat, PDF‑eket és ZIP‑archívumokat is. Ez a példa a **[addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame)**‑t használja egy HTML‑dokumentum és egy ZIP‑archívum elhelyezésére külön keretekben az első dián. A **[setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon)** `true` értékkel történő meghívása minden fájlt ikonként jelenít meg, amelyre a felhasználó dupla kattintással nyithatja meg a kapcsolódó alkalmazásban.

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

## **Beágyazott objektumok fájltípusainak beállítása**

A **[OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/)**‑ben megadott kiterjesztés leírja a megadott bájtok formátumát. Ha az első dián lévő első alakzat már egy ZIP‑archívumot tartalmaz helytelen kiterjesztéssel, a **[setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData)**‑vel javítható a típus. A példa kiírja a jelenlegi kiterjesztést, és ugyanazt az archívumot a `zip` kiterjesztéssel menti.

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

## **Ikonképek és címek beállítása a beágyazott objektumokhoz**

Az ikon testreszabásához rendelje a prezentáció képgyűjteményéből származó képet a **[getSubstitutePictureFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat)** által visszaadott képformátumhoz, és a címet a **[setSubstitutePictureTitle](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle)**‑vel állítsa be. A példa egy PNG‑képet használ az első dián lévő első alakzatra, és a **[setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon)** `true`‑val hívja meg, hogy az ikon és a felirat megjelenjen.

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

## **Olyan OLE objektumkeret megakadályozása, hogy méretezve vagy áthelyezve legyen**

Amikor a PowerPoint frissíti egy kapcsolt objektum előnézetét, a keret elmozdulhat vagy mérete változhat. A **[setUpdateAutomatic](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setUpdateAutomatic)** `false` értékkel történő meghívása manuális frissítést kér a hivatkozásra. A példa ezt a beállítást alkalmazza az első dián lévő első alakzatra, ha az egy kapcsolt OLE keret.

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

## **Beágyazott fájlok kinyerése**

Olvassa a **[getEmbeddedFileData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData)**‑t az eredeti bájtok kinyeréséhez, és a **[getEmbeddedFileExtension](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension)**‑et a kimenet nevének meghatározásához. A példa az első dia felső szintű alakzatait vizsgálja, kihagyja a kapcsolt objektumokat, és minden beágyazott fájlt a jelenlegi könyvtárba ír. Az alakzat indexe megkülönbözteti a ugyanazon kiterjesztésű fájlokat.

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

## **Beágyazott és kapcsolt OLE objektumok listázása**

A **[getObjectProgId](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getObjectProgId)** metódus azonosítja az OLE objektum típusát, amely egy alkalmazáshoz kapcsolódik. Például a `Word.Document.12` egy Word dokumentumot jelent. A beágyazott fájl kiterjesztése külön érték. A ProgID önmagában nem bizonyítja a tárolt adat formátumát vagy érvényességét.

A példa minden diát átnézi a `sample.pptx` fájlban, és a **[GroupShape.getShapes](https://reference.aspose.com/slides/nodejs-java/aspose.slides/groupshape/#getShapes)**‑t használja a beágyazott csoportokban való mélységi bejáráshoz. Minden **[OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/)**‑nél kiírja a dia számát, a **[shape name](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getName)**‑t, az **[isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink)** értékét és az eredeti ProgID‑t. Ismeretlen ProgID úgy jelenik meg, ahogy tárolva van. Üres ProgID esetén az utolsó oszlop üres marad. A példa csak metaadatokat olvas, nem von ki, nyit meg vagy aktiválja az OLE tartalmat.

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

## **GYIK**

**Mi jelenik meg, amikor OLE objektumot exportálok PDF‑re vagy képre?**

Az export a dián látható ikont vagy előnézeti képet mutatja. A megjelenés szabályozásához exportálás előtt állíts be egy egyéni előnézetet. A beágyazott fájlt PDF‑csatolmányként is hozzáadhatod a **[PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/pdfoptions/#setIncludeOleData)** `true` hívásával. Ez a beállítás alapértelmezés szerint le van tiltva. Lásd a **[Preserve Embedded OLE Files as PDF Attachments](/slides/hu/nodejs-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments)** cikket.

**Hogyan akadályozhatom meg a véletlen módosításokat egy OLE kereten a PowerPointban?**

Alkalmazd a **[shape-level locks](/slides/hu/nodejs-java/applying-protection-to-presentation/)**‑t a keret mozgásának vagy méretezésének korlátozásához.

**Miért mozdul el vagy változik mérete egy kapcsolt Excel objektumnak, amikor megnyitom a prezentációt?**

A PowerPoint a előnézetet a kapcsolt munkalap tartományának méretei alapján frissítheti. A méretek egységességének megőrzéséhez illeszd a keretet a tartományhoz, vagy skálázd a tartományt egy rögzített keretre, és biztosíts egy megfelelő előnézetet. Lásd a **[Working Solution for Worksheet Resizing](/slides/hu/nodejs-java/working-solution-for-worksheet-resizing/)** cikket.

**Tárolhat-e egy PPTX prezentáció relatív útvonalat egy kapcsolt OLE objektumhoz?**

A relatív útvonal csak a régebbi PPT formátumban érhető el. PPTX esetén teljes útvonalat kell használni, amelyhez a címzettek hozzáférnek, vagy a fájlt be kell ágyazni a prezentációba.