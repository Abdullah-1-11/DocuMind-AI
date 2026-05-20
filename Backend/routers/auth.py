from database.operations import execute_query
from fastapi.responses import RedirectResponse
from fastapi import Request,APIRouter
import os
from fastapi.templating import Jinja2Templates

router=APIRouter()

base_dir=os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
template_dir=os.path.join(base_dir,"Frontend","Templates")
template=Jinja2Templates(directory=template_dir)

@router.get("/")
def home(req:Request):
    return template.TemplateResponse("login.html",{"request":req})

@router.get("/login")
def login_page(req:Request):
    return template.TemplateResponse("login.html",{"request":req})

@router.post("/login")
async def login(req:Request):
    data=await req.form()
    email=data["email"]
    password=data["password"]
    user=execute_query("select email,role,id from users where email=%s and password=%s",(email,password),True,False)

    if data:
        user_email=user[0]
        role=user[1]
        id=user[2]
        req.session["user"]=user_email
        req.session["role"]=role
        req.session["user_id"]=id
        if req.session["role"]=="admin":
            return RedirectResponse(url="/admin",status_code=302)
        else:
            return RedirectResponse(url="/user",status_code=302)
    else:
        return template.TemplateResponse(
    "login.html",
    {"request": req, "status": "Invalid email or password"}
     )

@router.get("/signup")
def signup_page(req:Request):
    return template.TemplateResponse("signup.html",{"request":req})

@router.post("/signup")
async def signup(req:Request):
    data=await req.form()
    name=data["name"]
    email=data["email"]
    password=data["password"]

    query="insert into users(name,email,password,role) values(%s,%s,%s,%s)"
    value=(name,email,password,"user")
    execute_query(query,value)

    return template.TemplateResponse(
    "login.html",
    {"request": req, "status": "Signup Successfuly"}
     )

@router.post("/logout")
def logout(req:Request):
    req.session.clear()
    return {"message":"logout successful"}
