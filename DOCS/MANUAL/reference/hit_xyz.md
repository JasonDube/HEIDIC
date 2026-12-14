# hit.x hit.y hit.z

**Events** · Built (step 1, Dec 13 2026)

```
hit.x  hit.y  hit.z
```

Inside `on hit`: the point where the two objects touched, in the same feet as `my.x/y/z` (y up).

## Example

```
on hit {
    let height = hit.y - my.y;   // how far up from my feet
    if height > 5.5 { print("head"); }
}
```

## See also

[hit](hit.md) · [my.x my.y my.z](my_xyz.md)

---
[Contents](../00_contents.md)
