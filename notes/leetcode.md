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

## 88 合并两个有序数组（简单）｜2026-12-12｜参考题解
思路：三指针从后往前；循环条件只写 while p2 >= 0，p1 >= 0 放进 if 里短路
踩坑：nums1 只有前 m 个有效，p 要初始化成 m+n-1（少写 -1 直接 IndexError）
收获：从后往前不会覆盖未读数据；nums1 剩下的元素已在正确位置，不用搬
第一次在 Linux 里提交

## 26 删除有序数组中的重复项 / 283 移动零 / 121 买卖股票｜2026-12-13｜已 AC
共同套路：一遍扫描，只保留"到目前为止最有用的一件事"
26：slow 指向已确认的最后一个，不同才写入，fast 每轮必走
283：slow 是写指针，非零才写，最后补零
121：min_price 记最低点，先算利润再更新（或 elif 跳过，因为创新低时利润必负）
踩坑：283 方法名 moveZeroes 少个 e → AttributeError；26 的 if/elif 是冗余的否定

## 141 环形链表（简单）｜2026-12-15｜已 AC
思路：① 集合记录走过的节点，重复即环（O(n) 空间）
      ② 快慢指针，相遇即环（O(1) 空间，面试标准）
踩坑：必须比较节点对象（cur in seen / slow is fast），不能比值
      ListNode 没有 __eq__ 才能进 set；定义了 __eq__ 不定义 __hash__ 会 unhashable
收获：追及问题——相对速度 1，必追上；while fast and fast.next 的短路保护
两版：集合法 O(n) 空间；快慢指针 O(1) 空间（面试标准）
细节：比较节点用 is；while fast and fast.next 顺序不能反

## 21 / 83 / 234 链表三连｜2026-12-16｜已 AC
21：dummy 哨兵 + tail；剩下一截 tail.next = list1 or list2
83：重复时 cur 不前进；while cur and cur.next
234：数组法 O(n) 空间；进阶 = 快慢指针找中点 + 反转后半 + 比较（O(1) 空间）