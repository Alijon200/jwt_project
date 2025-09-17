import os

import dotenv

dotenv.load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
Access_Token_Expire_time = int(os.getenv("Access_Token_Expire_time"))
Refresh_Token_Expire_time = int(os.getenv("Refresh_Token_Expire_time"))
Access_Token_Secret_Key = os.getenv("Access_Token_Secret_Key")
Refresh_Token_Secret_Key = os.getenv("Refresh_Token_Secret_Key")


