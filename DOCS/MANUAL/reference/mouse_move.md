# mouse.move_x mouse.move_y

**Keys, mouse and player** · Built (step 1, Dec 13 2026)

```
mouse.move_x   mouse.move_y
```

Sideways (`move_x`, right is +) and up and down (`move_y`, down is +). In Play the mouse still turns the view as well.

## Example

```
if key.mouse_right {
    my.pan -= mouse.move_x * 0.2;    // steer with the mouse while the right button is held
}
```

## See also

[key.](key.md)

---
[Contents](../00_contents.md)
