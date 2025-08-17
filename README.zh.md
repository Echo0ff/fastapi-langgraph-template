# FastAPI LangGraph 智能代理模板

这是一个生产级的FastAPI项目模板，专为构建集成了LangGraph的AI智能代理应用而设计。该模板为您提供了一个健壮、可扩展、安全且易于维护的AI代理服务基础。

## 🌟 核心特性

- **生产级架构**
  - **高性能API**: 使用 `FastAPI` 提供异步、高性能的API接口。
  - **智能代理工作流**: 集成 `LangGraph`，用于构建复杂、有状态的AI智能代理。
  - **LLM可观测性**: 集成 `Langfuse`，能够追踪、调试和监控大语言模型（LLM）的内部思考和执行过程。
  - **结构化日志**: 支持根据不同环境（如开发、生产）输出不同格式的结构化日志。
  - **API速率限制**: 内置可配置的API速率限制规则，有效防止恶意请求。
  - **数据持久化**: 使用 `PostgreSQL` 数据库进行数据存储。
  - **一键部署**: 完整的 `Docker` 和 `Docker Compose` 支持，实现开发、监控环境的一键部署。
  - **专业监控**: 集成 `Prometheus` 和 `Grafana`，提供开箱即用的监控仪表盘。

- **安全保障**
  - **用户认证**: 基于 `JWT` 的身份验证机制。
  - **会话管理**: 安全的会话管理流程。
  - **输入清理**: 对用户输入进行清理，防止注入等攻击。
  - **CORS配置**: 预设的跨域资源共享（CORS）配置。
  - **防刷保护**: 通过速率限制保护API免受滥用。

- **开发者体验**
  - **环境隔离配置**: 通过 `.env` 文件轻松管理不同环境（开发、生产等）的配置。
  - **综合日志系统**: 强大的日志系统，方便调试和追踪问题。
  - **清晰的项目结构**: 合理的模块划分，代码易于理解和维护。
  - **完全类型提示**: 项目代码100%使用类型提示，提升代码健壮性。
  - **便捷的本地开发**: 提供简化的命令，轻松启动本地开发环境。

- **模型评估框架**
  - **自动化评估**: 基于自定义指标，自动评估模型输出的质量。
  - **集成Langfuse**: 与Langfuse集成，进行深度追踪分析。
  - **详细的JSON报告**: 生成包含成功/失败指标的详细评估报告。
  - **交互式命令行**: 提供用户友好的交互式命令行界面来运行评估。
  - **可定制指标**: 您可以轻松添加自己的评估指标。

## 🚀 快速开始

### 环境要求
- Python 3.13+
- PostgreSQL 数据库 ([参见数据库设置](#数据库设置))
- Docker 和 Docker Compose (可选，推荐)

### 环境设置

1.  **克隆仓库**:
    ```bash
    git clone <repository-url>
    cd <project-directory>
    ```

2.  **安装依赖**:
    > **说明**: 本项目使用 `uv`，一个速度极快的Python包安装和解析器，作为依赖管理工具。
    ```bash
    uv sync
    ```

3.  **创建环境配置文件**:
    根据您的运行环境（`development`, `staging`, `production`），复制一份环境配置文件范例。
    ```bash
    cp .env.example .env.development
    ```

4.  **更新配置**:
    打开您刚刚创建的 `.env` 文件 (例如 `.env.development`)，并根据 `.env.example` 中的注释和您的实际情况填写配置信息（如数据库连接、API密钥等）。

### 数据库设置

1.  **创建PostgreSQL数据库**:
    您可以使用任何PostgreSQL服务，例如Supabase云数据库或本地安装的PostgreSQL。

2.  **配置数据库连接**:
    在您的 `.env` 文件中，更新数据库连接字符串 `POSTGRES_URL`：
    ```bash
    POSTGRES_URL="postgresql://<用户名>:<密码>@<主机>:<端口>/<数据库名>"
    ```

3.  **关于数据表创建**:
    > **说明**: 应用在启动时会通过ORM（对象关系映射）自动为您创建所需的数据表。通常您无需手动操作。如果遇到问题，您也可以通过执行 `schema.sql` 文件来手动创建数据表。

### 运行应用
> **说明**: 本项目使用 `Makefile` 来简化常用命令。`make dev` 实际上是执行 `uvicorn app.main:app --reload` 等更长的命令的快捷方式。

#### 本地开发模式

1.  **安装依赖** (如果前面已执行，可跳过):
    ```bash
    uv sync
    ```

2.  **启动应用**:
    ```bash
    make dev
    # 您也可以选择其他环境: make staging 或 make production
    ```

3.  **访问API文档**:
    启动成功后，在浏览器中打开 [http://localhost:8000/docs](http://localhost:8000/docs) 即可看到Swagger UI自动生成的API文档。

#### 使用 Docker 运行

1.  **构建并运行Docker容器**:
    ```bash
    # 构建镜像 (ENV参数指定环境)
    make docker-build-env ENV=development
    # 启动容器
    make docker-run-env ENV=development
    ```

2.  **访问监控系统**:
    - **Prometheus 指标**: [http://localhost:9090](http://localhost:9090)
    - **Grafana 仪表盘**: [http://localhost:3000](http://localhost:3000)
      - 默认凭证: 用户名 `admin` / 密码 `admin`

    Docker环境包含:
    - FastAPI 应用服务
    - PostgreSQL 数据库
    - Prometheus 指标收集器
    - Grafana 指标可视化看板
    - 预设的仪表盘，用于监控API性能、速率限制、数据库性能和系统资源使用情况。

## 📊 模型评估

本项目包含一个强大的评估框架，用于衡量和追踪模型性能。评估器会自动从Langfuse获取执行记录（traces），应用评估指标，并生成详细报告。

### 运行评估

您可以使用 `Makefile` 中的命令以不同模式运行评估：

```bash
# 交互模式: 会有步骤提示，引导您完成配置
make eval ENV=development

# 快速模式: 使用默认设置直接运行，无交互提示
make eval-quick ENV=development

# 无报告模式: 运行评估，但不生成最终的JSON报告文件
make eval-no-report ENV=development
```

### 评估框架特性

- **交互式CLI**: 用户友好的命令行界面，带有彩色输出和进度条。
- **灵活配置**: 可在运行时自定义配置，或直接使用默认值。
- **详细报告**: 生成包含全面的指标的JSON报告，例如：
  - 整体成功率
  - 各项指标的性能
  - 执行时长和计时信息
  - 每个Trace的成功/失败详情

### 自定义评估指标

评估指标以Markdown文件的形式定义在 `evals/metrics/prompts/` 目录中：

1.  在该目录中创建一个新的 `.md` 文件 (例如 `my_metric.md`)。
2.  在文件中定义您的评估标准和评分逻辑。
3.  评估器会自动发现并应用您的新指标。

### 查看报告

评估报告会自动生成在 `evals/reports/` 目录中，并以时间戳命名：
```
evals/reports/evaluation_report_YYYYMMDD_HHMMSS.json
```
每份报告都包含高层统计、各指标性能以及用于调试的Trace级详细信息。

## 🔧 配置

应用使用灵活的配置系统，可为不同环境设置不同的参数。详情请参考 `.env.example` 文件。
