---
title: "Build a Presentation Conversion Endpoint"
type: docs
weight: 10
url: /python-net/examples/application-integration/web-api/
description: "Build a local FastAPI endpoint that accepts a PPTX upload and returns a PDF."
---

Build a local FastAPI endpoint that accepts a PPTX upload and returns a PDF.

## Download and run

[Download the example](example.zip) and extract it. Keep all supplied Python files and the `fixtures/` folder beside `app.py`.

Use CPython 3.12.2 on Windows x64 or CPython 3.12.16 on Debian 12 x64. The requirements file pins Aspose.Slides for Python via .NET 26.11.0. Set `ASPOSE_LICENSE_PATH` to a valid local license path before running for full text. Evaluation output can truncate text. See the [setup guide](/slides/python-net/examples/getting-started/).

Run from the extracted folder. To use the printed program, save it as `app.py` beside the supplied files.

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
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
.venv/bin/python app.py
```

In another terminal in the same folder, send a PPTX file as the request body. Use `curl.exe` in Windows PowerShell.

```bash
curl --fail -H "Content-Type: application/vnd.openxmlformats-officedocument.presentationml.presentation" --data-binary @fixtures/alpha.pptx http://127.0.0.1:8000/convert -o alpha.pdf
```

For the automated HTTP test, add `--self-test` to the `app.py` command for your platform.

## Example

Stream the upload into a unique request folder and enforce the 4 MiB limit as bytes arrive. Admit at most two active jobs and one additional request. Each conversion uses a separate process. A disconnected client or conversion deadline stops its worker and discards the request files.

```python
import argparse
import asyncio
from contextlib import asynccontextmanager
from pathlib import Path
import sys
import tempfile
from time import monotonic

from fastapi import FastAPI, HTTPException, Request, Response
from starlette.requests import ClientDisconnect
import uvicorn


PPTX = "application/vnd.openxmlformats-officedocument.presentationml.presentation"
MAX_UPLOAD = 4 * 1024 * 1024
MAX_PDF = 16 * 1024 * 1024
WORKERS, QUEUED = 2, 1
CONVERTER = Path(__file__).with_name("converter.py").resolve()


async def receive(request, target):
    length = request.headers.get("content-length")
    if length is not None and int(length) > MAX_UPLOAD:
        raise HTTPException(413, "upload_too_large")
    total = 0
    try:
        async with asyncio.timeout(15):
            with target.open("wb") as file:
                async for chunk in request.stream():
                    total += len(chunk)
                    if total > MAX_UPLOAD:
                        raise HTTPException(413, "upload_too_large")
                    file.write(chunk)
    except TimeoutError:
        raise HTTPException(408, "upload_timeout") from None
    if not total:
        raise HTTPException(422, "invalid_presentation")


async def acquire(request, slots):
    while not await request.is_disconnected():
        try:
            await asyncio.wait_for(slots.acquire(), 0.05)
            return
        except TimeoutError:
            continue
    raise HTTPException(499, "client_disconnected")


async def conversion_status(request, worker):
    deadline = monotonic() + 45
    waiting = asyncio.create_task(worker.wait())
    while not waiting.done():
        if await request.is_disconnected():
            raise HTTPException(499, "client_disconnected")
        if monotonic() >= deadline:
            raise HTTPException(504, "conversion_timeout")
        await asyncio.wait({waiting}, timeout=0.05)
    return waiting.result()


async def stop_worker(worker):
    if worker.returncode is None:
        try:
            worker.terminate()
        except ProcessLookupError:
            pass
        try:
            await asyncio.wait_for(worker.wait(), 3)
        except TimeoutError:
            try:
                worker.kill()
            except ProcessLookupError:
                pass
            await worker.wait()


def create_app(workspace_root=None):
    @asynccontextmanager
    async def lifespan(app):
        state = app.state
        with tempfile.TemporaryDirectory(prefix="slides-http-", dir=workspace_root) as root:
            state.root = Path(root)
            state.slots = asyncio.Semaphore(WORKERS)
            state.admitted = state.active = state.peak_active = state.cancelled = 0
            yield

    app = FastAPI(lifespan=lifespan)

    @app.get("/status")
    async def status():
        state = app.state
        return {"admitted": state.admitted, "active": state.active, "peak_active": state.peak_active,
                "cancelled": state.cancelled, "workspaces": sum(1 for _ in state.root.iterdir())}

    @app.post("/convert")
    async def convert(request: Request):
        mime = request.headers.get("content-type", "").split(";", 1)[0].strip().lower()
        if mime not in {PPTX, "application/octet-stream"}:
            raise HTTPException(415, "unsupported_media_type")
        state = app.state
        # Admission is decided before reading the upload or creating temporary files.
        if state.admitted >= WORKERS + QUEUED:
            raise HTTPException(503, "queue_full")
        state.admitted += 1
        acquired, worker = False, None
        try:
            with tempfile.TemporaryDirectory(prefix="request-", dir=state.root) as directory:
                source = Path(directory) / "input.pptx"
                result = Path(directory) / "result.part"
                try:
                    await receive(request, source)
                    await acquire(request, state.slots)
                    acquired = True
                    spawn = asyncio.create_task(asyncio.create_subprocess_exec(
                        sys.executable, str(CONVERTER), str(source), str(result),
                        stdout=asyncio.subprocess.DEVNULL, stderr=asyncio.subprocess.DEVNULL,
                    ))
                    try:
                        worker = await asyncio.shield(spawn)
                    except asyncio.CancelledError:
                        worker = await spawn
                        state.active += 1
                        raise
                    state.active += 1
                    state.peak_active = max(state.peak_active, state.active)
                    code = await conversion_status(request, worker)
                    if code == 2:
                        raise HTTPException(422, "invalid_presentation")
                    if code or not result.is_file():
                        raise HTTPException(500, "conversion_failed")
                    if result.stat().st_size > MAX_PDF:
                        raise HTTPException(422, "pdf_too_large")
                    body = await asyncio.to_thread(result.read_bytes)
                finally:
                    if worker is not None:
                        try:
                            await stop_worker(worker)
                        finally:
                            state.active -= 1
        except ClientDisconnect:
            state.cancelled += 1
            raise HTTPException(499, "client_disconnected") from None
        except HTTPException as error:
            if error.status_code == 499:
                state.cancelled += 1
            raise
        except asyncio.CancelledError:
            state.cancelled += 1
            raise
        finally:
            if acquired:
                state.slots.release()
            state.admitted -= 1
        return Response(body, media_type="application/pdf",
                        headers={"Content-Disposition": 'attachment; filename="converted.pdf"'})

    return app


def main():
    parser = argparse.ArgumentParser(description="Run the local PPTX-to-PDF HTTP example.")
    parser.add_argument("--port", type=int, default=8000)
    parser.add_argument("--workspace-root", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        from smoke import run

        run(Path(__file__).resolve())
    else:
        uvicorn.run(create_app(args.workspace_root), host="127.0.0.1", port=args.port, loop="asyncio", http="h11")


if __name__ == "__main__":
    main()
```

## Expected results

A successful request returns an `application/pdf` response. Invalid presentations get 422, oversized uploads get 413 and a full queue gets 503. The real HTTP self-test verifies these cases, different PDFs from simultaneous uploads, cancellation during export and workspace cleanup.

The server listens on loopback for local testing. The raw request body contains PPTX bytes.

See also [Isolate conversion work](/slides/python-net/multithreading/), [Export to PDF](/slides/python-net/convert-powerpoint-to-pdf/).
