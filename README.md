# AIfRev Search Kit · SEO/GEO

A Codex skill for auditing websites, planning useful content, sharing open-source examples and measuring where AI answers actually link. Built by [AIfRev LAB](https://aifrev.com/). [Official project page](https://aifrev.com/work/aifrev-search-kit/)

一个可独立安装的 SEO/GEO 技能包。从用户的问题出发，检查官网是否提供了可核实的案例，再分别统计 AI 回答引用了官网、指定案例页、代码仓库还是社交帖子。

## Install

Clone or download the [GitHub repository](https://github.com/Tmmy-inter/aifrev-search-kit-seo-geo). Copy the complete [aifrev-seo-geo](skills/aifrev-seo-geo/) folder into your project's `.agents/skills/` directory. In Codex, invoke `$aifrev-seo-geo` with the page, question and deliverable you want to investigate. The skill opens the relevant guides for the task. [Skill entry](skills/aifrev-seo-geo/SKILL.md) · [Codex skills documentation](https://developers.openai.com/codex/skills/)

| Task | What you get |
| --- | --- |
| Audit search visibility | A technical diagnosis, page hierarchy and internal links, plus structured data checks grounded in the visible page |
| Plan a useful page | A content brief, competitive comparison, page copy and a measurable visitor action |
| Share a skill, template or subagent | A scoped distribution plan, an example people can try, and a community draft |
| Measure AI citations | A study with brand controls, exact page and repository matching, per-channel counts and unavailable attempts |

## Try the two offline tools

Run from the repository root with Python 3. Both commands use the standard library and synthetic inputs. No API keys or accounts are required.

```sh
cd skills/aifrev-seo-geo
python3 workflows/site-review/scripts/snapshot.py workflows/site-review/assets/mirror.html --url https://mirror.example/work/sample/ --expected-canonical https://studio.example/work/sample/
python3 workflows/citation-study/scripts/summarize.py workflows/citation-study/assets/sample.json
```

The first fixture deliberately points its canonical URL at the mirror. Look for `canonical_differs_from_expected` in the review list. In the second fixture, two baseline answers are observable, one cites the repository and neither cites the official site. A third attempt is unavailable. Duplicate links to the same channel count once per answer. [HTML review](skills/aifrev-seo-geo/workflows/site-review/guide.md) · [Citation study and input format](skills/aifrev-seo-geo/workflows/citation-study/guide.md)

The fictional Story Lab case starts with one note about a train journey. Compare five story openings, then use the sample answers to distinguish a brand mention, a GitHub link and a citation to the official case page. [Story Lab worked example and citation study](skills/aifrev-seo-geo/references/story-lab-record.md) · [English and Chinese social drafts](skills/aifrev-seo-geo/workflows/open-distribution/references/studio-example.md)

## Optional source reader

To use the source-reader subagent, place [aifrev_source_reader.toml](skills/aifrev-seo-geo/workflows/open-distribution/assets/aifrev_source_reader.toml) in a trusted project's `.codex/agents/`. It reviews the evidence connecting a public claim to a specific example, including the return link to the official case. It inherits the parent session's permissions. [Codex subagents](https://developers.openai.com/codex/subagents/)

## 中文快速使用

从[官网项目页](https://aifrev.com/work/aifrev-search-kit/)下载并解压 ZIP，把整个 `skills/aifrev-seo-geo/` 文件夹复制到项目的 `.agents/skills/` 里，在 Codex 输入 `$aifrev-seo-geo`，接着写明网址、想解决的问题和希望拿到的结果。上面的两条 Python 命令可以离线检查示例。实际测量时，请用观察到的回答和真实来源链接替换模拟数据。访问量、询盘和销售结果需要另行验证。

## License and credits

Released under the [MIT license](LICENSE). The eight specialist modules adapt Corey Haines’s Marketing Skills. Each module retains the original MIT notice. The unified workflow, offline tools, fictional case studies and source-reader definition are maintained by AIfRev LAB. [Credits and upstream sources](skills/aifrev-seo-geo/NOTICE.md)
