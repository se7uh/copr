%global debug_package %{nil}

Name:           lazygit
Version:        0.69.0
Release:        1%{?dist}
Summary:        Simple terminal UI for git commands

License:        MIT
URL:            https://github.com/jesseduffield/lazygit
Source0:        %{url}/archive/v%{version}.tar.gz#/%{name}-%{version}.tar.gz

BuildRequires:  gcc
BuildRequires:  git-core
BuildRequires:  golang

%description
lazygit provides a simple terminal user interface for common git operations.

%prep
%autosetup

%build
export CGO_CPPFLAGS="%{optflags}"
export CGO_CFLAGS="%{optflags}"
export CGO_CXXFLAGS="%{optflags}"
export GOFLAGS="-buildmode=pie -trimpath -modcacherw"
export GOTOOLCHAIN=auto

go build \
    -ldflags "\
      -linkmode external \
      -extldflags '%{build_ldflags}' \
      -X main.date=$(date -u +%Y-%m-%dT%H:%M:%SZ) \
      -X main.buildSource=copr \
      -X main.version=%{version} \
      -X main.commit=v%{version} \
    "

%install
install -D -p -m 0755 lazygit %{buildroot}%{_bindir}/%{name}

%files
%license LICENSE
%doc README.md docs
%{_bindir}/%{name}

%changelog
* Fri Dec 25 2026 boobaa <xenialv7@gmail.com> - 0.69.0-1
- Update to 0.69.0
- Builtin diff renderer, separate staged/unstaged sections in files panel
- Fixed/improved whole-graph view with selectable branches, better branch logs
- Blame improvements including merge-conflict hunks

* Sun Dec 13 2026 boobaa <xenialv7@gmail.com> - 0.68.0-1
- Update to 0.68.0
- Add line blame feature ("Show origin of line" and --blame / --listen / --server / --line-range)
- Remove 300-commit limit with background loading and cut long vertical commit graph lines
- Improve large repo performance, memory usage, and offer commit-graph generation

* Fri Dec 04 2026 boobaa <xenialv7@gmail.com> - 0.67.0-1
- Update to 0.67.0
- Improve bisecting, stacked branch navigation, and git am / squash merge handling
- Support horizontal mouse wheel scrolling, draggable side panels, and detached HEAD display
- Performance improvements for large file lists, search results, and long diffs

* Sun Nov 08 2026 boobaa <xenialv7@gmail.com> - 0.66.3-1
- Update to 0.66.3
- Fix removing a submodule in a linked worktree breaking the submodule in the main worktree
- Ignore submodules whose name or path in .gitmodules leads outside the repository

* Mon Oct 19 2026 boobaa <xenialv7@gmail.com> - 0.66.2-1
- Update to 0.66.2
- Improve display and handling of deleted submodules and nested repos
- Fix diff rendering after scrolling far down and make double-click detection more precise
- Graceful exit when repo or worktree is deleted, and fix jump to file menu
- Improve performance with very long diffs

* Mon Oct 12 2026 boobaa <xenialv7@gmail.com> - 0.66.1-1
- Update to 0.66.1
- Allow scrolling diff view horizontally when gui.wrapLinesInDiffView is off
- Show narrow selection bar on both sides of focused diff view
- Fix staging diff hunks when diff.mnemonic git config is true
- Fix double-width characters in last column and custom patch search highlighting

* Tue Oct 06 2026 boobaa <xenialv7@gmail.com> - 0.66.0-1
- Update to 0.66.0
- Navigate, select and edit diff lines directly from focused main view
- Push and pull stacked branches at once and preserve stack order
- Add dark and light color theme support
- Improve commit graph rendering with branch drawing characters

* Sun Sep 13 2026 boobaa <xenialv7@gmail.com> - 0.65.1-1
- Update to 0.65.1
- Fix Esc being handled with significant delay on some terminals
- Avoid loading or migrating user config in daemon mode
- Allow running tests from a tarball

* Sun Sep 06 2026 boobaa <xenialv7@gmail.com> - 0.65.0-1
- Update to 0.65.0
- Dim UI when inactive, allow typing to filter menus, and filter worktrees by branch
- Fix scroll into view, visual glitch when moving rebase todos, and async diff crash

* Thu Aug 13 2026 boobaa <xenialv7@gmail.com> - 0.64.1-1
- Update to 0.64.1
- Fixes filtering mode transitions, stash race, PR list refresh, and other regressions

* Mon Aug 10 2026 boobaa <xenialv7@gmail.com> - 0.64.0-1
- Initial package
