# wait

**Waiting and tasks** · Built (step 1, Dec 13 2026)

```
wait(FRAMES);
```

Pauses the running action or function and lets all the others run. It carries on from the next line after the given number of frames. `wait(1)` = next frame, the heart of every `while true` loop. Local values and `my` are kept.

## Parameters

- **FRAMES** - how many frames to pause: 1 or more (0 or less counts as 1; 2.6 counts as 3)

## Remarks

- While you wait, other tasks may change global things and other objects. Your locals and `my` stay yours.
- For a wait in seconds, use `wait_seconds` (GameStudio's `wait(-0.5)` trick isn't used in HEIDIC).

## Example

```
action rotator() {
    while true {
        my.pan += 50 * dt;
        wait(1);           // done for this frame
    }
}
```

## See also

[wait_seconds](wait_seconds.md) · [wait_late](wait_late.md) · [task](task.md) · [dt](dt.md)

---
[Contents](../00_contents.md)
