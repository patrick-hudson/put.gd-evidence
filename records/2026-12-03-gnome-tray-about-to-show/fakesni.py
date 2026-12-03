"""Minimal StatusNotifierItem + dbusmenu that replays put.gd's GNOME tray sequence.
argv: MODE where MODE in {opchange, quiet}: opchange = AboutToShow finds a change (signals + true), like the guest."""
import sys
from gi.repository import Gio, GLib
MODE = sys.argv[1]
SNI = """<node><interface name="org.kde.StatusNotifierItem">
<property name="Category" type="s" access="read"/><property name="Id" type="s" access="read"/>
<property name="Title" type="s" access="read"/><property name="Status" type="s" access="read"/>
<property name="IconName" type="s" access="read"/><property name="Menu" type="o" access="read"/>
<property name="ItemIsMenu" type="b" access="read"/>
<method name="Activate"><arg type="i" direction="in"/><arg type="i" direction="in"/></method>
<method name="ContextMenu"><arg type="i" direction="in"/><arg type="i" direction="in"/></method>
</interface></node>"""
MENU = """<node><interface name="com.canonical.dbusmenu">
<property name="Version" type="u" access="read"/><property name="Status" type="s" access="read"/>
<method name="GetLayout"><arg type="i" direction="in"/><arg type="i" direction="in"/><arg type="as" direction="in"/><arg type="u" direction="out"/><arg type="(ia{sv}av)" direction="out"/></method>
<method name="GetGroupProperties"><arg type="ai" direction="in"/><arg type="as" direction="in"/><arg type="a(ia{sv})" direction="out"/></method>
<method name="GetProperty"><arg type="i" direction="in"/><arg type="s" direction="in"/><arg type="v" direction="out"/></method>
<method name="Event"><arg type="i" direction="in"/><arg type="s" direction="in"/><arg type="v" direction="in"/><arg type="u" direction="in"/></method>
<method name="EventGroup"><arg type="a(isvu)" direction="in"/><arg type="ai" direction="out"/></method>
<method name="AboutToShow"><arg type="i" direction="in"/><arg type="b" direction="out"/></method>
<method name="AboutToShowGroup"><arg type="ai" direction="in"/><arg type="ai" direction="out"/><arg type="ai" direction="out"/></method>
<signal name="ItemsPropertiesUpdated"><arg type="a(ia{sv})"/><arg type="a(ias)"/></signal>
<signal name="LayoutUpdated"><arg type="u"/><arg type="i"/></signal>
</interface></node>"""
state = {'stage': 0, 'rev': 1, 'pending': False}
CHILDREN = {0: [1, 2, 3, 4], 4: [5]}
def props(i):
    s = state['stage']
    if i == 0: return {'children-display': GLib.Variant('s', 'submenu')}
    if i == 1: return {'label': GLib.Variant('s', 'Row one' + (' (hotkey)' if s >= 2 else ''))}
    if i == 2: return {'label': GLib.Variant('s', 'Row two')}
    if i == 3: return {'label': GLib.Variant('s', 'CONDITIONAL ROW'), 'visible': GLib.Variant('b', s >= 1)}
    if i == 4: return {'children-display': GLib.Variant('s', 'submenu'), 'label': GLib.Variant('s', 'Output: ' + ('mixed' if s >= 1 else 'Local only'))}
    if i == 5: return {'label': GLib.Variant('s', 'detail ' + str(s)), 'enabled': GLib.Variant('b', False)}
def layout(i, names):
    p = {k: v for k, v in props(i).items() if not names or k in names}
    return (i, p, [GLib.Variant('(ia{sv}av)', layout(c, names)) for c in CHILDREN.get(i, [])])
def log(*a): print('%.3f' % (GLib.get_monotonic_time() / 1e6), *a, flush=True)
bus = Gio.bus_get_sync(Gio.BusType.SESSION)
def emit_change(before_stage, layout_signal=True):
    old = {i: props_at(i, before_stage) for i in range(1, 6)}
    changed = [(i, props(i)) for i in range(1, 6) if props(i) != old[i]]
    state['rev'] += 1
    bus.emit_signal(None, '/Menu', 'com.canonical.dbusmenu', 'ItemsPropertiesUpdated', GLib.Variant('(a(ia{sv})a(ias))', (changed, [])))
    if layout_signal: bus.emit_signal(None, '/Menu', 'com.canonical.dbusmenu', 'LayoutUpdated', GLib.Variant('(ui)', (state['rev'], 0)))
    log('signals for', [c[0] for c in changed])
def props_at(i, stage):
    keep = state['stage']; state['stage'] = stage
    try: return props(i)
    finally: state['stage'] = keep
def on_menu(conn, sender, path, iface, method, params, inv):
    a = params.unpack()
    log('call', method, a if method != 'GetGroupProperties' else len(a[0]))
    if method == 'GetLayout':
        inv.return_value(GLib.Variant('(u(ia{sv}av))', (state['rev'], layout(a[0], a[2]))))
    elif method == 'GetGroupProperties':
        ids = a[0] or list(range(0, 6))
        inv.return_value(GLib.Variant('(a(ia{sv}))', ([(i, props(i)) for i in ids if 0 <= i <= 5],)))
    elif method == 'GetProperty':
        inv.return_value(GLib.Variant('(v)', (props(a[0]).get(a[1], GLib.Variant('s', '')),)))
    elif method == 'Event': inv.return_value(None)
    elif method == 'EventGroup': inv.return_value(GLib.Variant('(ai)', ([],)))
    elif method == 'AboutToShowGroup': inv.return_value(GLib.Variant('(aiai)', ([], [])))
    elif method == 'AboutToShow':
        changed = False
        if a[0] == 0 and state['pending']:
            state['pending'] = False; before = state['stage']; state['stage'] = 2; emit_change(before, MODE != 'fixed'); changed = True
        inv.return_value(GLib.Variant('(b)', (changed,)))
def on_menu_prop(conn, sender, path, iface, name):
    return GLib.Variant('u', 3) if name == 'Version' else GLib.Variant('s', 'normal')
def on_sni_prop(conn, sender, path, iface, name):
    return {'Category': GLib.Variant('s', 'ApplicationStatus'), 'Id': GLib.Variant('s', 'gtfake'), 'Title': GLib.Variant('s', 'gtfake'),
            'Status': GLib.Variant('s', 'Active'), 'IconName': GLib.Variant('s', 'dialog-warning'), 'Menu': GLib.Variant('o', '/Menu'),
            'ItemIsMenu': GLib.Variant('b', True)}[name]
def on_sni(conn, sender, path, iface, method, params, inv): inv.return_value(None)
bus.register_object('/StatusNotifierItem', Gio.DBusNodeInfo.new_for_xml(SNI).interfaces[0], on_sni, on_sni_prop, None)
bus.register_object('/Menu', Gio.DBusNodeInfo.new_for_xml(MENU).interfaces[0], on_menu, on_menu_prop, None)
name = 'org.kde.StatusNotifierItem.gtfake_%d' % __import__('os').getpid()
Gio.bus_own_name_on_connection(bus, name, 0, None, None)
def register():
    bus.call_sync('org.kde.StatusNotifierWatcher', '/StatusNotifierWatcher', 'org.kde.StatusNotifierWatcher', 'RegisterStatusNotifierItem',
                  GLib.Variant('(s)', (name,)), None, 0, 2000, None); log('registered', name); return False
def stage1():
    before = state['stage']; state['stage'] = 1; emit_change(before)
    if MODE in ('opchange', 'fixed'): state['pending'] = True
    return False
GLib.timeout_add(500, register)
GLib.timeout_add(4000, stage1)
GLib.MainLoop().run()
