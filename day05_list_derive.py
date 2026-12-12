# 1. 1..10 里的偶数
# 2. ["apple", "cat", "banana"] 里长度 > 3 的单词，全部大写
# 3. 每个数变成 "第1个"、"第2个" 这样的字符串
# 4. 把 {"a": 1, "b": 2} 的键值对反转成 {1: "a", 2: "b"}
# 5. "hello world" 里出现过的字母（去重）



#1
nums = [1,2,3,4,5,6,7,8,9,10]
even_nums = [x for x in nums if x % 2 == 0]
print(even_nums)

#2
word = ["apple", "cat", "banana"]
big_word = [x.upper() for x in word if len(x) > 3]
print(big_word)

#3
labels = [f"第{x}个" for x in nums]
print(labels)

#4
word_num = {"a": 1, "b": 2}
num_word = {v:k for k, v in word_num.items()}
print(num_word)

#5
words = "hello world"
letters = {c for c in words if c.isalpha()}
print(letters)



