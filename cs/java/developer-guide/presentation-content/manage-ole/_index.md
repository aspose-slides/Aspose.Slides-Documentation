---
title: Správa OLE objektů v prezentacích v Javě
linktitle: Správa OLE
type: docs
weight: 40
url: /cs/java/manage-ole/
keywords:
- OLE objekt
- Propojení a vkládání objektů
- přidat OLE
- vložit OLE
- přidat objekt
- vložit objekt
- přidat soubor
- vložit soubor
- odkazovaný objekt
- odkazovaný soubor
- změnit OLE
- OLE ikona
- OLE titulek
- extrahovat OLE
- extrahovat objekt
- extrahovat soubor
- PowerPoint
- prezentace
- Java
- Aspose.Slides
description: "Vkládejte soubory, odkazujte na sešity Excel, aktualizujte náhledy OLE a extrahujte vložené soubory z PowerPoint prezentací pomocí Aspose.Slides pro Javu."
---
## **Úvod**

Objektové propojení a vkládání (OLE) umožňuje snímku PowerPointu obsahovat objekt vytvořený v jiné aplikaci, například graf z sešitu Excel. Vložený objekt ukládá svá data v prezentaci. Odkazovaný objekt odkazuje na externí soubor.

PowerPoint může objekt zobrazit jako ikonu nebo ukázat náhled jeho obsahu. Dvojklik na objekt jej aktivuje pro úpravy, pokud je k dispozici příslušná aplikace. [Aspose.Slides pro Java](https://products.aspose.com/slides/java/) představuje jak vložené, tak odkázané objekty jako [OleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/oleobjectframe/).

## **Přidání OLE objektových rámců do snímků**

Pro vložení sešitu Excel s grafem předá bajty sešitu a přípona `xlsx` metodě [OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/). Přípona identifikuje typ souboru, aby PowerPoint mohl vybrat příslušnou aplikaci. V tomto příkladu [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) umístí sešit na první snímek a nastaví velikost rámce tak, aby pokryl snímek.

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

### **Přidání odkazovaných OLE objektových rámců**

Přetížená metoda pro odkazy [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-java.lang.String-java.lang.String-) přijímá identifikátor třídy OLE a cestu k zdrojovému souboru. Zde `Excel.Sheet.12` identifikuje sešit Excel. Příklad umístí rámec o rozměrech 200 × 150 bodů 20 bodů od horního a levého okraje prvního snímku. Sešit musí zůstat přístupný na uložené cestě, aby jej PowerPoint mohl otevřít.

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

## **Přístup k OLE objektovým rámcům**

Použijte [getEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getEmbeddedData--) k načtení souboru uloženého ve vloženém OLE rámci. Tento příklad prozkoumá první tvar na prvním snímku a vypíše příponu souboru a počet bajtů, pokud jsou vložená data k dispozici.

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

### **Přístup k vlastnostem odkazovaného OLE objektového rámce**

U odkazovaného rámce [isObjectLink](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#isObjectLink--) vrací true a [getLinkPathLong](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getLinkPathLong--) identifikuje zdrojový soubor. Příklad vypíše uloženou cestu pro první tvar na prvním snímku. Prezentace PPT může také uložit relativní cestu, kterou příklad načte pomocí [getLinkPathRelative](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getLinkPathRelative--) a vypíše, pokud je k dispozici.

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

## **Změna dat OLE objektu**

{{% alert color="info" title="Note" %}}
Tento příklad používá [Aspose.Cells pro Java](https://docs.aspose.com/cells/java/) k úpravě vloženého sešitu.
{{% /alert %}}

Příklad očekává vložený XLSX sešit v prvním tvaru na prvním snímku. Otevře sešit z paměti, zapíše popisek a tři hodnoty do buněk E1:E4 na prvním listu a uloží sešit zpět do paměti ve formátu XLSX. [setEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) nahradí data uložená v rámci, aby upravené buňky byly k dispozici, když je vložený sešit otevřen.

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

## **Vkládání dalších typů souborů do snímků**

Můžete také vložit HTML dokumenty, PDF a ZIP archivy. Tento příklad používá [addOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) k umístění HTML dokumentu a ZIP archivu do samostatných rámců na první snímek. Volání [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) s `true` zobrazí každý soubor jako ikonu, na kterou může čtenář dvojkliknutím otevřít v příslušné aplikaci.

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

## **Nastavení typů souborů pro vložené objekty**

Přípona v [OleEmbeddedDataInfo](https://reference.aspose.com/slides/java/com.aspose.slides/oleembeddeddatainfo/) popisuje formát dodaných bajtů. Pokud první tvar na prvním snímku již obsahuje ZIP archiv s nesprávnou příponou, použijte [setEmbeddedData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) k opravě jeho typu. Příklad vypíše aktuální příponu a uloží stejné bajty archivu s příponou `zip`.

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

## **Nastavení obrázků ikony a titulků pro vložené objekty**

Pro přizpůsobení ikony vloženého objektu přiřaďte obrázek ze sbírky obrázků prezentace pomocí formátu obrázku vráceného metodou [getSubstitutePictureFormat](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getSubstitutePictureFormat--) a nastavte titulek pomocí [setSubstitutePictureTitle](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setSubstitutePictureTitle-java.lang.String-). Příklad používá PNG obrázek pro první tvar na prvním snímku a volá [setObjectIcon](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) s `true` k zobrazení ikony a titulku.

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

## **Zabránění změně velikosti a přesunu OLE rámce**

Když PowerPoint obnoví náhled odkazovaného objektu, může se rámec posunout nebo změnit velikost. Zavolejte [setUpdateAutomatic](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#setUpdateAutomatic-boolean-) s `false` a požádejte o ruční aktualizace tohoto odkazu. Příklad aplikuje toto nastavení na první tvar na prvním snímku, pokud jde o odkazovaný OLE rámec.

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

## **Extrahování vložených souborů**

Načtěte [getEmbeddedFileData](https://reference.aspose.com/slides/java/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileData--) pro extrakci původních bajtů a [getEmbeddedFileExtension](https://reference.aspose.com/slides/java/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileExtension--) pro pojmenování výstupu. Tento příklad prochází tvary nejvyšší úrovně na prvním snímku, přeskočí odkazované objekty a zapíše každý vložený soubor do aktuálního adresáře. Index tvarů rozlišuje soubory se stejnou příponou.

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

## **Seznam vložených a odkazovaných OLE objektů**

Metoda [getObjectProgId](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#getObjectProgId--) identifikuje typ OLE objektu spojený s aplikací. Například `Word.Document.12` identifikuje dokument Word. Přípona vloženého souboru je samostatná hodnota. Samotný ProgID nemůže potvrdit formát ani platnost uložených dat.

Příklad prochází každý snímek v `sample.pptx` a pomocí [IGroupShape.getShapes](https://reference.aspose.com/slides/java/com.aspose.slides/igroupshape/#getShapes--) vstupuje do vnořených skupin. Pro každý [IOleObjectFrame](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/) vypíše číslo snímku, [shape name](https://reference.aspose.com/slides/java/com.aspose.slides/ishape/#getName--), [isObjectLink](https://reference.aspose.com/slides/java/com.aspose.slides/ioleobjectframe/#isObjectLink--), a původní ProgID. Neznámý ProgID se zobrazí tak, jak je uložen. Prázdný ProgID nechá poslední sloupec prázdný. Příklad čte pouze metadata, bez extrakce, otevírání nebo aktivace OLE obsahu.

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

## **Často kladené otázky**

**Co se zobrazí při exportu OLE objektu do PDF nebo obrázku?**

Export zobrazí ikonu nebo náhledový obrázek viditelný na snímku. Pro kontrolu vzhledu nastavte vlastní náhled před exportem. Pro zahrnutí vloženého souboru jako PDF přílohy zavolejte [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/java/com.aspose.slides/pdfoptions/#setIncludeOleData-boolean-) s `true`. Tato volba je ve výchozím nastavení zakázaná. Viz [Zachovat vložené OLE soubory jako PDF přílohy](/slides/cs/java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Jak mohu zabránit neúmyslným změnám OLE rámce v PowerPointu?**

Použijte [shape-level locks](/slides/cs/java/applying-protection-to-presentation/) k omezení akcí, jako je přesun nebo změna velikosti rámce.

**Proč se odkazovaný Excel objekt při otevření prezentace posune nebo změní velikost?**

PowerPoint může aktualizovat náhled pomocí rozměrů odkázaného rozsahu listu. Pro zachování konzistentních rozměrů přizpůsobte rámec rozsahu nebo převeďte rozsah na pevný rámec a poskytněte odpovídající náhled. Viz [Working Solution for Worksheet Resizing](/slides/cs/java/working-solution-for-worksheet-resizing/).

**Může PPTX prezentace uložit relativní cestu pro odkazovaný OLE objekt?**

Relativní cesta je k dispozici pouze ve starším formátu PPT. Pro PPTX použijte plnou cestu, ke které mají příjemci přístup, nebo soubor vložte do prezentace.