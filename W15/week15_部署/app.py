"""W15 Streamlit entry point, adapted from the course example."""
import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import weekpath

weekpath.load_env()
st.set_page_config(page_title="华文小助手")
st.title("华文小助手 · 国际中文备课")

lesson = st.text_input("课文名称", "愚公移山").strip().strip("《》").strip()
use_rag = st.checkbox("启用知识库（RAG）", value=True)
engine = st.radio("引擎", ["本地优先", "云端优先"])
auto_confirm = st.checkbox("自动执行", value=True)
if not auto_confirm:
    st.info("请确认是否执行：教学要点、教学目标、教案框架和三道练习。")

if st.button("生成备课方案" if auto_confirm else "确认并生成备课方案", disabled=not lesson):
    from llm import LLM

    prefer = "local" if engine == "本地优先" else "api"
    try:
        with st.spinner("正在生成备课方案……"):
            if use_rag:
                from planner_agent import planner_agent

                result = planner_agent(lesson, auto_confirm=True, prefer=prefer)
            else:
                result = LLM().ask(f"请为《{lesson}》写一份备课方案。", prefer=prefer)
        if not result or not result.strip():
            st.warning("模型没有返回内容。")
        else:
            st.markdown(result)
    except Exception as error:
        st.error(f"备课失败（{type(error).__name__}）。请检查模型设置和 Ollama 服务。")

st.subheader("HSK 词汇检查")
level = st.slider("目标 HSK 等级", 1, 6, 4)
if st.button("检查课文词汇", disabled=not lesson):
    from planner_agent import lesson_text
    from tool_agent import text_difficulty

    try:
        st.caption("工具调用 · text_difficulty")
        st.write(text_difficulty(lesson_text(lesson), level))
    except ValueError:
        st.warning("课程资料中没有对应课文。可用课文：愚公移山。")
