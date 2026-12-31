<div align="center">

# BetterToolbox

**This plugin acts as an improved and customizable toolbox. It is meant to replace the default Krita toolbox.**

[![Latest release](https://img.shields.io/github/v/release/toobi-jpg/BetterToolbox?style=flat-square&label=release&labelColor=23264a&color=4a62cf)](https://github.com/toobi-jpg/BetterToolbox/releases/latest)
[![Works in Krita 5 and 6](https://img.shields.io/badge/Krita-5_and_6-1d8a8c?style=flat-square&labelColor=23264a)](https://krita.org)
[![License GPL-3.0](https://img.shields.io/badge/license-GPL--3.0-7d5bd0?style=flat-square&labelColor=23264a)](LICENSE)

[**Install**](#install) &nbsp;·&nbsp; [Features](#features) &nbsp;·&nbsp; [Use](#use) &nbsp;·&nbsp; [Update](#update) &nbsp;·&nbsp; [Uninstall](#uninstall)

<p><img src="IMAGES/docking.webp" alt="The toolbox is dragged out of its dock at the side, floats over the painting, and docks at the top of the Krita window."></p>

</div>

## Features

### Docked or floating

Dock the toolbox at any side of the Krita window, or let it float over your painting. When it floats, you see only the buttons.

### One button for a whole group

Each button stands for a group of tools. Click it to use the tool you see. Right-click it for the other tools of the group. The tool you pick takes over the button, so next time it is one click away.

<p><picture>
  <source media="(prefers-color-scheme: light)" srcset="IMAGES/hero-light.webp">
  <img src="IMAGES/hero-dark.webp" alt="BetterToolbox floats beside a painting in Krita. A right-click on a button opens the other tools of its group, and the tool you pick takes over the button.">
</picture></p>

### Any Krita command

Click **+** beside a group in the settings and search. You can add every tool and command that Krita offers: filters, layers, selections, canvas views, animation and more.

<p><img src="IMAGES/add-tool.webp" alt="A search for mirror in the Add Tool window. Mirror View is added to the View group and appears in the toolbox."></p>

### A preset for each kind of work

Save your toolbox as a preset, and give each preset its own key. Each preset has its own tools, size, color and place: one can float over your painting while another is docked. One press swaps the whole toolbox. If the toolbox is hidden, the key also shows it. Here are four examples:

<p><img src="IMAGES/presets.webp" alt="Alt+1 to Alt+4 are pressed in Krita. Each time, the toolbox disappears and the one of the next preset appears: a dark column on the left, a large blue bar at the top, a dock on the right, and a small orange bar at the bottom."></p>

<details>
<summary><b>What is in these four toolboxes</b></summary>

#### Painting

| Group | Tools and commands |
| :-- | :-- |
| Brush | Freehand Brush Tool, Dynamic Brush Tool, Multibrush Tool, Freehand Path Tool |
| Erase | Eraser mode |
| Color | Color Sampler |
| Fill | Fill Tool, Gradient Tool, Enclose and Fill Tool, Colorize Mask Tool |
| Select | Freehand Selection Tool, Rectangular Selection Tool, Elliptical Selection Tool, Contiguous Selection Tool |
| Transform | Transform Tool, Move Tool, Crop Tool |
| Shape | Line Tool, Rectangle Tool, Ellipse Tool, Bezier Curve Tool |
| View | Zoom Tool, Pan Tool, Reset Display |
| Undo | Undo, Redo |

#### Comics

| Group | Tools and commands |
| :-- | :-- |
| Ink | Freehand Brush Tool, Bezier Curve Tool, Freehand Path Tool |
| Erase | Eraser mode |
| Panels | Comic Panel Editing Tool, Rectangle Tool |
| Text | Text Tool |
| Bubbles | Ellipse Tool, Polygon Tool |
| Flats | Enclose and Fill Tool, Fill Tool, Colorize Mask Tool |
| Guides | Assistant Tool, Show Grid |
| Layers | Add Paint Layer, Duplicate Layer or Mask, Merge with Layer Below |
| Undo | Undo, Redo |

#### Photos

| Group | Tools and commands |
| :-- | :-- |
| Retouch | Smart Patch Tool, Freehand Brush Tool |
| Crop | Crop Tool |
| Select | Contiguous Selection Tool, Similar Color Selection Tool, Magnetic Selection Tool, Freehand Selection Tool |
| Invert | Invert Selection, Deselect, Feather Selection |
| Transform | Transform Tool, Move Tool |
| Measure | Measurement Tool, Color Sampler |
| Fill | Gradient Tool, Fill Tool |
| Layers | Duplicate Layer or Mask, Add Paint Layer, Merge with Layer Below |
| Undo | Undo, Redo |

#### Animation

| Group | Tools and commands |
| :-- | :-- |
| Draw | Freehand Brush Tool, Freehand Path Tool |
| Erase | Eraser mode |
| Fill | Enclose and Fill Tool, Fill Tool |
| Move | Transform Tool, Move Tool |
| Frame | Create Blank Frame, Create Duplicate Frame, Remove Keyframe |
| Back | Previous Frame, Previous Keyframe |
| Next | Next Frame, Next Keyframe |
| Play | Play / pause animation, Stop animation |
| Undo | Undo, Redo |

</details>

### One key for each group

Give a group its own key. Press it to pick the group's tool. Press it again for the next tool in the group.

<p><img src="IMAGES/shortcuts.webp" alt="The S key is pressed four times. The toolbox goes from the freehand selection to the rectangular, elliptical and contiguous selection."></p>

### Your size, spacing and color

Make the buttons and icons as small or as large as you like. For the floating toolbox you also choose the spacing, the direction and the color, see-through if you want.

<p><img src="IMAGES/layout.webp" alt="The Layout page of the settings, and five toolboxes from small to large in different colors."></p>

### Your own icons

Give any tool another Krita icon, or a picture of your own.

<p><img src="IMAGES/icons.webp" alt="The icon window between two toolboxes: one with Krita's icons, one with colorful pictures of its own."></p>

### At home in every theme

The toolbox and its settings take their colors from Krita's theme, and follow when you change it.

<p><img src="IMAGES/themes.webp" alt="One toolbox across a Krita window that is dark on the left and light on the right."></p>

## Install

1. In Krita, open **Tools > Scripts > Import Python Plugin from Web...**
2. Paste this address and click **OK**:

   ```
   https://github.com/toobi-jpg/BetterToolbox/archive/refs/heads/main.zip
   ```

3. Krita asks if it should enable the plugin. Click **Yes**, then restart Krita.
4. Turn on **Settings > Dockers > BetterToolbox**.
5. To hide Krita's own toolbox, turn off **Settings > Dockers > Toolbox**.

If BetterToolbox is not in the list of dockers, turn it on in **Settings > Configure Krita... > Python Plugin Manager** and restart Krita.

## Use

| You want to | Do this |
| :-- | :-- |
| Pick a tool or run a command | Click its button. |
| See the other tools of a group | Right-click the button. You can also turn on a long press, which is handy with a pen. |
| Open the settings | Click the last button of the toolbox. |
| Take the toolbox out of its dock | Drag the thin bar above the buttons. |
| Move the floating toolbox | Hold the settings button and drag. Drop it at the left or right edge of the Krita window to dock it. |
| Show or hide Krita's own toolbox | While docked, click the button beside the settings button. |

**In the settings, on the Tools page**

| You want to | Do this |
| :-- | :-- |
| Add a tool or command | Click **+** beside the group. |
| Change the order | Drag a group by its handle. Drag a tool to another place or into another group. |
| Choose the tool that a button shows | Drag that tool to the front of its group, before the line. |
| Change an icon or remove a tool | Right-click the tool. |
| Save a preset | Click **Save Preset**, or **Save As...** for a new one. |
| Switch to another preset | Choose it at **Active Preset**, or press its key. |
| Give a preset its own look and place | Switch to it. Then change the **Layout** page, or move the toolbox. |

**Keys for groups and presets:** open **Settings > Configure Krita... > Keyboard Shortcuts** and search for "BetterToolbox". A group or preset that you added yourself appears there after you restart Krita. The keys work while a picture is open.

The **Behaviour** page of the settings has more choices: the side where the submenu opens, whether it stays open, and whether a floating toolbox moves along with the Krita window.

## Update

BetterToolbox looks for a new version when Krita starts, and asks before it installs one. **Update Now** keeps your presets and settings.

> [!IMPORTANT]
> With version 1.3.0 or older, always use **Update Now**. Do not import the plugin from the web again: Krita then deletes the old plugin folder, and these versions keep your presets in it.

## Uninstall

1. Open **Settings > Manage Resources...** and click **Open Resource Folder**.
2. Close Krita.
3. Delete these from the resource folder:

| Path | What it is |
| :-- | :-- |
| `pykrita/bettertoolbox` | The plugin |
| `pykrita/bettertoolbox.desktop` | Its entry in the Python Plugin Manager |
| `actions/bettertoolbox.action` | Its keyboard shortcuts |
| `bettertoolbox` | Your presets and settings. Keep this folder if you want to install the plugin again later. |

Did you find a bug, or do you have an idea? [Open an issue](https://github.com/toobi-jpg/BetterToolbox/issues).
