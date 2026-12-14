# on

**Events** · Built (step 1, Dec 13 2026)

```
on EVENT { ... }
```

Written inside an action. Reaching the block switches it on; from then on, every time the event happens the block runs as its own task beside the action, with the same `my`. It can `wait`. While it's still running, the same event is skipped (one at a time).

## Remarks

- Put on blocks at the top of the action, so they're on from the start.
- No block, no reaction - there are no enable flags.
- When the action ends, its on blocks end too.

## Example

```
action guard() {
    on hit {
        my.health -= 25;
    }
    while my.health > 0 { wait(1); }
    remove(my);
}
```

## See also

[hit](hit.md) · [blocked](blocked.md) · [you](you.md) · [stop on](stop_on.md)

---
[Contents](../00_contents.md)
