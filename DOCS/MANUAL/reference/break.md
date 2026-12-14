# break

**Flow** · Built (step 1, Dec 13 2026)

```
break;
```

Jumps out of the nearest `while`; the code after the loop carries on.

## Example

```
while true {
    my.y += 5 * dt;
    if my.y > 100 { break; }
    wait(1);
}
print("up");
```

## See also

[while](while.md) · [return](return.md)

---
[Contents](../00_contents.md)
