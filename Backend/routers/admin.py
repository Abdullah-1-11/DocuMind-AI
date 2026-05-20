from fastapi import Request,APIRouter,File,UploadFile
from fastapi.responses import RedirectResponse
import os
from fastapi.templating import Jinja2Templates
from services.pdf_service import upload_pdf

router=APIRouter()


def is_authorized(req:Request):
    return req.session.get("user")

base_dir=os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
template_dir=os.path.join(base_dir,"Frontend","Templates")
template=Jinja2Templates(directory=template_dir)


@router.get("/admin")
def admin(req:Request):
    if not is_authorized(req):
        return RedirectResponse(url="/login",status_code=302)
    if req.session.get("role") != "admin":
        return RedirectResponse(url="/user", status_code=302)
    return template.TemplateResponse("admin.html",{"request":req})


@router.post("/admin")
async def admin(file:UploadFile=File(...)):
    content=await file.read()
    success=upload_pdf(content,file.filename)
    if success:
        return {"status":"PDF upload successfuly"}
    else:
        return {"status":"PDF upload Not successfuly"}