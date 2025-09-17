from passlib.context import CryptContext

pwd_contex = CryptContext(schemes=["bcrypt"])

def hash_password(password):
    return pwd_contex.hash(password)


def verify_password(plain_password, hashed_password):
    return pwd_contex.verify(plain_password, hashed_password)
