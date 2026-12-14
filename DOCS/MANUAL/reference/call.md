# calling a function

**Program structure** · Built (step 1, Dec 13 2026)

```
NAME();
```

Runs the function now, with the same `my`. If it ends without waiting, the caller simply carries on. If it reaches a `wait`, it pauses, the caller carries on at once, and from then on the two run side by side, one step each frame. This is how one object does two things at once.

## Remarks

- A function started from an action stops with it: when the object is removed, or when the action restarts after a script save.
- Calling a name that doesn't exist puts a red line on screen; the caller carries on.

## Example

```
action bobber() {
    blink();                 // starts blinking, then carries on here
    while true {
        my.y += sin(time * 180) * 2 * dt;
        wait(1);
    }
}
```

## See also

[fn](fn.md) · [wait](wait.md)

---
[Contents](../00_contents.md)
