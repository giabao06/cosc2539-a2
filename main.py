from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from safe import safe_rt
from vulnerable import vuln_rt
import uvicorn

app = FastAPI()

app.include_router(vuln_rt)
app.include_router(safe_rt)

# /api/safe/file is mounted using FastAPI instead of having code that
# directly access the fs
app.mount("/api/safe/file", StaticFiles(directory="public"), name="public")
app.frontend("/", directory="dist")

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
