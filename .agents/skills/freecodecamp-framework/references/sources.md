# 来源和取舍

以视频页出现的 1,746 个 ID 为分母。其他频道、同名课程以及只出现在外部档案中的条目不计入。每个 ID 只保留一个主要来源，表中数字按最终选用的版本统计。链接指向视频或原始资料页。

| 代码 | 来源 | 数量 | 能支持什么 |
| --- | --- | ---: | --- |
| Y | YouTube | 39 | [频道](https://www.youtube.com/@freecodecamp/videos)的英文字幕轨。含创作者字幕和自动字幕。 |
| K | Kaggle | 1107 | [nuhmanpk 公开数据](https://www.kaggle.com/datasets/nuhmanpk/all-programming-tutorial-from-free-code-camp)，另有[数据说明](https://huggingface.co/datasets/nuhmanpk/freecodecamp-transcripts)。读取 videoId 对应的非空文本，7 条因文字密度异常降为片段。 |
| F | ForgeCrawl | 12 | [ForgeCrawl 技术课程集](https://huggingface.co/datasets/ForgeCrawl/youtube-ai-dev-rag-corpus-dec-2026)。核对频道名与原片 ID。 |
| V | VortexKnight7 | 85 | [VortexKnight7](https://huggingface.co/datasets/VortexKnight7/YouTube_Transcript_Sum) 的 Transcript 列。多条接近相同长度上限，全按片段处理，未使用其 Summary。 |
| C | copyYoutubeTranscript | 7 | [访谈示例](https://copyyoutubetranscript.com/transcript/pxMUG3gcoik/)。依据公开时间轴回查。 |
| G | GetYouTubeTranscript | 3 | [CS50 课程示例](https://getyoutubetranscript.com/transcript/LfaMVlDaQ24/en)。依据公开时间轴回查。 |
| L | Lilys | 7 | [访谈示例](https://lilys.ai/en/notes/91942)。有时间标记的片段，按文字与时间去重。页面跳转可能影响重访。 |
| S | SozAI | 1 | [LangGraph 文字片段](https://sozai.app/transcript/langgraph-complete-course-beginners-python/)，仅使用已核对部分。 |
| R | Libsyn | 72 | [freeCodeCamp 播客订阅](https://freecodecamp.libsyn.com/rss)中的节目简介。核对集数和题名，重复编号按嘉宾和题名区分。 |
| D | YouTube 简介或章节 | 379 | 从检索结果中按相同视频 ID 读取可见的英文介绍或章节文字，仅作检索线索。 |
| T | 视频页标题 | 16 | 只核实标题、ID、时长，缺少可用正文和可核对的简介。 |
| X | 不提炼 | 18 | 仅保留片目。涉及攻击实操、密码破解或其他不适合直接转为操作指导的内容，未纳入教学提炼。该组按标题保守筛选。 |

## 怎么判断有多少资料

“字幕”表示取得可分析的字幕文本，通过基本长度筛查，不承诺每分钟完整、每个词准确。按视频时长，少于每秒 1 个或多于 4.8 个英文词的档案标为片段，有时间轴而最后一条早于全长的 93% 也标为片段。对存在明显长度上限和只读到部分段落的来源一律降级。这个筛查会把一些演示较多、讲话较少的课程也保守地列为片段。

两种正文合计 1261 条（72.2%）。大约 2,734 万个英文词是机器处理量，计入片段。分词与去重规则不同于专业语料计数。没有将简介、题名或章节当成字幕。没有从音频补做语音识别，也没有逐分钟观看频道。

## 如何从文字变成教学动作

1. 以视频 ID 去重，过滤缺失文本。多来源重复时优先保留可用文字较多的一份。自动字幕可能缺标点、有重复或混淆专名。
2. 以文字的前三分之一、中三分之一和后三分之一为单位，提取较高频的词与相邻词组，降低跨课程通用词的权重，保留能帮助定位的少量词。检索词是线索，技术结论不从词频直接推出。
3. 在有决定、有替代方案、可以复核结果的案例中，对照实际文字。留下触发条件、操作选择、失败现象、迁移练习和依据。检索词覆盖范围大于深读案例范围。
4. 使用 [Nuwa 主题分支](https://github.com/alchaincyf/nuwa-skill/blob/27dbc7188ce32847eb944c5e2971a63f996b7614/references/special-cases.md)的思路，区分多个教学方向和矛盾。对 3 节留出课程另做对照题。未训练或微调模型。

## 资料使用范围

这是独立教学整理，和 freeCodeCamp.org、课程讲师、各档案站点无隶属关系。原视频、字幕和课程内容归相应权利人。仓库只提供原创带练内容、极短引文、检索词与来源指针，不含完整逐字稿、媒体、第三方下载器或访问凭据。各站点可能更新、撤回或限制访问。
