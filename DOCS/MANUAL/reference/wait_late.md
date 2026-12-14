# wait_late

**Waiting and tasks** · Built (step 1, Dec 13 2026)

```
wait_late();
```

Like `wait(1)`, but next frame this task runs after all the others. Use it for anything that must see where everything ended up this frame, such as a camera following the player (GameStudio's `proc_late`).

## Remarks

- Each `wait_late()` counts for one frame; a plain `wait` puts the task back in the normal order.

## Example

```
action follower() {
    while true {
        // the others have all moved by now
        wait_late();
    }
}
```

## See also

[wait](wait.md) · [task](task.md)

---
[Contents](../00_contents.md)
