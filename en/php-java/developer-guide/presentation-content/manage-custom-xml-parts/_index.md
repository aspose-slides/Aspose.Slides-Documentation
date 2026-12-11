---
title: Manage Custom XML Parts in PowerPoint Presentations in PHP
linktitle: Custom XML Parts
type: docs
weight: 302
url: /php-java/manage-custom-xml-parts/
keywords:
- custom XML part
- XML metadata
- ItemId
- shared XML
- PowerPoint
- PPTX
- PHP
- Aspose.Slides
description: "Add, read, update, and remove custom XML parts on PowerPoint presentations, slides, and shapes in PHP. Identify shared parts before editing them."
---

## **Overview**

A custom XML part stores an XML document inside a PPTX file. The package uses Office Open XML relationships to associate the part with a presentation, slide, or shape. Use a presentation-level part for document-wide data, such as a workflow record. Attach a part to a slide or shape when the data describes that object.

The [CustomData::getCustomXmlParts](https://reference.aspose.com/slides/php-java/aspose.slides/customdata/#getCustomXmlParts) method returns the collection of custom XML parts associated with a particular presentation object. For example:

- `$presentation->getCustomData()->getCustomXmlParts()` contains custom XML parts associated with the presentation itself.
- `$slide->getCustomData()->getCustomXmlParts()` contains custom XML parts associated with a specific slide.
- `$shape->getCustomData()->getCustomXmlParts()` contains custom XML parts associated with a specific shape.

Use [Presentation::getAllCustomXmlParts](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/#getAllCustomXmlParts) when you need to inspect all custom XML parts in the presentation regardless of where they are associated.

## **Add a Custom XML Part to a Presentation**

Use [CustomXmlPartCollection::add](https://reference.aspose.com/slides/php-java/aspose.slides/customxmlpartcollection/#add) to add XML data to a custom XML part collection. The XML must be valid and non-empty.

The example stores a document ID and workflow state in the custom data returned by [Presentation::getCustomData](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/#getCustomData) and assigns the part a new UUID with [setItemId](https://reference.aspose.com/slides/php-java/aspose.slides/customxmlpart/#setItemId) before saving the PPTX.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$customXmlContent =
    '<?xml version="1.0" encoding="UTF-8"?>' .
    '<metadata xmlns="urn:example:metadata">' .
        '<documentId>DOC-1001</documentId>' .
        '<workflowState>Draft</workflowState>' .
    '</metadata>';

$presentation = new Presentation();
try {
    $customXmlPart = $presentation->getCustomData()->getCustomXmlParts()->add($customXmlContent);

    // add assigns an identifier automatically. Set a specific UUID only when required.
    $UUID = new JavaClass("java.util.UUID");
    $customXmlPart->setItemId($UUID->randomUUID());

    $presentation->save("presentation_with_custom_xml.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

The `add` method can also accept XML as a byte array or stream, which is useful when XML content is already available in binary form.

## **Add a Custom XML Part to a Slide or Shape**

Custom XML data can be associated with a specific slide or shape instead of the whole presentation. This is useful when metadata describes only one object, such as a template key, external record identifier, or binding information.

Call [CustomXmlPartCollection::add](https://reference.aspose.com/slides/php-java/aspose.slides/customxmlpartcollection/#add) on each object's collection to store the template key with the slide and the customer record ID with the shape.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;
use aspose\slides\ShapeType;

$presentation = new Presentation();
try {
    $slide = $presentation->getSlides()->get_Item(0);

    $slide->getCustomData()->getCustomXmlParts()->add(
        '<slideMetadata xmlns="urn:example:slides">' .
            '<templateKey>TitleSlide</templateKey>' .
        '</slideMetadata>'
    );

    $shape = $slide->getShapes()->addAutoShape(ShapeType::Rectangle, 50, 50, 250, 80);

    $shape->getTextFrame()->setText("Customer data");
    $shape->getCustomData()->getCustomXmlParts()->add(
        '<shapeMetadata xmlns="urn:example:shapes">' .
            '<recordId>CRM-4281</recordId>' .
        '</shapeMetadata>'
    );

    $presentation->save("object_custom_xml.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

The level at which a part is added determines which object's `getCustomData()->getCustomXmlParts()` collection contains the relationship to that part. Presentation-level data is appropriate for document-wide metadata, slide-level data for information that belongs to a particular slide, and shape-level data for metadata tied to an individual shape.

## **List and Audit All Custom XML Parts**

Use [Presentation::getAllCustomXmlParts](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/#getAllCustomXmlParts) to retrieve all custom XML parts from a presentation. Each [CustomXmlPart](https://reference.aspose.com/slides/php-java/aspose.slides/customxmlpart/) exposes its identifier, XML content, and associated namespace schemas.

For each part in `presentation.pptx`, the example prints its identifier from [getItemId](https://reference.aspose.com/slides/php-java/aspose.slides/customxmlpart/#getItemId), its XML as text from [getXmlAsString](https://reference.aspose.com/slides/php-java/aspose.slides/customxmlpart/#getXmlAsString), and any entries returned by [getNamespaceSchemas](https://reference.aspose.com/slides/php-java/aspose.slides/customxmlpart/#getNamespaceSchemas).

```php
use aspose\slides\Presentation;

$presentation = new Presentation("presentation.pptx");
try {
    foreach ($presentation->getAllCustomXmlParts() as $customXmlPart) {
        echo "ItemId: " . $customXmlPart->getItemId() . PHP_EOL;
        echo "XML:" . PHP_EOL;
        echo $customXmlPart->getXmlAsString() . PHP_EOL;

        foreach ($customXmlPart->getNamespaceSchemas() as $namespaceSchema) {
            echo "Namespace schema: " . $namespaceSchema . PHP_EOL;
        }

        echo PHP_EOL;
    }
} finally {
    $presentation->dispose();
}
```

[CustomXmlPart::getNamespaceSchemas](https://reference.aspose.com/slides/php-java/aspose.slides/customxmlpart/#getNamespaceSchemas) returns the XML schemas associated with the custom XML part. This information can be useful when auditing presentations that contain XML produced by external systems.

## **Read and Update XML Content and ItemId**

Use [CustomXmlPart::getXmlAsString](https://reference.aspose.com/slides/php-java/aspose.slides/customxmlpart/#getXmlAsString) to work with XML as a UTF-8 string, or [CustomXmlPart::getXmlData](https://reference.aspose.com/slides/php-java/aspose.slides/customxmlpart/#getXmlData) to work with the raw XML bytes. Use [setXmlAsString](https://reference.aspose.com/slides/php-java/aspose.slides/customxmlpart/#setXmlAsString) or [setXmlData](https://reference.aspose.com/slides/php-java/aspose.slides/customxmlpart/#setXmlData) to update the content.

The [CustomXmlPart::getItemId](https://reference.aspose.com/slides/php-java/aspose.slides/customxmlpart/#getItemId) method returns the UUID that identifies the custom XML part in the Office Open XML document. Use [setItemId](https://reference.aspose.com/slides/php-java/aspose.slides/customxmlpart/#setItemId) when an integration requires a new identifier.

This example prints the first part’s existing XML, uses [setXmlAsString](https://reference.aspose.com/slides/php-java/aspose.slides/customxmlpart/#setXmlAsString) to store a record whose workflow state is `Approved`, and prints the updated bytes as UTF-8 text. It saves the part with a new identifier.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("presentation.pptx");
try {
    $parts = $presentation->getAllCustomXmlParts();
    if (count(java_values($parts)) === 0) {
        echo "The presentation has no custom XML parts." . PHP_EOL;
        return;
    }

    $customXmlPart = $parts[0];

    // Read the current XML as text.
    $currentXmlContent = $customXmlPart->getXmlAsString();
    echo $currentXmlContent . PHP_EOL;

    // Update the XML as a UTF-8 string.
    $customXmlPart->setXmlAsString(
        '<metadata xmlns="urn:example:metadata">' .
            '<documentId>DOC-1001</documentId>' .
            '<workflowState>Approved</workflowState>' .
        '</metadata>'
    );

    // getXmlData provides the same XML content as raw bytes.
    $customXmlData = $customXmlPart->getXmlData();
    echo java_values($customXmlData) . PHP_EOL;

    // Replace the identifier when required by the integration.
    $UUID = new JavaClass("java.util.UUID");
    $customXmlPart->setItemId($UUID->randomUUID());

    $presentation->save("updated_custom_xml.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

When calling `setXmlAsString` or `setXmlData`, provide valid, non-empty XML. Use one representation or the other depending on whether the application works primarily with strings or byte data.

## **Remove a Custom XML Part**

Aspose.Slides provides several ways to remove custom XML data:

- [CustomXmlPart::remove](https://reference.aspose.com/slides/php-java/aspose.slides/customxmlpart/#remove) removes the custom XML part from the presentation.
- [CustomXmlPartCollection::remove](https://reference.aspose.com/slides/php-java/aspose.slides/customxmlpartcollection/#remove) removes a specific part from a custom XML part collection.
- [CustomXmlPartCollection::removeAt](https://reference.aspose.com/slides/php-java/aspose.slides/customxmlpartcollection/#removeAt) removes the part at a specified collection index.
- [CustomXmlPartCollection::clear](https://reference.aspose.com/slides/php-java/aspose.slides/customxmlpartcollection/#clear) removes all parts from a specific collection.

The example passes the first presentation-level part to [CustomXmlPartCollection::remove](https://reference.aspose.com/slides/php-java/aspose.slides/customxmlpartcollection/#remove) and saves the edited presentation.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("presentation.pptx");
try {
    $customXmlParts = $presentation->getCustomData()->getCustomXmlParts();

    if (java_values($customXmlParts->size()) > 0) {
        $customXmlPart = $customXmlParts->get_Item(0);
        $customXmlParts->remove($customXmlPart);
    }

    $presentation->save("custom_xml_removed.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

If you already have an `CustomXmlPart` and want to remove that part from the presentation rather than addressing a particular collection, call `$customXmlPart->remove()`.

To remove the first presentation-level part by index, check that the collection contains an item, call [CustomXmlPartCollection::removeAt](https://reference.aspose.com/slides/php-java/aspose.slides/customxmlpartcollection/#removeAt) with index zero, and save the edited file.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("presentation.pptx");
try {
    $customXmlParts = $presentation->getCustomData()->getCustomXmlParts();

    if (java_values($customXmlParts->size()) > 0) {
        $customXmlParts->removeAt(0);
    }

    $presentation->save("custom_xml_removed_by_index.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Clear All Custom XML Parts from a Collection**

Call [CustomXmlPartCollection::clear](https://reference.aspose.com/slides/php-java/aspose.slides/customxmlpartcollection/#clear) on the first slide's collection to remove all XML parts associated with that slide.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("presentation.pptx");
try {
    $presentation->getSlides()->get_Item(0)->getCustomData()->getCustomXmlParts()->clear();

    $presentation->save("slide_custom_xml_cleared.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

`clear` affects only the selected collection. For example, clearing a slide's collection does not clear the presentation-level or shape-level collections.

To remove every custom XML part in the presentation, iterate through [Presentation::getAllCustomXmlParts](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/#getAllCustomXmlParts) and call [CustomXmlPart::remove](https://reference.aspose.com/slides/php-java/aspose.slides/customxmlpart/#remove) on each part.

```php
use aspose\slides\Presentation;
use aspose\slides\SaveFormat;

$presentation = new Presentation("presentation.pptx");
try {
    foreach ($presentation->getAllCustomXmlParts() as $customXmlPart) {
        $customXmlPart->remove();
    }

    $presentation->save("all_custom_xml_removed.pptx", SaveFormat::Pptx);
} finally {
    $presentation->dispose();
}
```

## **Handle Linked or Shared Custom XML Parts**

In an Office Open XML presentation, the same custom XML part can be referenced from more than one presentation object. For example, an existing file can contain relationships from multiple slides or shapes to the same underlying custom XML part.

A shared part should be treated as one data object with multiple references:

- Calling `setXmlAsString`, `setXmlData`, or `setItemId` changes the underlying custom XML part, so the change applies wherever that part is referenced.
- `getItemId` can be used to identify the same custom XML part while auditing object-level collections.
- Removing a part from a specific `getCustomXmlParts()` collection removes it from that collection. Use `CustomXmlPart::remove()` when the part itself should be removed from the presentation.
- Before deleting or replacing a shared part, inspect the object-level collections to determine whether other slides or shapes still reference it.

The `add` overloads create a new custom XML part from XML content; they do not accept an existing `CustomXmlPart`. Therefore, shared relationships are most commonly encountered when loading presentations that already contain them.

The example groups presentation, slide, and shape references by [CustomXmlPart::getItemId](https://reference.aspose.com/slides/php-java/aspose.slides/customxmlpart/#getItemId) and prints the owners of each part referenced from more than one place.

```php
use aspose\slides\Presentation;

function registerCustomXmlParts($ownerName, $customXmlParts, &$referencesByItemId) {
    $partCount = java_values($customXmlParts->size());

    for ($i = 0; $i < $partCount; $i++) {
        $customXmlPart = $customXmlParts->get_Item($i);
        $itemId = java_values($customXmlPart->getItemId()->toString());

        if (!isset($referencesByItemId[$itemId])) {
            $referencesByItemId[$itemId] = [];
        }

        $referencesByItemId[$itemId][] = $ownerName;
    }
}

$presentation = new Presentation("presentation.pptx");
try {
    $referencesByItemId = [];

    registerCustomXmlParts(
        "Presentation",
        $presentation->getCustomData()->getCustomXmlParts(),
        $referencesByItemId
    );

    $slideCount = java_values($presentation->getSlides()->size());
    for ($slideIndex = 0; $slideIndex < $slideCount; $slideIndex++) {
        $slide = $presentation->getSlides()->get_Item($slideIndex);
        registerCustomXmlParts(
            "Slide " . ($slideIndex + 1),
            $slide->getCustomData()->getCustomXmlParts(),
            $referencesByItemId
        );

        $shapeCount = java_values($slide->getShapes()->size());
        for ($shapeIndex = 0; $shapeIndex < $shapeCount; $shapeIndex++) {
            $shape = $slide->getShapes()->get_Item($shapeIndex);
            registerCustomXmlParts(
                "Slide " . ($slideIndex + 1) . ", shape " . $shapeIndex,
                $shape->getCustomData()->getCustomXmlParts(),
                $referencesByItemId
            );
        }
    }

    foreach ($referencesByItemId as $itemId => $owners) {
        if (count($owners) > 1) {
            echo "Shared custom XML part: " . $itemId . PHP_EOL;

            foreach ($owners as $ownerName) {
                echo "  Referenced by: " . $ownerName . PHP_EOL;
            }
        }
    }
} finally {
    $presentation->dispose();
}
```

This type of audit is useful before modifying or deleting custom XML data in presentations created by external systems, because the same metadata part may participate in more than one relationship.


## **FAQ**

**How can I find all custom XML parts regardless of where they are stored?**

Use [Presentation::getAllCustomXmlParts](https://reference.aspose.com/slides/php-java/aspose.slides/presentation/#getAllCustomXmlParts) to retrieve all custom XML parts in the presentation.

**Should I use `setXmlAsString` or `setXmlData` to update a custom XML part?**

Use `setXmlAsString` when the application works with UTF-8 XML text. Use `setXmlData` when the XML is already available as a byte array or when binary-oriented processing is more convenient. Both representations refer to the XML content of the same custom XML part.
