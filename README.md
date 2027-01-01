# Free Backlink Sites for Startups

**101 places to submit your product for free.** This backlink list includes direct submission links, the wording of each free offer, sign-in requirements and review dates. Check the fit and the cost before you fill out a form.

[简体中文](README.zh-CN.md) · [Download CSV](data/directories.csv) · [Private tracker](templates/tracker.csv) · [Offline Agent Skill](docs/shortlist.md) · [How we check](docs/method.md)

> **Which sites fit your product?** [Find matches with BacklinkTool](https://backlinktool.net/?utm_source=github&utm_medium=referral&utm_campaign=free_backlink_sites&utm_content=readme_top). Enter your homepage to get suggestions for free. No sign-up required. This step sends no submissions.

**Checked 17 December 2026 to 1 January 2027** · 101 free submission routes · 6 categories · 12 explicitly allow submission without an account

## Where should I submit my product?

| If you built… | Try this first | Check before submitting |
| --- | --- | --- |
| A working product | [GetSeen](https://get-seen.live/submit) | Choose Add free for editorial review. Skip the paid Featured option. |
| A software tool | [SaaSolution](https://saasolution.io/submit/) | Save the reference number. There is no confirmation email. |
| A website | [MeWebLink](https://meweblink.com/submit/) | Bring two descriptions, 50–250 and 300–1,000 characters. |
| An AI utility | [ToolVerity](https://toolverity.com/submit) | Describe one task in at least 30 characters. |
| An open-source project | [OpenSourceProjects.cc](https://opensourceprojects.cc/submit) | Submit a public GitHub URL. The ordinary queue can take weeks. |
| A playable browser game | [IgnLab GameHub](https://gamehub.ignlab.net/submit) | Link straight to one game. A catalogue needs a different route. |

Check the date as well as the price. On [Post Your Build Ideas](https://postyourbuildideas.com/launch), you can schedule a launch for free. A same-day launch requires a badge or payment.

## Free startup directories by category

Looking for free backlinks for SaaS? Start with the software collection for an existing app. For a new release, check the launch calendars. Some directory submission sites accept only a specific platform, industry or region.

| Collection | Routes | No account required | What’s inside |
| --- | ---: | ---: | --- |
| [Startup launches](lists/launch.md) | 27 | 3 | Launch calendars, maker profiles and startup showcases |
| [Software & SaaS](lists/software.md) | 14 | 3 | Business software, app directories, Mac, PWA and XR |
| [Web & business](lists/web.md) | 9 | 3 | General websites, single-task tools and local businesses |
| [AI tools & services](lists/ai.md) | 24 | 1 | AI apps, agent tools, vertical products and agencies |
| [Developers & open source](lists/dev.md) | 17 | 0 | GitHub projects, developer tools, skills, APIs and MCP servers |
| [Games & design](lists/creative.md) | 10 | 2 | Individual games, portfolios and design galleries |

**Filter these 101 sites offline.** Download the repository ZIP, extract it and open [index.html](index.html) locally. Search in either language, filter for sites that explicitly allow submissions without an account and export your picks as CSV. GitHub’s file viewer shows the source.

The no-account column counts only sites that explicitly allow submissions without an account. Check unclear requirements before you start. Free review can involve a queue and does not guarantee publication or search indexing.

## Make a shortlist

Copy [tracker.csv](templates/tracker.csv) to a private folder. Record earlier attempts, including uncertain ones. Keep credentials and private receipt links out of the sheet.

Run this command from the repository root with Python 3.10 or newer. It works offline without an API key or extra packages.

```sh
python3 skills/directory-submission/scripts/shortlist.py --project mytool.example --fit product software --open-only
```

Use `--list-tags` to see the available tags. A match on any selected tag qualifies a site. Add `--tracker path/to/private.csv` to skip previous attempts for this project. Keep your working tracker outside the repository.

To manage submissions and receipts with your own agent, see [Connect an agent to BacklinkTool](https://backlinktool.net/docs/agents?utm_source=github&utm_medium=referral&utm_campaign=free_backlink_sites&utm_content=readme_agents). The first claim for a site costs one credit. The local shortlist above uses none.

## Check a published link

Save the receipt privately. Open the listing while signed out, then [check the listing URL and your target URL](https://backlinktool.net/backlink-checker?utm_source=github&utm_medium=referral&utm_campaign=free_backlink_sites&utm_content=readme_checker) to see the link text, destination and `rel` attributes in the page HTML. If the result is unclear, mark it `uncertain` and investigate before trying again.

## Maintenance

Curated by the BacklinkTool team. [Suggest a correction](CONTRIBUTING.md) with a public source and date. [Review policy and data dictionary](docs/method.md) · [License](LICENSE.md)
