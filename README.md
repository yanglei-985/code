# freeCodeCamp 编程带练

一个中文 Agent Skill，供学习者从真实课程出发，做出一个小项目、解释关键步骤，再用新的输入检查自己是否掌握。按 [Nuwa 的主题方法](https://github.com/alchaincyf/nuwa-skill)整理，综合多位讲师的思路。独立制作，非 freeCodeCamp 官方发布。

[打开 SKILL.md](.agents/skills/freecodecamp-framework/SKILL.md) · [16 条学习路线](.agents/skills/freecodecamp-framework/references/routes.md) · [27 个案例](.agents/skills/freecodecamp-framework/references/casebook.md) · [全部课程索引](.agents/skills/freecodecamp-framework/references/catalog.md) · [验证报告](.agents/skills/freecodecamp-framework/FIDELITY.md)

## 可以这样用

把整个 [freecodecamp-framework 目录](.agents/skills/freecodecamp-framework)交给能够读取该目录的 Agent。也可以直接在 GitHub 上查阅学习路线和案例。

> 用 $freecodecamp-framework 带我排错。我的待办列表刷新后就消失了。先给我一个能判断原因的实验，先别改代码。

带练从一条“买茶”开始。新增之后看存储键，刷新后再看一次。如果键从未出现，先查保存动作。如果键曾经有值，刷新后变空，查启动覆盖。如果值一直在，查读回与渲染。修完后删除“买茶”再刷新，确认旧记录没有复活。

> 我会一点 Python，想用表格做第一个数据分析项目。帮我挑一门主课和一段补充材料，最后给我一个新数据集上的验收题。

> 跟着视频做时能写，合上就不会了。选一个有环的图，让我先预测每一轮队列，再帮我找出推演错的第一步。

## 覆盖到什么程度

2026-12-26 UTC 读取 [频道视频页](https://www.youtube.com/@freecodecamp/videos)。共 **1,746** 个独立视频，分为 15 个主题。实际获得 **1,161 条字幕文本和 100 条文字片段**，合计 1,261 条，覆盖 72.2%。其余条目只用于说明目录范围。

| 证据 | 条数 | 使用范围 |
| --- | ---: | --- |
| 字幕 | 1,161 | 检索主题，抽查具体教学动作，不保证逐字完整 |
| 片段 | 100 | 只支持已读取的段落 |
| 简介或章节 | 451 | 选课导航 |
| 仅标题 | 16 | 标题和原片定位 |
| 范围外 | 18 | 保留片目，排除在教学与默认检索之外 |

完整分类见[课程地图](.agents/skills/freecodecamp-framework/references/catalog.md)。字幕读取受访问限制，未做到逐片全文覆盖。这里保存原创教学内容、练习和来源索引。没有整段转载课程、保存视频、设置自动任务或要求 API 密钥。

## 从索引查课

在能够读取仓库的环境里，可用下面的命令查询，无需第三方依赖。也可在 GitHub 直接浏览分类表。

```sh
python -B -X utf8 .agents/skills/freecodecamp-framework/scripts/find.py "binary search" --limit 3
python -B -X utf8 .agents/skills/freecodecamp-framework/scripts/find.py 测试 --max-minutes 60
```

[资料来源与使用边界](.agents/skills/freecodecamp-framework/references/sources.md) · [课堂术语表](.agents/skills/freecodecamp-framework/references/voice.md)
