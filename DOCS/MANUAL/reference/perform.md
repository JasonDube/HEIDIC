# perform

**Mannequins** · Built (step 1, Dec 13 2026)

```
perform("CLIP");
```

CLIP is a clip made from words (Rigging > MotionBricks > Make a clip from words), named by its words as the clip list shows them, without the (try N). The AI walks him into the clip's first pose, the clip plays just as it was made, from where he stands and facing the way he faces, and then the AI takes him on from its last pose - idle, or walking to his next order.

## Parameters

- **CLIP** - the clip's words in quotes. The first try is used; for another add its number: "a person waves hello with the right hand_01" is try 2. NVIDIA's own clips by their file names work too.

## Remarks

- Make the clips ahead of time: making one takes Kimodo about half a minute, too slow for the middle of a game.
- A clip that travels (a backflip, a walk) moves him too: he ends where the clip leaves him.
- No clip by that name: a red line, and the action goes on.
- Seated: he gets off the seat at once and does it.

## Example

```
walk_to("Console");
perform("a person presses buttons on a panel");
sit_on("Chair");
```

## See also

[walk_to](walk_to.md) · [sit_on](sit_on.md) · [play_anim](play_anim.md)

---
[Contents](../00_contents.md)
