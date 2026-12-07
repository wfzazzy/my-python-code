weight = float(input("请输入你的体重(kg):"))
height = float(input("请输入你的身高(m):"))
w = weight
h = height
bmi = w/h**2
if bmi < 18.5:
    print("你偏瘦")
elif 18.5< bmi <23.9:
    print("你正常")
elif 23.9< bmi < 27.9:
    print("你偏胖")
elif 27.9 < bmi :
    print("你肥胖")
else:
    print("请输入正确身高体重")