# let

**Program structure** · Built (step 1, Dec 13 2026)

```
let NAME = VALUE;
```

Makes a local value: a number that belongs to this one running copy of the function. Its value is kept across every `wait`. Change it later with `=`, `+=`, `-=`, `*=`, `/=`.

## Remarks

- `let n;` with no value starts at 0.
- A type is allowed and ignored for now: `let speed: f32 = 5.0;`.
- `var` is accepted as another spelling of `let` in step 1; from step 2, `var` is only for globals at the top of a file.
- A local made inside `{ }` is known only inside them.

## Example

```
action counter() {
    let n = 0;
    while true {
        n += 1;
        print("frames", n);
        wait(1);
    }
}
```

## See also

[assignment](assignment.md) · [my](my.md)

---
[Contents](../00_contents.md)
