---
title: "Process Presentations with Large Media"
type: docs
weight: 30
url: /python-net/examples/optimization-batch/large-media/
description: "Copy a presentation with embedded media using BLOB storage, and measure the native process’s peak resident memory."
---

Copy a presentation with embedded media using BLOB storage, and measure the native process’s peak resident memory.

## Download and run

[Download the example](example.zip) and extract it. The program generates its own input.

Use CPython 3.12.2 on Windows x64 or CPython 3.12.16 on Debian 12 x64. The requirements file pins Aspose.Slides for Python via .NET 26.11.0. For full text, set `ASPOSE_LICENSE_PATH` to your valid license file before running. Evaluation mode can truncate slide text. See the [setup guide](/slides/python-net/examples/getting-started/).

Run from the extracted folder. To use the printed code, save it as `example.py` in that folder.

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

The program first generates a reproducible 12 MiB WAV in a separate process. Set a 1 MiB BLOB threshold, allow temporary files, and keep the input stream open through presentation disposal. Use a separate temporary folder for the SDK and remove it after the stream is closed.

```python
from hashlib import file_digest
from importlib.metadata import version
import json
import os
from pathlib import Path
import platform
from random import Random
import subprocess
import sys
import sysconfig
import tempfile
import wave
from zipfile import ZipFile

import aspose.slides as slides


def peak_working_set():
    if os.name != "nt":
        import resource

        # Linux reports ru_maxrss in KiB.
        return resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024

    import ctypes as c
    from ctypes import wintypes as w

    class MemoryCounters(c.Structure):
        _fields_ = [("cb", w.DWORD), ("faults", w.DWORD)] + [
            (name, c.c_size_t) for name in (
                "peak_working_set", "working_set", "peak_paged_pool", "paged_pool",
                "peak_nonpaged_pool", "nonpaged_pool", "pagefile", "peak_pagefile",
            )
        ]

    current = c.windll.kernel32.GetCurrentProcess
    current.restype = w.HANDLE
    memory = c.WinDLL("psapi", use_last_error=True).GetProcessMemoryInfo
    memory.argtypes = (w.HANDLE, c.POINTER(MemoryCounters), w.DWORD)
    memory.restype = w.BOOL
    counters = MemoryCounters()
    counters.cb = c.sizeof(counters)
    if not memory(current(), c.byref(counters), counters.cb):
        raise c.WinError(c.get_last_error())
    return counters.peak_working_set


def create_input(source):
    wav_path = source.with_suffix(".wav")
    # Seeded PCM blocks make a reproducible, uncompressed 12 MiB media payload.
    noise = Random(137)
    with wave.open(str(wav_path), "wb") as wav:
        wav.setparams((1, 2, 44100, 0, "NONE", "not compressed"))
        for _ in range(12):
            wav.writeframesraw(noise.randbytes(1 << 20))
    with wav_path.open("rb") as stream, slides.Presentation() as deck:
        slide = deck.slides[0]
        label = slide.shapes.add_auto_shape(slides.ShapeType.RECTANGLE, 40, 40, 400, 80)
        label.add_text_frame("Large media example")
        audio = deck.audios.add_audio(stream, slides.LoadingStreamBehavior.KEEP_LOCKED)
        slide.shapes.add_audio_frame_embedded(50, 160, 90, 70, audio)
        deck.save(str(source), slides.export.SaveFormat.PPTX)
    wav_path.unlink()


def media_digest(path):
    with ZipFile(path) as package:
        name, = [name for name in package.namelist() if name.startswith("ppt/media/") and name.endswith(".wav")]
        with package.open(name) as member:
            return package.getinfo(name).file_size, file_digest(member, "sha256").hexdigest()


def main():
    license_path = os.environ.get("ASPOSE_LICENSE_PATH")
    if license_path:
        slides.License().set_license(license_path)
    if len(sys.argv) == 3 and sys.argv[1] == "--create-fixture":
        create_input(Path(sys.argv[2]))
        return

    output = Path("output")
    try:
        output.mkdir()
    except FileExistsError:
        raise SystemExit("Rename output or run from a new extracted folder.") from None
    target = output / "media-copy.pptx"
    with tempfile.TemporaryDirectory(prefix="slides media ") as directory:
        work = Path(directory)
        source, spool = work / "source.pptx", work / "blob-spool"
        spool.mkdir()
        # Keep fixture generation outside the measured conversion process.
        subprocess.run([sys.executable, str(Path(__file__).resolve()), "--create-fixture", str(source)], check=True)
        options = slides.LoadOptions()
        blob = options.blob_management_options
        blob.presentation_locking_behavior = slides.PresentationLockingBehavior.KEEP_LOCKED
        blob.is_temporary_files_allowed = True
        blob.max_blobs_bytes_in_memory = 1 << 20
        blob.temp_files_root_path = str(spool)
        with source.open("rb") as stream:
            with slides.Presentation(stream, options) as deck:
                text = deck.slides[0].shapes[0].text_frame.text
                deck.save(str(target), slides.export.SaveFormat.PPTX)
            stream_owned_by_caller = not stream.closed
        peak = peak_working_set()
        before, after = media_digest(source), media_digest(target)
        remaining = len(list(spool.iterdir()))
    report = {
        "python": platform.python_version(),
        "system": platform.system(),
        "architecture": platform.machine() or sysconfig.get_platform(),
        "sdk": version("aspose.slides"),
        "peak_working_set_bytes": peak,
        "positive_peak_measurement": peak > 0,
        "blob_limit_bytes": 1 << 20,
        "embedded_audio_bytes": before[0],
        "audio_preserved": before == after,
        "spool_files_after_disposal": remaining,
        "temp_storage_removed": not work.exists(),
        "caller_owned_stream_closed": stream_owned_by_caller and stream.closed,
        "evaluation_marker_present": "evaluation version limitation" in text,
    }
    (output / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(output / "report.json")


if __name__ == "__main__":
    main()
```

## Expected results

Open `output/media-copy.pptx`. The report lists the tested Python, SDK, OS and architecture, the native process peak working set, the preserved media size and checksum comparison, and temporary-storage cleanup.

The BLOB threshold applies to BLOB storage. Other work still uses native memory. Treat the measured peak as a result for this fixture and environment.

Rename `output` or start in a new extracted folder before running again.

See also [Manage BLOB storage](/slides/python-net/manage-blob/), [Open presentations](/slides/python-net/open-presentation/).
