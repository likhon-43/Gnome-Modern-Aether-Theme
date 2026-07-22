# Aether Modern Dark 🌌

A premium, glassmorphic GNOME desktop theme featuring a floating pill-shaped topbar, custom Libadwaita window blurring (for Nautilus, Settings, and more), and luminous electric cyan accents.

Designed for modern Linux setups looking for a state-of-the-art, future-proof desktop aesthetic.

---

## Screenshots 🖼️

<p align="center">
  <img src="screenshots/desktop-topbar.png" alt="Aether Modern Dark - floating pill topbar" width="90%">
</p>

<p align="center">
  <img src="screenshots/nautilus-blur.png" alt="Aether Modern Dark - Nautilus glassmorphic blur" width="90%">
</p>

---

## Features 🚀

- **Floating Pill Panel**: A highly rounded, compact (`31px` height) topbar detached from the screen edges (`3px` top, `4px` side margins) with a crisp glowing line border.
- **Glassmorphic popups (Frosted Glass)**: Top bar menus (Quick Settings, Clock/Calendar, and Notifications) are styled with high-density, low-transparency panels (`0.90` opacity) that render as rich, solid frosted glass.
- **Translucent GTK 3/4 Windows**: Complete translucency overrides (`rgba(14, 14, 20, 0.44)`) for window backgrounds, sidebars, headers, and views.
- **Libadwaita Color Token Redefinitions**: Custom redefinitions for core GTK color tokens (`@window_bg_color`, `@view_bg_color`, `@sidebar_bg_color`, etc.) to force Nautilus and system settings apps to render with absolute transparency and background blur.
- **Deep Compositor Blur**: Automated configurations inside **Blur my Shell** to set application window blur to a deep `sigma: 60` and the top bar popup blur to `sigma: 65`.
- **Electric Cyan Accents**: High-contrast, glowing neon cyan (`#00d4ff`) accents across slider fills, checked system tiles, calendar markers, and active workspace dots.

---

## Prerequisites 🛠️

To unlock the full potential of Aether's floating panel and application window blur, ensure you have the following **GNOME Shell Extensions** enabled:

1. **[User Themes](https://extensions.gnome.org/extension/19/user-themes/)** (Required to apply the custom shell panel theme).
2. **[Blur my Shell](https://extensions.gnome.org/extension/3193/blur-my-shell/)** (Required to render the background blur under the top panel and application windows).

---

## Installation 📦

### 1. Extract the Theme Directory
Copy the compressed theme archive `Aether-Modern-Dark.tar.xz` to your local themes folder and extract it:
```bash
# Create local themes folder if not exists
mkdir -p ~/.local/share/themes

# Extract the theme
tar -xJf Aether-Modern-Dark.tar.xz -C ~/.local/share/themes/
```

### 2. Activate GTK and Shell Themes
Apply the configurations using `gsettings` and `dconf`:
```bash
# Apply GTK Theme
gsettings set org.gnome.desktop.interface gtk-theme 'Aether-Modern-Dark'

# Apply Shell Theme
dconf write /org/gnome/shell/extensions/user-theme/name "'Aether-Modern-Dark'"

# Set Dark Mode preference
gsettings set org.gnome.desktop.interface color-scheme 'prefer-dark'
```

### 3. Enable Libadwaita / GTK4 Blurry Windows (Nautilus)
Symlink the theme assets into your local GTK4 configuration folder:
```bash
# Create config directory if not exists
mkdir -p ~/.config/gtk-4.0

# Create symlinks
ln -sf ~/.local/share/themes/Aether-Modern-Dark/gtk-4.0/gtk.css ~/.config/gtk-4.0/gtk.css
ln -sf ~/.local/share/themes/Aether-Modern-Dark/gtk-4.0/gtk-dark.css ~/.config/gtk-4.0/gtk-dark.css
ln -sf ~/.local/share/themes/Aether-Modern-Dark/gtk-4.0/assets ~/.config/gtk-4.0/assets
```
*Note: Run `nautilus -q` in your terminal to force-restart your Files app and load the new glassmorphic styles!*

---

## Dynamic snappings (Optional) 🔄

If you prefer the panel to float normally but snap to a flat, full-width panel when a window is maximized, install the **[Dynamic Panel](https://extensions.gnome.org/extension/6314/dynamic-panel/)** (or **[Dynamic Panel Transparency](https://extensions.gnome.org/extension/1011/dynamic-panel-transparency/)**) extension from GNOME Extensions. They work perfectly alongside Aether's CSS sheets.

---

## Contributing 🤝

Contributions are welcome! If you have styling refinements or compatibility updates for newer GNOME releases, feel free to open a Pull Request or file an Issue.

## License 📄

This project is licensed under the GPL-3.0 License. Inherited and modified components from vinceliuice's `Lavanda-Sea-Dark`.
