from passlib.context import CryptContext
from jose import jwt, JWTError
from datetime import datetime, timedelta, timezone
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
import os

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM='HS256'
TOKEN_EXPIRE_MINUTES=60


pwd_context = CryptContext(schemes=['bcrypt'])

def hash_password(password : str) -> str :
    return pwd_context.hash(password)

def verify_password(plain_password : str, hashed_password : str) -> bool :
    return pwd_context.verify(plain_password, hashed_password)

def create_token(data : dict) -> str :
    to_encode = data.copy()

    exp = datetime.now(timezone.utc) + timedelta(minutes = TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp" : exp})

    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def decode_token(token : str) -> str :
    return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])


ouAtuh2Scheme = OAuth2PasswordBearer(tokenUrl='auth/login')

def get_current_student(token : str = Depends(ouAtuh2Scheme)) :
    try :
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get('sub')
        student_id = payload.get('student_id')

        if username is None :
            raise HTTPException(status_code=401, detail={'message': 'Invalid token.'})
        return {'username' : username, 'student_id' : student_id}
    except JWTError :
        raise HTTPException(status_code=401, detail={'message': 'Invalid or expired token.'})


def get_current_admin(token : str = Depends(ouAtuh2Scheme)) :
    try :
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        admin_username = payload.get('sub')
        admin_id = payload.get('admin_id')

        if admin_username is None :
            raise HTTPException(status_code=401, detail={'message': 'Invalid token.'})
        return {'admin_username' : admin_username, 'admin_id' : admin_id}
    except JWTError :
        raise HTTPException(status_code=401, detail={'message': 'Invalid or expired token.'})