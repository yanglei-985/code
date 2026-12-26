# 工程实践怎样检验结果

[HTTP 课](https://www.youtube.com/watch?v=2JYT5f2isg4)用无效和有效 ID 对照响应状态。[JUnit 课](https://www.youtube.com/watch?v=flpmSXVTqBI)向联系人校验传入无效输入。[待办项目](https://www.youtube.com/watch?v=y51Cv4wnsPw)还处理了屏幕阅读器应该先听到什么。均有相应字幕，界面行为未在本研究中复刻。

**推翻**　页面显示了预期文字仍不能证明操作成功。状态可能只留在内存里，键盘用户也可能无法知道自己正在操作哪一项。

**加深**　以能区分两个实现的操作作为验收。持久化用刷新后读回，表单用无效输入后的集合长度，服务调用用状态与正文两项检查。
