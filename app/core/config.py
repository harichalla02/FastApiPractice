from dotenv import load_dotenv
import os
from dotenv import load_dotenv, find_dotenv

print("ENV location:", find_dotenv())

load_dotenv()


print("Algorithm:", os.getenv("ALGORITHM"))
print("Secret key loaded:", bool(os.getenv("SECRET_KEY")))

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "5"))
ACCESS_TOKEN_EXPIRE_DAYS = int(os.getenv("ACCESS_TOKEN_EXPIRE_DAYS", "1"))
SENDGRID_API_KEY = os.getenv("SENDGRID_API_KEY")

