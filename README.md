# Python Backend CI/CD Mini Project

This mini project helps you review Python backend fundamentals while exercising Continuous Integration (CI) and Continuous Delivery/Deployment (CD) ideas. Everything fits in a single service so you can focus on the pipeline.

## 项目结构

- `app.py`：一个使用 Flask 的极简 REST API，提供 `GET /healthz` 和 `GET /greet/<name>` 两个端点。
- `tests/test_app.py`：使用 `pytest` 的单元测试，验证接口能返回预期结果。
- `requirements.txt`：列出运行项目与测试所需的依赖。
- `.github/workflows/ci.yml`：GitHub Actions 工作流，自动执行安装依赖与测试。

## 如何本地运行

```bash
python -m venv .venv
source .venv/bin/activate  # Windows 使用 .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

打开浏览器访问 `http://localhost:8000/healthz` 或 `http://localhost:8000/greet/Ada`。

运行测试：

```bash
pytest
```

## CI/CD 概念回顾

- **CI（Continuous Integration）持续集成**：每次推送或创建 PR 时自动构建并运行测试，迅速发现问题。本项目在 GitHub Actions 中配置了 `push`/`pull_request` 触发器。
- **自动化测试**：CI 的核心环节，`pytest` 负责验证业务逻辑是否正确，让团队对频繁合并代码更有信心。
- **环境一致性**：通过 `requirements.txt` 固定依赖版本，Actions 中使用统一的 `python-version`，减少“在我机器上可以”的问题。
- **CD（Continuous Delivery/Deployment）持续交付/部署**：
  - **持续交付**：确保代码随时可以部署。CI 成功意味着产出随时可以发布。
  - **持续部署**：在交付基础上，自动化部署步骤。本示例只演示到持续交付；你可以继续扩展一个生产部署步骤（例如使用 Docker + 云服务）。

## 练习建议

1. **扩展测试**：增加对异常输入、边界情况的覆盖。
2. **引入代码质量检查**：在 CI 中加入 `flake8` 或 `black`，体验更完整的 CI。
3. **添加 CD 阶段**：例如使用 GitHub Actions 部署到 Render、Railway、AWS、Azure 等平台。
4. **实验分支策略**：创建 Feature 分支、提交 PR，观察工作流运行记录。

通过这个迷你项目，你可以把 Python 后端开发、测试和 CI/CD 流程串联起来，为面试做好准备。

