# TCM Ancient Books Skill Suite

**🌐 Language:** [简体中文](README.md) · [繁體中文](README.zh-Hant.md) · [English](README.en.md) · [日本語](README.ja.md)

> A **suite of 25 reusable Hermes skills + 1 build pipeline** built from a corpus of 700+ traditional Chinese medicine (TCM) ancient books, organized according to the *Catalog of Ancient Chinese Medical Books* (《中国中医古籍总目》, 2007). The suite spans five dimensions — clinical specialties, theory/diagnostic sources, bibliography, academic schools, and medical case collections — with all skills interlinked through `related_skills` for a closed-loop cross-reference system.

---

## 1. System Overview (25 Skills + 1 Pipeline)

### Summary Table

| Dimension | Count | Skills |
|-----------|-------|--------|
| Clinical / Specialty | 12 | tcm-nvke Gynecology, tcm-erke Pediatrics, tcm-shanghan Cold Damage, tcm-wenbing Warm Disease, tcm-waike Surgery, tcm-jingui Jingui, tcm-zhenjiu Acupuncture, tcm-zhongyao Materia Medica, tcm-zabing Miscellaneous Diseases, tcm-yanke Ophthalmology, tcm-houke Laryngology, tcm-shangke Traumatology |
| Theory / Diagnostics | 4 | tcm-neijing Huangdi Neijing, tcm-yunqi Five Movements & Six Qi, tcm-maixue Pulse Diagnosis, tcm-nanjiang Nanjing |
| Bibliography | 4 | tcm-fangshu Formulas, tcm-yangsheng Health Preservation, tcm-yishi Medical History, tcm-zonghe Comprehensive Works |
| Academic Schools | 3 | tcm-menghe Menghe School, tcm-wenbingxuepai Warm Disease School, tcm-shanghanxuepai Cold Damage School |
| Medical Cases | 2 | tcm-neikezabing Internal Medicine Cases, tcm-zongheyian Comprehensive Case Collections |
| Build Pipeline | 1 | tcm-books-to-skill (GBK batch transcoding → extraction → keyword chapter mapping → skill authoring → security scan → closed loop) |

**Corpus scale**: 25 skills cover **~690 ancient books** (clinical 383 + theory 56 + bibliography 159 + schools 50 + cases 47), totaling **50M+ characters**.

---

## 2. Classification Basis

1. **Primary classification**: The twelve categories of the *Catalog of Ancient Chinese Medical Books* (2007):
   Medical Classics / Basic Theory / Cold Damage & Jingui / Diagnostics / Acupuncture & Tuina / Materia Medica / Formulas / Clinical Specialties / Health Preservation / Case Records, Notes & Treatises / Medical History / Comprehensive Works
2. **Same-name same-domain merge** (user-adopted Method B): merge only where categories share name and domain — Cold Damage & Jingui→shanghan/jingui, Warm Disease→wenbing, Surgery/Traumatology/Ophthalmology/Laryngology/Pediatrics/Gynecology→their specialties, Materia Medica→zhongyao, Acupuncture & Tuina→zhenjiu; Medical Classics/Basic Theory/Diagnostics/Internal Medicine remain independent literature folders (not merged into skills)
3. **Cross-category reclassification requires independent verification**: when a book is excluded in one specialty but included in another, verify by reading the source text (e.g., *Yizhen Yide*: excluded from pediatrics → included in warm disease; *Yuanyao Lun*: excluded from gynecology → included in pediatrics)
4. **School dimension** (later extension): extracted from the medical-case category by academic school (Menghe / Warm Disease / Cold Damage); school skills focus on lineage, academic thought, and case practice
5. **Case category** (later extension): remaining books in the medical-case category split into internal-medicine cases (disease-pattern differentiation focus) and comprehensive case collections (notes/treatises/cross-specialty compilations)
6. **Source-file protection**: files are only moved/transcoded — never deleted or rewritten

---

## 3. Skill Features (Each Skill Includes)

Uniform directory structure:

```
<skill-name>/
├── SKILL.md          # Core framework + chapter/topic index + sources + scope & limits
├── glossary.md       # Terminology
├── patterns.md       # Treatment patterns (When / How / Trade-offs)
├── cheatsheet.md     # Quick reference (symptom → pattern → formula)
└── chapters/         # 8 specialty-customized chapters (ch01..ch08)
```

### Core Design Principles

- **Specialty-customized frameworks, never copy other specialties' paradigms**: gynecology uses the "Tiangui · Chongren · Qi-blood" three axes; pediatrics uses "tender yin-yang + Qian Yi five-organ differentiation"; Cold Damage uses "six-meridian differentiation"; Warm Disease uses "wei-qi-ying-blood + triple burner"; acupuncture uses "meridians & acupoints"; pulse uses "pulse images & theory"
- **Formula dosages preserved in original ancient units**: liang/qian/fen/zhu/sheng/he/mei/ge/pian/zi/ge-deng-fen — never converted to grams; in-formula proportions ARE diagnostic information
- **Only authentic corpus content**: no fabricated later formulas or invented passages; data-sparse skills (e.g., yunqi with only 2 books) are explicitly marked "data-sparse, pending supplementation"
- **Keyword scan validates coverage**: each skill uses specialty-customized keywords to confirm sufficient hits per clinical domain before chapters are finalized

### Skill Quick Reference

| Skill | Books | Corpus | Core Framework | Highlights |
|-------|-------|--------|----------------|------------|
| tcm-nvke Gynecology | 46 | 8.45MB | Tiangui·Chongren·Qi-blood | Menstruation/leucorrhea/pregnancy/childbirth |
| tcm-erke Pediatrics | 43 | 5.06MB | Tender yin-yang + five-organ | Smallpox/rubella/convulsions/malnutrition |
| tcm-shanghan Cold Damage | 47 | 5.0MB | Six-meridian | Formula-pattern correspondence, classic dosages |
| tcm-wenbing Warm Disease | 20 | 1.6MB | Wei-qi-ying-blood + triple burner | Newly contracted/latent/epidemic |
| tcm-waike Surgery | 35 | 5.2MB | Resolve/support/tonify | Abscesses, surgery classics |
| tcm-jingui Jingui | 10 | 1.24MB | Zang-fu & meridian diseases | Jingui commentaries system |
| tcm-zhenjiu Acupuncture | 42 | 2.1MB | Meridians & acupoints | Zi-wu liu-zhu, moxibustion, tuina merged |
| tcm-zhongyao Materia Medica | 60 | 8.88MB | Four qi five flavors & meridian tropism | Drug categories, processing, diet therapy |
| tcm-zabing Miscellaneous | 27 | 10.5MB | Qi-blood-phlegm-depression-deficiency | Yimen Falü, Danxi, Jingyue |
| tcm-yanke Ophthalmology | 14 | 807K | Five wheels eight regions | Yin-hai Jing-wei, Shen-shi Yao-han |
| tcm-houke Laryngology | 15 | 307K | Throat/diphtheria/epidemic sore throat | Chong-lou Yu-yao, diphtheria methods |
| tcm-shangke Traumatology | 18 | 252K | Bone setting & tendon repair | Falls & fractures, bone-setting secrets |
| tcm-neijing Neijing | 23 | 4.62MB | Yin-yang five elements & viscera | Suwen/Lingshu commentaries |
| tcm-yunqi Five Movements | 2 | 104K | Five movements six qi | ⚠️ data-sparse, pending |
| tcm-maixue Pulse | 25 | 1.33MB | Pulse images & theory | Maijing/Binhu/Sanzhi-chan, inspection merged |
| tcm-nanjiang Nanjing | 6 | 0.32MB | Cun-kou pulse, mingmen, sanjiao | Nanjing commentaries |
| tcm-fangshu Formulas | 80 | 20.0M ch | Jun-chen-zuo-shi, seven emotions | Pills/powders/plasters/elixirs, classic dosage |
| tcm-yangsheng Health | 13 | 0.49M ch | Heaven-human correspondence, body-spirit | Daoyin qigong, diet, elder care |
| tcm-yishi Medical History | 4 | 0.9M ch | Bibliography & textual research | Zhongguo Yiji Kao, Yishuo |
| tcm-zonghe Comprehensive | 62 | 8.6M ch | Integration, eight principles | Yixue Xinwu, Wanbing Huichun |
| tcm-menghe Menghe School | 26 | 4.9M ch | Gentle & balanced, light & moist | Fei-Ma-Chao-Ding four families |
| tcm-wenbingxuepai Warm Disease School | 37 | 2.76M ch | Li-qi/wei-qi-ying-blood/triple burner | Theory 20 + cases 17 dual-track |
| tcm-shanghanxuepai Cold Damage School | 7 | 0.52M ch | Six-meridian, formula-pattern | Jingfang Shiyan Lu, fire-spirit yang |
| tcm-neikezabing Internal Cases | 21 | 2.24M ch | Zang-fu & qi-blood differentiation | Zhang Yuzhou/Wang Xugao cases |
| tcm-zongheyian Comprehensive Cases | 26 | 3.18M ch | Cross-specialty compilations/notes | Gujin Yi'an An, Lenglu Yihua |

---

## 4. Closed-Loop Structure

### related_skills Full Cross-Reference (25 Skills Interlinked)

Each skill's frontmatter `related_skills` lists the other 24 skills plus the pipeline skill (25 entries), enabling:

- **Cross-specialty consultation**: e.g., searching "warm disease ying-blood stage" → tcm-wenbing (clinical) ↔ tcm-wenbingxuepai (school cases) ↔ tcm-fangshu (formulas) ↔ tcm-zhongyao (drug properties)
- **Theory → Clinical → Bibliography three-layer chain**: tcm-neijing (theory) → tcm-shanghan/tcm-wenbing (clinical) → tcm-fangshu/tcm-zhongyao (formulas & drugs) → tcm-yishi (textual history)
- **School ↔ Specialty complementarity**: tcm-menghe/tcm-wenbingxuepai/tcm-shanghanxuepai focus on school thought; clinical operations point back to the corresponding specialty skills

### System Topology

```
                 ┌─ tcm-yunqi ─┐
    tcm-neijing ─┤            ├─ tcm-nanjiang
    (theory)      ├─ tcm-maixue┘     (theory/diagnostics)
                 └─ tcm-yishi ── tcm-zonghe (bibliography/compendia)
                              │
    Clinical specialties(12) ◄── Schools(3) │  Case categories(2)
    nvke/erke/shanghan/       │  menghe      │  neikezabing
    wenbing/waike/jingui/     │  wenbingxuepai│  zongheyian
    zhenjiu/zhongyao/zabing/  │  shanghanxuepai
    yanke/houke/shangke       │
                 ┌────────────┘
                 ▼
    tcm-fangshu(formulas) ── tcm-zhongyao(materia medica)
    tcm-yangsheng(health)
```

### Build Pipeline Closed Loop (tcm-books-to-skill)

```
Identify target domain → gather into subfolder (source unchanged) → GBK batch to UTF-8
→ book-to-skill extraction → keyword scan for chapters → specialty-customized skill authoring
→ security scan → related_skills closed-loop → build-log ledger
```

---

## 5. Usage (Hermes Agent)

Install skills under `~/.hermes/skills/book-skills/` (or the `skills/` directory of this project). In a Hermes session:

- **Load skill**: the system auto-scans available skills and loads on description match
- **Parameter call**: `tcm-shanghan shaoyang xiaochaihu-tang`, `tcm-nvke benglou Fu-Qingzhu`, `tcm-wenbingxuepai Ye-Tianshi shi-wen`
- **Direct chapter access**: `tcm-zhongyao ch07` (read chapter 7)
- **Build new skills**: follow the `tcm-books-to-skill` pipeline (transcode → extract → scan → author → closed loop)

---

## 6. Scope and Limitations

- **Corpus provenance**: ancient-book source texts are publicly circulated electronic transcriptions (e.g., from folk TCM websites, Zhongyi Guibaoyuan). **This repository ships only skill metadata and frameworks — it does NOT include the ancient texts themselves**; obtain the source texts separately.
- **Copyright**: public-domain texts (Qing dynasty and earlier) may carry transcriber copyright; this repository excludes the original texts to avoid copyright risk.
- **Dosages as-is**: formula dosages inside the skills are in ancient units (liang/qian/fen/sheng/he/mei…); proportions ARE diagnostic information. **Modern use must follow practitioner advice and pharmacopoeia conversion.**
- **Medical disclaimer**: this skill suite is for TCM academic research and pattern-differentiation reference only — it is NOT medical advice; urgent/critical conditions require integrated Chinese-Western emergency care.
- **Data-sparse**: skills such as tcm-yunqi (2 books) are marked "data-sparse, pending supplementation" — no pretense of completeness.

---

## 7. Acknowledgments & License

- Classification basis: *Catalog of Ancient Chinese Medical Books* (《中国中医古籍总目》, 2007), Qiu Peiran (ed.), Shanghai Lexicographical Publishing House
- Corpus collation: folk TCM websites, Zhongyi Guibaoyuan and other public resources (referenced only; original texts not included)
- License: **CC-BY-SA-4.0** (skill metadata and framework portions); full text in [LICENSE.md](LICENSE.md)

---

*Generated: 2026-08-20 | Built collaboratively by Hermes Agent and the user*
