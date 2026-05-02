Name:           umockdev
Version:        0.19.7
Release:        1%{?dist}
Summary:        Mock hardware devices for testing
Summary(ru):    Макеты аппаратных устройств для тестирования
License:        LGPL-2.1-or-later
URL:            https://github.com/martinpitt/%{name}
Source0:        https://github.com/martinpitt/%{name}/releases/download/%{version}/%{name}-%{version}.tar.xz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  chrpath
BuildRequires:  gcc
BuildRequires:  glib2-devel
BuildRequires:  gobject-introspection-devel
BuildRequires:  gtk-doc
BuildRequires:  libgudev1-devel
BuildRequires:  libpcap-devel
BuildRequires:  meson
BuildRequires:  systemd-devel
BuildRequires:  systemd-udev
BuildRequires:  vala

%description
With this program and libraries you can easily create mock udev objects.
This is useful for writing tests for software which talks to hardware devices.

%description -l ru
Программа и библиотеки позволяют легко создавать «макеты» udev-объектов.
Это полезно для написания тестов программ, которые взаимодействуют с аппаратными
устройствами.

%package devel
Summary:        Development files for %{name}
Summary(ru):    Файлы разработки для %{name}
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
The %{name}-devel package contains headers and libraries for developing with %{name}.

%description -l ru -n %{name}-devel
Пакет %{name}-devel содержит заголовочные файлы и библиотеки для разработки с использованием %{name}.

%prep
%autosetup -p1 -n %{name}-%{version}

%build
%meson -Dgtk_doc=true
%meson_build

%check
# RU: Не быть слишком строгими к таймингам на медленных архитектурах.
# EN: Be less strict about timings on slow architectures.
export SLOW_TESTBED_FACTOR=10
%meson_test

%install
%meson_install

# RU: Удаление rpath.
# EN: Remove rpath.
chrpath --delete %{buildroot}%{_bindir}/umockdev-record %{buildroot}%{_bindir}/umockdev-run || :
chrpath --delete %{buildroot}%{_libdir}/libumockdev.so.* || :
chrpath --delete %{buildroot}%{_libdir}/libumockdev-preload.so.* || :

rm -rf %{buildroot}%{_datadir}/doc/umockdev

find %{buildroot} -type f -name '*.la' -delete
find %{buildroot} -type f -name .packlist -delete
find %{buildroot} -type f -name '*.bs' -size 0 -delete
%{_fixperms} -c %{buildroot}

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license COPYING
%doc README.md
%{_bindir}/umockdev-*
%{_libdir}/libumockdev.so.*
%{_libdir}/libumockdev-preload.so*
%{_libdir}/girepository-1.0/UMockdev-1.0.typelib

%files devel
%doc docs/script-format.txt docs/examples/battery.c docs/examples/battery.py
%{_includedir}/umockdev-1.0
%{_libdir}/libumockdev.so
%{_libdir}/pkgconfig/umockdev-1.0.pc
%{_datadir}/gir-1.0/UMockdev-1.0.gir
%{_datadir}/gtk-doc/html/umockdev
%{_datadir}/vala/vapi/umockdev-1.0.vapi

%changelog
* Sat May 02 2026 NiceOS Team <support@niceos.ru> - 0.19.7-1
- EN: * Update umockdev to 0.19.7
* Refresh upstream source tarball and checksum
* Re-run %check for tty/pty and ioctl behavior changes
- RU: * Обновить umockdev до 0.19.7
* Обновить исходный tarball и контрольную сумму
* Повторно прогнать %check из-за изменений поведения tty/pty и ioctl


* Wed Jan 28 2026 NiceOS Team <niceos@ncsgp.ru> - 0.19.4-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
