# run_to

**Mannequins** · Built (step 1, Dec 13 2026)

```
run_to(TARGET);
```

Like walk_to, at a run. He drops to a walk for the last 13 feet so he stops where he's sent, not a stride past.

## Parameters

- **TARGET** - where to: an object's name in quotes ("Well"), player, you, or x and z in feet (40, -12).

## Remarks

- Running into a low box or a wall, he jumps or vaults it at a run - the jump is picked by his speed.

## Example

```
action chaser() {
    while true {
        run_to(player);
        wait_seconds(1);
    }
}
```

## See also

[walk_to](walk_to.md) · [sit_on](sit_on.md)

---
[Contents](../00_contents.md)
