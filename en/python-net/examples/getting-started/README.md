# Run the Python example

Extract the whole archive. Keep example.py, requirements.txt and fonts together.
Tested with CPython 3.12 and Aspose.Slides 26.11.0 on Windows x64 and Debian 12 x64.

Create a virtual environment: python -m venv .venv
Windows: .venv\Scripts\python -m pip install -r requirements.txt
Windows: .venv\Scripts\python example.py
Linux: .venv/bin/python -m pip install -r requirements.txt
Linux: .venv/bin/python example.py

On Debian 12 install the native libraries listed in the setup guide before running.
https://docs.aspose.com/slides/python-net/examples/getting-started/

The output directory contains a one-slide PPTX, a one-page PDF, a 320x180 PNG and
result.json. The supplied font is Noto Sans Regular; its OFL license and provenance
are included. No license is needed for the evaluation run. Evaluation truncates
the saved text and adds a watermark; result.json reports that limitation.
For unrestricted output set ASPOSE_LICENSE_PATH to your own valid license file.
Do not place the license in this folder or redistribute it with the sample.
