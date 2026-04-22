# Vaccuum Supply Chest

![Vaccuum Supply Chest](images/vaccuum_chest.gif) 
![vaccuum_chest_ui_small](images/vaccuum_chest_ui.png)


The Vaccuum Supply Chest acts like a regular Supply chest, providing items to the network when there's requests or storage pulls items. There are two differences:

1. As the name indicates, the Vaccuum chest will collect nearby dropped items, up to a distance of 3 blocks, into its inventory, automatically making them available for the Network.
2. It cannot be used by the Network to store items in it (unlike regular Supply Chests which can be configured to allow storing from the Network)


The on/off switch in the Vaccuum Chests's inventory enables whether the chest will be collecting nearby items or not.

# Lava Furnace Fueler

<img width="500" src="images/lava_furnace_fueler1.png"/>

<img width="500" src="images/lava_furnace_fueler2.png"/>

The Lava Furnace Fueler is a Network-connected machine that will attempt to re-fuel a [Lava Furnace](https://github.com/ZenonSeth/logistica/wiki/Getting-Started:-The-Lava-Furnace#the-lava-furnace) from any [Reservoirs](https://github.com/ZenonSeth/logistica/wiki/Logistic-Network:-Liquid-Storage#reservoirs) containing Lava that are connected to the network, thus allowing Automation of the Lava Furnace.

When configured with a minimum level, it will refuel the Lava Furnace it points to by 1 bucket if the Lava Furnace's level drops below the set minimum fuel level. Note that you must have [Reservoirs](https://github.com/ZenonSeth/logistica/wiki/Logistic-Network:-Liquid-Storage#reservoirs) containing Lava connected to the same network and that the Fueler will take 1 bucket at a time each time it refuels a Lava Furnace.

# Cobble Generator Supplier

![cobblegen_supplier](images/cobblegen_supplier.png)

The Cobble Generator Supplier acts as a supplier that generates Cobble and stores a small buffer in its inventory, providing it as a passive supply to the Network its connected to. By default it produces 1 Cobble every 2 seconds, but can be upgraded to produce up to 4 every 2 seconds.

Why a Cobble Generator when it's possible to make one with Lava and Water and a Node Breaker?

The answer is: to reduce lag. Breaking a node causes a rather expensive update to the world, recalculating lighting and getting lava or water flowing updates to trigger. Instead, the Cobble Gen provides a far less intensive way to generate Cobble while still requiring the same materials - lava and water.

# Trashcan

![trashcan](images/trashcan.png)

The trashcan is a node that deletes items. You can use it stand-alone without connecting it to a network - any time you delete an item it goes into the Last Deleted Item slot, allowing you to recover the very last item you deleted.

Alternatively, you can also connect the Trashcan to a network. When connected it will delete any items that Network Importers push into the network that cannot be stored elsewhere. 

If you only want to delete specific items from the network (instead of all excess items) you can configure that with the filter slot - the the Trashcan will delete only items configured in its filter list.