import aiofiles
from fastapi import FastAPI, File, Response, Request, UploadFile, status, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from dotenv import load_dotenv
import uvicorn
import db_utils as db
import machine_utils as mc
from auth import logged_in, logout, login
from models import User, Visitor, Machine
import os
import json
from urllib.request import urlopen
import requests
from pydub import AudioSegment

# Load environment variables
load_dotenv()

# Create the FastAPI instance
app = FastAPI()
templates = Jinja2Templates(directory="templates")
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def get_home(request: Request):
    return templates.TemplateResponse("login.html", {"request": request, 'users': db.select_users()})

@app.get('/users')
def get_machines() -> dict:
    machines = mc.select_machines()
    keys = ['id', 'machine_name']
    users = [dict(zip(keys, machine)) for machine in machines]
    return {"machines": machines}

@app.post("/machines", status_code=status.HTTP_201_CREATED)
async def create_machine(machine: Machine, response: Response):
    new_id = mc.create_machine(machine.machine_name)
    print(new_id)
    if new_id == 0:
        response.status_code = status.HTTP_418_IM_A_TEAPOT
        return
    return get_machine(new_id)

@app.get('/machines/{machine_id}')
def get_machine(machine_id: int) -> dict:
    machine = mc.select_machines(machine_id)
    if machine:
        return {'id': machine[0], 'machine_name': machine[1]}
    return {}

@app.get("/admin", response_class=HTMLResponse)
async def get_home(request: Request):
    return templates.TemplateResponse("admin.html", {"request": request, 'machines': mc.select_machines()})

@app.get('/users')
def get_users() -> dict:
    users = db.select_users()
    keys = ['id', 'first_name', 'last_name', 'username', 'email']
    users = [dict(zip(keys, user)) for user in users]
    return {"users": users}


@app.get('/users/{user_id}')
def get_user(user_id: int) -> dict:
    user = db.select_users(user_id)
    if user:
        return {'id': user[0], 'username': user[1], 'email': user[2], 'first_name': user[3], 'last_name': user[4]}
    return {}


@app.post("/users", status_code=status.HTTP_201_CREATED)
async def create_user(user: User, response: Response):
    new_id = db.create_user(user.username, user.password, user.email, user.first_name, user.last_name)
    print(new_id)
    if new_id == 0:
        response.status_code = status.HTTP_418_IM_A_TEAPOT
        return
    return get_user(new_id)


@app.get("/login", response_class=HTMLResponse, status_code=status.HTTP_200_OK)
@logged_in  # Decorator to check if user is logged in
async def get_login(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})


@app.get("/logout", response_class=HTMLResponse)
async def get_logout(request: Request, response: Response):
    logout(request, response)
    return RedirectResponse("/", status_code=302)


@app.post('/login', status_code=status.HTTP_200_OK)
def post_login(visitor: Visitor, request: Request, response: Response, next_route="/dashboard") -> JSONResponse:
    username = visitor.username
    password = visitor.password

    # Authenticate the user
    if login(username, password, request, response):
        # why do we have to set cookie here?
        print("hi there")

        return JSONResponse({"next":next_route},headers={'set-cookie': response.headers.get("set-cookie")})
    else:
        print("hi there -- :()")
        response.status_code = status.HTTP_401_UNAUTHORIZED
        return RedirectResponse("/", status_code=401)

@app.get("/dashboard", response_class=HTMLResponse)
@logged_in
def get_dashboard(request: Request, response: Response):
    return templates.TemplateResponse("dashboard.html", {"request": request, 'response':response, 'users': db.select_users()})

@app.get('/protected')
@logged_in
def get_protected(request: Request) -> dict:
    return {'message': 'Access granted'}

if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)
    # uvicorn.run(app, host="127.0.0.1", port=8000)