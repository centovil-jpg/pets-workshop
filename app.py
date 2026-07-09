import random

# 카테고리별 점심 메뉴 데이터베이스
menus = {
    "한식": ["김치찌개", "된장찌개", "제육볶음", "비빔밥", "부대찌개", "순두부찌개", "뚝배기불고기", "보쌈정식"],
    "중식": ["짜장면", "짬뽕", "볶음밥", "탕수육", "마파두부", "고추잡채"],
    "일식": ["돈까스", "규동", "사케동(연어덮밥)", "초밥", "우동", "라멘", "메밀소바"],
    "양식/기타": ["파스타", "피자", "햄버거", "샌드위치", "쌀국수", "마라탕", "타코"]
}

def recommend_lunch(category=None):
    print("\n" + "="*30)
    print("   오늘의 점심 메뉴 추천 룰렛")
    print("="*30)
    
    if category and category in menus:
        selected_menu = random.choice(menus[category])
        print(f"🎯 [{category}] 맞춤 추천 메뉴는: \033[1;33m{selected_menu}\033[0m 입니다!")
    else:
        # 무작위로 카테고리 선정 후 메뉴 선택
        all_categories = list(menus.keys())
        random_category = random.choice(all_categories)
        selected_menu = random.choice(menus[random_category])
        print(f"🎰 오늘의 무작위 추천 메뉴는: [{random_category}] \033[1;32m{selected_menu}\033[0m 입니다!")
        
    print("오늘 점심도 맛있는 한 끼 되세요! 🍕🍱🍲")
    print("="*30 + "\n")

if __name__ == "__main__":
    print("선택 가능한 카테고리: 한식, 중식, 일식, 양식/기타")
    user_input = input("원하는 카테고리를 입력하세요 (그냥 엔터 누르면 완전 랜덤): ").strip()
    if user_input in menus:
        recommend_lunch(user_input)
    else:
        recommend_lunch()