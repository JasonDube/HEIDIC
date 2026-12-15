# skill

**Bots** · Built (step 1, Dec 13 2026)

```
skill NAME(SETTING: float = START, ...) { ... }
```

It reads senses (ground, ground.ahead, ground.across, near.distance, near.direction) and sets what the bot does, per second (my.forward, my.turn, my.up, my.tilt, my.roll). Skills add up. No wait, no while.

## Remarks

- Save the file and the bots change within half a second.

## Example

```
skill march(speed: float = 4.0) {
    my.forward = speed;
}
```

## See also

[fuzzy](fuzzy.md) · [use](use.md)

---
[Contents](../00_contents.md)
