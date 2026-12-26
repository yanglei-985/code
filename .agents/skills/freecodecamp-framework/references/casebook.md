# 27 个可以动手验证的案例

每张卡片先给出能从教学文字追溯的观察，随后给出本技能设计的练习和判定条件。练习中的数值、情境、反例与预期结果均为教学设计。英文定位词用于回查转写，未必等于代码拼写。片段的证据限于已读部分。

## C01 · 待办事项一刷新就消失

项目把列表转换成 JSON 字符串，再交给浏览器本地存储（localStorage）。只有屏幕上的那一行还在，不能证明列表能跨刷新保存。

**动手试**　加一条“买茶”，在存储里找到对应键，刷新两次。若存储中有值而画面为空，检查初始化读回和渲染。若存储也空了，追查第一次写入或启动时的空数组覆盖。

**怎么判**　删掉“买茶”再刷新，不能复活。多设备同步需要另定存储方案。

出处 [Web App Tutorial - JavaScript, Mobile First, Accessibility, Persistent Data, Sass](https://www.youtube.com/watch?v=y51Cv4wnsPw) · 课程字幕 · local storage

## C02 · 计数为什么比列表慢一步

React 课程讨论了派生状态（derived state）出现多个事实来源的风险，笔记项目另演示了浏览器存储。两个问题分开处理。

**动手试**　给三条记录，只保留两条可见。让学习者决定徽标是总数还是可见数，再从对应数组计算。别给可计算的数另存一份同步副本。

**怎么判**　新增一条被过滤掉的记录。总数增加，可见数不变。若需要的是历史快照，另存当时值有意义。

出处 [React Course - Beginner's Tutorial for React JavaScript Library (2022)](https://www.youtube.com/watch?v=bMknfKXIFA8) · 课程字幕 · derived state

## C03 · 从没有行为的按钮开始

讲师先展示已经存在的按钮，再要求学习者让一次点击往数组里加入一项。这里能隔开“看懂页面”和“知道状态怎么改”。

**动手试**　给初始数组 [A,B]，让学习者写出连续两次点击的预期长度。若每次都得到 3，检查是否每次基于同一个旧值构造数组。

**怎么判**　把任务改成删除第二条同名记录。验收按标识删除，第一条仍在。

出处 [React Course - Beginner's Tutorial for React JavaScript Library (2022)](https://www.youtube.com/watch?v=bMknfKXIFA8) · 课程字幕 · challenge for you

## C04 · 网格在窄屏挤成一团

CSS Grid 的演示把固定六列改为让容器宽度决定列数，字幕中 auto-fit 和 minmax 被分成了几个词。

**动手试**　给卡片一个可解释的最小宽度，试 repeat(auto-fit, minmax(min(100%, 14rem), 1fr))。把窗口拖过临界宽度，预测折行点。

**怎么判**　用三张卡和一张卡分别试。检查小屏无横向滚动，并留意空轨道与剩余空间。

出处 [CSS Grid Course](https://www.youtube.com/watch?v=t6CBKf8K_Ac) · 课程字幕 · auto fit

## C05 · 每次减半为什么仍然耗内存

课程把递归查找用到的子列表内存逐层列出。比较次数和复制的元素数是两种开销。

**动手试**　拿 16 个有序数，分别画出传入新切片和只传左右端点时仍需保留的对象。前者下一层可能复制 8 个，再复制 4 个。

**怎么判**　打印每轮区间长度，另记分配的元素数。输入翻倍时，解释哪一项像对数，哪一项可能接近线性。区分语言的切片语义。

出处 [Algorithms and Data Structures Tutorial - Full Course for Beginners](https://www.youtube.com/watch?v=8hly31xKli0) · 课程字幕 · recursive

## C06 · 反向链接时找不回剩下的节点

链表课在第一步让头节点的下一跳指向空，旧头成为尾。原来的下一跳必须在改写前留住。

**动手试**　在 A→B→C 上手填 prev、cur、next 三列。第一轮执行完应得到 A→空，手里还持有 B→C。

**怎么判**　空链、单节点、三节点都要测。新头遍历到的标识集合保持不变，最后能停下。

出处 [Linked Lists for Technical Interviews - Full Course](https://www.youtube.com/watch?v=Hj_rA0dhr2I) · 课程字幕 · previous

## C07 · 图里有环，还想找最短路

图算法课分别处理访问标记和最短路径。深度优先首次找到目标，路程未必最短。

**动手试**　画 A→B→C→D、A→D、C→A。用队列记录出队次序，入队时登记已访问。手算第一次到 D 的边数。

**怎么判**　答案是 1 条边。删去直达边后变为 3。若每条边费用不同，按层数得出的结论不再保证最低费用。

出处 [Graph Algorithms for Technical Interviews - Full Course](https://www.youtube.com/watch?v=tWVWeAqZ0WU) · 课程字幕 · shortest path

## C08 · 闭包记住了哪一次调用

函数课从嵌套函数和作用域谈到闭包（closure）。关键是函数保留了对创建时词法环境的访问。

**动手试**　写一个返回递增函数的工厂，分别创建 a 和 b。预测 a()、a()、b() 的结果。若结果是 1、2、3，定位两个函数共享了哪个变量。

**怎么判**　预期为 1、2、1。把变量移到工厂外再预测一次，解释差异。

出处 [JavaScript Functions Crash Course](https://www.youtube.com/watch?v=j1laALb8OVM) · 课程字幕 · closure

## C09 · 联表以后员工不见了

讲师把员工表与分支机构表连接，内连接只出现担任经理的员工，改成左连接后保留全部左表员工。

**动手试**　左表放两位员工，右表只有第一位对应的机构。先写预期行数，再比较 INNER JOIN 与 LEFT JOIN。

**怎么判**　分别应为 1 和 2 行。给同一员工增加一个匹配项，左连接会出现 3 行。保留左侧记录不保证左侧每人只出现一次。

出处 [SQL Tutorial - Full Database Course for Beginners](https://www.youtube.com/watch?v=HXV3zeQKqGY) · 课程字幕 · left join

## C10 · 重复行可能代表两笔交易

课程查看 duplicated 的默认行为，重复组中第一次出现的记录与后续记录被区别处理。

**动手试**　同一用户同一金额做两笔不同订单，再复制第二笔。分别用用户、金额以及订单号判重，比较被标记的行。

**怎么判**　唯一订单应为 2 笔。记录处理前后行数及总金额。若无业务主键，先保留争议样本。

出处 [Data Analysis with Python - Full Course for Beginners (Numpy, Pandas, Matplotlib, Seaborn)](https://www.youtube.com/watch?v=r-uOLxNrNk8) · 课程字幕 · duplicate

## C11 · 训练时补样，考试时也补吗

机器学习课把过采样（oversampling）设为可切换选项，构造验证集和测试集时关闭。

**动手试**　先留出评估数据，再在训练部分补样。记录三组类别比例，查看同一实体是否同时出现在训练和评估中。预处理参数也要从训练数据拟合。

**怎么判**　在原始分布上报告混淆矩阵。若只在平衡样本上变好，说明还缺真实场景验证。

出处 [Machine Learning for Everybody – Full Course](https://www.youtube.com/watch?v=i_LwzRVP7bg) · 课程字幕 · oversampl

## C12 · 图表的坐标为什么上下倒了

D3 课区分数据范围（domain）和屏幕范围（range），数值与类别用不同的映射方式。

**动手试**　用高度 200 的绘图区，把数值 0 到 100 映到像素 200 到 0。先手算 25 应该画在哪，再调图形代码。

**怎么判**　预期 y 为 150。把高度改到 400，预期变为 300。类别轴不能直接套连续数值刻度。

出处 [Data Visualization with D3 – Full Course for Beginners](https://www.youtube.com/watch?v=xkBheRZTkaw) · 课程字幕 · domain

## C13 · 请求完成也可能找不到记录

课程用有效与无效 ID 对照，分别观察 200 和 404。请求完成后还要读响应的状态。

**动手试**　用模拟响应分别返回 200、404、无网络。分三次记录是否拿到 Response、status 是多少、正文能否解析。

**怎么判**　界面区分无记录、离线和成功。不要把所有失败都显示成空列表。

出处 [Full HTTP Networking Course – Fetch and REST APIs in JavaScript](https://www.youtube.com/watch?v=2JYT5f2isg4) · 课程字幕 · 404

## C14 · 把目测 200 改成能失败的测试

Postman 演示从手工查看状态与正文转向自动检查。只看传输状态会漏掉业务失败。

**动手试**　给两个同为 200 的模拟响应。其中一个含 status=ok，另一个含 status=error。写出独立的状态码断言与业务字段断言。

**怎么判**　第二个响应只能通过第一条断言。把断言临时写错一次，确保测试确实执行了。

出处 [Postman Beginner's Course - API Testing](https://www.youtube.com/watch?v=VywxIQ2ZXw4) · 课程字幕 · status code

## C15 · 联系人创建失败时留下了什么

JUnit 课主动给添加联系人方法传入无效输入，走到校验失败的分支。

**动手试**　先记集合长度，再提交缺一项必填值的联系人。验证错误种类及集合是否改变。最后提交有效联系人。

**怎么判**　无效输入后长度保持原值，合法输入后恰好增加 1。异常不能掩盖部分写入。

出处 [Java Testing - JUnit 5 Crash Course](https://www.youtube.com/watch?v=flpmSXVTqBI) · 课程字幕 · failing

## C16 · 能打印答案却无法断言

CS50 Python 用负数的平方做断言，并讨论了返回值（return value）与副作用（side effect）。

**动手试**　让 square(-2) 只打印 4，预测调用者拿到什么。再让函数返回 4，把打印移到调用处。

**怎么判**　分别断言负数、零、正数。只看终端两次都可能显示 4，返回值能暴露差别。

出处 [Harvard CS50’s Introduction to Programming with Python – Full University Course](https://www.youtube.com/watch?v=nLRL_NcnK-4) · 课程字幕 · assert

## C17 · 文件已改，提交内容却不是最新版

Git 课在修改 README 后先看 git status，再进入暂存操作。把工作区与下一次准备提交的内容分两列。

**动手试**　纸上推演 A 改成 B，暂存 B，再把工作区改成 C。分别预测 git diff 和 git diff --cached 的比较对象。

**怎么判**　前者对照 B 与 C，后者对照 A 与 B。教学时不用在真实仓库提交或重置任何内容。

出处 [Git and GitHub for Beginners - Crash Course](https://www.youtube.com/watch?v=RGOj5yH7evk) · 课程字幕 · git status

## C18 · 应用重建后数据去了哪里

Docker 演示创建卷，再把它挂到容器内的目录。需要保留的数据必须写到挂载点对应的路径。

**动手试**　画出容器可写层、挂载目录和卷的对应关系。给两条模拟写入路径，只让其中一条落在挂载目录下。

**怎么判**　用示意图推演换容器、复用原卷后的读取结果。提醒学习者仅重启原容器不足以验证重建行为，不要操作真实数据卷。

出处 [Docker Tutorial for Beginners - A Full DevOps Course on How to Run Applications in Containers](https://www.youtube.com/watch?v=fqMOX6JJhGo) · 课程字幕 · volume

## C19 · 屏幕阅读器先读出了清空按钮

待办项目讨论键盘进入列表区域时，读屏软件需要先给出列表语境，避免只听到删除一类操作。

**动手试**　不看画面，用键盘从新增输入框进入列表。记下焦点次序、可访问名称与读出的上下文。

**怎么判**　检查是否能知道当前位于哪组任务、操作针对哪一项。真实验收需用目标读屏软件，不能只看 DOM。

出处 [Web App Tutorial - JavaScript, Mobile First, Accessibility, Persistent Data, Sass](https://www.youtube.com/watch?v=y51Cv4wnsPw) · 课程字幕 · screen reader

## C20 · 日志里只有最后一个错误值

调试演示利用断点查看当前作用域与变量值，再继续到下一处断点。

**动手试**　把价格计算拆成读入、转换、相乘三步。输入字符串 12 和 3，先预测每步的值和类型，再比较第一次偏差。

**怎么判**　输入空字符串，先确定是否允许空值。若业务要求必填，不能让自动转换得到的零掩盖缺失。

出处 [Debugging JavaScript - Are you doing it wrong?](https://www.youtube.com/watch?v=ABlaMXkUwzY) · 课程字幕 · breakpoint

## C21 · 熟练演示掩盖了多少次失败

Beau Carnes 在访谈中讲到项目要有吸引力，还谈到剪辑会去掉自己的错误。视频的流畅程度并不能衡量学习者正常的排错速度。

**动手试**　选一件即使不用新框架也想做的东西，比如课表。只展示一次添加课程。留下一个时间冲突，让学习者记录预期、实际值、成因与修复。

**怎么判**　关掉视频，换一组冲突时间。能解释相邻时段能否首尾相接，才算有独立判断。

出处 [Beau Carnes: Running the Largest Tutorial Channel – freeCodeCamp.org Podcast #108](https://www.youtube.com/watch?v=DNPF0oPcMDs) · [片段对照](https://lilys.ai/en/notes/91942) · 32:09 / 34:07

## C22 · 拿到 AI 解释后，怎么证明自己会了

Jessica Rose 的访谈谈到直接获得答案会减少自己练习的机会，流畅的赞同也可能造成误判。

**动手试**　先让学习者对一个输入写出预测和理由，再让工具提供一个可能推翻预测的反例。最后让学习者亲自解释差异。

**怎么判**　把同一规则换一个场景，先独立交出能失败的测试。赶着交付的任务可以直接给方案，另标检查点。

出处 [How to friction-max your learning with software engineer Jessica Rose (Podcast #216)](https://www.youtube.com/watch?v=pxMUG3gcoik) · [访谈实录](https://copyyoutubetranscript.com/transcript/pxMUG3gcoik/) · 38:55–39:26

## C23 · 备考笔记怎样变成作品

Hiroko Nishimura 描述了围绕考试范围写 AWS Newbies，并用 EC2 搭建 WordPress，连如何关停实例都需要另外学。

**动手试**　把一个考点写给初学者读，再画一个从创建到停止的资源生命周期。用模拟环境练习，不实际购买资源。

**怎么判**　能说清停止与删除的差别，列出仍需检查的资源。当前费用只能查服务商现行说明。

出处 [Special Ed Teacher turned Sysadmin and AWS Hero Hiroko Nishimura (Podcast #138)](https://www.youtube.com/watch?v=vgdhty5gTmA) · [片段对照](https://lilys.ai/en/notes/91792) · 01:06:09

## C24 · 副本在运行，集群外为何访问不了

Kubernetes 课程展示 Deployment 副本数和 ClusterIP 服务。副本数量与可访问范围是两个不同问题。

**动手试**　先画调用者、Service、目标 Pod 三个位置。在练习图上标记请求起点、选择标签和目标端口。

**怎么判**　区分无可用后端、端口不匹配、调用者位于集群外三类情况。不要把公开服务当作默认调试办法。

出处 [Kubernetes Course - Full Beginners Tutorial (Containerize Your Apps!)](https://www.youtube.com/watch?v=d6WC5n9G_sM) · 课程字幕 · cluster ip

## C25 · 语义相关不等于符合偏好

图书推荐系统在按描述寻找相近书籍之外，演示了类别和情绪选择。搜索命中和用户最后看到的次序可以分开检查。

**动手试**　设三本书，A 和 B 都涉及旅行，但只有 B 语调轻松。先关掉情绪条件看候选，再打开它比较次序。

**怎么判**　若 B 从未进入候选，先查检索。若 B 在候选却排得很后，检查排序。不要用最后一个回答猜整个流程。

出处 [LLM Course – Build a Semantic Book Recommender (Python, OpenAI, LangChain, Gradio)](https://www.youtube.com/watch?v=Q7mS1VHm3Yw) · [片段对照](https://lilys.ai/en/notes/llm-full-course-20260108/llm-semantic-book-recommender-course) · 02:10:22–02:11:18

## C26 · 给智能体一个停下来的条件

课程片段给循环设置了最大迭代次数 20。这是教程里的示例值，资源上限要结合自己的任务决定。

**动手试**　设计无外部副作用的假工具，每次都返回同一个结果。把练习的上限设为三次，另加连续无进展的判断。

**怎么判**　达到限制时返回已完成的部分、未完成的原因和调用次数。再用一个第二次能解出的样本检查有没有过早退出。

出处 [Guide to Agentic AI – Build a Python Coding Agent with Gemini](https://www.youtube.com/watch?v=YtHdaXuOAks) · [片段对照](https://lilys.ai/en/notes/gemini/agentic-ai-python-coding-gemini) · 02:01:13

## C27 · 检索增强生成也要考资料没有的事

LangGraph 课尾先用文档能回答的问题检查检索效果，再换一个文档没有的信息，观察回答是否承认缺少资料。

**动手试**　只给一条校园图书馆开放时间。先问几点关闭，再问停车费。把检索命中的原文、模型答复和证据是否足够并排列出。

**怎么判**　第一问能指向开放时间，第二问说明资料没有覆盖收费。补充一份停车公告后再问，避免模型永远拒答也能过关。

出处 [LangGraph Complete Course for Beginners – Complex AI Agents with Python](https://www.youtube.com/watch?v=jGg_1h0qzaM) · [片段对照](https://sozai.app/transcript/langgraph-complete-course-beginners-python/) · 尾段文档问答
