# Contributing · 如何补充或纠错

A correction to a changed price, a closed form or a new restriction is as useful as a new entry. Please send one change at a time. For removals, include a public page showing the change. Never publish receipts, login links or personal data.

1. Read [the checks](docs/method.md). Find the exact free option for a product owner and name its limits. Decline pay-only, forced exchanges, required badge or social posts, template clones, link sellers and irrelevant promotions.
2. Edit [data/directories.csv](data/directories.csv). Supply a public HTTPS entry, a short free cue, supported fit tags, English and Chinese notes and a date. Include only the submission URL. Keep project names, published listings, linked domains, screenshots and tracking parameters out of the contribution. One record per submission host.
3. Regenerate both languages, offline HTML and Skill data with the commands below. Update both README counts if they change. Cite the submission page in the review request. Editors must check it independently.

```sh
python3 scripts/build.py
python3 scripts/build.py --check
python3 -m unittest discover -s tests -v
```

Python 3.10+ only. Tests run offline. The checks catch inconsistent fields or generated files. They cannot verify current third-party policies. Recheck the free option on the submission page manually before changing the review date. Do not run untrusted submissions or visit private URLs.

欢迎纠正收费、停收和限制变更。每次提交一项，附投稿页和免费选项的原文。只改主 CSV，按上述命令重新生成双语页面、离线筛选页和技能数据。请勿上传项目名称、目标网址、刊登页、截图、私人台账、个人联系方式、登录链接或授权回执。自动测试只核数据一致性，审核日期必须来自人工复核。
