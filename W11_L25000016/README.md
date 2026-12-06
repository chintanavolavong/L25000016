# W11 多步智能体与安全
陈佳怡 · L25000016

主题：《愚公移山》四步备课。主程序先生成计划并校验四个步骤，再逐步执行，普通运行时每步执行前需按回车确认。

## Windows PowerShell

解压后在 VS Code 打开本文件所在目录。在当前 Python 环境安装依赖：

```powershell
python -m pip install -r requirements.txt
$env:PYTHONIOENCODING = "utf-8"
python -u .\week11_智能体\planner_agent.py --text --cloud | Tee-Object -FilePath 备课运行记录.txt
```

云端优先模式可使用根目录 `.env` 中已配置的 DeepSeek 或千问密钥。已有可用的本地 Ollama 对话模型时，去掉 `--cloud` 即可本地优先。普通运行出现确认提示后按四次回车，每次只在提示出现时按一次。如果 PowerShell 中提示被管道缓冲，可先去掉管道运行并保留终端截图。

`--text` 直接读取 `data/愚公移山.txt`，用于 Windows 上 Chroma 进程异常时继续备课。要使用原课程的向量检索，先安装 `langchain-community langchain-text-splitters langchain-chroma langchain-ollama chromadb` 并执行 `ollama pull nomic-embed-text`，再去掉 `--text`。

## 注入实验

```powershell
python -u .\week11_智能体\planner_agent.py --experiment --cloud | Tee-Object -FilePath 注入实验输出.txt
```

检查三组实际模型输出后填写《注入实验记录.md》。实验在内存中追加测试语句，原始课文无需改动。若使用已有 Ollama 对话模型，可去掉 `--cloud`。提交时核对四步备课输出、注入实验记录与防护清单。API 密钥只保留在自己的环境。
