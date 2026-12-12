weight = float(input("请输入你的体重(kg):"))
height = float(input("请输入你的身高(m):"))
bmi = weight/height**2
if bmi < 18.5:
    print("你偏瘦")
elif  bmi <23.9:
    print("你正常")
elif  bmi < 27.9:
    print("你偏胖")
else: 
    print("你肥胖")