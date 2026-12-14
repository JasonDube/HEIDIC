# blocked

**Events** · Planned (not built yet)

```
on blocked { ... }
```

Happens when `move` stops my object at part of the cell rather than at another object. There's no `you`.

## Example

```
on blocked {
    remove(my);     // a bullet that hit a wall
}
```

## See also

[on](on.md) · [hit](hit.md) · [move](move.md)

---
[Contents](../00_contents.md)
