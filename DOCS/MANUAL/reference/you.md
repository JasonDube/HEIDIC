# you

**Events** · Built (step 1, Dec 13 2026)

```
you.NAME
```

Inside an `on` block, `you` is the other object. In an action started by `create`, `you` is the object that created it. It reads and changes like `my`: built-in values and any `var my.` value. After `remove(you)` its last values can still be read.

## Remarks

- Anywhere else, using you is a mistake, shown in red.
- When the player walks into me, you is the player: you.x, you.y, you.z are where it stands. A script can't move or remove the player yet.

## Example

```
on hit {
    my.health -= you.damage;
    remove(you);
}
```

## See also

[my](my.md) · [on](on.md) · [create](create.md)

---
[Contents](../00_contents.md)
