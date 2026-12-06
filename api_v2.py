import os
from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel
from link_service import LinkService
from link_storage import LinkStore

app = FastAPI(title="LinkMetrics", version="2.0")
store = LinkStore(os.getenv("LINK_DB", "links_v2.db"))
service = LinkService(store)

class LinkRequest(BaseModel):
    url: str
    alias: str | None = None

@app.post("/links", status_code=201)
def create(data: LinkRequest):
    try:
        alias = service.create(data.url,data.alias)
    except ValueError as exc:
        raise HTTPException(422,str(exc))
    except FileExistsError as exc:
        raise HTTPException(409,str(exc))
    return {"alias":alias,"path":"/r/"+alias}

@app.get("/links/{alias}/stats")
def stats(alias: str):
    result = store.stats(alias)
    if result is None:
        raise HTTPException(404,"Unknown link")
    return result

@app.get("/r/{alias}")
def redirect(alias: str):
    url = store.visit(alias)
    if url is None:
        raise HTTPException(404,"Unknown link")
    return RedirectResponse(url,status_code=302)
