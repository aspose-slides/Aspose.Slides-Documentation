---
title: Create and Format PowerPoint Hyperlinks in Python
linktitle: Create and Format Hyperlinks
type: docs
weight: 10
url: /python-net/create-and-format-hyperlinks/
keywords:
- add hyperlink
- text hyperlink
- shape hyperlink
- media frame
- slide navigation
- table of contents
- hyperlink color
- hyperlink sound
- tooltip
- PowerPoint
- OpenDocument
- presentation
- Python
- Aspose.Slides
description: "Link text, shapes, and media frames to websites or slides in Python. Build a PowerPoint table of contents and customize link colors, sounds, and tooltips."
---

## **Overview**

Use Aspose.Slides for Python via .NET to make part of a text block or an entire object clickable. You can direct readers to a website or another slide and control how the link looks and responds.

To check existing links or clear them before replacing SmartArt text, see [Audit and Remove PowerPoint Hyperlinks in Python](/slides/python-net/audit-and-remove-hyperlinks/).

## **Add URL Hyperlinks**

You can assign a website URL to text, a shape, or a media frame. The element to which you assign the hyperlink determines the clickable area: a text portion links the selected text, while a shape or frame links the slide object.

For presentations containing relative hyperlinks, see [Manage the Hyperlink Base](/slides/python-net/presentation-properties/#manage-the-hyperlink-base) to read, change, or clear the document-level base.

### **Add URL Hyperlinks to Text**

To link text to a website, assign a [Hyperlink](https://reference.aspose.com/slides/python-net/aspose.slides/hyperlink/) to the text portion's [hyperlink_click](https://reference.aspose.com/slides/python-net/aspose.slides/portionformat/hyperlink_click/) property, as shown below. Only that portion of text becomes clickable.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    text_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 600, 50, False)
    text_shape.add_text_frame("Aspose: File Format APIs")

    portion_format = text_shape.text_frame.paragraphs[0].portions[0].portion_format
    portion_format.hyperlink_click = slides.Hyperlink("https://www.aspose.com/")
    portion_format.hyperlink_click.tooltip = "Explore Aspose file format APIs"
    portion_format.font_height = 32

    presentation.save("presentation-out.pptx", slides.export.SaveFormat.PPTX)
```

### **Add URL Hyperlinks to Shapes and Media Frames**

Assign a URL to the rectangle's [hyperlink_click](https://reference.aspose.com/slides/python-net/aspose.slides/shape/hyperlink_click/) property to make its entire area clickable. The [tooltip](https://reference.aspose.com/slides/python-net/aspose.slides/hyperlink/tooltip/) gives readers a hint about the destination when they hover over the rectangle. The same properties apply to picture, audio, and video frames.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 600, 50)
    shape.hyperlink_click = slides.Hyperlink("https://www.aspose.com/")
    shape.hyperlink_click.tooltip = "Explore Aspose file format APIs"

    presentation.save("presentation-out.pptx", slides.export.SaveFormat.PPTX)
```

## **Use Hyperlinks to Create a Table of Contents**

Internal hyperlinks let readers jump from a table of contents to a specific slide. The following example uses [set_internal_hyperlink_click](https://reference.aspose.com/slides/python-net/aspose.slides/hyperlinkmanager/set_internal_hyperlink_click/) to link the “Page 2” text on the first slide to the second slide.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    first_slide = presentation.slides[0]
    second_slide = presentation.slides.add_empty_slide(first_slide.layout_slide)

    table_of_contents = first_slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 40, 40, 300, 100)
    table_of_contents.fill_format.fill_type = slides.FillType.NO_FILL
    table_of_contents.line_format.fill_format.fill_type = slides.FillType.NO_FILL
    table_of_contents.text_frame.paragraphs.clear()

    paragraph = slides.Paragraph()
    paragraph.paragraph_format.default_portion_format.fill_format.fill_type = slides.FillType.SOLID
    paragraph.paragraph_format.default_portion_format.fill_format.solid_fill_color.color = "Black"
    paragraph.text = "Title of slide 2 .......... "

    link_portion = slides.Portion()
    link_portion.text = "Page 2"
    link_portion.portion_format.hyperlink_manager.set_internal_hyperlink_click(second_slide)

    paragraph.portions.add(link_portion)

    table_of_contents.text_frame.paragraphs.add(paragraph)

    presentation.save("link_to_slide.pptx", slides.export.SaveFormat.PPTX)
```

## **Format Hyperlinks**

You can change the color of linked text, play or stop a sound when a reader activates a link, and set the tooltip that appears on hover.

### **Color**

The [color_source](https://reference.aspose.com/slides/python-net/aspose.slides/hyperlink/color_source/) property of [Hyperlink](https://reference.aspose.com/slides/python-net/aspose.slides/hyperlink/) determines whether a hyperlink uses the presentation's hyperlink color or the text portion's formatting. To apply a custom text color, select [HyperlinkColorSource.PORTION_FORMAT](https://reference.aspose.com/slides/python-net/aspose.slides/hyperlinkcolorsource/) and set the portion's fill color. This feature was introduced in PowerPoint 2019; older versions do not apply this setting.

In this example, setting [color_source](https://reference.aspose.com/slides/python-net/aspose.slides/hyperlink/color_source/) on the first link makes its text appear red. The second link keeps the presentation's hyperlink color.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    slide = presentation.slides[0]

    colored_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 450, 50, False)
    colored_shape.add_text_frame("This hyperlink uses a custom color.")

    colored_portion_format = colored_shape.text_frame.paragraphs[0].portions[0].portion_format
    colored_portion_format.hyperlink_click = slides.Hyperlink("https://www.aspose.com/")
    colored_portion_format.hyperlink_click.color_source = slides.HyperlinkColorSource.PORTION_FORMAT
    colored_portion_format.fill_format.fill_type = slides.FillType.SOLID
    colored_portion_format.fill_format.solid_fill_color.color = "Red"

    default_shape = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 200, 450, 50, False)
    default_shape.add_text_frame("This hyperlink uses the default color.")
    default_shape.text_frame.paragraphs[0].portions[0].portion_format.hyperlink_click = slides.Hyperlink("https://www.aspose.com/")

    presentation.save("presentation-out-hyperlink.pptx", slides.export.SaveFormat.PPTX)
```

### **Sound**

A hyperlink can play a sound when activated or stop a sound that is already playing. Use the following properties to configure these behaviors:

- [Hyperlink.sound](https://reference.aspose.com/slides/python-net/aspose.slides/hyperlink/sound/) specifies the audio associated with the hyperlink.
- [Hyperlink.stop_sound_on_click](https://reference.aspose.com/slides/python-net/aspose.slides/hyperlink/stop_sound_on_click/) controls whether activating the hyperlink stops the previous sound.

#### **Add a Hyperlink Sound**

The button on the first slide uses [sound](https://reference.aspose.com/slides/python-net/aspose.slides/hyperlink/sound/) to play audio from a WAV file when the reader clicks to advance. On the second slide, a separate button uses [stop_sound_on_click](https://reference.aspose.com/slides/python-net/aspose.slides/hyperlink/stop_sound_on_click/) to stop playback and keep the reader on that slide.

```python
import aspose.slides as slides

with slides.Presentation() as presentation:
    first_slide = presentation.slides[0]

    with open("sampleaudio.wav", "rb") as audio_file:
        audio_data = audio_file.read()
    hyperlink_sound = presentation.audios.add_audio(audio_data)
    
    play_button = first_slide.shapes.add_auto_shape(slides.ShapeType.SOUND_BUTTON, 100, 100, 100, 50)
    play_button.hyperlink_click = slides.Hyperlink.next_slide
    if not play_button.hyperlink_click.stop_sound_on_click and play_button.hyperlink_click.sound is None:
        play_button.hyperlink_click.sound = hyperlink_sound

    second_slide = presentation.slides.add_empty_slide(first_slide.layout_slide)

    stop_button = second_slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 100, 100, 100, 50)
    stop_button.hyperlink_click = slides.Hyperlink.no_action
    stop_button.hyperlink_click.stop_sound_on_click = True
    
    presentation.save("hyperlink-sound.pptx", slides.export.SaveFormat.PPTX)
```

#### **Extract a Hyperlink Sound**

The following example opens the presentation created above and reads the first shape's hyperlink audio into memory through [sound](https://reference.aspose.com/slides/python-net/aspose.slides/hyperlink/sound/) and [binary_data](https://reference.aspose.com/slides/python-net/aspose.slides/audio/binary_data/).

```python
import aspose.slides as slides

with slides.Presentation("hyperlink-sound.pptx") as presentation:
    if len(presentation.slides) > 0 and len(presentation.slides[0].shapes) > 0:
        hyperlink = presentation.slides[0].shapes[0].hyperlink_click
        sound = hyperlink.sound if hyperlink is not None else None
        if sound is not None:
            audio_data = sound.binary_data
            print(f"Extracted {len(audio_data)} bytes of hyperlink audio.")
        else:
            print("The first shape has no hyperlink sound.")
    else:
        print("The presentation has no first slide or shape to inspect.")
```

### **Tooltip and Interaction Settings**

You can update the following [Hyperlink](https://reference.aspose.com/slides/python-net/aspose.slides/hyperlink/) properties after assigning a hyperlink to text or a shape:

- [tooltip](https://reference.aspose.com/slides/python-net/aspose.slides/hyperlink/tooltip/) sets the text that a viewer can display as a hint for the link.
- [target_frame](https://reference.aspose.com/slides/python-net/aspose.slides/hyperlink/target_frame/) specifies the target frame within a parent HTML frameset, when applicable.
- [history](https://reference.aspose.com/slides/python-net/aspose.slides/hyperlink/history/) controls whether activating the link adds its destination to the list of viewed hyperlinks.
- [highlight_click](https://reference.aspose.com/slides/python-net/aspose.slides/hyperlink/highlight_click/) controls whether the hyperlink is highlighted when clicked.

## **FAQ**

**How can I link to a section or its first slide?**

Sections in PowerPoint group slides, but an internal hyperlink targets an individual slide. To create navigation to a section, link to the first slide in that section.

**Can I attach a hyperlink to master slide elements so it works on all slides?**

Yes. Master slide and layout elements support hyperlinks. Links on these elements are available during the slide show on slides that use the corresponding master or layout.
