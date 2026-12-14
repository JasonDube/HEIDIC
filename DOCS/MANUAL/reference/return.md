# return

**Program structure** · Built (step 1, Dec 13 2026)

```
return;
```

Stops the running function or action at once. In an action, the object keeps standing there but does nothing more.

## Remarks

- Returning a value comes later.

## Example

```
action guard() {
    if my.visible == 0 {
        return;          // hidden guards do nothing
    }
    ...
}
```

## See also

[break](break.md) · [fn](fn.md)

---
[Contents](../00_contents.md)
