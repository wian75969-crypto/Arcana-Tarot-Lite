from collections import Counter

def get_card_category(card):
    if card["arcana"]=="Major":
        return "大阿爾克那"
    suit_meanings={
        "Wands":"權杖：象徵行動、熱情與創意",
        "Cups":"聖杯：象徵情感、人際與感受",
        "Swords":"寶劍：象徵思考、溝通與判斷",
        "Pentacles":"錢幣：象徵物質、工作與資源"
    }

    suit=card["suit"]
    return suit_meanings.get(suit,"小阿爾克那")

def analyze_spread(results):
    # 統計大、小阿爾克那
    major_count=sum(
        1 for result in results
        if result["card"]["arcana"]=="Major"
    )
    minor_count=len(results) - major_count
    #統計小阿爾克納的花色
    suits=[
        result["card"]["suit"]
        for result in results
        if result["card"]["arcana"]=="Minor"
    ]
    suit_counts=Counter(suits)
    suit_meanings={
        "Wands":"行動、熱情與創意",
        "Cups":"情感、人際與感受",
        "Swords":"思考、溝通與判斷",
        "Pentacles":"物質、工作與資源"
    }

    # 找出出現最多次的花色
    if suit_counts:
        most_common_suit,count=suit_counts.most_common(1)[0]

        if count>=2:
            main_theme=(
                f"本次牌面中，{most_common_suit}"
                f"出現了{count}次，"
                f"可以多留意{ suit_meanings[most_common_suit] }相關主題。"
            )
        else:
            main_theme="本次牌面沒有明顯重複的花色，呈現多元的象徵面向。"
    else:
        main_theme="本次抽到的牌皆屬於大阿爾克那，沒有小阿爾克那花色。"

    return {
        "major_count":major_count,
        "minor_count":minor_count,
        "suit_counts":suit_counts,
        "main_theme":main_theme
    }

def analyze_suit_distribution(suit_counts):
    suit_meanings = {
        "Wands": "行動、熱情與創意",
        "Cups": "情感、人際與感受",
        "Swords": "思考、溝通與判斷",
        "Pentacles": "物質、工作與資源"
    }

    if not suit_counts:
        return "本次沒有抽到小阿爾克那，因此沒有花色分布。"

    analysis = []

    for suit, count in suit_counts.items():
        theme = suit_meanings[suit]

        analysis.append(
            f"{suit} 出現 {count} 次，"
            f"象徵主題為：{theme}。\n"
        )

    return "\n".join(analysis)

def generate_overall_advice(results):
    major_count=sum(
        1 for result in results
        if result["card"]["arcana"]=="Major"
    )

    reversed_count=sum(
        1 for result in results
        if result["position"]=="逆位"
    )

    if major_count > len(results)/2:
        advice=(
            "本次牌面以大阿爾克那為主，"
            "可以將注意力放在人生方向、"
            "個人成長與重要選擇上。"
        )

    elif reversed_count > len(results)/2:
        advice=(
            "本次牌面逆位較多，"
            "可以試著放慢腳步，重新檢視目前的想法，"
            "並思考有哪些地方需要調整。"
        )

    else:
        advice=(
            "本次牌面呈現多元的象徵方向，"
            "可以結合不同牌面的意涵，"
            "思考目前生活中值得留意的事情。"
        )
    return advice

def analyze_arcana_balance(major_count,minor_count):
    if major_count > minor_count:
        balance=(
            "本次牌面以大阿爾克那為主，"
            "可以多留意人生重要課題、"
            "個人成長與未來方向。"
        )
    elif minor_count > major_count:
        balance=(
            "本次牌面以小阿爾克那為主，"
            "可以多留意日常生活、"
            "實際行動與目前面臨的具體情境。"
        )
    else:
        balance=(
            "本次牌面的大、小阿爾克那數量相同，"
            "同時呈現人生重要課題與日常生活的面向。"
        )
    return balance

def generate_reading(results):
    # 一張牌的解讀
    if len(results)==1:
        result=results[0]
        card_name=result["card"]["name_zh"]
        position=result["position"]
        meaning=result["meaning"]
        category=get_card_category(result["card"])
        reading=f"""
### ✦ 今日指引 ✦

你今天抽到的牌是{card_name}。\n
牌組分類：{category}
這張牌呈現的是{position}的狀態。\n
從牌義來看，這張牌代表：{meaning}。\n
給你的建議：
可以試著從這張牌所代表的意涵出發，
思考目前生活中是否有值得留意的事情。
        """
        return reading
    # 三張牌的解讀
    elif len(results)==3:
        past=results[0]
        present=results[1]
        future=results[2]

        spread_analysis=analyze_spread(results)

        overall_advice=generate_overall_advice(results)

        major_count=spread_analysis["major_count"]
        minor_count=spread_analysis["minor_count"]
        main_theme=spread_analysis["main_theme"]

        arcana_balance=analyze_arcana_balance(
            major_count,
            minor_count
        )

        suit_analysis=analyze_suit_distribution(
            spread_analysis["suit_counts"]
        )

        # 判斷三張牌的正逆位組合
        positions=[
            past["position"],
            present["position"],
            future["position"]
        ]

        past_category=get_card_category(past["card"])
        present_category=get_card_category(present["card"])
        future_category=get_card_category(future["card"])
        
        if positions.count("正位")==3:
            position_summary= (
                "三張牌皆為正位。\n\n"
                "這組牌面可以著重於目前已有的資源、"
                "可以採取的行動，以及值得探索的方向。"
            )

        elif positions.count("逆位")==3:
            position_summary= (
                "三張牌皆為逆位。\n\n"
                "這組牌面可以著重於自我檢視、"
                "重新整理目前的想法，以及調整行動方式。"
            )
        
        else:
            position_summary= (
                "這組牌面同時出現正位與逆位。\n\n"
                "不同牌面的狀態呈現出不同的象徵方向，"
                "可以思考過去、現在與未來之間的變化，"
                "並留意哪些經驗值得延續、哪些地方需要調整。"
            )
            
        reading=f"""
### ✦ 整體解讀 ✦

一、過去

你抽到的是 {past["card"]["name_zh"]}（{past["position"]}）。

牌組分類：{past_category}

牌義：{past["meaning"]}。

二、現在

你抽到的是 {present["card"]["name_zh"]}（{present["position"]}）。

牌組分類：{present_category}

牌義：{present["meaning"]}。

三、未來

你抽到的是 {future["card"]["name_zh"]}（{future["position"]}）。

牌組分類：{future_category}

牌義：{future["meaning"]}。

四、牌面整體狀態

{position_summary}

五、牌組分布

本次抽牌包含：

- 大阿爾克那：{major_count} 張
- 小阿爾克那：{minor_count} 張

六、牌組傾向分析

{arcana_balance}

七、花色分布分析

{suit_analysis}

八、主要主題

{main_theme}

✦ 綜合建議 ✦

從過去的「{past["meaning"]}」，
到現在的「{present["meaning"]}」，
再到未來的「{future["meaning"]}」。

{overall_advice}

請將這次解讀視為自我反思的參考，
而不是對未來的確定預測。
        """
        return reading
    else:
        return"目前僅支援一張牌或三張牌的解讀。"


