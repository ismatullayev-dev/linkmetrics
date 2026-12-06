"""Local link shortener and aggregate visit counts."""
import sqlite3, secrets, os
from urllib.parse import urlsplit
from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
app=FastAPI(title="LinkMetrics")
DB=os.getenv("LINKMETRICS_DB","links.sqlite")
class Link(BaseModel):
    url: str
def valid_url(url):
    try:
        p=urlsplit(url)
        return p.scheme in ("http","https") and bool(p.hostname) and not p.username and not p.password
    except ValueError:
        return False
def connect():
    db=sqlite3.connect(DB)
    db.execute("CREATE TABLE IF NOT EXISTS links(code TEXT PRIMARY KEY,url TEXT,visits INTEGER DEFAULT 0)")
    return db
@app.post("/links",status_code=201)
def create(link: Link):
    if not valid_url(link.url):
        raise HTTPException(400,"Invalid URL")
    code=secrets.token_urlsafe(8)
    with connect() as db:
        db.execute("INSERT INTO links(code,url) VALUES(?,?)",(code,link.url))
    return {"code":code}
@app.get("/r/{code}")
def follow(code: str):
    with connect() as db:
        row=db.execute("SELECT url FROM links WHERE code=?",(code,)).fetchone()
        if not row: raise HTTPException(404,"Not found")
        db.execute("UPDATE links SET visits=visits+1 WHERE code=?",(code,))
    return RedirectResponse(row[0])
@app.get("/stats/{code}")
def stats(code: str):
    with connect() as db:
        row=db.execute("SELECT visits FROM links WHERE code=?",(code,)).fetchone()
        if not row: raise HTTPException(404,"Not found")
        return {"visits":row[0]}
