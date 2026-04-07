"""经典语录检索 — 从 knowledge/classics.md 中匹配最相关的语录。"""
import re
from pathlib import Path
CLASSICS_PATH = Path(__file__).parent.parent / "knowledge" / "classics.md"
# 问题类型 → 推荐经典关键词
TOPIC_CLASSIC_MAP = {
    "事业": ["无为而无不为", "功成身退", "天下难事必作于易", "祸兮福之所倚",
             "庖丁解牛", "曳尾涂中"],
    "感情": ["相濡以沫", "庄子妻死", "万物负阴而抱阳", "曲则全",
             "塞翁失马"],
    "家庭": ["上善若水", "柔弱胜刚强", "弱之胜强", "混沌开窍",
             "信言不美"],
    "焦虑迷茫": ["致虚极", "知足不辱", "人能常清静", "反者道之动",
                "呆若木鸡", "当其无"],
    "自我怀疑": ["知人者智", "天地与我并生", "人皆知有用之用",
                "鲲鹏与蜩鸠"],
    "人际关系": ["和光同尘", "井蛙不可以语于海", "濠梁之辩",
                "朝三暮四"],
}
def load_classics() -> str:
    """加载经典语录库原文。"""
    if CLASSICS_PATH.exists():
        return CLASSICS_PATH.read_text(encoding="utf-8")
    return ""
def recommend_classics(problem_type: str) -> list[str]:
    """根据问题类型推荐经典关键词列表。"""
    return TOPIC_CLASSIC_MAP.get(problem_type, TOPIC_CLASSIC_MAP["焦虑迷茫"])
def search_classic(keyword: str) -> str:
    """在经典库中搜索包含关键词的段落。"""
    content = load_classics()
    if not content:
        return ""
    sections = re.split(r"\n### ", content)
    results = []
    for section in sections:
        if keyword in section:
            results.append(section.strip())
    return "\n\n---\n\n".join(results)
