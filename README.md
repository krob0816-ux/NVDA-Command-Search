# NVDA Command Search

Provides a searchable, filterable list of NVDA's keyboard commands, sourced from NVDA's own Commands Quick Reference. Type part of a word and the list narrows instantly. Includes a Desktop/Laptop layout switch. Covers NVDA 2026.1, 2026.2 and 2026.3, including the 2026.3.3 patch release.

- Version: 4.1.0
- Requires: NVDA 2026.1 or newer
- Open the window: NVDA+Control+Alt+K, or NVDA menu, Tools, Command Search

> Note: this version has not yet been tested in a live copy of NVDA.

## Install

1. Get `commandSearch.nvda-addon` onto the computer that runs NVDA.
2. Press NVDA+N to open the NVDA menu, go to Tools, then Add-on Store.
3. Find the button called Install from external source and activate it.
4. Select `commandSearch.nvda-addon` and press Enter.
5. NVDA warns that add-ons can contain code. Choose Yes to install.
6. When NVDA offers to restart, choose Yes. If it does not, restart NVDA yourself.

If you have an earlier version installed, this replaces it. You do not need to remove the old one first.

Full instructions are in `How_to_install_and_use_NVDA_Command_Search.md`.

## Build the add-on

Zip `manifest.ini` and the `globalPlugins` folder together, then rename the `.zip` file to `commandSearch.nvda-addon`.

## Use

- Your cursor starts in the search box. Type one or more words, for example heading, table row, mouse click, say all, magnifier zoom or braille scroll.
- The list narrows as you type. You do not need to press Enter. All your words must match, in any order.
- Press Enter in the search box to jump to the results list with the first match selected.
- Use Up and Down arrow to move between results. Each result reads out the command name, then the keystroke.
- Press Tab to return to the search box, or Escape to close the window.
- Just below the search box is a checkbox called Use laptop keyboard layout (unticked = desktop layout). The list updates straight away whenever you change it.

Things to know:

- The list follows NVDA's own default keys. If you changed keys in Input Gestures, those changes will not show here.
- The word none means NVDA has that command but no default key. You can give it a key in NVDA's Input Gestures dialog.
- Braille display keys are described in general terms because they differ for each display.
- Quit NVDA is now NVDA+Q followed by Enter, as in NVDA 2026.2.

## Uninstall

Open the Add-on Store (NVDA+N, Tools, Add-on Store), find NVDA Command Search in the installed add-ons list, activate its Remove button, then restart NVDA.
