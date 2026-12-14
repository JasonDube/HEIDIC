# var

**Declarations** · Built (step 1, Dec 13 2026)

```
var NAME = VALUE;
```

Written at the top of a file, outside any function. Every action and function can read and change it. Each Play starts with the declared value.

## Remarks

- Only at the top of a file; inside a function, use `let`.
- A local can't have a global's name.

## Example

```
var score = 0;

action coin() {
    score += 10;
    remove(my);
}
```

## See also

[var my.](var_my.md) · [let](let.md)

---
[Contents](../00_contents.md)
