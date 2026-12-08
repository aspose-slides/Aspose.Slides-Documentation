---
title: "Process Presentations in a Background Worker"
type: docs
weight: 20
url: /python-net/examples/application-integration/background-worker/
description: "Convert a local directory of presentations through a bounded queue with separate worker processes."
---

Convert a local directory of presentations through a bounded queue with separate worker processes.

## Download and run

[Download the example](example.zip) and extract it. Keep all supplied Python files and the `fixtures/` folder beside `worker.py`.

Use CPython 3.12.2 on Windows x64 or CPython 3.12.16 on Debian 12 x64. The requirements file pins Aspose.Slides for Python via .NET 26.11.0. Set `ASPOSE_LICENSE_PATH` to a valid local license path before running for full text. Evaluation output can truncate text. See the [setup guide](/slides/python-net/examples/getting-started/).

Run from the extracted folder. To use the printed program, save it as `worker.py` beside the supplied files.

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe worker.py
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
.venv/bin/python worker.py
```

Add `--self-test` to the `worker.py` command for an automated mixed-input and cancellation run. To signal a running batch from another terminal, pass `--cancel-file stop.txt` when starting it and create that file when you want it to stop.

## Example

Let each worker open one presentation in its own process. Cap the number of active children and queued jobs. On Ctrl+C or a cancellation marker, stop dispatching, terminate active jobs and record every remaining item in the manifest.

```python
import argparse
from collections import deque
from contextlib import contextmanager
import json
from pathlib import Path
import signal
import subprocess
import sys
import tempfile
import threading
from time import monotonic, sleep


CONVERTER = Path(__file__).with_name("converter.py").resolve()


@contextmanager
def job_workspace(output):
    workspace = tempfile.TemporaryDirectory(prefix="jobs-", dir=output)
    try:
        yield Path(workspace.name)
    finally:
        deadline = monotonic() + 5
        while True:
            try:
                workspace.cleanup()
            except OSError as error:
                # A Windows reader can briefly deny deletion after the worker exits.
                if getattr(error, "winerror", None) != 32 or monotonic() >= deadline:
                    raise
                sleep(0.05)
            else:
                break


def stop_process(process):
    if process.poll() is None:
        try:
            process.terminate()
        except ProcessLookupError:
            pass
    try:
        process.wait(timeout=3)
    except subprocess.TimeoutExpired:
        process.kill()
        process.wait()
    process.stdout.close()


def process_jobs(inputs, output, workers, queue_limit, cancel_file=None):
    paths = sorted(path for path in inputs.glob("*.pptx") if path.is_file())
    if not paths:
        raise SystemExit("Provide an input folder with PPTX files.")
    try:
        output.mkdir()
    except FileExistsError:
        raise SystemExit("Choose a new output directory.") from None

    stop = threading.Event()
    previous = {sig: signal.signal(sig, lambda *_: stop.set()) for sig in (signal.SIGINT, signal.SIGTERM)}
    ready, running = deque(), {}
    rows = [{"input": path.name, "status": "waiting", "output": None} for path in paths]
    next_job, peak_running, peak_queued = 0, 0, 0

    def stopping():
        return stop.is_set() or (cancel_file is not None and cancel_file.exists())

    try:
        with job_workspace(output) as work:
            try:
                while next_job < len(paths) or ready or running:
                    if stopping():
                        for index, (process, _) in running.items():
                            stop_process(process)
                            rows[index].update(status="cancelled", phase="running")
                        running.clear()
                        for index in ready:
                            rows[index].update(status="cancelled", phase="queued")
                        for index in range(next_job, len(paths)):
                            rows[index].update(status="cancelled", phase="waiting")
                        break

                    while next_job < len(paths) and len(ready) < queue_limit:
                        ready.append(next_job)
                        rows[next_job]["status"] = "queued"
                        next_job += 1
                    peak_queued = max(peak_queued, len(ready))

                    while ready and len(running) < workers and not stopping():
                        index = ready.popleft()
                        workspace = work / str(index + 1)
                        workspace.mkdir()
                        partial = workspace / "result.part"
                        try:
                            process = subprocess.Popen(
                                [sys.executable, str(CONVERTER), str(paths[index]), str(partial)],
                                stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, encoding="utf-8",
                            )
                        except OSError:
                            rows[index].update(status="failed", error="worker_not_started")
                            continue
                        running[index] = process, partial
                        rows[index].update(status="running", pid=process.pid)
                    peak_running = max(peak_running, len(running))

                    for index, (process, partial) in list(running.items()):
                        if stopping():
                            break
                        code = process.poll()
                        if code is None:
                            continue
                        try:
                            native_result = json.loads(process.stdout.read()) if code == 0 else {}
                            if code == 0 and partial.is_file():
                                if not isinstance(native_result, dict) or not isinstance(
                                    native_result.get("evaluation_marker_present"), bool
                                ):
                                    raise ValueError("Invalid worker result.")
                                evaluation = native_result["evaluation_marker_present"]
                                filename = f"{index + 1:03d}-{paths[index].stem}.pdf"
                                partial.replace(output / filename)
                                rows[index].update(status="succeeded", output=filename, evaluation=evaluation)
                            else:
                                reason = "invalid_presentation" if code == 2 else "conversion_failed"
                                rows[index].update(status="failed", error=reason)
                        except (ValueError, KeyError, OSError):
                            rows[index].update(status="failed", error="conversion_failed")
                        finally:
                            process.stdout.close()
                            del running[index]
                    sleep(0.02)
            finally:
                for process, _ in running.values():
                    stop_process(process)
            manifest = {
                "jobs": rows, "peak_running": peak_running, "peak_queued": peak_queued,
                "worker_limit": workers, "queue_limit": queue_limit,
                "evaluation_marker_present": any(row.get("evaluation", False) for row in rows),
            }
            pending = work / "manifest.json"
            pending.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
            pending.replace(output / "manifest.json")
    finally:
        for sig, handler in previous.items():
            signal.signal(sig, handler)
    print(output / "manifest.json")


def main():
    parser = argparse.ArgumentParser(description="Convert PPTX jobs with a bounded local queue.")
    parser.add_argument("--inputs", type=Path, default=Path("fixtures/inputs"))
    parser.add_argument("--output", type=Path, default=Path("output"))
    parser.add_argument("--workers", type=int, choices=(1, 2), default=2)
    parser.add_argument("--queue-limit", type=int, choices=range(1, 5), default=2)
    parser.add_argument("--cancel-file", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        from smoke import run

        run(Path(__file__).resolve())
    else:
        process_jobs(args.inputs, args.output, args.workers, args.queue_limit, args.cancel_file)


if __name__ == "__main__":
    main()
```

## Expected results

`output/manifest.json` records which inputs succeeded, failed or were cancelled. Each successful PDF moves into the run folder only after the worker exits successfully. The self-test stops a running export and verifies the running, queued and waiting jobs all received cancellation records.

The in-memory queue is for one local run. Choose a new output directory for each run. The worker retries temporary-file cleanup for up to five seconds if Windows reports a sharing violation.

See also [Use separate worker processes](/slides/python-net/multithreading/), [Export to PDF](/slides/python-net/convert-powerpoint-to-pdf/).
