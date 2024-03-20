
# Controller
![image](https://github.com/ZenonSeth/logistica/assets/118483769/d950132e-3c6a-4cba-921f-0340aef6f18e)

A Controller is the node required to create an active network. Exactly one controller can be connected to a network, and removing it will disconnect all other devices connected to the network. 

Controllers allow you to rename the network, but this is for visual identification only, and naming two networks with the same name will not connect them together.

`Logistic Network Controller` Recipe:

![image](https://github.com/ZenonSeth/logistica/assets/118483769/10b4dad3-4824-4f9f-8e62-9fbf34335255)

## Related settings
- `logistica_network_node_limit` : Sets how many nodes, including cables, a Network can consist of; type: `int`, default value: `4000`, min: `100`, max: `1000000`.

Due to location caching, cables do not add lag for machine operation. Machine operation time (e.g. taking or putting items into the network) only depend on the number of machines, not cables, on the network. However, the above settings _includes_ cables because with more cables, many network changes, by adding or removing cables, result in longer times to re-scan and re-establish the network.

# Optic Cable

Cables are used to connect a controller to other machines, allowing the establishing of a network. 

Placing a cable that bridges two different active networks will burn that cable. Burned cables can simply be picked up, and return normal cables.

Note that Cables are the only way to extend a network's reach - meaning, machines will not carry the network connection through them. If you connect a network cable to one side of a machine, and then place a 2nd cable on the other side of the machine, the 2nd cable will not carry the network connection.

# Toggleable Cable

![cable_toggleable](https://github.com/ZenonSeth/logistica/assets/118483769/1aafcd4b-d4eb-463f-bca9-1ccddd69f278)

The Toggleable Cable works exactly like a regular cable, but can be right-clicked (aka used) to disconnect it from all other surrounding cables or machines.
This allows you to make parts of your network easy to disconnect when you don't want to use them (For example, a disconnecting an auto-furnace setup when you don't need it anymore)

# Embedded Cable

![embedded cable](https://github.com/ZenonSeth/logistica/assets/118483769/9c95aed9-3b25-4622-9853-f3a33b4ebe4f)

The `Embedded Cable` is a full block that acts like a cable, allowing cables to be run through walls without leaving visible gaps. 

It's made by placing `Silverin Plate`, `Optic Cable`, `Silverin Plate` vertically on a regular crafting grid.

# Cable Size Settings
The default cable size may be too small for some people's liking, so a setting is included to change it:

`logistica_cable_size` : Changes the visual/hitbox size of cables. Possible values: `Small`,`Medium`,`Large`,`XLarge`, default is `Medium` (this is case-insensitive)

The sizes directly correspond the diameter of cables:

- Small: 1/8th block in diameter
- Medium: 1/6th block in diameter
- Large: 1/4th block in diameter
- XLarge: 1/2 block in diameter


# Checking which Network a cable or machine is connected to

You can use the Hyperspanner tool on a Logistica node to check which network, if any, that node is connected to.

