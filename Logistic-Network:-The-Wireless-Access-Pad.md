# The Wireless Access Pad

![the_wap](https://github.com/ZenonSeth/logistica/assets/118483769/58332675-a67a-4db0-b450-e606afd8854e)
![the_wap_recipe](https://github.com/ZenonSeth/logistica/assets/118483769/f1429ab6-ea74-4029-8695-5b4f6153a596)


The Wireless Access Pad is a handheld device that allows you to access your Network Storage from potentially unlimited distance by synchronizing to an [Access Point](https://github.com/ZenonSeth/logistica/wiki/Logistic-Network:-Access-Point) on your network.

It provides the exact same interface as the [Access Point](https://github.com/ZenonSeth/logistica/wiki/Logistic-Network:-Access-Point):

![image](https://github.com/ZenonSeth/logistica/assets/118483769/2040f7a2-18ed-4fb8-ad98-151d457b868e)


A video guide is available here: https://youtu.be/tx3YbpxHEdM

To use a Wireless Access Pad:

1. Craft one via the recipe. Tip: the Wireless Crystals are made in a Lava Furnace.
2. Craft a Wireless Upgrader machine, and use it to Upgrade your Wireless Access Pad as many times as you need (see below).
3. Sneak + Punch an Access Point with the Wireless Access Pad - if successful, you will see a short message appear.
4. Use the Wireless Access Pad from anywhere within its current range to open the Access Point and take or store items remotely!
5. If you need more range, just place it in a Wireless Upgrader and repeat the upgrade process!


# The Wireless Upgrader

![wireless_upgrader](https://github.com/ZenonSeth/logistica/assets/118483769/4746f9e4-cb02-446d-9456-a1aaa62d853a)
![wireless_upgrader_ui](https://github.com/ZenonSeth/logistica/assets/118483769/e0adf35f-7579-4a82-8153-b23bc3e28a88)

The Wireless Upgrader is a machine used to upgrade the Wireless Access Pad's range.

To upgrade a Wireless Access Pad:

1. Craft the Wireless Upgrader
2. In the Wireless Upgrader put the Wireless Access Pad at the bottom slot, and 1 Wireless crystal in each top slot (see screenshot above)
3. You'll see two waves appear, one blue, one orange. The Orange wave is controlled by the buttons around the crystals.
4. Use the buttons around each Crystal to make the orange wave match the blue wave.
5. When they match, the wave turns Green and an Upgrade button appears.
6. Press the Upgrade button to increase your Wireless Access Pad's range.

The Wireless Upgrader also has a "Hard Mode" toggleable via settings (see below) which makes the task of matching the orange wave to the blue wave much harder! By default, it uses Easy Mode, but this setting can be configured per server.

# Related Settings

Some aspects of the Wireless Access Pad and the Wireless Upgrader are configurable via minetest.conf (see settingtypes.txt in the root folder)

These are the configuration options available:

`logistica_wap_max_range` : Max range for the Wirless Access Pad, in nodes. Default `64000`.

`logistica_wap_upgrade_step` : How much distance each upgrade to the WAP adds. Default `250`.

`logistica_wifi_upgrader_hard_mode` : Make Wireless Upgrader's minigame harder. Default `false`

