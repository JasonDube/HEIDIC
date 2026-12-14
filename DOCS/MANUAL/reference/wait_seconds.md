# wait_seconds

**Waiting and tasks** · Built (step 1, Dec 13 2026)

```
wait_seconds(SECONDS);
```

Pauses the running action or function for the given time, at least one frame. Everything else keeps running.

## Parameters

- **SECONDS** - how long: 0.5 = half a second (0 = just the next frame)

## Example

```
action blinker() {
    while true {
        my.visible = 0;
        wait_seconds(0.5);
        my.visible = 1;
        wait_seconds(0.5);
    }
}
```

## See also

[wait](wait.md) · [time](time.md)

---
[Contents](../00_contents.md)
