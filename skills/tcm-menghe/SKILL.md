---
name: tcm-menghe
description: "基于 26 部孟河医派古籍（葛洪肘后备急方、陶弘景名医别录、许叔微伤寒百证歌/普济本事方、王肯堂证治准绳六科/灵兰要览、胡慎柔慎柔五书、费伯雄医醇剩义/医方论/食鉴本草、马培之外科传薪集/马培之医案、丁甘仁医案/程门雪遗稿/章次公医案 等）构建的孟河医派（江苏常州地方中医流派）技能。覆盖源流（葛陶余绪→宋明儒医→晚清四家）、学术思想（和缓醇正、轻灵柔润、学有渊源师古不泥、寒温融合、内外皆精、汇通中西）、代表人物与门人传承、临证心法与医德。用于孟河医派文献检索、流派学术思想辨析与临证借鉴。"
version: "1.0"
author: "Michael (Hermes user)"
license: "CC-BY-SA-4.0"
metadata:
  hermes:
    tags: [tcm, 孟河医派, 流派, 费伯雄, 丁甘仁]    related_skills: [tcm-nvke, tcm-erke, tcm-shanghan, tcm-wenbing, tcm-waike, tcm-jingui, tcm-zhenjiu, tcm-zhongyao, tcm-zabing, tcm-yanke, tcm-houke, tcm-shangke, tcm-neijing, tcm-yunqi, tcm-maixue, tcm-nanjiang, tcm-fangshu, tcm-yangsheng, tcm-yishi, tcm-zonghe, tcm-menghe, tcm-wenbingxuepai, tcm-shanghanxuepai, tcm-neikezabing, tcm-zongheyian]
---

# 孟河医派（中医流派）技能

**来源**：26 部孟河医派古籍合集（约 4.9M 字）｜**Generated**：2026-08-19（据《孟河医派源流及学术思想探析》从医家类及误归古籍提取归并）

## How to Use
- 无参数 → 加载孟河医派源流与学术思想总纲
- 带人物（如「费伯雄」「丁甘仁」「王肯堂」）→ 定位代表医家与著作
- 带学术概念（如「和缓」「寒温融合」「轻灵柔润」）→ 定位对应章节
- 带章节号（ch02~ch08）→ 读取该章

## Core Idea
孟河医派是江苏常州（孟河镇）地方中医流派，被誉为「近代中医第一流派」。其学术以**和缓醇正、轻灵柔润**为纲，**学有渊源、师古不泥**，**寒温融合、不拘一格**，**内外皆精、治法全面**，**汇通中西、择善而从**。本技能聚焦**流派源流、学术思想、代表人物、临证心法**，与各科专技互补（见 tcm-shanghan/tcm-wenbing/tcm-waike 等）。

## 流派总纲
1. **源流有自**：葛洪医药余绪→陶弘景本草养生基石→宋许叔微→明王肯堂→晚清费马巢丁四家鼎盛
2. **和缓醇正**：用药平和、义理得当，纠偏归醇（费伯雄《医醇剩义》）
3. **轻灵柔润**：药味精简、量轻质润、顾护正气
4. **寒温融合**：丁甘仁合伤寒六经与温病卫气营血，经方时方并用
5. **内外皆精**：费以内科名世亦通七科，马培之内科成名外科尤绝
6. **汇通中西**：丁甘仁「择善而从，不分畛域」，创上海中医专门学校

## Chapter Index
| # | 标题 | 关键框架 |
|---|------|---------|
| [ch01](chapters/ch01-yuanliu.md) | 源流脉络 | 葛陶余绪/宋明儒医/晚清四家 |
| [ch02](chapters/ch02-daibiao.md) | 代表人物与著作 | 葛洪/许叔微/王肯堂/费/马/巢/丁/门人 |
| [ch03](chapters/ch03-hehuan.md) | 和缓醇正 | 纠偏归醇 |
| [ch04](chapters/ch04-qingling.md) | 轻灵柔润 | 顾护正气 |
| [ch05](chapters/ch05-hanwen.md) | 寒温融合 | 六经+卫气营血 |
| [ch06](chapters/ch06-neiwai.md) | 内外皆精 | 诸科兼擅 |
| [ch07](chapters/ch07-huitong.md) | 汇通中西 | 择善而从/兴学 |
| [ch08](chapters/ch08-xinfa.md) | 临证心法与医德 | 义在利先 |

## Topic Index
- 费伯雄/医醇剩义/医方论 → ch02, ch03
- 丁甘仁/寒温融合 → ch02, ch5
- 马培之/外科 → ch02, ch6
- 王肯堂/证治准绳 → ch02
- 许叔微/本事方 → ch02
- 葛洪/肘后备急方 → ch01, ch2
- 和缓醇正 → ch03
- 轻灵柔润 → ch04
- 内外皆精 → ch06
- 汇通中西 → ch07
- 医德 → ch08

## 范围与限制
- 仅据文章界定与语料真实存在的孟河医派著作，不臆扩旁支（张秉成/周慎斋/御纂方论等已剔除）
- 源文件受保护：只移动/转码，不删不改原内容
- 流派学术思想与各科专技互补；临证须结合具体病证辨证
- 剂量古制原样保留
