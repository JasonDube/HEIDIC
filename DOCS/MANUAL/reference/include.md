# include

**The game** · Built (step 1, Dec 13 2026)

```
include "FILE.hd";
```

Written at the top of a file. In a game, a script counts only if it's included - by main.hd, or by a file main.hd includes. Nitro looks for FILE in four places and takes the first: beside the file that includes it, the game's `scripts/` folder, the game's folder, and the shared library (`~/Documents/HEIDIC/lib`). So a game's own file beats a shared one of the same name.

## Parameters

- **FILE** - the script's file name, in quotes, with its .hd

## Remarks

- Libraries can include libraries. A file included twice is read once.
- Not found: a red line names every place it looked.
- An action given to an object but in a file nobody includes: a red line (Attributes > Action, and on F8) says which file has it, and the line to add to main.hd.
- A cell's script nodes count as that cell including their files: no include line needed.
- In a project that isn't a game, every script is read anyway; include lines there do no harm.

## Example

```
// main.hd
include "characters.hd";    // shared library: target_guard, friendly
include "gun.hd";           // the game's own: scripts/gun.hd

fn main(): void {
    load_cell("range");
}
```

## See also

[main.hd](main_hd.md) · [shared library](shared_library.md) · [game.json](game_json.md) · [game page](game_page.md)

---
[Contents](../00_contents.md)
