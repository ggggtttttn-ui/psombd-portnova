from fastapi import FastAPI, UploadFile, File, HTTPException
import numpy as np
from io import StringIO
from signal_processor import analyze_signal
from config import FS

app = FastAPI(title="ECG Signal Processor")

MAX_FILE_SIZE = 10 * 1024 * 1024  # 10 MB

@app.post("/analyze")
async def analyze(file: UploadFile = File(...), fs: float = FS):
    if fs <= 0:
        raise HTTPException(status_code=422, detail="fs must be positive")

    content = await file.read()

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(status_code=413, detail="File too large")

    try:
        text = content.decode("utf-8")
        signal = np.loadtxt(StringIO(text), delimiter=None)
    except UnicodeDecodeError:
        raise HTTPException(status_code=400, detail="File must be UTF-8 text")
    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid signal data: {error}"
        )

    if signal.size == 0:
        raise HTTPException(status_code=400, detail="Signal is empty")

    if signal.ndim > 1:
        signal = signal[:, 0]

    try:
        result = analyze_signal(signal, fs)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Analysis failed: {error}"
        )

    return {"status": "success", **result}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)