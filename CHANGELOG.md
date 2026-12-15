# Changelog

All notable changes to this dataset repository. Data-only daily syncs are
recorded in the commit history (each sync commit lists the record counts);
this file tracks structural and editorial changes.

## 2026-12-15

- **Rename**: project renamed to AI Tools and Free Deals Dataset /
  AI 工具与免费额度数据集 (previously AI Atlas Open Data).

- **Daily auto-sync**: `build_dataset.py` now fetches the public source APIs
  (`aitujian.cn/api/tools`, `aispoils.com/api/deals`, `aitujian.cn/api/news`)
  instead of reading local source files, and a GitHub Actions workflow
  (`.github/workflows/sync-dataset.yml`) runs it once a day, committing only
  when the data changed.
- **Dataset refresh**: tools 656 → 673, news stays 150 (now including the
  `desc` summary field).
- **Deals rebuilt from the live source**: 165 → 1,150 records. The published
  set is now every deal the source site has checked; entries marked 待核实
  (unverified, 1,393 at rebuild time) are excluded. Note: the public API does
  not provide `title_en` / `detail_en`, so those fields are currently absent
  from deals records (tracked in an issue).
- **License**: `LICENSE` now contains the full CC BY 4.0 legal text so GitHub
  detects the license correctly (previously a summary, detected as "Other").
- **Docs**: README gained status badges, a full data dictionary for all three
  datasets, and an update-mechanism section. Landing page counts updated.

## 2026-12-04

- Initial release: `dataset/tools.json` (656 AI tools), `dataset/deals.json`
  (165 free-tier deals), `dataset/news.json` (150 AI news items), built from
  the source sites with internal fields stripped. CC BY 4.0.
- Added `index.html` landing page for GitHub Pages.
