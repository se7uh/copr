%global debug_package %{nil}

Name:           luciole
Version:        1.3.0
Release:        1%{?dist}
Summary:        Native Wayland file manager using Noctalia rendering and controls

License:        MIT
URL:            https://github.com/noctalia-dev/luciole
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  meson >= 1.1
BuildRequires:  ninja-build
BuildRequires:  pkgconfig
BuildRequires:  desktop-file-utils
BuildRequires:  wayland-devel
BuildRequires:  pkgconfig(wayland-protocols) >= 1.49
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(glesv2)
BuildRequires:  pkgconfig(gio-2.0) >= 2.76
BuildRequires:  pkgconfig(gio-unix-2.0) >= 2.76
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(libcurl) >= 7.85
BuildRequires:  pkgconfig(libxml-2.0) >= 2.9
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(cairo)
BuildRequires:  pkgconfig(cairo-ft)
BuildRequires:  pkgconfig(pango) >= 1.50
BuildRequires:  pkgconfig(pangocairo)
BuildRequires:  pkgconfig(pangoft2)
BuildRequires:  pkgconfig(harfbuzz)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(gdk-pixbuf-2.0) >= 2.42
BuildRequires:  pkgconfig(librsvg-2.0)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(libarchive)
BuildRequires:  pkgconfig(liblzma)
BuildRequires:  pkgconfig(libacl)
BuildRequires:  pkgconfig(tomlplusplus) >= 3.4
BuildRequires:  pkgconfig(nlohmann_json)
BuildRequires:  stb_image_resize2-devel

Requires:       gvfs
Requires:       glib-networking
Requires:       shared-mime-info
Requires:       gsettings-desktop-schemas
Requires:       dconf
Requires:       hicolor-icon-theme

Recommends:     adwaita-icon-theme
Recommends:     glycin-loaders
Recommends:     gvfs-smb
Recommends:     gvfs-afc
Recommends:     ffmpegthumbnailer
Recommends:     poppler-utils
Recommends:     7zip
Recommends:     xdg-terminal-exec
Recommends:     bat
Recommends:     bubblewrap
Recommends:     xdg-desktop-portal

%description
Luciole is a native Wayland file manager built with C++23, direct Wayland,
and OpenGL ES without Qt or GTK dependencies. It provides grid, list, and
Miller column views, tabs, split view, background file operations, sandboxed
image decoding, archive support, GVfs integration, and an xdg-desktop-portal
FileChooser backend.

%prep
%autosetup

%build
%meson \
    -Dwerror=false \
    -Dtests=disabled \
    -Dnative_optimizations=false \
    -Dbuild_revision=v%{version}
%meson_build

%install
%meson_install
# Remove upstream-installed license so %%license handles it without duplicates
rm -rf %{buildroot}%{_datadir}/licenses/%{name}

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/dev.noctalia.luciole.desktop
desktop-file-validate %{buildroot}%{_datadir}/applications/dev.noctalia.luciole-chooser.desktop

%files
%license LICENSE
%license lib/assets/fonts/tabler-icons-license.txt
%doc README.md
%{_bindir}/%{name}
%{_datadir}/%{name}/
%dir %{_datadir}/dbus-1
%dir %{_datadir}/dbus-1/services
%{_datadir}/dbus-1/services/dev.noctalia.luciole.FileManager1.service
%{_datadir}/dbus-1/services/org.freedesktop.impl.portal.desktop.luciole.service
%dir %{_datadir}/xdg-desktop-portal
%dir %{_datadir}/xdg-desktop-portal/portals
%{_datadir}/xdg-desktop-portal/portals/luciole.portal
%{_datadir}/applications/dev.noctalia.luciole.desktop
%{_datadir}/applications/dev.noctalia.luciole-chooser.desktop
%{_datadir}/icons/hicolor/scalable/apps/dev.noctalia.luciole.svg
%dir %{_datadir}/bash-completion
%dir %{_datadir}/bash-completion/completions
%{_datadir}/bash-completion/completions/%{name}
%dir %{_datadir}/zsh
%dir %{_datadir}/zsh/site-functions
%{_datadir}/zsh/site-functions/_%{name}
%dir %{_datadir}/fish
%dir %{_datadir}/fish/vendor_completions.d
%{_datadir}/fish/vendor_completions.d/%{name}.fish

%changelog
* Wed Dec 23 2026 boobaa <xenialv7@gmail.com> - 1.3.0-1
- Update to 1.3.0
- Support more than eight windows and up to 32 tabs; archive format/preset memory
- Fix archive extraction conflicts, NTFS/FUSE file operations, and remote-mount renames
- Update translations for 13 languages; Meson packager builds no longer default to werror

* Wed Dec 16 2026 boobaa <xenialv7@gmail.com> - 1.2.0-1
- Update to 1.2.0
- Sidebar drive mounting, rclone copy support, and archive navigation improvements
- Add Polish translation; encrypted 7z now works with compatible p7zip

* Wed Dec 09 2026 boobaa <xenialv7@gmail.com> - 1.1.0-1
- Update to 1.1.0
- Add date/time format preferences, selectable preview text, and archive drag-out
- Add optional gvfs-afc recommendation for iOS device transfers and GCC 14 build fix

* Tue Dec 08 2026 boobaa <xenialv7@gmail.com> - 1.0.0-1
- Initial package for Fedora COPR
