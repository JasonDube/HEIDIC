# walk_to

**Mannequins** · Built (step 1, Dec 13 2026)

```
walk_to(TARGET);
```

My mannequin walks to the target and the action waits until he's within 2 feet of it (3 feet of a person) - like wait_anim, other tasks keep running. The AI makes every step: he turns, speeds up, slows down as he arrives, and jumps, vaults or ducks any smart object (Rigging > MotionBricks > Smart objects) on his way.

## Parameters

- **TARGET** - where to: an object's name in quotes ("Well"), player, you, or x and z in feet (40, -12).

## Remarks

- Only a MotionBricks mannequin walks this way: any other object gets a red line. A mannequin with an action is a bot; the first one without is the player.
- A target that moves (player, you, a moving object) is followed until he reaches it.
- He passes through people and things that aren't smart objects: there's no bumping yet.
- A new order (walk_to, run_to ...) from another task of his replaces this one; this one then stops waiting.

## Example

```
action errands() {
    walk_to("Well");
    walk_to(40, -12);      // x, z in feet
    walk_to(player);
}
```

## See also

[run_to](run_to.md) · [sit_on](sit_on.md) · [stand_up](stand_up.md) · [perform](perform.md) · [wait_anim](wait_anim.md)

---
[Contents](../00_contents.md)
