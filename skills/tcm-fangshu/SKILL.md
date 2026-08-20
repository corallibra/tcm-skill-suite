---
name: tcm-fangshu
description: "基于 80 部方剂学古籍（五十二病方、千金翼方、外台秘要、太平圣惠方、圣济总录、和剂局方、普济方、医方集解、汤头歌诀、验方新编、理瀹骈文、串雅内外编、医方考、宣明论方、医垒元戎、证治要诀及类方 等）构建的中医方剂学（方剂汇编）技能。覆盖方剂源流分类、君臣佐使七情配伍、丸散膏丹酒露剂型、古制剂量与煎服法、解表和解补益理血及妇儿外科方。用于按病证/治法检索成方、理解组方机理、把握剂量比例与煎服宜忌。"
version: "1.0"
author: "Michael (Hermes user)"
license: "CC-BY-SA-4.0"
metadata:
  hermes:
    tags: [tcm, 方剂学, 方剂, 成方]    related_skills: [tcm-nvke, tcm-erke, tcm-shanghan, tcm-wenbing, tcm-waike, tcm-jingui, tcm-zhenjiu, tcm-zhongyao, tcm-zabing, tcm-yanke, tcm-houke, tcm-shangke, tcm-neijing, tcm-yunqi, tcm-maixue, tcm-nanjiang, tcm-fangshu, tcm-yangsheng, tcm-yishi, tcm-zonghe, tcm-menghe, tcm-wenbingxuepai, tcm-shanghanxuepai, tcm-neikezabing, tcm-zongheyian]
---

# 中医方剂学（方剂汇编）技能

**来源**：80 部方剂学古籍合集（约 20.0M 字）｜**Generated**：2026-08-19（经《中国中医古籍总目》整理合并入 tcm-fangshu）

## How to Use
- 无参数 → 加载方剂总论与组方范式
- 带病证/治法（如「泄泻」「补气」「引经」）→ 定位对应章节与成方
- 带章节号（如 ch04）→ 读取该章
- 方剂剂量须原样古制，比例即辨证信息

## Core Idea
方书是中医「理-法-方-药」链条的终端载体：以法统方、以方统药。本技能聚焦于**成方的结构（君臣佐使/七情）、剂型（丸散膏丹）、剂量比例与煎服法**，而非单味药性（见 tcm-zhongyao）或临床辨治（见各临床科）。

## 方剂总纲
1. **方从法出**：治法（汗吐下和温清消补）决定组方方向
2. **君臣佐使**：主病者为君，佐君者为臣，应臣者为佐使
3. **七情配伍**：单行、相须、相使、相畏、相杀、相恶、相反
4. **剂型随病**：汤者荡也（速效）、丸者缓也（久服）、散者散也、膏者润也、丹者灵也、酒者通也、露者清也
5. **剂量比例即辨证**：方内各药用量之比传递病机轻重（如六味地黄丸三补三泻之比、桂枝汤桂芍等量之调营卫）

## Chapter Index
| # | 标题 | 关键框架 |
|---|------|---------|
| [ch01](chapters/ch01-zonglun.md) | 方剂源流与分类 | 七方十剂/经方时方 |
| [ch02](chapters/ch02-zujfang.md) | 组方原则 | 君臣佐使/七情 |
| [ch03](chapters/ch03-jixing.md) | 剂型 | 丸散膏丹酒露 |
| [ch04](chapters/ch04-jiliang.md) | 剂量与煎服法 | 古制剂量原样 |
| [ch05](chapters/ch05-biaojie.md) | 解表与和解方 | 汗和二法 |
| [ch06](chapters/ch06-buyi.md) | 补益与理血方 | 补法/理血 |
| [ch07](chapters/ch07-keke.md) | 妇儿外科方 | 专科成方 |
| [ch08](chapters/ch08-xinfa.md) | 用药心法与禁忌 | 方禁/加减 |

## Topic Index
- 君臣佐使 → ch02
- 七情配伍 → ch02
- 丸散膏丹 → ch03
- 古制剂量 → ch04
- 引经报使 → ch02, ch08
- 汤头歌括 → ch01, ch08
- 验方单方 → ch07, ch08
- 十八反十九畏 → ch02

## 范围与限制
- 方剂剂量原样保留古制（两/钱/分/铢/升/合/枚/个/片/字/各等分），严禁换算为克/毫克，比例即信息
- 仅录语料真实存在的成方，不虚构后世名方
- 源文件受保护：只移动/转码，不删不改原内容
- 方书与临床各科、中药学互相参引；急危重症须结合现代急救
