---
name: tcm-shanghanxuepai
description: "基于 7 部伤寒流派医家医案古籍（范中林六经辨证医案、经方实验录、吴佩衡医案、李培生老中医经验集、余无言、寓意草、洄溪医案）构建的伤寒学派（中医学术流派·医家医案视角）技能。覆盖经方派与六经辨证临证实践（太阳/阳明/少阳/三阴、桂枝/麻黄/附子类经方）、火神扶阳治法、伤寒学家学术传承、方证对应心法与经方剂量原样古制。用于伤寒学派医家医案检索、六经辨证临证借鉴与经方应用参考。"
version: "1.0"
author: "Michael (Hermes user)"
license: "CC-BY-SA-4.0"
metadata:
  hermes:
    tags: [tcm, 伤寒学派, 流派, 六经辨证, 经方]    related_skills: [tcm-nvke, tcm-erke, tcm-shanghan, tcm-wenbing, tcm-waike, tcm-jingui, tcm-zhenjiu, tcm-zhongyao, tcm-zabing, tcm-yanke, tcm-houke, tcm-shangke, tcm-neijing, tcm-yunqi, tcm-maixue, tcm-nanjiang, tcm-fangshu, tcm-yangsheng, tcm-yishi, tcm-zonghe, tcm-menghe, tcm-wenbingxuepai, tcm-shanghanxuepai, tcm-neikezabing, tcm-zongheyian]
---

# 伤寒学派（中医流派·医家医案视角）技能

**来源**：7 部伤寒流派医家医案古籍合集（约 0.52M 字）｜**Generated**：2026-08-20（据伤寒学派源流，从医家类提取归并）

## How to Use
- 无参数 → 加载伤寒学派医家医案总纲
- 带医家（如「曹颖甫」「范中林」「吴佩衡」「徐灵胎」「喻嘉言」）→ 定位医家医案
- 带六经/汤证（如「太阳」「少阴」「桂枝汤」「麻黄汤」）→ 定位治案
- 带章节号（ch02~ch08）→ 读取该章

## Core Idea
伤寒学派以张仲景《伤寒论》为宗，本技能取自**医家类所存经方派/六经辨证医家医案**（经方实验录、范中林六经辨证医案、吴佩衡医案、李培生经验集、余无言、寓意草、洄溪医案），聚焦**临证实践**：六经辨证之应用、方证对应、经方（桂枝/麻黄/附子类）之活用、火神扶阳之法、伤寒学家之学术传承。理论框架见 tcm-shanghan（伤寒临床技能），本技能以医案为证、以案释法。

## 流派总纲（据医案语料）
1. **仲景为宗**：六经辨证、方证对应（有是证用是方）
2. **曹案示经**：经方实验录——经方活用与附子理中法
3. **范案六经**：范中林六经辨证医案——六经统病证
4. **吴案扶阳**：吴佩衡医案——火神派，附子温阳
5. **学术传承**：李培生伤寒学专家、余无言经方派、喻嘉言《尚论篇》、徐灵胎复古经方
6. **存津顾阳**：扶阳勿伤阴、顾护胃气

## Chapter Index
| # | 标题 | 关键框架 |
|---|------|---------|
| [ch01](chapters/ch01-zonglun.md) | 流派与医案总纲 | 仲景为宗/方证对应 |
| [ch02](chapters/ch02-caoan.md) | 曹颖甫经方案 | 经方实验录 |
| [ch03](chapters/ch03-fanan.md) | 范中林六经案 | 六经辨证 |
| [ch04](chapters/ch04-wuan.md) | 吴佩衡扶阳案 | 火神附子 |
| [ch05](chapters/ch05-liujing.md) | 六经治案举要 | 太阳/阳明/少阳/三阴 |
| [ch06](chapters/ch06-jingfang.md) | 经方活用案 | 桂枝/麻黄/附子类 |
| [ch07](chapters/ch07-xueshu.md) | 伤寒学术传承 | 李培生/余无言/喻嘉言/徐灵胎 |
| [ch08](chapters/ch08-xinfa.md) | 临证心法 | 方证对应/扶阳存津 |

## Topic Index
- 曹颖甫/经方实验录 → ch01, ch02
- 范中林/六经辨证 → ch01, ch03
- 吴佩衡/附子/火神 → ch01, ch04
- 太阳/桂枝/麻黄 → ch05, ch06
- 少阴/四逆/附子 → ch04, ch06
- 李培生/余无言/喻嘉言/徐灵胎 → ch07
- 方证对应 → ch01, ch08
- 扶阳存津 → ch08

## 范围与限制
- 仅据医家类所存伤寒流派医家医案古籍（7 部），不含伤寒理论著作（见 tcm-shanghan 临床技能）
- 语料为医案实践，经方剂量古制原样保留，比例即信息
- 源文件受保护：只移动/转码，不删不改原内容
- 急危重症须中西医结合急救，技能仅供辨证参考
