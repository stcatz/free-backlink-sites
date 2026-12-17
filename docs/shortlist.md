# Directory Shortlist · 离线目录筛选

Use [SKILL.md](../skills/directory-submission/SKILL.md) as the agent instructions. Copy the entire `directory-submission` folder into the skill folder your client uses, or run the script inside the skill folder with Python 3.10+. It only reads its bundled data and an optional local tracker. It has no dependency on a BacklinkTool account.

保留整个技能目录，交给支持本地技能的客户端，或在技能目录用 Python 3.10+ 运行。脚本只读取自带 CSV 和可选的本地台账，不需要账号或网络。

```sh
cd skills/directory-submission
python3 scripts/shortlist.py --list-tags
python3 scripts/shortlist.py --project mytool.example --fit software devtool --limit 5
python3 scripts/shortlist.py --project mytool.example --fit website product --open-only --lang zh
```

Try asking “Use $directory-submission to find three no-account routes for my product. Check my local tracker first. Give me drafts and flag restrictions. Do not submit.”

示例提问「用 $directory-submission 给这个产品选三个明确免注册的入口。先核对私人台账，列出限制和短稿。不要投稿。」
