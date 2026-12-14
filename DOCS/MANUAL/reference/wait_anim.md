# wait_anim

**Animation** · Built (step 1, Dec 13 2026)

```
wait_anim();
```

A wait like wait_seconds: other tasks keep running. On a looping clip, waits for the end of the current loop. With no clip playing, doesn't wait.

## Example

```
play_anim("head");
wait_anim();
play_anim("leg");
```

## See also

[play_anim](play_anim.md) · [wait](wait.md)

---
[Contents](../00_contents.md)
