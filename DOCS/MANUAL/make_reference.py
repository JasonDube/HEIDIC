#!/usr/bin/env python3
# Builds the HEIDIC reference: one page per word (GameStudio manual style) + the categorized contents/glossary.
import os, textwrap
OUT = os.path.expanduser("~/Documents/HEIDIC/DOCS/MANUAL")
REF = os.path.join(OUT, "reference")
os.makedirs(REF, exist_ok=True)

BUILT = "Built (step 1, Dec 13 2026)"
PLANNED = "Planned (not built yet)"

# (category, [words]); each word: dict(name, file, sig, short, text, params, returns, remarks, example, see, status)
W = []
def w(cat, name, sig, short, text, example, params=None, returns=None, remarks=None, see=None, status=BUILT, file=None):
    W.append(dict(cat=cat, name=name, sig=sig, short=short, text=text, example=example, params=params or [], returns=returns,
                  remarks=remarks or [], see=see or [], status=status, file=file or name.replace(".", "_").replace(" ", "_")))

CATS = [
    ("Program structure", "How a script is laid out: where the game starts, actions, functions, locals, comments."),
    ("The game", "How a whole game holds together: the game file, main, include, the shared library, the game page (Part 9)."),
    ("The land", "A cell's surroundings: which plants grow there and how, the tall grass, the wind, the clouds (Part 10)."),
    ("Declarations", "What goes at the top of a file: globals, values on objects, files the game uses (Part 2)."),
    ("Flow", "Loops and choices."),
    ("Waiting and tasks", "The scheduler: how hundreds of actions run side by side, one frame at a time."),
    ("My object", "Reading and changing the object an action belongs to."),
    ("Events", "Things that happen to an object from outside - being hit, running into a wall - and the other object, you (Part 3)."),
    ("Keys, mouse and player", "What the person playing does - keys, mouse buttons, clicking on things - and where they are (Part 4)."),
    ("Sound", "Playing the sounds declared with sound: once, from an object, over and over (Part 5)."),
    ("Animation", "Playing a model's clips - walk, idle, a stagger - on its object (Part 6)."),
    ("Physics", "Objects that fall, tumble and bounce by themselves, pushes and blasts, ragdolls (Part 7)."),
    ("Bots", "Cortex's bots: skills that run every frame, actions for crowds, and directing Go (Part 8)."),
    ("Mannequins", "The MotionBricks mannequin as a bot: the AI makes his every step; send him somewhere, sit him down (Part 8, section 11)."),
    ("Cells", "Places: loading a cell."),
    ("Time", "How long a frame took, how long Play has run."),
    ("Maths", "Numbers, operators and maths functions."),
    ("Debugging", "Seeing what a script is doing."),
    ("Coming next", "Words in the design that aren't built yet."),
]

# ---------------------------------------------------------------- Program structure
w("Program structure", "main", "fn main(): void { ... }",
  "Where the game starts. Runs once when Play starts.",
  "The function every game starts with. It belongs to the game, not to any cell: it's in the game's main script (`main.hd`, named in game.json). "
  "Nitro runs it once, when you press F8 in any cell of the game (and, later, when someone starts the finished game). It runs before any object's "
  "action starts. `main` belongs to no object, so it has no `my`.",
  """fn main(): void {
    print("the game begins");
    load_cell("damage");    // opens <project>/cells/damage.cell
}""",
  remarks=["A project has one `main`. Two files that both have one is a mistake, shown in red.",
           "F8 in any cell runs main first, then the open cell plays. `load_cell` does nothing when a cell is already open, so each cell can still be tried on its own.",
           "`main` can `wait` like any other function: it's a task too.",
           "Using `my` inside `main` stops it with a red line: main belongs to no object.",
           "A project with no `main` still plays: every object's action starts anyway.",
           "The game's plants are named at the top of main.hd (`plant cedar = \"cedar.glb\";`), and its `fn world` holds what's the same in every cell (Part 10)."],
  see=["fn", "action", "load_cell", "main.hd", "include", "game.json"])

w("Program structure", "main.hd", "main.hd",
  "The project's first script file, in the project folder.",
  "The game's main script: `fn main()`, the game's globals, and an `include` line for every other script the game uses. "
  "In a **game** (a folder with game.json), Nitro reads main.hd, the files it includes, and the open cell's script nodes - nothing else. "
  "In a project that isn't a game (only `lime.project`), Nitro reads `main.hd` and every other `.hd` file in the folder and its `scripts/` folder, "
  "as one script. (Files in `skills/` are crowd skills, not game script.)",
  """my_game/
    game.json         <- "main": "main.hd"
    main.hd           <- include lines, globals, fn main()
    scripts/
        enemies.hd    <- included by main.hd
    cells/
        damage.cell""",
  remarks=["No scripts yet? Attributes > Action has a **Make main.hd** button. It writes a starter file and opens it.",
           "Attributes > Action > **Edit** opens the script holding the chosen action in Windows > Code.",
           "Saving a script is enough: LIME reads it again within half a second, even during Play.",
           "game.json can name another file as main (`\"main\": \"game.hd\"`). If that file isn't there, a red line says so."],
  see=["main", "action", "include", "game.json"], file="main_hd")

# ---------------------------------------------------------------- The game (Part 9)
w("The game", "include", "include \"FILE.hd\";",
  "Makes another script part of the game.",
  "Written at the top of a file. In a game, a script counts only if it's included - by main.hd, or by a file main.hd includes. "
  "Nitro looks for FILE in four places and takes the first: beside the file that includes it, the game's `scripts/` folder, the game's folder, "
  "and the shared library (`~/Documents/HEIDIC/lib`). So a game's own file beats a shared one of the same name.",
  """// main.hd
include "characters.hd";    // shared library: target_guard, friendly
include "gun.hd";           // the game's own: scripts/gun.hd

fn main(): void {
    load_cell("range");
}""",
  params=[("FILE", "the script's file name, in quotes, with its .hd")],
  remarks=["Libraries can include libraries. A file included twice is read once.",
           "Not found: a red line names every place it looked.",
           "An action given to an object but in a file nobody includes: a red line (Attributes > Action, and on F8) says which file has it, and the line to add to main.hd.",
           "A cell's script nodes count as that cell including their files: no include line needed.",
           "In a project that isn't a game, every script is read anyway; include lines there do no harm."],
  see=["main.hd", "shared library", "game.json", "game page"])

w("The game", "game.json", "game.json",
  "The game file: name, main script, root cell, worlds and cells.",
  "A folder with a game.json is a game. It names the game's main script, its **root** cell (where the game begins) and its worlds, each with its cells "
  "(files in `cells/`). A cell can hold cells. The game page writes it for you; any other lines in it are kept.",
  """{
  "name": "HeidicDemo",
  "main": "main.hd",
  "start": "lessons/demo",
  "worlds": [
    { "name": "lessons", "cells": ["demo", "gun", { "name": "town", "cells": ["inn"] }] }
  ]
}""",
  remarks=["**start** is the root cell, written world/cell. Windows > Games > Open opens it.",
           "A folder with only `lime.project` is a project, not a game: a model, an asset, a few cells.",
           "Older games have a module.json instead; LIME still reads it."],
  see=["main.hd", "include", "game page"], file="game_json")

w("The game", "shared library", "~/Documents/HEIDIC/lib",
  "Scripts every game can include.",
  "A folder of HEIDIC scripts written once and used by many games: a lift, a guard, a gun. A game includes one by its name, "
  "like any other script. If the game has its own file of the same name, the game's own is used.",
  """// ~/Documents/HEIDIC/lib/lifts.hd
action lift() {
    ...
}

// any game's main.hd
include "lifts.hd";""",
  remarks=["HeidicDemo uses two: characters.hd and lifts.hd.",
           "On the game page a shared library says **shared library** under its name."],
  see=["include", "main.hd"], file="shared_library")

w("The game", "game page", "Node Graph > game",
  "The game drawn as a map, with you are here.",
  "The Node Graph's **game** page draws the open cell's game as a tree: the game, main.hd with the scripts it includes under it, "
  "then each world and its cells. The cell you have open is green, **you are here**; the root cell is gold, **root**. "
  "A script in the game folder that nobody includes sits apart at the bottom, greyed. It's a map: it doesn't open other cells.",
  """GAME  HeidicDemo
  script  main.hd            main script
    script  lifts.hd         shared library
    script  gun.hd           included
  world  lessons
    cell  demo     - root
    cell  gun      - you are here""",
  remarks=["The mouse wheel zooms. Zoomed out, each box is one line, except you are here and root.",
           "Right-click the game: Add a world. A world: Add a cell, Rename..., Remove the world. A cell: Make it the root cell, Add a cell inside it, Take it out of the game.",
           "A cell in cells/ that's in no world is shown apart, greyed: right-click > Put it in a world.",
           "A project that isn't a game yet: the page has a Make ... a game button. It writes game.json with every cell in one world."],
  see=["game.json", "include", "script node"], file="game_page")

w("Program structure", "action", "action NAME() { ... }",
  "Code that belongs to an object and runs for as long as it lives.",
  "Defines an action. You give it to objects in LIME's **Attributes > Action** tab. When Play starts, every object with that action "
  "gets its own running copy (a task), with `my` set to that object.",
  """// give it to a box: Attributes > Action > rotator
action rotator() {
    while true {
        my.pan += 50 * dt;   // turn 50 degrees a second
        wait(1);
    }
}""",
  remarks=["The action an object has is saved in its cell (and copies take their master's).",
           "Each object runs its own copy, with its own local values.",
           "Saving the script during Play restarts the changed action from its top; objects stay where they are.",
           "Values in the brackets (`action patrol(speed)`) come later."],
  see=["fn", "my", "wait", "Attributes > Action"])

w("Program structure", "Attributes > Action", "Attributes > Action (in LIME)",
  "Where you give an object its action.",
  "The **Action** tab of LIME's Attributes panel. Pick the object, then pick an action from the list: every `action` in the project's scripts is listed. "
  "`(none)` takes it away. **Edit** opens the script holding it in Windows > Code. The script files are listed below as buttons, with any mistakes in red.",
  """1. Click the box.
2. Attributes > Action.
3. Action: rotator
4. F8 - it turns.""",
  remarks=["Saved in the cell on F5.",
           "A copy shows its master's action and takes any change made to the master."],
  see=["action", "main.hd", "script node"], file="attributes_action")

w("Program structure", "script node", "Script node (in LIME's Node Graph)",
  "A script, shown in the Node Graph: wire it to an object to give that object its action.",
  "The **Script** tile (the sheet of paper) on the Node Graph's scene page makes a node and its file, `<project>/scripts/script1.hd`, "
  "opened in Windows > Code with a starter action in it. Rename the node and the file is renamed too. Double-click the node to open the script. "
  "Wire the node's bottom pin to an object's top pin: the object gets the script's action (if the script has several, you pick one from a list). "
  "Right-click the wire, or drag it off, to take the action away. A script with a mistake turns its node **red**, with the line number on it.",
  """1. Node Graph, scene page: click the Script tile.  -> script1, open in Windows > Code
2. Rename the node: bouncer.                        -> scripts/bouncer.hd
3. Write the action in it, save.
4. Wire bouncer's bottom pin to the box's top pin.
5. F8 - the box runs bouncer.""",
  remarks=["The wire and Attributes > Action are the same thing, drawn two ways: change one and the other follows.",
           "Deleting the node never deletes the script file.",
           "The graph only shows and connects; the code is always in the .hd file."],
  see=["action", "Attributes > Action"], file="script_node")

w("Program structure", "fn", "fn NAME(): void { ... }",
  "Defines a function: code you can start from an action or from main.",
  "Defines a function. Call it by writing its name with brackets: `blink();`. It runs with the caller's `my`. "
  "It runs straight away; if it reaches a `wait`, it carries on by itself, beside the code that called it (see the call page).",
  """fn blink(): void {
    while true {
        my.ambient = 80;
        wait_seconds(0.25);
        my.ambient = -40;
        wait_seconds(0.25);
    }
}""",
  remarks=["`: void` after the brackets is optional for now.", "`function` is accepted as another spelling of `fn`.",
           "Values in and out (`fn hurt(amount)`, returning a number) come later."],
  see=["calling a function", "action", "return"])

w("Program structure", "calling a function", "NAME();",
  "Starts a function, with the same my.",
  "Runs the function now, with the same `my`. If it ends without waiting, the caller simply carries on. "
  "If it reaches a `wait`, it pauses, the caller carries on at once, and from then on the two run side by side, one step each frame. "
  "This is how one object does two things at once.",
  """action bobber() {
    blink();                 // starts blinking, then carries on here
    while true {
        my.y += sin(time * 180) * 2 * dt;
        wait(1);
    }
}""",
  remarks=["A function started from an action stops with it: when the object is removed, or when the action restarts after a script save.",
           "Calling a name that doesn't exist puts a red line on screen; the caller carries on."],
  see=["fn", "wait"], file="call")

w("Program structure", "let", "let NAME = VALUE;",
  "Makes a local number, kept across waits.",
  "Makes a local value: a number that belongs to this one running copy of the function. Its value is kept across every `wait`. "
  "Change it later with `=`, `+=`, `-=`, `*=`, `/=`.",
  """action counter() {
    let n = 0;
    while true {
        n += 1;
        print("frames", n);
        wait(1);
    }
}""",
  remarks=["`let n;` with no value starts at 0.",
           "A type is allowed and ignored for now: `let speed: f32 = 5.0;`.",
           "`var` is only for the top of a file (a global); inside a function, `let` makes a local.",
           "A local made inside `{ }` is known only inside them."],
  see=["assignment", "my"])

w("Program structure", "assignment", "NAME = VALUE;   NAME += VALUE;   (also -=  *=  /=)",
  "Changes a local or a my value.",
  "`=` sets a value. `+=` adds to it, `-=` takes away, `*=` multiplies, `/=` divides. Works on locals (`let`) and on `my.` values.",
  """let speed = 10;
speed *= 2;          // 20
my.pan += 90 * dt;   // turn 90 degrees a second
my.ambient = 0;""",
  see=["let", "my"])

w("Program structure", "return", "return;",
  "Ends this function or action here.",
  "Stops the running function or action at once. In an action, the object keeps standing there but does nothing more.",
  """action guard() {
    if my.visible == 0 {
        return;          // hidden guards do nothing
    }
    ...
}""",
  remarks=["Returning a value comes later."], see=["break", "fn"])

w("Program structure", "comments", "// to the end of the line      /* ... */",
  "Notes for people; Nitro skips them.",
  "`//` starts a comment that runs to the end of the line. `/* ... */` can cover several lines.",
  """my.pan += 50 * dt;   // turn 50 degrees a second
/* this action
   is unfinished */""",
  remarks=["Put a `//` comment at the END of a line, never in the middle of code: everything after it is skipped."])

w("Program structure", "true false", "true   false   (also on   off)",
  "1 and 0.",
  "`true` is 1 and `false` is 0. `on` and `off` mean the same (as in GameStudio). Any number that isn't 0 counts as true in `if` and `while`.",
  """my.visible = false;
while true { ... }""",
  see=["while", "if"], file="true_false")

# ---------------------------------------------------------------- Declarations (Part 2 - planned)
w("Declarations", "var", "var NAME = VALUE;",
  "A global number, shared by the whole game.",
  "Written at the top of a file, outside any function. Every action and function can read and change it. Each Play starts with the declared value.",
  """var score = 0;

action coin() {
    score += 10;
    remove(my);
}""",
  remarks=["Only at the top of a file; inside a function, use `let`.", "A local can't have a global's name."],
  see=["var my.", "let"], status=BUILT)
w("Declarations", "var my.", "var my.NAME = VALUE;",
  "A value every object has its own copy of.",
  "Replaces GameStudio's `define NAME skill1`. Every object gets its own copy, starting at the declared value. Using a `my.` value that was never declared is a mistake, shown in red with a \"did you mean\" guess.",
  """var my.health = 100;

action enemy() {
    while my.health > 0 { wait(1); }
    remove(my);
}""",
  remarks=["Built-in values (x y z pan tilt roll scale ambient visible) can't be declared again."],
  see=["var", "my"], status=BUILT, file="var_my")
for nm, ext, folder, what in [("sound", "wav", "sounds/", "a sound the game uses"), ("image", "png", "images/", "a picture the game uses (crosshair, panel, icon)"), ("model", "glb", "models/", "a model the script creates during play (bullets, effects)")]:
    w("Declarations", nm, nm + ' NAME = "file.' + ext + '";',
      what[0].upper() + what[1:] + ".",
      "Declares " + what + ". Only the file name: Nitro finds it in the project's `" + folder + "` folder (or the project folder). It's on the finished game's packing list. (Built now: found by name and checked. Loading it and using it come with the words that need it: playing sounds, drawing pictures, `create`.)",
      nm + ' shot = "shot.' + ext + '";' if nm != "image" else 'image crosshair = "crosshair.png";',
      remarks=["A missing file is a red line naming it; the game still runs."], see=["var"], status=BUILT)

# ---------------------------------------------------------------- Flow
w("Flow", "while", "while CONDITION { ... }",
  "Repeats the block as long as the condition is true.",
  "Runs the block again and again while the condition is not 0. `while true` repeats forever. A loop that should run once a frame "
  "needs a `wait` inside it.",
  """while my.y < 100 {      // rise to 100 ft
    my.y += 5 * dt;
    wait(1);
}""",
  remarks=["Brackets around the condition are allowed but not needed: `while (n < 10)`.",
           "A loop with no `wait` that runs too long is stopped (2 million steps), with a red line naming the file and line. The game keeps running."],
  see=["wait", "break", "if"])

w("Flow", "if", "if CONDITION { ... } else if CONDITION { ... } else { ... }",
  "Runs a block only when the condition is true.",
  "Runs the first block if the condition is not 0; otherwise the `else` block, if there is one. `else if` chains choices.",
  """if my.y > 50 {
    my.ambient = 100;
} else if my.y > 20 {
    my.ambient = 50;
} else {
    my.ambient = 0;
}""",
  see=["while", "operators"])

w("Flow", "break", "break;",
  "Leaves the loop it's in.",
  "Jumps out of the nearest `while`; the code after the loop carries on.",
  """while true {
    my.y += 5 * dt;
    if my.y > 100 { break; }
    wait(1);
}
print("up");""",
  see=["while", "return"])

# ---------------------------------------------------------------- Waiting and tasks
w("Waiting and tasks", "wait", "wait(FRAMES);",
  "Pauses this task for some frames; everyone else runs meanwhile.",
  "Pauses the running action or function and lets all the others run. It carries on from the next line after the given number of frames. "
  "`wait(1)` = next frame, the heart of every `while true` loop. Local values and `my` are kept.",
  """action rotator() {
    while true {
        my.pan += 50 * dt;
        wait(1);           // done for this frame
    }
}""",
  params=[("FRAMES", "how many frames to pause: 1 or more (0 or less counts as 1; 2.6 counts as 3)")],
  remarks=["While you wait, other tasks may change global things and other objects. Your locals and `my` stay yours.",
           "For a wait in seconds, use `wait_seconds` (GameStudio's `wait(-0.5)` trick isn't used in HEIDIC)."],
  see=["wait_seconds", "wait_late", "task", "dt"])

w("Waiting and tasks", "wait_seconds", "wait_seconds(SECONDS);",
  "Pauses this task for some seconds.",
  "Pauses the running action or function for the given time, at least one frame. Everything else keeps running.",
  """action blinker() {
    while true {
        my.visible = 0;
        wait_seconds(0.5);
        my.visible = 1;
        wait_seconds(0.5);
    }
}""",
  params=[("SECONDS", "how long: 0.5 = half a second (0 = just the next frame)")],
  see=["wait", "time"])

w("Waiting and tasks", "wait_late", "wait_late();",
  "Waits one frame, then runs after everyone else.",
  "Like `wait(1)`, but next frame this task runs after all the others. Use it for anything that must see where everything ended up this frame, "
  "such as a camera following the player (GameStudio's `proc_late`).",
  """action follower() {
    while true {
        // the others have all moved by now
        wait_late();
    }
}""",
  remarks=["Each `wait_late()` counts for one frame; a plain `wait` puts the task back in the normal order."],
  see=["wait", "task"])

w("Waiting and tasks", "task", "task (a word, not a command)",
  "One running copy of an action or function.",
  "Every running action or function is a task. A task holds three things: its object (`my`), its place in the script, and its local values. "
  "Each frame Nitro runs every task, in order, up to its next `wait` (the scheduler). A task ends when its code ends, at `return`, "
  "when its object is removed, or when Play ends.",
  """5 boxes with rotator  ->  5 tasks
1 box with bobber     ->  2 tasks (bobber + the blink it started)
main                  ->  1 task (until it ends)""",
  remarks=["Tasks cost almost nothing while they wait: thousands are fine."],
  see=["wait", "action", "remove"])

# ---------------------------------------------------------------- My object
w("My object", "my", "my",
  "The object this action belongs to.",
  "Inside an action, `my` is the object that has it. In a function, `my` is the caller's object. Read and change it through its values: "
  "`my.x`, `my.pan`, `my.ambient` and the rest.",
  """action lift() {
    my.y += 10;          // up 10 ft
}""",
  remarks=["`main` has no `my`.", "Everything a script changes on an object goes back as it was when Play ends."],
  see=["my.x my.y my.z", "my.pan my.tilt my.roll", "my.scale", "my.ambient", "my.visible", "remove"])

w("My object", "my.x my.y my.z", "my.x   my.y   my.z",
  "Where my object is, in feet. y is up.",
  "The object's position in the world, in **feet**. **y is up**, as LIME shows it (GameStudio's z up is y here).",
  """action rise() {
    let start = my.y;
    while my.y < start + 20 {     // up 20 ft
        my.y += 4 * dt;          // 4 ft a second
        wait(1);
    }
}""",
  see=["my", "dt"], file="my_xyz")

w("My object", "my.pan my.tilt my.roll", "my.pan   my.tilt   my.roll",
  "Which way my object faces, in degrees.",
  "`pan` turns it around the up axis (+ turns left). `tilt` raises or lowers its nose (+ up). `roll` leans it sideways. All in degrees.",
  """my.pan += 50 * dt;     // turn left 50 degrees a second
my.tilt = 30;          // nose up 30 degrees""",
  see=["my", "sin cos atan2"], file="my_angles")

w("My object", "my.scale", "my.scale",
  "How big my object is: 1 = as made.",
  "Sets the object's size, the same in every direction. 2 = twice as big, 0.5 = half.",
  """action grow() {
    while my.scale < 3 {
        my.scale += 0.5 * dt;
        wait(1);
    }
}""",
  remarks=["Reading it gives the object's width-wise scale."], see=["my"], file="my_scale")

w("My object", "my.ambient", "my.ambient",
  "How bright my object looks: 0 normal, 100 twice as bright, -100 black.",
  "Brightens or darkens the object. 0 = as it is, 100 = twice as bright, -100 = black.",
  """my.ambient = 100;      // light up
wait_seconds(0.5);
my.ambient = 0;        // back to normal""",
  see=["my"], file="my_ambient")

w("My object", "my.visible", "my.visible",
  "1 shown, 0 hidden.",
  "Hides or shows the object. A hidden object's action keeps running.",
  """my.visible = 0;   // gone from sight
wait_seconds(1);
my.visible = 1;   // back""",
  remarks=["To take an object out of the game for good, use `remove(my)`."], see=["remove", "my"], file="my_visible")

w("My object", "remove", "remove(my);",
  "Takes my object out of the game; all its tasks end.",
  "Takes the object out of the game: hidden, nothing bumps into it, and every task it has ends, including the one calling `remove`. "
  "Nothing can point at it afterwards. In LIME it comes back when Play ends.",
  """action short_lived() {
    wait_seconds(3);
    remove(my);
}""",
  remarks=["Step 1 removes only `my`. Removing other objects (`remove(you)`) comes with `you`."],
  see=["my.visible", "task"])

# ---------------------------------------------------------------- Cells
w("Cells", "load_cell", "load_cell(\"NAME\");",
  "Opens a cell of the project by its name.",
  "Opens `<project>/cells/NAME.cell`. Only the name is written, with no folder and no `.cell`, so the game works on any computer. "
  "Every object in it with an action starts its action once it's open.",
  """fn main(): void {
    load_cell("damage");    // cells/damage.cell
}""",
  params=[("NAME", "the cell's name in quotes")],
  remarks=["In LIME: if that cell is already open, nothing happens. If nothing else is open, it opens. If another scene is open, "
           "LIME doesn't throw it away (it keeps no unsaved mark): the open scene plays as it is and a line says so.",
           "No such cell: a red line says so and the game carries on."],
  see=["main", "main.hd"])

# ---------------------------------------------------------------- Time
w("Time", "dt", "dt",
  "Seconds the last frame took.",
  "How long the last frame took, in seconds (about 0.017 at 60 frames a second). Multiply speeds by it so they are per second, "
  "whatever the frame rate: `50 * dt` = 50 a second.",
  """my.pan += 90 * dt;    // 90 degrees a second, fast PC or slow""",
  remarks=["Never more than 0.1, so a long pause doesn't make things jump.",
           "GameStudio's `time` counted sixteenths of a second; HEIDIC's `dt` is plain seconds."],
  see=["time", "wait"])

w("Time", "time", "time",
  "Seconds since Play began.",
  "How many seconds the game has been running. Good for things that swing or pulse.",
  """my.y = base + 2 * sin(time * 180);   // up and down once every 2 seconds""",
  see=["dt", "sin cos atan2"])

# ---------------------------------------------------------------- Maths
w("Maths", "operators", "+  -  *  /  %     <  >  <=  >=  ==  !=     &&  ||  !",
  "Arithmetic, comparisons, and/or/not.",
  "`+ - * /` as usual, `%` the remainder. Comparisons give 1 (true) or 0 (false). `&&` = and, `||` = or, `!` = not. "
  "Brackets `( )` group. Order: `* / %` before `+ -`, then comparisons, then `&&`, then `||`.",
  """if my.y > 10 && my.visible == 1 { ... }
let left = 100 % 7;      // 2""",
  remarks=["Dividing by 0 gives 0 (no crash).", "Both sides of `&&` and `||` are always worked out."],
  see=["if", "while"])

w("Maths", "sin cos atan2", "sin(DEGREES)   cos(DEGREES)   atan2(Y, X)",
  "Trigonometry in degrees.",
  "`sin` and `cos` take degrees, like GameStudio. `atan2(y, x)` gives the angle, in degrees, of the direction (x, y).",
  """action circler() {
    let cx = my.x;
    let cz = my.z;
    while true {
        my.x = cx + 10 * cos(time * 90);   // a circle 10 ft out, once every 4 seconds
        my.z = cz + 10 * sin(time * 90);
        wait(1);
    }
}""",
  see=["time", "my.pan my.tilt my.roll"], file="sin_cos_atan2")

w("Maths", "abs sqrt floor", "abs(X)   sqrt(X)   floor(X)",
  "Size without sign, square root, round down.",
  "`abs` drops the minus sign. `sqrt` gives the square root (0 for negatives). `floor` rounds down to a whole number.",
  """let d = abs(my.x - 10);
let r = sqrt(9);        // 3
let n = floor(2.7);     // 2""", file="abs_sqrt_floor")

w("Maths", "min max clamp", "min(A, B)   max(A, B)   clamp(X, LO, HI)",
  "The smaller, the bigger, kept between two values.",
  "`min` gives the smaller of two numbers, `max` the bigger. `clamp` keeps X between LO and HI.",
  """my.y = clamp(my.y, 0, 50);       // never below 0 or above 50 ft
let speed = min(speed + 1, 20);""", file="min_max_clamp")

w("Maths", "random", "random(N)",
  "A random number from 0 up to N.",
  "A random number from 0 up to (not including) N. `floor(random(6)) + 1` is a dice throw.",
  """my.pan = random(360);              // face any way
let dice = floor(random(6)) + 1;""",
  remarks=["The numbers carry on from one Play to the next in a LIME session."])

# ---------------------------------------------------------------- Debugging
w("Debugging", "print", "print(\"WORDS\");   print(\"WORDS\", VALUE);",
  "Shows words (and a value) on screen in Play.",
  "Writes a line at the top left of the screen during Play, for 8 seconds, and in LIME's log. With a value, the number follows the words.",
  """print("the grey box removed itself");
print("height", my.y);       // height 12.5""",
  remarks=["The last 8 lines are shown. Mistakes (file and line) show in red the same way."])

# ---------------------------------------------------------------- Events (Part 3 - planned)
w("Events", "on", "on EVENT { ... }",
  "Whenever EVENT happens to my object, run this.",
  "Written inside an action. Reaching the block switches it on; from then on, every time the event happens the block runs as its own task beside the action, with the same `my`. It can `wait`. While it's still running, the same event is skipped (one at a time).",
  """action guard() {
    on hit {
        my.health -= 25;
    }
    while my.health > 0 { wait(1); }
    remove(my);
}""",
  remarks=["Put on blocks at the top of the action, so they're on from the start.", "No block, no reaction - there are no enable flags.", "When the action ends, its on blocks end too."],
  see=["hit", "blocked", "you", "stop on"], status=BUILT)
w("Events", "hit", "on hit { ... }",
  "Something ran into me, or I ran into it.",
  "Happens when an object moved with `move` touches another object. Both get it: each one's `on hit` runs, with `you` as the other. Once per touch, not every frame they stay touching. Inside the block, `hit.x/y/z` is where they touched.",
  """on hit {
    remove(you);    // the bullet is used up
}""",
  remarks=["Only move makes hits: setting my.x jumps without touching anything.", "An object never hits the object that created it.",
           "The player walking into an object with an action also gives it hit, with you = the player (a coin to pick up)."],
  see=["on", "hit.x hit.y hit.z", "move", "you", "my.passable"], status=BUILT)
w("Events", "blocked", "on blocked { ... }",
  "I ran into the cell itself: the floor, a wall, the terrain.",
  "Happens when `move` stops my object at part of the cell rather than at another object. There's no `you`.",
  """on blocked {
    remove(my);     // a bullet that hit a wall
}""",
  see=["on", "hit", "move"], status=BUILT)
w("Events", "you", "you.NAME",
  "The other object: the one that hit me, or (in a created object's action) my creator.",
  "Inside an `on` block, `you` is the other object. In an action started by `create`, `you` is the object that created it. It reads and changes like `my`: built-in values and any `var my.` value. After `remove(you)` its last values can still be read.",
  """on hit {
    my.health -= you.damage;
    remove(you);
}""",
  remarks=["Anywhere else, using you is a mistake, shown in red.",
           "When the player walks into me, you is the player: you.x, you.y, you.z are where it stands. A script can't move or remove the player yet."],
  see=["my", "on", "create"], status=BUILT)
w("Events", "hit.x hit.y hit.z", "hit.x  hit.y  hit.z",
  "Where the hit happened, in feet.",
  "Inside `on hit`: the point where the two objects touched, in the same feet as `my.x/y/z` (y up).",
  """on hit {
    let height = hit.y - my.y;   // how far up from my feet
    if height > 5.5 { print("head"); }
}""",
  see=["hit", "my.x my.y my.z"], status=BUILT, file="hit_xyz")
w("Events", "stop on", "stop on EVENT;",
  "Switch my on block for EVENT off.",
  "Later events of that kind do nothing (GameStudio's `my.event = null`). Reaching the `on` block again switches it back on.",
  """on hit {
    stop on hit;     // the first bullet only
    print("got me");
}""",
  see=["on"], status=BUILT, file="stop_on")
w("Events", "move", "move(forward, sideways, up)",
  "Move my object, stopping at whatever is in the way; returns the feet moved.",
  "Distances in feet, along the way my object faces (`my.pan`). It stops at the first object or part of the cell in the way, and that stop fires `on hit` (or `on blocked`). Returns how far it got: less than asked means it was stopped.",
  """action bullet_fly() {
    while true {
        move(60 * dt, 0, 0);   // 60 feet a second
        wait(1);
    }
}""",
  remarks=["Objects with my.passable = true are moved through, with no hit."],
  see=["hit", "blocked", "my.passable"], status=BUILT)
w("Events", "my.passable", "my.passable = true;",
  "Others move straight through me, with no hit. The player walks through me too.",
  "For ghosts, trigger zones, effects. `false` (the start) means solid. A passable object with an action still gets `on hit` when the player walks through it: that's a pickup.",
  """action ghost() {
    my.passable = true;
}""",
  see=["move", "hit"], status=BUILT, file="my_passable")
w("Events", "create", "create(MODEL, x, y, z, ACTION);",
  "Make an object during Play and start its action.",
  "Makes a new object from a model declared at the top of a file (`model bullet = \"bullet.glb\";`) at x, y, z (feet), facing the way its creator faces, and starts ACTION on it. In that action, `you` is the creator.",
  """create(bullet, my.x, my.y + 5, my.z, bullet_fly);""",
  remarks=["Created objects belong to Play only: when Play ends they're gone.", "A created object never hits its creator."],
  see=["model", "you", "move"], status=BUILT)

# ---------------------------------------------------------------- Keys, mouse and player (Part 4)
w("Keys, mouse and player", "key.", "key.NAME",
  "True (1) while that key or mouse button is held.",
  "Reads a key right now: `true` while it's held, `false` when it isn't. Read it in a loop with `wait(1)` for things that go on while a key is down. "
  "The names: `a`-`z`, `n0`-`n9` (the number keys), `space` `enter` `tab` `backspace` `shift` `ctrl` `alt`, `up` `down` `left` `right`, `f1`-`f12` (not F8), `mouse_left` `mouse_right` `mouse_middle`.",
  """while true {
    if key.up { my.y += 4 * dt; }    // rises while the up arrow is held
    wait(1);
}""",
  remarks=["Two keys as a number: (key.i - key.k) is 1, 0 or -1.", "The walk's keys (W A S D, Space, Shift, F) can be read too.", "Esc and F8 belong to LIME."],
  see=["on key", "mouse.move_x mouse.move_y"], status=BUILT, file="key")
w("Keys, mouse and player", "on key", "on key NAME { ... }",
  "Runs once each time that key (or mouse button) goes down.",
  "An `on` block for a key: holding the key doesn't repeat it. In an action, every object with that action reacts; in `main`, the block lasts all game.",
  """fn main(): void {
    on key mouse_left {
        create(bullet, player.x, player.y + 5, player.z, bullet_fly);
    }
}""",
  remarks=["stop on key NAME; switches it off.", "To react only on the object being looked at, use on click."],
  see=["key.", "click", "on", "stop on"], status=BUILT, file="on_key")
w("Keys, mouse and player", "click", "on click { ... }",
  "The player clicked on my object.",
  "Runs when the left mouse button is pressed while the dot in the middle of the screen is on my object's box (the nearest one, if several are in line). Inside, `you` is the player and `hit.x/y/z` is the spot clicked, in feet.",
  """action door() {
    on click { my.pan += 90; }
    while true { wait(1); }
}""",
  remarks=["Only in an action: it needs an object to click on.", "Any distance counts; check you.x / you.z to need the player close."],
  see=["on", "you", "hit.x hit.y hit.z", "player"], status=BUILT)
w("Keys, mouse and player", "mouse.move_x mouse.move_y", "mouse.move_x   mouse.move_y",
  "How far the mouse moved this frame, in screen dots.",
  "Sideways (`move_x`, right is +) and up and down (`move_y`, down is +). In Play the mouse still turns the view as well.",
  """if key.mouse_right {
    my.pan -= mouse.move_x * 0.2;    // steer with the mouse while the right button is held
}""",
  see=["key."], status=BUILT, file="mouse_move")
w("Keys, mouse and player", "player", "player.x  player.y  player.z  player.pan  player.tilt",
  "The person playing: where they stand and which way they look.",
  "Where the player's feet are (in feet) and which way they face (`pan`) and look up or down (`tilt`), in degrees. The eyes are 5½ feet above the feet. Works anywhere while Play is on, in `main` too.",
  """my.pan = player.pan;     // a bullet flies where the player looks
my.tilt = player.tilt;""",
  remarks=["Read-only in this part: setting player.x is a mistake, shown in red.", "When the player walks into an object, you in its on hit is the player."],
  see=["you", "create"], status=BUILT)

w("Keys, mouse and player", "distance", "distance(A, B)",
  "How far apart two of my, you and player are, in feet. Either order: the same number.",
  "The straight-line distance (x, y and z together) between two of `my`, `you` and `player`, in feet. `distance(you, my)` and `distance(my, you)` are the same. It measures from each object's middle point, and from where the player's feet are.",
  """on click {
    if distance(you, my) < 8 { my.pan += 90; }   // opens only from within 8 feet
}""",
  remarks=["A or B missing at that moment (no you here) stops the task with a red line."],
  see=["player", "you", "my", "click"], status=BUILT)

# ---------------------------------------------------------------- Sound (Part 5)
w("Sound", "play_sound", "play_sound(NAME);   play_sound(NAME, my);   play_sound(NAME, my, 50);",
  "Play a sound once: heard everywhere, or coming from an object. Volume 0-100.",
  "Plays a sound declared with `sound` once, and the script carries on at once. With `my`, `you` or `player` after the name, it comes from where that object is: loud close by, quiet far away, left or right ear by where it is. Without one, it's heard the same everywhere. A number last is the volume, 0 to 100 (up to 200 allowed).",
  """sound gunshot = "gunshot.wav";

on key mouse_left {
    play_sound(gunshot, 50);    // half volume, heard everywhere
}""",
  remarks=["Each call is a new copy: shots overlap. Up to 32 at once.", "Full loudness within 10 feet, silent at 300.", "The sound stays where it started, even if the object moves on."],
  see=["sound", "loop_sound", "stop_sound"], status=BUILT)
w("Sound", "loop_sound", "loop_sound(NAME, my);",
  "Play a sound over and over, until stopped.",
  "For fire, wind, machines and music. From an object (`my`, `you`, `player`) or, with no object, everywhere (music). Takes a volume last, like play_sound. Ends by itself when its object is removed or Play ends.",
  """action campfire() {
    loop_sound(crackle, my);
    while true { wait(1); }
}""",
  remarks=["One loop of each sound per object: calling it again changes nothing."],
  see=["stop_sound", "play_sound"], status=BUILT)
w("Sound", "stop_sound", "stop_sound(NAME, my);",
  "Stop a loop.",
  "Stops the loop of that sound on that object (or the one with no object). Stopping one that isn't playing does nothing.",
  """stop_sound(crackle, my);   // the fire goes out""",
  see=["loop_sound"], status=BUILT)

# ---------------------------------------------------------------- Animation (Part 6)
w("Animation", "play_anim", "play_anim(\"NAME\");   play_anim(\"NAME\", SPEED);",
  "Play one of my model's clips once, then hold its last frame.",
  "Plays the clip at the speed it was made (or SPEED percent: 50 half, 200 double), and the script carries on at once. When it ends, the last frame stays. Starting another clip stops this one, straight away.",
  """on hit {
    play_anim("head");    // reels back
}""",
  remarks=["The name is in quotes: it comes from the model file. A wrong one is red in Play, with the names the model has.", "wait_anim() waits for it to finish."],
  see=["loop_anim", "wait_anim", "animate"], status=BUILT)
w("Animation", "loop_anim", "loop_anim(\"NAME\");   loop_anim(\"NAME\", SPEED);",
  "Play a clip over and over, until another starts.",
  "For walking, running, idling. The clip animates in place; move carries the object. Calling it again with the same clip and a new speed carries on at the new speed.",
  """loop_anim("walk");
while true { move(5 * dt, 0, 0); wait(1); }""",
  see=["play_anim", "move"], status=BUILT)
w("Animation", "wait_anim", "wait_anim();",
  "Wait until my clip has played to its end.",
  "A wait like wait_seconds: other tasks keep running. On a looping clip, waits for the end of the current loop. With no clip playing, doesn't wait.",
  """play_anim("head");
wait_anim();
play_anim("leg");""",
  see=["play_anim", "wait"], status=BUILT)
w("Animation", "animate", "animate(\"NAME\", PERCENT);",
  "Show a clip at that point: 0 the first frame, 100 the last.",
  "The script sets the frame itself, as GameStudio's ent_animate did. Blends smoothly between frames. Stops any play_anim or loop_anim on my object.",
  """let p = 0;
while p < 100 { animate("head", p); p += 40 * dt; wait(1); }""",
  see=["play_anim"], status=BUILT)

# ---------------------------------------------------------------- Physics (Part 7)
w("Physics", "physics", "physics(my);   physics(my, box | ball | still | off);",
  "Hand an object to physics: it falls, tumbles and collides by itself - or back to the script with off.",
  "Its own shape when none is given; box and ball are simpler shapes for physics to use. still makes it solid without moving. While physics has it, my.x and the rest can be read but not set - push it instead.",
  """physics(my);
my.bounce = 30;""",
  remarks=["The cell's floor and walls are solid already.", "Everything physics moved is put back when Play ends."],
  see=["push", "my.mass", "ragdoll"], status=BUILT)
w("Physics", "my.mass", "my.mass = POUNDS;", "An object's weight for physics, in pounds.",
  "Without it, physics works it out from the object's size. Heavier things are harder to push.", "my.mass = 40;", see=["physics"], status=BUILT)
w("Physics", "my.bounce", "my.bounce = 0 ... 100;", "How much speed it keeps when it hits something.",
  "0 a sack of flour, 100 a rubber ball. 20 to start.", "my.bounce = 60;", see=["physics"], status=BUILT)
w("Physics", "my.friction", "my.friction = 0 ... 100;", "How much it grips when it slides.",
  "0 ice, 100 rubber on stone. 50 to start.", "my.friction = 20;", see=["physics"], status=BUILT)
w("Physics", "push", "push(my | you, FORWARD, SIDEWAYS, UP);   push(..., world);",
  "Give a physics object a kick of speed, in feet a second.",
  "The directions are its own, like move; add world for the world's (up is always up). It happens once - a steady push is a push every frame.",
  "push(my, 0, 0, 20);    // jump", see=["blast", "physics"], status=BUILT)
w("Physics", "blast", "blast(X, Y, Z, RADIUS, SPEED);",
  "Push every physics object near a point straight away from it.",
  "Full SPEED (feet a second) at the point, fading to nothing at RADIUS feet. Ragdolls feel it too.",
  "blast(hit.x, hit.y, hit.z, 15, 60);", see=["push"], status=BUILT)
w("Physics", "hit.speed", "hit.speed", "In on hit: how fast the two things met, in feet a second.",
  "Tells a slam from a nudge - a crate settling touches the floor many times at a crawl.",
  "if hit.speed > 10 { play_sound(thud, my); }", see=["hit"], status=BUILT)
w("Physics", "ragdoll", "ragdoll(my);   ragdoll(my, you);",
  "Go limp from the pose it's in right now, and fall.",
  "With you, it's knocked the way you was moving, where you struck. Its joints bend like a body's, built from its skeleton. It stays down until Play ends.",
  """on hit { stop on hit; ragdoll(my, you); remove(you); }""",
  remarks=["Needs a character with bones - a model with only recorded clips has none."], see=["blast", "play_anim"], status=BUILT)

# ---------------------------------------------------------------- Bots (Part 8)
w("Bots", "skill", "skill NAME(SETTING: float = START, ...) { ... }",
  "A skill file in skills/: one look at the world and one answer, every frame, for every bot that uses it.",
  "It reads senses (ground, ground.ahead, ground.across, near.distance, near.direction) and sets what the bot does, per second (my.forward, my.turn, my.up, my.tilt, my.roll). Skills add up. No wait, no while.",
  """skill march(speed: float = 4.0) {
    my.forward = speed;
}""", remarks=["Save the file and the bots change within half a second."], see=["fuzzy", "use"], status=BUILT)
w("Bots", "fuzzy", "fuzzy SENSE in LO..HI { NAME => VALUE, ... }",
  "A smooth answer: the names are spread evenly over the range and their values blended by where the sense is.",
  "Only in a skill. Ground halfway between 'on it' (0) and 'above' (300) gives 150.",
  """my.up = fuzzy ground in -10.0..10.0 { below => -300.0, on_it => 0.0, above => 300.0 };""", see=["skill"], status=BUILT)
w("Bots", "use", "use SKILL;   use SKILL(SETTING: VALUE, ...);   use ... on GROUP;",
  "Turn a skill on for my bot (or a group), or change the settings of one already on.",
  "Settings are given by name; the rest keep their values. Using a skill already on doesn't start it over.",
  "use avoid_others(range: 6);", see=["drop", "on GROUP"], status=BUILT)
w("Bots", "drop", "drop SKILL;   drop SKILL on GROUP;", "Turn a skill off. What it was adding stops at once.", "", "drop avoid_others;", see=["use"], status=BUILT)
w("Bots", "SKILL.SETTING", "SKILL.SETTING", "Read or set one setting of a skill my bot is using.", "GROUP.SKILL.SETTING does it for a whole group.",
  "follow_terrain.climb = 100;", remarks=["Reading GROUP.SKILL.SETTING gives the first bot's.", "A bot that isn't using the skill: a red line once, and nothing changes."], see=["use"], status=BUILT)
w("Bots", "on GROUP", "use ... on GROUP;   drop ... on GROUP;", "Do it to every bot in a group at once.",
  "The group's name is the name of its node in the Node Graph. Without on, it's my bot.", "use march(speed: 8) on knights;", see=["use", "sim"], status=BUILT)
w("Bots", "my.group", "my.group", "The name of my bot's group.", "Compare it with a name in quotes (== or !=), or send something to the whole group: use march on my.group;", 'if my.group == "knights" { use march(speed: 8); }', see=["on GROUP"], status=BUILT)
w("Bots", "sim", "sim NAME() { ... }",
  "A director for Go: written like an action, on a script node in the cell that isn't wired to any object.",
  "Every sim in the cell's own scripts starts when you press Go. No my, no you: it talks to groups with on. Its waits count simulation steps, so Go gives the same shot every time. F8 doesn't run it.",
  """sim battle() {
    use follow_terrain on knights;
    wait_seconds(5);
    use march(speed: 18) on knights;
}""", see=["on GROUP", "use"], status=BUILT)

# ---------------------------------------------------------------- Mannequins (MotionBricks bots, Dec 15 2026)
TARGET = ("TARGET", "where to: an object's name in quotes (\"Well\"), player, you, or x and z in feet (40, -12).")
w("Mannequins", "walk_to", "walk_to(TARGET);",
  "Walk there, and wait until he's there.",
  "My mannequin walks to the target and the action waits until he's within 2 feet of it (3 feet of a person) - like wait_anim, other tasks keep running. "
  "The AI makes every step: he turns, speeds up, slows down as he arrives, and jumps, vaults or ducks any smart object (Rigging > MotionBricks > Smart objects) on his way.",
  """action errands() {
    walk_to("Well");
    walk_to(40, -12);      // x, z in feet
    walk_to(player);
}""",
  params=[TARGET],
  remarks=["Only a MotionBricks mannequin walks this way: any other object gets a red line. A mannequin with an action is a bot; the first one without is the player.",
           "A target that moves (player, you, a moving object) is followed until he reaches it.",
           "He passes through people and things that aren't smart objects: there's no bumping yet.",
           "A new order (walk_to, run_to ...) from another task of his replaces this one; this one then stops waiting."],
  see=["run_to", "sit_on", "stand_up", "perform", "wait_anim"])
w("Mannequins", "run_to", "run_to(TARGET);",
  "Run there, and wait until he's there.",
  "Like walk_to, at a run. He drops to a walk for the last 26 feet so he stops where he's sent, not a stride past.",
  """action chaser() {
    while true {
        run_to(player);
        wait_seconds(1);
    }
}""",
  params=[TARGET],
  remarks=["Running into a low box or a wall, he jumps or vaults it at a run - the jump is picked by his speed."],
  see=["walk_to", "sit_on"])
w("Mannequins", "sit_on", "sit_on(\"SEAT\");",
  "Walk to a seat and sit down; waits until he's sat.",
  "SEAT is an object made a Seat in Rigging > MotionBricks > Smart objects. He walks over, turns and sits, and the action goes on once he's in the sitting loop. "
  "A bot sits only on the seat he's told to: walking past another seat doesn't catch him.",
  """sit_on("Bench");
wait_seconds(5);
stand_up();""",
  params=[("SEAT", "the seat's name in quotes, or you.")],
  remarks=["An object that isn't a Seat is a red line: select it and pick Seat in Smart objects."],
  see=["stand_up", "walk_to"])
w("Mannequins", "stand_up", "stand_up();",
  "Stand up from the seat; waits until he's on his feet.",
  "My mannequin gets up from the seat he's on (as the player does with I). Not sitting: it does nothing and doesn't wait.",
  """sit_on("Bench");
wait_seconds(5);
stand_up();
walk_to("Door");""",
  see=["sit_on", "perform"])
w("Mannequins", "perform", "perform(\"CLIP\");",
  "Do one of the mannequin's clips, start to end; waits until he's done.",
  "CLIP is a clip made from words (Rigging > MotionBricks > Make a clip from words), named by its words as the clip list shows them, "
  "without the (try N). The AI walks him into the clip's first pose, the clip plays just as it was made, from where he stands and facing "
  "the way he faces, and then the AI takes him on from its last pose - idle, or walking to his next order.",
  """walk_to("Console");
perform("a person presses buttons on a panel");
sit_on("Chair");""",
  params=[("CLIP", "the clip's words in quotes. The first try is used; for another add its number: \"a person waves hello with the right hand_01\" is try 2. NVIDIA's own clips by their file names work too.")],
  remarks=["Make the clips ahead of time: making one takes Kimodo about half a minute, too slow for the middle of a game.",
           "A clip that travels (a backflip, a walk) moves him too: he ends where the clip leaves him.",
           "No clip by that name: a red line, and the action goes on.",
           "Seated: he gets off the seat at once and does it."],
  see=["walk_to", "sit_on", "play_anim"])


# ---------------------------------------------------------------- The land (Part 10, Dec 16 2026)
LAND = "Built in CLIME (Dec 16 2026) - comes to LIME with the move"
w("The land", "plant", "plant NAME = \"FILE.glb\";",
  "Names a plant the game can use. Top of main.hd; grows nothing by itself.",
  "Ties a word to a plant model, so every cell's script can say how it grows: `cedar.cover = 8;`. Write it once, at the top of the game's "
  "`main.hd`. Naming a plant grows nothing - a plant grows only in a cell whose script gives it a `cover` above 0. The file is looked for in "
  "the game's `models/` folder, then the game folder, then LIME's own plants (`assets/plants`).",
  """plant cedar  = "cedar.glb";
plant privet = "bush_privet_01.glb";
plant pink   = "grass_flower_pink.glb";""",
  remarks=["A file that can't be found is a red line naming it.",
           "Every plant named here is listed in the Vegetation panel, with a box: grows in this cell or not."],
  see=["plant settings", "cell", "main.hd"], status=LAND)
w("The land", "world", "fn world(): void { ... }",
  "The game's settings for every cell. In main.hd; runs first, every time a cell opens.",
  "A plain function in `main.hd` for what's the same in every cell of the game - a default wind, say. It runs when a cell opens and whenever a "
  "script is saved, before the cell's own `fn cell`, which then says what's different there. Settings, variables, `if`, `while` and maths "
  "work; `wait`, objects, keys, sounds and the player don't (they belong to actions and `fn main`).",
  """fn world(): void {
    wind.strength = 40;     // a breeze everywhere, unless a cell says otherwise
}""",
  remarks=["Optional: a game with no `fn world` just runs each cell's `fn cell`."],
  see=["cell", "main", "wind"], status=LAND)
w("The land", "cell", "fn cell(): void { ... }",
  "This cell's own settings: what grows here, its grass, wind and clouds. In the cell's unwired script node.",
  "A plain function in the cell's **own script** - the script node in its Node Graph that isn't wired to any object (Part 8). It runs when "
  "the cell opens, after the game's `fn world`, and again every time you save, so the field changes in front of you. A mistake turns the "
  "node red and the cell keeps what it had. The Vegetation panel writes its changes in here too: the script is the one true record.",
  """fn cell(): void {
    cedar.cover = 8;
    cedar.apart = 16;
    grass.cover = 30;
    clouds.on = on;
}""",
  remarks=["A cell with no script yet: the first change in the Vegetation panel makes one, a script node named after the cell.",
           "Double-click the node (scene page) or the script on the game page to open it.",
           "`wait`, objects, keys, sounds and the player give a red line: fn cell runs as the cell opens, before anything moves."],
  see=["world", "plant settings", "grass", "wind", "clouds", "script node"], status=LAND)
w("The land", "plant settings", "NAME.SETTING = value;",
  "How a named plant grows: cover, apart, slope, below, lean, size_min, size_max, patch, first, out_to, parts, seed.",
  "Set in `fn cell` (or `fn world`) for a plant named with `plant`. **cover** - the share of the land its stands cover, in percent (0: it "
  "doesn't grow). **apart** - no other plant closer, in feet. **slope** - never on ground steeper, in degrees (30). **below** - only below "
  "this share of the hills' height, in percent (100). **lean** - how much it leans with the slope, in percent (0). **size_min**, **size_max** "
  "- its size, in percent of the model's own (80, 120). **patch** - its stands are about this many feet across (80). **first** - who claims a "
  "spot first, the higher wins (100). **out_to** - drawn out to this far, in feet. **parts** - on: bends away from your feet. **seed** - "
  "another pattern of stands.",
  """pink.cover = 91;
pink.slope = 35;
pink.out_to = 1000;
pink.parts = on;
cedar.first = 300;      // trees claim their spots before the flowers""",
  remarks=["cover is a real share: `cedar.cover = 20` puts cedar stands over a fifth of the land; slope, height and apart thin out what grows inside them.",
           "A misspelt setting is a red line listing the right ones: `cedar has no cvoer - it has cover, apart, ...`."],
  see=["plant", "cell", "grass"], status=LAND)
w("The land", "grass", "grass.SETTING = value;",
  "Tall grass in patches that bends as you walk through: cover, patch, fade, low, high, thick, stiff, dry, dark, seed.",
  "**cover** - the share of the land with grass, in percent (0: none). **patch** - patches about this many feet across (92). **fade** - each "
  "patch thins out over its last few feet (6). **low**, **high** - the shortest and tallest blades, in feet (4, 6). **thick** - blades per "
  "square foot (28). **stiff** - 100 stands straight up, 0 droops (80). **dry** - towards straw (0). **dark** - a deeper green (0). **seed** - "
  "another pattern of patches.",
  """grass.cover = 30;
grass.patch = 90;
grass.low = 4;
grass.high = 6;
grass.dark = 25;""",
  see=["cell", "wind"], status=LAND)
w("The land", "wind", "wind.SETTING = value;",
  "The wind that sways the grass and flowers: strength, gusts, toward.",
  "**strength** - 0 is still, 100 a gale (50). **gusts** - on: it comes and goes; off: a steady push (on). **toward** - the way it blows, in "
  "degrees round from north (30). In an action during Play it changes at once - a storm coming in.",
  """wind.strength = 50;
wind.gusts = on;
wind.toward = 90;""",
  see=["grass", "clouds", "cell"], status=LAND)
w("The land", "clouds", "clouds.SETTING = value;",
  "This cell's clouds: on, cover, height, thick, size, drift, toward, seed.",
  "Any clouds line turns them on, unless it says `clouds.on = off;`. **cover** - how much of the sky, in percent. **height** - their bottoms, "
  "in feet. **thick** - how deep, in feet. **size** - bigger or smaller (1 is usual). **drift** - how fast, in mph. **toward** - the way they "
  "drift, in degrees. **seed** - another sky.",
  """clouds.on = on;
clouds.cover = 45;
clouds.drift = 10;      // mph""",
  see=["wind", "cell"], status=LAND)

# ---------------------------------------------------------------- Coming next
for nm, sig, short, text in [
    ("stop", "stop(OBJECT);", "Ends every task an object has.", "GameStudio's `proc_kill`."),
    ("only_one", "only_one", "At the top of a function: only one copy of it may run.", "A new copy stops the old one (GameStudio's `proc_kill(4)` / `exclusive_global`)."),
]:
    w("Coming next", nm, sig, short, text, "(not built yet)", status=PLANNED)

# ---------------------------------------------------------------- write
byname = {x["name"]: x for x in W}
def link(n, up=""):
    x = byname.get(n); return f"[{n}]({up}{x['file']}.md)" if x else n
for x in W:
    L = [f"# {x['name']}", "", f"**{x['cat']}** · {x['status']}", "", "```", x["sig"], "```", "", x["text"], ""]
    if x["params"]:
        L += ["## Parameters", ""] + [f"- **{p}** - {d}" for p, d in x["params"]] + [""]
    if x["remarks"]:
        L += ["## Remarks", ""] + [f"- {r}" for r in x["remarks"]] + [""]
    L += ["## Example", "", "```", x["example"], "```", ""]
    if x["see"]:
        L += ["## See also", "", " · ".join(link(s) for s in x["see"]), ""]
    L += ["---", "[Contents](../00_contents.md)"]
    open(os.path.join(REF, x["file"] + ".md"), "w").write("\n".join(L) + "\n")

C = ["# HEIDIC manual - contents and glossary", "",
     "Every word of HEIDIC game script, by category. Each word has its own page: what it does, an example, and words that go with it.",
     "New words get a page the day they're built. Status: **built** words work in LIME now; *planned* ones are designed but not built.", "",
     "**Chapters:** [1. Actions and wait](01_wait.md) · [2. Declarations](02_declarations.md) · [3. Events and you](03_events.md) · [4. Keys, the mouse and the player](04_keys.md) · [5. Sound](05_sound.md) · [6. Animation](06_animation.md) · [7. Physics](07_physics.md) · [8. Bots, skills and the simulation](08_bots.md) · [9. The game, main and include](09_game.md) · [10. The land: plants, grass, wind and clouds](10_land.md)", ""]
for cat, about in CATS:
    items = [x for x in W if x["cat"] == cat]
    if not items: continue
    C += [f"## {cat}", "", about, "", "| Word | Written | What it means |", "|---|---|---|"]
    for x in items:
        mark = "" if x["status"] == BUILT else " *(in CLIME - comes to LIME with the move)*" if x["status"].startswith("Built in CLIME") else " *(planned)*"
        C.append(f"| [**{x['name']}**](reference/{x['file']}.md) | `{x['sig']}` | {x['short']}{mark} |")
    C.append("")
C += ["## A-Z", "", " · ".join(f"[{x['name']}](reference/{x['file']}.md)" for x in sorted(W, key=lambda x: x['name'].lower().lstrip('.'))), ""]
open(os.path.join(OUT, "00_contents.md"), "w").write("\n".join(C) + "\n")
import json; json.dump([(x["file"], x["example"]) for x in W if x["status"] == BUILT], open(os.environ.get("EXDUMP", "/dev/null"), "w"))
print(len(W), "words,", sum(1 for x in W if x["status"] == BUILT), "built")
