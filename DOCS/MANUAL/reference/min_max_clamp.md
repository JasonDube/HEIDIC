# min max clamp

**Maths** · Built (step 1, Dec 13 2026)

```
min(A, B)   max(A, B)   clamp(X, LO, HI)
```

`min` gives the smaller of two numbers, `max` the bigger. `clamp` keeps X between LO and HI.

## Example

```
my.y = clamp(my.y, 0, 50);       // never below 0 or above 50 ft
let speed = min(speed + 1, 20);
```

---
[Contents](../00_contents.md)
