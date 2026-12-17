---
title: Clone Presentation Slides in C++
linktitle: Clone Slides
type: docs
weight: 40
url: /cpp/clone-slides/
keywords:
- clone slide
- copy slide
- save slide
- PowerPoint
- OpenDocument
- presentation
- C++
- Aspose.Slides
description: "Quickly duplicate PowerPoint slides with Aspose.Slides for C++. Follow our clear code examples to automate PPT creation in seconds and eliminate manual work."
---

## **Introduction**

Cloning is the process of making an exact copy or replica of something. Aspose.Slides for C++ also makes it possible to make a copy or clone of any slide and then insert that cloned slide to the current or any other opened presentation. The process of slide cloning creates a new slide that can be modified by developers without changing the original slide. There are several possible ways to clone a slide:

- Clone at End within a Presentation.
- Clone at Another Position with in Presentation.
- Clone at End in another Presentation.
- Clone at Another Position in another Presentation.
- Clone at specific position in another Presentation.

In Aspose.Slides for C++, (a collection of [ISlide](https://reference.aspose.com/slides/cpp/aspose.slides/islide/) objects) exposed by the [Presentation](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/) object provides the [AddClone](https://reference.aspose.com/slides/cpp/aspose.slides/islidecollection/addclone/) and [InsertClone](https://reference.aspose.com/slides/cpp/aspose.slides/islidecollection/insertclone/) methods to perform the above types of slide cloning

## **Clone a Slide at the End of a Presentation**
If you want to clone a slide and then use it within the same presentation file at the end of the existing slides, use the [AddClone](https://reference.aspose.com/slides/cpp/aspose.slides/islidecollection/addclone/) method according to the steps listed below:

1. Create an instance of the [Presentation](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/) class.
1. Instantiate the [ISlideCollection](https://reference.aspose.com/slides/cpp/aspose.slides/islidecollection/) class by referencing the Slides collection exposed by the [Presentation](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/) object.
1. Call the [AddClone](https://reference.aspose.com/slides/cpp/aspose.slides/islidecollection/addclone/) method exposed by the [ISlideCollection](https://reference.aspose.com/slides/cpp/aspose.slides/islidecollection/) object and pass the slide to be cloned as a parameter to the [AddClone](https://reference.aspose.com/slides/cpp/aspose.slides/islidecollection/addclone/) method.
1. Write the modified presentation file.

In the example given below, we have cloned a slide (lying at the first position – zero index – of the presentation) to the end of the presentation.

{{< gist "aspose-slides" "a690df625dc0b1fff869ab198affe7a4" "Examples-SlidesCPP-CloneWithinSamePresentationToEnd-CloneWithinSamePresentationToEnd.cpp" >}}


## **Clone a Slide to Another Position within a Presentation**
 in Presentation**
If you want to clone a slide and then use it within the same presentation file but at a different position, use the [InsertClone](https://reference.aspose.com/slides/cpp/aspose.slides/islidecollection/insertclone/) method:

1. Create an instance of the [Presentation](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/) class.
1. Instantiate the class by referencing the **Slides** collection exposed by the [Presentation](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/) object.
1. Call the [InsertClone](https://reference.aspose.com/slides/cpp/aspose.slides/islidecollection/insertclone/) method exposed by the [ISlideCollection](https://reference.aspose.com/slides/cpp/aspose.slides/islidecollection/) object and pass the slide to be cloned along with the index for the new position as a parameter to the [InsertClone](https://reference.aspose.com/slides/cpp/aspose.slides/islidecollection/insertclone/) method.
1. Write the modified presentation as a PPTX file.

In the example given below, we have cloned a slide (lying at the zero index – position 1 – of the presentation) to index 1 – Position 2 – of the presentation.

{{< gist "aspose-slides" "a690df625dc0b1fff869ab198affe7a4" "Examples-SlidesCPP-CloneWithInSamePresentation-CloneWithInSamePresentation.cpp" >}}

## **Clone a Slide at the End of Another Presentation**
If you need to clone a slide from one presentation and use it in another presentation file, at the end of the existing slides:

1. Create an instance of the [Presentation](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/) class containing the presentation the slide will be cloned from.
1. Create an instance of the [Presentation](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/) class containing the destination presentation that the slide will be added to.
1. Instantiate the [ISlideCollection](https://reference.aspose.com/slides/cpp/aspose.slides/islidecollection/) class by referencing the **Slides** collection exposed by the Presentation object of the destination presentation.
1. Call the [AddClone](https://reference.aspose.com/slides/cpp/aspose.slides/islidecollection/addclone/) method exposed by the [ISlideCollection](https://reference.aspose.com/slides/cpp/aspose.slides/islidecollection/) object and pass the slide from the source presentation as a parameter to the [AddClone](https://reference.aspose.com/slides/cpp/aspose.slides/islidecollection/addclone/) method.
1. Write the modified destination presentation file.

In the example given below, we have cloned a slide (from the first index of the source presentation) to the end of the destination presentation.

{{< gist "aspose-slides" "a690df625dc0b1fff869ab198affe7a4" "Examples-SlidesCPP-CloneAtEndOfAnotherPresentation-CloneAtEndOfAnotherPresentation.cpp" >}}

## **Clone a Slide to Another Position in Another Presentation**
If you need to clone a slide from one presentation and use it in another presentation file, at a specific position:

1. Create an instance of the [Presentation](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/) class containing the source presentation the slide will be cloned from.
1. Create an instance of the [Presentation](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/) class containing the presentation the slide will be added to.
1. Instantiate the [ISlideCollection](https://reference.aspose.com/slides/cpp/aspose.slides/islidecollection/) class by referencing the Slides collection exposed by the Presentation object of the destination presentation.
1. Call the [InsertClone](https://reference.aspose.com/slides/cpp/aspose.slides/islidecollection/insertclone/) method exposed by the [ISlideCollection](https://reference.aspose.com/slides/cpp/aspose.slides/islidecollection/) object and pass the slide from the source presentation along with the desired position as parameter to the [InsertClone](https://reference.aspose.com/slides/cpp/aspose.slides/islidecollection/insertclone/) method.
1. Write the modified destination presentation file.

In the example given below, we have cloned a slide (from the zero index of the source presentation) to index 1 (position 2) of the destination presentation.

{{< gist "aspose-slides" "a690df625dc0b1fff869ab198affe7a4" "Examples-SlidesCPP-CloneAtEndOfAnotherPresentation-CloneAtEndOfAnotherPresentation.cpp" >}}
## **Clone a Slide at a Specific Position in Another Presentation**
If you need to clone a slide with master slide from one presentation from and use it in another presentation , you need to clone the desired master slide from source presentation to destination presentation first. Then you need to use that master slide for cloning slide with master slide. The **AddClone(ISlide, IMasterSlide)** expects master slide from destination presentation rather than from source presentation. In order to clone the slide with master, please follow the steps below:

1. Create an instance of the [Presentation](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/) class containing the source presentation the slide will be cloned from.
1. Create an instance of the [Presentation](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/) class containing the destination presentation the slide will be cloned to.
1. Access the slide to be cloned along with the master slide.
1. Instantiate the [IMasterSlideCollection](https://reference.aspose.com/slides/cpp/aspose.slides/imasterslidecollection/) class by referencing the Masters collection exposed by the [Presentation](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/) object of the destination presentation.
1. Call the [AddClone](https://reference.aspose.com/slides/cpp/aspose.slides/islidecollection/addclone/) method exposed by the [IMasterSlideCollection](https://reference.aspose.com/slides/cpp/aspose.slides/imasterslidecollection/) object and pass the master from the source PPTX to be cloned as parameter to the [AddClone](https://reference.aspose.com/slides/cpp/aspose.slides/islidecollection/addclone/) method.
1. Instantiate the [ISlideCollection](https://reference.aspose.com/slides/cpp/aspose.slides/islidecollection/) class by setting the reference to the Slides collection exposed by the [Presentation](https://reference.aspose.com/slides/cpp/aspose.slides/presentation/) object of the destination presentation.
1. Call the [AddClone](https://reference.aspose.com/slides/cpp/aspose.slides/islidecollection/addclone/) method exposed by the [ISlideCollection](https://reference.aspose.com/slides/cpp/aspose.slides/islidecollection/) object and pass the slide from the source presentation to be cloned and master slide as parameter to the [AddClone](https://reference.aspose.com/slides/cpp/aspose.slides/islidecollection/addclone/) method.
1. Write the modified destination presentation file.

In the example given below, we have cloned a slide with master (lying at the zero index of the source presentation) to the end of the destination presentation using master from source slide.

{{< gist "aspose-slides" "a690df625dc0b1fff869ab198affe7a4" "Examples-SlidesCPP-CloneToAnotherPresentationWithMaster-CloneToAnotherPresentationWithMaster.cpp" >}}
## **Clone a Slide at the End of a Specified Section**
If you want to clone a slide and then use it within the same presentation file but at a different section, then use the [**AddClone()**](https://reference.aspose.com/slides/cpp/aspose.slides/islidecollection/addclone/) method exposed by the [**ISlideCollection** ](https://reference.aspose.com/slides/cpp/aspose.slides/islidecollection/)interface. Aspose.Slides for C++ makes it possible to clone a slide from the first section and then insert that cloned slide to the second section of the same presentation.

The following code snippet shows you how to clone a slide and insert the cloned slide into a specified section.

{{< gist "aspose-com-gists" "81aeb05e6d3a070aa76fdea22ed53bc7" "Examples-SlidesCPP-CloneSlideIntoSpecifiedSection-CloneSlideIntoSpecifiedSection.cpp" >}}

## **Ensure Matching Slide Size**

When cloning slides into another presentation, make sure the destination presentation has the same slide size as the source. If the slide sizes differ, Aspose.Slides does not automatically rescale the cloned shapes—their original coordinates and dimensions are preserved, which may cause the content to appear misaligned or extend beyond the slide boundaries.

You can set the destination presentation's slide size to match the source before cloning the master and slide:

```cpp
auto sourceSize = sourcePresentation->get_SlideSize()->get_Size();

targetPresentation->get_SlideSize()->SetSize(
    sourceSize.get_Width(), sourceSize.get_Height(), SlideSizeScaleType::DoNotScale);
```

Do this before cloning the master and the slide.

## **FAQ**

**Do speaker notes and reviewer comments get cloned?**

Yes. The notes page and review comments are included in the clone. If you don’t want them, [remove them](/slides/cpp/presentation-notes/) after insertion.

**How are charts and their data sources handled?**

The chart object, formatting, and embedded data are copied. If the chart was linked to an external source (e.g., an OLE-embedded workbook), that linkage is preserved as an [OLE object](/slides/cpp/manage-existing-ole-objects/#access-linked-ole-object-frame-properties). After moving between files, verify data availability and refresh behavior.

**Can I control the insertion position and sections for the clone?**

Yes. You can insert the clone at a specific slide index and place it into a chosen [section](/slides/cpp/slide-section/). If the target section doesn’t exist, create it first and then move the slide into it.

Related feature: [Clone slides between presentations](/slides/features/clone-slides/).
