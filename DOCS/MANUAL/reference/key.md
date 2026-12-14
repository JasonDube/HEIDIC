# key.

**Keys, mouse and player** · Built (step 1, Dec 13 2026)

```
key.NAME
```

Reads a key right now: `true` while it's held, `false` when it isn't. Read it in a loop with `wait(1)` for things that go on while a key is down. The names: `a`-`z`, `n0`-`n9` (the number keys), `space` `enter` `tab` `backspace` `shift` `ctrl` `alt`, `up` `down` `left` `right`, `f1`-`f12` (not F8), `mouse_left` `mouse_right` `mouse_middle`.

## Remarks

- Two keys as a number: (key.i - key.k) is 1, 0 or -1.
- The walk's keys (W A S D, Space, Shift, F) can be read too.
- Esc and F8 belong to LIME.

## Example

```
while true {
    if key.up { my.y += 4 * dt; }    // rises while the up arrow is held
    wait(1);
}
```

## See also

[on key](on_key.md) · [mouse.move_x mouse.move_y](mouse_move.md)

---
[Contents](../00_contents.md)
