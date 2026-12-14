# my.scale

**My object** · Built (step 1, Dec 13 2026)

```
my.scale
```

Sets the object's size, the same in every direction. 2 = twice as big, 0.5 = half.

## Remarks

- Reading it gives the object's width-wise scale.

## Example

```
action grow() {
    while my.scale < 3 {
        my.scale += 0.5 * dt;
        wait(1);
    }
}
```

## See also

[my](my.md)

---
[Contents](../00_contents.md)
