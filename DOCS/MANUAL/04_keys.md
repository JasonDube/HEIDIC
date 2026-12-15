# HEIDIC Manual, Part 4: Keys, the mouse and the player

[Contents and glossary: every word, with an example](00_contents.md) · [Part 1: Actions and wait](01_wait.md) · [Part 2: Declarations](02_declarations.md) · [Part 3: Events and you](03_events.md) · [Part 5: Sound](05_sound.md) · [Part 6: Animation](06_animation.md) · [Part 7: Physics](07_physics.md) · [Part 8: Bots](08_bots.md) · [Part 9: The game, main and include](09_game.md)

> Status (Dec 14 2026): **built** in LIME (step 4): `key.NAME`, `on key NAME`, `on click`, `mouse.move_x/move_y`, `player`, `distance`, and the checks in section 8. Demo: open HeidicDemo's `cells/gun.cell` and press F8 (the script is `scripts/gun.hd`). There the gun is a small box by the start with `on key mouse_left` in its action, so it fires only in that cell; a game's gun goes in `main`, as in section 7.

Until now a game ran by itself: the turret fired on a timer, and the player could only walk. This part lets the person playing **do** things: press a key, click the mouse, click *on* something. It also lets a script ask where the player is and where they're looking, so a gun can fire where they aim.

In GameStudio, keys were numbers (`key_w` is 1 while W is held) and events (`on_space = jump;`), the mouse had its own (`mouse_left`, `mouse_force`), and clicking an entity needed `enable_click` plus `my.event`. HEIDIC keeps the GameStudio idea, with one list of key names used two ways, and `on` blocks from Part 3.

---

## 1. Holding a key: `key.NAME`

```
action lift() {
    while true {
        if key.up { my.y += 4 * dt; }       // rises while the up arrow is held
        if key.down { my.y -= 4 * dt; }
        wait(1);
    }
}
```

- **`key.w` is `true` (1) while W is held**, `false` (0) when it isn't. GameStudio's `key_w`.
- **Read it every frame** in a loop with `wait(1)`, like above. It's for things that go on *while* a key is down: lifting, charging, aiming.
- **Two keys as a number** work the GameStudio way: `move((key.i - key.k) * 10 * dt, 0, 0);` drives forward on I and back on K.

---

## 2. Pressing a key: `on key NAME`

```
fn main(): void {
    on key h {
        print("hello");                     // once per press of H
    }
}
```

- **`on key h { ... }` runs once each time H goes down.** Holding it doesn't repeat it; let go and press again for the next one. GameStudio's `on_h = function;`.
- **It's an `on` block** (Part 3): reaching it switches it on, it runs as its own task beside the rest, one at a time, and `stop on key h;` switches it off.
- **In an action, every object with that action reacts.** Ten doors with `on key e` all open when E is pressed. To open only the one you're looking at, use `on click` (section 4).
- **In `main`, an `on` block lasts all game.** `main` is the game itself, so its key blocks stay on until Play ends, even after `main` reaches its end. (In Part 3 `on` blocks were only allowed in actions; keys and clicks are the exception, because they don't belong to any object.)

---

## 3. Key names

One list of names, used in both `key.NAME` and `on key NAME`:

| Names | Keys |
|---|---|
| `a` ... `z` | the letters |
| `n0` ... `n9` | the number keys along the top (`n1` for 1: a name can't start with a digit) |
| `space`  `enter`  `tab`  `backspace` | |
| `shift`  `ctrl`  `alt` | either side |
| `up`  `down`  `left`  `right` | the arrow keys |
| `f1` ... `f12` | except F8 (below) |
| `mouse_left`  `mouse_right`  `mouse_middle` | the mouse buttons |

- **The mouse buttons are keys too:** `key.mouse_left` is true while the left button is held, and `on key mouse_left { ... }` runs once per click. GameStudio's `mouse_left`.
- **A name HEIDIC doesn't know is a mistake**, shown in red with a guess: `on key spcae` gets "did you mean space?".

### The keys the walk already uses

In Play, LIME's walk uses **W A S D** (walk), **the mouse** (look), **Space** (jump), **Shift** (run) and **F** (fly). A script can read these too (`key.space` is true while the player jumps), and its `on key` blocks run as well: the walk doesn't take them away.

Two keys belong to LIME and never reach a script:
- **Esc** leaves Play.
- **F8** starts and stops Play.

---

## 4. Clicking on an object: `on click`

```
action door() {
    on click {
        print("the door opens");
        my.pan += 90;
    }
    while true { wait(1); }
}
```

- **`on click { ... }` runs when the player clicks on me**: the left mouse button pressed while the dot in the middle of the screen is on my object. GameStudio's `enable_click` and `event_click`.
- **Only the object under the dot reacts**, the nearest one if several are in line. Ten doors with this action: the one you're looking at opens.
- **Inside the block, `you` is the player**, and **`hit.x/y/z` is the spot the dot was on**, in feet.
- **Any distance counts.** To make a door open only from close by, check the distance yourself:

```
on click {
    if distance(you, my) < 8 { my.pan += 90; }   // within 8 feet
}
```

- **`distance(A, B)`** is how far apart two of `my`, `you` and `player` are, in feet, in a straight line (x, y and z together). **The order doesn't matter:** `distance(you, my)` and `distance(my, you)` are the same number. It measures from each object's middle point, and from where the player's feet are. GameStudio's `vec_dist(my.x, you.x)`.

- **What counts as "on" my object** is its box, the same body `move` uses (Part 3), so clicking the empty air inside a doorway's box still counts as clicking the doorway.

---

## 5. The mouse moving: `mouse.move_x`, `mouse.move_y`

```
action turret_gun() {
    while true {
        if key.mouse_right {                        // hold the right button to steer the gun
            my.pan -= mouse.move_x * 0.2;
            my.tilt -= mouse.move_y * 0.2;
        }
        wait(1);
    }
}
```

- **`mouse.move_x` is how far the mouse moved sideways this frame**, `mouse.move_y` up and down, in screen dots (pixels). Right and down are positive. GameStudio's `mouse_force`, without the time factor: a frame's movement is already a frame's.
- **In Play the mouse also turns the view**, as it always has. A script reading `mouse.move_x` doesn't stop that.

---

## 6. The player: `player`

```
fn main(): void {
    on key p {
        print("I'm this many feet along", player.z);
    }
}
```

**`player` is the person playing**: where they stand and which way they look. It reads like `my` and `you`:

| Word | Means |
|---|---|
| `player.x`  `player.y`  `player.z` | where the player's feet are, in feet |
| `player.pan` | which way they face, left and right, in degrees (the same way as `my.pan`) |
| `player.tilt` | how far they look up (+) or down (-), in degrees |

- **The eyes are 5½ feet above the feet:** something at `player.y + 5.5` is at eye height.
- **It's the same object as `you` in Part 3's player blocks:** when the player walks into a coin, `you.z` and `player.z` are the same.
- **In this part a script reads the player but doesn't move them.** Setting `player.x` is a mistake, shown in red. Moving the player (teleports, being pushed, a script that takes over the walk) comes in a later part.
- **`player` works anywhere**, in `main` too, while Play is on.

---

## 7. AUM 20's player in HEIDIC

GameStudio's player action moved the camera, read the keys for walking, and fired a bullet on the left mouse button. In LIME the walking and looking are already done by Play's walk, so what's left is the gun:

```
model bullet = "bullet.glb";
sound gunshot = "gunshot.wav";

fn main(): void {
    on key mouse_left {                                       // once per click
        create(bullet, player.x, player.y + 5, player.z, bullet_fly);
        play_sound(gunshot, 50);                              // Part 5
    }
}

action bullet_fly() {
    my.pan = player.pan;                                      // fly where the player looks
    my.tilt = player.tilt;
    on hit { remove(my); }
    on blocked { remove(my); }
    let flown = 0;
    while flown < 250 {
        flown += move(300 * dt, 0, 0);                        // 300 feet a second
        wait(1);
    }
    remove(my);
}
```

- **Gone from the original:** the camera code, the `key_w - key_s` walking, the floor trace, `while (mouse_left == 1) {wait (1);}` (the "wait for the button to come up" loop: `on key` already runs once per click), and the first-frames `passable` trick (a bullet never hits the player who fired it).
- **`play_sound(gunshot, 50)`** is a word from Part 5 (sound), not this one.
- **With Part 3's guard** (`on hit` reading `hit.y`), this is the whole damage tutorial: walk up, aim at a guard, click, and it says where it was hit.

---

## 8. What gets checked when the scripts are read

Mistakes are shown in red in Attributes > Action, on the script's node in the Node Graph, and on screen in Play:

- a key name HEIDIC doesn't know (`key.spcae`, `on key f13`), with a guess;
- `on key esc` or `on key f8` (they belong to LIME);
- `on click` outside an action (it needs an object to click on);
- setting `player.x` (or any `player.` value).

---

## 9. Words this part adds

| Word | Written | Means |
|---|---|---|
| key. | `key.space` | true while that key (or mouse button) is held |
| on key | `on key NAME { ... }` | run this once each time that key goes down |
| click | `on click { ... }` | the player clicked on my object |
| mouse.move_x mouse.move_y | `mouse.move_x` | how far the mouse moved this frame, in screen dots |
| player | `player.z` | the person playing: where they stand, which way they look |
| distance | `distance(you, my)` | how far apart two of my / you / player are, in feet (either order) |

---

## 10. Build step 4

1. Keys and mouse buttons read each frame in Play: `key.NAME`.
2. `on key NAME`, in actions and in `main` (where it lasts all game).
3. `on click`: a line from the eyes through the dot to the nearest object's box.
4. `mouse.move_x`, `mouse.move_y`.
5. `player.x/y/z/pan/tilt`, read-only, and `distance(A, B)` (added Dec 14, Jason: one check instead of two joined by `&&`).
6. The checks in section 8.

**Demo:** the damage cell from Part 3 with a gun. Walk in with W A S D, aim the dot at a guard and click: a bullet flies where you look, and the guard says whether it was a head, body or leg shot. One guard also has `on click`: click it from close by and it says "don't shoot me". H prints the player's place.

---

## 11. Choices to check

These are my picks. Change any of them before it's built:

1. **One list of key names for keys and mouse buttons** (`key.mouse_left`, `on key mouse_left`), instead of separate `mouse.left` words.
2. **`on key` runs on the press only.** No `on release` for now: `while key.space { wait(1); }` waits for a key to come up.
3. **`on` blocks for keys may sit in `main`** and last all game.
4. **`on click` is the left button only**, and any distance counts.
5. **The player is read-only in this part.** Moving the player comes later.
6. **The number keys are `n0` to `n9`.**
