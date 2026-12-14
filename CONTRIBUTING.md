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
- Preserve all three modes. Revision applies supported edits, review leaves the body unchanged, and draft uses explicit placeholders for necessary missing facts.
- Protect source files and existing outputs. Default to in-place edits only for tracked plain-text targets. Preserve untracked originals, notes, and Office or PDF sources.
- Test changes against both sides of the relevant decision, such as first use and later reuse of a term. Keep unpublished material and local paths out of public examples.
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
