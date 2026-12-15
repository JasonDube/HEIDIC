# HEIDIC Manual, Part 6: Animation

[Contents and glossary: every word, with an example](00_contents.md) · [Part 1: Actions and wait](01_wait.md) · [Part 2: Declarations](02_declarations.md) · [Part 3: Events and you](03_events.md) · [Part 4: Keys, the mouse and the player](04_keys.md) · [Part 5: Sound](05_sound.md) · [Part 7: Physics](07_physics.md) · [Part 8: Bots](08_bots.md) · [Part 9: The game, main and include](09_game.md)

> Status (Dec 14 2026): **built** in LIME (step 6): `play_anim`, `loop_anim`, `wait_anim`, `animate`, with speed, and the checks in section 8. Demo: open HeidicDemo's `cells/enemy.cell` and press F8, then shoot the guards in the head, the body or the leg (the script is `scripts/enemy.hd`).

A model can carry **animations**: named clips like `walk`, `run`, `idle`, or AUM 20's `head`, `middle` and `leg` (a guard reeling from a shot to the head, the body, the leg). This part lets a script play them on its object.

This part plays **vertex animation**: each frame of a clip stores where every point of the model is, as GameStudio's `.mdl` models do. LIME packs those frames into a texture and the graphics card plays them back, which is cheap enough for hundreds of animated objects at once. (Animation with bones, which can bend on the fly to reach, look or fall, is a later part.)

In GameStudio you played a clip by setting its frame yourself, every frame of the game:

```
my.skill10 = 0;
while (my.skill10 < 80) {
    ent_cycle("head", my.skill10);      // show "head" at skill10 percent
    my.skill10 += 4 * time;
    wait (1);
}
```

HEIDIC keeps that (`animate`), and adds words that do the counting for you, the same way `play_sound` and `loop_sound` work.

---

## 1. Playing a clip once: `play_anim`

```
action enemy() {
    on hit {
        play_anim("head");          // reels back, once
    }
    while true { wait(1); }
}
```

- **`play_anim("NAME");` plays that clip once**, at the speed it was made, then **holds its last frame**. The guard that reeled back stays reeled back until something else plays.
- **It doesn't wait.** The script carries on at once, while the clip plays, like `play_sound`.
- **The name is in quotes** because it comes from the model file, not from the script. Capitals don't matter: `"Head"` finds `head`. A name the model doesn't have is a red line in Play listing the clips it does have: `enemy has no clip "haed" - it has idle, head, middle, leg`.
- **Starting a clip stops the one before.** There's one clip at a time per object. It switches straight away, with no blending between clips.

---

## 2. Over and over: `loop_anim`

```
action walker() {
    loop_anim("walk");              // walks in place, forever
    while true {
        move(5 * dt, 0, 0);         // and moves forward, 5 feet a second
        wait(1);
    }
}
```

- **`loop_anim("NAME");` plays the clip over and over** until another clip starts.
- **The clip only animates; it doesn't move the object.** A walk cycle walks on the spot; `move` (Part 3) carries the object forward. Matching the two so the feet don't slide is the script's job: a faster `move` wants a faster clip (section 4).
- **Until a script plays a clip, a model plays its `idle` clip by itself** (or its first clip), as it does in the editor. To be sure what it does from the start, put `loop_anim("idle");` at the top of the action.

---

## 3. Waiting for a clip: `wait_anim`

```
on hit {
    stop on hit;
    play_anim("head");
    wait_anim();                    // until the clip has played to its end
    play_anim("leg");               // then folds at the knee
}
```

- **`wait_anim();` waits until my object's `play_anim` clip reaches its end**, then the script carries on. It's a wait like `wait_seconds`: other tasks keep running.
- **On a looping clip, `wait_anim();` waits for the end of the current loop**, so a walk can finish its step before a stop.
- **With no clip playing, it doesn't wait at all.**

---

## 4. How fast: the speed

```
play_anim("head", 50);              // half speed: a slow-motion stagger
loop_anim("walk", 200);             // twice as fast
```

- **A number after the name is the speed**, in percent: 100 (the start) is as made, 50 is half speed, 200 double. 0 freezes the clip where it is.
- **Changing speed while it plays:** call `loop_anim` again with the same clip and a new speed. It carries on from where it is, at the new speed, instead of starting over.

---

## 5. Setting the frame yourself: `animate`

```
let p = 0;
while p < 100 {
    animate("head", p);             // "head" at p percent
    p += 40 * dt;                   // 2.5 seconds to play it through
    wait(1);
}
```

- **`animate("NAME", PERCENT);` shows the clip at that point**, 0 the first frame, 100 the last. GameStudio's `ent_animate` and `ent_cycle`.
- **Between frames it blends smoothly.** At 50% of a 6-frame clip, the model is halfway between frames 3 and 4, not stuck on one of them.
- **It stops any `play_anim` or `loop_anim` on my object**: from then on, the script is in charge of the frame.
- Use it when a clip should follow something else: a door's opening clip following how far a lever is pulled, or a walk keeping pace with how fast the object really moved.

---

## 6. Which models animate

- **A model converted from GameStudio with `mdl2lime`** brings its clips with it. AUM 20's `enemy.mdl` has `idle`, `head`, `middle` and `leg`.
- **Placed in a cell, or made with `create`:** both work. Every copy plays its own clip at its own frame, so ten guards each react to their own hits.
- **A model with no animations** that gets `play_anim` is a red line in Play: `crate has no animations`.
- **The body for hits stays the same box** (Part 3), whatever the clip is doing. A guard bending over is still hit where it was standing. Hits on the moving shape come with the bones part.
- **When Play ends**, every object goes back to what it played in the editor.

---

## 7. AUM 20's enemy in HEIDIC

GameStudio's version read the heights of three points on the model every frame (head, belly, leg, with `vec_for_vertex`) to decide where the bullet hit, then played that clip with `ent_cycle` and a counter. In HEIDIC:

```
model bullet = "bullet.glb";

action enemy() {
    loop_anim("idle");                        // standing
    on hit {
        stop on hit;                          // stop listening for hits: one shot is enough
        let height = hit.y - my.y;            // where on the body, in feet from the feet (he's 7 ft 6 in tall)
        if height > 6 { play_anim("head"); }
        else if height > 3 { play_anim("middle"); }
        else { play_anim("leg"); }
        remove(you);                          // the bullet is used up
    }
    while true { wait(1); }
}
```

- **Gone from the original:** the three `vec_for_vertex` heights read every frame, `skill5`, `skill10`, the three counting loops and the "skip the last frame" `< 80`.
- **With Part 4's gun and Part 5's gunshot**, this is the whole AUM 20 tutorial: walk up, aim, click, bang, and the guard reels from where you hit it.

---

## 8. What gets checked

When the scripts are read (red in Attributes > Action, on the script's node, and on screen in Play):

- `play_anim`, `loop_anim` or `animate` with no name in quotes;
- `animate` without a percent;
- any of these in `main`, which has no object.

During Play (red on screen, the task carries on):

- a clip name the model doesn't have, with the list of names it does have;
- an object whose model has no animations.

---

## 9. Words this part adds

| Word | Written | Means |
|---|---|---|
| play_anim | `play_anim("head");`  `play_anim("head", 50);` | play a clip once, then hold its last frame; speed in percent |
| loop_anim | `loop_anim("walk");` | play a clip over and over |
| wait_anim | `wait_anim();` | wait until my clip has played to its end |
| animate | `animate("head", 40);` | show a clip at that percent: the script sets the frame |

---

## 10. Build step 6

1. An object in Play whose model has vertex animation is drawn by LIME's animation player (the one the crowds use), each copy with its own clip and frame.
2. `play_anim`, `loop_anim`, `wait_anim`, `animate`, with speed.
3. Clip names checked against the model in Play, with the list when one is wrong.
4. Everything back to what it played in the editor when Play ends. (Recorded clips now play in Play too: before, they only moved in the editor.)
5. The checks in section 8.

**Demo:** `cells/enemy.cell` is Part 4's room. When Play starts, AUM 20's own enemy (`enemy.mdl`, converted with `mdl2lime` to `models/aum20_damage_enemy.glb`) stands in place of each blue post (`enemy_spot` uses `create`, then removes the post until Play ends). Shoot one in the head, the body or the leg and it plays that clip; a line on screen says which.

---

## 11. Choices to check

These are my picks; change any before it's built:

1. **Clip names are in quotes** (`play_anim("head")`), because they come from the model, not the script, and can only be checked in Play.
2. **Words like the sound words:** `play_anim` once, `loop_anim` over and over, and `wait_anim` to wait. Plus GameStudio's frame-by-percent as `animate`.
3. **`play_anim` holds the last frame** when it ends, rather than going back to the first.
4. **No blending between clips** in this part: a new clip starts straight away.
5. **Clips don't move the object**: `move` does, and the script matches the two.
6. **Hits stay on the box** while animating; hits on the moving shape come with bones.
