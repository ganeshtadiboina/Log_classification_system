import pandas as pd
from fastapi import FastAPI, UploadFile, HTTPException
from fastapi.responses import FileResponse
from io import StringIO

from classify import classify

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hybrid Log Classification API is running"}

@app.post("/classify/")
async def classify_logs(file: UploadFile):

    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400, detail="File must be a CSV")

    try:

        contents = await file.read()
        df = pd.read_csv(StringIO(contents.decode("utf-8")))

        if "source" not in df.columns or "log_message" not in df.columns:
            raise HTTPException(
                status_code=400,
                detail="CSV must contain 'source' and 'log_message' columns"
            )

        df["target_label"] = classify(list(zip(df["source"], df["log_message"])))

        output_file = "resources/output.csv"
        df.to_csv(output_file, index=False)

        return FileResponse(output_file, media_type="text/csv")

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))