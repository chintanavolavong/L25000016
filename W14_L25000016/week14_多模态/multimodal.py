"""W14 千问按量付费接入与实验记录。基于课程提供的代码骨架。"""
import os
import sys
import base64
from datetime import date
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import weekpath  # noqa: E402  数据路径 + 加载 .env

weekpath.load_env()

import requests  # noqa: E402
import openai  # noqa: E402

REGION = os.getenv("QWEN_REGION", "cn-beijing")
HOST = f"https://{REGION}.maas.qianwenaiapi.com"
BASE_URL = HOST + "/compatible-mode/v1"
DASHSCOPE_BASE = HOST + "/api/v1"
MODEL_VISION = os.getenv("QWEN_MODEL_VISION", "qwen4-max")   # 原生视觉，图文一步到位
MODEL_ASR = "qwen-audio-3.0-asr-flash"
MODEL_FEEDBACK = "qwen3.8-flash"

_vl = None


def _key():
    key = os.getenv("QWEN_API_KEY")
    if not key or "your_" in key or key.startswith("sk-sp-"):
        raise RuntimeError(
            "未配置 QWEN_API_KEY：请写入 .env（QWEN_API_KEY=按量付费密钥）"
            "或配置 Windows 用户环境变量。Token Plan 套餐 Key 与百炼按量 Key 不可混用。")
    return key


def vl_client():
    """视觉客户端（OpenAI 兼容）——按需创建，缺密钥时给出可操作的报错。"""
    global _vl
    if _vl is None:
        _vl = openai.OpenAI(base_url=BASE_URL, api_key=_key())
    return _vl


def image_to_exercise(image_path):
    """看图生成'看图写话'练习题（qwen4-max 原生视觉）。"""
    with open(image_path, "rb") as f:
        img = base64.b64encode(f.read()).decode()
    ext = os.path.splitext(image_path)[1].lstrip(".").lower() or "jpeg"
    mime = "image/png" if ext == "png" else "image/jpeg"
    r = vl_client().chat.completions.create(
        model=MODEL_VISION,
        messages=[{"role": "user", "content": [
            {"type": "text", "text": "基于这张图出一道国际中文'看图写话'练习题，并附 3 条评分要点。"},
            {"type": "image_url", "image_url": {"url": "data:%s;base64,%s" % (mime, img)}},
        ]}],
    )
    return r.choices[0].message.content


def speech_to_text(audio_path):
    """语音转写（qwen-audio-3.0-asr-flash，DashScope 协议，base64 data URI 传入）。

    注意三个实测要点（2026-11-17）：
      1) 端点是 /api/v1/services/aigc/multimodal-generation/generation（非 OpenAI 兼容口）；
      2) 音频放 input.messages[].content[].input_audio.data；
      3) parameters.format 必填，取音频真实扩展名。
    """
    with open(audio_path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode()
    ext = os.path.splitext(audio_path)[1].lstrip(".").lower() or "mp3"
    r = requests.post(
        DASHSCOPE_BASE + "/services/aigc/multimodal-generation/generation",
        headers={"Authorization": "Bearer " + _key(), "Content-Type": "application/json",
                 "X-DashScope-SSE": "disable"},
        json={
            "model": MODEL_ASR,
            "input": {"messages": [{"role": "user", "content": [
                {"type": "input_audio",
                 "input_audio": {"data": "data:audio/%s;base64,%s" % (ext, b64)}},
            ]}]},
            "parameters": {"format": ext, "sample_rate": 16000, "language_hints": ["zh"]},
        }, timeout=150)
    r.raise_for_status()
    payload = r.json()
    result = payload.get("output") or payload
    text = result.get("text") or (result.get("sentence") or {}).get("text")
    if not text or not text.strip():
        raise RuntimeError("语音接口未返回有效转写文本，请检查音频和所选地域。")
    return text.strip()



def feedback(transcript):
    response = vl_client().chat.completions.create(
        model=MODEL_FEEDBACK,
        messages=[
            {"role": "system", "content": "你是国际中文教师。根据转写文本给出三点：表达亮点、可改进之处、一项练习建议。只依据文本评价，不推断发音、语速或停顿。"},
            {"role": "user", "content": transcript},
        ],
    )
    return response.choices[0].message.content


def main():
    pic = Path(weekpath.data_path("pic1.jpg"))
    audio = Path(weekpath.data_path("student_speech.mp3"))
    for path in (pic, audio):
        if not path.is_file():
            raise SystemExit(f"缺少素材：data/{path.name}")
    exercise = image_to_exercise(pic)
    if not exercise or not exercise.strip():
        raise RuntimeError("图像接口未返回练习题。")
    print("【看图写话】\n" + exercise, flush=True)
    transcript = speech_to_text(audio)
    print("【转写文本】\n" + transcript, flush=True)
    comments = feedback(transcript)
    if not comments or not comments.strip():
        raise RuntimeError("点评接口未返回内容。")
    print("【口语点评】\n" + comments, flush=True)

    report = Path(__file__).with_name("multimodal_feature.md")
    with report.open("x", encoding="utf-8") as document:
        document.write(f"""# W14 多模态接入实验记录

姓名：陈佳怡｜学号：L25000016

运行日期：{date.today().isoformat()}。平台：千问 AI 平台按量付费。地域：{REGION}。

## 图像接入

素材：课程骨架示例图 `data/pic1.jpg`，为简单图形插画。用途：用颜色、形状与位置组织中文描述。模型：`{MODEL_VISION}`。

### 实际输出

{exercise}

## 语音接入

素材：按运行说明使用本人的自编中文朗读 `data/student_speech.mp3`。用途：将朗读转为文字，观察表达的完整性与连贯性，再提供练习建议。转写模型：`{MODEL_ASR}`。点评模型：`{MODEL_FEEDBACK}`。

### 实际转写

{transcript}

### 实际点评

{comments}

## 素材授权与数据边界

图像使用课程提供的示例。朗读为本人自录的练习内容。运行时仅将实验素材交给上述云端接口，报告不包含密钥。仅凭转写文本无法可靠评价真实发音、语速和停顿，正式教学评价需要结合人工听辨。

## AI 使用披露

图像练习、转写和点评由上述模型生成。代码基于课程骨架，经 AI 协助修改按量付费地址、语音返回解析和实验记录生成。
""")
    print(f"已保存实验记录：{report.name}", flush=True)


if __name__ == "__main__":
    report_path = Path(__file__).with_name("multimodal_feature.md")
    if report_path.exists():
        raise SystemExit("已存在 multimodal_feature.md。再次运行前，请先另存原记录。")
    main()
