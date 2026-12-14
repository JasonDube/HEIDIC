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
    ("Flow", "Loops and choices."),
    ("Waiting and tasks", "The scheduler: how hundreds of actions run side by side, one frame at a time."),
    ("My object", "Reading and changing the object an action belongs to."),
    ("Cells", "Places: loading a cell."),
    ("Time", "How long a frame took, how long Play has run."),
    ("Maths", "Numbers, operators and maths functions."),
    ("Debugging", "Seeing what a script is doing."),
    ("Coming next", "Words in the design that aren't built yet."),
]

# ---------------------------------------------------------------- Program structure
w("Program structure", "main", "fn main(): void { ... }",
  "Where the game starts. Runs once when Play starts.",
  "The function every game starts with. Nitro looks for `fn main()` in the project's scripts and runs it once, when you press F8 in LIME "
  "(and, later, when someone starts the finished game). It runs before any object's action starts. `main` belongs to no object, so it has no `my`.",
  """fn main(): void {
    print("the game begins");
    load_cell("damage");    // opens <project>/cells/damage.cell
}""",
  remarks=["A project has one `main`. Two files that both have one is a mistake, shown in red.",
           "`main` can `wait` like any other function: it's a task too.",
           "Using `my` inside `main` stops it with a red line: main belongs to no object.",
           "A project with no `main` still plays: every object's action starts anyway."],
  see=["fn", "action", "load_cell", "main.hd"])

w("Program structure", "main.hd", "main.hd",
  "The project's first script file, in the project folder.",
  "Where a project's game script lives. Nitro reads `main.hd` and every other `.hd` file in the project folder and in its `scripts/` folder, "
  "as one script. The project is the folder holding `lime.project`, found from the cell you have open. (Files in `skills/` are crowd skills, not game script.)",
  """my_game/
    lime.project
    main.hd           <- fn main() and actions
    scripts/
        enemies.hd    <- more actions, read with main.hd
    cells/
        damage.cell""",
  remarks=["No scripts yet? Attributes > Action has a **Make main.hd** button. It writes a starter file and opens it.",
           "Attributes > Action > **Edit** opens the script holding the chosen action in Windows > Code.",
           "Saving a script is enough: LIME reads it again within half a second, even during Play."],
  see=["main", "action"], file="main_hd")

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
  see=["action", "main.hd"], file="attributes_action")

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
           "`var` is accepted as another spelling of `let`.",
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

# ---------------------------------------------------------------- Coming next
for nm, sig, short, text in [
    ("you", "you", "The other object in an event: the bullet that hit me.", "In an event (being hit, bumping into something), `you` is the other object. Checked: once it's gone it reads as nothing. Needed for the AUM 20 damage tutorial."),
    ("events", "my.event = NAME;", "A function that runs when something happens to my object.", "Being hit, being touched, bumping into something. The event function runs as its own task and can wait."),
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
     "**Chapters:** [1. Actions and wait](01_wait.md)", ""]
for cat, about in CATS:
    items = [x for x in W if x["cat"] == cat]
    if not items: continue
    C += [f"## {cat}", "", about, "", "| Word | Written | What it means |", "|---|---|---|"]
    for x in items:
        mark = "" if x["status"] == BUILT else " *(planned)*"
        C.append(f"| [**{x['name']}**](reference/{x['file']}.md) | `{x['sig']}` | {x['short']}{mark} |")
    C.append("")
C += ["## A-Z", "", " · ".join(f"[{x['name']}](reference/{x['file']}.md)" for x in sorted(W, key=lambda x: x['name'].lower().lstrip('.'))), ""]
open(os.path.join(OUT, "00_contents.md"), "w").write("\n".join(C) + "\n")
import json; json.dump([(x["file"], x["example"]) for x in W if x["status"] == BUILT], open(os.environ.get("EXDUMP", "/dev/null"), "w"))
print(len(W), "words,", sum(1 for x in W if x["status"] == BUILT), "built")
