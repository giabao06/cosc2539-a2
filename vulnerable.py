from fastapi import APIRouter
import subprocess

from starlette.responses import HTMLResponse
from db import get_connection

vuln_rt = APIRouter(
    prefix="/api/vuln"
)

@vuln_rt.post("/calc")
async def calculate_vuln(input: str):
    # use qalculate to calculate stuff
    calc_result = subprocess.check_output(f"/usr/bin/qalc {input}", shell=True)
    return { "result": calc_result }

@vuln_rt.get("/shopsearch")
async def search_vuln(name: str):
    con = get_connection()
    res = con.execute(f"SELECT * from products where prod_name like '%{name}%'")
    final_res = []
    for elem in res.fetchall():
        final_res.append({
            "prod_name": elem[0],
            "prod_price": elem[1]
        })
    return final_res

@vuln_rt.post("/message")
def save_message(msg: str):
    f = open("message.txt", "w")
    f.write(msg)
    f.close()
    return {
        "success": "true",
        "message": msg
    }
@vuln_rt.get("/message", response_class=HTMLResponse)
def get_message():
    f = open("message.txt", "r")
    msg_r = f.readline()
    f.close()
    return f"<!DOCTYPE HTML><html><body><p>{msg_r}</p></body></html>"
