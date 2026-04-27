%bcond_with 32bit

Name:           libassuan
Version:        3.0.2
Release:        1%{?dist}
Summary:        Assuan IPC library used by GnuPG and related components
Summary(ru):    Библиотека IPC (Assuan), используемая GnuPG и связанными компонентами
License:        LGPLv2.1+ and GPLv3+
URL:            https://www.gnupg.org/related_software/libassuan/index.html
Source0:        https://www.gnupg.org/ftp/gcrypt/libassuan/%{name}-%{version}.tar.bz2

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:           NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  libgpg-error-devel >= 1.21

Requires:       libgpg-error >= 1.21

%description
Libassuan is a small library implementing the Assuan protocol. This protocol is used
for inter-process communication (IPC) between many GnuPG components; both server
and client side functions are provided.

%description -l ru
Libassuan — небольшая библиотека, реализующая протокол Assuan. Этот протокол
используется для межпроцессного взаимодействия (IPC) между многими компонентами
GnuPG; предоставляются функции как серверной, так и клиентской стороны.

%package devel
Summary:        Development files for the libassuan library
Summary(ru):    Файлы для разработки с библиотекой libassuan
Requires:       %{name} = %{version}-%{release}
Requires:       pkg-config

%description -n %{name}-devel
The %{name}-devel package contains header files and development libraries required to
build applications that use %{name}.

%description -l ru -n %{name}-devel
Пакет %{name}-devel содержит заголовочные файлы и библиотеки разработки, необходимые
для сборки приложений, использующих %{name}.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -p1

%build
mkdir -pv build64
pushd build64
%configure64
%make_build
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
%configure32
%make_build
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif

rm -rf \
    %{buildroot}%{_libdir}/*.la \
    %{buildroot}%{_infodir}

%check
make %{?_smp_mflags} check

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%defattr(-,root,root)
%attr(0755,root,root) %{_libdir}/*.so.*
%{_bindir}/%{name}-config

%files -n %{name}-devel
%defattr(-,root,root)
%{_includedir}/assuan.h
%{_libdir}/*.so
%{_libdir}/pkgconfig/%{name}.pc
%{_datadir}/aclocal/%{name}.m4

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Wed Jan 07 2026 NiceOS Team <niceos@ncsgp.ru> - 3.0.2-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
