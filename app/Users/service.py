
from app.Users.auth import get_password_hash, authenticate_user
from app.Users.dao import UsersDao
from app.Users.schemas import SUserRegister, SUserLogin
from app.exceptions import UserIsNotFound


class UserService:





    @classmethod
    async  def register_or_401(cls, user_data:SUserRegister):
        existing_user = await UsersDao.get_one_or_none(email=user_data.email)
        if existing_user:
            return  None
        hashed_password = get_password_hash(user_data.password)
        await  UsersDao.add(email=user_data.email, hashed_password=hashed_password)










    @classmethod
    async def login_or_401(cls, user_data:SUserLogin):
        user = await  authenticate_user(email=user_data.email,password=user_data.password)
        if not user:
            raise  UserIsNotFound


