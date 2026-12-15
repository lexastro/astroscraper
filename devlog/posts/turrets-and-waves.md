TITLE: Turrets, Waves and Control
THUMB: stuck-wave.jpg
SUMMARY:
- Turrets become rotary guns that spin up, turn at a set rate and overheat
- Turret gear adds new turret types: Flak, Lance, Shield and Mortar
- Smarter waves that split, feint and look for gaps, and enemies that no longer appear out of nowhere
- Unit order buttons, draggable squad cards, and many smaller controls
- A Map editor and a Balance panel for testing
BODY:
## Rotary turrets

Turrets used to aim perfectly and turn instantly. Now they're rotary guns that spin up, spray lighter bullets, turn at a fixed rate while still firing, and build heat until they have to vent. Heat drains whenever they stop, so a cleared area cools them off quickly. They got a gatling sound to match, with only the nearest few voiced so a line of them stays bearable.

The Rig now has two turret slots, and turret gear fitted there adds a new type with its own build button: Flak for swarms and fliers, Lance for a beam through a whole line, Shield for a dome that soaks damage, Mortar for shooting over walls. On the hub, the Turret button opens into a row of the types you have.

IMG: turret-dial.jpg | A sketch of the Rig hub's buttons, with the turret button opening into a choice of turret types.

The Shield Turret's flat disc became a glass dome where each hit blooms a small patch of hex plates. After a look at the defence lesson's wording we settled how it should work: it only soaks attacks from outside, so enemies that get inside hit at full strength.

## Waves with a plan

Watching the defence lesson showed a wider problem: every enemy went for the same turret. Instead of fixing it only there, we changed how waves behave everywhere. From a vein's second wave on, about half arrive with a plan, either a split from two sides or a feint with the main body behind it, and the warning says which. A swarm held at a wall sends part of itself round to look for a gap or a weaker stretch, and waves spread out over your walls and turrets instead of all rushing the nearest one. Enemies also stopped squeezing through crystal clumps and tiny gaps between walls and rock.

IMG: stuck-wave.jpg | The kind of pile-up that prompted the pathfinding work: a wave pressed against a wall in the Dense Field.

IMG: wall-gap.jpg | How small a gap between a wall and rock the swarmers could squeeze through before the fix.

We also went through all the spawning code after enemies kept appearing beside our squads for no clear reason. Patrols, ambushes and the bigger threats now start out of sight and walk in, and warnings say which side they come from.

## Control

Unit orders are now a row of icon buttons under the squad cards, always visible and dimmed when they don't apply. Squad cards can be dragged to reorder them or to move them in and out of control groups. You can select the Rig together with your units and move them as one, click a Turret to set its target, and destroy a Stabilizer to pin it somewhere else. Walls can be manned from either side, the Marksman's Power shot marks every enemy it will blow up while you aim, and repair drones work on a balance slider between the Rig and everything else. Paladins and Troopers also got 26 new lines, because hearing "let them come" over and over was getting old.

IMG: order-bar.jpg | A wireframe for the row of unit order buttons.

## Tools

For testing, there's a debug Balance panel with sliders for nearly every number, and a <strong>Map editor</strong> on the main menu for painting ground, placing veins and nests, and play-testing the result as a stop in a real run. It checks as you go that the Rig can reach the breach vein and the exit.

IMG: map-editor.jpg | The Map editor: ground brushes and pieces on the left, the map in the middle, and checks that the map can be played on the right.
