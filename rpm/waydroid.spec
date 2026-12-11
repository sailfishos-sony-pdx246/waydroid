Name:           waydroid
Version:        1.6.3
Release:        21
Summary:        Container-based approach to boot a full Android system
License:        GPLv3
URL:            https://waydro.id/
BuildArch:      noarch
Source0:        %{name}-%{version}.tar.gz
Patch0:         0001-Remove-apparmor-reference-in-config_3.patch
# Upstream after 1.6.3: e7d73e7 (Halium 15+ detection), 5f19fe9 (post-stop hook)
Patch1:         0002-initializer-Add-alternate-version-detection-logic-fo.patch
Patch2:         0003-lxc-Fix-post-stop-hook-erroring-on-every-container-s.patch
# Sailfish OS: per-app launchers call waydroid-runner, none without it
# (replaces 0001-disable-user-manager.patch)
Patch3:         0004-user_manager-Launch-Android-apps-through-waydroid-ru.patch
# Safety on libhybris hosts: never pick the host's own binder nodes
Patch4:         0005-drivers-Use-the-first-existing-binder-node-not-the-l.patch
# Android 15+ vendors: bind a host-prepared vendor view if mounted
Patch5:         0006-lxc-Bind-a-host-prepared-vendor-view-if-one-is-mount.patch
# Sailfish OS: no host NFC features in the container (nfcd owns the controller)
Patch6:         0007-lxc-Do-not-pass-the-host-s-NFC-features-on-Sailfish-.patch
# Apps open in the full UI while it is shown (waydroid-runner's window)
Patch7:         0008-app_manager-Keep-the-full-UI-when-it-is-shown.patch
# Sailfish OS: notification icons; a tap shows waydroid-runner's window
Patch8:         0009-notification_manager-App-icon-and-tap-on-Sailfish-OS.patch
# App launches wait for Android's unlocked user (a launch during boot was lost)
Patch9:         0010-app_manager-Wait-for-Android-s-unlocked-user-before-.patch
# Sailfish OS: no Android System notifications (virtual devices, every boot)
Patch10:        0011-notification_manager-Do-not-forward-Android-System-s.patch
# Android's time zone follows the host's (it stayed GMT)
Patch11:        0012-time_zone_manager-Keep-Android-s-time-zone-at-the-ho.patch
# Sailfish OS: Android's 12/24-hour clock follows the host's setting
Patch12:        0013-time_zone_manager-Follow-Sailfish-OS-s-24-hour-clock.patch
# The 2026-09-27 vendor image's composer start race (upstream 4aee4c8d95)
Patch13:        0014-images-Fix-the-composer-start-race-of-the-2026-09-27.patch
# 0013's binder call from a thread of its own crashed the session at times
Patch14:        0015-time_zone_manager-Make-the-binder-call-from-the-main.patch
# init on an empty pre-installed images folder: no crash (upstream 2e0d6ab144)
Patch15:        0016-initializer-do-not-abort-when-a-preinstalled-image-d.patch
# Sailfish OS: Remove over D-Bus undoes init (the Waydroid app's "Remove
# Android"); the packages are part of the image
Patch16:        0017-initializer-Remove-Android-over-D-Bus-on-Sailfish-OS.patch
# A stalled or dropped image download resumes (HTTP Range) instead of hanging
Patch17:        0018-http-Resume-a-stalled-or-dropped-download.patch
# Sailfish OS: GetGoogleServicesId over D-Bus reads the ID that Google Play's
# registration asks for (the Waydroid app's settings), from the caller's data
Patch18:        0019-container_manager-Google-Play-s-device-ID-over-D-Bus.patch
# Sailfish OS: Android's storage in ~/android_storage, where Sailfish OS looks
# for Android's files (Gallery, the file index, sandboxed apps); with
# waydroid-android-storage@.service
Patch19:        0020-android_storage-Android-s-storage-in-android_storage.patch
# Sailfish OS: ScanMedia over D-Bus has Android scan its storage if it changed
# (the Waydroid app asks whenever it comes to the front)
Patch20:        0021-container_manager-ScanMedia-a-media-scan-of-Android-.patch
# Sailfish OS: the Google apps image's Messages, Contacts and Phone stay out of
# the app grid, next to Sailfish OS's own (from the Nothing Phone (3a) port)
Patch21:        0022-user_manager-Hide-the-GAPPS-image-s-phone-apps-too.patch
# Sailfish OS: Lipstick reads a notification's image-data as BGRA, not RGBA:
# red and blue are swapped for it (from the Nothing Phone (3a) port)
Patch22:        0023-notification_manager-Image-data-in-Lipstick-s-byte-o.patch
# Android's notifications are closed in Sailfish OS when Android stops, so a
# restarted Android does not show them twice (from the Nothing Phone (3a) port)
Patch23:        0024-notification_manager-Close-Android-s-notifications-w.patch
# Sailfish OS: the distribution's own builds of Android parts in
# /usr/share/waydroid-extra/overlay, mounted only for the images that
# overlay.cfg names (based on the Nothing Phone (3a) port's 0025)
Patch24:        0025-images-Mount-the-distribution-s-overlay-of-Android-p.patch
# Sailfish OS's home screen matches launchers with X-apkd-packageName with the
# compositor's window of that package (per-app windows) and raises it; without
# one the launcher calls the Waydroid app as before (from the Nothing Phone (3a)
# port)
Patch25:        0026-user_manager-Mark-the-launchers-as-Android-apps-for-.patch
# Sailfish OS: Android is never frozen (persist.waydroid.suspend defaults to
# false), as with App Support: with a window per app, Android would otherwise
# ask for a freeze whenever none is open (from the Nothing Phone (3a) port)
Patch26:        0027-lxc-Never-freeze-Android-on-Sailfish-OS.patch
# Sailfish OS: GetUserApps over D-Bus lists the Android apps that the caller
# installed, and UninstallApp uninstalls one with Android's pm (waydroid app
# remove cannot for an app from a store), for the Waydroid app's settings (the
# home screen's uninstall button knows only App Support)
Patch27:        0028-container_manager-The-user-s-Android-apps-over-D-Bus.patch
# Sailfish OS: Android's browser keeps its launcher in the app grid. With a
# window for each app there is no Android home screen, and without Google apps
# the browser is the way to a first app store
Patch28:        0029-user_manager-Show-Android-s-browser-in-the-app-grid-.patch

BuildRequires:  systemd
BuildRequires:  desktop-file-utils
Requires:       lxc
Requires:       dnsmasq
Requires:       python3-gbinder >= 1.3.0
Requires:       python3-gobject
Requires:       python3-dbus
# GetGoogleServicesId (0019) reads Google services' database with Python's sqlite3
Requires:       python3-sqlite
Requires:       waydroid-sensors
# Patch5; droid-config-pdx246-waydroid requires it
Provides:       waydroid(vendor-view)

%description
Waydroid uses Linux namespaces (user, pid, uts, net, mount, ipc) to run a full Android system in a container and provide Android applications on any GNU/Linux-based platform.

The Android system inside the container has direct access to any needed hardware.

The Android runtime environment ships with a minimal customized Android system image based on LineageOS. The official images are currently based on Android 13 (LineageOS 20).

Custom:
  Repo: https://github.com/waydroid/waydroid
Type: console-application
Icon: https://raw.githubusercontent.com/waydroid/waydroid/bullseye/data/AppIcon.png
Categories:
  - System

%package settings
Summary: System Settings module for Waydroid
Requires: %{name} = %{version}

%description settings
Support for enabling Waydroid session as a systemd service and use of Waydroid through direct rendering on Sailfish composer.

Custom:
  Repo: https://github.com/sailfishos-open/waydroid
Icon: https://raw.githubusercontent.com/waydroid/waydroid/bullseye/data/AppIcon.png
Categories:
  - System

%package gbinder-config-hybris
Summary: gbinder config for hybris ports
Requires: %{name} = %{version}
Provides: waydroid-gbinder-config
Conflicts: waydroid-gbinder-config-mainline

%description gbinder-config-hybris
Provides the gbinder config required for waydroid based on typical hybris based ports

%package gbinder-config-mainline
Summary: gbinder config for mainline ports
Requires: %{name} = %{version}
Provides: waydroid-gbinder-config
Conflicts: waydroid-gbinder-config-hybirs

%description gbinder-config-mainline
Provides the gbinder config required for waydroid based on mainline (native) kernel

%prep
%autosetup -p1 -n %{name}-%{version}/upstream

%install

make install DESTDIR=%{buildroot} USE_SYSTEMD=0

install -D -m644 ../config/waydroid-container.service %{buildroot}/%{_unitdir}/waydroid-container.service
install -D -m644 ../config/waydroid-session.service %{buildroot}/%{_userunitdir}/waydroid-session.service
# Android's storage in ~/android_storage before the user's session starts
install -D -m644 ../config/waydroid-android-storage@.service %{buildroot}/%{_unitdir}/waydroid-android-storage@.service
mkdir -p %{buildroot}/%{_unitdir}/user@.service.wants
ln -s ../waydroid-android-storage@.service %{buildroot}/%{_unitdir}/user@.service.wants/waydroid-android-storage@.service
install -D -m644 ../config/waydroid.conf %{buildroot}/etc/modules-load.d/waydroid.conf
# The container service is not enabled at boot, also where presets are applied
install -D -m644 ../config/waydroid.preset %{buildroot}%{_prefix}/lib/systemd/system-preset/80-waydroid.preset

# Settings files
install -D -m644 ../settings/waydroid.json %{buildroot}/usr/share/jolla-settings/entries/waydroid.json
install -D -m644 ../settings/Waydroid.qml %{buildroot}/usr/share/waydroid/settings/Waydroid.qml
install -D -m644 ../settings/EnableSwitch.qml %{buildroot}/usr/share/waydroid/settings/EnableSwitch.qml

desktop-file-install ../config/waydroid.desktop

#Place waydroid images in /home for space
mkdir -p %{buildroot}/var/lib/
mkdir -p %{buildroot}/home/waydroid
ln -sf /home/waydroid %{buildroot}/var/lib/waydroid

#Sample gbinder config
install -D -m644 ../config/anbox-hybris.conf %{buildroot}/etc/gbinder.d/anbox-hybris.conf
install -D -m644 ../config/anbox-mainline.conf %{buildroot}/etc/gbinder.d/anbox-mainline.conf

#Remove less useful file
rm -f %{buildroot}/usr/share/applications/Waydroid.desktop
rm -f %{buildroot}/usr/share/applications/waydroid.market.desktop
rm -f %{buildroot}/etc/xdg/menus/applications-merged/waydroid.menu

%clean
rm -rf $RPM_BUILD_ROOT

%pre
# Only where Android is set up: without the container's config (Waydroid
# dormant in an image, or after Remove Android) the grep and the sed failed,
# and with them the upgrade.
if [ $1 -ge 2 ] && [ -f %{_sharedstatedir}/waydroid/lxc/waydroid/config ]; then
# Existing config might have apparmor reference, remove it on upgrade since SailfishOS doesn't use apparmor
  sed -i '/apparmor/d' %{_sharedstatedir}/waydroid/lxc/waydroid/config || :
# Existing config pre 1.4 might not have config_session included. Append it if not, after config_nodes.
  grep -q config_session %{_sharedstatedir}/waydroid/lxc/waydroid/config || sed -e '/config_nodes/a\' -e 'lxc.include = %{_sharedstatedir}/waydroid/lxc/waydroid/config_session' -i %{_sharedstatedir}/waydroid/lxc/waydroid/config || :
fi

%post
systemctl daemon-reload
systemctl-user daemon-reload
# D-Bus activation (system-services/id.waydro.Container.service, through
# systemd) starts the container service when something calls it: the Waydroid
# app's setup and session start, waydroid's own commands. Not at boot, so that
# a phone that never uses Android runs no Waydroid. Earlier versions enabled it.
systemctl disable waydroid-container.service >/dev/null 2>&1 || :

%posttrans
# Restart a running container service, so it does not keep running the old
# code (this stops the Android container). Then, as upstream's Debian
# postinst, rewrite the container configuration (lxc config, base props)
# with this version; a no-op before waydroid init.
systemctl try-restart waydroid-container.service || :
waydroid upgrade -o || :

%files
%defattr(-,root,root,-)
# Waydroid's work directory (/var/lib/waydroid): only its root service writes
# there. root, not the device user: in an image that user does not exist yet
# when this package is installed, and rpm -V would report the owner.
%dir /home/waydroid
%{_sharedstatedir}/waydroid
%{_sysconfdir}/modules-load.d/waydroid.conf
%{_bindir}/waydroid
%{_prefix}/lib/waydroid
%{_unitdir}/waydroid-container.service
%{_unitdir}/waydroid-android-storage@.service
%dir %{_unitdir}/user@.service.wants
%{_unitdir}/user@.service.wants/waydroid-android-storage@.service
%{_prefix}/lib/systemd/system-preset/80-waydroid.preset
%{_datadir}/dbus-1/
%{_datadir}/applications/
# show-full-ui on Lipstick's direct display: only with -settings
%exclude %{_datadir}/applications/waydroid.desktop
%{_datadir}/desktop-directories/
%{_datadir}/icons/
%{_datadir}/metainfo/
%{_datadir}/polkit-1/

%files settings
%defattr(-,root,root,-)
%{_userunitdir}/waydroid-session.service
%{_datadir}/jolla-settings/entries/waydroid.json
%{_datadir}/waydroid/settings/Waydroid.qml
%{_datadir}/waydroid/settings/EnableSwitch.qml
%{_datadir}/applications/waydroid.desktop

%files gbinder-config-hybris
%defattr(-,root,root,-)
%{_sysconfdir}/gbinder.d/anbox-hybris.conf

%files gbinder-config-mainline
%defattr(-,root,root,-)
%{_sysconfdir}/gbinder.d/anbox-mainline.conf
