# Simple Python WebKit GTK example

## Usage

You can use it directly, or with flatpak

### Directly

#### Prepare

Please make sure the system has installed [pygobject](https://pygobject.gnome.org/) and [WebKit GTK](https://webkitgtk.org/reference/webkitgtk-web-process-extension/stable/index.html).

For example: `pacman -S python-gobject webkitgtk-6.0`

#### Use

```shell
./src/main.py
```

### Flatpak

#### Prepare

Build and install the flatpak app:
```shell
flatpak-builder --force-clean --install --user build build-aux/flatpak/io.github.starnight.pywebkitgtk-example.yaml
```

#### Use

```shell
flatpak run io.github.starnight.pywebkitgtk-example
```

## Reference

* [GTK and Python](https://www.gtk.org/docs/language-bindings/python)
* GNOME Python API - [WebKit](https://api.pygobject.gnome.org/WebKit-6.0/index.html)
