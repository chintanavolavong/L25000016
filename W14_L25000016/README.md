# W14 多模态实验｜陈佳怡 L25000016

本实验包括看图写话、语音转写和口语点评。三项 API 调用成功后，程序会根据实际运行结果生成实验记录。

## 运行步骤

1. 解压项目，在包含本文件的目录中打开 PowerShell。
2. 朗读 `朗读稿.txt` 中的内容，录音约 20–30 秒。将录音保存或转换为 MP3 格式，放到 `data/student_speech.mp3`。图片可使用项目自带的 `data/pic1.jpg`。
3. 首次配置时，运行 `Copy-Item .env.example .env`，再用 `notepad .env` 打开配置文件并填写可用的按量付费 API 密钥。如果密钥在北京以外的区域创建，请将 `QWEN_REGION` 设置为密钥所属区域。
4. 在 PowerShell 中依次运行以下命令。

```powershell
python -m pip install -r requirements.txt
python ".\week14_多模态\multimodal.py"
```

## 实验记录与提交

运行成功后，程序会生成 `week14_多模态/multimodal_feature.md`。提交前请核对实际运行结果和素材来源说明。如果运行报错，请记录 PowerShell 中的错误信息，并遮盖其中可能出现的 API 密钥。

提交前运行 `git status` 和 `git log --all -- .env` 检查提交内容。按讲义要求，将代码和完成的 Markdown 实验记录推送至远程作品集仓库。个人录音保留在本机。
