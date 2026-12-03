<div align="center">

# BetterToolbox

This plugin acts as a improved and customizable toolbox. It is meant to replace the default Krita toolbox.<br>
The base of the plugin is created by tubaca, check out the original plugin here: https://github.com/tubaca/ToolKit

</div>

---

## Add groups & save presets

You can save your toolbox setup as a preset and load it later.

| ![alt text](/IMAGES/image.png) | ![alt text](/IMAGES/image2.png) |
| :----------------------------: | :-----------------------------: |

---

## Add any tool or action from Krita

Search for any tool or action from Krita and add it to the toolbox.

<div align="center">
  <img src="/IMAGES/image3.png" alt="alt text">
</div>

---

## Custom icons

Apply any Krita Icon or upload a custom icon to any tool.

| ![alt text](/IMAGES/rightclick.png) | ![alt text](/IMAGES/image4.png) |
| :---------------------------------: | :-----------------------------: |

---

## Horizontal & vertical floating layout

You can change the toolbox orientation when floating.

<div align="center">
  <img src="/IMAGES/image5.png" alt="alt text">
</div>

---

## Icon & Button settings

Change the button size, icon size and button spacing.

<div align="center">
  <img src="/IMAGES/image6.png" alt="alt text">
</div>

---

## Install

Start Krita and go through the main menu Tools -> Scripts -> Import Python Plugin from Web.<br>
Paste this repository url in the url box: https://github.com/toobi-jpg/BetterToolbox/archive/refs/heads/main.zip<br>
Enable the plugin in Settings > Configure Krita > Python Plugin Manager and restart Krita.<br>
Enable the docker in Settings -> Dockers -> BetterToolBox and Disable the default Krita Toolbox.<br>

---

## Use

Right click a tool to open the subtools menu or enable long press to open the subtools menu.
Left click, hold and drag the settings button to move the toolbox around when in floating mode.

In Settings > Behaviour you can open the subtools menu on the left side of the button, and keep it open until you click somewhere else.

Each tool group has its own keyboard shortcut. Set it in Settings > Configure Krita > Keyboard Shortcuts (search for "BetterToolbox").
Press the shortcut to pick the group's tool. Press it again to cycle to the next tool in the group.
Groups you add yourself appear in the shortcut list after you restart Krita.

## Uninstall

Go to the main menu Settings > Manage Resources.<br>
Click "Open Resources folder".<br>
Go inside the pykrita folder.<br>
Then delete the "BetterToolBox" folder and the bettertoolbox.desktop file.<br>
Go back to the Resources folder, go inside the actions folder and delete the bettertoolbox.action file.<br>
