# Taking part

Four ways to help, each with its own issue form:

1. **Add a source.** A public talk, essay or study, with a link.
2. **Challenge a record.** Quote its id, such as `NR-E028`, and say what is misread, stretched or missing.
3. **Grade an answer.** Score it before you read anyone else's score.
4. **Report a result.** What did you decide with the board, and what happened? Leave out private details, because issues are public.

## What makes a good record
Records live in `board/references/advisors/<name>/evidence.jsonl`, one per line. Each needs:

- who is speaking: the advisor, a named guest, or `unclear`
- the claim, paraphrased in your own words
- the exact place in the source
- **its limits:** what the claim does not show
- topic tags and a confidence level

## Rules
- No source, no record.
- Don't paste transcripts, long quotes or paid material. Link to them.
- Label a guest's idea as the guest's.
- Keep contradictions. Don't smooth them over.
- Being said on a podcast doesn't make a health or science claim true. Mark it as needing outside checks.
- Criticise claims, not people. Never diagnose anyone.
- No religious rulings, and nothing about private individuals.

## Licence of your contribution
By contributing, you agree that your code is shared under [Apache 2.0](LICENSE) and everything else under [CC BY-SA 4.0](LICENSE-CONTENT). Only send work you have the right to share.

Run `python isnad.py check` before you send a pull request.
