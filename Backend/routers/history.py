from fastapi import Request,APIRouter
from fastapi.responses import RedirectResponse
from database.operations import execute_query

router=APIRouter()

def is_authorized(req:Request):
    return req.session.get("user")

@router.get("/history")
def history(req:Request):
    if not is_authorized(req):
        return RedirectResponse(url="/login",status_code=302)
    if req.session.get("role") != "user":
        return RedirectResponse(url="/admin", status_code=302)
    user_history=[]
    id=req.session.get("user_id")
    query="select usermessages,aireply from chats where user_id=%s order by id asc"
    value=(id,)
    chats=execute_query(query,value,False,True)
    for chat in chats:
        user_history.append(
            {
                "question":chat[0],
                "answer":chat[1]
             }
        )
    return {"messages":user_history}