---
name: tcm-neikezabing
description: "基于 21 部内科杂病类医家医案古籍（张聿青医案、王旭高临证医案、程杏轩医案、孙文垣医案、何澹安医案、姚贞白医案、李翰卿、曹仁伯医案论、邵兰荪医案、仿寓意草、旧德堂医案、醉花窗医案、医学经验录·医案、戴丽三医疗经验选、三十年临证经验集、中医临证经验与方法、名师垂教、奇症汇 等）构建的内科杂病（医家医案视角）技能。覆盖内科杂病辨证（咳嗽/痰喘/脾胃/肝气/虚劳/中风/眩晕/痹/疟痢/心悸/不寐/肿胀/消渴）、气血阴阳虚损调治、脏腑辨证与临证心法。用于内科杂病医案检索、病证辨证借鉴与经验方参考。"
version: "1.0"
author: "Michael (Hermes user)"
license: "CC-BY-SA-4.0"
metadata:
  hermes:
    tags: [tcm, 内科杂病, 医案, 脏腑辨证]
    related_skills: [tcm-nvke, tcm-erke, tcm-shanghan, tcm-wenbing, tcm-waike, tcm-jingui, tcm-zhenjiu, tcm-zhongyao, tcm-zabing, tcm-yanke, tcm-houke, tcm-shangke, tcm-neijing, tcm-yunqi, tcm-maixue, tcm-nanjiang, tcm-fangshu, tcm-yangsheng, tcm-yishi, tcm-zonghe, tcm-menghe, tcm-wenbingxuepai, tcm-shanghanxuepai, tcm-neikezabing, tcm-zongheyian]
---

# 内科杂病类（医家医案视角）技能

**来源**：21 部内科杂病类医家医案古籍合集（约 2.24M 字）｜**Generated**：2026-08-20（据医家类剩余书籍提取归并）

## How to Use
- 无参数 → 加载内科杂病辨证总纲
- 带病证（如「咳嗽」「痰喘」「脾胃」「虚劳」「中风」「眩晕」「痹」）→ 定位对应章节与医案
- 带医家（如「张聿青」「王旭高」「程杏轩」）→ 定位医家医案
- 带章节号（ch02~ch08）→ 读取该章

## Core Idea
内科杂病以脏腑气血辨证为纲、以病证为目。本技能取自**医家类所存内科杂病医家医案**（张聿青/王旭高/程杏轩/孙文垣/何澹安/姚贞白等），聚焦**病证辨证与临证实践**：肺系（咳嗽痰喘）、脾胃（胃脘/泄泻/肿胀）、肝系（肝气/眩晕/中风）、心系（心悸/不寐）、虚损（虚劳/气血阴阳）、杂病（痹/疟/痢/消渴/奇症）。理论框架见 tcm-zabing（杂病临床技能）与 tcm-neijing，本技能以医案为证、以案释法。

## 病证总纲
1. **肺系**：咳嗽、痰喘——宣肃肺气、化痰平喘
2. **脾胃**：胃脘痛、泄泻、肿胀——健脾和胃、升清降浊
3. **肝系**：肝气郁结、眩晕、中风——疏肝理气、平肝息风
4. **心系**：心悸、不寐——养心安神、调气血
5. **虚损**：虚劳、血证——补益气血阴阳
6. **杂病**：痹证、疟痢、消渴、奇症——辨病辨证结合

## Chapter Index
| # | 标题 | 关键框架 |
|---|------|---------|
| [ch01](chapters/ch01-zonglun.md) | 内科杂病总纲 | 脏腑气血辨证 |
| [ch02](chapters/ch02-feixi.md) | 肺系病证 | 咳嗽/痰喘 |
| [ch03](chapters/ch03-piwei.md) | 脾胃病证 | 胃脘/泄泻/肿胀 |
| [ch04](chapters/ch04-ganxi.md) | 肝系病证 | 肝气/眩晕/中风 |
| [ch05](chapters/ch05-xinxi.md) | 心系病证 | 心悸/不寐 |
| [ch06](chapters/ch06-xusun.md) | 虚损调治 | 虚劳/血证/气血阴阳 |
| [ch07](chapters/ch07-zabing.md) | 杂病举要 | 痹/疟/痢/消渴/奇症 |
| [ch08](chapters/ch08-xinfa.md) | 临证心法 | 辨证要点/经验方 |

## Topic Index
- 咳嗽/痰喘 → ch02
- 胃脘/泄泻/肿胀 → ch03
- 肝气/眩晕/中风 → ch04
- 心悸/不寐 → ch05
- 虚劳/血证 → ch06
- 痹/疟/痢/消渴 → ch07
- 张聿青/王旭高/程杏轩 → ch01, ch08
- 经验方 → ch08

## 范围与限制
- 仅据医家类所存内科杂病医家医案古籍（21 部），为医案实践视角；临床辨证操作见 tcm-zabing
- 语料为医案实践，剂量古制原样保留，比例即信息
- 源文件受保护：只移动/转码，不删不改原内容
- 急危重症须中西医结合急救，技能仅供辨证参考
