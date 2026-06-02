#!/usr/bin/env python3
import os
import shutil
import subprocess
import sys

# Define target paths
THEME_NAME = "Aether-Modern-Dark"
SRC_THEME_DIR = os.path.expanduser("~/.themes/Lavanda-Sea-Dark")
DST_THEME_DIR = os.path.expanduser(f"~/.local/share/themes/{THEME_NAME}")
SHELL_DIR = os.path.join(DST_THEME_DIR, "gnome-shell")
CSS_FILE = os.path.join(SHELL_DIR, "gnome-shell.css")

print("=== Starting Aether Modern Dark Theme Installation ===")

# 1. Verify source theme exists
if not os.path.exists(SRC_THEME_DIR):
    print(f"[-] Error: Source GTK theme not found at {SRC_THEME_DIR}")
    print("[*] Creating directories anyway, falling back to a clean shell-only theme.")
else:
    print(f"[+] Found source GTK theme at {SRC_THEME_DIR}")

# 2. Setup theme directory structure
print("[*] Initializing target theme directories...")
os.makedirs(DST_THEME_DIR, exist_ok=True)
os.makedirs(SHELL_DIR, exist_ok=True)

# 3. Copy GTK baseline directories from Lavanda-Sea-Dark
if os.path.exists(SRC_THEME_DIR):
    for sub in ["gtk-3.0", "gtk-4.0", "assets", "metacity-1", "xfwm4"]:
        src_sub = os.path.join(SRC_THEME_DIR, sub)
        dst_sub = os.path.join(DST_THEME_DIR, sub)
        if os.path.exists(src_sub):
            print(f"[+] Copying {sub} components...")
            if os.path.exists(dst_sub):
                if os.path.islink(dst_sub):
                    os.unlink(dst_sub)
                elif os.path.isdir(dst_sub):
                    shutil.rmtree(dst_sub)
                else:
                    os.remove(dst_sub)
            shutil.copytree(src_sub, dst_sub)

    # Append Aether GTK Glassmorphic Overrides
    print("[*] Applying Aether GTK 3/4 glassmorphic translucency overrides...")
    gtk_glass_css = """
/* --- AETHER GLASSMORPHIC COLOR TOKENS --- */
@define-color window_bg_color rgba(18, 18, 24, 0.44);
@define-color window_fg_color #e5e9f0;
@define-color view_bg_color rgba(14, 14, 20, 0.44);
@define-color view_fg_color #e5e9f0;
@define-color sidebar_bg_color rgba(10, 10, 15, 0.28);
@define-color sidebar_fg_color #e5e9f0;
@define-color headerbar_bg_color rgba(18, 18, 24, 0.44);
@define-color headerbar_fg_color #e5e9f0;
@define-color card_bg_color rgba(255, 255, 255, 0.05);
@define-color popover_bg_color rgba(20, 20, 26, 0.85);
@define-color popover_fg_color #e5e9f0;

/* --- AETHER GLASSMORPHIC OVERRIDES (HIGH BLUR & TRANSLUCENCY) --- */
window,
window.background,
dialog,
.background,
preferences-window,
.nautilus-window,
.nautilus-window .sidebar,
.nautilus-window notebook,
.nautilus-window .view,
.nautilus-window grid,
.nautilus-window paned,
.navigation-sidebar,
headerbar,
.header-bar,
.titlebar,
stack,
.stack,
.view,
viewport {
    background-color: rgba(14, 14, 20, 0.44) !important;
}

.sidebar,
.navigation-sidebar,
list,
row {
    background-color: rgba(10, 10, 15, 0.28) !important;
}

window {
    border: 1.2px solid rgba(255, 255, 255, 0.16) !important;
    border-radius: 14px !important;
    box-shadow: 0 12px 40px rgba(0, 0, 0, 0.45) !important;
}

.nautilus-window {
    border-radius: 14px !important;
}

headerbar {
    border-bottom: 1px solid rgba(255, 255, 255, 0.08) !important;
}
"""
    for file_path in [
        os.path.join(DST_THEME_DIR, "gtk-3.0", "gtk.css"),
        os.path.join(DST_THEME_DIR, "gtk-4.0", "gtk.css"),
        os.path.join(DST_THEME_DIR, "gtk-4.0", "gtk-dark.css")
    ]:
        if os.path.exists(file_path):
            with open(file_path, "a") as f:
                f.write(gtk_glass_css)
            print(f"[+] Appended glassmorphic styles to {os.path.basename(file_path)}")

# 4. Generate the premium floatable pill gnome-shell.css overrides
print("[*] Generating custom floatable pill gnome-shell.css...")

custom_css = """/* Custom GNOME Shell Floating Theme Overrides */

/* 1. Panel & PanelBox - Floatable Pill Layout (Thinner & Floats Higher) */
#panelBox {
    padding-top: 3px !important;
    padding-left: 4px !important;
    padding-right: 4px !important;
}

#panel {
    background-color: rgba(18, 18, 24, 0.93) !important; /* Less transparent, elegant dark glass */
    background-gradient-direction: none !important;
    border-radius: 99px !important;
    border: 1.5px solid rgba(255, 255, 255, 0.62) !important; /* Visible, sharp white line border exactly like the screenshot */
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.25) !important;
    height: 31px !important;
    padding: 0 10px !important;
    font-weight: 500 !important;
    transition: all 0.25s ease !important;
}

/* Hide the legacy black panel corners completely */
.panel-corner {
    -panel-corner-radius: 0px !important;
    -panel-corner-background-color: transparent !important;
    -panel-corner-border-color: transparent !important;
}

/* 2. Panel Buttons & Hover states (Sleek sizing) */
.panel-button {
    border-radius: 99px !important;
    padding: 0 10px !important;
    margin: 1px 1px !important;
    font-size: 12px !important;
    color: #e5e9f0 !important;
    font-weight: 600 !important;
    transition: all 0.2s ease !important;
}

.panel-button:hover {
    background-color: rgba(255, 255, 255, 0.08) !important;
    color: #ffffff !important;
}

.panel-button:active, .panel-button:checked {
    background-color: rgba(255, 255, 255, 0.14) !important;
    box-shadow: none !important;
}

/* 3. System Status indicators / Quick Settings capsule */
#panel .quick-settings {
    border-radius: 99px !important;
    padding: 0 8px !important;
}

/* 4. Active indicators (e.g. orange record indicator or active capsules) */
.screencast-indicator, .screen-recording-indicator {
    color: #ff9f43 !important;
}

/* 5. Custom styling for Quick Settings menu / popovers (Glassmorphism & High Blur) */
.popup-menu-boxpointer {
    -arrow-border-radius: 18px !important;
    -arrow-background-color: rgba(16, 16, 22, 0.90) !important; /* Rich, low-transparency dark glass */
    -arrow-border-color: rgba(255, 255, 255, 0.12) !important;
    -arrow-border-width: 1px !important;
    -arrow-shadow: 0 10px 32px rgba(0, 0, 0, 0.4) !important;
}

.popup-menu-content {
    border-radius: 18px !important;
    padding: 10px !important;
    background-color: transparent !important;
}

/* Style tiles in quick settings */
.quick-settings-tile {
    border-radius: 12px !important;
    background-color: rgba(255, 255, 255, 0.04) !important;
    border: 1px solid rgba(255, 255, 255, 0.04) !important;
    transition: all 0.2s ease !important;
    color: #e5e9f0 !important;
    font-weight: 500 !important;
}

.quick-settings-tile:hover {
    background-color: rgba(255, 255, 255, 0.08) !important;
    border-color: rgba(255, 255, 255, 0.12) !important;
}

.quick-settings-tile:checked {
    background-color: #00d4ff !important; /* Glowing Neon Cyan Accent */
    color: #000000 !important; /* High contrast text on bright background */
    font-weight: 600 !important;
    border-color: rgba(255, 255, 255, 0.15) !important;
}

/* Quick Settings slider tracks and fills */
.slider {
    -slider-height: 4px !important;
    -slider-border-radius: 2px !important;
    height: 18px !important;
}

.slider-fill {
    background-color: #00d4ff !important;
    border-radius: 2px !important;
}

/* 6. Calendar, Date, Notifications */
.datemenu-calendar-column {
    border-radius: 12px !important;
    padding: 8px !important;
}

.calendar {
    margin: 6px !important;
}

.calendar-day-base {
    border-radius: 50px !important;
    transition: all 0.15s ease !important;
}

.calendar-day-base:hover {
    background-color: rgba(255, 255, 255, 0.08) !important;
}

.calendar-day-base:active {
    background-color: rgba(255, 255, 255, 0.15) !important;
}

.calendar-today {
    background-color: #00d4ff !important;
    color: #000000 !important;
    font-weight: bold !important;
}

/* 7. Workspace Indicators (GNOME 45+) */
.workspace-indicator {
    padding: 0 8px !important;
}

.workspace-indicator-dot {
    border-radius: 99px !important;
    min-height: 5px !important;
    min-width: 5px !important;
    margin: 0 3px !important;
    background-color: rgba(255, 255, 255, 0.3) !important;
    transition: all 0.2s cubic-bezier(0.16, 1, 0.3, 1) !important;
}

.workspace-indicator-dot:active {
    min-width: 14px !important;
    background-color: #ffffff !important;
}

.workspace-indicator-dot:checked {
    min-width: 16px !important;
    background-color: #00d4ff !important;
}

/* 8. Notifications */
.message-list-section {
    padding: 4px !important;
}

.message {
    border-radius: 12px !important;
    background-color: rgba(255, 255, 255, 0.04) !important;
    border: 1px solid rgba(255, 255, 255, 0.05) !important;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15) !important;
    transition: all 0.2s ease !important;
}

.message:hover {
    background-color: rgba(255, 255, 255, 0.06) !important;
}
"""

with open(CSS_FILE, "w") as f:
    f.write(custom_css)

print(f"[+] Successfully wrote custom CSS to {CSS_FILE}")

# 5. Link GTK4 configuration for Libadwaita applications
print("[*] Linking GTK 4.0 configurations into ~/.config/gtk-4.0/...")
gtk4_config_dir = os.path.expanduser("~/.config/gtk-4.0")
gtk4_backup_dir = os.path.expanduser("~/.config/gtk-4.0.bak")

# Back up ~/.config/gtk-4.0 if not already backed up
if os.path.exists(gtk4_config_dir) and not os.path.exists(gtk4_backup_dir):
    if not os.path.islink(gtk4_config_dir):
        print("[+] Creating backup of existing GTK 4.0 configuration...")
        shutil.copytree(gtk4_config_dir, gtk4_backup_dir)

os.makedirs(gtk4_config_dir, exist_ok=True)

# Clean out existing active links inside gtk-4.0 folder
theme_gtk4_dir = os.path.join(DST_THEME_DIR, "gtk-4.0")
if os.path.exists(theme_gtk4_dir) and os.path.isdir(theme_gtk4_dir):
    for item in ["gtk.css", "gtk-dark.css", "assets"]:
        p = os.path.join(gtk4_config_dir, item)
        if os.path.exists(p) or os.path.islink(p):
            if os.path.islink(p):
                os.unlink(p)
            elif os.path.isdir(p):
                shutil.rmtree(p)
            else:
                os.remove(p)
                
    # Create new symlinks to matching assets
    try:
        for item in ["gtk.css", "gtk-dark.css", "assets"]:
            src = os.path.join(theme_gtk4_dir, item)
            dst = os.path.join(gtk4_config_dir, item)
            if os.path.exists(src):
                print(f"[+] Symlinking GTK4 asset '{item}'...")
                os.symlink(src, dst)
        print("[+] GTK 4.0 / Libadwaita symlinks created successfully.")
    except Exception as e:
        print(f"[-] Error creating GTK4 symlinks: {e}")
else:
    print("[-] Warning: GTK 4.0 assets not found in the custom theme folder.")

# 6. Apply themes via gsettings & dconf
print("[*] Applying themes to your desktop...")

try:
    # 6a. Set GTK theme
    subprocess.run(["gsettings", "set", "org.gnome.desktop.interface", "gtk-theme", THEME_NAME], check=True)
    print(f"[+] GTK theme set to '{THEME_NAME}'")
    
    # 6b. Set Shell theme
    # Using dconf directly is safer since user-theme schema might not always be compiled
    subprocess.run(["dconf", "write", "/org/gnome/shell/extensions/user-theme/name", f"'{THEME_NAME}'"], check=True)
    print(f"[+] Shell theme set to '{THEME_NAME}'")
    
    # 6c. Set color-scheme to dark mode
    subprocess.run(["gsettings", "set", "org.gnome.desktop.interface", "color-scheme", "prefer-dark"], check=True)
    print("[+] System color scheme set to dark preference.")

    # 6d. Configure Blur my Shell Applications & Panel/Popup Blur
    print("[*] Configuring Blur my Shell blur settings...")
    subprocess.run(["dconf", "write", "/org/gnome/shell/extensions/blur-my-shell/applications/blur", "true"], check=True)
    subprocess.run(["dconf", "write", "/org/gnome/shell/extensions/blur-my-shell/applications/sigma", "60"], check=True)
    subprocess.run(["dconf", "write", "/org/gnome/shell/extensions/blur-my-shell/applications/brightness", "0.85"], check=True)
    subprocess.run(["dconf", "write", "/org/gnome/shell/extensions/blur-my-shell/applications/enable-all", "true"], check=True)
    
    # Configure panel/popup blur strength
    subprocess.run(["dconf", "write", "/org/gnome/shell/extensions/blur-my-shell/panel/sigma", "65"], check=True)
    subprocess.run(["dconf", "write", "/org/gnome/shell/extensions/blur-my-shell/panel/brightness", "0.85"], check=True)
    print("[+] Enabled deep application and panel/popup blur in Blur my Shell (strength: 65, brightness: 0.85).")
    
    print("\n[✔] SUCCESS: Aether Modern Dark theme installed and applied successfully!")
    print("[!] NOTE: To see changes on Wayland, you may need to lock/unlock your screen or log out and log back in.")

except subprocess.CalledProcessError as e:
    print(f"[-] Error applying configuration settings: {e}")
    sys.exit(1)
