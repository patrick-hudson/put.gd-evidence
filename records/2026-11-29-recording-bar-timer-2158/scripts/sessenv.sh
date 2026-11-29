# source me: imports the desktop session's environment from its shell process
for n in plasmashell gnome-shell cinnamon; do PID=$(pgrep -u "$(id -u)" -x $n | head -1); [ -n "$PID" ] && break; done
while IFS= read -r line; do case "$line" in WAYLAND_DISPLAY=*|XDG_RUNTIME_DIR=*|DBUS_SESSION_BUS_ADDRESS=*|DISPLAY=*|XDG_SESSION_TYPE=*|XDG_CURRENT_DESKTOP=*|XAUTHORITY=*|XDG_SESSION_ID=*) export "$line";; esac; done < <(tr '\0' '\n' < /proc/$PID/environ)
