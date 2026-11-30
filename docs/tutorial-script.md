# Astroscraper tutorial script

What the tutorial shows on screen and what Vesper says, step by step, taken from the game's code. 34 steps in four parts.

## How the tutorial is run

- Each step shows one instruction in the panel and Vesper speaks one line as it opens.
- A step either waits for the Next button or moves on by itself the moment you do the thing it asks. Every step that moves on by itself also has a Skip button.
- Vesper only speaks her tutorial lines. Her normal battle lines (waves, saboteurs, yield, seams and so on) are muted except on the four steps where the fight is the lesson: Hold the line, Bank or overdrill, Drain it and Guard your lines. Win and lose lines always play.
- The first drill is held to the script from locking on until Hold the line. See step 9.
- The map is fixed, with no nests, no hive veins and no wandering enemies beyond each vein's guards. Veins do not ripen or collapse, except the one the collapse lesson spawns.

## Part 1: The basics

### 1. Welcome to Astroscraper

**On screen:** You command the **Rig**, a mobile mining laser, and its crew. Let's drill your first vein.

**Vesper says:** "Hello, Commander. I'm Vesper, your operations officer. Let's drill your first vein together."

**Moves on when:** Next button

### 2. Look around

**On screen:** Pan with `WASD` and scroll to zoom. `H` returns to the Rig.

**Vesper says:** "Pan with W, A, S, D, and scroll to zoom. H brings you home."

**Moves on when:** the camera is panned or zoomed

### 3. Select your Troopers

**On screen:** Drag a box around your blue **Troopers** to select them.

**Vesper says:** "Those blue riflemen are your Troopers. Drag a box around them."

**Moves on when:** any unit is selected

### 4. Formations

**On screen:** A vein lies **[direction]**, marked. With your Troopers selected, **right-click and drag** inside the circle: the drag is their front line.

**Vesper says:** "Right-drag with units selected to set a front line."

**Moves on when:** a formation is dragged (or the vein is found anyway)

### 5. Scout the vein

**On screen:** Pulses of light in the cracks lead to veins like this one. Your Troopers will clear its guards and find the spot to drill.

**Vesper says:** "See the pulses running through the cracks? Follow them upstream to the vein."

**Moves on when:** a unit finds the vein's mining point

**Scripted here:** The vein's guards are waiting at it from the start. They only fight once your units go in.

### 6. Dat Crystal

**On screen:** **Dat Crystal** (◆, top left) drops from enemies. Units scoop it up by walking over it.

**Vesper says:** "Found it. Dat Crystal is what we spend. Scoop it up as you go."

**Moves on when:** Next button

## Part 2: Drilling a vein

### 7. Survey it with a Stabilizer

**On screen:** Press `E` and click a **glowing hotspot** in the vein to pin a **Stabilizer**. The first one surveys the vein.

**Vesper says:** "Press E, and fire a Stabilizer into a glowing hotspot. Lead it. They drift."

**Moves on when:** the first Stabilizer is pinned on the vein

### 8. Move the Rig

**On screen:** Select the Rig (`Z`) and **right-click the mining point** in the vein.

**Vesper says:** "Select the Rig, then right-click the mining point. It's not fast, but it gets there."

**Moves on when:** the Rig is on the mining point

### 9. Start drilling

**On screen:** Press `F` to lock on, then `F` again to stop the needle on a good band. Keep off the red.

**Vesper says:** "In position. Press F to lock on, then F again to stop the needle on a good band."

**Moves on when:** the Rig locks on

**Scripted here:** From here to step 22 the drill is held: no waves, saboteurs or Quakers; the needle does not sway; a strike on red asks you to try again; the bands do not shrink; extraction stops at 12%.

### 10. Tactical pause

**On screen:** Press `Space` to **pause**. You can still give orders while paused.

**Vesper says:** "A wave's on its way. Space pauses the action, and you can still give orders."

**Moves on when:** the game is paused once

### 11. Lay a wall

**On screen:** Press `Q`, then **click and drag along the marked line** to draw a **wall**. It stands across the way the enemy will come.

**Vesper says:** "Q for walls. Click and drag across their approach."

**Moves on when:** a wall is drawn on the marked line

**Scripted here:** Marks the line to draw along, square across the direction every tutorial enemy comes from, 210 out from the Rig.

### 12. Chain it

**On screen:** **Click the wall's end**, then click the end of the next marked line to extend it. **Right-click** to finish.

**Vesper says:** "Click the end of the wall to keep it going."

**Moves on when:** two walls exist

**Scripted here:** Marks a second stretch from the wall's end, bent back toward the Rig.

### 13. Build a Turret

**On screen:** Press `T` and click the **marked end of your wall** to place a **Turret** on it.

**Vesper says:** "Press T, and drop a Turret on the end of your wall."

**Moves on when:** a Turret is placed on one of the wall's ends

**Scripted here:** Marks the wall's free end.

### 14. Man the wall

**On screen:** Unpause (`Space`). Select Troopers and **right-click a wall** to man it: they take less damage and shoot further.

**Vesper says:** "Unpause, then right-click a wall with Troopers selected. They'll take cover behind it."

**Moves on when:** a unit is manning a wall

### 15. Hold position

**On screen:** Press `X` to put selected units on **Hold**: they stay put, and fire faster side by side.

**Vesper says:** "X puts units on Hold. Side by side, they fire faster."

**Moves on when:** a unit is on Hold

### 16. Pin all three

**On screen:** Pin the vein's **other two hotspots** (`E`). Three Stabilizers unlock the **steering pad**.

**Vesper says:** "Pin the other two hotspots. Three Stabilizers make a steering triangle."

**Moves on when:** three Stabilizers are pinned

### 17. Steer the needle

**On screen:** Drag the gold **weight** on the steering pad to move the needle along the strip.

**Vesper says:** "Drag the gold weight on the pad to steer the needle."

**Moves on when:** a Stabilizer is strained by steering

### 18. The price of steering

**On screen:** Steering **strains** the Stabilizers you lean on, and the enemy goes for those. Don't lean harder than you need.

**Vesper says:** "Careful. Leaning loads those Stabilizers, and the enemy notices."

**Moves on when:** Next button

### 19. Watch the yield

**On screen:** Your pay tier shows **over the Rig**. If it turns **amber**, steer the needle back to your band.

**Vesper says:** "Your pay grade floats over the Rig while it drills. If it turns amber, steer back before it settles."

**Moves on when:** Next button

### 20. Call in support

**On screen:** A raid is coming. Press `C`, pick a **call-down** and click where it should land.

**Vesper says:** "I've got two call-downs for you. Press C, pick one, and drop it on the next wave."

**Moves on when:** a call-down is used

**Scripted here:** Gives one Orbital Lance and one Stasis Field, and sends in a small raid (six Echoes) from one side.

### 21. Tap the seam

**On screen:** A cyan **seam** has opened on the meter. Hold the needle in it for **8 seconds** for a second reward. Keep off its red sliver.

**Vesper says:** "See that cyan seam? Steer into it and hold for four seconds, but keep off the red sliver inside it. Then come back to your band."

**Moves on when:** the seam is tapped or closes

**Scripted here:** The seam opens now and stays open for at least 75 seconds. Extraction may run on to 55%.

### 22. Hold the line

**On screen:** The waves are real now. **Hold out** until the vein is drained. **Right-click an enemy** to focus fire on it.

**Vesper says:** "Now hold the line until the vein runs dry."

**Moves on when:** the vein is drained (or the overdrill offer comes up)

**Scripted here:** The script lets go: the first real wave is 10 seconds out with its warning, and saboteurs, Quakers, needle sway and ruptures are back on. Vesper's normal battle lines are allowed again.

### 23. Bank or overdrill

**On screen:** Vein tapped. `F` **banks** it. `O` **overdrills** for another reward, at the risk of losing it all.

**Vesper says:** "Vein's tapped. F banks it. O overdrills, if you're feeling brave."

**Moves on when:** the vein is banked or the overdrill ends

**Scripted here:** Vesper's normal battle lines are allowed.

### 24. Pick a reward

**On screen:** Pick an upgrade card, or sell it for Dat.

**Vesper says:** "Vein drained. Pick an upgrade, or sell it for Dat. Rerolls cost more each time."

**Moves on when:** every reward is picked

## Part 3: Veins over time

### 25. A vein about to collapse

**On screen:** Veins go **unstable and collapse**. One to the **[direction]** is about to: pin a Stabilizer on it (`E`) to buy time.

**Vesper says:** "That vein is going unstable. Get in range and pin a hotspot. Quickly."

**Moves on when:** a Stabilizer is pinned on the unstable vein

**Scripted here:** Tops up the Stabilizer stock and spawns a vein that is already unstable, with 45 seconds plus the travel time on its clock. If it collapses first, another takes its place.

### 26. Mine it in time

**On screen:** Move the Rig onto it and lock on (`F`) before the countdown ends.

**Vesper says:** "That bought some time. Get the Rig onto the mining point and lock on."

**Moves on when:** the Rig locks on to that vein

### 27. Drain it

**On screen:** Locked on: it can't collapse now. Drain it as before.

**Vesper says:** "Locked on. It can't collapse now."

**Moves on when:** that vein is drained (or lost)

**Scripted here:** A normal drill on normal rules: waves, saboteurs and Quakers come on their own clocks. Vesper's normal battle lines are allowed.

## Part 4: The deep zone

### 28. Into the Dense Field

**On screen:** This is the **Dense Field**. The Rig can't cross the violet **rift**, and **every unit needs a cable** back to the Rig.

**Vesper says:** "Welcome to the Dense Field. Rift everywhere. The Rig can't walk on it, but the Troopers can wade."

**Moves on when:** Next button

**Scripted here:** Moves the Rig and Troopers to a corridor in the Dense Field, clears enemies within 1,400, places a wreck about 780 out, and tops up Relays.

### 29. Every unit runs a cable

**On screen:** Select your Troopers and **right-click the marked spot**. Watch the cable they trail.

**Vesper says:** "Send the Troopers to the marker, and watch their cables pay out."

**Moves on when:** a unit has paid out more than 150 of cable

### 30. The end of the line

**On screen:** Send them on to the marked **wreck**. A cable only reaches **400**.

**Vesper says:** "Cables only reach so far. Push on toward the wreck, and you'll see."

**Moves on when:** a unit's cable runs out (or the wreck is salvaged)

### 31. Relays carry the line

**On screen:** Press `R` and launch a **Relay** toward the wreck. Units run their cable from the nearest Relay.

**Vesper says:** "Press R, and launch a Relay toward the wreck. It carries the line further."

**Moves on when:** a linked Relay stands away from the Rig

### 32. Chain them out

**On screen:** Launch another Relay from the first, then send your Troopers onto the wreck to **salvage** it.

**Vesper says:** "Chain another Relay out, then send them on to the wreck."

**Moves on when:** the wreck is salvaged

### 33. Guard your lines

**On screen:** Raiders are coming. If a **Relay** is destroyed, the units on it lose **Sanity** and can turn on you. Fight them off.

**Vesper says:** "Raiders incoming. Lose a Relay and the units on it lose their nerve. Protect it."

**Moves on when:** the four raiders are dead (or 60 seconds pass)

**Scripted here:** Sends four raiders across the Relay line. Vesper's normal battle lines are allowed.

### 34. That's the loop

**On screen:** Scout, drill, defend, upgrade, push deeper. Drain three veins to reveal the **contract vein**, and drain that to win.

**Vesper says:** "Scout, drill, defend, upgrade, push deeper. You're ready, Commander."

**Moves on when:** Finish tutorial / Keep playing buttons
## Voice lines waiting to be recorded

Vesper's lines are recorded clips. The script above shows the new wording, but the game still plays the old recordings for these until they are re-recorded. Players using a browser voice hear the new wording already.

**Rewritten so Vesper is not the Rig or inside it** (7 tutorial lines, and 10 battle lines not shown in this script):

- 1. Welcome: was "I'm Vesper. I run the Rig."
- 8. Move the Rig: was "Select me ... I'm not fast, but I get there."
- 13. Build a Turret: was "drop a Turret inside my ring". It now says "on the end of your wall", to match the new instruction.
- 19. Watch the yield: was "floats over me while we drill".
- 26. Mine it in time: was "Bought us time. Get me onto the mining point".
- 27. Drain it: was "It can't collapse under us now."
- 28. Into the Dense Field: was "I can't walk on it".
- Battle lines: both landing lines, the Core arrival line, the barrier-down line, "We're redlining", both patrol lines, one hull-at-half line and both hull-critical lines.

**Out of step with the game:**

- **21. Tap the seam:** Vesper says "hold for four seconds". The game and the text say 8 seconds.
- **9. Tactical pause:** Vesper says "A wave's on its way". The lesson now holds the waves back until step 22.
- **20. Call in support:** Vesper says "drop it on the next wave". A small raid is sent in for this step, so "this raid" would match better.

## What has changed

- **The on-screen text is short.** Every step is one or two sentences, 25 words at most and 16 on average. Before, most steps were a full paragraph.
- **The first drill is scripted.** Steps 9 to 21 used to run on the game's own clocks: the first wave came 17 seconds after locking on, saboteurs and Quakers followed, the needle swayed and could rupture the vein, the seam opened by itself, and the vein could finish draining before the lessons did. All of that is now held until step 22.
- **Formations comes first.** It is now step 4: the formation drag is how you first send your Troopers into the marked vein. It used to come after the Turret.
- **The wall is marked.** Steps 11 to 13 are now wall, chain, then Turret. The wall's line is drawn on the ground, square across the direction every tutorial enemy comes from, and the Turret goes on the wall's end.
- Step 20 sends in a small raid to use the call-down on. It walks straight at the middle of the marked wall.
- Step 21: the seam opens when the step does.
- Step 25: the collapsing vein has 45 seconds plus travel time on its clock. It was 22.
- Vesper's battle lines are muted outside steps 22, 23, 27 and 33.

## Left out of the short text

These details were in the old paragraphs and are no longer said anywhere in the tutorial. Most are covered by button tooltips or the Help screen.

- Trackpad panning, middle-mouse panning and `Ctrl`+`A` to select everything.
- Repair drones and what they spend Dat on.
- Free fabricator stock and paying Dat once it runs out.
- Walls starting from Turrets, and Turrets snapping onto wall ends.
- The numbers for manning a wall (25% less damage, 15% more range) and for Hold (up to 30% faster).
- That steering takes a couple of seconds to bite, and that a wider Stabilizer triangle steers further.
- Great waves, Marksmen, and the red alarm when the needle slips into the red.
- Loadouts, and that call-downs cost Dat once used up.
- Bonus Reward picks and rerolling cards.
- Relay launch rings and how far apart Relays can link.

## Still not scripted

- **Step 27, Drain it:** a normal drill, with waves, saboteurs and Quakers on their own clocks.
- **Unit voices:** your units still speak when ordered or hurt. Only Vesper is limited to the script.
- **Step 4, Scout the vein:** the fight with the vein's guards plays out however it goes.
