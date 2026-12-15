# HEIDIC Manual, Part 5: Sound

[Contents and glossary: every word, with an example](00_contents.md) · [Part 1: Actions and wait](01_wait.md) · [Part 2: Declarations](02_declarations.md) · [Part 3: Events and you](03_events.md) · [Part 4: Keys, the mouse and the player](04_keys.md) · [Part 6: Animation](06_animation.md) · [Part 7: Physics](07_physics.md) · [Part 8: Bots](08_bots.md) · [Part 9: The game, main and include](09_game.md)

> Status (Dec 14 2026): **built** in LIME (step 5): `play_sound`, `loop_sound`, `stop_sound`, with an object and a volume, and the checks in section 7. LIME's sound is **miniaudio** (public domain / MIT-0, `third_party/miniaudio`). Demo: open HeidicDemo's `cells/gun.cell` and press F8: every click bangs (`sounds/gunshot.wav`, trimmed to the bang), and wind blows from the back wall: a line on screen says so, N1 stops it (`stop_sound`), N2 starts it again (`loop_sound`). The script is `scripts/gun.hd`.

Part 2 let a script declare its sounds at the top of a file (`sound gunshot = "gunshot.wav";`), and LIME checks they exist. This part plays them: a gunshot when the player fires, a yelp from a guard when it's hit, a fire crackling in a corner for as long as the level runs.

In GameStudio that was `snd_play(sound, volume, balance)` for a sound heard the same everywhere, and `ent_playsound(entity, sound, volume)` for a sound coming from an entity. HEIDIC keeps those two ideas in one word.

---

## 1. Playing a sound: `play_sound`

```
sound gunshot = "gunshot.wav";          // sounds/gunshot.wav in the project

fn main(): void {
    on key mouse_left {
        play_sound(gunshot);            // bang - heard the same wherever you are
    }
}
```

- **`play_sound(NAME);` plays the sound once**, from start to end, and the script carries on at once: it doesn't wait for the sound to finish.
- **Each call is a new copy.** Click five times quickly and five shots overlap, as real shots would. Up to 32 sounds play at once; past that, the oldest one stops to make room.
- **The name is one declared with `sound`** at the top of a file (Part 2). The file is in the project's `sounds/` folder. A name that isn't declared is a mistake, shown in red.

---

## 2. A sound from an object: `play_sound(NAME, my)`

```
var my.health = 3;
sound yelp = "yelp.wav";

action guard() {
    on hit {
        play_sound(yelp, my);           // comes from the guard
        my.health -= 1;
    }
    while true { wait(1); }
}
```

- **With `my`, `you` or `player` after the name, the sound comes from that object.** Close by it's loud; far away it's quiet. To the player's left, it's in the left ear. GameStudio's `ent_playsound`.
- **It stays where it started.** The sound plays from where the object was when it began; a bullet that flies on doesn't drag its bang along with it.
- **Without an object, the sound is everywhere:** the same in both ears at any distance. That's right for the player's own gun, a door chime, a score "ding".
- **`play_sound(gunshot, player)`** is a sound from where the player stands, which means centred and full: the same as plain `play_sound(gunshot)`.

### How far a sound carries

- **Full loudness within 10 feet**, half as loud at 20 feet, a quarter at 40, and so on, the way sound fades outdoors.
- **Fully silent at 300 feet.** A sound further away than that isn't played at all.
- These are the same for every sound in this part. A later part can give each sound its own range.

---

## 3. How loud: the volume

```
play_sound(gunshot, 50);                // half as loud
play_sound(yelp, my, 30);               // from me, quietly
```

- **A number after the name (or after the object) is the volume**, 0 to 100. 100 (the start) is the sound as recorded; 50 is half; 0 is silent. GameStudio used the same 0 to 100.
- **Over 100 is allowed, up to 200**, for a sound that was recorded too quiet. Past 200 is a mistake, shown in red.

---

## 4. A sound that keeps playing: `loop_sound`, `stop_sound`

```
sound crackle = "fire_crackle.wav";

action campfire() {
    loop_sound(crackle, my);            // crackles until the fire goes out
    wait_seconds(60);
    stop_sound(crackle, my);            // out after a minute
}
```

- **`loop_sound(NAME, my);` plays the sound over and over** from my object, for wind, fire, machinery, music. It takes a volume too: `loop_sound(crackle, my, 40);`.
- **`stop_sound(NAME, my);` stops that loop** on my object. Stopping a sound that isn't playing does nothing.
- **A loop follows its object** if the object moves (a car's engine), unlike `play_sound`.
- **A loop ends by itself when its object is removed**, or when Play ends.
- **Background music** is a loop with no object: `loop_sound(music);` and `stop_sound(music);`, heard the same everywhere.
- **One loop of each sound per object.** Calling `loop_sound(crackle, my)` again while it's already crackling changes nothing.

---

## 5. Sound files

- **The `sounds/` folder** in the project: `sound gunshot = "gunshot.wav";` means `<project>/sounds/gunshot.wav` (or, failing that, the project folder itself), as Part 2 says.
- **`.wav`, `.mp3`, `.ogg` and `.flac`** all play. `.wav` is best for short sounds like shots: an `.mp3` has a sliver of silence at the start.
- **Loaded when Play starts**, before `main` runs, so the first shot doesn't stutter.
- **Change a sound file and press F8 again:** the new version plays. No need to restart LIME.
- **A missing or broken file** is a red line naming it; the game still runs, and that sound is silent.
- **Silence at the end of a file doesn't matter**: a 3-second file with a half-second bang is fine. Silence at the *start* does: it makes the sound late.

---

## 6. AUM 20's gun with its sound

Part 4's gun, now with GameStudio's `snd_play (bullet_wav, 50, 0);`:

```
model bullet = "bullet.glb";
sound gunshot = "gunshot.wav";

fn main(): void {
    on key mouse_left {
        create(bullet, player.x, player.y + 5, player.z, bullet_fly);
        play_sound(gunshot, 50);        // the player's own gun: heard everywhere, half volume
    }
}
```

And a guard that's hit makes its sound from where it stands, so a guard to your left yelps in your left ear:

```
on hit {
    play_sound(yelp, my);
    ...
}
```

---

## 7. What gets checked when the scripts are read

Mistakes are shown in red in Attributes > Action, on the script's node in the Node Graph, and on screen in Play:

- a sound name that isn't declared with `sound` (with a "did you mean" guess);
- a name declared as something else (`play_sound(bullet)` where `bullet` is a model);
- `my` in `main` (main has no object), and `you` where there's no `you` (as in Part 3);
- a volume past 200, or below 0, written as a plain number.

---

## 8. Words this part adds

| Word | Written | Means |
|---|---|---|
| play_sound | `play_sound(NAME);`  `play_sound(NAME, my, 50);` | play a sound once: everywhere, or from an object; volume 0-100 |
| loop_sound | `loop_sound(NAME, my);` | play a sound over and over, until stopped |
| stop_sound | `stop_sound(NAME, my);` | stop a loop |

---

## 9. Build step 5

1. A sound system for LIME: **miniaudio** (free, one file, used by many engines), ported in whole. It plays through your speakers on Linux and Windows and places sounds in 3D around the listener.
2. The listener is the player in Play: their position and which way they face, every frame.
3. Sounds declared with `sound` are loaded when Play starts.
4. `play_sound`, `loop_sound`, `stop_sound`, with the object and volume.
5. Everything stops when Play ends.
6. The checks in section 7.

**Demo:** Part 4's gun cell with your gunshot (from the Dec 14 daily, renamed `sounds/gunshot.wav`): every click bangs. The guards say where they were hit as before. Behind them, a loop plays from the back wall, so you hear it get louder as you walk up to it and move from ear to ear as you turn.

---

## 10. Choices to check

These are my picks; change any before it's built:

1. **One word, `play_sound`**, with an optional object and an optional volume, instead of GameStudio's two words (`snd_play` and `ent_playsound`).
2. **The sound stays where it started**, rather than following a moving object.
3. **One fixed range for every sound** (full within 10 feet, silent at 300) in this part.
4. **Up to 32 sounds at once**; the oldest stops when a 33rd starts.
5. **`loop_sound` / `stop_sound` are in this part**, for fires, machines and music.
6. **The volume is 0 to 100**, like GameStudio, with up to 200 allowed.
