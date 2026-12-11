---
title: Manage Custom XML Parts in PowerPoint Presentations in C++
linktitle: Custom XML Parts
type: docs
weight: 302
url: /cpp/manage-custom-xml-parts/
keywords:
- custom XML part
- XML metadata
- ItemId
- shared XML
- PowerPoint
- PPTX
- C++
- Aspose.Slides
description: "Add, read, update, and remove custom XML parts on PowerPoint presentations, slides, and shapes in C++. Identify shared parts before editing them."
---

## **Overview**

A custom XML part stores an XML document inside a PPTX file. The package uses Office Open XML relationships to associate the part with a presentation, slide, or shape. Use a presentation-level part for document-wide data, such as a workflow record. Attach a part to a slide or shape when the data describes that object.

The [ICustomData::get_CustomXmlParts](https://reference.aspose.com/slides/cpp/aspose.slides/icustomdata/get_customxmlparts/) method returns the collection of custom XML parts associated with a particular presentation object. For example:

- `presentation->get_CustomData()->get_CustomXmlParts()` contains custom XML parts associated with the presentation itself.
- `slide->get_CustomData()->get_CustomXmlParts()` contains custom XML parts associated with a specific slide.
- `shape->get_CustomData()->get_CustomXmlParts()` contains custom XML parts associated with a specific shape.

Use [Presentation::get_AllCustomXmlParts](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/get_allcustomxmlparts/) when you need to inspect all custom XML parts in the presentation regardless of where they are associated.

## **Add a Custom XML Part to a Presentation**

Use [ICustomXmlPartCollection::Add](https://reference.aspose.com/slides/cpp/aspose.slides/icustomxmlpartcollection/add/) to add XML data to a custom XML part collection. The XML must be valid and non-empty.

The example stores a document ID and workflow state in [Presentation::get_CustomData](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/get_customdata/) and assigns a new identifier with [set_ItemId](https://reference.aspose.com/slides/cpp/aspose.slides/icustomxmlpart/set_itemid/) before saving the PPTX.

```cpp
#include <DOM/ICustomData.h>
#include <DOM/ICustomXmlPart.h>
#include <DOM/ICustomXmlPartCollection.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <system/guid.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

System::String customXmlContent =
    u"<?xml version=\"1.0\" encoding=\"UTF-8\"?>"
    u"<metadata xmlns=\"urn:example:metadata\">"
        u"<documentId>DOC-1001</documentId>"
        u"<workflowState>Draft</workflowState>"
    u"</metadata>";

auto presentation = System::MakeObject<Presentation>();
auto customXmlPart = presentation->get_CustomData()->get_CustomXmlParts()->Add(customXmlContent);

// Add assigns an identifier automatically. Set a specific GUID only when required.
customXmlPart->set_ItemId(System::Guid::NewGuid());

presentation->Save(u"presentation_with_custom_xml.pptx", SaveFormat::Pptx);
```

The `Add` method can also accept XML as a byte array or stream, which is useful when XML content is already available in binary form.

## **Add a Custom XML Part to a Slide or Shape**

Custom XML data can be associated with a specific slide or shape instead of the whole presentation. This is useful when metadata describes only one object, such as a template key, external record identifier, or binding information.

Call [ICustomXmlPartCollection::Add](https://reference.aspose.com/slides/cpp/aspose.slides/icustomxmlpartcollection/add/) on each object's collection to store the template key with the slide and the customer record ID with the shape.

```cpp
#include <DOM/IAutoShape.h>
#include <DOM/ICustomData.h>
#include <DOM/ICustomXmlPartCollection.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/ITextFrame.h>
#include <DOM/Presentation.h>
#include <DOM/ShapeType.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>();
auto slide = presentation->get_Slide(0);

slide->get_CustomData()->get_CustomXmlParts()->Add(
    u"<slideMetadata xmlns=\"urn:example:slides\">"
        u"<templateKey>TitleSlide</templateKey>"
    u"</slideMetadata>");

auto shape = slide->get_Shapes()->AddAutoShape(ShapeType::Rectangle, 50.0f, 50.0f, 250.0f, 80.0f);

shape->get_TextFrame()->set_Text(u"Customer data");
shape->get_CustomData()->get_CustomXmlParts()->Add(
    u"<shapeMetadata xmlns=\"urn:example:shapes\">"
        u"<recordId>CRM-4281</recordId>"
    u"</shapeMetadata>");

presentation->Save(u"object_custom_xml.pptx", SaveFormat::Pptx);
```

The level at which a part is added determines which object's `get_CustomData()->get_CustomXmlParts()` collection contains the relationship to that part. Presentation-level data is appropriate for document-wide metadata, slide-level data for information that belongs to a particular slide, and shape-level data for metadata tied to an individual shape.

## **List and Audit All Custom XML Parts**

Use [Presentation::get_AllCustomXmlParts](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/get_allcustomxmlparts/) to retrieve all custom XML parts from a presentation. Each [ICustomXmlPart](https://reference.aspose.com/slides/cpp/aspose.slides/icustomxmlpart/) exposes its identifier, XML content, and associated namespace schemas.

For each part in `presentation.pptx`, the example prints its [identifier](https://reference.aspose.com/slides/cpp/aspose.slides/icustomxmlpart/get_itemid/), its XML as text from [get_XmlAsString](https://reference.aspose.com/slides/cpp/aspose.slides/icustomxmlpart/get_xmlasstring/), and any entries returned by [get_NamespaceSchemas](https://reference.aspose.com/slides/cpp/aspose.slides/icustomxmlpart/get_namespaceschemas/).

```cpp
#include <DOM/ICustomXmlPart.h>
#include <DOM/Presentation.h>
#include <system/console.h>

using namespace Aspose::Slides;

auto presentation = System::MakeObject<Presentation>(u"presentation.pptx");

for (auto customXmlPart : presentation->get_AllCustomXmlParts())
{
    System::Console::WriteLine(System::String(u"ItemId: ") + customXmlPart->get_ItemId().ToString());
    System::Console::WriteLine(u"XML:");
    System::Console::WriteLine(customXmlPart->get_XmlAsString());

    for (auto namespaceSchema : customXmlPart->get_NamespaceSchemas())
    {
        System::Console::WriteLine(System::String(u"Namespace schema: ") + namespaceSchema);
    }

    System::Console::WriteLine();
}
```

[ICustomXmlPart::get_NamespaceSchemas](https://reference.aspose.com/slides/cpp/aspose.slides/icustomxmlpart/get_namespaceschemas/) returns the XML schemas associated with the custom XML part. This information can be useful when auditing presentations that contain XML produced by external systems.

## **Read and Update XML Content and ItemId**

Use [ICustomXmlPart::get_XmlAsString](https://reference.aspose.com/slides/cpp/aspose.slides/icustomxmlpart/get_xmlasstring/) to work with XML as text, or [ICustomXmlPart::get_XmlData](https://reference.aspose.com/slides/cpp/aspose.slides/icustomxmlpart/get_xmldata/) to work with the raw XML bytes. Use [set_XmlAsString](https://reference.aspose.com/slides/cpp/aspose.slides/icustomxmlpart/set_xmlasstring/) or [set_XmlData](https://reference.aspose.com/slides/cpp/aspose.slides/icustomxmlpart/set_xmldata/) to update the part.

The [ICustomXmlPart::get_ItemId](https://reference.aspose.com/slides/cpp/aspose.slides/icustomxmlpart/get_itemid/) method returns the GUID that identifies the custom XML part in the Office Open XML document. The identifier can also be changed when an integration requires a new identifier.

This example prints the first part’s existing XML, calls [set_XmlAsString](https://reference.aspose.com/slides/cpp/aspose.slides/icustomxmlpart/set_xmlasstring/) to store a record whose workflow state is `Approved`, and prints the updated bytes as UTF-8 text. It saves the part with a new identifier.

```cpp
#include <DOM/ICustomXmlPart.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>
#include <system/console.h>
#include <system/guid.h>
#include <system/text/encoding.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>(u"presentation.pptx");
auto parts = presentation->get_AllCustomXmlParts();
if (parts->get_Length() == 0)
{
    System::Console::WriteLine(u"The presentation has no custom XML parts.");
    return;
}
auto customXmlPart = parts->idx_get(0);

// Read the current XML as text.
auto currentXmlContent = customXmlPart->get_XmlAsString();
System::Console::WriteLine(currentXmlContent);

// Update the XML as text.
customXmlPart->set_XmlAsString(
    u"<metadata xmlns=\"urn:example:metadata\">"
        u"<documentId>DOC-1001</documentId>"
        u"<workflowState>Approved</workflowState>"
    u"</metadata>");

// XmlData provides the same XML content as raw bytes.
auto customXmlData = customXmlPart->get_XmlData();
System::Console::WriteLine(System::Text::Encoding::get_UTF8()->GetString(customXmlData));

// Replace the identifier when required by the integration.
customXmlPart->set_ItemId(System::Guid::NewGuid());

presentation->Save(u"updated_custom_xml.pptx", SaveFormat::Pptx);
```

When calling `set_XmlAsString` or `set_XmlData`, provide valid, non-empty XML. Use one representation or the other depending on whether the application works primarily with strings or byte data.

## **Remove a Custom XML Part**

Aspose.Slides provides several ways to remove custom XML data:

- [ICustomXmlPart::Remove](https://reference.aspose.com/slides/cpp/aspose.slides/icustomxmlpart/remove/) removes the custom XML part from the presentation.
- [ICustomXmlPartCollection::Remove](https://reference.aspose.com/slides/cpp/aspose.slides/icustomxmlpartcollection/remove/) removes a specific part from a custom XML part collection.
- [ICustomXmlPartCollection::RemoveAt](https://reference.aspose.com/slides/cpp/aspose.slides/icustomxmlpartcollection/removeat/) removes the part at a specified collection index.
- [ICustomXmlPartCollection::Clear](https://reference.aspose.com/slides/cpp/aspose.slides/icustomxmlpartcollection/clear/) removes all parts from a specific collection.

The example passes the first presentation-level part to [ICustomXmlPartCollection::Remove](https://reference.aspose.com/slides/cpp/aspose.slides/icustomxmlpartcollection/remove/) and saves the edited presentation.

```cpp
#include <DOM/ICustomData.h>
#include <DOM/ICustomXmlPartCollection.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>(u"presentation.pptx");
auto customXmlParts = presentation->get_CustomData()->get_CustomXmlParts();

if (customXmlParts->get_Count() > 0)
{
    auto customXmlPart = customXmlParts->idx_get(0);
    customXmlParts->Remove(customXmlPart);
}

presentation->Save(u"custom_xml_removed.pptx", SaveFormat::Pptx);
```

If you already have an `ICustomXmlPart` and want to remove that part from the presentation rather than addressing a particular collection, call `customXmlPart->Remove()`.

To remove the first presentation-level part by index, check that the collection contains an item, call [ICustomXmlPartCollection::RemoveAt](https://reference.aspose.com/slides/cpp/aspose.slides/icustomxmlpartcollection/removeat/) with index zero, and save the edited file.

```cpp
#include <DOM/ICustomData.h>
#include <DOM/ICustomXmlPartCollection.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>(u"presentation.pptx");
auto customXmlParts = presentation->get_CustomData()->get_CustomXmlParts();

if (customXmlParts->get_Count() > 0)
{
    customXmlParts->RemoveAt(0);
}

presentation->Save(u"custom_xml_removed_by_index.pptx", SaveFormat::Pptx);
```

## **Clear All Custom XML Parts from a Collection**

Call [ICustomXmlPartCollection::Clear](https://reference.aspose.com/slides/cpp/aspose.slides/icustomxmlpartcollection/clear/) on the first slide's collection to remove all XML parts associated with that slide.

```cpp
#include <DOM/ICustomData.h>
#include <DOM/ICustomXmlPartCollection.h>
#include <DOM/ISlideCollection.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>(u"presentation.pptx");
presentation->get_Slide(0)->get_CustomData()->get_CustomXmlParts()->Clear();

presentation->Save(u"slide_custom_xml_cleared.pptx", SaveFormat::Pptx);
```

`Clear` affects only the selected collection. For example, clearing a slide's collection does not clear the presentation-level or shape-level collections.

To remove every custom XML part in the presentation, iterate through [Presentation::get_AllCustomXmlParts](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/get_allcustomxmlparts/) and call [ICustomXmlPart::Remove](https://reference.aspose.com/slides/cpp/aspose.slides/icustomxmlpart/remove/) on each part.

```cpp
#include <DOM/ICustomXmlPart.h>
#include <DOM/Presentation.h>
#include <Export/SaveFormat.h>

using namespace Aspose::Slides;
using namespace Aspose::Slides::Export;

auto presentation = System::MakeObject<Presentation>(u"presentation.pptx");

for (auto customXmlPart : presentation->get_AllCustomXmlParts())
{
    customXmlPart->Remove();
}

presentation->Save(u"all_custom_xml_removed.pptx", SaveFormat::Pptx);
```

## **Handle Linked or Shared Custom XML Parts**

In an Office Open XML presentation, the same custom XML part can be referenced from more than one presentation object. For example, an existing file can contain relationships from multiple slides or shapes to the same underlying custom XML part.

A shared part should be treated as one data object with multiple references:

- Calling `set_XmlAsString`, `set_XmlData`, or `set_ItemId` changes the underlying custom XML part, so the change applies wherever that part is referenced.
- `get_ItemId` can be used to identify the same custom XML part while auditing object-level collections.
- Removing a part from a specific `get_CustomXmlParts()` collection removes it from that collection. Use `ICustomXmlPart::Remove` when the part itself should be removed from the presentation.
- Before deleting or replacing a shared part, inspect the object-level collections to determine whether other slides or shapes still reference it.

The `Add` overloads create a new custom XML part from XML content; they do not accept an existing `ICustomXmlPart`. Therefore, shared relationships are most commonly encountered when loading presentations that already contain them.

The example groups presentation, slide, and shape references by [ICustomXmlPart::get_ItemId](https://reference.aspose.com/slides/cpp/aspose.slides/icustomxmlpart/get_itemid/) and prints the owners of each part referenced from more than one place.

```cpp
#include <algorithm>
#include <vector>
#include <DOM/ICustomData.h>
#include <DOM/ICustomXmlPart.h>
#include <DOM/ICustomXmlPartCollection.h>
#include <DOM/IShape.h>
#include <DOM/IShapeCollection.h>
#include <DOM/ISlide.h>
#include <DOM/ISlideCollection.h>
#include <DOM/Presentation.h>
#include <system/console.h>
#include <system/guid.h>
#include <system/string.h>

using namespace Aspose::Slides;

struct CustomXmlReferenceEntry
{
    System::Guid itemId;
    std::vector<System::String> owners;
};

auto presentation = System::MakeObject<Presentation>(u"presentation.pptx");
std::vector<CustomXmlReferenceEntry> referencesByItemId;

auto registerCustomXmlParts = [&referencesByItemId](
    const System::String& ownerName,
    const System::SharedPtr<ICustomXmlPartCollection>& customXmlParts)
{
    for (int32_t partIndex = 0; partIndex < customXmlParts->get_Count(); ++partIndex)
    {
        auto customXmlPart = customXmlParts->idx_get(partIndex);
        auto itemId = customXmlPart->get_ItemId();

        auto entry = std::find_if(
            referencesByItemId.begin(),
            referencesByItemId.end(),
            [&itemId](const CustomXmlReferenceEntry& referenceEntry)
            {
                return referenceEntry.itemId == itemId;
            });

        if (entry == referencesByItemId.end())
        {
            referencesByItemId.push_back({ itemId, { ownerName } });
        }
        else
        {
            entry->owners.push_back(ownerName);
        }
    }
};

registerCustomXmlParts(u"Presentation", presentation->get_CustomData()->get_CustomXmlParts());

for (int32_t slideIndex = 0; slideIndex < presentation->get_Slides()->get_Count(); ++slideIndex)
{
    auto slide = presentation->get_Slides()->idx_get(slideIndex);
    registerCustomXmlParts(
        System::String::Format(u"Slide {0}", slideIndex + 1),
        slide->get_CustomData()->get_CustomXmlParts());

    for (int32_t shapeIndex = 0; shapeIndex < slide->get_Shapes()->get_Count(); ++shapeIndex)
    {
        auto shape = slide->get_Shapes()->idx_get(shapeIndex);
        registerCustomXmlParts(
            System::String::Format(u"Slide {0}, shape {1}", slideIndex + 1, shapeIndex),
            shape->get_CustomData()->get_CustomXmlParts());
    }
}

for (const auto& referenceEntry : referencesByItemId)
{
    if (referenceEntry.owners.size() > 1)
    {
        System::Console::WriteLine(
            System::String(u"Shared custom XML part: ") + referenceEntry.itemId.ToString());

        for (const auto& ownerName : referenceEntry.owners)
        {
            System::Console::WriteLine(System::String(u"  Referenced by: ") + ownerName);
        }
    }
}
```

This type of audit is useful before modifying or deleting custom XML data in presentations created by external systems, because the same metadata part may participate in more than one relationship.


## **FAQ**

**How can I find all custom XML parts regardless of where they are stored?**

Use [Presentation::get_AllCustomXmlParts](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/get_allcustomxmlparts/) to retrieve all custom XML parts in the presentation.

**Should I use `set_XmlAsString` or `set_XmlData` to update a custom XML part?**

Use `set_XmlAsString` when the application works with XML text. Use `set_XmlData` when the XML is already available as a byte array or when binary-oriented processing is more convenient. Both representations refer to the XML content of the same custom XML part.
