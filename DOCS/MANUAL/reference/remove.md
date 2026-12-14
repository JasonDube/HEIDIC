# remove

**My object** · Built (step 1, Dec 13 2026)

```
remove(my);
```

Takes the object out of the game: hidden, nothing bumps into it, and every task it has ends, including the one calling `remove`. Nothing can point at it afterwards. In LIME it comes back when Play ends.

## Remarks

- Step 1 removes only `my`. Removing other objects (`remove(you)`) comes with `you`.

## Example

```
action short_lived() {
    wait_seconds(3);
    remove(my);
}
```

## See also

[my.visible](my_visible.md) · [task](task.md)

---
[Contents](../00_contents.md)
