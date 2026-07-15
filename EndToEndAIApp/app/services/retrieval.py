from collections import Counter
from pathlib import Path
from typing import List


def load_knowledge_base(folder: Path) -> List[dict]:
    documents: List[dict] = []
    if not folder.exists():
        return documents

    for path in sorted(folder.glob("*.md")):
        content = path.read_text(encoding="utf-8")
        documents.append(
            {
                "title": path.stem.replace("-", " ").title(),
                "content": content,
                "path": str(path),
            }
        )
    return documents


def _score(query: str, content: str) -> int:
    query_words = Counter(word.lower().strip(".,!?") for word in query.split())
    content_words = Counter(word.lower().strip(".,!?") for word in content.split())
    return sum(min(query_words[word], content_words[word]) for word in query_words)


def get_context(query: str, knowledge_base: List[dict], limit: int = 3) -> List[dict]:
    ranked = sorted(knowledge_base, key=lambda item: _score(query, item["content"]), reverse=True)
    return [item for item in ranked[:limit] if _score(query, item["content"]) > 0]
