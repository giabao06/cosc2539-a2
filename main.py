from fastapi import FastAPI
from vulnerable import vuln_rt

app = FastAPI()

app.include_router(vuln_rt)

@app.get('/')
async def root():
    return { "message": "test" }
