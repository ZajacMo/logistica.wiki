The `Access Point` is a single point of access for all storage on the network.

![NEW access_point](https://github.com/ZenonSeth/logistica/assets/118483769/ecdc9d17-11d6-430f-bc2d-0ca393c54ffe)

The Access Point provides easy access to all Storage devices, and a few other machines - specifically: any Mass Storage, Tool Box, Passive Supply Chests, Vaccuum Supply Chests, Cobble Gen Suppliers and the Crafting Supplier - under one modern interface. 

It can both take and insert items into the network's storage. It also provides a Crafting Grid built into it for convenience.

You can also access an Access Point and all its features remotely using a [Wireless Access Pad](https://github.com/ZenonSeth/logistica/wiki/Logistic-Network:-The-Wireless-Access-Pad) synced to the Access Point.

## Searching by text

You can enter a search term to show items that term. 

A special search can be done by adding the `groups:` prefix at the start. For example `groups:flower` will match only items that have `flower` group set, thus it will display all flowers added by any mod.

## Filtering 

You can filter items by:
- All items
- Blocks only
- Craft-items only
- Tools only
- Lights only

## Sorting

Items can also sorted by 
- Name: alphabetically sorted by the item's localized description to sort
- Mod: alphabetically sorted by the item's technical name that is prefixed with the mod
- Count: sorts by total item count, with largest first.
- Wear: Sorts by item wear, with most uses remaining first (best used when filtering for Tools only)

## Use Metadata button

Some items, usually tools, have other information stored in them, like wear, descriptions or more complex metadata. 

If "Use Metadata" is ON, the Access Point will display these items individually. If it's OFF, the Access Point will group items with the same name, but different metadata into 1 stack. When taking such an item when Use Metadata is OFF, you will still receive an actual item with the correct wear and metadata, but it will be picked at random from the network.

## Liquid Storage

Below the Metadata button is a small section where the Access Point will show any [Reservoirs](https://github.com/ZenonSeth/logistica/wiki/Logistic-Network:-Liquid-Storage) connected to the network.

- You can use the two arrows to cycle through all liquids (if there are any).
- To deposit a liquid, just put a full bucket into the slot below the liquid image. It does not matter which liquid is selected for this, the Access Point will attempt to deposit it into the fullest applicable Reservoir, or assign the next smallest empty reservoir, if one is available.
- To withdraw a liquid, first select which liquid you want, then put an Empty Bucket into the slot below. The liquid will be taken from the least-full Reservoir holding that liquid type on the Network.


## Taking items from the Network

Currently the Access Point shows a snapshot of the items in the network, but when you try to take an item it will make an actual request for that item, and if its no longer present in the network, you won't get anything. The Access Point interface is refreshed every time you take or place an item.
