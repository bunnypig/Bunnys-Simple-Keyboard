# Bunny's Simple Keyboard
*A virtual keyboard for Linux with Wayland support and extensive customization options.*


This is a fork of https://github.com/mdev588/vboard with Swedish SE layout and a couple of other changes like key modifiers. I've also added some kWin rules to make the keyboard always be above other apps and not accept focus.
This is for personal use and all credits goes to @mdev588 . I will not include other languages and only keep it for Swedish SE and only update it if anything breaks.

How to install:

1. Add the COPR repository
   
   dnf copr enable bunnypig/bunnys-simple-keyboard

3. Run install command
   
   dnf install bunnyskeyboard

## KDE Plasma window rules

Starting with version 1.4, the keyboard no longer edits KWin's configuration on startup. This avoids triggering Plasma 6.8's legacy rule migration, which can remove unrelated window rules. Your existing keyboard window rule will continue to work if it is still present.

If you do not already have a keyboard rule, download [bunnyskeyboard.kwinrule](./bunnyskeyboard.kwinrule), open **System Settings → Window Management → Window Rules**, select **Import**, choose the downloaded file and click **Apply**. The rule keeps the keyboard above other windows and prevents it from taking focus. You only need to import it once; do not replace an existing customized rule unless you want to reset it to these defaults.

The keyboard still requests these window properties through GTK. The optional KWin rule makes them explicit on KDE Plasma.
