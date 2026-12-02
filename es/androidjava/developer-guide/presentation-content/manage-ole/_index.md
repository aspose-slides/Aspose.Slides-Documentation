---
title: Gestionar objetos OLE en presentaciones en Android
linktitle: Gestionar OLE
type: docs
weight: 40
url: /es/androidjava/manage-ole/
keywords:
- objeto OLE
- Enlace y incrustación de objetos
- añadir OLE
- incrustar OLE
- añadir objeto
- incrustar objeto
- añadir archivo
- incrustar archivo
- objeto vinculado
- archivo vinculado
- cambiar OLE
- icono OLE
- título OLE
- extraer OLE
- extraer objeto
- extraer archivo
- PowerPoint
- presentación
- Android
- Java
- Aspose.Slides
description: "Incruste archivos, vincule libros de Excel, actualice vistas previas de OLE y extraiga archivos incrustados de presentaciones de PowerPoint con Aspose.Slides para Android mediante Java."
---
## **Introducción**

Object Linking and Embedding (OLE) permite que una diapositiva de PowerPoint contenga un objeto creado en otra aplicación, como un gráfico de un libro de Excel. Un objeto incrustado almacena sus datos en la presentación. Un objeto vinculado hace referencia a un archivo externo.

PowerPoint puede mostrar el objeto como un icono o presentar una vista previa de su contenido. Al hacer doble clic en el objeto se activa para su edición cuando la aplicación asociada está disponible. [Aspose.Slides para Android mediante Java](https://products.aspose.com/slides/androidjava/) representa tanto los objetos incrustados como los vinculados como un [OleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleobjectframe/).

## **Agregar marcos de objetos OLE a diapositivas**

Para incrustar un libro de Excel con un gráfico, pase los bytes del libro y la extensión `xlsx` a [OleEmbeddedDataInfo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleembeddeddatainfo/). La extensión identifica el tipo de archivo para que PowerPoint pueda seleccionar la aplicación asociada. En este ejemplo, [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) coloca el libro en la primera diapositiva y dimensiona el marco para cubrir la diapositiva.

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

### **Agregar marcos de objetos OLE vinculados**

La sobrecarga vinculada de [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-java.lang.String-java.lang.String-) recibe un identificador de clase OLE y la ruta al archivo de origen. Aquí, `Excel.Sheet.12` identifica un libro de Excel. El ejemplo coloca un marco de 200 × 150 puntos a 20 puntos de los bordes superior e izquierdo de la primera diapositiva. El libro debe permanecer accesible en la ruta almacenada para que PowerPoint pueda abrirlo.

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

## **Acceder a marcos de objetos OLE**

Utilice [getEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getEmbeddedData--) para leer el archivo almacenado en un marco OLE incrustado. Este ejemplo inspecciona la primera forma en la primera diapositiva e imprime la extensión del archivo y el recuento de bytes cuando los datos incrustados están disponibles.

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

### **Acceder a las propiedades del marco de objeto OLE vinculado**

Para un marco vinculado, [isObjectLink](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#isObjectLink--) devuelve true y [getLinkPathLong](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getLinkPathLong--) identifica el archivo de origen. El ejemplo imprime la ruta almacenada de la primera forma en la primera diapositiva. Una presentación PPT también puede almacenar una ruta relativa, que el ejemplo lee con [getLinkPathRelative](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getLinkPathRelative--) e imprime cuando está disponible.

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

## **Cambiar los datos del objeto OLE**

{{% alert color="info" title="Note" %}}
Este ejemplo utiliza [Aspose.Cells para Android mediante Java](https://docs.aspose.com/cells/androidjava/) para editar el libro incrustado.
{{% /alert %}}

El ejemplo espera un libro XLSX incrustado en la primera forma de la primera diapositiva. Abre el libro desde la memoria, escribe una etiqueta y tres valores en las celdas E1:E4 de la primera hoja, y guarda el libro de nuevo en la memoria en formato XLSX. [setEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) reemplaza los datos almacenados en el marco para que las celdas editadas estén disponibles cuando se abra el libro incrustado.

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

## **Incrustar otros tipos de archivos en diapositivas**

También puede incrustar documentos HTML, PDFs y archivos ZIP. Este ejemplo utiliza [addOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishapecollection/#addOleObjectFrame-float-float-float-float-com.aspose.slides.IOleEmbeddedDataInfo-) para colocar un documento HTML y un archivo ZIP en marcos separados en la primera diapositiva. Llamar a [setObjectIcon](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) con `true` muestra cada archivo como un icono que el lector puede abrir con doble clic en una aplicación asociada.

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

## **Establecer tipos de archivo para objetos incrustados**

La extensión en [OleEmbeddedDataInfo](https://reference.aspose.com/slides/androidjava/com.aspose.slides/oleembeddeddatainfo/) describe el formato de los bytes suministrados. Si la primera forma de la primera diapositiva ya contiene un archivo ZIP con una extensión incorrecta, utilice [setEmbeddedData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setEmbeddedData-com.aspose.slides.IOleEmbeddedDataInfo-) para corregir su tipo. El ejemplo imprime la extensión actual y guarda los mismos bytes del archivo con la extensión `zip`.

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

## **Establecer imágenes de icono y títulos para objetos incrustados**

Para personalizar el icono de un objeto incrustado, asigne una imagen de la colección de imágenes de la presentación mediante el formato de imagen devuelto por [getSubstitutePictureFormat](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getSubstitutePictureFormat--) y establezca el título con [setSubstitutePictureTitle](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setSubstitutePictureTitle-java.lang.String-). El ejemplo utiliza una imagen PNG para la primera forma de la primera diapositiva y llama a [setObjectIcon](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setObjectIcon-boolean-) con `true` para mostrar el icono y el título.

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

## **Evitar que un marco de objeto OLE sea redimensionado y recolocado**

Cuando PowerPoint actualiza la vista previa de un objeto vinculado, el marco puede desplazarse o cambiar de tamaño. Llame a [setUpdateAutomatic](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#setUpdateAutomatic-boolean-) con `false` para solicitar actualizaciones manuales de ese vínculo. El ejemplo aplica esta configuración a la primera forma de la primera diapositiva cuando se trata de un marco OLE vinculado.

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

## **Extraer archivos incrustados**

Lea [getEmbeddedFileData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileData--) para extraer los bytes originales y [getEmbeddedFileExtension](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleembeddeddatainfo/#getEmbeddedFileExtension--) para nombrar la salida. Este ejemplo analiza las formas de nivel superior en la primera diapositiva, omite los objetos vinculados y escribe cada archivo incrustado en el directorio actual. El índice de formas distingue archivos con la misma extensión.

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

## **Enumerar objetos OLE incrustados y vinculados**

El método [getObjectProgId](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#getObjectProgId--) identifica el tipo de objeto OLE asociado a una aplicación. Por ejemplo, `Word.Document.12` identifica un documento Word. La extensión del archivo incrustado es un valor independiente. El ProgID por sí solo no puede confirmar el formato o la validez de los datos almacenados.

El ejemplo analiza cada diapositiva en `sample.pptx` y sigue [IGroupShape.getShapes](https://reference.aspose.com/slides/androidjava/com.aspose.slides/igroupshape/#getShapes--) dentro de grupos anidados. Para cada [IOleObjectFrame](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/), imprime el número de diapositiva, el [nombre de la forma](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ishape/#getName--), [isObjectLink](https://reference.aspose.com/slides/androidjava/com.aspose.slides/ioleobjectframe/#isObjectLink--), y el ProgID original. Un ProgID desconocido aparece tal cual está almacenado. Un ProgID vacío deja la última columna en blanco. El ejemplo solo lee los metadatos, sin extraer, abrir o activar el contenido OLE.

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

## **Preguntas frecuentes**

**¿Qué aparece cuando exporto un objeto OLE a PDF o a una imagen?**

La exportación muestra el icono o la imagen de vista previa visible en la diapositiva. Para controlar su apariencia, establezca una vista previa personalizada antes de exportar. Para incluir el archivo incrustado como adjunto PDF, llame a [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/pdfoptions/#setIncludeOleData-boolean-) con `true`. Esta opción está desactivada por defecto. Consulte [Conservar archivos OLE incrustados como adjuntos PDF](/slides/es/androidjava/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**¿Cómo puedo evitar cambios accidentales en un marco OLE en PowerPoint?**

Aplique [bloqueos a nivel de forma](/slides/es/androidjava/applying-protection-to-presentation/) para restringir acciones como mover o redimensionar el marco.

**¿Por qué un objeto Excel vinculado se desplaza o cambia de tamaño al abrir la presentación?**

PowerPoint puede actualizar la vista previa utilizando las dimensiones del rango de la hoja de cálculo vinculada. Para mantener las dimensiones consistentes, ajuste el marco al rango o escale el rango a un marco fijo y proporcione una vista previa coincidente. Consulte [Solución funcional para el redimensionado de hojas de cálculo](/slides/es/androidjava/working-solution-for-worksheet-resizing/).

**¿Puede una presentación PPTX almacenar una ruta relativa para un objeto OLE vinculado?**

La ruta relativa solo está disponible en el formato PPT antiguo. Para PPTX, utilice una ruta completa a la que los destinatarios puedan acceder o incruste el archivo en la presentación.