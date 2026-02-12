from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import StreamingResponse, HTMLResponse
from fastapi.templating import Jinja2Templates
import os
import mimetypes

app = FastAPI()
templates = Jinja2Templates(directory="templates")

# 视频文件存储目录
VIDEO_DIR = "videos"
os.makedirs(VIDEO_DIR, exist_ok=True)

@app.get("/", response_class=HTMLResponse)
async def read_root(request: Request):
    # 获取所有视频文件
    video_files = []
    for file in os.listdir(VIDEO_DIR):
        if file.endswith((".mp4", ".webm", ".ogg")):
            video_files.append(file)
    return templates.TemplateResponse("player.html", {"request": request, "videos": video_files})

@app.get("/video/{video_name}")
async def stream_video(video_name: str):
    video_path = os.path.join(VIDEO_DIR, video_name)
    
    if not os.path.exists(video_path):
        raise HTTPException(status_code=404, detail="Video not found")
    
    # 获取文件类型
    content_type, _ = mimetypes.guess_type(video_path)
    if content_type is None:
        content_type = "video/mp4"
    
    # 流式传输视频
    def generate():
        with open(video_path, "rb") as f:
            while chunk := f.read(1024*1024):  # 1MB chunks
                yield chunk
    
    return StreamingResponse(generate(), media_type=content_type)

# 创建模板目录和播放器HTML文件
os.makedirs("templates", exist_ok=True)