# fuzzy

**Bots** · Built (step 1, Dec 13 2026)

```
fuzzy SENSE in LO..HI { NAME => VALUE, ... }
```

Only in a skill. Ground halfway between 'on it' (0) and 'above' (300) gives 150.

## Example

```
my.up = fuzzy ground in -10.0..10.0 { below => -300.0, on_it => 0.0, above => 300.0 };
```

## See also

[skill](skill.md)

---
[Contents](../00_contents.md)
