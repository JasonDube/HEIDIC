# play_anim

**Animation** · Built (step 1, Dec 13 2026)

```
play_anim("NAME");   play_anim("NAME", SPEED);
```

Plays the clip at the speed it was made (or SPEED percent: 50 half, 200 double), and the script carries on at once. When it ends, the last frame stays. Starting another clip stops this one, straight away.

## Remarks

- The name is in quotes: it comes from the model file. A wrong one is red in Play, with the names the model has.
- wait_anim() waits for it to finish.

## Example

```
on hit {
    play_anim("head");    // reels back
}
```

## See also

[loop_anim](loop_anim.md) · [wait_anim](wait_anim.md) · [animate](animate.md)

---
[Contents](../00_contents.md)
