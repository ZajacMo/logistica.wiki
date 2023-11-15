The `Access Point` is a single point of access for all storage on the network.

![image](https://github.com/ZenonSeth/logistica/assets/118483769/0a5cb93a-45fe-4411-8df8-be067a5bc30d)

The Access Point provides easy access to all Storage devices (speicifically: any Mass Storage, Tool Box or Passive Supply Chests) on the network under one modern interface. 

It can both take and insert items into the network's storage. 

## Searching by text

You can also enter a search term to show items that match. 

A special search term is `groups:some_group` which will specifically match only items that have `some_group`, e.g. entering `group:flower` will display all flowers added by any mod.

## Filtering 

You can filter items by:
- All items
- Blocks only
- Craft-items only
- Tools only
- Lights only

## Sorting

Items can also sorted by Name, Mod, Count or Wear

## Use Metadata button

Some items, usually tools, have other information stored in them, like wear, descriptions or even more complex metadata. 

If "Use Metadata" is ON, the Access Point will display these items individually. If it's OFF, the Access Point will group items with the same name, but different metadata into 1 stack. When taking such an item when Use Metadata is OFF, you will still receive an actual item with the correct wear and metadata, but it will be picked at random from the network.

## Taking items from the Network

Currently the Access Point shows a snapshot of the items in the network, but when you try to take an item it will make an actual request for that item, and if its no longer present in the network, you won't get anything.
