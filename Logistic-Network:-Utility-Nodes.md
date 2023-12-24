# Vaccuum Supply Chest

![Vaccuum Supply Chest](https://media0.giphy.com/media/v1.Y2lkPTc5MGI3NjExd2lnaHRiZXdqMWE0ZWZrZHA0bWVodHp1cG14amp3Z3l3cGMycndkbiZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/5FMM3HlwCoUeieRRAg/giphy.gif) 
![vaccuum_chest_ui_small](https://github.com/ZenonSeth/logistica/assets/118483769/1325d6ea-8d29-4862-9e6c-f97b96209ef1)


The Vaccuum Supply Chest acts like a regular Supply chest, providing items to the network when there's requests or storage pulls items. There are two differences:

1. As the name indicates, the Vaccuum chest will collect nearby dropped items, up to a distance of 3 blocks, into its inventory, automatically making them available for the Network.
2. It cannot be used by the Network to store items in it (unlike regular Supply Chests which can be configured to allow storing from the Network)


The on/off switch in the Vaccuum Chests's inventory enables whether the chest will be collecting nearby items or not.

# Lava Furnace Fueler

<img width="500" src="https://github.com/ZenonSeth/logistica/assets/118483769/a9713668-800e-4e11-a27d-c3754d7653f9"/>

<img width="500" src="https://github.com/ZenonSeth/logistica/assets/118483769/38136845-e68d-470f-b482-248f108d5fad"/>

The Lava Furnace Fueler is a Network-connected machine that will attempt to re-fuel a [Lava Furnace](https://github.com/ZenonSeth/logistica/wiki/Getting-Started:-The-Lava-Furnace#the-lava-furnace) from any [Reservoirs](https://github.com/ZenonSeth/logistica/wiki/Logistic-Network:-Liquid-Storage#reservoirs) containing Lava that are connected to the network, thus allowing Automation of the Lava Furnace.

When configured with a minimum level, it will refuel the Lava Furnace it points to by 1 bucket if the Lava Furnace's level is or drops below the set minimum fuel level. Note that you must have [Reservoirs](https://github.com/ZenonSeth/logistica/wiki/Logistic-Network:-Liquid-Storage#reservoirs) containing Lava connected to the same network and that the Fueler will take 1 bucket at a time each time it refuels a Lava Furnace.

# Cobble Generator Supplier

![cobblegen_supplier](https://github.com/ZenonSeth/logistica/assets/118483769/0a65266c-7998-44aa-8b77-1abd78cf3dee)

The Cobble Generator Supplier acts as a supplier that generates Cobble and stores a small buffer in its inventory, providing it as a passive supply to the Network its connected to. By default it produces 1 Cobble every 2 seconds, but can be upgraded to produce up to 4 every 2 seconds.

Why a Cobble Generator when it's possible to make one with Lava and Water and a Node Breaker?

The answer is: to reduce lag. Breaking a node causes a rather expensive update to the world, recalculating lighting and getting lava or water flowing updates to trigger. Instead, the Cobble Gen provides a far less intensive way to generate Cobble while still requiring the same materials - lava and water.

# Trashcan

![trashcan](https://github.com/ZenonSeth/logistica/assets/118483769/d18ec686-6296-45a2-bf28-019e9bb0cf4c)

The trashcan is a node that deletes items. You can use it stand-alone without connecting it to a network - any time you delete an item it goes into the Last Deleted Item slot, allowing you to recover the very last item you deleted.

Alternatively, you can also connect the Trashcan to a network. When connected it will delete any items that Network Importers push into the network that cannot be stored elsewhere. 

If you only want to delete specific items from the network (instead of all excess items) you can configure that with the filter slot - the the Trashcan will delete only items configured in its filter list.