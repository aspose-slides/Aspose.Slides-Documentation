---
title: "Run a Converter in Docker"
type: docs
weight: 30
url: /python-net/examples/application-integration/docker/
description: "Package the PPTX converter in a Debian 12 container and use mounts for its input and output."
---

Package the PPTX converter in a Debian 12 container and use mounts for its input and output.

## Download and run

[Download the example](example.zip) and extract it. Keep all supplied Python files and the `fixtures/` folder beside `example.py`.

Use CPython 3.12.2 on Windows x64 or CPython 3.12.16 on Debian 12 x64. The requirements file pins Aspose.Slides for Python via .NET 26.11.0. Set `ASPOSE_LICENSE_PATH` to a valid local license path before running for full text. Evaluation output can truncate text. See the [setup guide](/slides/python-net/examples/getting-started/).

Run from the extracted folder. To use the printed program, save it as `example.py` beside the supplied files.

**Windows PowerShell**

```powershell
docker build --platform linux/amd64 -t slides-python-converter .
$root = (Get-Location).Path
New-Item -ItemType Directory -Force -Path docker-output | Out-Null
docker run --rm --platform linux/amd64 --mount "type=bind,source=$root/fixtures,target=/input,readonly" --mount "type=bind,source=$root/docker-output,target=/results" slides-python-converter --source /input/alpha.pptx --output /results/run
```

**Linux shell**

```bash
docker build --platform linux/amd64 -t slides-python-converter .
mkdir -p docker-output
docker run --rm --platform linux/amd64 --user "$(id -u):$(id -g)" --mount "type=bind,source=$PWD/fixtures,target=/input,readonly" --mount "type=bind,source=$PWD/docker-output,target=/results" slides-python-converter --source /input/alpha.pptx --output /results/run
```

For a licensed run, add `--mount "type=bind,source=<absolute-license-path>,target=/run/aspose.lic,readonly"` and `--env ASPOSE_LICENSE_PATH=/run/aspose.lic` before the image name. Use a new result directory on the next run.

**Run the converter locally**

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe example.py
```

**Debian 12**

Install these native packages if needed.

```bash
sudo apt-get update
sudo apt-get install -y libgdiplus libicu72 libssl3 libfontconfig1 libfreetype6 libx11-6 libxext6 libxrender1 fonts-dejavu-core
```

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python example.py
```

## Example

The image pins the Python base by digest and installs the tested Aspose.Slides wheel, native libraries and DejaVu fonts. Build from the extracted download. Mount the source read-only and use a writable mount for results.

```python
import argparse
from importlib.metadata import version
import json
from pathlib import Path
import platform
import tempfile

from converter import InvalidPresentation, convert


def main():
    parser = argparse.ArgumentParser(description="Convert one PPTX to a PDF and PNG preview.")
    parser.add_argument("--source", type=Path, default=Path("fixtures/alpha.pptx"))
    parser.add_argument("--output", type=Path, default=Path("output"))
    args = parser.parse_args()
    if not args.source.is_file():
        parser.error("The input file is missing.")
    try:
        args.output.mkdir()
    except FileExistsError:
        parser.error("Choose a new output directory under the mounted output folder.")

    # Stage the three files on the same filesystem as the output.
    try:
        with tempfile.TemporaryDirectory(prefix=".conversion-", dir=args.output) as directory:
            staging = Path(directory)
            pdf, png = staging / "example.pdf", staging / "preview.png"
            report = convert(args.source, pdf, png)
            report.update(python=platform.python_version(), sdk=version("aspose.slides"), system=platform.system())
            manifest = staging / "report.json"
            manifest.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
            for file in (pdf, png, manifest):
                file.replace(args.output / file.name)
    except InvalidPresentation as error:
        parser.exit(2, f"{error}\n")
    print(args.output / "example.pdf")


if __name__ == "__main__":
    main()
```

## Dockerfile

```dockerfile
FROM python:3.12-slim-bookworm@sha256:44cf1793efa7c7a476bb0f2cff81443f4a072c90c1cb127e2924933daa3e8c64

RUN apt-get update && apt-get install -y --no-install-recommends \
    fonts-dejavu-core=2.37-6 \
    libfontconfig1=2.14.1-4 \
    libfreetype6=2.12.1+dfsg-5+deb12u4 \
    libgdiplus=6.1+dfsg-1+b1 \
    libicu72=72.1-3+deb12u1 \
    libssl3=3.0.22-1~deb12u2 \
    libx11-6=2:1.8.4-2+deb12u2 \
    libxext6=2:1.3.4-1+b1 \
    libxrender1=1:0.9.10-1.1 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /opt/converter
COPY requirements.txt .
RUN python -m pip install --no-cache-dir --only-binary=:all: -r requirements.txt
COPY example.py converter.py ./
ENTRYPOINT ["python", "/opt/converter/example.py"]
```

## Expected results

Open `docker-output/run/example.pdf` and `preview.png` on the host. The report records the actual Python and SDK versions and evaluation mode. The image contains the converter source and its published dependencies.

The example image targets linux/amd64. Supply any license at runtime through a read-only mount.

See also [Install Aspose.Slides](/slides/python-net/installation/), [Work with fonts](/slides/python-net/custom-font/).
