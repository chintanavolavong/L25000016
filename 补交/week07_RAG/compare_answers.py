"""对同一组问题记录普通问答与 RAG 问答。"""
import argparse

from rag_qa import build_prompt, retrieve
from llm import LLM


QUESTIONS = (
    "HSK4 要求掌握哪些语法点？",
    "HSK4 对阅读能力有什么要求？",
    "HSK4 对写作能力有什么要求？",
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cloud", action="store_true", help="优先使用云端对话模型")
    args = parser.parse_args()
    prefer = "api" if args.cloud else "local"
    engine = LLM()
    for index, question in enumerate(QUESTIONS, 1):
        print(f"## {index}. {question}", flush=True)
        context = retrieve(question)
        print(f"\n### 检索片段\n\n{context}", flush=True)
        plain = engine.ask(question, temperature=0, prefer=prefer)
        print(f"\n### AI 空白\n\n{plain}", flush=True)
        grounded = engine.ask(build_prompt(question, context), temperature=0, prefer=prefer)
        print(f"\n### 有文档\n\n{grounded}\n", flush=True)


if __name__ == "__main__":
    main()
