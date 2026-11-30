# Astroscraper tutorial script

What the tutorial shows on screen and what Vesper says, step by step, taken from the game's code. 35 steps in four parts.

## How the tutorial is run

- Each step shows one instruction in the panel and Vesper speaks one line as it opens.
- A step either waits for the Next button or moves on by itself the moment you do the thing it asks. Every step that moves on by itself also has a Skip button.
- Vesper only speaks her tutorial lines. Her normal battle lines (waves, saboteurs, yield, seams and so on) are muted except on the four steps where the fight is the lesson: Hold the line, Bank or overdrill, Drain it and Guard your lines. Win and lose lines always play.
- The first drill is held to the script from locking on until Hold the line. See the Start drilling step.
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

**Scripted here:** From here until Hold the line the drill is held: no waves, saboteurs or Quakers; the needle does not sway; a strike on red asks you to try again; the bands do not shrink; extraction stops at 12%.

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

**On screen:** Your pay tier shows **over the Rig**. The needle has slipped onto a lower band, so it warns **▼ ${tierName(m.yieldTier).toUpperCase()} → ${tierName(stripAt(m.strip,m.anchor+m.x*ZOOM_HALF).tier).toUpperCase()}**: your pay is about to drop. **Drag the weight** to bring the needle back to your band.

**Vesper says:** "Your pay grade floats over the Rig. The needle's slipped onto a lower band. Steer it back before the pay drops."

**Moves on when:** the warning has shown and the needle is back on the paid band

**Scripted here:** Slides the weight, and the needle with it, onto a band that pays less, so the warning shows over the Rig. The way back never crosses red. If nothing in reach pays less (the strike landed on the lowest tier), a band one tier up is laid over the needle’s home and the pay raised to it. The pay cannot actually drop during this step.

### 20. First contact

**On screen:** A small raid is coming at your wall. Your units and Turret can handle this one: watch.

**Vesper says:** (no line)

**Moves on when:** the raid is dead

**Scripted here:** Sends a small raid (six Echoes) straight at the middle of the marked wall. Your units and Turret kill it.

### 21. Call in support

**On screen:** A swarm too big to shoot is coming for your wall. Press `C`, pick the **Orbital Lance** and click the middle of the clump.

**Vesper says:** "I've got two call-downs for you. Press C, pick one, and drop it on the next wave."

**Moves on when:** a call-down is used

**Scripted here:** Gives one Orbital Lance and one Stasis Field, and sends 26 Echoes at the wall. This swarm does 3% of its normal damage and takes 4% of any damage that is not a call-down, so it piles up on the wall until a call-down lands. A few seconds after the call-down, anything left is weakened so your units finish it.

### 22. Tap the seam

**On screen:** A cyan **seam** has opened on the meter. Hold the needle in it for **8 seconds** for a second reward. Keep off its red sliver.

**Vesper says:** "See that cyan seam? Steer into it and hold for four seconds, but keep off the red sliver inside it. Then come back to your band."

**Moves on when:** the seam is tapped or closes

**Scripted here:** The seam opens now and stays open for at least 75 seconds. Extraction may run on to 55%.

### 23. Hold the line

**On screen:** The waves are real now. **Hold out** until the vein is drained. With units selected, **right-click an enemy** to focus their fire on it.

**Vesper says:** "Now hold the line until the vein runs dry."

**Moves on when:** the vein is drained (or the overdrill offer comes up)

**Scripted here:** The script lets go: the first real wave is 10 seconds out with its warning, and saboteurs, Quakers, needle sway and ruptures are back on. Vesper's normal battle lines are allowed again.

### 24. Bank or overdrill

**On screen:** Vein tapped. `F` **banks** it. `O` **overdrills** for another reward, at the risk of losing it all. Take your time: it waits for you here.

**Vesper says:** "Vein's tapped. F banks it. O overdrills, if you're feeling brave."

**Moves on when:** the vein is banked or the overdrill ends

**Scripted here:** The choice waits for you: it does not bank itself, and no new waves come while it is up. Vesper's normal battle lines are allowed.

### 25. Pick a reward

**On screen:** Pick an upgrade card, or sell it for Dat.

**Vesper says:** "Vein drained. Pick an upgrade, or sell it for Dat. Rerolls cost more each time."

**Moves on when:** every reward is picked

## Part 3: Veins over time

### 26. A vein about to collapse

**On screen:** Veins go **unstable and collapse**. One to the **[direction]** is about to. **Move the Rig closer** until you can see its glowing hotspots, then pin a Stabilizer on one (`E`) to buy time.

**Vesper says:** "That vein is going unstable. Get in range and pin a hotspot. Quickly."

**Moves on when:** a Stabilizer is pinned on the unstable vein

**Scripted here:** Tops up the Stabilizer stock and spawns a vein that is already unstable, with 45 seconds plus the travel time on its clock. If it collapses first, another takes its place.

### 27. Mine it in time

**On screen:** Move the Rig onto it and lock on (`F`) before the countdown ends.

**Vesper says:** "That bought some time. Get the Rig onto the mining point and lock on."

**Moves on when:** the Rig locks on to that vein

### 28. Drain it

**On screen:** Locked on: it can't collapse now. Set up your defenses and drain it.

**Vesper says:** "Locked on. It can't collapse now."

**Moves on when:** that vein is drained (or lost)

**Scripted here:** A normal drill on normal rules: waves, saboteurs and Quakers come on their own clocks. Vesper's normal battle lines are allowed.

## Part 4: The deep zone

### 29. Into the Dense Field

**On screen:** This is the **Dense Field**. The Rig can't cross the violet **rift**, and **every unit needs a cable** back to the Rig.

**Vesper says:** "Welcome to the Dense Field. Rift everywhere. The Rig can't walk on it, but the Troopers can wade."

**Moves on when:** Next button

**Scripted here:** Moves the Rig, every unit and the drones to a corridor in the Dense Field at least 1,700 from the first lesson, clears their old orders so they stay, clears enemies within 1,400, places a wreck about 780 out, and tops up Relays.

### 30. Every unit runs a cable

**On screen:** Select **half** your units and **right-click the marked spot**. Keep the other half by the Rig. Watch the cable they trail.

**Vesper says:** "Send the Troopers to the marker, and watch their cables pay out."

**Moves on when:** a unit has paid out more than 150 of cable

### 31. The end of the line

**On screen:** Send that half on to the marked **wreck**. A cable only reaches **400**.

**Vesper says:** "Cables only reach so far. Push on toward the wreck, and you'll see."

**Moves on when:** a unit's cable runs out (or the wreck is salvaged)

### 32. Relays carry the line

**On screen:** Press `R` and launch a **Relay** toward the wreck. Units run their cable from the nearest Relay.

**Vesper says:** "Press R, and launch a Relay toward the wreck. It carries the line further."

**Moves on when:** a linked Relay stands away from the Rig

### 33. Chain them out

**On screen:** Launch another Relay from the first, then send your Troopers onto the wreck to **salvage** it. A wreck pays **Dat**, a **restock** of everything you build, or **repair drones**. Every map hides more worth finding: other wrecks, **stranded squads** that join you, and **derelict rigs** that drill for you.

**Vesper says:** "Chain another Relay out, then send them on to the wreck."

**Moves on when:** the wreck is salvaged

### 34. Guard your lines

**On screen:** Your Relays have just been destroyed, and the units they carried have lost their line. Watch the violet **Sanity** bar drain: at zero a unit **turns on you**. Keep the other half ready to fight it.

**Vesper says:** "Raiders incoming. Lose a Relay and the units on it lose their nerve. Protect it."

**Moves on when:** the units that turned are dead and nobody is cut off (or nobody was cut off after 20 seconds, or 90 seconds pass)

**Scripted here:** Destroys every Relay outright. Units beyond cable reach of the Rig lose their line, their Sanity runs out in about 16 seconds, and they turn hostile. Vesper's normal battle lines are allowed.

### 35. That's the loop

**On screen:** Scout, drill, defend, upgrade, push deeper. Drain three veins to reveal the **contract vein**, and drain that to win.

**Vesper says:** "Scout, drill, defend, upgrade, push deeper. You're ready, Commander."

**Moves on when:** Finish tutorial / Keep playing buttons
## Voice lines waiting to be recorded

Vesper's lines are recorded clips. The script above shows the new wording, but the game still plays the old recordings for these until they are re-recorded. Players using a browser voice hear the new wording already.

**Rewritten so Vesper is not the Rig or inside it** (7 tutorial lines, and 10 battle lines not shown in this script):

- Welcome: was "I'm Vesper. I run the Rig."
- Move the Rig: was "Select me ... I'm not fast, but I get there."
- Build a Turret: was "drop a Turret inside my ring". It now says "on the end of your wall", to match the new instruction.
- Watch the yield: was "floats over me while we drill. If it turns amber, steer back before it settles." It now says the needle has slipped onto a lower band.
- Mine it in time: was "Bought us time. Get me onto the mining point".
- Drain it: was "It can't collapse under us now."
- Into the Dense Field: was "I can't walk on it".
- Battle lines: both landing lines, the Core arrival line, the barrier-down line, "We're redlining", both patrol lines, one hull-at-half line and both hull-critical lines.

**No line yet:**

- **First contact:** suggested line: "Small raid coming in. Your crew can handle this one."

**Out of step with the game:**

- **Guard your lines:** Vesper says "Raiders incoming. Lose a Relay and the units on it lose their nerve. Protect it." There are no raiders now: the Relays are destroyed by the script. Suggested line: "The Relays are down. Watch their Sanity. At zero, they turn on us."

- **Tap the seam:** Vesper says "hold for four seconds". The game and the text say 8 seconds.
- **Tactical pause:** Vesper says "A wave's on its way". The lesson now holds the waves back until Hold the line.
- **Call in support:** Vesper says "drop it on the next wave". A small raid is sent in for this step, so "this raid" would match better.

## What has changed

- **The on-screen text is short.** Every step is one or two sentences. Before, most steps were a full paragraph.
- **The first drill is scripted.** From Start drilling to Tap the seam the game used to run on its own clocks: the first wave came 17 seconds after locking on, saboteurs and Quakers followed, the needle swayed and could rupture the vein, the seam opened by itself, and the vein could finish draining before the lessons did. All of that is now held until Hold the line.
- **Formations comes first.** The formation drag is how you first send your Troopers into the marked vein.
- **The wall is marked.** Wall, chain, then Turret. The wall's line is drawn on the ground, square across the direction every tutorial enemy comes from, and the Turret goes on the wall's end.
- **Watch the yield is hands-on.** The script slides the needle onto a lower band so the warning shows, and the step ends when you steer back. It used to be a paragraph to read.
- **First contact is a new step.** A small raid arrives and your units kill it. It has no Vesper line yet.
- **The call-down has a real job.** A swarm that only a call-down can kill piles up on the wall.
- **Tap the seam:** the seam opens when the step does.
- **Bank or overdrill waits for you.** It no longer banks itself, and no waves come while it is up.
- **The collapsing vein** has 45 seconds plus travel time on its clock (it was 22), and the step tells you to move closer to see its hotspots.
- **Into the Dense Field** is set at least 1,700 from the first lesson's ground, and your units come with the Rig and stay there. They used to walk back to the wall they were manning.
- **The cable steps send only half your units out.** The other half stays by the Rig.
- **Guard your lines is scripted.** The Relays are destroyed, the units out at the wreck lose their line, their Sanity runs out and they turn on you; the half you kept back fights them. It used to send four raiders.
- **Chain them out** now says what wrecks pay and that maps hide more to find: other wrecks, stranded squads and derelict rigs.
- **Drain it** now reads "Set up your defenses and drain it."
- **The tutorial card shows over the card-pick screen.**
- Vesper's battle lines are muted outside Hold the line, Bank or overdrill, Drain it and Guard your lines.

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

- **Drain it:** a normal drill, with waves, saboteurs and Quakers on their own clocks.
- **Unit voices:** your units still speak when ordered or hurt. Only Vesper is limited to the script.
- **Scout the vein:** the fight with the vein's guards plays out however it goes.
