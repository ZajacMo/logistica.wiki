Storage nodes don't need a network to store items, and can be used standalone. However connecting any of them to a network will make the content of that storage available to the network, except where limited by the node's configuration.

# Mass Storage

Mass Storage provides an easy way to store stackable items. 

![image](images/mass_storage.png)


Mass Storage node provide 1024 item storage for up to 8 different item types by default. This capacity can be upgraded with 4 upgrade lots and 2 different upgrades. Mass Storage needs to be configured with the exact items to store.

You can collectively access all Mass Storage on a particular network from an Access Point/Wireless Access Pad.

Features:
- Can be dug and keeps its Inventory when placed again, allowing easy moving of stored items
- Can be upgraded to increase inventory size, up to maximum of 5120 items per slot
- Select Front Image: Selects a stored node to display on the front of the storage node
- Can Reserve a number of items per slot: Reserved items won't be taken by other machines on the network
- Can quickly deposit items by punching it with a stack or sneak-punching it for deposit all stack items from your inventory
- Pull items on/off: When On this storage will actively try to pull from Passive Supplier Chests

# Tool Chest

![image](images/tool_chest1.png)
![image](images/tool_chest2.png)


The Tool Chest provides a large number of storage slots -- but it can only store tools (specifically, items that have a max stack size of 1). The Tool Chest is also accessed by Requesters to provide items. Tool Chest cannot be dug while it contains items (unlike Mass Storage, which will keep its inventory)

You can also choose to sort the stored tools by Name, Mod or Wear.

# Passive Supplier Chest

![image](images/passive_supplier.png)

A Passive Supplier Chest acts as a regular chest, and a source for items for network requests. 

It has a small inventory, but any item can be put in it. Passive Supplier Chests won't actively push items into the network, but Demanders and Mass Storage nodes can both take items from Suppliers when needed. Passive Supplier Chests have a toggle if they should also accept items to be stored in them from Network Importers.
