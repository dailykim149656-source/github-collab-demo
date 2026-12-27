"""오늘 뭐 먹지 · 점심 추천 에이전트 (연습용 예시)"""
from menu_data import MENUS


def recommend(weather):
    """날씨에 맞는 점심 메뉴를 하나 추천합니다."""
    for menu in MENUS:
        if weather in menu["weather"]:
            price = menu.get("price")
            price_text = f" (약 {price:,}원)" if price else ""
            return f"오늘 점심은 {menu['name']} 어때요?{price_text}"
    return "오늘 점심은 김치찌개 어때요?"


if __name__ == "__main__":
    print(recommend("비"))
