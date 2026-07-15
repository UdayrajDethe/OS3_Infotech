from datetime import datetime
from typing import List


def create_action_items(project_title: str, summary: str) -> List[str]:
    return [
        f"Clarify the main goal for {project_title}.",
        "Break the work into backend, UI, and automation tasks.",
        "Test the app flow from the browser to the API.",
        f"Review the summary: {summary[:80]}{'...' if len(summary) > 80 else ''}",
    ]


def build_daily_summary(conversation_log: List[dict]) -> dict:
    latest = conversation_log[-5:]
    return {
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "total_turns": len(conversation_log),
        "recent_turns": latest,
    }
