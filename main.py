from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()

# Fake in-memory "bank account"
account = {
    "balance": 1000.0
}

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "balance": account["balance"]}
    )


@app.post("/deposit")
def deposit(amount: float = Form(...)):
    account["balance"] += amount
    return RedirectResponse("/", status_code=303)


@app.post("/withdraw")
def withdraw(amount: float = Form(...)):
    if amount <= account["balance"]:
        account["balance"] -= amount
    return RedirectResponse("/", status_code=303)

