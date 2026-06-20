import requests

API_KEY = "你的API"

def get_travel_plan(city):

    prompt = f"""
    你是一名顶级的【私人旅行管家】，请严格按照以下6个结构化维度定制一份去《{city}》的保姆级旅行攻略：

    1. 极简行程表（唯一地点+精准时间）：
    - 每日行程仅规划1个核心景点；
    - 标注景点间交通方式（含预估时间，需比实际查询时间多5-10分钟）；
    - 明确景点门票信息；
    - 时间安排需覆盖景点浏览时长（非仅到达时间），标注精华游览区域；
    - 若交通时间导致无法按时进入景点，则删除该景点。

    2. 交通住宿最优解（行程匹配+数据支撑）：
    - 住宿地点需与每日行程起点/终点直接关联（说明关联逻辑）；
    - 交通方案标注“最优”依据（如耗时最短/费用最低/换乘最少）。

    3. 避坑与防雷清单（分类+场景化提示）：
    - 按“景点/交通/消费/服务”分类列出；
    - 每项避坑点需说明“坑点表现”+“避坑方法”。

    4. 本地人吃喝指南（分层推荐+真实属性）：
    - 分“必吃主食/特色小吃/隐藏小店”三层；
    - 标注店铺属性（如“社区老店”“网红但不踩雷”）。

    5. 突发情况B计划（场景对应+可执行方案）：
    - 按“天气突变/景点关闭/交通延误”等场景分类；
    - 每项B计划需给出“替代地点/调整方案”。

    6. 旅行前物资一句话总结（核心必备+无冗余）：
    - 仅提炼10项以内核心物资，用一句话概括。
    """

    url = "https://ark.cn-beijing.volces.com/api/v3/responses"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "doubao-seed-2-0-pro-260215",
        "input": [
            {
                "role": "user",
                "content": [
                    {
                        "type": "input_text",
                        "text": prompt
                    }
                ]
            }
        ]
    }

    response = requests.post(
        url,
        headers=headers,
        json=data
    )

    result = response.json()

    # ✅ 这里才是关键：收集所有输出
    texts = []

    for item in result.get("output", []):
        if item.get("type") == "message":
            for c in item.get("content", []):
                if c.get("type") == "output_text":
                    texts.append(c.get("text", ""))

    # 返回结果
    return "\n\n".join(texts)

