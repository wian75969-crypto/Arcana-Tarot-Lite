import json
import random
import os

# 取得 tarot.py 所在的專案根目錄
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 設定資料與圖片資料夾路徑
DATA_FILE = os.path.join(BASE_DIR, "data", "tarot_cards.json")
IMAGE_DIR = os.path.join(BASE_DIR, "images")

# 讀取78張卡牌
with open(DATA_FILE,"r",encoding="utf-8") as file:
    cards=json.load(file)

# 大阿爾克那：牌名與編號的對照
major_images={
    "The Fool":"00_the_fool.jpg",
    "The Magician":"01_the_magician.jpg",
    "The High Priestess":"02_the_high_priestess.jpg",
    "The Empress":"03_the_empress.jpg",
    "The Emperor":"04_the_emperor.jpg",
    "Hierophant":"05_the_hierophant.jpg",
    "The Lovers":"06_the_lovers.jpg",
    "The Chariot":"07_the_chariot.jpg",
    "Strength":"08_the_strength.jpg",
    "The Hermit":"09_the_hermit.jpg",
    "Wheel of Fortune":"10_the_wheel_of_fortune.jpg",
    "Justice":"11_the_justice.jpg",
    "The Hanged Man":"12_the_hanged_man.jpg",
    "Death":"13_the_death.jpg",
    "Temperance":"14_the_temperance.jpg",
    "The Devil":"15_the_devil.jpg",
    "The Tower":"16_the_tower.jpg",
    "The Star":"17_the_star.jpg",
    "The Moon":"18_the_moon.jpg",
    "The Sun":"19_the_sun.jpg",
    "Judgement":"20_the_judgement.jpg",
    "The World":"21_the_world.jpg"
}

# 為每張牌設定圖片路徑
for card in cards:
    if card ["arcana"]=="Major":
        filename=major_images[card["name"].strip()]
    else:
        suit=card["suit"].strip().lower()
        rank=card["name"].split("of")[0].strip().lower()
        filename=f"{suit}_{rank}.jpg"

    card["image"]=os.path.join(IMAGE_DIR,filename)

# 檢查圖片是否存在
missing_images=[]

for card in cards:
    if not os.path.exists(card["image"]):
        missing_images.append(card["image"])

if missing_images:
    print("以下圖片找不到：")
    for filename in missing_images:
        print(filename)
else:
    print("成功！78張塔羅牌圖片全部配對完成")

print("目前牌卡數量：",len(cards))
print("第一張牌：",cards[0]["name_zh"])

# 第一個功能：隨機抽牌
def draw_cards(cards,number):
    if number<=0:
        print("抽牌數量必須大於0")
        return[]
    if number> len(cards):
        print("抽牌數量不能超過牌組張數")
        return[]
    result=random.sample(cards,number)
    return result

# 第二個功能：隨機決定正位或逆位
def determine_position():
    positions=["正位","逆位"]
    position=random.choice(positions)
    return position

# 第三個功能：整合抽牌與正逆位
def tarot_reading(cards,number):
    selected_cards=draw_cards(cards,number)
    results=[]

    for card in selected_cards:
        position=determine_position()

        #根據正逆位取得牌義
        if position =="正位":
            meaning=card["upright"]
        else:
            meaning=card["reversed"]

        result={
            "card":card,
            "position":position,
            "meaning":meaning
        }
        results.append(result)
    return results
