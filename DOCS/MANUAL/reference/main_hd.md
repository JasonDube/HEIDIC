# main.hd

**Program structure** · Built (step 1, Dec 13 2026)

```
main.hd
```

Where a project's game script lives. Nitro reads `main.hd` and every other `.hd` file in the project folder and in its `scripts/` folder, as one script. The project is the folder holding `lime.project`, found from the cell you have open. (Files in `skills/` are crowd skills, not game script.)

## Remarks

- No scripts yet? Attributes > Action has a **Make main.hd** button. It writes a starter file and opens it.
- Attributes > Action > **Edit** opens the script holding the chosen action in Windows > Code.
- Saving a script is enough: LIME reads it again within half a second, even during Play.

## Example

```
my_game/
    lime.project
    main.hd           <- fn main() and actions
    scripts/
        enemies.hd    <- more actions, read with main.hd
    cells/
        damage.cell
```

## See also

[main](main.md) · [action](action.md)

---
[Contents](../00_contents.md)
