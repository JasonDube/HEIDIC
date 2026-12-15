# HEIDIC Manual, Part 1: Actions and `wait`

[Contents and glossary: every word, with an example](00_contents.md) · [Part 8: Bots](08_bots.md) · [Part 9: The game, main and include](09_game.md)

> Status (Dec 13 2026): **step 1 is built in LIME** (see section 9 for exactly what works). Not built yet: `you`, events, `stop(obj)`, `only_one`, values passed to functions, and the finished-game player (Nitro outside LIME).

A Nitro game is a script, not a graph. The heart of that script is the **action**: a piece of HEIDIC that belongs to one object in the world and runs for as long as that object lives. The heart of an action is `wait`.

---

## 1. Where a game starts: `main.hd`

Each project has one script in its project folder, `main.hd`. Nitro runs its `fn main()` once when the game starts: when you press F8 in LIME, or when someone runs the finished game.

```
fn main(): void {
    load_cell("damage");    // opens <project>/cells/damage.cell
}
```

- **`load_cell("name")`** takes the cell's name only, with no folder and no `.cell`. Nitro looks in the project's `cells/` folder.
- **Why no path:** paths change from one computer to the next. Writing only the name keeps the game portable, and Nitro can tell which files the game needs when it packs the finished game.

`load_cell` does more than load the map. Every object in the cell that has an action gets that action started. That's why `main` can be so short: **the cell says who is in it, and the script says what each one does.**

---

## 2. Giving an object an action

Actions are given to objects in LIME, in the **Attributes panel**:

- The **Action** box lists every `action` found in the project's scripts. You pick `enemy` from the list rather than typing it.
- The choice is saved in the cell.
- Copies of an object take their master's action, like every other setting.
- When the cell loads in Play, each object with an action gets its own running copy of that action.

```
action enemy() {
    ...
}
```

Inside an action, **`my`** is the object the action belongs to. **`you`** is the other object in an event: the bullet that hit me, the object I bumped into.

---

## 3. `wait`: how hundreds of actions run at once

Almost every action looks like this:

```
action rotator() {
    while true {
        my.pan += 50 * dt;   // turn 50 degrees a second
        wait(1);             // done for this frame
    }
}
```

`wait` means **"I'm done for now; carry on with everyone else."**

### What happens each frame

Every running action sits on a list that Nitro calls the **scheduler**. Each frame, Nitro walks down the list and runs each action until it reaches a `wait`. At that point it saves the action's place, its local values and its `my`/`you`, then moves to the next action on the list. On the next frame, that action carries on from the line after its `wait`.

So hundreds of `while true { ...; wait(1); }` loops seem to run at the same time, though only one is ever running at any moment. Each one does a frame's worth of work and steps aside.

### The `wait` words

| Word | What it does |
|---|---|
| `wait(1)` | Pause for one frame. |
| `wait(3)` | Pause for 3 frames. |
| `wait_seconds(0.5)` | Pause for half a second. GameStudio used negative numbers for seconds (`wait(-0.5)`), which is easy to get wrong, so seconds get their own word. |
| `wait_late()` | Pause, and next frame run **after** all the other actions. For anything that must see where everyone else ended up this frame, such as a camera following the player. |

### Things to know

- **Local values are kept** across a `wait`. Global values and other objects may change while you wait, because everyone else runs in the meantime.
- **An action can start other functions that wait.** They run next to it as their own entries on the list, just as the guard's hit reaction runs alongside his idle loop.
- **Events run the same way.** When a bullet hits the guard, his hit function starts as its own entry, and it can wait too.
- **`dt`** is the time the last frame took, **in seconds**. Multiply speeds by it, so `50 * dt` means 50 per second whatever the frame rate. (GameStudio's `time` counted in ticks, a sixteenth of a second.)

---

## 4. Running actions are "tasks"

Each running action is a **task**. A task holds three things:

1. **its object** (`my`),
2. **its place** in the script,
3. **its local values**.

When it waits, Nitro just keeps that place marker. This costs almost nothing, so thousands of tasks are fine.

LIME reads scripts directly, with no compile step, just as it reads skill files now. The script is turned into a simple list of steps, and a task is a bookmark into that list. The same step list runs in LIME and in the finished game. Later, for speed, HEIDIC's C++ compiler can turn each action into a fast resumable function, without changing a word of anyone's script.

### Edit while playing

Save a script during Play and the changed actions restart from their top within half a second. Their objects stay where they are; only the script starts over.

---

## 5. Stopping and controlling tasks

| Word | What it does |
|---|---|
| `stop(obj)` | Ends every task that belongs to `obj`. |
| `only_one` | Written at the top of a function: if a copy of this function is already running, the new one stops it, so you never get two. |
| `wait_late()` | See above. |

---

## 6. What Nitro does for you (GameStudio's traps, fixed)

| GameStudio trap | Nitro |
|---|---|
| An object is removed while its action waits (why the AUM bullet checks `if (my == null)`) | Removing an object stops all its tasks automatically. Nothing ever points at a deleted object. |
| A `while` loop with no `wait` freezes the whole game | A task that runs too long without waiting is stopped. The game keeps running, and the error names the file and line. |
| `you` can point at something already deleted | `you` is checked: once that object is gone it reads as nothing. |
| `time` counts in ticks | `dt` is in seconds. Speeds are per second, lengths in feet. |
| `proc_late()`, `proc_kill()`, `exclusive_global` | `wait_late()`, `stop(obj)`, `only_one`. |

---

## 7. A full example

GameStudio's manual example for `wait`, in HEIDIC:

```
action rotator() {
    my.ambient = 100;        // light up
    wait_seconds(0.5);
    my.ambient = 0;          // back to normal
    while true {
        my.pan += 50 * dt;   // turn 50 degrees a second
        wait(1);
    }
}
```

Give `rotator` to a box in the Attributes panel and press F8. The box glows for half a second, then turns forever.

And one that removes itself:

```
action short_lived() {
    wait_seconds(3);
    remove(my);              // its task ends here, cleanly
}
```

---

## 8. First build step

1. `main.hd` with `fn main()`.
2. `load_cell("name")`.
3. The Action box in the Attributes panel.
4. The scheduler: `wait(n)`, `wait_seconds`, `dt`, and automatic stop on remove.

**Demo:** a cell with a few boxes running `rotator`, plus one running `short_lived`. Open it, press F8, and watch.

---

## 9. What step 1 has (built Dec 13 2026)

**Where:** a project's scripts are `main.hd` and any other `.hd` file in the project folder or its `scripts/` folder. The project is the one holding the open cell (the folder with `lime.project`).

**Writing an action or function:**

```
action name() { ... }
fn name(): void { ... }
```

**Statements:**

| Statement | What it does |
|---|---|
| `let n = 5;` | a local number (kept across waits) |
| `n = ...;` `n += ...;` `-=` `*=` `/=` | change a local |
| `my.pan = ...;` `my.pan += ...;` | change my object |
| `while COND { }` | loop (`while true` forever) |
| `if COND { } else if COND { } else { }` | choose |
| `break;` / `return;` | leave the loop / end this function |
| `wait(n);` `wait_seconds(s);` `wait_late();` | see section 3 |
| `remove(my);` | my object is gone until Play ends; all its tasks end |
| `load_cell("name");` | opens `<project>/cells/name.cell` |
| `print("words");` `print("words", value);` | shows on screen in Play (and in LIME's log) |
| `name();` | runs that function with the same `my`; once it waits it carries on beside you |

**`my.` values:**

| Value | Meaning |
|---|---|
| `my.x` `my.y` `my.z` | position in **feet**, **y is up** (as LIME shows it) |
| `my.pan` `my.tilt` `my.roll` | turn, nose up/down, lean, in degrees (+pan turns left) |
| `my.scale` | size (1 = as made) |
| `my.ambient` | brightness: 0 normal, 100 twice as bright, -100 black |
| `my.visible` | 1 shown, 0 hidden |

**Numbers and maths:** `dt` (seconds the last frame took), `time` (seconds since Play began), `true` / `false`, `+ - * / %`, `< > <= >= == !=`, `&& || !`, and `sin(deg)`, `cos(deg)`, `atan2(y, x)`, `abs`, `sqrt`, `floor`, `min(a, b)`, `max(a, b)`, `clamp(x, lo, hi)`, `random(n)` (0 up to n).

**In LIME:**

- **F8** plays the open cell. `main` runs first, then every object's action starts.
- **`load_cell` in LIME** opens the cell only when nothing else is open (LIME keeps no "unsaved" mark, so it never throws away an open scene). Otherwise the open cell plays as it is, and a line says so.
- **Mistakes:** a mistake in a script shows in red in Attributes > Action and on screen in Play, with the file and line. The rest keeps running on the last good version.
- **When Play ends**, every object a script moved, turned, lit, hid or removed goes back as it was.

**Demo:** `~/Projects/LIME_projects/HeidicDemo`. Open `cells/demo.cell` and press F8.
