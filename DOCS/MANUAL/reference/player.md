# player

**Keys, mouse and player** · Built (step 1, Dec 13 2026)

```
player.x  player.y  player.z  player.pan  player.tilt
```

Where the player's feet are (in feet) and which way they face (`pan`) and look up or down (`tilt`), in degrees. The eyes are 5½ feet above the feet. Works anywhere while Play is on, in `main` too.

## Remarks

- Read-only in this part: setting player.x is a mistake, shown in red.
- When the player walks into an object, you in its on hit is the player.

## Example

```
my.pan = player.pan;     // a bullet flies where the player looks
my.tilt = player.tilt;
```

## See also

[you](you.md) · [create](create.md)

---
[Contents](../00_contents.md)
