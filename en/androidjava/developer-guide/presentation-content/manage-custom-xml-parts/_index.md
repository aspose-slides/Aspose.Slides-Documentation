---
title: Manage Custom XML Parts in PowerPoint Presentations on Android
linktitle: Custom XML Parts
type: docs
weight: 302
url: /androidjava/manage-custom-xml-parts/
keywords:
- custom XML part
- XML metadata
- ItemId
- shared XML
- PowerPoint
- PPTX
- Android
- Java
- Aspose.Slides
description: "Add, read, update, and remove custom XML parts on PowerPoint presentations, slides, and shapes on Android. Identify shared parts before editing them."
---

## **Overview**

A custom XML part stores an XML document inside a PPTX file. The package uses Office Open XML relationships to associate the part with a presentation, slide, or shape. Use a presentation-level part for document-wide data, such as a workflow record. Attach a part to a slide or shape when the data describes that object.

The [ICustomData.getCustomXmlParts](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icustomdata/#getCustomXmlParts--) method returns the collection of custom XML parts associated with a particular presentation object. For example:

- `presentation.getCustomData().getCustomXmlParts()` contains custom XML parts associated with the presentation itself.
- `slide.getCustomData().getCustomXmlParts()` contains custom XML parts associated with a specific slide.
- `shape.getCustomData().getCustomXmlParts()` contains custom XML parts associated with a specific shape.

Use [Presentation.getAllCustomXmlParts](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presentation/#getAllCustomXmlParts--) when you need to inspect all custom XML parts in the presentation regardless of where they are associated.

## **Add a Custom XML Part to a Presentation**

Use [ICustomXmlPartCollection.add](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icustomxmlpartcollection/#add-java.lang.String-) to add XML data to a custom XML part collection. The XML must be valid and non-empty.

The example stores a document ID and workflow state in the custom data returned by [Presentation.getCustomData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presentation/#getCustomData--) and assigns the part a new UUID with [setItemId](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icustomxmlpart/#setItemId-java.util.UUID-) before saving the PPTX.

```java
import com.aspose.slides.*;
import java.util.UUID;

String customXmlContent =
    "<?xml version=\"1.0\" encoding=\"UTF-8\"?>" +
    "<metadata xmlns=\"urn:example:metadata\">" +
        "<documentId>DOC-1001</documentId>" +
        "<workflowState>Draft</workflowState>" +
    "</metadata>";

Presentation presentation = new Presentation();
try {
    ICustomXmlPart customXmlPart = presentation.getCustomData().getCustomXmlParts().add(customXmlContent);

    // add assigns an identifier automatically. Set a specific UUID only when required.
    customXmlPart.setItemId(UUID.randomUUID());

    presentation.save("presentation_with_custom_xml.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

The `add` method can also accept XML as a byte array or stream, which is useful when XML content is already available in binary form.

## **Add a Custom XML Part to a Slide or Shape**

Custom XML data can be associated with a specific slide or shape instead of the whole presentation. This is useful when metadata describes only one object, such as a template key, external record identifier, or binding information.

Call [ICustomXmlPartCollection.add](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icustomxmlpartcollection/#add-java.lang.String-) on each object's collection to store the template key with the slide and the customer record ID with the shape.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation();
try {
    ISlide slide = presentation.getSlides().get_Item(0);

    slide.getCustomData().getCustomXmlParts().add(
        "<slideMetadata xmlns=\"urn:example:slides\">" +
            "<templateKey>TitleSlide</templateKey>" +
        "</slideMetadata>");

    IAutoShape shape = slide.getShapes().addAutoShape(ShapeType.Rectangle, 50, 50, 250, 80);

    shape.getTextFrame().setText("Customer data");
    shape.getCustomData().getCustomXmlParts().add(
        "<shapeMetadata xmlns=\"urn:example:shapes\">" +
            "<recordId>CRM-4281</recordId>" +
        "</shapeMetadata>");

    presentation.save("object_custom_xml.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

The level at which a part is added determines which object's `getCustomData().getCustomXmlParts()` collection contains the relationship to that part. Presentation-level data is appropriate for document-wide metadata, slide-level data for information that belongs to a particular slide, and shape-level data for metadata tied to an individual shape.

## **List and Audit All Custom XML Parts**

Use [Presentation.getAllCustomXmlParts](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presentation/#getAllCustomXmlParts--) to retrieve all custom XML parts from a presentation. Each [ICustomXmlPart](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icustomxmlpart/) exposes its identifier, XML content, and associated namespace schemas.

For each part in `presentation.pptx`, the example prints its identifier from [getItemId](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icustomxmlpart/#getItemId--), its XML as text from [getXmlAsString](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icustomxmlpart/#getXmlAsString--), and any entries returned by [getNamespaceSchemas](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icustomxmlpart/#getNamespaceSchemas--).

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("presentation.pptx");
try {
    for (ICustomXmlPart customXmlPart : presentation.getAllCustomXmlParts()) {
        System.out.println("ItemId: " + customXmlPart.getItemId());
        System.out.println("XML:");
        System.out.println(customXmlPart.getXmlAsString());

        for (String namespaceSchema : customXmlPart.getNamespaceSchemas()) {
            System.out.println("Namespace schema: " + namespaceSchema);
        }

        System.out.println();
    }
} finally {
    presentation.dispose();
}
```

[ICustomXmlPart.getNamespaceSchemas](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icustomxmlpart/#getNamespaceSchemas--) returns the XML schemas associated with the custom XML part. This information can be useful when auditing presentations that contain XML produced by external systems.

## **Read and Update XML Content and ItemId**

Use [ICustomXmlPart.getXmlAsString](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icustomxmlpart/#getXmlAsString--) to work with XML as a UTF-8 string, or [ICustomXmlPart.getXmlData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icustomxmlpart/#getXmlData--) to work with the raw XML bytes. Use [setXmlAsString](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icustomxmlpart/#setXmlAsString-java.lang.String-) or [setXmlData](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icustomxmlpart/#setXmlData-byte---) to update the content.

The [ICustomXmlPart.getItemId](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icustomxmlpart/#getItemId--) method returns the UUID that identifies the custom XML part in the Office Open XML document. Use [setItemId](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icustomxmlpart/#setItemId-java.util.UUID-) when an integration requires a new identifier.

This example prints the first part’s existing XML, uses [setXmlAsString](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icustomxmlpart/#setXmlAsString-java.lang.String-) to store a record whose workflow state is `Approved`, and prints the updated bytes as UTF-8 text. It saves the part with a new identifier.

```java
import com.aspose.slides.*;
import java.nio.charset.StandardCharsets;
import java.util.UUID;

Presentation presentation = new Presentation("presentation.pptx");
try {
    ICustomXmlPart[] parts = presentation.getAllCustomXmlParts();
    if (parts.length == 0) {
        System.out.println("The presentation has no custom XML parts.");
        return;
    }

    ICustomXmlPart customXmlPart = parts[0];

    // Read the current XML as text.
    String currentXmlContent = customXmlPart.getXmlAsString();
    System.out.println(currentXmlContent);

    // Update the XML as a UTF-8 string.
    customXmlPart.setXmlAsString(
        "<metadata xmlns=\"urn:example:metadata\">" +
            "<documentId>DOC-1001</documentId>" +
            "<workflowState>Approved</workflowState>" +
        "</metadata>");

    // getXmlData provides the same XML content as raw bytes.
    byte[] customXmlData = customXmlPart.getXmlData();
    System.out.println(new String(customXmlData, StandardCharsets.UTF_8));

    // Replace the identifier when required by the integration.
    customXmlPart.setItemId(UUID.randomUUID());

    presentation.save("updated_custom_xml.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

When calling `setXmlAsString` or `setXmlData`, provide valid, non-empty XML. Use one representation or the other depending on whether the application works primarily with strings or byte data.

## **Remove a Custom XML Part**

Aspose.Slides provides several ways to remove custom XML data:

- [ICustomXmlPart.remove](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icustomxmlpart/#remove--) removes the custom XML part from the presentation.
- [ICustomXmlPartCollection.remove](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icustomxmlpartcollection/#remove-com.aspose.slides.ICustomXmlPart-) removes a specific part from a custom XML part collection.
- [ICustomXmlPartCollection.removeAt](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icustomxmlpartcollection/#removeAt-int-) removes the part at a specified collection index.
- [ICustomXmlPartCollection.clear](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icustomxmlpartcollection/#clear--) removes all parts from a specific collection.

The example passes the first presentation-level part to [ICustomXmlPartCollection.remove](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icustomxmlpartcollection/#remove-com.aspose.slides.ICustomXmlPart-) and saves the edited presentation.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("presentation.pptx");
try {
    ICustomXmlPartCollection customXmlParts = presentation.getCustomData().getCustomXmlParts();

    if (customXmlParts.size() > 0) {
        ICustomXmlPart customXmlPart = customXmlParts.get_Item(0);
        customXmlParts.remove(customXmlPart);
    }

    presentation.save("custom_xml_removed.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

If you already have an `ICustomXmlPart` and want to remove that part from the presentation rather than addressing a particular collection, call `customXmlPart.remove()`.

To remove the first presentation-level part by index, check that the collection contains an item, call [ICustomXmlPartCollection.removeAt](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icustomxmlpartcollection/#removeAt-int-) with index zero, and save the edited file.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("presentation.pptx");
try {
    ICustomXmlPartCollection customXmlParts = presentation.getCustomData().getCustomXmlParts();

    if (customXmlParts.size() > 0) {
        customXmlParts.removeAt(0);
    }

    presentation.save("custom_xml_removed_by_index.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Clear All Custom XML Parts from a Collection**

Call [ICustomXmlPartCollection.clear](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icustomxmlpartcollection/#clear--) on the first slide's collection to remove all XML parts associated with that slide.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("presentation.pptx");
try {
    presentation.getSlides().get_Item(0).getCustomData().getCustomXmlParts().clear();

    presentation.save("slide_custom_xml_cleared.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

`clear` affects only the selected collection. For example, clearing a slide's collection does not clear the presentation-level or shape-level collections.

To remove every custom XML part in the presentation, iterate through [Presentation.getAllCustomXmlParts](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presentation/#getAllCustomXmlParts--) and call [ICustomXmlPart.remove](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icustomxmlpart/#remove--) on each part.

```java
import com.aspose.slides.*;

Presentation presentation = new Presentation("presentation.pptx");
try {
    for (ICustomXmlPart customXmlPart : presentation.getAllCustomXmlParts()) {
        customXmlPart.remove();
    }

    presentation.save("all_custom_xml_removed.pptx", SaveFormat.Pptx);
} finally {
    presentation.dispose();
}
```

## **Handle Linked or Shared Custom XML Parts**

In an Office Open XML presentation, the same custom XML part can be referenced from more than one presentation object. For example, an existing file can contain relationships from multiple slides or shapes to the same underlying custom XML part.

A shared part should be treated as one data object with multiple references:

- Calling `setXmlAsString`, `setXmlData`, or `setItemId` changes the underlying custom XML part, so the change applies wherever that part is referenced.
- `getItemId` can be used to identify the same custom XML part while auditing object-level collections.
- Removing a part from a specific `getCustomXmlParts()` collection removes it from that collection. Use `ICustomXmlPart.remove()` when the part itself should be removed from the presentation.
- Before deleting or replacing a shared part, inspect the object-level collections to determine whether other slides or shapes still reference it.

The `add` overloads create a new custom XML part from XML content; they do not accept an existing `ICustomXmlPart`. Therefore, shared relationships are most commonly encountered when loading presentations that already contain them.

The example groups presentation, slide, and shape references by [ICustomXmlPart.getItemId](https://reference.aspose.com/slides/androidjava/com.aspose.slides/icustomxmlpart/#getItemId--) and prints the owners of each part referenced from more than one place.

```java
import com.aspose.slides.*;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.UUID;
import java.util.function.BiConsumer;

Presentation presentation = new Presentation("presentation.pptx");
try {
    Map<UUID, List<String>> referencesByItemId = new HashMap<>();

    BiConsumer<String, ICustomXmlPartCollection> registerCustomXmlParts =
        (ownerName, customXmlParts) -> {
            for (int i = 0; i < customXmlParts.size(); i++) {
                ICustomXmlPart customXmlPart = customXmlParts.get_Item(i);
                UUID itemId = customXmlPart.getItemId();

                if (!referencesByItemId.containsKey(itemId)) {
                    referencesByItemId.put(itemId, new ArrayList<>());
                }

                referencesByItemId.get(itemId).add(ownerName);
            }
        };

    registerCustomXmlParts.accept("Presentation", presentation.getCustomData().getCustomXmlParts());

    for (int slideIndex = 0; slideIndex < presentation.getSlides().size(); slideIndex++) {
        ISlide slide = presentation.getSlides().get_Item(slideIndex);
        registerCustomXmlParts.accept("Slide " + (slideIndex + 1), slide.getCustomData().getCustomXmlParts());

        for (int shapeIndex = 0; shapeIndex < slide.getShapes().size(); shapeIndex++) {
            IShape shape = slide.getShapes().get_Item(shapeIndex);
            registerCustomXmlParts.accept("Slide " + (slideIndex + 1) + ", shape " + shapeIndex, shape.getCustomData().getCustomXmlParts());
        }
    }

    for (Map.Entry<UUID, List<String>> referenceEntry : referencesByItemId.entrySet()) {
        if (referenceEntry.getValue().size() > 1) {
            System.out.println("Shared custom XML part: " + referenceEntry.getKey());

            for (String ownerName : referenceEntry.getValue()) {
                System.out.println("  Referenced by: " + ownerName);
            }
        }
    }
} finally {
    presentation.dispose();
}
```

This type of audit is useful before modifying or deleting custom XML data in presentations created by external systems, because the same metadata part may participate in more than one relationship.


## **FAQ**

**How can I find all custom XML parts regardless of where they are stored?**

Use [Presentation.getAllCustomXmlParts](https://reference.aspose.com/slides/androidjava/com.aspose.slides/presentation/#getAllCustomXmlParts--) to retrieve all custom XML parts in the presentation.

**Should I use `setXmlAsString` or `setXmlData` to update a custom XML part?**

Use `setXmlAsString` when the application works with UTF-8 XML text. Use `setXmlData` when the XML is already available as a byte array or when binary-oriented processing is more convenient. Both representations refer to the XML content of the same custom XML part.
