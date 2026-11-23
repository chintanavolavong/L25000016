# 实验3：MCP 与工具生态

姓名：陈佳怡  
学号：L25000016  
课程：人工智能在学习环境中的应用与实践（W10）

## 一、配置记录

- 实验目录：`week10_MCP/`
- 安装命令：`python -m pip install "mcp[cli]"`
- 服务端：`hsk_mcp_server.py`
- 客户端：`demo_client.py`
- 传输方式：stdio
- 数据文件：`data/生词表.csv`（附带的是演示用小词表；若教师提供完整生词表，请替换）
- 实际 Python 版本：Python 3.11.x
- 实际 MCP 版本：2.3.0
- 客户端配置示例（路径须按本机实际目录调整）：

```json
{"mcpServers":{"hsk-tools":{"command":"python","args":["C:/Users/NITRO/OneDrive/Desktop/week10_MCP/hsk_mcp_server.py"]}}}
```

## 二、工具调用证据

执行 `python demo_client.py` 后，在这里粘贴真实终端输出，并添加截图。

- 工具列表：`hsk_level`、`list_by_level`、`count_by_level`
- `hsk_level("把")`：把 -> 3 级
- `list_by_level("3")`：把、考试
- `count_by_level("3")`：HSK 3 级共有 2 个词汇（以本地生词表为准）

## 三、Function Calling / MCP / 普通 API 调用辨析

| 比较项 | Function Calling | MCP | 普通 API 调用 |
|---|---|---|---|
| 在哪一侧 | 模型侧 | 工具侧 | 程序侧 |
| 解决什么 | 模型决定调用什么工具、传什么参数 | 工具如何标准化地被发现和调用 | 代码直接请求服务 | 
| 谁定接口 | 模型与应用之间的调用格式 | 工具提供方与使用方之间的协议 | 服务提供方的 API 文档 |
| 本课程对应 | W9 `tool_agent.py` 的 TOOLS 字典与 `run()` | W10 `hsk_mcp_server.py` 与客户端配置 | W4 `week4_api_bot.py` 调 DeepSeek |
| 一句话 | 模型说“我要查等级” | 查等级的工具按统一协议被发现和调用 | 代码直接向服务要答案 |

**辨析：** MCP 是工具侧协议，不是模型压缩或量化。Function Calling、MCP 与普通 API 调用并不冲突，可以配合使用。

## 四、简短实验分析

本实验将 HSK 词汇查询功能封装成 MCP 工具。服务端使用 `@mcp.tool()` 暴露函数，客户端通过 `list_tools()` 发现工具，通过 `call_tool()` 调用工具。工具只能查询本地词表中的数据；词表没有的词返回“未找到”，不能凭空生成等级。

## 五、真实运行结论

本次实验成功运行了 MCP 服务端和客户端。客户端通过 list_tools() 发现了三个工具：hsk_level、list_by_level 和 count_by_level。

通过实际测试，查询“把”返回 HSK 3 级，查询 HSK 3 级词汇返回“把、考试”，统计结果为 2 个词汇（以本地生词表为准）。

实验说明，MCP 可以通过统一协议连接客户端与工具服务端，实现工具发现和调用。本次实验达到了预期目标。
