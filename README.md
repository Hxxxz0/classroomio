# 🧠 智能辅学平台

基于大模型驱动的智能辅学平台，提供图文问答、个性化学习计划、专属学习资源推荐与AI学情分析，全面助力学生高效成长。

## ✨ 功能特色

### 🤖 AI学习助手
- **智能问答**：支持文本和图片输入的AI对话
- **流式回复**：实时流式输出，提升用户体验
- **图片识别**：上传题目图片，AI自动分析解答
- **多轮对话**：保持上下文记忆，支持追问和澄清

### 📅 个性化学习计划
- **智能规划**：基于AI分析生成每日学习任务
- **任务管理**：支持任务状态跟踪和进度管理
- **打卡系统**：完成任务后可进行评分和情绪记录
- **动态调整**：根据学习表现动态调整计划内容

### 📚 个性化学习资源库
- **智能推荐**：AI基于学习薄弱点推荐相关资源
- **多种类型**：练习题、视频、教程、测试等多样化内容
- **分类筛选**：按学科、难度、类型等多维度筛选
- **收藏管理**：支持资源收藏和学习跟踪

### 📊 个人学习分析报告
- **能力雷达图**：直观展示各学科能力强弱
- **学习曲线**：追踪学习表现随时间的变化趋势
- **活跃度热力图**：可视化展示每日学习打卡记录
- **AI诊断报告**：智能分析优势、劣势和改进建议

## 🏗️ 技术架构

### 前端技术栈
- **框架**：SvelteKit
- **样式**：Tailwind CSS
- **图表**：Canvas绘制的自定义图表组件
- **类型检查**：TypeScript

### 后端技术栈
- **框架**：FastAPI
- **API文档**：Swagger/OpenAPI
- **数据验证**：Pydantic
- **异步支持**：Python asyncio

### 核心特性
- 📱 **响应式设计**：完美适配各种设备屏幕
- 🎨 **现代化UI**：简洁美观的用户界面
- ⚡ **高性能**：流式数据传输和异步处理
- 🔒 **类型安全**：TypeScript + Pydantic双重保障

## 🚀 快速开始

### 环境要求
- Node.js 18+
- Python 3.8+
- pnpm

### 安装步骤

1. **克隆项目**
```bash
git clone <repository-url>
cd intelligent-tutoring-platform
```

2. **安装前端依赖**
```bash
pnpm install
```

3. **安装后端依赖**
```bash
cd apps/backend
pip install -r requirements.txt
```

4. **启动后端服务**
```bash
cd apps/backend
python main.py
```
后端服务将在 http://localhost:8000 启动

5. **启动前端开发服务器**
```bash
# 在项目根目录
pnpm dev
```
前端服务将在 http://localhost:5173 启动

## 📖 API 文档

后端API文档可在后端服务启动后访问：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 🎯 功能模块详解

### 🤖 AI聊天助手 (`/chat`)
- 支持文本和图片输入
- AI实时流式回复
- 智能分析题目和提供解答
- 可将对话内容添加到学习计划或生成诊断

### 📅 学习计划管理 (`/plan`)
- 查看每日学习任务
- 切换日期查看不同日期的计划
- 任务状态管理（待开始、进行中、已完成）
- 打卡评分和情绪记录

### 📚 资源库 (`/library`)
- 浏览AI推荐的学习资源
- 按类型、学科、难度筛选资源
- 搜索功能快速找到目标资源
- 收藏感兴趣的学习内容

### 📊 分析报告 (`/dashboard`)
- 查看学科能力雷达图
- 追踪学习表现趋势
- 查看学习活跃度热力图
- 获取AI生成的个性化学习建议

## 🛠️ 开发指南

### 项目结构
```
智能辅学平台/
├── apps/
│   ├── dashboard/          # SvelteKit前端应用
│   │   ├── src/
│   │   │   ├── routes/     # 页面路由
│   │   │   ├── lib/        # 组件和工具
│   │   │   └── app.html    # HTML模板
│   │   └── package.json
│   └── backend/            # FastAPI后端服务
│       ├── main.py         # 主应用文件
│       └── requirements.txt
├── packages/               # 共享包
└── package.json           # 根配置文件
```

### 添加新功能
1. **前端页面**：在 `apps/dashboard/src/routes/` 添加新路由
2. **API接口**：在 `apps/backend/main.py` 添加新的端点
3. **组件开发**：在 `apps/dashboard/src/lib/components/` 创建可复用组件

### 自定义配置
- 前端配置：`apps/dashboard/vite.config.ts`
- 后端配置：`apps/backend/main.py` 中的应用设置
- 样式配置：`apps/dashboard/tailwind.config.js`

## 🎨 设计系统

### 色彩方案
- **主色调**：蓝色渐变 (Blue to Purple)
- **功能色**：
  - 成功：绿色系 (`green-500`)
  - 警告：橙色系 (`orange-500`)
  - 错误：红色系 (`red-500`)
  - 信息：蓝色系 (`blue-500`)

### 组件规范
- **卡片设计**：圆角 (`rounded-xl`)，阴影 (`shadow-sm`)
- **按钮样式**：渐变背景，悬停效果
- **表单元素**：统一的边框和焦点样式
- **图表组件**：Canvas绘制，支持交互

## 🔧 部署指南

### 开发环境部署
```bash
# 启动完整开发环境
pnpm dev
```

### 生产环境部署
```bash
# 构建前端
cd apps/dashboard
pnpm build

# 启动生产环境后端
cd apps/backend
uvicorn main:app --host 0.0.0.0 --port 8000
```

### Docker部署
```dockerfile
# 可以创建Docker配置文件进行容器化部署
```

## 🤝 贡献指南

1. Fork本项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 打开Pull Request

## 📄 许可证

本项目采用MIT许可证 - 查看 [LICENSE](LICENSE) 文件了解详情

## 🙏 致谢

- SvelteKit团队提供的优秀前端框架
- FastAPI团队提供的高性能Python Web框架
- Tailwind CSS提供的原子化CSS框架
- 所有为开源社区做出贡献的开发者们

## 📞 联系我们

- 项目主页：[GitHub Repository]
- 问题反馈：[GitHub Issues]
- 功能建议：[GitHub Discussions]

---

🚀 **开始你的智能学习之旅吧！** 让AI成为你的专属学习伙伴，体验个性化、高效的学习方式。
