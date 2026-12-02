---
title: Gerenciar Objetos OLE em Apresentações Usando JavaScript
linktitle: Gerenciar OLE
type: docs
weight: 40
url: /pt/nodejs-java/manage-ole/
keywords:
- objeto OLE
- Vinculação e Incorporação de Objetos
- adicionar OLE
- incorporar OLE
- adicionar objeto
- incorporar objeto
- adicionar arquivo
- incorporar arquivo
- objeto vinculado
- arquivo vinculado
- alterar OLE
- ícone OLE
- título OLE
- extrair OLE
- extrair objeto
- extrair arquivo
- PowerPoint
- apresentação
- Node.js
- JavaScript
- Aspose.Slides
description: "Incorpore arquivos, vincule pastas de trabalho do Excel, atualize pré-visualizações OLE e extraia arquivos incorporados de apresentações PowerPoint com Aspose.Slides para Node.js via Java."
---
## **Introdução**

Object Linking and Embedding (OLE) permite que um slide do PowerPoint contenha um objeto criado em outro aplicativo, como um gráfico de uma pasta de trabalho do Excel. Um objeto incorporado armazena seus dados na apresentação. Um objeto vinculado refere‑se a um arquivo externo.

PowerPoint pode exibir o objeto como um ícone ou mostrar uma visualização de seu conteúdo. Clicar duas vezes no objeto o ativa para edição quando o aplicativo associado está disponível. [Aspose.Slides for Node.js via Java](https://products.aspose.com/slides/nodejs-java/) representa tanto objetos incorporados quanto vinculados como um [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/).

## **Adicionar Quadros de Objeto OLE a Slides**

Para incorporar uma pasta de trabalho do Excel com um gráfico, passe os bytes da pasta de trabalho e a extensão `xlsx` para [OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/). A extensão identifica o tipo de arquivo para que o PowerPoint possa selecionar o aplicativo associado. Neste exemplo, [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) coloca a pasta de trabalho no primeiro slide e dimensiona o quadro para cobrir o slide.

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

### **Adicionar Quadros de Objeto OLE Vinculados**

A sobrecarga vinculada de [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) recebe um identificador de classe OLE e o caminho para o arquivo de origem. Aqui, `Excel.Sheet.12` identifica uma pasta de trabalho do Excel. O exemplo coloca um quadro de 200 × 150 pontos, a 20 pontos das bordas superior e esquerda do primeiro slide. A pasta de trabalho deve permanecer acessível no caminho armazenado para que o PowerPoint a abra.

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

## **Acessar Quadros de Objeto OLE**

Use [getEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getEmbeddedData) para ler o arquivo armazenado em um quadro OLE incorporado. Este exemplo inspeciona a primeira forma no primeiro slide e imprime a extensão do arquivo e a contagem de bytes quando os dados incorporados estão disponíveis.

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

### **Acessar Propriedades do Quadro de Objeto OLE Vinculado**

Para um quadro vinculado, [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink) retorna true e [getLinkPathLong](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathLong) identifica o arquivo de origem. O exemplo imprime o caminho armazenado para a primeira forma no primeiro slide. Uma apresentação PPT também pode armazenar um caminho relativo, que o exemplo lê com [getLinkPathRelative](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getLinkPathRelative) e imprime quando disponível.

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

## **Alterar Dados do Objeto OLE**

{{% alert color="info" title="Note" %}}
Este exemplo usa [Aspose.Cells for Java](https://docs.aspose.com/cells/java/) para editar a pasta de trabalho incorporada. Coloque o JAR do Aspose.Cells no diretório de trabalho como `aspose-cells.jar` para que o exemplo possa adicioná‑lo ao classpath antes de carregar o Aspose.Slides.
{{% /alert %}}

O exemplo espera uma pasta de trabalho XLSX incorporada na primeira forma do primeiro slide. Ele abre a pasta de trabalho a partir da memória, grava um rótulo e três valores nas células E1:E4 da primeira planilha e salva a pasta de trabalho de volta à memória no formato XLSX. [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) substitui os dados armazenados no quadro para que as células editadas estejam disponíveis quando a pasta de trabalho incorporada for aberta.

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

## **Incorporar Outros Tipos de Arquivo em Slides**

Você também pode incorporar documentos HTML, PDFs e arquivos ZIP. Este exemplo usa [addOleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shapecollection/#addOleObjectFrame) para colocar um documento HTML e um arquivo ZIP em quadros separados no primeiro slide. Chamar [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) com `true` exibe cada arquivo como um ícone que o leitor pode clicar duas vezes para abrir em um aplicativo associado.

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

## **Definir Tipos de Arquivo para Objetos Incorporados**

A extensão em [OleEmbeddedDataInfo](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/) descreve o formato dos bytes fornecidos. Se a primeira forma no primeiro slide já contém um arquivo ZIP com extensão incorreta, use [setEmbeddedData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setEmbeddedData) para corrigir seu tipo. O exemplo imprime a extensão atual e salva os mesmos bytes do arquivo com a extensão `zip`.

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

## **Definir Imagens de Ícone e Títulos para Objetos Incorporados**

Para personalizar o ícone de um objeto incorporado, atribua uma imagem da coleção de imagens da apresentação através do formato de imagem retornado por [getSubstitutePictureFormat](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getSubstitutePictureFormat) e defina a legenda com [setSubstitutePictureTitle](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setSubstitutePictureTitle). O exemplo usa uma imagem PNG para a primeira forma no primeiro slide e chama [setObjectIcon](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setObjectIcon) com `true` para exibir o ícone e a legenda.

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

## **Impedir que um Quadro de Objeto OLE Seja Redimensionado e Reposicionado**

Quando o PowerPoint atualiza a visualização de um objeto vinculado, o quadro pode mover‑se ou mudar de tamanho. Chame [setUpdateAutomatic](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#setUpdateAutomatic) com `false` para solicitar atualizações manuais para esse vínculo. O exemplo aplica essa configuração à primeira forma no primeiro slide quando esta é um quadro OLE vinculado.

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

## **Extrair Arquivos Incorporados**

Leia [getEmbeddedFileData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileData) para extrair os bytes originais e [getEmbeddedFileExtension](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleembeddeddatainfo/#getEmbeddedFileExtension) para nomear a saída. Este exemplo examina as formas de nível superior no primeiro slide, ignora objetos vinculados e grava cada arquivo incorporado no diretório atual. O índice de formas distingue arquivos com a mesma extensão.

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

## **Listar Objetos OLE Incorporados e Vinculados**

O método [getObjectProgId](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#getObjectProgId) identifica o tipo de objeto OLE associado a um aplicativo. Por exemplo, `Word.Document.12` identifica um documento Word. A extensão do arquivo incorporado é um valor separado. O ProgID por si só não pode confirmar o formato ou a validade dos dados armazenados.

O exemplo examina cada slide em `sample.pptx` e segue [GroupShape.getShapes](https://reference.aspose.com/slides/nodejs-java/aspose.slides/groupshape/#getShapes) para grupos aninhados. Para cada [OleObjectFrame](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/), ele imprime o número do slide, [shape name](https://reference.aspose.com/slides/nodejs-java/aspose.slides/shape/#getName), [isObjectLink](https://reference.aspose.com/slides/nodejs-java/aspose.slides/oleobjectframe/#isObjectLink), e o ProgID original. Um ProgID desconhecido aparece como armazenado. Um ProgID vazio deixa a última coluna em branco. O exemplo lê apenas metadados, sem extrair, abrir ou ativar o conteúdo OLE.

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

## **FAQ**

**O que aparece ao exportar um objeto OLE para PDF ou imagem?**

A exportação mostra o ícone ou a imagem de visualização visível no slide. Para controlar sua aparência, defina uma visualização personalizada antes da exportação. Para incluir o arquivo incorporado como um anexo PDF, chame [PdfOptions.setIncludeOleData](https://reference.aspose.com/slides/nodejs-java/aspose.slides/pdfoptions/#setIncludeOleData) com `true`. Esta opção está desativada por padrão. Veja [Preservar Arquivos OLE Incorporados como Anexos PDF](/slides/pt/nodejs-java/convert-powerpoint-to-pdf/#preserve-embedded-ole-files-as-pdf-attachments).

**Como posso impedir alterações acidentais em um quadro OLE no PowerPoint?**

Aplique [shape-level locks](/slides/pt/nodejs-java/applying-protection-to-presentation/) para restringir ações como mover ou redimensionar o quadro.

**Por que um objeto Excel vinculado se move ou altera o tamanho quando eu abro a apresentação?**

O PowerPoint pode atualizar a visualização usando as dimensões da área da planilha vinculada. Para manter as dimensões consistentes, ajuste o quadro à área ou escale a área para um quadro fixo e forneça uma visualização correspondente. Veja [Solução Funcional para Redimensionamento de Planilha](/slides/pt/nodejs-java/working-solution-for-worksheet-resizing/).

**Uma apresentação PPTX pode armazenar um caminho relativo para um objeto OLE vinculado?**

O caminho relativo está disponível apenas no formato PPT mais antigo. Para PPTX, use um caminho completo que os destinatários possam acessar ou incorpore o arquivo na apresentação.