Items on the Logistics Network won't move unless they are needed, or can be stored somewhere. To achieve this there are 2 machines:

# Network Importer

![importer_new](https://github.com/user-attachments/assets/41fd237a-21cd-4a7d-b1b0-3951b1da7c57)

Network Importer are used to automatically take items from other nodes (e.g. furnaces) and add them to the network.

To get a Network Importer working you must:

1. Place it facing a node that has an inventory it can access. Sneak + punch an importer to see its input position.
2. Select which inventory of the target node to take from - some nodes have multiple inventories, and one must be selected.
3. Make sure you press the Enable button to enable its functionality.
4. Optionally, you can configure the importer to only pull specific items by placing them in the Filter List. If the list is empty, the importer will indiscriminately attempt to pull any item, slot by slot, from its input node. 
5. Optionally, select which machine types the importer will try to insert items into.

Network importers scan 1 slot, and rotate which slot they take from each time they tick.

Network Importers prioritize where they put their items in this order, assuming the type of machine to import into is enabled in the Importer's interface:

- Fill the requests of any Requesters on the network
- Fill any Mass or Item Storages (depending on whether item is stackable or not) that can handle this item
- Fill any passive supply chests (if the chests are configured to accept items from the network)
- Trash the item if there's any Trashcans connected that accept this kind of item. (see Trashcan)

Using the Importer's GUI, you can enable or disable each of the 4 types of machines to import items into, and any disabled won't be added into. If no machine type is enabled to import into, then the Importer won't add any items at all. Note that even when a machine type is enabled, the Importer obeys the configuration of those machines, e.g. if a Passive Supply Chest is marked as "Don't allow storing from network" then the importer won't add into it.

There's 2 version of the Network Importer:
- `Slow Network Importer`: Takes up to 10 items from a slot at a time, and tries to insert it in the network.
- `Fast Network Importer`: Takes up to 99 items from a slot at a time, and tries to insert them in the network.

Note that how many items can be sent at one time to a Requester is still limited by the Requester itself (meaning an Item Requester will only receive 1 item, while a Stack Requester will receive up to 99). However when sending to Mass Storage or Passive Supply chests, the full stack the importer is capable of taking will be sent.

# Request Inserter

![inserter_inf](https://github.com/user-attachments/assets/f07edd68-6026-45f4-bd74-fb6c19a56990)

The Request Inserter is used to put items in other nodes outside the network.

To use an Inserter, you must:

1. Place it facing a node that has an inventory it can target. Sneak + punching an inserter will show its output location.
2. Pick an inventory to place items into. Some nodes have multiple input inventories (e.g. a furnace)
3. Configure exactly which items to put in the target and how many - in the 4 upper slots. If not configured, nothing will be inserted.
4. Make sure you press the Enable button to enable operation

There are two modes of operation, per slot (aka each slot can work independently):

1. **When the Inf checkbox below a slot is not ticked**: Request Inserters will request the configured items from the Network and try to keep its target's inventory full of at the minimum the specific items and the exact count. For example, a Request Inserter might be configured to target a Furnace's "fuel" inventory and always try to keep 2 `Coal` in it, while another request inserter targeting the same furnace, but it's "src" inventory can be configured to try and always keep 2 `Iron Ore` in it. 
If the target inventory of has at least as many, or more, items as the requester is configured to put in it, the requester will not add any more.

2. **When the Inf checkbox below a slot is ticked**: The request inserter will always request that item to try and insert that slot's item into the target inventory, regardless of how many items of that type area already in the slot. In this case, the number of items in the slot determine how many items at a time the inserter will try to add - aka the number of items controls the insertion rate (Note that in practice this only matters for Stack Request Inserters)

Request Inserters check for to obtain the items in the following order:

1. Any Suppliers (e.g. Passive Supply Chest, Vaccuum Chest, Cobble Gen Supplier or Crafting Supplier)
2. Mass Storage or Tool Box nodes (depending on the item needed)

There's two variation of the Request Inserter:

- `Item Request Inserter`: Moves 1 item at a time to fulfil the requested items.
- `Stack Request Inserter`: Moves up to 99 items at a time to fulfil the requested items. Note that this does not mean it will insert 99 items, but rather it can insert up to 99 - it will still only insert as many as are necessary to meet the target number set by the filter list.
