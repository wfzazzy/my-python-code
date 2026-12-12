## 217 存在重复元素（简单）｜2026-12-07｜已 AC
思路：用set集合计入遍历的数遇见重复的就True
踩坑：1）True/False首字母大写（如果不大写会被判定为普通变量）
    2）忘了 seen.add().集合一直空着
    3）return写在循环里，第一轮就返回了
收获：用“人肉执行表格”找逻辑
## 242 有效的字母异位词（简单）｜2026-12-08｜已 AC
思路：两个字典分别数字母次数，count1 == count2
关键语法：count[c] = count.get(c, 0) + 1
踩坑：第一版用 set → aab 和 abb 都成 {a,b}，判错
进阶：先 if len(s) != len(t): return False

## 349 两个数组的交集（简单）｜2026-12-08｜已 AC
思路：set(nums1) & set(nums2)，最外层 list() 转回
踩坑：写成 nums1 | nums2 → 列表没有 | ；而且 | 是并集，& 才是交集
收获：& | - ^ 四个符号；看 -> List[int] 类型注解

## 20 有效的括号（简单）｜2026-12-09｜已 AC
思路：左括号压栈；右括号先查空再 pop，与 pairs[c] 比对；扫完栈必须为空
关键语法：pairs = {')': '(', ...}；c in "([{"
踩坑：盯着屏幕半小时没思路，改成纸上演"欠账/还账"立刻就有了
收获：栈顶 = 最近打开还没关的那一个，所以栈天生管顺序

## 206 反转链表（简单）｜2026-12-10｜参考题解
思路：prev=None, cur=head；循环四步：nxt=cur.next → cur.next=prev → prev=cur → cur=nxt；返回 prev
踩坑：1) 把 self.head 当参数用，Solution 没有状态，参数 head 才是链表头
      2) if self.head = None → 语法错，判断要用 == 或 is
      3) return cur（循环结束时是 None），新的头是 prev
收获：三指针同时维护状态；四步顺序不能换——先存路，再掉头