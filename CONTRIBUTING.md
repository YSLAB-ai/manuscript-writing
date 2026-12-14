# Contributing

Thank you for improving `manuscript-writing`.

## What Helps

- Sharper checklist items for everyday scientific and academic writing (manuscripts, LaTeX/Markdown drafts, proposals, captions, and reviewer rebuttals).
- Better examples that preserve technical meaning and avoid unsupported facts.
- Compatibility fixes for Codex, Claude Code, Antigravity, OpenClaw, or other `SKILL.md`-based agents.
- Documentation improvements that make installation or usage clearer.

## Contribution Rules

- Support factual additions and corrections with evidence. When an example retains an unresolved author claim, identify what needs verification.
- Do not add fabricated citations, benchmarks, novelty claims, or domain claims.
- Keep examples clearly labeled as examples unless they are backed by citations, and specify which inputs are supplied when showing quantitative or boundary-condition edits.
- Preserve the three public modes (`revision` applies edits, `review` provides suggestions without altering prose, `draft` builds prose from notes using `[TODO]` placeholders for missing facts) and non-destructive file rules (new `-revised` / `-reviewed` copies for `.docx`/`.pdf` and non-Git files; in-place edits by default for Git-tracked `.tex`/`.md` files in `revision` or `draft` mode).
- Keep `SKILL.md` concise and place detailed rubric items in `references/`.

## Validation

Before opening a pull request, validate the skill from the repository root:

```bash
python3 scripts/quick_validate.py .
```

This checks `SKILL.md` frontmatter, internal Markdown links and anchors, and that `README.md` lists every tracked file under `## Repository Layout`. Update [CHANGELOG.md](CHANGELOG.md) for user-visible changes.

## Pull Requests

In the pull request description, include:

- What changed.
- Why the change improves the skill.
- How you validated it.
- Any factual claims that still need verification.
