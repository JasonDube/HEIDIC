# load_cell

**Cells** · Built (step 1, Dec 13 2026)

```
load_cell("NAME");
```

Opens `<project>/cells/NAME.cell`. Only the name is written, with no folder and no `.cell`, so the game works on any computer. Every object in it with an action starts its action once it's open.

## Parameters

- **NAME** - the cell's name in quotes

## Remarks

- In LIME: if that cell is already open, nothing happens. If nothing else is open, it opens. If another scene is open, LIME doesn't throw it away (it keeps no unsaved mark): the open scene plays as it is and a line says so.
- No such cell: a red line says so and the game carries on.

## Example

```
fn main(): void {
    load_cell("damage");    // cells/damage.cell
}
```

## See also

[main](main.md) · [main.hd](main_hd.md)

---
[Contents](../00_contents.md)
