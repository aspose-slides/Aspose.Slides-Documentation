import json
import os
from pathlib import Path

import aspose.slides as slides

base = Path(__file__).resolve().parent
output = Path.cwd() / 'output'
output.mkdir(exist_ok=True)

license_path = os.environ.get('ASPOSE_LICENSE_PATH')
if license_path:
    slides.License().set_license(license_path)

slides.FontsLoader.load_external_fonts([str(base / 'fonts')])
message = 'Python example verification'
with slides.Presentation() as presentation:
    shape = presentation.slides[0].shapes.add_auto_shape(
        slides.ShapeType.RECTANGLE, 30, 30, 400, 100)
    shape.add_text_frame(message)
    shape.text_frame.paragraphs[0].portions[0].portion_format.latin_font = slides.FontData('Noto Sans')
    presentation.save(str(output / 'example.pptx'), slides.export.SaveFormat.PPTX)
    presentation.save(str(output / 'example.pdf'), slides.export.SaveFormat.PDF)
    size = presentation.slide_size.size
    with presentation.slides[0].get_image(320 / size.width, 180 / size.height) as image:
        image.save(str(output / 'example.png'), slides.ImageFormat.PNG)

with slides.Presentation(str(output / 'example.pptx')) as reopened:
    text = reopened.slides[0].shapes[0].text_frame.text
    assert len(reopened.slides) == 1

truncated = 'evaluation version limitation' in text
assert text == message if license_path else truncated
result = {'slides': 1, 'licensed': bool(license_path), 'text': text,
          'text_preserved': text == message, 'evaluation_truncated': truncated}
(output / 'result.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
print(json.dumps(result))
