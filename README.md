# Isnad (ইসনাদ)

**When should an AI say nothing? When it can't show where its answer comes from.**

Isnad is an open, crowdsourced experiment: an AI advisory board where every claim carries its source and its limits, and an advisor with no source stays silent.

In Islamic scholarship, an *isnad* is the chain of people who passed a report down, studied before the report is trusted. This project borrows that principle for AI advice. It doesn't deal with hadith or give religious rulings.

## Where it stands
Work in progress.

| Advisor | Records | Status |
|---|---|---|
| Naval Ravikant | 314 | Speaks |
| Andrew Huberman and his guests | 341, about two-thirds from guests | Speaks |
| Dr. K, HealthyGamerGG | 141 | Speaks |
| Alex Hormozi, Ali Abdaal, Gary Vaynerchuk, Mark Tilbury | 0 | Silent until they have sources |

That is 796 records. Six more were collected and left out because they are unsuitable for advice.

## Try it
Needs Python 3 and nothing else.

```
python isnad.py find "fear of leaving a job"
python isnad.py ask "should I hire a seller?"
python isnad.py check
```

- `find` searches the evidence.
- `ask` writes one file with the evidence and the rules, ready to paste into any AI chat.
- With Claude Code, open this folder and say "Convene the board: should I...".
- `site/` is the landing page. Hosted outside claude.ai, it searches the evidence but can't run the live board.

Your own decisions are saved in `private/`, which git ignores.

## What we don't know yet
- The last six test decisions averaged 11.75 out of 14, but **AI did the grading**.
- Only 4 of 53 steps and conditions were new ideas from an advisor.
- No decision has been followed to its result.

More in [tests/what-we-know.md](tests/what-we-know.md).

## Scope
**Now:** one board for business and personal decisions.
**Next:** a shared evidence base, human grading, and decisions followed for 90 days.
**Ambition:** a tested method for deciding which advice deserves trust, in any field.
**Never:** religious rulings, medical, legal or investment advice, or pretending to be a real person.

## Take part
You don't need a degree or a title. Read [CONTRIBUTING.md](CONTRIBUTING.md), then [open an issue](https://github.com/rabbybhuiyah/isnad/issues/new/choose).

Good first challenge: name one piece of famous advice you think is wrong, and say what evidence would change your mind.

## Licence
- **Code** (`isnad.py`, `board/scripts/`, `site/index.html`): [Apache 2.0](LICENSE).
- **Everything else**, including the evidence records, `site/records.json`, the board's rules and the guides: [CC BY-SA 4.0](LICENSE-CONTENT). You can share and adapt it, including commercially, if you credit Isnad, link the licence, note your changes and share your version under the same licence.

Suggested credit: "Isnad contributors, github.com/rabbybhuiyah/isnad, CC BY-SA 4.0".

These licences cover this project's own words and code. The original talks, essays and videos belong to their owners, and nothing here licenses them.

## Credits
Started by [Rabby Bhuiyan](https://rabbybhn.tech). Built with Claude, which did much of the evidence extraction and all of the grading so far.

Independent project built from public material. Records are paraphrases with links, not transcripts. The people named didn't take part and haven't endorsed it. If you're one of them and want something corrected or removed, open an issue.
