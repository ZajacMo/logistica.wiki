# Reservoirs

![logistica_reservoirs](https://github.com/ZenonSeth/logistica/assets/118483769/0317a6ae-952f-4a40-a365-8d4c2936d753)

Reservoirs are portable nodes capable of storing liquids. 

To use one, place it on the ground, then right-click with a full or empty bucket to put or take liquid from it. 
Each reservoir stores only 1 liquid type.

You can dig a reservoir and it will keep its liquid content when you place it again, which is why reservoirs are non-stackable items.

Reservoirs also connect to a Logistic Network and can thus be accessed via both the [Access Point](https://github.com/ZenonSeth/logistica/wiki/Logistic-Network:-Access-Point) and [Wireless Access Pad](https://github.com/ZenonSeth/logistica/wiki/Logistic-Network:-The-Wireless-Access-Pad).

Reservoirs come in 2 variations:
- Silverin: Stores up to 32 buckets of liquid
- Obsidian: Stores up to 128 buckets of liquid

# Pump

![pump_gui_v2](https://github.com/ZenonSeth/logistica/assets/118483769/5191fbfb-84a9-4f38-93e0-143ac556b971)

The Pump is a machine that can automatically collect liquid nodes from the world and fill up Reservoirs.

To use a Pump:
- Place it directly above the liquid level, as in screenshot above, (no air gaps or solid blocks between - it there are gaps/nodes it won't work!)
- Connect reservoirs by one of 2 methods:
  1. Place Reservoirs directly adjacent to it, up to 4, one on each side - no Network connection required
  2. Connect the Pump to a network on which Reservoirs are also connected
- Enable the machine via its GUI
- The Pump will first fill out any adjacent Reservoirs before attempting to fill any Network-connected Reservoirs

The `Max` Level setting tells the pump when to stop pumping liquid into a network. For example, if it's set to 30 and the pump is pumping water, once there are 30 buckets of water available in the network, the pump will not add more to the network reservoirs. If the amount on the network goes below 30, the pump will once again start pumping liquid until it reaches 30. Setting the `Max` to `0` will make the pump continuously pump liquid into the network without caring how much is already available.

Note that the `Max` only applies to pumping into network reservoirs. Reservoirs that are directly connected to the pump (by being adjacent to it) will be filled to max capacity, regardless of the `Max` setting. 


Note that Renewable liquids (like Water) are **not** taken by the pump, allowing you to essentially have an unlimited supply of Water in your Logistics Network.

# Bucket Filler

![bucket_filler](https://github.com/ZenonSeth/logistica/assets/118483769/f9907721-2a33-494d-8acf-4636d7e677cc)

The Bucket Filler machine connects to a network and can provide the specified filled bucket **On-Demand** (meaning only when something on the network needs it), much like crafting suppliers provide items on-demand.

To use it:
- Place Bucket Filler so it connects to network
- Either provide empty buckets in its inventory, or ensure empty buckets are available as a supply on the network
- Select the type of filled Bucket you want the machine to provide
- You can also take filled buckets from it, or from an Access Point/Wireless Access Pad on the same network

# Bucket Emptier

![bucket_emptier](https://github.com/ZenonSeth/logistica/assets/118483769/23fddce3-93ef-4a0e-b4fe-240c9291c337)

The Bucket Emptier accepts filled buckets into its inventory and attempts to empty them into any applicable reservoirs connected to the network.
The resulting Empty Buckets are put in its output slot, and become available as a passive supply of empty buckets to the connected network

Notes:
- The Bucket Emptier's input inventory (where filled buckets go) is accessible by a Requester, which can insert items into it.
- The machine has to be turned on to start processing filled buckets.
- If no reservoir can accept the liquid, it will cycle to the next slot in its input.

## Related Settings
- The large Reservoir (the Obsidian variant) can be enabled/disabled via settings:
`logistica_enable_large_liquid_tank` : Enable the Large Liquid Tank, default `true`

The Pump's range can also be configured via 2 settings:

- `logistica_pump_max_range` (Sets from how far sideways from the Liquid Pump it can take liquids from) int, default value: `5`, range: `1-10`
- `logistica_pump_max_depth` (Sets how far below the Liquid Pump it can take liquids from) int, default value: `5`, range: `1-32`
