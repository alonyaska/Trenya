from fastapi import HTTPException, status


class  TrenyaExceptions(HTTPException):
    status_code =  500
    detail = ""

    def __init__(self):
        super().__init__(status_code=self.status_code,detail=self.detail)





class UserNotLogin(TrenyaExceptions):
    status_code =  401
    detail = "User not login"


class UserIsNotFound(TrenyaExceptions):
    status_code = 404
    detail = "Not Found"



class TokenAbsentException(TrenyaExceptions):
    status_code = 401
    detail = "Token is Not Valid or absent"



class TokenIsExpireException(TrenyaExceptions):
    status_code = 401
    detail = "Token is Not Valid or absent"



class IncorrectTokenType(TrenyaExceptions):
    status_code = 401
    detail = "Token is Not Valid or absent"
