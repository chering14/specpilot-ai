# ADR-0001: Define the MVP Scope and System Boundary

- Status: Accepted
- Date: 2026-08-21
- Decision owners: chering14

## Context

SpecPilot AI 需要在有限时间内证明以下能力：

- AI 全栈产品开发。
- 文档与代码检索。
- Agent 工作流设计。
- Human-in-the-loop 审批。
- 可复现的 Agent 评测。
- 基本的部署和工程质量。

如果一开始实现完整项目管理平台、多 Agent 系统或自动编程能力，项目范围会超过个人在八周内的可控开发能力，也会降低最终完成度。

## Decision

SpecPilot AI 的 MVP 定义为：

> 一个分析产品需求和公开代码仓库，并生成带证据实施计划的 AI 工作台。

系统只生成分析结果和草稿计划，不自动修改代码或外部系统。

MVP 采用以下技术边界：

- 前端：Next.js + TypeScript。
- 后端：FastAPI + Pydantic。
- 数据库：PostgreSQL + pgvector。
- Agent：LangGraph。
- 文档格式：Markdown 和 TXT。
- 代码语言：Python 和 TypeScript。
- 代码解析：Tree-sitter。
- 通信方式：REST API 和 SSE。
- 部署方式：Docker Compose。
- 测试：Pytest、前端测试和 Playwright。

## Agent Boundary

Agent 只能调用以下工具：

- `search_requirement`
- `search_repository`
- `get_code_context`
- `save_finding`
- `request_human_review`

Agent 的权限限制：

- 只能读取已导入的需求和代码数据。
- 只能写入分析草稿、发现项和运行轨迹。
- 不能直接创建正式任务。
- 不能修改代码。
- 不能创建或合并 Pull Request。
- 不能调用未注册的外部工具。
- 只有人工批准后，系统才能生成正式实施计划。

## Alternatives Considered

### Alternative A: Build a complete project management platform

不采用。

完整项目管理平台需要任务、成员、权限、评论、通知、看板、周期和报表等大量功能。这些能力不能有效证明 Agent 技术，且会显著扩大项目范围。

### Alternative B: Build an autonomous coding agent

不采用。

自动修改代码、执行命令和创建 Pull Request 会引入沙箱、安全、回滚和权限问题。对于当前项目阶段，代码影响分析和计划生成已经足以证明 Agent 工程能力。

### Alternative C: Build a multi-agent system

不采用。

MVP 使用一个状态化 LangGraph 工作流。多 Agent 会增加调试、评测和状态管理成本，暂时不能证明额外的业务价值。

### Alternative D: Build a traceable planning agent

采用。

该方案同时覆盖需求理解、RAG、代码检索、Agent 编排、人工审批、前后端开发和评测，并且可以在八周内完成一个可运行的垂直闭环。

## Consequences

### Positive

- 产品边界清晰。
- 每个 Agent 结论可以关联需求或代码证据。
- 人工审批降低自动化误操作风险。
- 项目可以使用合成数据完成可复现评测。
- 前端、后端、数据库、Agent 和测试能力都有展示位置。
- 后续可以增加 MCP、更多代码语言和外部任务系统。

### Negative

- MVP 不会自动完成代码修改。
- 只支持公开 GitHub 仓库。
- 只支持 Markdown/TXT 和两种代码语言。
- 单 Agent 工作流的能力范围有限。
- 评测结果不能代表真实企业生产效果。

## Rejected Features

以下功能不属于 MVP：

- PDF、DOCX 和图片文档解析。
- 私有 GitHub 仓库。
- 自动代码生成和修改。
- 自动创建或合并 Pull Request。
- 多 Agent 协作。
- 多租户和复杂 RBAC。
- 多人实时协作。
- 收费、计量和企业级审计。
- Kubernetes 和微服务部署。

## Review Conditions

当以下条件满足时，可以重新评估 MVP 边界：

- 核心用户流程已通过端到端测试。
- 评测集至少包含 30 个样本。
- 需求问题召回率、证据准确率和影响文件召回率已得到记录。
- 人工审批门禁已有自动化测试。
- Docker Compose 部署在新环境中可重复启动。
