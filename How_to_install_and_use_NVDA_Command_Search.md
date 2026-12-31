# NVDA Command Search: Install and Use Guide (Version 4.1.0)

This add-on gives NVDA a window with a search box. Type a word such as heading, table row or magnifier, and the list of NVDA commands narrows instantly to show the command name and the keystroke. You do not need any coding knowledge.

## What is new in version 4.1.0

- Checked against NVDA 2026.3.3. The command list is unchanged, because 2026.3.1 to 2026.3.3 only fixed bugs and security issues. The window's open and close handling was tidied up so it behaves correctly with the current NVDA.
- Updated for NVDA 2026.1, 2026.2 and 2026.3.
- New in 2026.3: copy last spoken information to the clipboard (NVDA+Control+X), the Alt+C copy shortcut in readable message windows, clickable element navigation, Magnifier mouse centring, and extra braille and touch gestures. Several of these have no key until you assign one.
- New commands: the Magnifier (turn on and off, zoom, colour filters, panning), repeat last spoken information (NVDA+x), automatic braille scrolling, touch pinch gestures and browse mode touch gestures.
- Commands that exist but have no keystroke yet show the word none. You can give them a key in NVDA's Input Gestures dialog.
- This version needs NVDA 2026.1 or newer. If you use an older NVDA, keep the previous version of the add-on.

## Step 1: Get the file onto your Windows computer

Copy commandSearch.nvda-addon onto the computer that runs NVDA, for example by downloading it. Remember where you saved it. The Downloads folder is fine.

## Step 2: Install the add-on

1. Press NVDA+N to open the NVDA menu.
2. Arrow down to Tools and press Enter.
3. Arrow down to Add-on Store and press Enter.
4. Press Tab or Control+Tab until you find the button called Install from external source, and activate it.
5. In the file dialog, go to where you saved commandSearch.nvda-addon, select it and press Enter.
6. NVDA warns that add-ons can contain code. Choose Yes to install.
7. When NVDA offers to restart, choose Yes. If it does not, restart NVDA yourself from the NVDA menu with Exit, then Restart.

If you have an earlier version installed, this replaces it. You do not need to remove the old one first.

## Step 3: Open the Command Search window

- Keyboard shortcut: press NVDA+Control+Alt+K from anywhere in Windows.
- Menu: press NVDA+N, go to Tools, then choose Command Search.

## Step 4: Choose your keyboard layout

Just below the search box is a checkbox called Use laptop keyboard layout (unticked = desktop layout). Leave it unticked for the Desktop layout. Press Space to tick it if you use the Laptop layout. The list updates straight away whenever you change it.

## Step 5: Search

1. Your cursor starts in the search box. Type one or more words, for example heading, table row, mouse click, say all, magnifier zoom or braille scroll.
2. The list narrows as you type. You do not need to press Enter. All your words must match, in any order.
3. Press Enter in the search box to jump to the results list with the first match selected.
4. Use Up and Down arrow to move between results. Each result reads out the Command name, then the Keystroke.
5. Press Tab to return to the search box, or Escape to close the window.

## Things to know

- The list follows NVDA's own default keys. If you changed keys in Input Gestures, those changes will not show here.
- The word none means NVDA has that command but no default key.
- Braille display keys are described in general terms because they differ for each display.
- Quit NVDA is now NVDA+Q followed by Enter, as in NVDA 2026.2.

## Uninstalling

1. Open the Add-on Store: NVDA+N, Tools, Add-on Store.
2. Find NVDA Command Search in the installed add-ons list.
3. Activate its Remove button.
4. Restart NVDA.

## If something does not work

- Check you restarted NVDA after installing.
- If NVDA says the add-on is not compatible, check your version: NVDA+N, Help, About NVDA. This add-on needs 2026.1 or newer.
- If NVDA+Control+Alt+K does nothing, use the Tools menu instead and check Input Gestures for a clash with another add-on.
- This version has not been tested in a live copy of NVDA. If anything misbehaves, tell me exactly what you pressed and what NVDA said, and I will fix it.
