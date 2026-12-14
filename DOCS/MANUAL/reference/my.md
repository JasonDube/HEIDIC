# my

**My object** · Built (step 1, Dec 13 2026)

```
my
```

Inside an action, `my` is the object that has it. In a function, `my` is the caller's object. Read and change it through its values: `my.x`, `my.pan`, `my.ambient` and the rest.

## Remarks

- `main` has no `my`.
- Everything a script changes on an object goes back as it was when Play ends.

## Example

```
action lift() {
    my.y += 10;          // up 10 ft
}
```

## See also

[my.x my.y my.z](my_xyz.md) · [my.pan my.tilt my.roll](my_angles.md) · [my.scale](my_scale.md) · [my.ambient](my_ambient.md) · [my.visible](my_visible.md) · [remove](remove.md)

---
[Contents](../00_contents.md)
