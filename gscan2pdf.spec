# Gtk3::Entry is a class created by the Gtk3 introspection binding.
# It is not a separate Perl module.
%global __requires_exclude ^perl\\(Gtk3::Entry\\)$

Name:		gscan2pdf
Summary:	Produces multipage PDFs from a scan
Version:	2.13.5
Release:	1
Source0:	https://sourceforge.net/projects/gscan2pdf/files/gscan2pdf/%{version}/%{name}-%{version}.tar.xz
URL:		https://gscan2pdf.sourceforge.net/
License:	GPLv3
Group:		Publishing
BuildArch:	noarch
BuildRequires:	desktop-file-utils
BuildRequires:	gettext
BuildRequires:	imagemagick
BuildRequires:	make
BuildRequires:	perl-devel
BuildRequires:	perl(Pod::Html)
Requires:	djvulibre
Requires:	gocr
Requires:	imagemagick
Requires:	libtiff-progs
Requires:	perl(Config::General) >= 2.40
Requires:	perl(Date::Calc)
Requires:	perl(Filesys::Df)
Requires:	perl(Glib) >= 1.210
Requires:	perl(GooCanvas2)
Requires:	perl(Gtk3)
Requires:	perl(Gtk3::ImageView)
Requires:	perl(Gtk3::SimpleList)
Requires:	perl(Image::Magick)
Requires:	perl(Image::Sane)
Requires:	perl(List::MoreUtils)
Requires:	perl(Locale::gettext) >= 1.05
Requires:	perl(Log::Log4perl)
Requires:	perl(PDF::Builder) >= 3.022
Requires:	perl(Readonly)
Requires:	perl(Set::IntSpan) >= 1.10
Requires:	perl(Try::Tiny)
# scanimage comes from sane-backends. scanadf is in sane-frontends, which
# still links GIMP 2 and cannot be installed. The scanadf frontend is
# hidden when that binary is missing.
Requires:	sane-backends
Requires:	unpaper >= 0.4.2
Requires:	xdg-utils

%description
A GUI to ease the process of producing a multipage PDF from a scan.

2.13.5 is the current upstream line. Scanning is SANE via scanimage, the
UI is Gtk3, and PDF output uses PDF::Builder.

%prep
%setup -q

%build
perl Makefile.PL INSTALLDIRS=vendor
perl -pi -e 's|usr/local|usr||g' Makefile
%make

%install
%makeinstall_std
find %{buildroot} -name perllocal.pod -delete
find %{buildroot} -name .packlist -delete
find %{buildroot} -depth -type d -empty -delete

desktop-file-install --vendor='' \
	--dir=%{buildroot}%{_datadir}/applications \
	--remove-category='Application' \
	%{buildroot}%{_datadir}/applications/*.desktop

mkdir -p %{buildroot}%{_liconsdir}
convert -resize 48x48 icons/%{name}.svg %{buildroot}%{_liconsdir}/%{name}.png
mkdir -p %{buildroot}%{_iconsdir}
convert -resize 32x32 icons/%{name}.svg %{buildroot}%{_iconsdir}/%{name}.png
mkdir -p %{buildroot}%{_miconsdir}
convert -resize 16x16 icons/%{name}.svg %{buildroot}%{_miconsdir}/%{name}.png

%find_lang %{name}

%files -f %{name}.lang
%doc History LICENCE
%{_bindir}/*
%{_datadir}/%{name}
%{_datadir}/applications/*
%{_datadir}/metainfo/*
%{_datadir}/help/C/%{name}
%{perl_vendorlib}/*
%{_mandir}/man1/*
%{_liconsdir}/%{name}.png
%{_iconsdir}/%{name}.png
%{_miconsdir}/%{name}.png
%{_datadir}/pixmaps/*.svg
