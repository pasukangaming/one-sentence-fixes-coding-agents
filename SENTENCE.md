# The sentence, and the failure it fixes

> When a task needs one file changed, change one file: if your diff touches a third file, stop and explain why before writing more code.

## The failure mode: scope creep by a helpful agent

A coding agent given a one-file task will often "fix" the neighbourhood too.
It renames a helper for consistency, extracts a shared util "while it is
here", tidies an import, and rewrites a test to match. None of those changes
was requested, none was reviewed with the same care as the real fix, and each
one is a fresh chance to break something the user never asked about. The
diff that lands is five files wide for a one-line bug, and the reviewer has to
untangle which hunks are the fix and which are the agent being helpful.

## Why this exact wording works as a system prompt line

- **It names a number, not a vibe.** "Keep changes minimal" is advice the
  agent can nod at and ignore. "A third file" is a tripwire it can count.
- **It allows the normal case.** Real fixes often need a second file — a
  test, a type, a caller. Two files is the grace allowance, so the rule does
  not fight legitimate work.
- **It forces justification before the act, not after.** The agent must stop
  and explain *why* before writing more code, which closes the loop agents
  otherwise skip: narrating scope changes in the summary after the diff is
  already written.
- **It is checkable by a human in seconds.** `git diff --stat` shows the file
  count; no judgement call is needed to see whether the rule was followed.

## How to use it

Paste the sentence into your system prompt or `CLAUDE.md` as-is, under the
working rules for the agent. It needs no decoding, no examples, and no
project-specific names — the count does the work.
