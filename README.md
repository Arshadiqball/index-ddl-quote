# index-ddl-quote

People copying an index statement from the migration.

The statement is copied from the migration.

The script is the gate. Claude drafts. The script accepts or rejects. Nothing is sent.

## Install

```bash
npx skills add Arshadiqball/index-ddl-quote
```

Manual:

```bash
cp -r skills/index-ddl-quote ~/.claude/skills/index-ddl-quote
```

## Command

```bash
python skills/index-ddl-quote/scripts/check.py check skills/index-ddl-quote/examples/input.json
```

## Test

```bash
python -m unittest discover -s tests -v
```

Python 3.11 or newer. The standard library is enough.

## What it does not do

It does not send, post, submit, or log into an account. The last step is a question: ship it, or change it?
