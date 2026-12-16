# Specialists, proof and council

> **Language:** the prompts and cases are in **Brazilian Portuguese**, the language they were
> written and measured in. Translating them changes what was measured, so an English version
> belongs to whoever measures it: `prove.py` does not care which language the cases are in.
> The commands are in English; the council answers in the language of its prompts.

Three pieces that work alone or together:

| piece | what it does |
|---|---|
| `<name>/essencia.md` + `manual.md` | a senior of one area: the essence (up to 3,400 characters) goes in the prompt; the manual (up to 350 lines) is searched by heading, never read whole |
| [`prove.py`](prove.py) | answers the same cases with and without the specialist, has a stronger model grade both blind, and prints the gain |
| [`council.py`](council.py) | five advisers with different biases judge an idea without seeing each other; the two furthest apart answer each other; a moderator closes |

## Specialists

Measured on 2026-12-16 with Sonnet answering and Opus grading, 6 answers per case and side, two
invented cases each ([`cases.json`](cases.json)), scores from 0 to 10:

| specialist | area | with | plain | gain |
|---|---|---|---|---|
| [`frontend`](frontend/essencia.md) | React and TypeScript on the web: state, data fetching, forms, performance | 8.7 | 7.4 | **+1.2** |
| [`ux`](ux/essencia.md) | flows, errors, field use, research with people | 8.4 | 7.2 | **+1.2** |

**The bar is one point above the plain model.** A specialist below it stays out of this folder,
however good its text looks: a prompt that does not change the answer only costs tokens. A third
candidate, for quality and tests, gained 0.6 and was left out.

What the number does not say: two cases are few. An earlier run of these same cases gave `frontend`
+1.6, so expect a few tenths of noise; on a different set of cases the same three specialists gained
between 0.5 and 1.0, in another order. The grader is a model too, and the gain is
in written advice, not in code that runs. Write cases from your own work before you trust it.

## Use a specialist

```bash
S=$PWD/specialists/frontend    # from the root of this repo
(cd ~/my-project && claude --append-system-prompt "$(cat "$S/essencia.md") Pasta do manual: $S" --add-dir "$S")
```

In a kitchen, give the task one specialist, the one of the area where a mistake would hurt most.
Keep what is yours (commands, paths, past incidents) in a separate file that is not published;
the essence and the manual stay generic so the measure keeps its meaning.

## Write your own

1. Write two or more cases in `cases.json` **first**: a real-looking request with a wrong premise,
   at least three expected points, and the fatal answer. Do not edit them after seeing results.
2. Write `essencia.md` (how this person decides, when to stop, how to disagree) and `manual.md`
   (the facts, under headings the specialist can grep).
3. `python3 specialists/prove.py <name> --reps 6`. Below the margin, change the prompt or drop it.
   Two cases at 6 repetitions are 24 answers and 48 model calls.

## Council

```bash
python3 specialists/council.py "replace our spreadsheet with an app" --context notes.md --minutes minutes.md
python3 specialists/council.py --members
```

Eight model calls, plus one for each answer sent back for praising. It is meant to disagree with you: praise is sent back to be
rewritten, the summary has to name the weakest premise, and it ends with the smallest test that
answers the main doubt, with a number, a deadline and the signal to give up.

All advisers are the same model underneath, so five of them agreeing is weak evidence. Use it to
find the objection you missed, not to approve a decision.

## Cost and data

Both scripts call the `claude` CLI on your own login, in an isolated session: own system prompt, no
user settings, no MCP servers, only `Read` and `Grep`, inside a temporary copy of the specialist
folder: reads outside it are refused. This does not hold if your organization's managed settings allow
more. What you write in the idea, in `--context` or in a case goes to the model: keep secrets and personal
data out of it.
