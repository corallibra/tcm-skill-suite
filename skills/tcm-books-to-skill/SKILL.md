---
name: tcm-books-to-skill
description: "GBK 中医古籍批量转码后用 book-to-skill 构建中医专科诊断治疗技能。"
version: "1.2"
author: "Michael (Hermes user)"
license: "CC-BY-SA-4.0"
metadata:
  hermes:
    tags: [tcm, book-to-skill, gbk, corpus, skill-build]    related_skills: [tcm-nvke, tcm-erke, tcm-shanghan, tcm-wenbing, tcm-waike, tcm-jingui, tcm-zhenjiu, tcm-zhongyao, tcm-zabing, tcm-yanke, tcm-houke, tcm-shangke, tcm-neijing, tcm-yunqi, tcm-maixue, tcm-nanjiang, tcm-fangshu, tcm-yangsheng, tcm-yishi, tcm-zonghe, tcm-menghe, tcm-wenbingxuepai, tcm-shanghanxuepai, tcm-neikezabing, tcm-zongheyian]
---

# 中医古籍 → 专科技能构建流程（GBK 批转码 + book-to-skill）

## When to Use
- 用户给一批古籍 .txt（尤其 GBK 编码），想建成可复用的某专科诊断治疗技能（女科/儿科/伤寒/温病…）。
- 用 book-to-skill 处理中文古籍遇乱码、read_file 误报二进制、extract 出问号时，按本流程先做转码。
- 需要把「某中医专科技能构建流程」本身存为可复用 skill 时复用本流程。
- 每建一个专科，须在 `references/build-log.md` 追加一行分区记录（专科/子文件夹/文件数/排除项/日期），并把新专科名加入本 skill 与同批技能的 `related_skills`，形成闭环互引（见步骤 5b）。

> 结论先行：本流程 = 识别目标域文件 → 归集子文件夹（不改源）→ **GBK 批量转 UTF-8** → book-to-skill 提取 → 关键词扫描定章 → 按临床分科写技能 → 安全扫描。绝大多数失败发生在「GBK 乱码」与「write_file 过大流超时」两处，按本文步骤可规避。

## 前置依赖
- 已安装 `book-to-skill` 技能（提供 `scripts/extract.py` 与 `tools/scan_generated_skill.py`）。
- Python 3.x；**跑 skill 自带脚本前先 `unset PYTHONPATH`**（避免 pydantic_core 导入失败，此为 Windows 本机怪癖）。
- 系统记忆：Windows 上 `patch` 对中文 UTF-8 误判 binary，`read_file` 对 GBK 误报二进制——读/转古籍 txt **一律用 terminal + python/iconv**，不用 read_file/patch。

## 步骤 1：识别目标域文件
- 列目录，按「文件名关键词 + 正文密度」双判。
- 文件名关键词（女科例）：`女科|妇人|妇科|胎产|产宝|济阴|竹泉|毓麟|宜麟|达生|盘珠|宁坤|邯郸|竹林`；（儿科例）：`幼|婴|慈幼|保婴|麻科|麻疹|麻痧|痘疹|痘|疹|颅囟|保幼|小儿|儿`。
- **歧义文件名必须开正文核对再定**（坑点表）：跨专科归属会反转——如 `原要论`(痘疹/天花) 在女科排除、在儿科纳入；`医学课儿策`(泛医理非临床)、`疫疹一得`(温病非儿科特定) 在儿科排除。

## 步骤 2：建子文件夹归集（保护源文件）
- 新建子文件夹，`mv` 移动；**用户有保护偏好：不得删除/修改源文件，只允许移动/复制引用**。转码在移动后的副本上进行。
```bash
mkdir -p 妇科女科
mv <文件列表> 妇科女科/
ls 妇科女科 | wc -l        # 复核数量，根目录确认已无残留
```

## 步骤 3：GBK→UTF-8 批量转码（核心坑点）
- `book-to-skill/scripts/extract.py` 仅支持 UTF-8/CP1252/Latin-1，**GBK 会乱码**；中文古籍几乎都是 GBK/GB18030。
- 用配套脚本 `scripts/transcode_gbk.py`（先试 gb18030→gbk→cp1252，命中即无损转 UTF-8；已 UTF-8 则跳过）：
```bash
python scripts/transcode_gbk.py 妇科女科
```
- 单文件抽查可用 `iconv -f GB18030 -t UTF-8 文件名.txt -o 输出.txt`。

## 步骤 4：book-to-skill 提取
```bash
cd 妇科女科
unset PYTHONPATH
python "C:/Users/YAN/AppData/Local/hermes/skills/book-to-skill/scripts/extract.py" . --mode text --install-missing no
```
- 输出 `full_text.txt`（中文散文无自动章节，靠关键词检索）。**输出路径默认 `%TEMP%/book_skill_work/full_text.txt`**，步骤 6 抓方剂剂量时直接读此文件。
- 记录规模（如 42 sources / 5.06MB / 2.998M tokens）备查。

## 步骤 5：关键词扫描验证覆盖（**按专科定制关键词**）
```bash
# 女科例
python scripts/kwcount.py 妇科女科 产后 妊娠 经水 带下 崩漏 难产 不孕 冲任 天癸 气血
# 儿科例
python scripts/kwcount.py 儿科 痘 疹 麻 惊 疳 吐 泻 发热 咳嗽 胎毒 变蒸 推拿 五脏 脾胃 慢惊 急惊 丹毒 脐风 痘疮
```
- **关键词列表须按专科定制，不能照搬他科**（女科看经带胎产、儿科看惊疳吐泻痘疹+指纹变蒸）。
- 确认各临床域命中充分，据以划分章节。
- 某词 0 命中（如女科「癥瘕」）改用同义表述（瘕癖/积聚/血症）。**专科同义词须换**：针灸「腧穴/郄穴」在本合集作「穴/孔穴/气穴/郄」，中药「升浮沉降」作「升/降/浮/沉」——脚本会提示 0 命中词，据此换同义词重扫。

## 步骤 5b：更新分区记录与技能互引（闭环）
- 在 `references/build-log.md` 追加一行：`| 专科 | 子文件夹 | 文件数 | 排除项 | 日期 |`（如 `金匮 | 金匮 | 10 | 564金匮钩玄→杂病 | 2026-08-18`）。
- 把新专科名加入**本流程 skill** 与**同批已建专科 skill** 的 `related_skills`（frontmatter 内），使九专科+流程互相可见。
- 源文件保护：只移动/转码，绝删除/改源。

## 步骤 6：按临床分科构建技能（非每书一文件）
- 目录：`C:\Users\YAN\AppData\Local\hermes\skills\book-skills\<专科>\`
- 结构：
```
SKILL.md             核心框架 + 章节/主题索引
glossary.md          术语
patterns.md          治法范式
cheatsheet.md        症状→证型→方剂 决策卡
chapters/ch01..ch10  按临床域分章
```
- `SKILL.md` 必含：来源清单、**专科核心生理/病机范式（须按专科定制——女科用天癸·冲任·气血三轴；儿科用稚阴稚阳·纯阳 + 钱乙五脏辨证 + 四大证；勿硬编码某一专科框架）**、病机总纲、通用辨证四步、章节表、主题索引、范围与限制。
- **方剂组成须语料真实存在**：不编造后世名方（寿胎丸等若源书不在子集则不录）。
- **方剂剂量须原样保留原始值+原始单位（硬性要求）**：摘录方剂时，药材与用量必须**原封不动保留古制单位（两/钱/分/铢/升/合/枚/个/片/字/各等分…）**，**严禁换算为现代克数、毫克，也不许归一化为「等比例」或「适量」**。理由：方内各药用量之**比例关系即辨证信息**（如地黄丸熟地四钱、泽泻丹皮茯苓各三钱，三补三泻之比；钩藤饮各半两与各一钱之差；泻黄散防风独重四两），任何换算都会丢失比例。仅可在方后另起一行注「现代应用须遵医嘱按药典折算」，不得改动原文剂量行。
- **方剂剂量抓取方法（实操）**：从步骤 4 的 `full_text.txt` 用脚本（正则抓 `方名 + 后文 N 字`）截取原文组成片段，**逐方核对上下文避免断章取义**，原样保留古制（含「各等分/各X钱/字/个/枚/七片/三岁以下X丸」等），并注明来源书（如《小儿药证直诀》）；无剂量的方（语料本只列药名）如实标注，不补「适量」。
- **单次 write_file <8K tokens**，超则拆多文件或 patch 追加，避免流超时。

## 步骤 7：安全扫描 + 验证加载
```bash
unset PYTHONPATH
python "C:/Users/YAN/AppData/Local/hermes/skills/book-to-skill/tools/scan_generated_skill.py" "C:/Users/YAN/AppData/Local/hermes/skills/book-skills/<专科>"
# 期望：Generated-skill scan passed: no known injection or authority patterns found.
```
- `skill_view(name='<专科>')` 确认 `readiness_status: available`。

## 坑点清单
| 坑 | 现象 | 解法 |
|---|---|---|
| GBK 乱码 | extract 出乱码/问号 | 步骤 3 先转 UTF-8 |
| read_file 误报 binary | 中文 GBK 被拒读 | 用 terminal+python/iconv |
| patch 中文误判 binary | Windows 上 patch 失败 | 用 write_file 整写或 python |
| 单次写过大流超时 | write_file 三连击超时 | 拆分 <8K tokens |
| PYTHONPATH 污染 | pydantic_core 导入失败 | 跑 skill 脚本前 unset |
| **跨专科归属反转** | 同书在他科排除、本科应纳入（如原要论·痘疹：女科排除、儿科纳入） | **每专科独立开正文核验，绝不复用他科排除结论** |
| 同名非本专科 | 误纳泛医理/他科书（医学课儿策、疫疹一得）或误纳非医学书（女丹合编） | 开正文核对再定，排除标准随专科而变 |
| extract 输出路径 | 不知全文在哪，剂量无处抓 | 读 `%TEMP%/book_skill_work/full_text.txt` |
| 方剂剂量断章 | 抓错上下文致剂量错位 | 逐方核对前后文，标来源书 |
| 编造方剂 | 幻觉后世名方 | 只录语料存在的方 |
| 硬编码他科框架 | SKILL.md 套女科三轴于儿科 | 核心框架按专科定制（见步骤 6） |
| **extract 覆盖 full_text** | 多专科连跑 extract，full_text.txt 被下一科覆盖，剂量抓取错位 | **每科 extract 后立刻抓剂量/扫描，勿等全部 extract 完** |
| **移动后计数漏移** | 数组漏列致书留根目录（如 证类本草 初漏移中药学） | 移动后用 `ls 子文件夹\|wc -l` 复核 + `ls 根\|grep 关键词` 查残留，补移 |
| **专科同义词 0 命中** | 针灸「腧穴」/中药「升浮沉降」脚本报 0，误判缺料 | 按专科换同义词（穴/孔穴、升/降/浮/沉）重扫 |
| **write_file 偶发丢 path** | 批量写章节时偶发 missing field 'path'（非内容错），写成空失败 | 视为真实失败重发（带绝对 path），不发空转；写后 `ls 目录` 验证章数；曾误写 `hermes/kills` 已删重写入 `hermes/skills` |

## 验证清单
- [ ] 子文件夹文件数与预期一致，根目录无残留目标书
- [ ] 转码后文件可正常打开无乱码
- [ ] full_text.txt 生成且规模合理（记录 tokens/MB）
- [ ] 关键词扫描各域命中充分（**关键词按专科定制**）
- [ ] 章节全部写入，SKILL.md 索引完整
- [ ] **核心框架按专科定制、未硬编码他科范式**
- [ ] **剂量行经原文核对、标来源、原样古制未换算**
- [ ] scan 通过；skill_view 显示 available
- [ ] 移动后根目录无目标书残留（重 grep 核验）
- [ ] 每科 extract 后即抓剂量，未被后续 extract 覆盖
- [ ] 新专科已写入 `references/build-log.md` 并接入 `related_skills` 闭环

## 范围与限制
- 方剂剂量保留等规则同步骤 6；源文件受保护：只移动/转码，不删不改原内容。
- 急危重症须中西医结合急救，技能仅供辨证参考。
- 分区与构建台账见 `references/build-log.md`（每专科一行：子文件夹/文件数/排除项/日期），供后续扩展或审计。
