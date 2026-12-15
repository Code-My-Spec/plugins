# Journey file

One file for each journey, `.code_my_spec/journeys/<slug>.yml`:

```yaml
title: A member borrows a book and brings it back
slug: lending
priority: P1
after: [catalogue]
stages:
  - id: lend-book
    name: Lend a book
    done_when: >-
      On a book's page, "Lend" with a member chosen under "Borrower" and
      "Confirm loan" shows "On loan to" and the member's name.
  - id: lend-refused
    name: A book on loan cannot be lent again
    done_when: >-
      A book that is on loan shows "Return" and no "Lend".
```

- `slug` is the file's name, lower case with hyphens.
- `priority` is P1 for what matters most, then P2, P3.
- `after` lists the slugs of the journeys that must be built first.
- `stages` are in the order a person would do them. Each `id` is unique in
  its journey and never changes once tests are written for it.
- `done_when` is one sentence saying exactly what the person does and sees,
  with the words on the page in quotation marks.
