Summary: The CRT screen quality testing utility
Name: screentest
Version: 2.1
Release: 1
License: GPLv2
Group: System/X11
# 2.1 upstream tree. Debian snapshot of that release:
# https://snapshot.debian.org/file/d40a0df3910302494179a5c9ed6f676b5581e534
Source: %{name}-%{version}.tar.gz
URL: https://sourceforge.net/projects/%{name}/
BuildRequires:	autoconf
BuildRequires:	automake
BuildRequires:	gettext
BuildRequires:	gettext-devel
BuildRequires:	glib-gettextize
BuildRequires:	intltool
BuildRequires:	make
BuildRequires:	pkgconfig(glib-2.0)
BuildRequires:	pkgconfig(gtk+-2.0)


%description
Screentest is a simple program which displays various patterns
(colors, circles, grids, text) on your screen in order to allow you
to evaluate the quality of your CRT/LCD monitor (sharpness, linearity, etc).

%prep
%setup -q
# AC_PROG_CC_C99 is gone from autoconf, and this program does not build a library.
sed -i \
	-e 's/AC_PROG_CC_C99/AC_PROG_CC/' \
	-e '/AC_PROG_LIBTOOL/d' \
	configure.ac
sed -i 's/-export-dynamic/-Wl,--export-dynamic/' Makefile.am

%build
mkdir -p build-aux
echo no | glib-gettextize --force --copy
intltoolize --copy --force --automake
aclocal -I build-aux
autoheader
automake --add-missing --copy --foreign
autoconf
%configure
%make

%install
%makeinstall
%find_lang %{name}

%files -f %{name}.lang
%defattr(-, root,root)
%doc AUTHORS COPYING NEWS README.md NEW_TESTS.md
%{_bindir}/%{name}
%{_datadir}/%{name}/%{name}.ui
%dir %{_datadir}/%{name}/


%changelog
* Tue Dec 07 2010 Oden Eriksson <oeriksson@mandriva.com> 2.0-2mdv2011.0
+ Revision: 614828
- the mass rebuild of 2010.1 packages

* Fri Jan 15 2010 Michael Scherer <misc@mandriva.org> 2.0-1mdv2010.1
+ Revision: 491784
- fix missing directory

  + Peťoš Šafařík <petos@mandriva.org>
    - Documentation like authors, Readme etc. add.
    - Licence fixed
    - Cleaning in SPEC fixed.
    - import screentest


