---
title: "AutoFoosball"
github: "https://github.com/alxstack/autofoosball"
description: "This is a foosball table that can play against you. It uses a webcam to track the ball and directs motors to move 4 rods to play against you. It uses 8 motors, 4 for rotating the rods and 4 for moving the rods along aluminum extrusions. "
created_at: "2026-12-26"
total_time: "8h"
---

# December 26, 2026: Designed the CAD
<!-- fabricate:entry 7999 -->

I took the dimensions of my foosball table and I turned it into a 3d model that I could add onto. I then added four modules built from aluminum extrusion, each using two NEMA 17 stepper motors and timing belts to slide and spin the rod. I also added joints to simulate the movement. I used AI to help make a draft of the wiring that will be used but it will most likely need changes due to variations in wirings among different parts. I designed a way for a webcam to view the field, however the exact design may change after the rest of the table has been put into place. I also added a readme to display some of the project in the github repo.

![](https://fabricate.hackclub-assets.com/8346b23e9058cca6c25e706a5ba068be159158b940975f9b9e579c3fecf2e34c/image-png/autofoosball-full-model.png)
![](https://fabricate.hackclub-assets.com/a7a3a4cb329cb874db3d472969ba7d79b4049490a80986dd1b0695b3cceae639/image-gif/foosball-drive-motion.gif)

**Total time spent: 6h**

# December 26, 2026 (entry 2): Built schematic and Updated Github
<!-- fabricate:entry 8009 -->

After going through the BOM for this project I realized that many of my design decisions were too expensive and that I needed to cut down on costs so I redesigned the webcam mount and changed a few of the components to make it fit the budget and be more realistic. I also designed the schematic for the electronics to replace the previously AI-generated one with a real schematic that should fit the project.

![](https://fabricate.hackclub-assets.com/16beda42f92161cf93973f0b913d11b122c02b27127a7903d5b6980df53f3cb6/image-png/AutoFoosball-schematic.png)
![](https://fabricate.hackclub-assets.com/d592d87932185643c45df9520bbb2ba73caa9de709b0d85518176fbb88fba9e2/image-jpeg/image-1798337960124.jpg)

**Total time spent: 2h**
