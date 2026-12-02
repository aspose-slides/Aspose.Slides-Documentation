---
title: Gestionar objetos OLE en presentaciones usando JavaScript
linktitle: Gestionar OLE
type: docs
weight: 40
url: /es/nodejs-java/manage-ole/
keywords:
- objeto OLE
- Vinculación e incrustación de objetos
- agregar OLE
- incrustar OLE
- agregar objeto
- incrustar objeto
- agregar archivo
- incrustar archivo
- objeto vinculado
- archivo vinculado
- modificar OLE
- icono OLE
- título OLE
- extraer OLE
- extraer objeto
- extraer archivo
- PowerPoint
- presentación
- Node.js
- JavaScript
- Aspose.Slides
description: "Incruste archivos, enlace libros de Excel, actualice vistas previas OLE y extraiga archivos incrustados de presentaciones PowerPoint con Aspose.Slides para Node.js mediante Java."
---
## **Introducción**

Object Linking and Embedding (OLE) permite que una diapositiva de PowerPoint contenga un objeto creado en otra aplicación, como un gráfico de un libro de Excel. Un objeto incrustado almacena sus datos en la presentación. Un objeto vinculado hace referencia a un archivo externo.

PowerPoint puede mostrar el objeto como un icono o mostrar una vista previa de su contenido. Al hacer doble clic en el objeto se activa para su edición cuando la aplicación asociada está disponible. [Aspose.Slides for Node.js via Java](https://products.aspose.com/slides/nodejs-java/) representa tanto los objetos incrustados como los vinculados como un [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/).

## **Agregar marcos de objetos OLE a diapositivas**

Para incrustar un libro de Excel con un gráfico, pase los bytes del libro y la extensión `xlsx` a [OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/). La extensión identifica el tipo de archivo para que PowerPoint pueda seleccionar la aplicación asociada. En este ejemplo, [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) coloca el libro en la primera diapositiva y dimensiona el marco para cubrir la diapositiva.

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

### **Agregar marcos de objetos OLE vinculados**

La sobrecarga vinculada de [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) recibe un identificador de clase OLE y la ruta al archivo fuente. Aquí, `Excel.Sheet.12` identifica un libro de Excel. El ejemplo coloca un marco de 200 × 150 puntos a 20 puntos de los bordes superior e izquierdo de la primera diapositiva. El libro debe permanecer accesible en la ruta almacenada para que PowerPoint lo abra.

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

## **Acceder a marcos de objetos OLE**

Utilice [getEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getEmbeddedData) para leer el archivo almacenado en un marco OLE incrustado. Este ejemplo inspecciona la primera forma en la primera diapositiva e imprime la extensión del archivo y el recuento de bytes cuando los datos incrustados están disponibles.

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

### **Acceder a propiedades de marcos de objetos OLE vinculados**

Para un marco vinculado, [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink) devuelve true y [getLinkPathLong](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathLong) identifica el archivo fuente. El ejemplo imprime la ruta almacenada para la primera forma en la primera diapositiva. Una presentación PPT también puede almacenar una ruta relativa, que el ejemplo lee con [getLinkPathRelative](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathRelative) e imprime cuando está disponible.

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

## **Cambiar datos de objetos OLE**

{{% alert color="info" title="Note" %}}
Este ejemplo usa [Aspose.Cells for Java](https://docs.aspose.com/cells/java/) para editar el libro incrustado. Coloque el JAR de Aspose.Cells en el directorio de trabajo como `aspose-cells.jar` para que el ejemplo pueda añadirlo al classpath antes de cargar Aspose.Slides.
{{% /alert %}}

El ejemplo espera un libro XLSX incrustado en la primera forma de la primera diapositiva. Abre el libro desde la memoria, escribe una etiqueta y tres valores en las celdas E1:E4 de la primera hoja, y guarda el libro de nuevo en la memoria en formato XLSX. [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) reemplaza los datos almacenados en el marco para que las celdas editadas estén disponibles cuando se abra el libro incrustado.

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

## **Incrustar otros tipos de archivo en diapositivas**

También puede incrustar documentos HTML, PDFs y archivos ZIP. Este ejemplo usa [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) para colocar un documento HTML y un archivo ZIP en marcos separados en la primera diapositiva. Llamar a [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) con `true` muestra cada archivo como un icono que el lector puede hacer doble clic para abrir en una aplicación asociada.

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

## **Establecer tipos de archivo para objetos incrustados**

La extensión en [OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/) describe el formato de los bytes suministrados. Si la primera forma en la primera diapositiva ya contiene un archivo ZIP con una extensión incorrecta, use [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) para corregir su tipo. El ejemplo imprime la extensión actual y guarda los mismos bytes del archivo con la extensión `zip`.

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

## **Establecer imágenes de icono y títulos para objetos incrustados**

Para personalizar el icono de un objeto incrustado, asigne una imagen de la colección de imágenes de la presentación mediante el formato de imagen devuelto por [getSubstitutePictureFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) y establezca la leyenda con [setSubstitutePictureTitle](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle). El ejemplo usa una imagen PNG para la primera forma en la primera diapositiva y llama a [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) con `true` para mostrar el icono y la leyenda.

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

## **Impedir que un marco de objeto OLE se redimensione y reubique**

Cuando PowerPoint actualiza la vista previa de un objeto vinculado, el marco puede moverse o cambiar de tamaño. Llame a [setUpdateAutomatic](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) con `false` para solicitar actualizaciones manuales para ese vínculo. El ejemplo aplica esta configuración a la primera forma en la primera diapositiva cuando es un marco OLE vinculado.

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

## **Extraer archivos incrustados**

Lea [getEmbeddedFileData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) para extraer los bytes originales y [getEmbeddedFileExtension](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) para nombrar la salida. Este ejemplo recorre las formas de nivel superior en la primera diapositiva, omite los objetos vinculados y escribe cada archivo incrustado en el directorio actual. El índice de la forma diferencia archivos con la misma extensión.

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

## **Enumerar objetos OLE incrustados y vinculados**

El método [getObjectProgId](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getObjectProgId) identifica el tipo de objeto OLE asociado a una aplicación. Por ejemplo, `Word.Document.12` identifica un documento Word. La extensión del archivo incrustado es un valor independiente. El ProgID por sí solo no puede confirmar el formato ni la validez de los datos almacenados.

El ejemplo recorre todas las diapositivas en `sample.pptx` y sigue [GroupShape.getShapes](https://reference.aspose.com/slides/nodejs-java/aspose.slides/groupshape/#getShapes) dentro de grupos anidados. Para cada [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/), imprime el número de diapositiva, [shape name](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink) y el ProgID original. Un ProgID desconocido aparece tal como está almacenado. Un ProgID vacío deja la última columna en blanco. El ejemplo solo lee metadatos, sin extraer, abrir o activar el contenido OLE.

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

## **Preguntas frecuentes**

**¿Qué aparece cuando exporto un objeto OLE a PDF o a una imagen?**

La exportación muestra el icono o la imagen de vista previa visible en la diapositiva. Para controlar su apariencia, establezca una vista previa personalizada antes de exportar. Para incluir el archivo incrustado como un adjunto PDF, llame a [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/pdfoptions/#setIncludeOleData) con `true`. Esta opción está desactivada por defecto. Consulte [Preserve Embedded OLE Files as PDF Attachments](/slides/es/nodejs-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**¿Cómo puedo evitar cambios accidentales en un marco OLE en PowerPoint?**

Aplique [shape-level locks](/slides/es/nodejs-java/applying-protection-to-presentation/) para restringir acciones como mover o redimensionar el marco.

**¿Por qué un objeto Excel vinculado se mueve o cambia de tamaño al abrir la presentación?**

PowerPoint puede actualizar la vista previa usando las dimensiones del rango de la hoja vinculada. Para mantener las dimensiones consistentes, ajuste el marco al rango o escale el rango a un marco fijo y proporcione una vista previa coincidente. Consulte [Working Solution for Worksheet Resizing](/slides/es/nodejs-java/working-solution-for-worksheet-resizing/).

**¿Puede una presentación PPTX almacenar una ruta relativa para un objeto OLE vinculado?**

La ruta relativa solo está disponible en el formato PPT antiguo. Para PPTX, utilice una ruta completa a la que los destinatarios puedan acceder o incruste el archivo en la presentación.