%global debug_package %{nil}

Name:           ab-download-manager
Version:        1.12.0
Release:        1%{?dist}
Summary:        A Download Manager that speeds up your downloads

License:        Apache-2.0
URL:            https://github.com/amir1376/ab-download-manager
Source0:        %{url}/releases/download/v%{version}/ABDownloadManager_%{version}_linux_x64.tar.gz
Source1:        https://raw.githubusercontent.com/amir1376/%{name}/v%{version}/LICENSE

BuildRequires:  desktop-file-utils

Requires:       gtk3
Requires:       hicolor-icon-theme
Recommends:     libappindicator-gtk3

%description
AB Download Manager is a desktop download manager that speeds up your
downloads. It features a clean UI, multi-threaded download acceleration,
browser integration, speed limiter, download queue management, and a CLI.

%prep
%setup -q -n ABDownloadManager
cp %{SOURCE1} LICENSE

%install
mkdir -p %{buildroot}%{_libdir}/%{name}
cp -a bin lib %{buildroot}%{_libdir}/%{name}/

# Executables
mkdir -p %{buildroot}%{_bindir}
ln -s %{_libdir}/%{name}/bin/ABDownloadManager %{buildroot}%{_bindir}/ab-download-manager
ln -s %{_libdir}/%{name}/bin/ABDownloadManagerCli %{buildroot}%{_bindir}/abdm

# Desktop integration
mkdir -p %{buildroot}%{_datadir}/icons/hicolor/512x512/apps
install -D -p -m 0644 lib/ABDownloadManager.png %{buildroot}%{_datadir}/icons/hicolor/512x512/apps/%{name}.png

mkdir -p %{buildroot}%{_datadir}/applications
cat > %{buildroot}%{_datadir}/applications/%{name}.desktop << 'EOF'
[Desktop Entry]
Name=AB Download Manager
Comment=Manage and organize your download files better than before
GenericName=Download Manager
Exec=ab-download-manager %U
Icon=ab-download-manager
Terminal=false
Type=Application
Categories=Network;FileTransfer;
StartupWMClass=com-abdownloadmanager-desktop-AppKt
MimeType=x-scheme-handler/abdm;
EOF

desktop-file-validate %{buildroot}%{_datadir}/applications/%{name}.desktop

%files
%license LICENSE
%{_bindir}/ab-download-manager
%{_bindir}/abdm
%{_libdir}/%{name}
%{_datadir}/applications/%{name}.desktop
%{_datadir}/icons/hicolor/512x512/apps/%{name}.png

%changelog
* Sun Dec 13 2026 boobaa <xenialv7@gmail.com> - 1.12.0-1
- Update to 1.12.0
- Add DeepLink support and improve checksum input handling
- Fix crash when using Open With on Linux and prevent download file corruption on storage disconnect
- Prevent duplicate Add Downloads dialogs from browser integration and update translations

* Wed Nov 04 2026 boobaa <xenialv7@gmail.com> - 1.11.4-1
- Update to 1.11.4
- Add QR code support for sharing and scanning download links
- Add download location column and start/stop queue actions to system tray
- Add Network section to desktop settings page
- Enforce API key authentication for specific routes and fix category icon storage

* Mon Oct 19 2026 boobaa <xenialv7@gmail.com> - 1.11.1-1
- Update to 1.11.1
- Fix directory picker crash and idle detection on Linux
- Update translations and improve desktop settings UI

* Mon Oct 12 2026 boobaa <xenialv7@gmail.com> - 1.11.0-1
- Update to 1.11.0
- Add speed limiter toggle to system tray and option to limit speed while using other apps
- Add option to configure minimum download part size
- Add Open With option to download item menu and completion dialog
- Show selected item count, total content size, and start/finish dates in download list
- Fix browser integration launch on macOS and window title initialization

* Wed Sep 09 2026 boobaa <xenialv7@gmail.com> - 1.10.4-1
- Update to 1.10.4
- Fix issue where some settings, including UI Scale, were not saved properly
- Update translations

* Tue Sep 08 2026 boobaa <xenialv7@gmail.com> - 1.10.3-1
- Update to 1.10.3
- Option to save newly entered download path as default
- Restrict integration server to local connections only
- Improve filename detection from URLs and update translations

* Sun Aug 23 2026 boobaa <xenialv7@gmail.com> - 1.10.2-1
- Update to 1.10.2
- Add built-in DNS-over-HTTPS (DoH) support
- Add native messaging manifests for additional browsers
- Add 'Import From Clipboard' to system tray menu

* Sat Aug 22 2026 boobaa <xenialv7@gmail.com> - 1.10.1-1
- Initial package for Fedora COPR
