#!/usr/bin/env python3

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("WebKit", "6.0")
from gi.repository import Gtk, WebKit

def on_activate(app):
    win = Gtk.ApplicationWindow(title='Python WebKit GTK', application=app)
    win.set_default_size(800, 600)
    webview = WebKit.WebView()
    win.set_child(webview)
    webview.load_uri("https://www.google.com")
    win.present()

app = Gtk.Application(application_id='io.github.starnight.pywebkitgtk-example')
app.connect('activate', on_activate)
app.run(None)
