# play_sound

**Sound** · Built (step 1, Dec 13 2026)

```
play_sound(NAME);   play_sound(NAME, my);   play_sound(NAME, my, 50);
```

Plays a sound declared with `sound` once, and the script carries on at once. With `my`, `you` or `player` after the name, it comes from where that object is: loud close by, quiet far away, left or right ear by where it is. Without one, it's heard the same everywhere. A number last is the volume, 0 to 100 (up to 200 allowed).

## Remarks

- Each call is a new copy: shots overlap. Up to 32 at once.
- Full loudness within 10 feet, silent at 300.
- The sound stays where it started, even if the object moves on.

## Example

```
sound gunshot = "gunshot.wav";

on key mouse_left {
    play_sound(gunshot, 50);    // half volume, heard everywhere
}
```

## See also

[sound](sound.md) · [loop_sound](loop_sound.md) · [stop_sound](stop_sound.md)

---
[Contents](../00_contents.md)
