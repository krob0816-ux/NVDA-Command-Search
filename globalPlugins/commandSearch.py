# NVDA Command Search
# A global plugin that provides a searchable dialog listing NVDA's keyboard commands.
#
# This file has two main parts:
#   1. COMMANDS - the command data, built from NVDA's own local "Commands Quick
#      Reference" document. You can freely add, remove or edit rows here.
#   2. The dialog and plugin code, which builds the search window and lets
#      you open it from the NVDA menu or a keyboard shortcut.

import wx
import gui
import addonHandler
import globalPluginHandler
from scriptHandler import script

addonHandler.initTranslation()

# ---------------------------------------------------------------------------
# 1. THE COMMAND DATA
# ---------------------------------------------------------------------------
# Each row is:
#   (Category, Command name, Desktop layout key, Laptop layout key, Description, Extra search keywords)
#
# The Category, Description and Extra search keywords fields are NOT shown in
# the results list - they only exist to help the search box find the right
# command even when your search words aren't in the command's name. For
# example "table row" will find "Move to next row" because that row has been
# tagged with the extra keyword "table".

COMMANDS = [
	("Basic NVDA commands", "Starts or restarts NVDA", "Control+alt+n", "Control+alt+n", "Starts or restarts NVDA from the Desktop, if this Windows shortcut is enabled during NVDA's installation process. This is a Windows specific shortcut and therefore it cannot be reassigned in the input gestures dialog.", ""),
	("Basic NVDA commands", "Stop speech", "Control", "control", "Instantly stops speaking", ""),
	("Basic NVDA commands", "Pause Speech", "shift", "shift", "Instantly pauses speech. Pressing it again will continue speaking where it left off (if pausing is supported by the current synthesizer)", ""),
	("Basic NVDA commands", "NVDA Menu", "NVDA+n", "NVDA+n", "Pops up the NVDA menu to allow you to access preferences, tools, help, etc.", ""),
	("Basic NVDA commands", "Toggle Input Help Mode", "NVDA+1", "NVDA+1", "Pressing any key in this mode will report the key, and the description of any NVDA command associated with it", ""),
	("Basic NVDA commands", "Quit NVDA", "NVDA+q, then Enter", "NVDA+q, then Enter", "Exits NVDA. In 2026.2 you confirm by pressing Enter after NVDA+q.", "exit close"),
	("Basic NVDA commands", "Pass next key through", "NVDA+f2", "NVDA+f2", "Tells NVDA to pass the next key press straight through to the active application - even if it is normally treated as an NVDA key command", ""),
	("Basic NVDA commands", "Toggle application sleep mode on and off", "NVDA+shift+s", "NVDA+shift+z", "sleep mode disables all NVDA commands and speech/braille output for the current application. This is most useful in applications that provide their own speech or screen reading features. Press this command again to disable sleep mode - note that NVDA will only retain the Sleep Mode setting until it is restarted.", ""),
	("Reporting System Information", "Report date/time", "NVDA+f12", "NVDA+f12", "Pressing once reports the current time, pressing twice reports the date", ""),
	("Reporting System Information", "Report battery status", "NVDA+shift+b", "NVDA+shift+b", "Reports the battery status i.e. whether AC power is in use or the current charge percentage.", ""),
	("Reporting System Information", "Report clipboard text", "NVDA+c", "NVDA+c", "Reports the Text on the clipboard if there is any.", ""),
	("Speech modes", "Cycle Speech Mode", "NVDA+s", "NVDA+s", "Cycles between speech modes.", ""),
	("Navigating with the System Focus", "Report current focus", "NVDA+tab", "NVDA+tab", "announces the current object or control that has the System focus. Pressing twice will spell the information", "focus what am I on"),
	("Navigating with the System Focus", "Report title", "NVDA+t", "NVDA+t", "Reports the title of the currently active window. Pressing twice will spell the information. Pressing three times will copy it to the clipboard", "window title name"),
	("Navigating with the System Focus", "Read active window", "NVDA+b", "NVDA+b", "reads all the controls in the currently active window (useful for dialogs)", "dialog read all controls"),
	("Navigating with the System Focus", "Report Status Bar", "NVDA+end", "NVDA+shift+end", "Reports the Status Bar if NVDA finds one. Pressing twice will spell the information. Pressing three times will copy it to the clipboard", "status bar"),
	("Navigating with the System Focus", "Report Shortcut Key", "shift+numpad2", "NVDA+control+shift+.", "Reports the shortcut (accelerator) key of the currently focused object", "accelerator shortcut hotkey"),
	("Navigating with the System Caret", "Say all", "NVDA+downArrow", "NVDA+a", "Starts reading from the current position of the system caret, moving it along as it goes", "read continuously reading document say all"),
	("Navigating with the System Caret", "Read current line", "NVDA+upArrow", "NVDA+l", "Reads the line where the system caret is currently situated. Pressing twice spells the line. Pressing three times spells the line using character descriptions.", "reading line spell"),
	("Navigating with the System Caret", "Read current text selection", "NVDA+Shift+upArrow", "NVDA+shift+s", "Reads any currently selected text", "selected text selection"),
	("Navigating with the System Caret", "Report text formatting", "NVDA+f", "NVDA+f", "Reports the formatting of the text where the caret is currently situated. Pressing twice shows the information in browse mode", "font formatting bold italic"),
	("Navigating with the System Caret", "Report link destination", "NVDA+k", "NVDA+k", "Pressing once speaks the destination URL of the link at the current caret or focus position. Pressing twice shows it in a window for more careful review", "link url web address"),
	("Navigating with the System Caret", "Report caret location", "NVDA+numpadDelete", "NVDA+delete", "Reports information about the location of the text or object at the position of system caret. For example, this might include the percentage through the document, the distance from the edge of the page or the exact screen position. Pressing twice may provide further detail.", "cursor position location"),
	("Navigating with the System Caret", "Next sentence", "alt+downArrow", "alt+downArrow", "Moves the caret to the next sentence and announces it. (only supported in Microsoft Word and Outlook)", ""),
	("Navigating with the System Caret", "Previous sentence", "alt+upArrow", "alt+upArrow", "Moves the caret to the previous sentence and announces it. (only supported in Microsoft Word and Outlook)", ""),
	("Navigating with the System Caret", "Move to previous column", "control+alt+leftArrow", "control+alt+leftArrow", "Moves the system caret to the previous column (staying in the same row)", "table column cell"),
	("Navigating with the System Caret", "Move to next column", "control+alt+rightArrow", "control+alt+rightArrow", "Moves the system caret to the next column (staying in the same row)", "table column cell"),
	("Navigating with the System Caret", "Move to previous row", "control+alt+upArrow", "control+alt+upArrow", "Moves the system caret to the previous row (staying in the same column)", "table row cell"),
	("Navigating with the System Caret", "Move to next row", "control+alt+downArrow", "control+alt+downArrow", "Moves the system caret to the next row (staying in the same column)", "table row cell"),
	("Navigating with the System Caret", "Move to first column", "control+alt+home", "control+alt+home", "Moves the system caret to the first column (staying in the same row)", "table column cell"),
	("Navigating with the System Caret", "Move to last column", "control+alt+end", "control+alt+end", "Moves the system caret to the last column (staying in the same row)", "table column cell"),
	("Navigating with the System Caret", "Move to first row", "control+alt+pageUp", "control+alt+pageUp", "Moves the system caret to the first row (staying in the same column)", "table row cell"),
	("Navigating with the System Caret", "Move to last row", "control+alt+pageDown", "control+alt+pageDown", "Moves the system caret to the last row (staying in the same column)", "table row cell"),
	("Navigating with the System Caret", "Say all in column", "NVDA+control+alt+downArrow", "NVDA+control+alt+downArrow", "Reads the column vertically from the current cell downwards to the last cell in the column.", "table column cell read"),
	("Navigating with the System Caret", "Say all in row", "NVDA+control+alt+rightArrow", "NVDA+control+alt+rightArrow", "Reads the row horizontally from the current cell rightwards to the last cell in the row.", "table row cell read"),
	("Navigating with the System Caret", "Read entire column", "NVDA+control+alt+upArrow", "NVDA+control+alt+upArrow", "Reads the current column vertically from top to bottom without moving the system caret.", "table column cell read"),
	("Navigating with the System Caret", "Read entire row", "NVDA+control+alt+leftArrow", "NVDA+control+alt+leftArrow", "Reads the current row horizontally from left to right without moving the system caret.", "table row cell read"),
	("Object Navigation", "Report current object", "NVDA+numpad5", "NVDA+shift+o", "Reports the current navigator object. Pressing twice spells the information, and pressing 3 times copies this object's name and value to the clipboard.", "navigator object"),
	("Object Navigation", "Move to containing object", "NVDA+numpad8", "NVDA+shift+upArrow", "Moves to the object containing the current navigator object", "object navigation parent"),
	("Object Navigation", "Move to previous object", "NVDA+numpad4", "NVDA+shift+leftArrow", "Moves to the object before the current navigator object", "object navigation"),
	("Object Navigation", "Move to previous object in flattened view", "NVDA+numpad9", "NVDA+shift+[", "Moves to the previous object in a flattened view of the object navigation hierarchy", ""),
	("Object Navigation", "Move to next object", "NVDA+numpad6", "NVDA+shift+rightArrow", "Moves to the object after the current navigator object", "object navigation"),
	("Object Navigation", "Move to next object in flattened view", "NVDA+numpad3", "NVDA+shift+]", "Moves to the next object in a flattened view of the object navigation hierarchy", ""),
	("Object Navigation", "Move to first contained object", "NVDA+numpad2", "NVDA+shift+downArrow", "Moves to the first object contained by the current navigator object", "object navigation child"),
	("Object Navigation", "Move to focus object", "NVDA+numpadMinus", "NVDA+backspace", "Moves to the object that currently has the system focus, and also places the review cursor at the position of the System caret, if it is showing", "object navigation"),
	("Object Navigation", "Activate current navigator object", "NVDA+numpadEnter", "NVDA+enter", "Activates the current navigator object (similar to clicking with the mouse or pressing space when it has the system focus)", "click activate object"),
	("Object Navigation", "Move System focus or caret to current review position", "NVDA+shift+numpadMinus", "NVDA+shift+backspace", "pressed once Moves the System focus to the current navigator object, pressed twice moves the system caret to the position of the review cursor", ""),
	("Object Navigation", "Report review cursor location", "NVDA+shift+numpadDelete", "NVDA+shift+delete", "Reports information about the location of the text or object at the review cursor. For example, this might include the percentage through the document, the distance from the edge of the page or the exact screen position. Pressing twice may provide further detail.", "review cursor position"),
	("Object Navigation", "Move review cursor to status bar", "none", "none", "Reports the Status Bar if NVDA finds one. It also moves the navigator object to this location.", "status bar review"),
	("Reviewing Text", "Move to top line in review", "shift+numpad7", "NVDA+control+home", "Moves the review cursor to the top line of the text", "review line text"),
	("Reviewing Text", "Move to previous line in review", "numpad7", "NVDA+upArrow", "Moves the review cursor to the previous line of text", "review line text"),
	("Reviewing Text", "Report current line in review", "numpad8", "NVDA+shift+.", "Announces the current line of text where the review cursor is positioned. Pressing twice spells the line. Pressing three times spells the line using character descriptions.", "review line text spell"),
	("Reviewing Text", "Move to next line in review", "numpad9", "NVDA+downArrow", "Move the review cursor to the next line of text", "review line text"),
	("Reviewing Text", "Move to bottom line in review", "shift+numpad9", "NVDA+control+end", "Moves the review cursor to the bottom line of text", "review line text"),
	("Reviewing Text", "Move to previous word in review", "numpad4", "NVDA+control+leftArrow", "Moves the review cursor to the previous word in the text", "review word text"),
	("Reviewing Text", "Report current word in review", "numpad5", "NVDA+control+.", "Announces the current word in the text where the review cursor is positioned. Pressing twice spells the word. Pressing three times spells the word using character descriptions.", "review word text spell"),
	("Reviewing Text", "Move to next word in review", "numpad6", "NVDA+control+rightArrow", "Move the review cursor to the next word in the text", "review word text"),
	("Reviewing Text", "Move to start of line in review", "shift+numpad1", "NVDA+home", "Moves the review cursor to the start of the current line in the text", "review line text"),
	("Reviewing Text", "Move to previous character in review", "numpad1", "NVDA+leftArrow", "Moves the review cursor to the previous character on the current line in the text", "review character text"),
	("Reviewing Text", "Report current character in review", "numpad2", "NVDA+.", "Announces the current character on the line of text where the review cursor is positioned. Pressing twice reports a description or example of that character. Pressing three times reports the numeric value of the character in decimal and hexadecimal.", "review character text spell"),
	("Reviewing Text", "Move to next character in review", "numpad3", "NVDA+rightArrow", "Move the review cursor to the next character on the current line of text", "review character text"),
	("Reviewing Text", "Move to end of line in review", "shift+numpad3", "NVDA+end", "Moves the review cursor to the end of the current line of text", "review line text"),
	("Reviewing Text", "Move to previous page in review", "NVDA+pageUp", "NVDA+shift+pageUp", "Moves the review cursor to the previous page of text if supported by the application", ""),
	("Reviewing Text", "Move to next page in review", "NVDA+pageDown", "NVDA+shift+pageDown", "Moves the review cursor to the next page of text if supported by the application", ""),
	("Reviewing Text", "Move to start of selection in review", "NVDA+alt+home", "NVDA+alt+home", "Moves the review cursor to the first character of the selected text", ""),
	("Reviewing Text", "Move to end of selection in review", "NVDA+alt+end", "NVDA+alt+end", "Moves the review cursor to the last character of the selected text", ""),
	("Reviewing Text", "Say all with review", "numpadPlus", "NVDA+shift+a", "Reads from the current position of the review cursor, moving it as it goes", "read continuously review"),
	("Reviewing Text", "Select then Copy from review cursor", "NVDA+f9", "NVDA+f9", "Starts the select then copy process from the current position of the review cursor. The actual action is not performed until you tell NVDA where the end of the text range is", "copy text select"),
	("Reviewing Text", "Select then Copy to review cursor", "NVDA+f10", "NVDA+f10", "On the first press, text is selected from the position previously set as start marker up to and including the review cursor's current position. If the system caret can reach the text, it will be moved to the selected text. After pressing this key stroke a second time, the text will be copied to the Windows clipboard", "copy text select"),
	("Reviewing Text", "Move to marked start for copy in review", "NVDA+shift+f9", "NVDA+shift+f9", "Moves the review cursor to the position previously set start marker for copy", ""),
	("Reviewing Text", "Report text formatting", "NVDA+shift+f", "NVDA+shift+f", "Reports the formatting of the text where the review cursor is currently situated. Pressing twice shows the information in browse mode", "font formatting bold italic"),
	("Reviewing Text", "Report current symbol replacement", "None", "None", "Speaks the symbol where the review cursor is positioned. Pressed twice, shows the symbol and the text used to speak it in browse mode.", ""),
	("Review Modes", "Switch to next review mode", "NVDA+numpad7", "NVDA+pageUp", "switches to the next available review mode", ""),
	("Review Modes", "Switch to previous review mode", "NVDA+numpad1", "NVDA+pageDown", "switches to the previous available review mode", ""),
	("Navigating with the Mouse", "Left mouse button click", "numpadDivide", "NVDA+[", "Clicks the left mouse button once. The common double click can be performed by pressing this key twice in quick succession", "mouse click"),
	("Navigating with the Mouse", "Left mouse button lock", "shift+numpadDivide", "NVDA+control+[", "Locks the left mouse button down. Press again to release it. To drag the mouse, press this key to lock the left button down and then move the mouse either physically or use one of the other mouse routing commands", ""),
	("Navigating with the Mouse", "Right mouse click", "numpadMultiply", "NVDA+]", "Clicks the right mouse button once, mostly used to open context menu at the location of the mouse.", "mouse click right"),
	("Navigating with the Mouse", "Right mouse button lock", "shift+numpadMultiply", "NVDA+control+]", "Locks the right mouse button down. Press again to release it. To drag the mouse, press this key to lock the right button down and then move the mouse either physically or use one of the other mouse routing commands", ""),
	("Navigating with the Mouse", "Scroll up at the mouse position", "none", "none", "Scrolls the mouse wheel up at the current mouse position", ""),
	("Navigating with the Mouse", "Scroll down at the mouse position", "none", "none", "Scrolls the mouse wheel down at the current mouse position", ""),
	("Navigating with the Mouse", "Scroll left at the mouse position", "none", "none", "Scrolls the mouse wheel left at the current mouse position", ""),
	("Navigating with the Mouse", "Scroll right at the mouse position", "none", "none", "Scrolls the mouse wheel right at the current mouse position", ""),
	("Navigating with the Mouse", "Move mouse to current navigator object", "NVDA+numpadDivide", "NVDA+shift+m", "Moves the mouse to the location of the current navigator object and review cursor", "mouse pointer"),
	("Navigating with the Mouse", "Navigate to the object under the mouse", "NVDA+numpadMultiply", "NVDA+shift+n", "Set the navigator object to the object located at the position of the mouse", "mouse pointer"),
	("Browse Mode", "Toggle browse/focus modes", "NVDA+space", "NVDA+space", "Toggles between focus mode and browse mode", "browse mode focus mode forms"),
	("Browse Mode", "Exit focus mode", "escape", "escape", "Switches back to browse mode if focus mode was previously switched to automatically", ""),
	("Browse Mode", "Refresh browse mode document", "NVDA+f5", "NVDA+f5", "Reloads the current document content (useful if certain content seems to be missing from the document. Not available in Microsoft Word and Outlook.)", "reload refresh page"),
	("Browse Mode", "Find", "NVDA+control+f", "NVDA+control+f", "Pops up a dialog in which you can type some text to find in the current document. See searching for text for more information.", "search text find"),
	("Browse Mode", "Find next", "NVDA+f3", "NVDA+f3", "Finds the next occurrence of the text in the document that you previously searched for", "search text find"),
	("Browse Mode", "Find previous", "NVDA+shift+f3", "NVDA+shift+f3", "Finds the previous occurrence of the text in the document you previously searched for", "search text find"),
	("Single Letter Navigation", "Move to start of container", "shift+comma", "shift+comma", "Moves to the start of the container (list, table, etc.) where the caret is positioned", ""),
	("Single Letter Navigation", "Move past end of container", "comma", "comma", "Moves past the end of the container (list, table, etc.) where the caret is positioned", ""),
	("The Elements List", "Browse mode elements list", "NVDA+f7", "NVDA+f7", "Lists various types of elements in the current document", "headings links landmarks list elements"),
	("Searching for text", "Find text", "NVDA+control+f", "NVDA+control+f", "Opens the search dialog", ""),
	("Searching for text", "Find next", "NVDA+f3", "NVDA+f3", "searches the next occurrence of the current search term", "search text find"),
	("Searching for text", "Find previous", "NVDA+shift+f3", "NVDA+shift+f3", "searches the previous occurrence of the current search term", "search text find"),
	("Embedded Objects", "Move to containing browse mode document", "NVDA+control+space", "NVDA+control+space", "Moves the focus out of the current embedded object and into the document that contains it", ""),
	("Native Selection Mode", "Toggle Native Selection Mode on and off", "NVDA+shift+f10", "NVDA+shift+f10", "Toggles native selection mode on and off", ""),
	("Interactive Navigation", "Interact with math content", "NVDA+alt+m", "NVDA+alt+m", "Begins interaction with math content.", "math equation"),
	("Screen Curtain", "Toggles the state of the screen curtain", "NVDA+control+escape", "NVDA+control+escape", "Enable to make the screen black or disable to show the contents of the screen. Pressed once, screen curtain is enabled until you restart NVDA. Pressed twice, screen curtain is enabled until you disable it.", ""),
	("Automatic Column and Row Header Reading", "Set column headers", "NVDA+shift+c", "NVDA+shift+c", "Pressing this once tells NVDA this is the first header cell in the row that contains column headers, which should be automatically announced when moving between columns below this row. Pressing twice will clear the setting.", "table column header"),
	("Automatic Column and Row Header Reading", "Set row headers", "NVDA+shift+r", "NVDA+shift+r", "Pressing this once tells NVDA this is the first header cell in the column that contains row headers, which should be automatically announced when moving between rows after this column. Pressing twice will clear the setting.", "table row header"),
	("Microsoft PowerPoint", "Toggle speaker notes reading", "control+shift+s", "control+shift+s", "When in a running slide show, this command will toggle between the speaker notes for the slide and the content for the slide. This only affects what NVDA reads, not what is displayed on screen.", ""),
	("foobar2000", "Report remaining time", "control+shift+r", "control+shift+r", "Reports the remaining time of the currently playing track, if any.", ""),
	("foobar2000", "Report elapsed time", "control+shift+e", "control+shift+e", "Reports the elapsed time of the currently playing track, if any.", ""),
	("foobar2000", "Report track length", "control+shift+t", "control+shift+t", "Reports the length of the currently playing track, if any.", ""),
	("Miranda IM", "Report recent message", "NVDA+control+1-4", "NVDA+control+1-4", "Reports one of the recent messages, depending on the number pressed; e.g. NVDA+control+2 reads the second most recent message.", ""),
	("Poedit", "Report notes for translators", "control+shift+a", "control+shift+a", "Reports any notes for translators. If pressed twice, presents the notes in browse mode", ""),
	("Poedit", "Report Comment", "control+shift+c", "control+shift+c", "Reports any comment in the comments window. If pressed twice, presents the comment in browse mode", ""),
	("Poedit", "Report Old Source Text", "control+shift+o", "control+shift+o", "Reports the old source text, if any. If pressed twice, presents the text in browse mode", ""),
	("Poedit", "Report Translation Warning", "control+shift+w", "control+shift+w", "Reports a translation warning, if any. If pressed twice, presents the warning in browse mode", ""),
	("Azardi", "Enter", "enter", "enter", "Opens the selected book.", ""),
	("Azardi", "Context menu", "applications", "applications", "Opens the context menu for the selected book.", ""),
	("Windows Console", "Scroll up", "control+upArrow", "control+upArrow", "Scrolls the console window up, so earlier text can be read.", ""),
	("Windows Console", "Scroll down", "control+downArrow", "control+downArrow", "Scrolls the console window down, so later text can be read.", ""),
	("Windows Console", "Scroll to start", "control+home", "control+home", "Scrolls the console window to the beginning of the buffer.", ""),
	("Windows Console", "Scroll to end", "control+end", "control+end", "Scrolls the console window to the end of the buffer.", ""),
	("Settings: General", "Open General settings", "NVDA+control+g", "NVDA+control+g", "The General category of the NVDA Settings dialog sets NVDA's overall behaviour such as interface language and whether or not it should check for updates.", ""),
	("Settings: Speech Settings", "Open Speech settings", "NVDA+control+v", "NVDA+control+v", "The Speech category in the NVDA Settings dialog contains options that lets you change the speech synthesizer as well as voice characteristics for the chosen synthesizer.", "voice settings synthesizer"),
	("Settings: Speech Settings", "Punctuation/Symbol Level", "NVDA+p", "NVDA+p", "This allows you to choose the amount of punctuation and other symbols that should be spoken as words.", "symbols punctuation speech"),
	("Settings: Select Synthesizer", "Open Select Synthesizer dialog", "NVDA+control+s", "NVDA+control+s", "The Synthesizer dialog, which can be opened by activating the Change... button in the speech category of the NVDA settings dialog, allows you to select which Synthesizer NVDA should use to speak with.", ""),
	("Settings: Synth settings ring", "Move to next synth setting", "NVDA+control+rightArrow", "NVDA+shift+control+rightArrow", "Moves to the next available speech setting after the current, wrapping around to the first setting again after the last", "voice rate pitch volume settings ring"),
	("Settings: Synth settings ring", "Move to previous synth setting", "NVDA+control+leftArrow", "NVDA+shift+control+leftArrow", "Moves to the next available speech setting before the current, wrapping around to the last setting after the first", "voice rate pitch volume settings ring"),
	("Settings: Synth settings ring", "Increment current synth setting", "NVDA+control+upArrow", "NVDA+shift+control+upArrow", "increases the current speech setting you are on. E.g. increases the rate, chooses the next voice, increases the volume", "voice rate pitch volume increase"),
	("Settings: Synth settings ring", "Increment the current synth setting in a larger step", "NVDA+control+pageUp", "NVDA+shift+control+pageUp", "Increases the value of the current speech setting you're on in larger steps. e.g. when you're on a voice setting, it will jump forward every 20 voices; when you're on slider settings (rate, pitch, etc) it will jump forward the value up to 20%", ""),
	("Settings: Synth settings ring", "Decrement current synth setting", "NVDA+control+downArrow", "NVDA+shift+control+downArrow", "decreases the current speech setting you are on. E.g. decreases the rate, chooses the previous voice, decreases the volume", "voice rate pitch volume decrease"),
	("Settings: Synth settings ring", "Decrement the current synth setting in a larger step", "NVDA+control+pageDown", "NVDA+shift+control+pageDown", "Decreases the value of the current speech setting you're on in larger steps. e.g. when you're on a voice setting, it will jump backward every 20 voices; when you're on a slider setting, it will jump backward the value up to 20%", ""),
	("Settings: Braille", "Braille mode", "NVDA+alt+t", "NVDA+alt+t", "This option allows you to select between the available braille modes.", ""),
	("Settings: Braille", "Tether Braille", "NVDA+control+t", "NVDA+control+t", "This option allows you to choose whether the braille display will follow the system focus / caret, the navigator object / review cursor, or both.", "braille display follow focus review"),
	("Settings: Select Braille Display", "Open Select Braille Display dialog", "NVDA+control+a", "NVDA+control+a", "The Select Braille Display dialog, which can be opened by activating the Change... button in the Braille category of the NVDA settings dialog, allows you to select which Braille display NVDA should use for braille output.", ""),
	("Settings: Audio", "Open Audio settings", "NVDA+control+u", "NVDA+control+u", "The Audio category in the NVDA Settings dialog contains options that let you change several aspects of audio output.", ""),
	("Settings: Audio", "Audio Ducking Mode", "NVDA+shift+d", "NVDA+shift+d", "This option allows you to choose if NVDA should lower the volume of other applications while NVDA is speaking, or all the time while NVDA is running.", ""),
	("Settings: Sound split", "Cycle Sound Split Mode", "NVDA+alt+s", "NVDA+alt+s", "Cycles between sound split modes.", ""),
	("Settings: Keyboard", "Open Keyboard settings", "NVDA+control+k", "NVDA+control+k", "The Keyboard category in the NVDA Settings dialog contains options that set how NVDA behaves as you use and type on your keyboard.", ""),
	("Settings: Keyboard", "Speak Typed Characters", "NVDA+2", "NVDA+2", "This option controls when NVDA announces characters you type on the keyboard.", "typing keyboard echo"),
	("Settings: Keyboard", "Speak Typed Words", "NVDA+3", "NVDA+3", "This option controls when NVDA announces words you type on the keyboard.", "typing keyboard echo"),
	("Settings: Keyboard", "Speak Command Keys", "NVDA+4", "NVDA+4", "When enabled, NVDA will announce all non-character keys you type on the keyboard. This includes key combinations such as control plus another letter.", "typing keyboard echo"),
	("Settings: Mouse", "Open Mouse settings", "NVDA+control+m", "NVDA+control+m", "The Mouse category in the NVDA Settings dialog allows NVDA to track the mouse, play mouse coordinate beeps and sets other mouse usage options.", ""),
	("Settings: Mouse", "Enable mouse tracking", "NVDA+m", "NVDA+m", "When enabled, NVDA will announce the text currently under the mouse pointer, as you move it around the screen. This allows you to find things on the screen, by physically moving the mouse, rather than trying to find them through object navigation.", "mouse pointer tracking"),
	("Settings: Review Cursor", "Follow System Focus", "NVDA+7", "NVDA+7", "When enabled, The review cursor will always be placed in the same object as the current system focus whenever the focus changes.", ""),
	("Settings: Review Cursor", "Follow System Caret", "NVDA+6", "NVDA+6", "When enabled, the review cursor will automatically be moved to the position of the System caret each time it moves.", ""),
	("Settings: Object Presentation", "Open Object Presentation settings", "NVDA+control+o", "NVDA+control+o", "The Object Presentation category in the NVDA Settings dialog is used to set how much information NVDA will present about controls such as description, position information and so on.", ""),
	("Settings: Object Presentation", "Progress bar output", "NVDA+u", "NVDA+u", "This option controls how NVDA reports progress bar updates to you.", "progress bar percentage"),
	("Settings: Object Presentation", "Report dynamic content changes", "NVDA+5", "NVDA+5", "Toggles the announcement of new content in particular objects such as terminals and the history control in chat programs.", "live region chat updates"),
	("Settings: Browse Mode", "Open Browse Mode settings", "NVDA+control+b", "NVDA+control+b", "The Browse Mode category in the NVDA Settings dialog is used to configure NVDA's behaviour when you read and navigate complex documents such as web pages.", ""),
	("Settings: Browse Mode", "Use screen layout", "NVDA+v", "NVDA+v", "This option allows you to specify whether browse mode should place clickable content (links, buttons and fields) on its own line, or if it should keep it in the flow of text as it is visually shown.", "browse mode layout links buttons"),
	("Settings: Document Formatting", "Open Document Formatting settings", "NVDA+control+d", "NVDA+control+d", "Most of the options in this category are for configuring what type of formatting you wish to have reported as you move the cursor around documents.", ""),
	("Settings: Saving and Reloading the configuration", "Save configuration", "NVDA+control+c", "NVDA+control+c", "Saves your current configuration so that it is not lost when you exit NVDA", "settings save"),
	("Settings: Saving and Reloading the configuration", "Revert configuration", "NVDA+control+r", "NVDA+control+r", "Pressing once resets your configuration to when you last saved it. Pressing three times will reset it back to factory defaults.", "settings reset undo"),
	("Remote Access Key Commands Summary", "Toggle Remote connection", "NVDA+alt+r", "NVDA+alt+r", "Starts a new Remote Access session or, if a session is already in progress, disconnects from it.", ""),
	("Remote Access Key Commands Summary", "Toggle Control", "NVDA+alt+tab", "NVDA+alt+tab", "Switches between controlling the remote and local computer.", ""),
	("Remote Access Key Commands Summary", "Connect", "None", "None", "Starts a new Remote Access session. Unavailable in secure mode.", ""),
	("Remote Access Key Commands Summary", "Copy link", "None", "None", "Copies a link to the remote session to the clipboard.", ""),
	("Remote Access Key Commands Summary", "Disconnect", "None", "None", "Ends an existing Remote Access session.", ""),
	("Remote Access Key Commands Summary", "Mute remote", "None", "None", "Mutes or unmutes the speech coming from the remote computer.", ""),
	("Remote Access Key Commands Summary", "Send clipboard", "None", "None", "Sends the contents of the clipboard to the remote computer.", ""),
	("Remote Access Key Commands Summary", "Send control+alt+delete", "None", "None", "Sends control+alt+delete to the controlled computer.", ""),
	("Log Viewer", "Open log viewer", "NVDA+f1", "NVDA+f1", "Opens the log viewer and displays developer information about the current navigator object.", ""),
	("Log Viewer", "Copy a fragment of the log to the clipboard", "NVDA+control+shift+f1", "NVDA+control+shift+f1", "When this command is pressed once, it sets a starting point for the log content that should be captured. When pressed a second time, it copies the log content since the start point to your clipboard.", ""),
	# Single letter quick navigation in Browse Mode - these are documented in the
	# reference as a legend rather than a table, so they're written out individually here.
	("Browse Mode: Single Letter Navigation", "Next / previous heading (any level)", "H / Shift+H", "H / Shift+H",
		"Jumps to the next or previous heading of any level.", "quick nav browse mode"),
	("Browse Mode: Single Letter Navigation", "Next / previous heading level 1", "1 / Shift+1", "1 / Shift+1",
		"Jumps to the next or previous level 1 heading.", "quick nav browse mode heading"),
	("Browse Mode: Single Letter Navigation", "Next / previous heading level 2", "2 / Shift+2", "2 / Shift+2",
		"Jumps to the next or previous level 2 heading.", "quick nav browse mode heading"),
	("Browse Mode: Single Letter Navigation", "Next / previous heading level 3", "3 / Shift+3", "3 / Shift+3",
		"Jumps to the next or previous level 3 heading.", "quick nav browse mode heading"),
	("Browse Mode: Single Letter Navigation", "Next / previous heading level 4", "4 / Shift+4", "4 / Shift+4",
		"Jumps to the next or previous level 4 heading.", "quick nav browse mode heading"),
	("Browse Mode: Single Letter Navigation", "Next / previous heading level 5", "5 / Shift+5", "5 / Shift+5",
		"Jumps to the next or previous level 5 heading.", "quick nav browse mode heading"),
	("Browse Mode: Single Letter Navigation", "Next / previous heading level 6", "6 / Shift+6", "6 / Shift+6",
		"Jumps to the next or previous level 6 heading.", "quick nav browse mode heading"),
	("Browse Mode: Single Letter Navigation", "Next / previous list", "L / Shift+L", "L / Shift+L",
		"Jumps to the next or previous list.", "quick nav browse mode"),
	("Browse Mode: Single Letter Navigation", "Next / previous list item", "I / Shift+I", "I / Shift+I",
		"Jumps to the next or previous item within a list.", "quick nav browse mode"),
	("Browse Mode: Single Letter Navigation", "Next / previous table", "T / Shift+T", "T / Shift+T",
		"Jumps to the next or previous data table.", "quick nav browse mode"),
	("Browse Mode: Single Letter Navigation", "Next / previous link", "K / Shift+K", "K / Shift+K",
		"Jumps to the next or previous hyperlink.", "quick nav browse mode"),
	("Browse Mode: Single Letter Navigation", "Next / previous non-linked text", "N / Shift+N", "N / Shift+N",
		"Jumps to the next or previous piece of text that is not a link.", "quick nav browse mode"),
	("Browse Mode: Single Letter Navigation", "Next / previous form field", "F / Shift+F", "F / Shift+F",
		"Jumps to the next or previous form field (edit box, checkbox, combo box, etc.).", "quick nav browse mode"),
	("Browse Mode: Single Letter Navigation", "Next / previous unvisited link", "U / Shift+U", "U / Shift+U",
		"Jumps to the next or previous link that has not been visited.", "quick nav browse mode"),
	("Browse Mode: Single Letter Navigation", "Next / previous visited link", "V / Shift+V", "V / Shift+V",
		"Jumps to the next or previous link that has already been visited.", "quick nav browse mode"),
	("Browse Mode: Single Letter Navigation", "Next / previous edit field", "E / Shift+E", "E / Shift+E",
		"Jumps to the next or previous editable text field.", "quick nav browse mode"),
	("Browse Mode: Single Letter Navigation", "Next / previous button", "B / Shift+B", "B / Shift+B",
		"Jumps to the next or previous button.", "quick nav browse mode"),
	("Browse Mode: Single Letter Navigation", "Next / previous checkbox", "X / Shift+X", "X / Shift+X",
		"Jumps to the next or previous checkbox.", "quick nav browse mode"),
	("Browse Mode: Single Letter Navigation", "Next / previous combo box", "C / Shift+C", "C / Shift+C",
		"Jumps to the next or previous combo box.", "quick nav browse mode"),
	("Browse Mode: Single Letter Navigation", "Next / previous radio button", "R / Shift+R", "R / Shift+R",
		"Jumps to the next or previous radio button.", "quick nav browse mode"),
	("Browse Mode: Single Letter Navigation", "Next / previous block quote", "Q / Shift+Q", "Q / Shift+Q",
		"Jumps to the next or previous block quotation.", "quick nav browse mode"),
	("Browse Mode: Single Letter Navigation", "Next / previous separator", "S / Shift+S", "S / Shift+S",
		"Jumps to the next or previous visual separator.", "quick nav browse mode"),
	("Browse Mode: Single Letter Navigation", "Next / previous frame", "M / Shift+M", "M / Shift+M",
		"Jumps to the next or previous embedded frame (e.g. an iframe).", "quick nav browse mode"),
	("Browse Mode: Single Letter Navigation", "Next / previous graphic", "G / Shift+G", "G / Shift+G",
		"Jumps to the next or previous image or graphic.", "quick nav browse mode"),
	("Browse Mode: Single Letter Navigation", "Next / previous landmark", "D / Shift+D", "D / Shift+D",
		"Jumps to the next or previous ARIA landmark region.", "quick nav browse mode"),
	("Browse Mode: Single Letter Navigation", "Next / previous embedded object", "O / Shift+O", "O / Shift+O",
		"Jumps to the next or previous embedded object such as an audio or video player.", "quick nav browse mode"),
	("Browse Mode: Single Letter Navigation", "Next / previous annotation", "A / Shift+A", "A / Shift+A",
		"Jumps to the next or previous comment or annotated piece of text.", "quick nav browse mode"),
	("Browse Mode: Single Letter Navigation", "Next / previous text paragraph", "P / Shift+P", "P / Shift+P",
		"Jumps to the next or previous plain text paragraph.", "quick nav browse mode"),
	("Browse Mode: Single Letter Navigation", "Next / previous spelling error", "W / Shift+W", "W / Shift+W",
		"Jumps to the next or previous marked spelling error.", "quick nav browse mode"),
	("Browse Mode: Single Letter Navigation", "Toggle single letter navigation on/off", "NVDA+Shift+Space", "NVDA+Shift+Space",
		"Turns the single-letter quick navigation keys above on or off for the current document (useful when typing a letter, like 'a', into a form).", ""),

	# Prose-described commands from the reference that aren't in table form
	("NVDA Touch Gestures", "Toggle touch interaction support", "NVDA+Control+Alt+T", "NVDA+Control+Alt+T",
		"Turns touchscreen interaction support on or off.", "touch"),
	("Microsoft Word", "Report comments at the caret", "NVDA+Alt+C", "NVDA+Alt+C",
		"Reports any comments at the current caret position. Press twice to show them in browse mode.", "word comment"),
	("Microsoft Excel", "Report notes for the current cell", "NVDA+Alt+C", "NVDA+Alt+C",
		"Reports any notes for the currently focused cell. Press twice to show them in browse mode.", "excel note comment cell"),
	("Microsoft Excel", "Add or edit a note for the current cell", "Shift+F2", "Shift+F2",
		"Adds or edits a note on the currently focused cell.", "excel note comment cell"),
	("Content Recognition", "Recognise text with Windows OCR", "NVDA+R", "NVDA+R",
		"Recognises the text in the current navigator object using Windows OCR, useful for text in images or inaccessible applications.", "ocr picture image text recognition"),
	("Braille Input", "Erase last entered braille cell", "Dot 7 (on braille keyboard)", "Dot 7 (on braille keyboard)",
		"Erases the last entered braille cell or character when typing in braille.", "braille keyboard input"),
	("Braille Input", "Translate and finish current braille word", "Dot 8 (on braille keyboard)", "Dot 8 (on braille keyboard)",
		"Translates any braille input typed so far and, if the word is complete, presses Enter, effectively working as an Enter key.", "braille keyboard input"),
	("Configuration Profiles", "Show the Configuration Profiles dialog", "NVDA+Control+P", "NVDA+Control+P",
		"Opens the Configuration Profiles dialog, used to manage different saved sets of NVDA settings.", "profile settings"),
	# ---- Added for NVDA 2026.1 and 2026.2 ----
	("Basic NVDA commands", "Repeat the last spoken information", "NVDA+x", "NVDA+x",
		"Repeats the last thing NVDA said. Press twice quickly to show it in a window you can read with the arrow keys.", "repeat last speech spoken say again history"),
	("Magnifier", "Toggle the Magnifier on and off", "NVDA+shift+w", "NVDA+shift+w",
		"Turns NVDA's built-in screen Magnifier on or off.", "magnifier magnify zoom screen enlarge"),
	("Magnifier", "Zoom in", "NVDA+shift+equals", "NVDA+shift+equals",
		"Increases the Magnifier zoom level.", "magnifier magnify zoom bigger enlarge"),
	("Magnifier", "Zoom out", "NVDA+shift+minus", "NVDA+shift+minus",
		"Decreases the Magnifier zoom level.", "magnifier magnify zoom smaller reduce"),
	("Magnifier", "Cycle color filter (normal, grayscale, inverted)", "NVDA+shift+i", "NVDA+shift+i",
		"Switches the Magnifier colours between normal, grayscale and inverted.", "magnifier colour color filter grayscale greyscale invert contrast"),
	("Magnifier", "Show entire screen overview", "NVDA+shift+l", "NVDA+shift+l",
		"Shows the whole screen so you can see where the magnified area is.", "magnifier full screen overview"),
	("Magnifier", "Pan magnified view left", "NVDA+alt+leftArrow", "NVDA+alt+leftArrow",
		"Moves the magnified area to the left.", "magnifier pan scroll move left"),
	("Magnifier", "Pan magnified view right", "NVDA+alt+rightArrow", "NVDA+alt+rightArrow",
		"Moves the magnified area to the right.", "magnifier pan scroll move right"),
	("Magnifier", "Pan magnified view up", "NVDA+alt+upArrow", "NVDA+alt+upArrow",
		"Moves the magnified area up.", "magnifier pan scroll move up"),
	("Magnifier", "Pan magnified view down", "NVDA+alt+downArrow", "NVDA+alt+downArrow",
		"Moves the magnified area down.", "magnifier pan scroll move down"),
	("Magnifier", "Pan to left edge of screen", "NVDA+shift+alt+leftArrow", "NVDA+shift+alt+leftArrow",
		"Jumps the magnified area to the left edge of the screen.", "magnifier pan edge left"),
	("Magnifier", "Pan to right edge of screen", "NVDA+shift+alt+rightArrow", "NVDA+shift+alt+rightArrow",
		"Jumps the magnified area to the right edge of the screen.", "magnifier pan edge right"),
	("Magnifier", "Pan to top edge of screen", "NVDA+shift+alt+upArrow", "NVDA+shift+alt+upArrow",
		"Jumps the magnified area to the top edge of the screen.", "magnifier pan edge top"),
	("Magnifier", "Pan to bottom edge of screen", "NVDA+shift+alt+downArrow", "NVDA+shift+alt+downArrow",
		"Jumps the magnified area to the bottom edge of the screen.", "magnifier pan edge bottom"),
	("Magnifier", "Cycle Magnifier tracking mode", "none", "none",
		"Changes what the Magnifier follows (such as focus, mouse or caret). Has no keystroke until you assign one in Input Gestures.", "magnifier track follow focus mouse caret unassigned"),
	("Magnifier", "Open Magnifier settings", "NVDA+control+w", "NVDA+control+w",
		"Opens the Magnifier category of NVDA's settings.", "magnifier settings options preferences"),
	("Braille", "Toggle braille automatic scroll", "NVDA+alt+k", "NVDA+alt+k",
		"Starts or stops braille scrolling forward by itself.", "braille auto scroll automatic"),
	("Braille", "Increase braille automatic scroll rate", "NVDA+alt+l", "NVDA+alt+l",
		"Makes automatic braille scrolling faster.", "braille auto scroll automatic speed faster"),
	("Braille", "Decrease braille automatic scroll rate", "NVDA+alt+j", "NVDA+alt+j",
		"Makes automatic braille scrolling slower.", "braille auto scroll automatic speed slower"),
	("Braille", "Scroll braille display back", "none", "none",
		"Moves the braille display back. Has no keystroke until you assign one in Input Gestures.", "braille scroll previous unassigned"),
	("Braille", "Scroll braille display forward", "none", "none",
		"Moves the braille display forward. Has no keystroke until you assign one in Input Gestures.", "braille scroll next unassigned"),
	("Braille", "Move braille to current focus", "none", "none",
		"Moves the braille display to the focused item. Has no keystroke until you assign one in Input Gestures.", "braille focus unassigned"),
	("Braille", "Toggle braille cursor", "none", "none",
		"Turns the braille cursor on or off. Has no keystroke until you assign one in Input Gestures.", "braille cursor unassigned"),
	("NVDA Touch Gestures", "Browse mode: flick down to select next element type", "Flick down", "Flick down",
		"In browse mode on a touchscreen, chooses the next type of element to navigate by.", "touch browse mode element type next swipe"),
	("NVDA Touch Gestures", "Browse mode: flick up to select previous element type", "Flick up", "Flick up",
		"In browse mode on a touchscreen, chooses the previous type of element to navigate by.", "touch browse mode element type previous swipe"),
	("NVDA Touch Gestures", "Browse mode: flick right to move to next element", "Flick right", "Flick right",
		"In browse mode on a touchscreen, moves to the next element of the chosen type.", "touch browse mode element next swipe"),
	("NVDA Touch Gestures", "Browse mode: flick left to move to previous element", "Flick left", "Flick left",
		"In browse mode on a touchscreen, moves to the previous element of the chosen type.", "touch browse mode element previous swipe"),
	("NVDA Touch Gestures", "Pinch in", "Pinch in", "Pinch in",
		"Touchscreen pinch gesture, used for zooming out with the Magnifier.", "touch pinch zoom out magnifier"),
	("NVDA Touch Gestures", "Pinch out", "Pinch out", "Pinch out",
		"Touchscreen spread gesture, used for zooming in with the Magnifier.", "touch pinch spread zoom in magnifier"),
	("Screen Curtain", "Report the state of the screen curtain", "none", "none",
		"Tells you whether the screen curtain is on or off. Has no keystroke until you assign one in Input Gestures.", "screen curtain black unassigned"),
	("Basic NVDA commands", "Toggle mouse audio coordinates", "none", "none",
		"Turns the sound that tells you where the mouse is on screen on or off. Has no keystroke until you assign one in Input Gestures.", "mouse audio sound coordinates position unassigned"),
	("Basic NVDA commands", "Change keyboard layout", "none", "none",
		"Switches between the desktop and laptop keyboard layouts. Has no keystroke until you assign one in Input Gestures.", "keyboard layout desktop laptop unassigned"),
	("Basic NVDA commands", "Report current language", "none", "none",
		"Tells you the language of the current text. Has no keystroke until you assign one in Input Gestures.", "language report unassigned"),
	("Browse Mode: Single Letter Navigation", "Move to next slider", "none", "none",
		"Jumps to the next slider in browse mode. Has no keystroke until you assign one in Input Gestures.", "slider next browse mode quick navigation unassigned"),
	("Browse Mode: Single Letter Navigation", "Move to previous slider", "none", "none",
		"Jumps to the previous slider in browse mode. Has no keystroke until you assign one in Input Gestures.", "slider previous browse mode quick navigation unassigned"),
	("Microsoft Word", "Move to next reference", "none", "none",
		"Jumps to the next reference in Word, such as a footnote or citation, in browse mode. Has no keystroke until you assign one in Input Gestures.", "word reference footnote citation next unassigned"),
	("Microsoft Word", "Move to previous reference", "none", "none",
		"Jumps to the previous reference in Word, such as a footnote or citation, in browse mode. Has no keystroke until you assign one in Input Gestures.", "word reference footnote citation previous unassigned"),
	("Basic NVDA commands", "Report the application's status bar in Visual Studio Code", "NVDA+end", "NVDA+shift+end",
		"Reads the status bar in Visual Studio Code, as with other applications.", "vscode visual studio code status bar"),
	# ---- Added for NVDA 2026.3 ----
	("Basic NVDA commands", "Copy the last spoken information to the clipboard", "NVDA+control+x", "NVDA+control+x",
		"Copies whatever NVDA last said to the clipboard so you can paste it elsewhere.", "copy last speech spoken clipboard paste"),
	("Magnifier", "Move mouse to the centre of the magnified view", "none", "none",
		"Moves the mouse pointer to the middle of the magnified area. Has no keystroke until you assign one in Input Gestures.", "magnifier mouse pointer cursor center centre unassigned"),
	("Browse Mode: Single Letter Navigation", "Move to next clickable element", "none", "none",
		"Jumps to the next clickable element in browse mode. Has no keystroke until you assign one in Input Gestures.", "clickable element click next browse mode quick navigation unassigned"),
	("Browse Mode: Single Letter Navigation", "Move to previous clickable element", "none", "none",
		"Jumps to the previous clickable element in browse mode. Has no keystroke until you assign one in Input Gestures.", "clickable element click previous browse mode quick navigation unassigned"),
	("Browseable Messages", "Copy the contents of a browseable message window", "alt+c", "alt+c",
		"In windows that show NVDA information as readable text, such as the repeat last speech window, copies the contents to the clipboard.", "copy clipboard browseable message window"),
	("Braille", "Multi routing gesture (press several routing keys together)", "Press several routing keys at once", "Press several routing keys at once",
		"A braille display gesture that can be given a command in Input Gestures.", "braille routing keys multiple"),
	("Braille", "Select range (first to last pressed routing key)", "Press first and last routing keys together", "Press first and last routing keys together",
		"Selects text from the first to the last routing key you press. Assigned by default on braille displays that support it.", "braille routing select selection text"),
	("Braille", "HumanWare Brailliant C-keys: previous line, scroll back, next line, scroll forward", "c1, c2, c3, c5", "c1, c2, c3, c5",
		"On a HumanWare Brailliant with C-keys, c1 goes to the previous line, c2 scrolls back, c3 goes to the next line and c5 scrolls forward.", "braille humanware brailliant c1 c2 c3 c5 line scroll"),
	("NVDA Touch Gestures", "Sequential two-flick gestures", "12 combinations, none assigned", "12 combinations, none assigned",
		"Touch gestures made of two flicks one after the other. You can assign them to commands in Input Gestures.", "touch flick swipe two sequential unassigned"),
	("NVDA Touch Gestures", "Edge gestures (from the edge of the screen)", "Off by default", "Off by default",
		"Touch gestures that start at the screen edge. Turn them on in the Touch Interaction settings, then assign them in Input Gestures.", "touch edge swipe screen unassigned"),
]


import re

_CAMEL_CASE_SPLIT = re.compile(r"(?<=[a-z])(?=[A-Z])")


def _searchableText(row):
	"""Builds the text a row is searched against: every field joined together,
	with key names like "downArrow" split into separate words ("down Arrow")
	so that searching for "arrow" finds them, then lower-cased."""
	text = " ".join(row)
	text = _CAMEL_CASE_SPLIT.sub(" ", text)
	return text.lower()


def _matchesSearch(row, words):
	"""Return True if every typed search word appears, as a whole word, somewhere
	in this row - including the category, description and extra keywords, not
	just the command name. This is what lets a search like "table row" find
	commands whose name doesn't literally contain those words.
	Whole-word matching (rather than plain substring matching) avoids false
	hits such as "row" matching inside "arrow" or "browse"."""
	haystack = _searchableText(row)
	for word in words:
		if not re.search(r"\b" + re.escape(word) + r"\b", haystack):
			return False
	return True


# ---------------------------------------------------------------------------
# 2. THE SEARCH DIALOG
# ---------------------------------------------------------------------------

_dialog = None


class CommandSearchDialog(wx.Dialog):

	def __init__(self, parent):
		super().__init__(
			parent,
			title=_("NVDA Command Search"),
			size=(760, 520),
			style=wx.DEFAULT_DIALOG_STYLE | wx.RESIZE_BORDER | wx.MAXIMIZE_BOX,
		)

		mainSizer = wx.BoxSizer(wx.VERTICAL)

		searchLabel = wx.StaticText(self, label=_("&Type here to search:"))
		mainSizer.Add(searchLabel, flag=wx.LEFT | wx.TOP | wx.RIGHT, border=10)

		self.searchBox = wx.TextCtrl(self, style=wx.TE_PROCESS_ENTER)
		mainSizer.Add(self.searchBox, flag=wx.EXPAND | wx.LEFT | wx.RIGHT | wx.TOP, border=10)
		self.searchBox.Bind(wx.EVT_TEXT, self.onSearchChanged)
		self.searchBox.Bind(wx.EVT_TEXT_ENTER, self.onSearchEnter)

		self.laptopCheckbox = wx.CheckBox(self, label=_("Use &laptop keyboard layout (unticked = desktop layout)"))
		self.laptopCheckbox.SetValue(False)
		mainSizer.Add(self.laptopCheckbox, flag=wx.LEFT | wx.RIGHT | wx.TOP, border=10)
		self.laptopCheckbox.Bind(wx.EVT_CHECKBOX, self.onLayoutChanged)

		self.resultCountLabel = wx.StaticText(self, label="")
		mainSizer.Add(self.resultCountLabel, flag=wx.LEFT | wx.RIGHT | wx.TOP, border=10)

		self.resultsList = wx.ListCtrl(
			self,
			style=wx.LC_REPORT | wx.LC_SINGLE_SEL,
		)
		self.resultsList.InsertColumn(0, _("Command"), width=420)
		self.resultsList.InsertColumn(1, _("Keystroke"), width=280)
		mainSizer.Add(self.resultsList, proportion=1, flag=wx.EXPAND | wx.ALL, border=10)

		buttonSizer = wx.StdDialogButtonSizer()
		closeButton = wx.Button(self, wx.ID_CLOSE, _("&Close"))
		closeButton.Bind(wx.EVT_BUTTON, lambda evt: self.Close())
		buttonSizer.AddButton(closeButton)
		buttonSizer.Realize()
		mainSizer.Add(buttonSizer, flag=wx.ALIGN_RIGHT | wx.ALL, border=10)

		self.SetSizer(mainSizer)
		self.Bind(wx.EVT_CLOSE, self.onClose)
		self.Bind(wx.EVT_CHAR_HOOK, self.onCharHook)

		self.currentResults = COMMANDS
		self.populateList(COMMANDS)
		self.searchBox.SetFocus()
		self.CentreOnScreen()

	def onCharHook(self, evt):
		if evt.GetKeyCode() == wx.WXK_ESCAPE:
			self.Close()
			return
		evt.Skip()

	def onSearchEnter(self, evt):
		# Pressing Enter in the search box jumps focus into the results list
		# so the first match can be reviewed immediately with the arrow keys.
		if self.resultsList.GetItemCount() > 0:
			self.resultsList.SetFocus()
			self.resultsList.Select(0)
			self.resultsList.Focus(0)

	def onLayoutChanged(self, evt):
		# Re-display the same set of results with the other layout's keys.
		self.populateList(self.currentResults)

	def onSearchChanged(self, evt):
		term = self.searchBox.GetValue().strip().lower()
		if term:
			words = term.split()
			filtered = [row for row in COMMANDS if _matchesSearch(row, words)]
		else:
			filtered = COMMANDS
		self.currentResults = filtered
		self.populateList(filtered)

	def populateList(self, items):
		useLaptop = self.laptopCheckbox.GetValue()
		self.resultsList.DeleteAllItems()
		for row in items:
			name = row[1]
			key = row[3] if useLaptop else row[2]
			index = self.resultsList.InsertItem(self.resultsList.GetItemCount(), name)
			self.resultsList.SetItem(index, 1, key)
		count = len(items)
		if count == 1:
			label = _("1 command found")
		else:
			label = _("%d commands found") % count
		self.resultCountLabel.SetLabel(label)

	def onClose(self, evt):
		global _dialog
		_dialog = None
		self.Destroy()


# ---------------------------------------------------------------------------
# 3. THE GLOBAL PLUGIN
# ---------------------------------------------------------------------------

class GlobalPlugin(globalPluginHandler.GlobalPlugin):
	scriptCategory = _("NVDA Command Search")

	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		self.toolsMenu = None
		self.menuItem = None
		# The Tools menu entry is a convenience. If NVDA ever changes how its
		# menus work, the keyboard shortcut must still keep working, so a
		# problem here is ignored rather than stopping the whole add-on.
		try:
			self.toolsMenu = gui.mainFrame.sysTrayIcon.toolsMenu
			self.menuItem = self.toolsMenu.Append(
				wx.ID_ANY,
				_("Command &Search..."),
				_("Search NVDA's keyboard commands"),
			)
			gui.mainFrame.sysTrayIcon.Bind(wx.EVT_MENU, self.onMenuItem, self.menuItem)
		except Exception:
			self.toolsMenu = None
			self.menuItem = None

	def terminate(self, *args, **kwargs):
		global _dialog
		super().terminate(*args, **kwargs)
		if self.toolsMenu is not None and self.menuItem is not None:
			try:
				self.toolsMenu.Remove(self.menuItem)
			except (RuntimeError, AttributeError):
				pass
		# If the window is still open when NVDA exits or the add-on is
		# disabled, close it so it is not left behind.
		if _dialog is not None:
			try:
				_dialog.Destroy()
			except RuntimeError:
				pass
			_dialog = None

	def onMenuItem(self, evt):
		self.showDialog()

	@script(
		description=_("Opens a searchable list of all NVDA keyboard commands"),
		category=_("NVDA Command Search"),
		gesture="kb:NVDA+control+alt+k",
	)
	def script_openCommandSearch(self, gesture):
		self.showDialog()

	def showDialog(self):
		global _dialog
		if _dialog is not None:
			try:
				_dialog.Raise()
				_dialog.SetFocus()
				return
			except RuntimeError:
				# The window was already destroyed; open a fresh one below.
				_dialog = None
		gui.mainFrame.prePopup()
		try:
			_dialog = CommandSearchDialog(gui.mainFrame)
			_dialog.Show()
		finally:
			gui.mainFrame.postPopup()
