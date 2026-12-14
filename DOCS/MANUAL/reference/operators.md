# operators

**Maths** · Built (step 1, Dec 13 2026)

```
+  -  *  /  %     <  >  <=  >=  ==  !=     &&  ||  !
```

`+ - * /` as usual, `%` the remainder. Comparisons give 1 (true) or 0 (false). `&&` = and, `||` = or, `!` = not. Brackets `( )` group. Order: `* / %` before `+ -`, then comparisons, then `&&`, then `||`.

## Remarks

- Dividing by 0 gives 0 (no crash).
- Both sides of `&&` and `||` are always worked out.

## Example

```
if my.y > 10 && my.visible == 1 { ... }
let left = 100 % 7;      // 2
```

## See also

[if](if.md) · [while](while.md)

---
[Contents](../00_contents.md)
