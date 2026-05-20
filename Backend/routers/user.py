from database.operations import execute_query
from fastapi.responses import RedirectResponse
from fastapi import Request,APIRouter
import os
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from services.rag_service import ask_question


router=APIRouter()

class userquestion(BaseModel):
    text:str



base_dir=os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
template_dir=os.path.join(base_dir,"Frontend","Templates")
template=Jinja2Templates(directory=template_dir)

def is_authorized(req:Request):
    return req.session.get("user")

@router.get("/user")
def user(req:Request):
    if not is_authorized(req):
        return RedirectResponse(url="/login",status_code=302)
    if req.session.get("role") != "user":
        return RedirectResponse(url="/admin", status_code=302)
    return template.TemplateResponse("chatbot.html",{"request":req})

@router.post("/user")
async def user(req:Request,data:userquestion):
    if not is_authorized(req):
        return RedirectResponse(url="/login",status_code=302)
    if req.session.get("role") != "user":
        return RedirectResponse(url="/admin", status_code=302)
    question=data.text
    response=ask_question(question)
    
    id=req.session.get("user_id")
    query="insert into chats(user_id,usermessages,aireply) values(%s,%s,%s)"
    value=(id,question,response)
    execute_query(query,value)
    
    return{"output":response}
