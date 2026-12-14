# if

**Flow** · Built (step 1, Dec 13 2026)

```
if CONDITION { ... } else if CONDITION { ... } else { ... }
```

Runs the first block if the condition is not 0; otherwise the `else` block, if there is one. `else if` chains choices.

## Example

```
if my.y > 50 {
    my.ambient = 100;
} else if my.y > 20 {
    my.ambient = 50;
} else {
    my.ambient = 0;
}
```

## See also

[while](while.md) · [operators](operators.md)

---
[Contents](../00_contents.md)
