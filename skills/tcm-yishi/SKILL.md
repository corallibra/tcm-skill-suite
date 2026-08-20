---
name: tcm-yishi
description: "基于 4 部医史古籍（中国医籍考、医说、续医说、洗冤集录 等）构建的中医医史（医学史/医籍考证）技能。覆盖中医通史脉络、医家列传（张仲景/华佗/孙思邈/李时珍）、医籍考证与书目索引、专科与流派源流、医史史料与文物、近现代中医变迁、学术传承与研史方法。用于考据医家医籍、梳理学术源流、定位专科流派沿革。"
version: "1.0"
author: "Michael (Hermes user)"
license: "CC-BY-SA-4.0"
metadata:
  hermes:
    tags: [tcm, 医史, 医籍考, 流派]    related_skills: [tcm-nvke, tcm-erke, tcm-shanghan, tcm-wenbing, tcm-waike, tcm-jingui, tcm-zhenjiu, tcm-zhongyao, tcm-zabing, tcm-yanke, tcm-houke, tcm-shangke, tcm-neijing, tcm-yunqi, tcm-maixue, tcm-nanjiang, tcm-fangshu, tcm-yangsheng, tcm-yishi, tcm-zonghe, tcm-menghe, tcm-wenbingxuepai, tcm-shanghanxuepai, tcm-neikezabing, tcm-zongheyian]
---

# 中医医史（医学史）技能

**来源**：4 部医史古籍合集（约 0.9M 字）｜**Generated**：2026-08-19（经《中国中医古籍总目》整理合并入 tcm-yishi）

## How to Use
- 无参数 → 加载医史通史脉络与研史方法
- 带医家/医籍名（如「张仲景」「本草纲目」）→ 定位列传/考证
- 带章节号（ch03）→ 读医籍书目

## Core Idea
医史是「知源流、明得失」之学：通过医家列传、医籍考据、书目索引还原学术传承与专科流派演变。本技能聚焦**考据与源流**，不替代临床辨证（临床见各专科技能）。

## 医史总纲
1. **源流有序**：从上古医巫不分→医经确立→伤寒金匮→金元四家→明清温补温病→中西汇通，脉络清晰
2. **医家为骨**：张仲景（伤寒）、华佗（外科/麻沸散）、孙思邈（千金/大医精诚）、李时珍（本草纲目）为里程碑
3. **医籍为证**：书目索引（如《中国医籍考》）是考据 doorway
4. **流派分合**：伤寒/温病、河间/易水、温补/滋阴，理解争鸣方知学说边界

## Chapter Index
| # | 标题 | 关键框架 |
|---|------|---------|
| [ch01](chapters/ch01-tongshi.md) | 通史脉络 | 分期/里程碑 |
| [ch02](chapters/ch02-liezhuan.md) | 医家列传 | 仲景/华佗/思邈/时珍 |
| [ch03](chapters/ch03-yiji.md) | 医籍考证与书目 | 考据/索引 |
| [ch04](chapters/ch04-liupai.md) | 专科与流派 | 伤寒/温病/金元 |
| [ch05](chapters/ch05-shiliao.md) | 史料与文物 | 文物/法医 |
| [ch06](chapters/ch06-jindai.md) | 近现代中医 | 汇通/教育 |
| [ch07](chapters/ch07-chuancheng.md) | 学术传承 | 师承/世医 |
| [ch08](chapters/ch08-yanfa.md) | 研史方法 | 考据/互证 |

## Topic Index
- 张仲景 → ch02
- 华佗 → ch02
- 孙思邈 → ch02
- 李时珍 → ch02
- 医籍考 → ch03
- 金元四家 → ch04
- 伤寒温病之争 → ch04
- 中西汇通 → ch6

## 范围与限制
- 史事原样考据，不臆断
- 与 tcm-neijing/tcm-shanghan/tcm-wenbing 源流互参
- 源文件受保护：只移动/转码，不删不改
- 医史为文献学，临床决策须依各专科技能
