# 免费外链网站清单 · 适合独立开发者和创业团队

**101 个可以免费提交产品的入口。** 每条都列出投稿地址、免费选项原文、账号要求和核验日期。先看产品类型和投稿限制，再决定把时间花在哪几家。

[English](README.md) · [完整 CSV](data/directories.csv) · [投稿台账模板](templates/tracker.csv) · [离线 Agent Skill](docs/shortlist.md) · [核验方法](docs/method.md)

> **不知道先投哪几家？** [用 BacklinkTool 免费匹配目录](https://backlinktool.net/zh?utm_source=github&utm_medium=referral&utm_campaign=free_backlink_sites&utm_content=readme_top_zh)。输入产品首页就能查看建议，无需注册，这一步不会替你投稿。

**2026 年 12 月 17 日至 2027 年 1 月 1 日核验** · 101 个免费投稿入口 · 6 个分类 · 12 个明确免注册

## 第一次投稿，从哪儿开始？

| 你的产品 | 优先看 | 提交前注意 |
| --- | --- | --- |
| 已上线的新产品 | [GetSeen](https://get-seen.live/submit) | 选 Add free，提交后等待审核。跳过付费 Featured。 |
| 软件工具 | [SaaSolution](https://saasolution.io/submit/) | 对方不发确认邮件，提交后记得保存编号。 |
| 普通网站 | [MeWebLink](https://meweblink.com/submit/) | 准备 50–250 字符摘要和 300–1,000 字符介绍。 |
| AI 工具 | [ToolVerity](https://toolverity.com/submit) | 用至少 30 个字符说明用户可以完成的任务。 |
| 开源项目 | [OpenSourceProjects.cc](https://opensourceprojects.cc/submit) | 提供公开 GitHub 仓库，普通审核可能等数周。 |
| 可直接玩的网页游戏 | [IgnLab GameHub](https://gamehub.ignlab.net/submit) | 链接要直达一款游戏。游戏合集请看网站目录。 |

免费也要看排期。比如 [Post Your Build Ideas](https://postyourbuildideas.com/launch) 可以免费预约后续日期，当天发布则要挂徽章或付费。

## 按产品类型选目录

已经上线的 SaaS 可以先看「软件与 SaaS」，准备发布新版本时再看「新品发布与创始人」。部分目录只接受特定平台、行业或地区的产品，提交前请先看限制。

| 分类 | 入口 | 明确免注册 | 适用范围 |
| --- | ---: | ---: | --- |
| [新品发布与创始人](lists/launch.zh-CN.md) | 27 | 3 | 发布日历、创始人档案、创业项目展示 |
| [软件与 SaaS](lists/software.zh-CN.md) | 14 | 3 | 企业软件、应用、Mac、PWA、XR |
| [网站与企业](lists/web.zh-CN.md) | 9 | 3 | 普通网站、单一用途工具、本地企业 |
| [AI 工具与服务](lists/ai.zh-CN.md) | 24 | 1 | AI 应用、智能体、行业工具、服务商 |
| [开发者与开源](lists/dev.zh-CN.md) | 17 | 0 | GitHub 项目、开发工具、技能、API、MCP 服务器 |
| [游戏与设计](lists/creative.zh-CN.md) | 10 | 2 | 单款游戏、作品集、设计画廊 |

**想离线筛选这 101 个入口？** 下载仓库 ZIP 并解压，双击 [index.html](index.html)。可以中英双语搜索、筛选明确免注册的入口，勾选后导出 CSV。在 GitHub 直接点 HTML 文件会看到源码。

免注册一栏只统计明确写明无需账号的入口。未注明登录条件的站点仍需复核。免费提交可能需要排队，不能保证刊登或被搜索引擎收录。

## 用自己的产品试一次

把 [台账模板](templates/tracker.csv) 复制到私人目录，先登记既往记录，尤其是结果不明确的投稿。不要写入密码或私密回执链接。

在仓库根目录使用 Python 3.10 或更新版本运行下面的命令。无需联网、API 密钥或安装依赖。

```sh
python3 skills/directory-submission/scripts/shortlist.py --project mytool.example --fit product software --open-only --lang zh
```

用 `--list-tags` 查看全部标签。命中任一所选标签就会入选。加上 `--tracker 私人文件路径.csv` 可排除这个项目已经处理过的目录。请将真实投稿记录保存在仓库之外。

想让自己的 Agent 管理投稿和回执，可以查看 [BacklinkTool 接入指南](https://backlinktool.net/zh/docs/agents?utm_source=github&utm_medium=referral&utm_campaign=free_backlink_sites&utm_content=readme_agents_zh)。首次领取一个站点会扣 1 次额度，上面的离线筛选不扣次数。

## 投稿后怎么确认链接？

先私下保存回执。拿到公开地址后，退出登录打开刊登页，再用[免费外链检查器](https://backlinktool.net/zh/backlink-checker?utm_source=github&utm_medium=referral&utm_campaign=free_backlink_sites&utm_content=readme_checker_zh)核对页面 HTML 中的目标网址、锚文本和 `rel` 属性。结果不明确时记为 `uncertain`，查清后再决定是否重试。

## 维护与反馈

由 BacklinkTool 团队整理。[提交纠错](CONTRIBUTING.md) 请附公开依据与日期。[筛选方法和字段解释](docs/method.md) · [许可](LICENSE.md)
