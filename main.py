from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse)
def form_page(request: Request):
    return templates.TemplateResponse("form.html", {"request": request, "result": None})

@app.post("/calculate", response_class=HTMLResponse)
def calculate(request: Request, a: float = Form(...), b: float = Form(...), operation: str = Form(...)):
    result = None
    if operation == "add":
        result = a + b
    elif operation == "subtract":
        result = a - b
    elif operation == "multiply":
        result = a * b
    elif operation == "divide":
        result = "Division by zero not allowed" if b == 0 else a / b
    return templates.TemplateResponse("form.html", {"request": request, "result": result})
