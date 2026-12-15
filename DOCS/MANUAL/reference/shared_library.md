# shared library

**The game** · Built (step 1, Dec 13 2026)

```
~/Documents/HEIDIC/lib
```

A folder of HEIDIC scripts written once and used by many games: a lift, a guard, a gun. A game includes one by its name, like any other script. If the game has its own file of the same name, the game's own is used.

## Remarks

- HeidicDemo uses two: characters.hd and lifts.hd.
- On the game page a shared library says **shared library** under its name.

## Example

```
// ~/Documents/HEIDIC/lib/lifts.hd
action lift() {
    ...
}

// any game's main.hd
include "lifts.hd";
```

## See also

[include](include.md) · [main.hd](main_hd.md)

---
[Contents](../00_contents.md)
