---
name: index-ddl-quote
description: "Checks that an index statement is copied from the migration. Use when reviewing an index."
license: MIT
---

# Index statement

The statement is copied from the migration.

This is for People copying an index statement from the migration. The script is the gate. Fix the draft until `pass` is true. Do not send, post, file, or submit it.

## Ask for

Paste the spec, schema, or allow list first. The draft may use only names and numbers copied from it.

Do not invent numbers, names, dates, or quotes. If an input is missing, ask for it.

## Draft

Use this shape. The file `examples/input.json` is a passing example.

```json
{
  "page": "create index invoices_customer_idx on invoices (customer_id)",
  "line": "invoices_customer_idx",
  "anchor": "invoices",
  "draft": "Apply invoices_customer_idx from the migration."
}
```

## Check

From this skill directory:

```bash
python scripts/check.py check input.json
```

Read `pass` and `violations`. If `pass` is false, change the draft and run the script again. Do not delete a violation to make it pass.

## Show this, then stop

Show the draft and the spec line it came from. Do not deploy, merge, or run it against production.

Ask: Ship it, or change it?
