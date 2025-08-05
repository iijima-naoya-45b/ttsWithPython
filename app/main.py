from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import tts

app = FastAPI()

# CORS設定
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # 許可するオリジンを指定
    allow_credentials=True,
    allow_methods=["*"],  # 許可するHTTPメソッドを指定
    allow_headers=["*"],  # 許可するHTTPヘッダーを指定
)

# ルーターの登録
app.include_router(tts.router)