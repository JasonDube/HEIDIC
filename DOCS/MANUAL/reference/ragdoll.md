# ragdoll

**Physics** · Built (step 1, Dec 13 2026)

```
ragdoll(my);   ragdoll(my, you);
```

With you, it's knocked the way you was moving, where you struck. Its joints bend like a body's, built from its skeleton. It stays down until Play ends.

## Remarks

- Needs a character with bones - a model with only recorded clips has none.

## Example

```
on hit { stop on hit; ragdoll(my, you); remove(you); }
```

## See also

[blast](blast.md) · [play_anim](play_anim.md)

---
[Contents](../00_contents.md)
