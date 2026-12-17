# What was checked · 核验方法

[English list](../README.md) · [中文清单](../README.zh-CN.md) · [Data](../data/directories.csv)

## Scope

We reviewed 428 candidate submission pages on 17 December 2026. This edition covers 100 distinct HTTPS submission hosts. IgnLab runs two of them, one for software and one for browser games. Being in this collection means there was evidence of a free submission or review path. It does not establish traffic, authority, an editorial endorsement, a particular link attribute or acceptance of every product.

1. **Entry.** Read the public page without signing in. Retain a specific form, submission instructions or an in-page submission flow. Record the public URL, a short verbatim free-option cue and the review date. The hostname alone or a pricing label for the submitted product is insufficient.
2. **Cost.** Check which option is free. Exclude mandatory payment, mandatory exchanges, required promotional posts and badge-only routes. When a normal queue is free and priority is paid, record the normal route. Flag additional limits such as a first project or a daily quota.
3. **Fit.** Record relevant platform, industry, geography, ownership and other criteria. The automatic match is a starting point. Review the note and the current rules before using it.
4. **Limits.** We checked public submission pages without sending forms, testing checkout or bypassing challenges. A free review can have a quota or a queue. Publication, link attributes and search indexing remain up to the platform and search engines.

## 核验范围

2026 年 12 月 17 日从 428 个候选投稿页中选出 100 个不同主机名的入口。其中 IgnLab 的软件和游戏入口属于同一主域。清单记录了公开页面提供的免费提交或审核路径。收录与否、持续展示、链接属性、搜索索引和流量均需另行核实。

1. **入口。** 匿名核对公开表单、投稿说明或页内流程。给出链接、免费原文和日期。只看到产品定价下拉框里有 Free，不能据此判断投稿免费。
2. **条件。** 排除强制收费、互链、挂徽章或公开发推广帖的路径。普通队列免费、加急收费的，说明如何走免费路径。另标首个项目、每日名额等限制。
3. **匹配。** 记录行业、地区、平台、权属等要求。脚本只做初筛，实际投稿前仍需查看备注和最新规则。
4. **限制。** 只读核对公开投稿页，未执行最终提交、结账或绕过验证。免费审核可能需要排队，也可能有名额限制。刊登、链接属性和搜索收录需另行核实。

## Data dictionary · 字段说明

| Field | Interpretation |
| --- | --- |
| `section` | One of six collections. 每条仅归入一类。 |
| `fit` | Space-separated tags. Matching any tag qualifies a candidate for manual review. 标签按「或」匹配，特殊条件需逐条确认。 |
| `submit_url` | Direct entry or submission instructions. 投稿页或明确的投稿说明。 |
| `access` | `open` explicit no-account route 明确免注册 · `account` sign in 需登录 · `verify` email check 邮件验证 · `pitch` send by email 邮件投稿 · `unknown` not established 登录待核。 |
| `challenge` | `seen` marker for Turnstile, hCaptcha or reCAPTCHA present in the checked HTML. `unknown` means no conclusion. 发现组件不代表必定弹出，未见标记也不代表免验证。 |
| `free_evidence` | Short original wording on the linked page, with whitespace normalized. 可在投稿页查找的免费原文。 |
| `note_en` / `note_zh` | Curator guidance and limits. 中英文适用范围和限制。 |
| `checked` | Public evidence review date in YYYY-MM-DD. 公开证据核验日期。 |

## Planning and follow-up · 投稿与复查

The [offline Skill](../skills/directory-submission/SKILL.md) prioritizes specialist matches, then access and challenge signals. Ties follow the curated order. It groups both IgnLab sites and skips records in your own tracker regardless of state. Check the history of your project before submitting.

Prepare a private copy of [tracker.csv](../templates/tracker.csv). Record one row per project and directory. Use a public hostname and the submission URL as the key. Keep private proof separately. Never commit a real working tracker.

| Status | Use it when · 使用条件 |
| --- | --- |
| `planned` | Chosen for review · 已选待核 |
| `needs_human` | Waiting for sign-in, ownership, permissions or CAPTCHA · 等待本人处理 |
| `uncertain` | No decisive receipt · 回执不清，先核实，勿重复提交 |
| `submitted` | Definite submission receipt · 对方确认已收到 |
| `approved` | Accepted, public link still unverified · 已通过，公开链接待核 |
| `live` | Public page links to the intended target without sign-in · 匿名可见且链接指向目标 |
| `rejected` / `skipped` | Declined by the editor or skipped locally · 被拒或主动跳过 |
| `removed` | A previously live listing was confirmed gone · 已确认原刊登下线 |

离线脚本先看特定用途是否匹配，再看账号要求和验证提示。同分沿用清单顺序。两条 IgnLab 入口按同一主域去重。私人台账中的任一状态都会排除对应渠道。没有提供完整台账时，请自行查重。真实台账请保存在仓库之外。
