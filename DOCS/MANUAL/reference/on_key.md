# on key

**Keys, mouse and player** · Built (step 1, Dec 13 2026)

```
on key NAME { ... }
```

An `on` block for a key: holding the key doesn't repeat it. In an action, every object with that action reacts; in `main`, the block lasts all game.

## Remarks

- stop on key NAME; switches it off.
- To react only on the object being looked at, use on click.

## Example

```
fn main(): void {
    on key mouse_left {
        create(bullet, player.x, player.y + 5, player.z, bullet_fly);
    }
}
```

## See also

[key.](key.md) · [click](click.md) · [on](on.md) · [stop on](stop_on.md)

---
[Contents](../00_contents.md)
