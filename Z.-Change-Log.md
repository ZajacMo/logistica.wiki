# Change Log
## This change log is for archive purposes only!
## For the current release notes see the [Releases on Github](https://github.com/ZenonSeth/logistica/releases)

#### Previous, archived, releases changelog

- [1.1.0](https://github.com/ZenonSeth/logistica/releases/tag/1.1.0) Added [Wireless Transmitter and Receiver](https://github.com/ZenonSeth/logistica/wiki/Logistic-Network:-Wireless-Network)
- [1.0.2](https://github.com/ZenonSeth/logistica/releases/tag/1.0.2) Fix some crashes, make machines non-movable by mesecon pistons, other fixes/improvements
- [1.0.1](https://github.com/ZenonSeth/logistica/releases/tag/1.0.1): Fix issue with Access Point taking specific metadata items; Clear guide history stack on player leave
- [1.0.0](https://github.com/ZenonSeth/logistica/releases/tag/1.0.0): Added in-game Guide Book
- [0.9.18](https://github.com/ZenonSeth/logistica/releases/tag/0.9.18): Adjust several recipes to improve experience; add new Silverin recipe with snow; minor other improvements
- 0.9.17: Add Max Level to Pump GUI; Generify groups code for future dev work; Fix a few bugs, one which caused crashes
- 0.9.16: Fix to allow 'swapping' items from access point by delaying take from network until on_take
- 0.9.15: Fix bug with access point swapping items to wrong item mid-take due to showing formspec from allow_take function
- 0.9.14: Display errors when failing to take crafted items, or due to other reasons, on the Access Point; fixed a big crafting supplier bug and other small bugs
- 0.9.13: Add nodebox for a couple of nodes; add better tooltips/descriptions for furnace
- 0.9.12: Huge Liquids update:
  - Add liquid [Pump machine](https://github.com/ZenonSeth/logistica/wiki/Logistic-Network:-Liquid-Storage#pump) to automate filling reservoirs from liquids nodes in the world
  - Add [Bucket Filler](https://github.com/ZenonSeth/logistica/wiki/Logistic-Network:-Liquid-Storage#bucket-filler) machine
  - Add [Bucket Emptier](https://github.com/ZenonSeth/logistica/wiki/Logistic-Network:-Liquid-Storage#bucket-emptier) machine
  - Add Reservoir support for some other liquids (milk + cactus pulp) from `MCL` and `Animalia` + `Ethereal` mods
- 0.9.11: Add a full-block [Embedded Cable](https://github.com/ZenonSeth/logistica/wiki/Logistic-Network:-Creating-a-Network#embedded-cable). Add a decorative full block [Sivlerin Block](https://github.com/ZenonSeth/logistica/wiki/Craft-Items#silverin-block).
- 0.9.10: Add i3 Lava Furnace recipe support
- 0.9.9: Adds support for Mineclone2 and Mineclonia, along minetest_game
- 0.9.8: Add Unified Inventory support for Lava Furnace recipes. Improve tooltips on Mass Storage and Cobble Gen
- 0.9.7: Update the registered tool to use approrprate API calls so to show up in creative inv when needed
- 0.9.6: Fix for Lava Furnace Refueler crash when it attempts to refuel an unloaded block
- 0.9.5: Fix for duplication issue in crafting supplier with recipes that substitute items.
- 0.9.4: Added the [Lava Furnace Fueler](https://github.com/ZenonSeth/logistica/wiki/Logistic-Network:-Utility-Nodes#lava-furnace-fueler) to allow automation of the [Lava Furnace](https://github.com/ZenonSeth/logistica/wiki/Getting-Started:-The-Lava-Furnace#the-lava-furnace)
- 0.9.2: Fix bug with crafting suppliers sometimes erasing items when used in a chain (aka one supplier using another supplier)
- **0.9.0: Added portable liquid [Reservoirs](https://github.com/ZenonSeth/logistica/wiki/Logistic-Network:-Liquid-Storage) - also accessable remotely via Wireless Access Pad**
- 0.8.5: Added [cable size setting](https://github.com/ZenonSeth/logistica/wiki/Logistic-Network:-Creating-a-Network#cable-size-settings). Fixed minor mass storage and supplier behavior bugs.
- 0.8.4: Fixes a few crashes when running on Minetest 5.4.0
- 0.8.3: Fixes settings loading compatibility issue due to usage of new API
- 0.8.2: Fixes and improvements to Access Point/Pad logic due to detached inventory
- 0.8.1: Increase inter-mod compatibility (specifically with some TA machines)
- 0.8.0: [Wireless Access Pad](https://github.com/ZenonSeth/logistica/wiki/Logistic-Network:-The-Wireless-Access-Pad) added! Access your storage from potentially anywhere!
- 0.7.3: Added Cobble Generator Suppler. Greatly improved network lookup with multiple networks. 
- 0.7.2: Improve Toggleable cable appearance; Improve older nodes' text
- 0.7.1: Added Crafting Suppliers; Added Autocrafters; Added Toggleable Cables (also prevent infinite recursive search in network)
- 0.6.4: Fixes for Mass Storage crash and not removing display item properly in some cases
- 0.6.3: Added Vaccuum Chest and Trashcan; fixed network consistency issues
- 0.6.2: Fix crash in Tool Box when trying to take an item out
- 0.6.1: Added Crafting grid to Access Point, Fixes lots of bugs, [Full info on github](https://github.com/ZenonSeth/logistica/releases/tag/0.6.1)
- 0.6 : Initial release with functioning base machines