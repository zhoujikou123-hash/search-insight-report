# 小红书搜索词需求洞察

把一张小红书搜索词表（搜索词 / 人数 / 同比，可含年龄段）做成一份对外的品类需求洞察报告：
**需求分析 xlsx** + **16:9 浅色页式 HTML 报告**（可打印 PDF）。

本仓库只放方法、规范和构建代码，不含任何品类的报告成品和原始数据。

## 目录

```
skills/xhs-search-insight-report/     Claude Code / Claude.ai 技能包（方法的完整说明）
  SKILL.md                            入口：工作流程与不做的事
  references/
    01-数据口径与归类.md               读数、同比口径、噪声、三层归类、分析维度、xlsx 结构
    02-文案语言体系.md                 主题命名、标题句式、篇章命名、结论条、结语、禁用词
    03-视觉规范.md                     蓝黄浅色配色、字体、页面骨架、组件、图表、导出
    04-报告页序模板.md                 封面→投放建议→目录→主题→各篇→人群/打法/平台价值→结语
    05-品类案例库.md                   8 个已做品类的口径、主题、篇章名
  assets/base.css, base.js            报告样式与翻页缩放脚本
pipeline/                             单品类流水线（以“留学生”为完整样例）
  00_load.py                          读入 xlsx，自动识别列名，统一字段
  01_classify.py                      规则正则归类（新品类要重写）
  02_metrics.py                       同比、新词占比、交叉表等指标
  03_build_xlsx.py                    输出需求分析 xlsx
  04_report.py                        生成 HTML 报告（新品类要重写文案和页面）
  run_all.sh                          一键跑完
encyclopedia/                         多份品类报告合并成综合版（百科全书）
  build_all.sh, _build/
```

## 怎么用

### 方式一：用 Claude 复现（推荐，效果和原项目一致）

1. 把 `skills/xhs-search-insight-report/` 整个文件夹作为技能装进 Claude Code（放到 `~/.claude/skills/`）或在 claude.ai 上传为 Skill。
2. 克隆本仓库，让 Claude 能读到 `pipeline/`。
3. 上传搜索词表，说：“用 xhs-search-insight-report 做一份 2026年小红书XX需求洞察报告”。
   Claude 会按 SKILL.md 的流程：读数 → 定噪声 → 归类 → 算指标 → 起主题 → 出 xlsx → 出 HTML → 渲染检查。

### 方式二：手动跑流水线

```bash
pip install -r requirements.txt && playwright install chromium
INPUT=/path/搜索词表.xlsx OUTDIR=./output ./pipeline/run_all.sh
```

直接跑会得到“留学生”样例的分析和报告结构。换品类时：

1. 复制 `pipeline/` 到新目录；
2. 重写 `01_classify.py` 的规则表 `R=[(端, 大类, 方向, 正则), ...]`（按 `references/01` 的口径）；
3. 调整 `02_metrics.py` 的横切维度（国别、城市、问法等）；
4. 重写 `04_report.py` 里的主题、篇章 `PARTS`、各页标题和结论（按 `references/02`、`04`），图表函数和样式照用。

### 合并成综合版

```bash
REPORTS=<各品类报告根目录> OUTDIR=./book CHROME=/usr/bin/google-chrome ./encyclopedia/build_all.sh
```

`encyclopedia/_build/data.py` 里登记了每个品类的报告路径、卷、词条卡数据；`overview.py` 写卷首。加品类时改这两个文件。

## 口径提醒

- 人数按词相加，同一人搜多个词会重复计入。
- 同比 = Σ今年 / Σ反推去年 − 1，只算老词；同比为空的是今年新词。
- 单个词暴涨时，同时给出含它和剔除它的同比。
