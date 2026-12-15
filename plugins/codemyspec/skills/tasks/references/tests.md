# Writing the browser tests

Each stage's `done_when` is what one test proves: do what it says the person
does, and assert what it says they see, in its exact words.

- Find things the way a person does: by role, by label, by the words on the
  page.
- Go through the pages alone: sign in through the sign-in page, and make
  what a stage needs through the app's own forms.
- After anything that changes the page, assert something of the new page
  before acting on it. No fixed sleeps.
- A journey's tests run in the order of its stages, from an empty database.
  A stage may rely on the stages before it. A journey that comes `after`
  another makes what it needs itself.
