# sit_on

**Mannequins** · Built (step 1, Dec 13 2026)

```
sit_on("SEAT");
```

SEAT is an object made a Seat in Rigging > MotionBricks > Smart objects. He walks over, turns and sits, and the action goes on once he's in the sitting loop. A bot sits only on the seat he's told to: walking past another seat doesn't catch him.

## Parameters

- **SEAT** - the seat's name in quotes, or you.

## Remarks

- An object that isn't a Seat is a red line: select it and pick Seat in Smart objects.

## Example

```
sit_on("Bench");
wait_seconds(5);
stand_up();
```

## See also

[stand_up](stand_up.md) · [walk_to](walk_to.md)

---
[Contents](../00_contents.md)
