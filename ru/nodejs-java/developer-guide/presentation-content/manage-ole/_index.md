---
title: Управление OLE-объектами в презентациях с помощью JavaScript
linktitle: Управление OLE
type: docs
weight: 40
url: /ru/nodejs-java/manage-ole/
keywords:
- OLE объект
- Связывание и внедрение объектов
- добавить OLE
- встроить OLE
- добавить объект
- встроить объект
- добавить файл
- встроить файл
- связанный объект
- связанный файл
- изменить OLE
- значок OLE
- заголовок OLE
- извлечь OLE
- извлечь объект
- извлечь файл
- PowerPoint
- презентация
- Node.js
- JavaScript
- Aspose.Slides
description: "Встраивание файлов, связывание рабочих книг Excel, обновление предварительных просмотров OLE и извлечение встроенных файлов из презентаций PowerPoint с помощью Aspose.Slides for Node.js via Java."
---
## **Введение**

Object Linking and Embedding (OLE) позволяет слайду PowerPoint содержать объект, созданный в другом приложении, например, диаграмму из рабочей книги Excel. Встроенный объект хранит свои данные в презентации. Связанный объект ссылается на внешний файл.

PowerPoint может отображать объект в виде значка или показывать предварительный просмотр его содержимого. Двойной клик по объекту активирует его для редактирования, когда доступно соответствующее приложение. [Aspose.Slides for Node.js via Java](https://products.aspose.com/slides/nodejs-java/) представляет как встроенные, так и связанные объекты в виде [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/).

## **Добавление фреймов OLE-объектов на слайды**

Чтобы встроить рабочую книгу Excel с диаграммой, передайте байты рабочей книги и расширение `xlsx` в [OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/). Расширение определяет тип файла, чтобы PowerPoint мог выбрать связанное приложение. В этом примере [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) размещает рабочую книгу на первом слайде и задаёт размер фрейма, покрывающего слайд.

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

### **Добавление связанных OLE-объектов**

Связанная перегрузка [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) принимает идентификатор класса OLE и путь к исходному файлу. Здесь `Excel.Sheet.12` идентифицирует рабочую книгу Excel. Пример размещает фрейм размером 200 × 150 пунктов на 20 пунктов от верхнего и левого краёв первого слайда. Рабочая книга должна оставаться доступной по сохранённому пути, чтобы PowerPoint мог её открыть.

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

## **Доступ к OLE-объектам**

Используйте [getEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getEmbeddedData), чтобы прочитать файл, хранящийся во встроенном OLE‑фрейме. Этот пример inspeкtирует первую форму на первом слайде и выводит расширение файла и количество байтов, когда встроенные данные доступны.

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

### **Доступ к свойствам связанных OLE-объектов**

Для связанного фрейма [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink) возвращает true, а [getLinkPathLong](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathLong) определяет исходный файл. Пример выводит сохранённый путь для первой формы на первом слайде. Презентация PPT также может хранить относительный путь, который пример читает с помощью [getLinkPathRelative](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathRelative) и выводит, если он доступен.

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

## **Изменение данных OLE-объекта**

{{% alert color="info" title="Note" %}}
Этот пример использует [Aspose.Cells for Java](https://docs.aspose.com/cells/java/) для редактирования встроенной рабочей книги. Поместите JAR‑файл Aspose.Cells в рабочий каталог под именем `aspose-cells.jar`, чтобы пример мог добавить его в classpath перед загрузкой Aspose.Slides.
{{% /alert %}}

Пример ожидает встроенную рабочую книгу XLSX в первой форме на первом слайде. Он открывает книгу из памяти, записывает метку и три значения в ячейки E1:E4 первого листа и сохраняет книгу обратно в память в формате XLSX. [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) заменяет данные, хранящиеся во фрейме, чтобы отредактированные ячейки были доступны при открытии встроенной книги.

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

## **Встраивание других типов файлов на слайды**

Вы можете также встроить HTML‑документы, PDF‑файлы и ZIP‑архивы. Этот пример использует [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) для размещения HTML‑документа и ZIP‑архива в отдельных фреймах на первом слайде. Вызов [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) с `true` отображает каждый файл как значок, который пользователь может двойным щелчком открыть в связанном приложении.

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

## **Установка типов файлов для встроенных объектов**

Расширение в [OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/) описывает формат переданных байтов. Если первая форма на первом слайде уже содержит ZIP‑архив с неверным расширением, используйте [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) для исправления типа. Пример выводит текущее расширение и сохраняет те же байты архива с расширением `zip`.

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

## **Установка изображений значков и заголовков для встроенных объектов**

Чтобы настроить значок встроенного объекта, назначьте изображение из коллекции изображений презентации через формат изображения, возвращаемый [getSubstitutePictureFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat), и задайте подпись с помощью [setSubstitutePictureTitle](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle). Пример использует PNG‑изображение для первой формы на первом слайде и вызывает [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) с `true`, чтобы отобразить значок и подпись.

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

## **Предотвращение изменения размера и перемещения OLE-объекта**

Когда PowerPoint обновляет предварительный просмотр связанного объекта, фрейм может переместиться или изменить размер. Вызовите [setUpdateAutomatic](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) с `false`, чтобы запросить ручное обновление для этой ссылки. Пример применяет эту настройку к первой форме на первом слайде, если она является связанным OLE‑фреймом.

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

## **Извлечение встроенных файлов**

Чтение [getEmbeddedFileData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) позволяет извлечь оригинальные байты, а [getEmbeddedFileExtension](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) — определить имя выходного файла. Этот пример сканирует формы верхнего уровня на первом слайде, пропускает связанные объекты и записывает каждый встроенный файл в текущий каталог. Индекс формы различает файлы с одинаковым расширением.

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

## **Список встроенных и связанных OLE-объектов**

Метод [getObjectProgId](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getObjectProgId) определяет тип OLE‑объекта, связанный с приложением. Например, `Word.Document.12` указывает на документ Word. Расширение встроенного файла — отдельное значение. Один лишь ProgID не может подтвердить формат или корректность хранимых данных.

Пример просматривает каждый слайд в `sample.pptx` и следит за [GroupShape.getShapes](https://reference.aspose.com/slides/nodejs-java/aspose.slides/groupshape/#getShapes), переходя в вложенные группы. Для каждого [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/) выводятся номер слайда, [shape name](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink) и оригинальный ProgID. Неизвестный ProgID выводится как есть. Пустой ProgID оставляет последнюю колонку пустой. Пример читает только метаданные, без извлечения, открытия или активации содержимого OLE.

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

## **Вопросы и ответы**

**Что отображается при экспорте OLE‑объекта в PDF или изображение?**  
Экспорт показывает значок или изображение предварительного просмотра, видимое на слайде. Чтобы управлять его внешним видом, задайте пользовательский предварительный просмотр перед экспортом. Чтобы включить встроенный файл как вложение PDF, вызовите [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/pdfoptions/#setIncludeOleData) с `true`. Эта опция отключена по умолчанию. См. [Preserve Embedded OLE Files as PDF Attachments](/slides/ru/nodejs-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Как предотвратить случайные изменения OLE‑фрейма в PowerPoint?**  
Примените [shape-level locks](/slides/ru/nodejs-java/applying-protection-to-presentation/), чтобы ограничить действия, такие как перемещение или изменение размера фрейма.

**Почему связанный объект Excel перемещается или меняет размер при открытии презентации?**  
PowerPoint может обновлять предварительный просмотр, используя размеры диапазона связанной таблицы. Чтобы размеры оставались постоянными, подгоните фрейм под диапазон или масштабируйте диапазон до фиксированного фрейма и предоставьте соответствующий предварительный просмотр. См. [Working Solution for Worksheet Resizing](/slides/ru/nodejs-java/working-solution-for-worksheet-resizing/).

**Может ли презентация PPTX хранить относительный путь для связанного OLE‑объекта?**  
Относительный путь доступен только в старом формате PPT. Для PPTX используйте полный путь, доступный получателям, или встроите файл в презентацию.