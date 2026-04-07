"""会话记录管理 — 记录来访者信息，支持回访时调取历史。"""
import json
import os
from datetime import datetime
from pathlib import Path
SESSIONS_DIR = Path(__file__).parent.parent / "sessions"
def ensure_dir():
    SESSIONS_DIR.mkdir(exist_ok=True)
def save_session(visitor_id: str, summary: dict):
    """保存一次来访记录。
    summary 结构：
    {
        "problem_type": "事业/感情/家庭/焦虑/风水/命理",
        "core_issue": "一句话概括核心问题",
        "guidance_given": "给出的主要建议",
        "classic_quoted": "引用的经典",
        "mood": "来访时的情绪状态",
        "followup": "需要后续关注的点"
    }
    """
    ensure_dir()
    filepath = SESSIONS_DIR / f"{visitor_id}.json"
    record = {
        "timestamp": datetime.now().isoformat(),
        **summary,
    }
    history = load_history(visitor_id)
    history.append(record)
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=2)
def load_history(visitor_id: str) -> list:
    """读取来访者的历史记录。"""
    filepath = SESSIONS_DIR / f"{visitor_id}.json"
    if filepath.exists():
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)
    return []
def get_last_session(visitor_id: str) -> dict | None:
    """获取最近一次来访记录。"""
    history = load_history(visitor_id)
    return history[-1] if history else None
def list_visitors() -> list[str]:
    """列出所有来访者。"""
    ensure_dir()
    return [f.stem for f in SESSIONS_DIR.glob("*.json")]
