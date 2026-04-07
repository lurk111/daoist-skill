"""问题分类与情绪识别。"""
# 关键词 → 问题类型映射
PROBLEM_KEYWORDS = {
    "事业": ["工作", "事业", "裁员", "加班", "老板", "同事", "升职", "降薪", "失业",
            "跳槽", "内卷", "KPI", "绩效", "辞职", "创业", "公司"],
    "感情": ["分手", "感情", "喜欢", "爱", "前任", "暧昧", "恋爱", "结婚", "离婚",
            "出轨", "冷暴力", "异地", "相亲", "单身", "表白"],
    "家庭": ["父母", "家人", "孩子", "婆媳", "吵架", "家庭", "老公", "老婆", "兄弟",
            "姐妹", "催婚", "催生", "养老", "教育"],
    "焦虑迷茫": ["焦虑", "迷茫", "不知道", "没意义", "累", "失眠", "抑郁", "烦",
                "空虚", "无聊", "害怕", "恐惧", "压力", "崩溃", "emo"],
    "风水": ["风水", "房子", "搬家", "方位", "摆放", "朝向", "户型", "装修",
            "卧室", "大门", "卫生间", "厨房", "客厅"],
    "命理": ["五行", "属什么", "命理", "生辰", "八字", "属相", "生肖",
            "纳音", "金木水火土"],
}
# 危机信号关键词
CRISIS_KEYWORDS = ["不想活", "活着没意思", "想死", "自杀", "跳楼", "割腕",
                   "结束生命", "遗书", "没有意义", "世界没有我会更好"]
def classify_problem(text: str) -> str:
    """根据文本内容判断问题类型。"""
    for problem_type, keywords in PROBLEM_KEYWORDS.items():
        if any(kw in text for kw in keywords):
            return problem_type
    return "综合"
def detect_crisis(text: str) -> bool:
    """检测是否存在心理危机信号。"""
    return any(kw in text for kw in CRISIS_KEYWORDS)
def detect_mood(text: str) -> str:
    """简单情绪识别。"""
    sad = ["难过", "伤心", "哭", "痛", "委屈", "心碎", "绝望"]
    angry = ["生气", "愤怒", "气死", "不公平", "凭什么"]
    anxious = ["焦虑", "担心", "害怕", "恐惧", "慌", "不安"]
    confused = ["迷茫", "不知道", "困惑", "纠结", "选择"]
    tired = ["累", "疲惫", "撑不住", "坚持不下去", "倦"]
    if any(w in text for w in sad):
        return "悲伤"
    if any(w in text for w in angry):
        return "愤怒"
    if any(w in text for w in anxious):
        return "焦虑"
    if any(w in text for w in confused):
        return "迷茫"
    if any(w in text for w in tired):
        return "疲惫"
    return "平和"
