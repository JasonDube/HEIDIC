# assignment

**Program structure** · Built (step 1, Dec 13 2026)

```
NAME = VALUE;   NAME += VALUE;   (also -=  *=  /=)
```

`=` sets a value. `+=` adds to it, `-=` takes away, `*=` multiplies, `/=` divides. Works on locals (`let`) and on `my.` values.

## Example

```
let speed = 10;
speed *= 2;          // 20
my.pan += 90 * dt;   // turn 90 degrees a second
my.ambient = 0;
```

## See also

[let](let.md) · [my](my.md)

---
[Contents](../00_contents.md)
