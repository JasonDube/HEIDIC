# loop_sound

**Sound** · Built (step 1, Dec 13 2026)

```
loop_sound(NAME, my);
```

For fire, wind, machines and music. From an object (`my`, `you`, `player`) or, with no object, everywhere (music). Takes a volume last, like play_sound. Ends by itself when its object is removed or Play ends.

## Remarks

- One loop of each sound per object: calling it again changes nothing.

## Example

```
action campfire() {
    loop_sound(crackle, my);
    while true { wait(1); }
}
```

## See also

[stop_sound](stop_sound.md) · [play_sound](play_sound.md)

---
[Contents](../00_contents.md)
