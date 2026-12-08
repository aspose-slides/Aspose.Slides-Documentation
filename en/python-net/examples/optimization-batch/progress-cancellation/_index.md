---
title: "Track Progress and Cancel Processing"
type: docs
weight: 50
url: /python-net/examples/optimization-batch/progress-cancellation/
description: "Report conversion stages and cancel queued jobs, a running SDK export, and an isolated worker."
---

Report conversion stages and cancel queued jobs, a running SDK export, and an isolated worker.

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

The Python 26.11.0 binding rejects native progress callback assignment. Report application stages such as when a file starts or finishes. Cancel a pending future before it runs, request SDK interruption after the active export starts writing, and terminate an isolated child whose export is already writing.

```python
from concurrent.futures import ThreadPoolExecutor
import json
import multiprocessing
import os
from pathlib import Path
import threading
from time import perf_counter, sleep

import aspose.slides as slides


def load_license():
    path = os.environ.get("ASPOSE_LICENSE_PATH")
    if path:
        slides.License().set_license(path)


def complete_pdf(path):
    if not path.is_file():
        return False
    with path.open("rb") as file:
        header = file.read(5)
        file.seek(max(0, path.stat().st_size - 1024))
        return header == b"%PDF-" and b"%%EOF" in file.read()


def cancel_queued():
    release, ran = threading.Event(), threading.Event()
    with ThreadPoolExecutor(max_workers=1) as queue:
        queue.submit(release.wait)
        pending = queue.submit(ran.set)
        cancelled = pending.cancel()
        release.set()
    return cancelled and pending.cancelled() and not ran.is_set()


def interrupt_active(source, partial):
    token_source = slides.InterruptionTokenSource()
    load = slides.LoadOptions()
    load.interruption_token = token_source.token
    finished = threading.Event()
    request_times = []
    request_errors = []

    def request():
        # The destination appears only after the SDK starts writing the PDF.
        while not finished.is_set():
            if partial.exists():
                request_times.append(perf_counter())
                try:
                    token_source.interrupt()
                except Exception as error:
                    request_errors.append(type(error).__name__)
                request_times.append(perf_counter())
                return
            finished.wait(0.002)

    try:
        with slides.Presentation(str(source), load) as deck:
            started = perf_counter()
            watcher = threading.Thread(target=request)
            watcher.start()
            try:
                deck.save(str(partial), slides.export.SaveFormat.PDF)
            except Exception as error:
                message = str(error).lower()
                if not token_source.token.is_interruption_requested or not any(
                    word in message for word in ("interrupt", "cancel")
                ):
                    raise
            finally:
                ended = perf_counter()
                finished.set()
                watcher.join()
        partial_bytes = partial.stat().st_size if partial.exists() else 0
        requested_during_save = len(request_times) == 2 and started <= request_times[0] < ended
        incomplete = not complete_pdf(partial)
        details = {"seconds": round(ended - started, 4), "bytes": partial_bytes,
                   "request_started_during_save": requested_during_save,
                   "token_requested": token_source.token.is_interruption_requested,
                   "looks_incomplete": incomplete, "request_errors": request_errors}
        return requested_during_save and details["token_requested"] and incomplete and not request_errors, details
    finally:
        partial.unlink(missing_ok=True)


def export_in_child(source, partial):
    load_license()
    with slides.Presentation(str(source)) as deck:
        deck.save(str(partial), slides.export.SaveFormat.PDF)


def terminate_worker(source, partial):
    process = multiprocessing.get_context("spawn").Process(target=export_in_child, args=(source, partial))
    process.start()
    try:
        deadline = perf_counter() + 25
        while process.is_alive() and not partial.exists() and perf_counter() < deadline:
            sleep(0.002)
        active = process.is_alive() and partial.exists()
        if active:
            process.terminate()
            process.join(10)
        return active and process.exitcode not in (None, 0) and not complete_pdf(partial)
    finally:
        if process.is_alive():
            process.kill()
        process.join()
        process.close()
        partial.unlink(missing_ok=True)


def main():
    output = Path("output")
    try:
        output.mkdir()
    except FileExistsError:
        raise SystemExit("Rename output or run from a new extracted folder.") from None
    load_license()
    source = Path("fixtures/interruption.pptx")
    control = output / "control.pdf"
    stages = []

    def stage(name):
        stages.append(name)
        print(name, flush=True)

    stage("control started")
    trial = output / "control.part"
    try:
        with slides.Presentation(str(source)) as deck:
            title = deck.slides[0].shapes[0].text_frame.text
            start = perf_counter()
            deck.save(str(trial), slides.export.SaveFormat.PDF)
            normal_seconds = round(perf_counter() - start, 4)
        if not complete_pdf(trial):
            raise SystemExit("Control export did not produce a complete PDF.")
        trial.replace(control)
    finally:
        trial.unlink(missing_ok=True)
    stage("control finished")

    queued = cancel_queued()
    stage("queued job cancelled" if queued else "queued cancellation failed")
    stage("active SDK export started")
    active, interruption = interrupt_active(source, output / "active.part")
    stage("active SDK export interrupted" if active else "active interruption unproven")
    stage("isolated export started")
    terminated = terminate_worker(source, output / "worker.part")
    stage("isolated worker terminated" if terminated else "worker termination unproven")
    with slides.Presentation(str(source)) as deck:
        source_slides = len(deck.slides)

    report = {
        "queued_cancelled": queued,
        "active_interrupt_observed": active,
        "worker_terminated": terminated,
        "partial_files_removed": not list(output.glob("*.part")),
        "source_slides": source_slides,
        "control_seconds": normal_seconds,
        "interruption": interruption,
        "stages": stages,
        "evaluation_marker_present": "evaluation version limitation" in title,
    }
    (output / "report.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    if not (queued and active and terminated):
        raise SystemExit("This run could not prove all three cancellation paths. See output/report.json.")


if __name__ == "__main__":
    main()
```

## Expected results

The complete control PDF remains in `output/`. The report gives the stage sequence, cancellation results, and observed times. Cancelled outputs are discarded even if the SDK returns normally.

The fixture intentionally gives active cancellation time to start. An operation can finish before a cancellation request wins the race. The program reports an unproven cancellation if this happens.

Rename `output` or start in a new extracted folder before running again.

See also [Use the interruption token](/slides/python-net/support-for-interruptable-library/), [Isolate SDK work in processes](/slides/python-net/multithreading/).
