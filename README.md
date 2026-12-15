# AI Tools and Free Deals Dataset / AI 工具与免费额度数据集

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Sync dataset](https://github.com/viki476996451/ai-tools-and-free-deals-dataset/actions/workflows/sync-dataset.yml/badge.svg)](https://github.com/viki476996451/ai-tools-and-free-deals-dataset/actions/workflows/sync-dataset.yml)
![Records](https://img.shields.io/badge/records-1%2C973-blue)
![Updated](https://img.shields.io/badge/updated-daily-green)

AI Tools and Free Deals Dataset is a free, open dataset synced daily: 673 AI tools, 1,150 free-tier deals and 150 AI news items. CC BY 4.0. No sign-up, no API key, no paywall — use it however you like, just credit the source.

AI 工具与免费额度数据集是每日自动同步的开放数据集：673 个 AI 工具、1,150 条免费额度/优惠、150 条 AI 资讯。CC BY 4.0。无需注册、无需密钥、无付费墙，可自由使用，只需标注来源。

## Datasets / 数据集

Counts as of 2026-12-15; the repository syncs daily (see [Update mechanism](#update-mechanism--更新机制)), so counts grow over time.

条数为 2026-12-15 数据；本仓库每日自动同步（见[更新机制](#update-mechanism--更新机制)），条数会随时间增长。

| File | Records | Description | Source site |
| --- | ---: | --- | --- |
| [`tools.json`](dataset/tools.json) | 673 | AI tools directory: name, category, description (zh/en), tags, URL, pricing, region, heat | [aitujian.cn](https://aitujian.cn/) |
| [`deals.json`](dataset/deals.json) | 1,150 | Free AI quotas & limited-time deals: title, detail, validity, eligibility, source | [aispoils.com](https://aispoils.com/) |
| [`news.json`](dataset/news.json) | 150 | AI news headlines (zh/en), source tag, URL, date | [aitujian.cn/news.html](https://aitujian.cn/news.html) |

The source sites / 来源站点：

- [aitujian.cn](https://aitujian.cn/) — AI tools directory and daily news
- [aigembox.com](https://aigembox.com/) — curated AI toolbox
- [aispoils.com](https://aispoils.com/) — free AI quotas and deals
- [aifreehubs.com](https://aifreehubs.com/) — free tools collection

## Data dictionary / 数据字典

Every file is `{"_meta": {...}, "items": [...]}`. `_meta` carries the publisher, license, source page/API, record count and source sites. Fields that are empty on the source are omitted from that record.

每个文件结构为 `{"_meta": {...}, "items": [...]}`，`_meta` 含发布方、许可、来源页/API、条数与来源站点。源站为空的字段在该条记录中省略。

### tools.json

| Field | Type | Description |
| --- | --- | --- |
| `name` / `name_en` | string | Tool name (zh / en) 工具名（中/英） |
| `category` | string | Category slug, e.g. `ai-writing`, `ai-image` 分类标识 |
| `desc` / `desc_en` | string | Short description (zh / en) 简介（中/英） |
| `tags` | string[] | Tags 标签 |
| `url` | string | Official website 官网链接 |
| `pricing` | string | Pricing model, e.g. free / freemium / paid 定价模式 |
| `region` | string | Region / availability 地区 |
| `slug` | string | Stable slug on aitujian.cn 站内唯一标识 |
| `heat` | number | Popularity score on the source site 源站热度分 |

### deals.json

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | Stable deal id 唯一标识 |
| `name` | string | Provider / product name 服务商或产品名 |
| `type` | string | Deal type: `api`, `app`, `vps`, `gpu`, `student`, `startup`, … 类型 |
| `title` | string | Deal title 标题 |
| `detail` | string | What you get, eligibility and caveats 内容、门槛与注意事项 |
| `url` | string | Claim / official link 领取或官网链接 |
| `valid` | string | Validity status on the source site, e.g. 长期有效 / 限时有效 有效状态 |
| `source` | string | Where the deal was found 来源 |
| `added` | string | Date added (YYYY-MM-DD) 收录日期 |
| `timeliness` | string | Timeliness class, e.g. `promo`, `evergreen` 时效分类 |

Deals the source site marks 待核实 (unverified) are excluded from this dataset. / 源站标记为“待核实”的条目不收录进本数据集。

### news.json

| Field | Type | Description |
| --- | --- | --- |
| `title` / `title_en` | string | Headline (zh / en) 标题（中/英） |
| `tag` | string | Source media tag 来源媒体 |
| `url` | string | Original article link 原文链接 |
| `desc` | string | Summary 摘要 |
| `slug` | string | Stable slug on aitujian.cn 站内唯一标识 |
| `date` | string | Publication date (YYYY-MM-DD) 发布日期 |

## Update mechanism / 更新机制

The source sites refresh hourly. This repository syncs **once a day** via GitHub Actions ([`sync-dataset.yml`](.github/workflows/sync-dataset.yml)): it runs [`build_dataset.py`](build_dataset.py), which fetches the public source APIs (`aitujian.cn/api/tools`, `aispoils.com/api/deals`, `aitujian.cn/api/news` — programmatic use is explicitly allowed by the sites), keeps only whitelisted public fields, and commits only when the data actually changed. The commit message records the date and the record counts.

源站每小时更新，本仓库通过 GitHub Actions **每日同步一次**（[`sync-dataset.yml`](.github/workflows/sync-dataset.yml)）：运行 [`build_dataset.py`](build_dataset.py) 拉取源站公开 API（源站明确允许程序化取用），只保留白名单公开字段，数据有变化才提交，提交信息里写明日期与条数。

To rebuild locally / 本地重建（仅需 Python 3 标准库）:

```bash
python3 build_dataset.py
```

## Usage / 用法

```python
import json

with open("dataset/tools.json", encoding="utf-8") as f:
    data = json.load(f)

for tool in data["items"]:
    print(tool["name"], tool["url"])
```

Or fetch directly without cloning / 不克隆直接拉取：

```bash
curl -O https://raw.githubusercontent.com/viki476996451/ai-tools-and-free-deals-dataset/main/dataset/tools.json
```

## Citation / 引用

If you use this data in a project, article or research, please cite it. Copy one line: 如果在项目、文章或研究中使用了这些数据，请引用。复制以下任一格式：

**Plain text**
```
AI Tools and Free Deals Dataset (2026). https://github.com/viki476996451/ai-tools-and-free-deals-dataset
Source site: https://aitujian.cn/
```

**BibTeX**
```bibtex
@misc{aitoolsdeals2026,
  title  = {AI Tools and Free Deals Dataset},
  author = {{AI Tools and Free Deals Dataset}},
  year   = {2026},
  url    = {https://github.com/viki476996451/ai-tools-and-free-deals-dataset},
  note   = {Source site: https://aitujian.cn/}
}
```

Linking back to [aitujian.cn](https://aitujian.cn/) when referencing the data is appreciated.

引用数据时欢迎回链 [aitujian.cn](https://aitujian.cn/)。

## License / 许可

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) — attribution required, commercial use OK. See [LICENSE](LICENSE) for the full legal text.

Individual tool/deal entries link to their own websites; those sites' terms apply to their products, not to this dataset.

条目中的工具/福利链接指向各自官网，其产品条款由各自站点规定，与本数据集无关。

## Notes / 说明

- Fields are a public subset: internal statistics (page views), submission sources and content hashes are stripped.
- This is a data mirror for discoverability. The live, up-to-date directories are the four sites above.
- Questions or data corrections: open an issue.
