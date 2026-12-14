# stop on

**Events** · Built (step 1, Dec 13 2026)

```
stop on EVENT;
```

Later events of that kind do nothing (GameStudio's `my.event = null`). Reaching the `on` block again switches it back on.

## Example

```
on hit {
    stop on hit;     // the first bullet only
    print("got me");
}
```

## See also

[on](on.md)

---
[Contents](../00_contents.md)
