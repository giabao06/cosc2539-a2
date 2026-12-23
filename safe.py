from fastapi import APIRouter
import subprocess
import os
from starlette.responses import HTMLResponse, PlainTextResponse
from db import get_connection
import re

safe_rt = APIRouter(
    prefix="/api/safe"
)

@safe_rt.post("/calc")
async def calculate_vuln(input: str):
    # this is a **theoretical** scenario where we really really want to use qalculate instead of python's own calculations.
    # sanitize user input
    sub = ""
    sanitize = re.search(r'&[\W\w]{0,}', input)
    if sanitize:
        sub = sanitize.group()
    input_s = input.replace(sub, "")
    # use qalculate to calculate stuff
    calc_result = subprocess.check_output(f"qalc {input_s}", shell=True)
    return { "result": calc_result }

@safe_rt.get("/shopsearch")
async def search_vuln(name: str):
    con = get_connection()
    # bind values instead of using f-string
    # (the equivalent of PreparedStatment in Java)
    res = con.execute("SELECT * from products where prod_name like ?", (name,))
    final_res = []
    for elem in res.fetchall():
        final_res.append({
            "prod_name": elem[0],
            "prod_price": elem[1]
        })
    return final_res

@safe_rt.post("/message")
def save_message(msg: str):
    # sanitize input before saving
    sub = ""
    sanitize = re.search('<script>[A-z0-9()\'\"]*</script>', msg)
    if sanitize:
        sub = sanitize.group()
    msg_s = msg.replace(sub, "")
    f = open("message.txt", "w")
    f.write(msg_s)
    f.close()
    return {
        "success": "true",
        "message": msg
    }
@safe_rt.get("/message", response_class=HTMLResponse)
def get_message():
    f = open("message.txt", "r")
    msg_r = f.readline()
    # sanitize input before sending
    sub = ""
    sanitize = re.search('<script>[A-z0-9()\'\"]*</script>', msg_r)
    if sanitize:
        sub = sanitize.group()
    msg_s = msg_r.replace(sub, "")
    f.close()
    return f"<!DOCTYPE HTML><html><body><p>{msg_s}</p></body></html>"

# /api/safe/file will be mounted in main.py instead.
