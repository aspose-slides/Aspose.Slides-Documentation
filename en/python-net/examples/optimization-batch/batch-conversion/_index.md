---
title: "Convert Multiple Presentations"
type: docs
weight: 40
url: /python-net/examples/optimization-batch/batch-conversion/
description: "Convert a folder of PPTX files to PDF sequentially and with up to two isolated worker processes."
---

Convert a folder of PPTX files to PDF sequentially and with up to two isolated worker processes.

## Download and run

[Download the example](example.zip) and extract it. Keep the supplied `fixtures/` folder beside the script.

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

Sort the inputs and assign a unique number to each output name. Check the file container before opening it as PPTX. Give each worker only a path and output location, and submit at most two jobs at a time. Record every file’s status and publish a PDF only after the temporary export passes basic checks.

```python
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait
from itertools import islice
import json
import multiprocessing
import os
from pathlib import Path
from zipfile import ZipFile

import aspose.slides as slides
from aspose.slides.util import SlideUtil


def load_license():
    path = os.environ.get("ASPOSE_LICENSE_PATH")
    if path:
        slides.License().set_license(path)


def check_container(source):
    with source.open("rb") as file:
        signature = file.read(8)
    if signature == bytes.fromhex("D0 CF 11 E0 A1 B1 1A E1"):
        # An encrypted Office file is a compound document, not ZIP data.
        return
    with ZipFile(source) as package:
        if "ppt/presentation.xml" not in package.namelist():
            raise ValueError("Expected a PPTX presentation package.")


def convert(job):
    number, source, relative, destination = job
    partial = destination.with_suffix(".part")
    row = {"number": number, "input": relative, "worker_pid": os.getpid()}
    try:
        check_container(source)
        with slides.Presentation(str(source)) as deck:
            deck.save(str(partial), slides.export.SaveFormat.PDF)
            frames = SlideUtil.get_all_text_frames(deck, False)
            evaluation = any("evaluation version limitation" in (frame.text or "") for frame in frames)
        with partial.open("rb") as file:
            header = file.read(5)
            file.seek(max(0, partial.stat().st_size - 1024))
            if header != b"%PDF-" or b"%%EOF" not in file.read():
                raise ValueError("Export did not produce a complete PDF.")
        partial.replace(destination)
        return {**row, "status": "succeeded", "output": destination.name, "evaluation": evaluation}
    except Exception as error:
        return {**row, "status": "failed", "error": type(error).__name__, "output": None}
    finally:
        partial.unlink(missing_ok=True)


def jobs_for(inputs, paths, output):
    return [
        (index, path, path.relative_to(inputs).as_posix(), output / f"{index:03d}-{path.stem}.pdf")
        for index, path in enumerate(paths, 1)
    ]


def parallel_convert(jobs, limit):
    rows, remaining = [], iter(jobs)
    method = multiprocessing.get_context("spawn")
    with ProcessPoolExecutor(max_workers=limit, mp_context=method, initializer=load_license) as pool:
        pending = {pool.submit(convert, job) for job in islice(remaining, limit)}
        while pending:
            completed, pending = wait(pending, return_when=FIRST_COMPLETED)
            for future in completed:
                rows.append(future.result())
                job = next(remaining, None)
                if job is not None:
                    pending.add(pool.submit(convert, job))
    return sorted(rows, key=lambda row: row["number"])


def main():
    inputs = Path("fixtures/inputs")
    paths = sorted(path for path in inputs.rglob("*") if path.is_file() and path.suffix.lower() == ".pptx")
    if not paths:
        raise SystemExit("No input presentations found.")
    output = Path("output")
    try:
        output.mkdir()
    except FileExistsError:
        raise SystemExit("Rename output or run from a new extracted folder.") from None

    sequential_dir, parallel_dir = output / "sequential", output / "parallel"
    sequential_dir.mkdir()
    parallel_dir.mkdir()
    load_license()
    sequential = [convert(job) for job in jobs_for(inputs, paths, sequential_dir)]
    limit = 2
    parallel = parallel_convert(jobs_for(inputs, paths, parallel_dir), limit)
    worker_pids = sorted({row["worker_pid"] for row in parallel})
    report = {
        "sequential": sequential,
        "parallel": parallel,
        "statuses": [row["status"] for row in parallel],
        "inputs": [row["input"] for row in parallel],
        "successful_outputs": [row["output"] for row in parallel if row["status"] == "succeeded"],
        "same_outcomes": [(row["input"], row["status"], row["output"]) for row in sequential]
        == [(row["input"], row["status"], row["output"]) for row in parallel],
        "parallel_worker_pids": worker_pids,
        "within_worker_limit": 0 < len(worker_pids) <= limit,
        "evaluation_marker_present": any(row.get("evaluation", False) for row in parallel),
    }
    (output / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(output / "report.json")


if __name__ == "__main__":
    main()
```

## Expected results

The sequential and parallel folders contain five PDFs each, including a blank slide and a slide with a picture as its first shape. The two inputs named `brief.pptx` get distinct names. The corrupt and password-protected inputs have separate failure records.

This example runs one SDK operation at a time in each worker. Set the worker count according to the memory available and the size of your presentations.

Rename `output` or start in a new extracted folder before running again.

See also [Use separate processes](/slides/python-net/multithreading/), [Export PDF](/slides/python-net/convert-powerpoint-to-pdf/).
