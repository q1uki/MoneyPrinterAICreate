"""HTTP client for EnterpriseKnowledgeRAG."""

import os

import requests


class KnowledgeUnavailable(RuntimeError):
    pass


def retrieve(query: str) -> list[dict]:
    base_url = os.getenv("MONEYPRINTER_RAG_BASE_URL", "http://127.0.0.1:3000").rstrip("/")
    try:
        response = requests.post(
            f"{base_url}/retrieve", json={"query": query, "top_k": 5},
            timeout=(3, 45), allow_redirects=False,
        )
        if response.status_code != 200:
            raise KnowledgeUnavailable(f"知识库检索失败（HTTP {response.status_code}）。")
        payload = response.json()
    except requests.RequestException as error:
        raise KnowledgeUnavailable("无法读取知识库响应，请检查知识库服务。") from error

    results = payload.get("results") if isinstance(payload, dict) else None
    if not isinstance(results, list) or not all(
        isinstance(item, dict)
        and isinstance(item.get("content"), str) and item["content"].strip()
        and isinstance(item.get("source"), str)
        and (item.get("page") is None or type(item["page"]) is int)
        and (item.get("source_url") is None or isinstance(item["source_url"], str))
        for item in results
    ):
        raise KnowledgeUnavailable("知识库返回了无效的检索结果。")
    if not results:
        raise KnowledgeUnavailable("知识库没有找到参考片段，请调整主题后重试。")
    return results
