// #2408 lab probe: KWin fake input from stdin lines. m X Y | a V | s | w MS
#include <stdio.h>
#include <string.h>
#include <unistd.h>
#include <wayland-client.h>
#include "fake-input-client-protocol.h"
static struct org_kde_kwin_fake_input* fake;
static void global(void* d, struct wl_registry* r, uint32_t id, const char* i, uint32_t v) {
  if (!strcmp(i, org_kde_kwin_fake_input_interface.name)) fake = wl_registry_bind(r, id, &org_kde_kwin_fake_input_interface, v < 4 ? v : 4);
}
static void removed(void* d, struct wl_registry* r, uint32_t id) {}
int main(void) {
  struct wl_display* dpy = wl_display_connect(NULL);
  if (!dpy) { fprintf(stderr, "no display\n"); return 1; }
  struct wl_registry* reg = wl_display_get_registry(dpy);
  static const struct wl_registry_listener l = {global, removed};
  wl_registry_add_listener(reg, &l, NULL);
  wl_display_roundtrip(dpy);
  if (!fake) { fprintf(stderr, "no fake input\n"); return 2; }
  org_kde_kwin_fake_input_authenticate(fake, "p2408", "lab probe");
  wl_display_roundtrip(dpy);
  char line[128];
  while (fgets(line, sizeof line, stdin)) {
    double a, b;
    if (sscanf(line, "m %lf %lf", &a, &b) == 2) org_kde_kwin_fake_input_pointer_motion_absolute(fake, wl_fixed_from_double(a), wl_fixed_from_double(b));
    else if (sscanf(line, "a %lf", &a) == 1) org_kde_kwin_fake_input_axis(fake, WL_POINTER_AXIS_VERTICAL_SCROLL, wl_fixed_from_double(a));
    else if (line[0] == 's') org_kde_kwin_fake_input_axis(fake, WL_POINTER_AXIS_VERTICAL_SCROLL, 0);
    else if (sscanf(line, "w %lf", &a) == 1) usleep((useconds_t)(a * 1000));
    if (wl_display_roundtrip(dpy) < 0) { fprintf(stderr, "roundtrip failed\n"); return 3; }
    printf("ok\n"); fflush(stdout);
  }
  return 0;
}
