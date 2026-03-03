from  fastapi import APIRouter

from app.Users.schemas import SUserRegister

router = APIRouter(
    prefix="/auth",
    tags=["Auth"]
)






@router.post("/register")
async  def register_user(user_data:SUserRegister):
    return  await  Use
