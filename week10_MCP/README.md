# W10 MCP 与工具生态

学生：陈佳怡（L25000016）

## 文件

- `hsk_mcp_server.py`：HSK MCP 服务端，提供 3 个工具
- `demo_client.py`：列出并调用工具的最小客户端
- `data/生词表.csv`：**仅供运行演示的小词表**，不是完整 HSK 词表
- `mcp_practice.md`：实验 3 配置记录、证据占位、三者辨析
- `M1_协议草案.md`：M1 协议初稿

## 运行

在本目录打开终端，执行：

```bash
python -m pip install "mcp[cli]"
python demo_client.py
```

注意：服务端使用 stdio，单独运行 `python hsk_mcp_server.py` 时会等待客户端连接，这是正常现象。请在本机运行、截图并将真实输出补充到 `mcp_practice.md`，再提交 GitHub。不要提交 `.env`、API 密钥或虚构截图。

## 待完成的课后要求

- 在 `mcp_practice.md` 补充真实配置、运行输出和截图
- 运行并截图 W11 `planner_agent.py`（需要教师提供对应代码和环境；本包不伪造运行结果）
