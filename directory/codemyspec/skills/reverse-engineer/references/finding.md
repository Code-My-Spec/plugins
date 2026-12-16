# Finding everything an app does

A stage says what a person does and sees, never how the code does it. Someone
who has never seen the code could rebuild the app from the journeys and a
user could not tell the two apart.

Go through each of these and put every one found into a stage:

- **Every page and every link to it**: the menu, and what a page shows when
  there is nothing yet.
- **Every form**: each field by its label, which are required, what a
  select offers, the button, and what the person sees after sending it.
- **Every refusal**: what happens with a required field left empty, a
  duplicate, a wrong password, a page opened by someone not signed in or
  not allowed. The words of the message, in quotation marks.
- **Every list**: what each row shows, the order, what search and filters
  match, what counts and totals are shown and how they are worked out.
- **Every change of state**: the steps a thing moves through, by their
  names, who can move it, and what else changes when it does.
- **Everything that depends on the date or on who is signed in**: what is
  due today, what is overdue, what only an owner or an admin sees.
- **Every change and removal**: what editing changes, what deleting asks
  first, and what happens to the things that belonged to it.
- **What one person's doing shows to another**: an invitation, an
  assignment, a note someone else reads.

Words:

- The words on the page are copied exactly, in quotation marks: a link, a
  button, a label, a heading, a message.
- Things carry the app's own names for them, the same name every time.
- One stage, one thing proved. A rule and its refusal are two stages.

A rule found in the code that no page lets a person reach is left out of
the journeys and listed in `found.md`.
