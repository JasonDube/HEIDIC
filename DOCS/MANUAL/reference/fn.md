# fn

**Program structure** · Built (step 1, Dec 13 2026)

```
fn NAME(): void { ... }
```

Defines a function. Call it by writing its name with brackets: `blink();`. It runs with the caller's `my`. It runs straight away; if it reaches a `wait`, it carries on by itself, beside the code that called it (see the call page).

## Remarks

- `: void` after the brackets is optional for now.
- `function` is accepted as another spelling of `fn`.
- Values in and out (`fn hurt(amount)`, returning a number) come later.

## Example

```
fn blink(): void {
    while true {
        my.ambient = 80;
        wait_seconds(0.25);
        my.ambient = -40;
        wait_seconds(0.25);
    }
}
```

## See also

[calling a function](call.md) · [action](action.md) · [return](return.md)

---
[Contents](../00_contents.md)
