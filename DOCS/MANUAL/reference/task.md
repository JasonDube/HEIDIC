# task

**Waiting and tasks** · Built (step 1, Dec 13 2026)

```
task (a word, not a command)
```

Every running action or function is a task. A task holds three things: its object (`my`), its place in the script, and its local values. Each frame Nitro runs every task, in order, up to its next `wait` (the scheduler). A task ends when its code ends, at `return`, when its object is removed, or when Play ends.

## Remarks

- Tasks cost almost nothing while they wait: thousands are fine.

## Example

```
5 boxes with rotator  ->  5 tasks
1 box with bobber     ->  2 tasks (bobber + the blink it started)
main                  ->  1 task (until it ends)
```

## See also

[wait](wait.md) · [action](action.md) · [remove](remove.md)

---
[Contents](../00_contents.md)
