from fastapi import APIRouter
import subprocess

vuln_rt = APIRouter(
    prefix="/api/vuln"
)

@vuln_rt.post("/calc")
async def calculate_vuln(input: str):
    # use qalculate to calculate stuff
    calc_result = subprocess.check_output(f"/usr/bin/qalc {input}", shell=True)
    return { "result": calc_result }
