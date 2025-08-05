from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import json
import asyncio
import base64
import uuid
from datetime import datetime, timedelta
import random

app = FastAPI(
    title="智能辅学平台 API",
    description="基于大模型驱动的智能辅学平台后端服务",
    version="1.0.0"
)

# 添加CORS中间件
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 在生产环境中应该设置具体的域名
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 数据模型定义
class ChatMessage(BaseModel):
    content: str
    image: Optional[str] = None
    conversation_id: Optional[str] = None

class TaskCompletionRequest(BaseModel):
    task_id: str
    score: int
    mood: str
    notes: Optional[str] = None

class Task(BaseModel):
    id: str
    title: str
    description: str
    subject: str
    estimated_time: int
    status: str
    difficulty: str
    date: str
    score: Optional[int] = None
    mood: Optional[str] = None

class Resource(BaseModel):
    id: str
    title: str
    description: str
    type: str
    subject: str
    difficulty: str
    tags: List[str]
    match_reason: str
    rating: int
    views: int
    is_bookmarked: bool
    source: str

# 内存存储（实际应用中应使用数据库）
conversations = {}
tasks_db = {}
resources_db = {}
user_data = {
    "radar_data": [
        {"subject": "数学", "value": 0.85},
        {"subject": "语文", "value": 0.72},
        {"subject": "英语", "value": 0.68},
        {"subject": "物理", "value": 0.76},
        {"subject": "化学", "value": 0.63},
        {"subject": "生物", "value": 0.79}
    ],
    "learning_curve": [],
    "heatmap_data": []
}

# 初始化数据
def init_data():
    # 初始化学习曲线数据
    for i in range(30, 0, -1):
        date = datetime.now() - timedelta(days=i)
        score = max(5, min(10, 7 + random.uniform(-2, 2)))
        user_data["learning_curve"].append({
            "date": date.strftime("%Y-%m-%d"),
            "score": round(score, 1)
        })
    
    # 初始化热力图数据
    for i in range(90, 0, -1):
        date = datetime.now() - timedelta(days=i)
        value = random.randint(0, 8) if random.random() > 0.3 else 0
        user_data["heatmap_data"].append({
            "date": date.strftime("%Y-%m-%d"),
            "value": value
        })

init_data()

# 聊天接口
@app.post("/api/chat/message")
async def send_message(message: ChatMessage):
    """发送聊天消息并获取AI回复"""
    conversation_id = message.conversation_id or str(uuid.uuid4())
    
    if conversation_id not in conversations:
        conversations[conversation_id] = []
    
    # 添加用户消息
    user_msg = {
        "id": str(uuid.uuid4()),
        "content": message.content,
        "type": "user",
        "image": message.image,
        "timestamp": datetime.now().isoformat()
    }
    conversations[conversation_id].append(user_msg)
    
    # 生成AI回复
    ai_response = generate_ai_response(message.content, message.image)
    ai_msg = {
        "id": str(uuid.uuid4()),
        "content": ai_response,
        "type": "assistant", 
        "timestamp": datetime.now().isoformat()
    }
    conversations[conversation_id].append(ai_msg)
    
    return {
        "conversation_id": conversation_id,
        "message": ai_msg
    }

@app.get("/api/chat/stream/{conversation_id}")
async def stream_response(conversation_id: str):
    """流式返回AI回复"""
    def generate_stream():
        if conversation_id in conversations:
            last_message = conversations[conversation_id][-1]
            if last_message["type"] == "assistant":
                response = last_message["content"]
                for i in range(len(response)):
                    chunk = response[:i+1]
                    yield f"data: {json.dumps({'content': chunk})}\n\n"
                    asyncio.sleep(0.03)
        yield f"data: {json.dumps({'done': True})}\n\n"
    
    return StreamingResponse(generate_stream(), media_type="text/plain")

def generate_ai_response(user_input: str, image: Optional[str] = None) -> str:
    """生成AI回复（模拟）"""
    responses = [
        "我理解你的问题。让我为你详细解答...",
        "根据你提供的内容，我可以给出以下分析：",
        "这是一个很好的问题！我建议你可以这样思考：",
        "从学习的角度来看，这个问题涉及到几个重要概念..."
    ]
    
    base_response = random.choice(responses)
    
    if image:
        base_response = "我看到你上传了一张图片。让我分析一下这道题目...\n\n" + base_response
    
    if "数学" in user_input or "题" in user_input:
        base_response += "\n\n这道题可以通过以下步骤解决：\n1. 分析题目条件\n2. 确定解题思路\n3. 列出计算过程\n4. 验证答案合理性"
    else:
        base_response += "\n\n建议你可以：\n• 先理解基础概念\n• 多做相关练习\n• 总结解题规律\n• 如有疑问随时问我"
    
    return base_response

# 学习计划接口
@app.get("/api/plan/tasks")
async def get_tasks(date: str):
    """获取指定日期的学习任务"""
    if date not in tasks_db:
        tasks_db[date] = generate_daily_tasks(date)
    
    return {"tasks": tasks_db[date]}

@app.post("/api/plan/complete")
async def complete_task(completion: TaskCompletionRequest):
    """完成任务打卡"""
    # 更新任务状态
    for date_tasks in tasks_db.values():
        for task in date_tasks:
            if task["id"] == completion.task_id:
                task["status"] = "completed"
                task["score"] = completion.score
                task["mood"] = completion.mood
                return {"success": True, "message": "任务完成！"}
    
    raise HTTPException(status_code=404, detail="任务未找到")

def generate_daily_tasks(date: str) -> List[Dict]:
    """生成每日学习任务"""
    task_templates = [
        {"title": "函数基础练习", "description": "完成一次函数和二次函数相关题目", "subject": "数学", "time": 30},
        {"title": "古诗词背诵", "description": "背诵《静夜思》并理解诗意", "subject": "语文", "time": 20},
        {"title": "英语单词复习", "description": "复习Unit 3的重点词汇", "subject": "英语", "time": 25},
        {"title": "电路基础", "description": "学习串联和并联电路", "subject": "物理", "time": 40},
        {"title": "化学方程式", "description": "掌握5个常见化学反应方程式", "subject": "化学", "time": 35},
    ]
    
    tasks = []
    today = datetime.now().strftime("%Y-%m-%d")
    
    for i, template in enumerate(task_templates):
        task_id = f"{date}-{i}"
        status = "completed" if date < today else "pending" if date == today and i < 2 else "pending"
        
        tasks.append({
            "id": task_id,
            "title": template["title"],
            "description": template["description"],
            "subject": template["subject"],
            "estimated_time": template["time"],
            "status": status,
            "difficulty": ["easy", "medium", "hard"][i % 3],
            "date": date,
            "score": random.randint(8, 10) if status == "completed" else None,
            "mood": random.choice(["happy", "neutral", "frustrated"]) if status == "completed" else None
        })
    
    return tasks

# 学习资源接口
@app.get("/api/library/resources")
async def get_resources(
    resource_type: Optional[str] = None,
    subject: Optional[str] = None,
    difficulty: Optional[str] = None,
    search: Optional[str] = None
):
    """获取学习资源列表"""
    resources = generate_resources()
    
    # 应用过滤条件
    if resource_type and resource_type != "all":
        resources = [r for r in resources if r["type"] == resource_type]
    
    if subject and subject != "all":
        resources = [r for r in resources if r["subject"] == subject]
    
    if difficulty and difficulty != "all":
        resources = [r for r in resources if r["difficulty"] == difficulty]
    
    if search:
        search_lower = search.lower()
        resources = [r for r in resources if 
                    search_lower in r["title"].lower() or 
                    search_lower in r["description"].lower() or
                    any(search_lower in tag.lower() for tag in r["tags"])]
    
    return {"resources": resources}

@app.post("/api/library/bookmark/{resource_id}")
async def toggle_bookmark(resource_id: str):
    """切换资源收藏状态"""
    # 在实际应用中，这里应该更新数据库
    return {"success": True, "message": "收藏状态已更新"}

def generate_resources() -> List[Dict]:
    """生成学习资源数据"""
    titles = {
        "exercise": ["二次函数综合练习", "古诗词理解题集", "英语语法专项训练", "牛顿定律应用题", "化学方程式配平练习"],
        "video": ["函数图像变换详解", "诗歌鉴赏技巧", "英语时态系统讲解", "物理实验演示", "化学反应原理"],
        "tutorial": ["数学解题思路指导", "作文写作技巧", "英语阅读策略", "物理公式推导", "化学实验安全"],
        "test": ["函数单元测试", "语文基础知识检测", "英语综合能力测试", "物理概念理解测试", "化学基础测验"]
    }
    
    subjects = ["数学", "语文", "英语", "物理", "化学"]
    match_reasons = [
        "你在函数题目上表现较弱，需要加强练习",
        "根据你的学习记录，这类题型是你的薄弱环节",
        "基于AI分析，推荐你学习这个知识点",
        "你最近在这个主题上提问较多，建议深入学习"
    ]
    
    resources = []
    for type_key, type_titles in titles.items():
        for i, title in enumerate(type_titles):
            subject = subjects[i % len(subjects)]
            resources.append({
                "id": f"{type_key}-{i}",
                "title": title,
                "description": f"{title}的详细内容，帮助你快速掌握相关知识点和解题技巧。",
                "type": type_key,
                "subject": subject,
                "difficulty": ["easy", "medium", "hard"][i % 3],
                "tags": [subject, type_key],
                "match_reason": match_reasons[i % len(match_reasons)],
                "rating": random.randint(4, 5),
                "views": random.randint(500, 5000),
                "is_bookmarked": random.random() > 0.8,
                "source": ["AI推荐", "专家精选", "热门内容", "最新更新"][i % 4]
            })
    
    return resources

# 分析报告接口
@app.get("/api/dashboard/radar")
async def get_radar_data():
    """获取雷达图数据"""
    return {"data": user_data["radar_data"]}

@app.get("/api/dashboard/learning-curve")
async def get_learning_curve():
    """获取学习曲线数据"""
    return {"data": user_data["learning_curve"]}

@app.get("/api/dashboard/heatmap")
async def get_heatmap_data():
    """获取热力图数据"""
    return {"data": user_data["heatmap_data"]}

@app.get("/api/dashboard/analysis")
async def get_ai_analysis():
    """获取AI分析报告"""
    analysis = {
        "summary": "根据最近30天的学习数据分析，你在理科方面表现优秀，特别是数学和生物。语文和英语有提升空间，建议加强阅读理解和词汇积累。整体学习态度积极，打卡频率较高，建议保持现有的学习节奏。",
        "strengths": [
            "数学逻辑思维能力强，函数和几何掌握较好",
            "生物知识体系完整，实验理解深入",
            "学习习惯良好，能够坚持每日打卡",
            "问题解决能力不断提升"
        ],
        "improvements": [
            "语文阅读理解需要加强，建议多读经典文学作品",
            "英语词汇量有待提升，可以制定背单词计划",
            "化学计算题正确率偏低，需要多练习",
            "时间管理可以优化，避免拖延学习任务"
        ],
        "recommendations": [
            "每天安排30分钟阅读时间，提升语文素养",
            "使用记忆卡片方法背英语单词，每天50个",
            "针对化学薄弱点，建议观看相关教学视频",
            "制定详细的学习计划，设置提醒避免拖延"
        ]
    }
    return analysis

# 文件上传接口
@app.post("/api/upload/image")
async def upload_image(file: UploadFile = File(...)):
    """上传图片文件"""
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="只支持图片文件")
    
    # 读取文件内容并转换为base64
    file_content = await file.read()
    base64_content = base64.b64encode(file_content).decode()
    
    return {
        "success": True,
        "image_url": f"data:{file.content_type};base64,{base64_content}",
        "filename": file.filename
    }

# 健康检查接口
@app.get("/api/health")
async def health_check():
    """健康检查"""
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.get("/")
async def root():
    """根路径"""
    return {
        "message": "智能辅学平台 API",
        "version": "1.0.0",
        "docs": "/docs"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)