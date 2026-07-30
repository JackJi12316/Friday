# Friday
> It is the Assistant which help you everyday! 

```
Friday/
├── agent/                      # Agent 核心模块
│   ├── __init__.py
│   ├── react_agent.py          # ReAct Agent 实现
│   ├── tools/                  # 工具定义
│   │   ├── __init__.py
│   │   ├── agent_tools.py      # 业务工具
│   │   └── middleware.py       # 中间件
│   └── prompts/                # Agent 提示词
│       └── system_prompt.txt
│
├── rag/                        # RAG 模块
│   ├── __init__.py
│   ├── rag_service.py          # RAG 总结服务
│   └── vector_store.py         # 向量存储服务
│
├── model/                      # 模型层
│   ├── __init__.py
│   └── factory.py              # 模型工厂
│
├── utils/                      # 工具函数
│   ├── __init__.py
│   ├── path_tool.py            # 路径工具
│   ├── logger_handler.py       # 日志工具
│   ├── file_handler.py         # 文件处理
│   └── config_handler.py       # 配置读取
│
├── config/                     # 配置文件
│   ├── rag.yml                 # RAG 配置
│   ├── chroma.yml              # Chroma 配置
│   ├── prompts.yml             # 提示词配置
│   └── agent.yml               # Agent 配置
│
├── prompts/                    # 提示词模板
│   ├── system_prompt.txt       # 系统提示词
│   ├── rag_prompt.txt          # RAG 提示词
│   └── report_prompt.txt       # 报告生成提示词
│
├── data/                       # 数据文件
│   ├── knowledge/              # 知识库文件
│   └── chroma_db/              # Chroma 数据库
│
├── logs/                       # 日志目录
│   └── ...
│
├── app.py                      # Streamlit 入口
├── requirements.txt            # 依赖清单
└── README.md                   # 项目说明
```


| 层级    | 职责                   | 示例            |
| ------- | ---------------------- | --------------- |
| 入口层  | 接收用户请求，返回响应 | app.py          |
| Agent层 | 决策逻辑、工具调用     | react_agent.py  |
| 服务层  | 业务逻辑封装           | rag_service.py  |
| 数据层  | 数据存储与检索         | vector_store.py |
| 模型层  | 模型创建与管理         | factory.py      |
| 工具层  | 通用工具函数           | utils/*         |