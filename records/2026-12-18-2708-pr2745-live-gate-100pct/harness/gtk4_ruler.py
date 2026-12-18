#!/usr/bin/env python3
"""GTK4 scrollable barcode ruler window (#2698), REBUILT for the #2708 gate on 2026-12-18.

Lines up to do_activate are the original (recovered from a session transcript); main() is new.
Row r: 40 px, bits "10"+11-bit r+"01" in 8 px cells at x = 8 + 8j, y = 40r + 6 .. 40r + 34 (score_ruler.py)."""
import argparse, json, sys, time
import gi
gi.require_version("Gtk", "4.0")
from gi.repository import Gtk, Gdk, Graphene


class Gtk4RulerApp(Gtk.Application):
    def __init__(self, rows, seed, tail, width, height, log_path):
        super().__init__(application_id="org.putgd.test.gtk4ruler")
        self.rows = rows
        self.seed = seed
        self.tail = tail
        self.win_w = width
        self.win_h = height
        self.log_fp = open(log_path, "w")

    def _log(self, event, **kw):
        m = time.monotonic() * 1000.0
        self.log_fp.write(json.dumps({"event": event, "mono_ms": round(m, 3), "t_mod": int(m) % 1000000, **kw}) + "\n")
        self.log_fp.flush()

    def do_activate(self):
        win = Gtk.ApplicationWindow(application=self, title="2698-gtk4-ruler")
        win.set_default_size(self.win_w, self.win_h)
        sw = Gtk.ScrolledWindow()
        sw.set_policy(Gtk.PolicyType.NEVER, Gtk.PolicyType.EXTERNAL)
        da = Gtk.DrawingArea()
        da.set_content_width(self.win_w)
        da.set_content_height(self.rows * 40 + self.tail)

        def draw_cb(area, cr, w, h):
            cr.set_source_rgb(0.13, 0.14, 0.19)
            cr.paint()
            cr.select_font_face("Monospace", 0, 0)
            cr.set_font_size(14)
            for row in range(self.rows):
                y = row * 40
                if row % 2:
                    cr.set_source_rgb(0.19, 0.20, 0.27)
                    cr.rectangle(0, y, w, 40)
                    cr.fill()
                bits = "10" + format(row, "011b") + "01"
                for j, b in enumerate(bits):
                    if b == "1":
                        cr.set_source_rgb(1.0, 1.0, 1.0)
                    else:
                        cr.set_source_rgb(0.0, 0.0, 0.0)
                    cr.rectangle(8 + j * 8, y + 6, 8, 28)
                    cr.fill()
                k = ((row + self.seed) * 2654435761) & 0xFFFFFFFF
                for t in range(6):
                    cr.set_source_rgb(((k >> (t * 4)) & 255) / 255.0,
                                      ((k >> (t * 3 + 5)) & 255) / 255.0,
                                      ((row * 37 + t * 53) & 255) / 255.0)
                    cr.rectangle(145 + t * 18, y + 8, 12, 24)
                    cr.fill()
                cr.set_source_rgb(0.92, 0.94, 0.98)
                cr.move_to(270, y + 26)
                tag = " END" if row == self.rows - 1 else ""
                cr.show_text(f"GTK4 ROW {row:04d}  hash={k:08x}  seed={self.seed}{tag}")
            if self.tail > 0:
                cr.set_source_rgb(0.957, 0.722, 0.196)
                cr.rectangle(0, self.rows * 40, w, self.tail)
                cr.fill()

        da.set_draw_func(draw_cb)
        sw.set_child(da)
        vadj = sw.get_vadjustment()
        vadj.connect("value-changed", lambda a: self._log("scroll", y=round(a.get_value(), 2), max=round(a.get_upper() - a.get_page_size(), 2)))
        win.set_child(sw)
        win.present()
        self._log("ready", rows=self.rows, seed=self.seed, tail=self.tail, w=self.win_w, h=self.win_h)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--rows", type=int, default=80)
    p.add_argument("--seed", type=int, default=2708)
    p.add_argument("--tail", type=int, default=0)
    p.add_argument("--size", default="1920,1080")
    p.add_argument("--log", default="/tmp/gtk4_ruler.jsonl")
    a = p.parse_args()
    w, h = (int(v) for v in a.size.split(","))
    app = Gtk4RulerApp(a.rows, a.seed, a.tail, w, h, a.log)
    return app.run([sys.argv[0]])


if __name__ == "__main__":
    sys.exit(main())
