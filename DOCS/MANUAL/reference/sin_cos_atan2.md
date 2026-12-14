# sin cos atan2

**Maths** · Built (step 1, Dec 13 2026)

```
sin(DEGREES)   cos(DEGREES)   atan2(Y, X)
```

`sin` and `cos` take degrees, like GameStudio. `atan2(y, x)` gives the angle, in degrees, of the direction (x, y).

## Example

```
action circler() {
    let cx = my.x;
    let cz = my.z;
    while true {
        my.x = cx + 10 * cos(time * 90);   // a circle 10 ft out, once every 4 seconds
        my.z = cz + 10 * sin(time * 90);
        wait(1);
    }
}
```

## See also

[time](time.md) · [my.pan my.tilt my.roll](my_angles.md)

---
[Contents](../00_contents.md)
