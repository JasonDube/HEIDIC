# dt

**Time** · Built (step 1, Dec 13 2026)

```
dt
```

How long the last frame took, in seconds (about 0.017 at 60 frames a second). Multiply speeds by it so they are per second, whatever the frame rate: `50 * dt` = 50 a second.

## Remarks

- Never more than 0.1, so a long pause doesn't make things jump.
- GameStudio's `time` counted sixteenths of a second; HEIDIC's `dt` is plain seconds.

## Example

```
my.pan += 90 * dt;    // 90 degrees a second, fast PC or slow
```

## See also

[time](time.md) · [wait](wait.md)

---
[Contents](../00_contents.md)
