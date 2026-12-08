# One-shot, owned-browser-only window geometry adjustment via KWin.
import os,sys,json,subprocess,pathlib
import dbus,dbus.service,dbus.mainloop.glib,dbus.bus
from gi.repository import GLib
from driver import shell_env,check_lock
check_lock()
os.environ.update(shell_env())
x,y,w,h=map(int,sys.argv[1:5])
title=sys.argv[5]
bus=dbus.bus.BusConnection(dbus.bus.BUS_SESSION,mainloop=dbus.mainloop.glib.DBusGMainLoop())
name='org.putgd.StaticPanes.p'+str(os.getpid()); bn=dbus.service.BusName(name,bus)
loop=GLib.MainLoop(); result={}
class Receiver(dbus.service.Object):
    @dbus.service.method('org.putgd.StaticPanes',in_signature='s')
    def Report(self,s):
        result.update(json.loads(str(s)));loop.quit()
receiver=Receiver(bus,'/geometry')
path=pathlib.Path(__file__).resolve().parent/'position-browser-one-shot.js'
script=f'const TITLE={json.dumps(title)}, RECEIVER={json.dumps(name)};\n'+'''
const w = workspace.activeWindow;
const rect = g => [g.x,g.y,g.width,g.height];
const result = {caption: w ? w.caption : "", cls: w ? String(w.resourceClass) : ""};
if (w && w.caption.includes(TITLE) && String(w.resourceClass).toLowerCase().includes("firefox")) {
  result.before = rect(w.frameGeometry);
  w.frameGeometry = {x: '''+str(x)+''', y: '''+str(y)+''', width: '''+str(w)+''', height: '''+str(h)+'''};
  result.after=rect(w.frameGeometry);
}
callDBus(RECEIVER,"/geometry","org.putgd.StaticPanes","Report",JSON.stringify(result));
'''
path.write_text(script)
plugin='static-panes-position-'+str(os.getpid()); scripting=dbus.Interface(bus.get_object('org.kde.KWin','/Scripting'),'org.kde.kwin.Scripting')
try:
    i=int(scripting.loadScript(str(path),plugin,signature='ss'))
    dbus.Interface(bus.get_object('org.kde.KWin','/Scripting/Script%d'%i),'org.kde.kwin.Script').run()
    GLib.timeout_add(3000,loop.quit); loop.run()
finally:
    scripting.unloadScript(plugin);path.unlink()
print(json.dumps(result))
if 'after' not in result: raise SystemExit('active owned Firefox not matched')
