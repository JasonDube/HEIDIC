# sim

**Bots** · Built (step 1, Dec 13 2026)

```
sim NAME() { ... }
```

Every sim in the cell's own scripts starts when you press Go. No my, no you: it talks to groups with on. Its waits count simulation steps, so Go gives the same shot every time. F8 doesn't run it.

## Example

```
sim battle() {
    use follow_terrain on knights;
    wait_seconds(5);
    use march(speed: 18) on knights;
}
```

## See also

[on GROUP](on_GROUP.md) · [use](use.md)

---
[Contents](../00_contents.md)
