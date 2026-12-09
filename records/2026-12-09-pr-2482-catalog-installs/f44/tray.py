import dbus,json,os,subprocess,time
uuid='appindicatorsupport@rgcjonas.gmail.com'
plain=dict(os.environ,LC_ALL='C')  # gnome-extensions translates its Enabled/State labels
subprocess.run(['gnome-extensions','enable',uuid],check=True,capture_output=True)
bus=dbus.SessionBus()
deadline=time.monotonic()+3.0
while True:
 registered=False
 try:
  watcher=bus.get_object('org.kde.StatusNotifierWatcher','/StatusNotifierWatcher')
  registered=bool(dbus.Interface(watcher,'org.freedesktop.DBus.Properties').Get(
   'org.kde.StatusNotifierWatcher','IsStatusNotifierHostRegistered'))
 except dbus.DBusException:pass
 shell=bool(bus.name_has_owner('org.gnome.Shell'))
 info=subprocess.run(['gnome-extensions','info',uuid],capture_output=True,text=True,env=plain)
 fields=dict(line.strip().partition(': ')[::2] for line in info.stdout.splitlines() if ': ' in line)
 installed,enabled,state=shell and info.returncode==0,fields.get('Enabled')=='Yes',fields.get('State')
 ready=registered and enabled and state=='ACTIVE'
 if ready or time.monotonic()>=deadline:break
 time.sleep(.25)
# put.gd's own extension: the version GNOME Shell runs and the version installed on disk differ
# after a package upgrade until the user logs out and in (#2317).
# Best effort: nothing here may change the tray result above.
putgd=None
try:
 ext=subprocess.run(['gnome-extensions','info','putgd@put.gd'],capture_output=True,text=True,env=plain,timeout=3)
 ext={k:v for k,v in (line.strip().partition(': ')[::2] for line in ext.stdout.splitlines() if ': ' in line)} if ext.returncode==0 else {}
 if ext:
  disk=None
  try:
   with open(os.path.join(ext['Path'],'metadata.json')) as stream:meta=json.load(stream)
   version=meta.get('version') if isinstance(meta,dict) else None
   disk=None if version is None else str(version)
  except (KeyError,OSError,ValueError):pass
  putgd=dict(loaded=ext.get('Version') or None,installed=disk,state=ext.get('State'),path=ext.get('Path'))
except Exception:putgd=None
print(json.dumps(dict(extension=uuid,shell=shell,installed=installed,enabled=enabled,state=state,hostRegistered=registered,
 info=[line.strip() for line in info.stdout.splitlines() if line.strip()],putgd=putgd)))
raise SystemExit(0 if ready else 1)
