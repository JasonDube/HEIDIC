# my.x my.y my.z

**My object** · Built (step 1, Dec 13 2026)

```
my.x   my.y   my.z
```

The object's position in the world, in **feet**. **y is up**, as LIME shows it (GameStudio's z up is y here).

## Example

```
action rise() {
    let start = my.y;
    while my.y < start + 20 {     // up 20 ft
        my.y += 4 * dt;          // 4 ft a second
        wait(1);
    }
}
```

## See also

[my](my.md) · [dt](dt.md)

---
[Contents](../00_contents.md)
