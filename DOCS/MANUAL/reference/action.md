# action

**Program structure** · Built (step 1, Dec 13 2026)

```
action NAME() { ... }
```

Defines an action. You give it to objects in LIME's **Attributes > Action** tab. When Play starts, every object with that action gets its own running copy (a task), with `my` set to that object.

## Remarks

- The action an object has is saved in its cell (and copies take their master's).
- Each object runs its own copy, with its own local values.
- Saving the script during Play restarts the changed action from its top; objects stay where they are.
- Values in the brackets (`action patrol(speed)`) come later.

## Example

```
// give it to a box: Attributes > Action > rotator
action rotator() {
    while true {
        my.pan += 50 * dt;   // turn 50 degrees a second
        wait(1);
    }
}
```

## See also

[fn](fn.md) · [my](my.md) · [wait](wait.md) · [Attributes > Action](attributes_action.md)

---
[Contents](../00_contents.md)
