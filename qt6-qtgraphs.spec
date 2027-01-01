# Note on packaging .cmake files for plugins:
# Base Qt6${component}Config.cmake file includes all existing Qt6${component}_*Plugin.cmake
# files, which trigger check for presence of plugin module in filesystem.
# Thus, for plugins separated into subpackages, we package plugins .cmake file
# together with module, and the rest of .cmake files in appropriate -devel subpackage.
#
# TODO:
# - lipi bcond/BRs?
# - -doc/-doc-qch mess: make packages per library (then split qt6-doc and qt6-doc-qch) or per submodule (like in qt5)?
# - move files out of Qt6Qml/Qt6Qml-devel to packages they belong to
# - build qtopenapi component (BR: maven)
#
# Conditional build:
# -- build targets
%bcond_without	doc				# Documentation
# -- build system
%bcond_with	samurai				# use ninja instead of samurai

# cmake autogen (moc/uic/rcc) spawns many threads per job; on high-core
# machines this exhausts RLIMIT_NPROC and aborts the build. Cap to 16.
%define		_smp_ncpus_max	16

Summary:	Qt6 Library
Summary(pl.UTF-8):	Biblioteka Qt6
Name:		qt6-qtgraphs
Version:	6.12.1
Release:	0.1
License:	LGPL v3 or GPL v2 or GPL v3 or commercial
Group:		X11/Libraries
Source0:	https://download.qt.io/official_releases/qt/6.12/%{version}/submodules/qtgraphs-everywhere-src-%{version}.tar.xz
# Source0-md5:	4b3e8f69d725354934fd965632de503a
URL:		https://www.qt.io/
BuildRequires:	EGL-devel
BuildRequires:	GConf2-devel
BuildRequires:	OpenGL-devel
BuildRequires:	Vulkan-Loader-devel
BuildRequires:	alsa-lib-devel
BuildRequires:	at-spi2-core-devel
BuildRequires:	bluez-libs-devel
# qdoc
BuildRequires:	clang-devel
BuildRequires:	cmake >= 3.22
BuildRequires:	dbus-devel >= 1.2
BuildRequires:	double-conversion-devel
BuildRequires:	ffmpeg-devel
BuildRequires:	flite-devel
BuildRequires:	fontconfig-devel
BuildRequires:	freetype-devel >= 2.2.0
BuildRequires:	gdb
BuildRequires:	glib2-devel >= 1:2.32.0
BuildRequires:	grpc-devel
BuildRequires:	gstreamer-devel >= 1.0
BuildRequires:	gstreamer-gl-devel >= 1.0
BuildRequires:	gstreamer-plugins-bad-devel >= 1.0
BuildRequires:	gstreamer-plugins-base-devel >= 1.0
BuildRequires:	gypsy-devel
BuildRequires:	harfbuzz-devel >= 4.3.0
BuildRequires:	harfbuzz-subset-devel >= 4.3.0
BuildRequires:	hunspell-devel
BuildRequires:	jasper-devel
BuildRequires:	lcms2-devel
BuildRequires:	libb2-devel
BuildRequires:	libjpeg-devel
BuildRequires:	libmng-devel
BuildRequires:	libpng-devel >= 2:1.6.0
BuildRequires:	libstdc++-devel >= 6:10
BuildRequires:	liburing-devel
BuildRequires:	libva-devel
BuildRequires:	libwebp-devel
BuildRequires:	libxcb-devel >= 1.12
BuildRequires:	libxml2-devel
BuildRequires:	minizip-devel
BuildRequires:	mtdev-devel
%{!?with_samurai:BuildRequires:	ninja >= 1.7.2}
BuildRequires:	openssl-devel >= 1.1.1
BuildRequires:	opus-devel >= 1.3.1
BuildRequires:	pciutils-devel
BuildRequires:	pcre2-16-devel >= 10.20
BuildRequires:	pcsc-lite-devel
BuildRequires:	pipewire-devel >= 0.3
BuildRequires:	pkgconfig
BuildRequires:	poppler-cpp-devel
BuildRequires:	protobuf-c-devel
BuildRequires:	protobuf-devel
BuildRequires:	pulseaudio-devel
BuildRequires:	python3 >= 1:3.8
BuildRequires:	python3-devel-tools
BuildRequires:	python3-html5lib
BuildRequires:	python3-modules >= 1:3.8
BuildRequires:	re2-devel >=  20230601
BuildRequires:	rpm-build >= 4.6
BuildRequires:	rpmbuild(macros) >= 2.047
%{?with_samurai:BuildRequires:	samurai}
BuildRequires:	sed >= 4.0
BuildRequires:	snappy-devel
BuildRequires:	speech-dispatcher-devel
BuildRequires:	tar >= 1:1.22
BuildRequires:	udev-devel
BuildRequires:	wayland-devel >= 1.15
BuildRequires:	xcb-util-cursor-devel >= 0.1.1
BuildRequires:	xcb-util-devel >= 0.1.1
BuildRequires:	xcb-util-image-devel >= 0.3.9
BuildRequires:	xcb-util-keysyms-devel >= 0.3.9
BuildRequires:	xcb-util-renderutil-devel >= 0.3.9
BuildRequires:	xcb-util-wm-devel >= 0.3.9
BuildRequires:	xorg-lib-libICE-devel
BuildRequires:	xorg-lib-libSM-devel
BuildRequires:	xorg-lib-libX11-devel
BuildRequires:	xorg-lib-libXcursor-devel
BuildRequires:	xorg-lib-libXext-devel
BuildRequires:	xorg-lib-libXfixes-devel
BuildRequires:	xorg-lib-libXi-devel
BuildRequires:	xorg-lib-libXinerama-devel
BuildRequires:	xorg-lib-libXrandr-devel
BuildRequires:	xorg-lib-libXrender-devel >= 0.6
BuildRequires:	xorg-lib-libxkbcommon-devel >= 0.9.0
BuildRequires:	xorg-lib-libxkbcommon-x11-devel >= 0.9.0
BuildRequires:	xz
BuildRequires:	zlib-devel >= 1.0.8
BuildRequires:	zstd-devel >= 1.3
BuildRequires:	Qt6CanvasPainter-devel = %{version}
BuildRequires:	Qt6Core-devel = %{version}
BuildRequires:	Qt6Gui-devel = %{version}
BuildRequires:	Qt6PrintSupport-devel = %{version}
BuildRequires:	Qt6Quick3D-devel = %{version}
BuildRequires:	Qt6Quick-devel = %{version}
BuildRequires:	Qt6ShaderTools-devel = %{version}
BuildRequires:	Qt6Test-devel = %{version}
BuildRequires:	Qt6Widgets-devel = %{version}
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%define		filterout	-flto

%define		qt6dir		%{_libdir}/qt6

%description
Qt is a software toolkit for developing applications.

%description -l pl.UTF-8
Qt to programowy toolkit do tworzenia aplikacji.

%package -n Qt6Graphs
Summary:	Qt6 Graphs library
Summary(pl.UTF-8):	Biblioteka Qt6 Graphs
Group:		Libraries
Requires:	Qt6Core = %{version}
Requires:	Qt6Gui = %{version}
Requires:	Qt6Qml = %{version}
Requires:	Qt6Quick = %{version}
Requires:	Qt6Quick3D = %{version}
Requires:	Qt6Widgets = %{version}

%description -n Qt6Graphs
Qt6 Graphs library for data visualization.

%description -n Qt6Graphs -l pl.UTF-8
Biblioteka Qt6 Graphs do wizualizacji danych.

%package -n Qt6Graphs-devel
Summary:	Qt6 Graphs library - development files
Summary(pl.UTF-8):	Biblioteka Qt6 Graphs - pliki programistyczne
Group:		Development/Libraries
Requires:	Qt6Core-devel = %{version}
Requires:	Qt6Graphs = %{version}

%description -n Qt6Graphs-devel
Qt6 Graphs library - development files.

%description -n Qt6Graphs-devel -l pl.UTF-8
Biblioteka Qt6 Graphs - pliki programistyczne.

%package -n Qt6Graphs-doc
Summary:	Qt6 Graphs documentation in HTML format
Summary(pl.UTF-8):	Dokumentacja do biblioteki Qt6 Graphs w formacie HTML
Group:		Documentation
Requires:	qt6-doc-common = %{version}
BuildArch:	noarch

%description -n Qt6Graphs-doc
Qt6 Graphs documentation in HTML format.

%description -n Qt6Graphs-doc -l pl.UTF-8
Dokumentacja do biblioteki Qt6 Graphs w formacie HTML.

%package -n Qt6Graphs-doc-qch
Summary:	Qt6 Graphs documentation in QCH format
Summary(pl.UTF-8):	Dokumentacja do biblioteki Qt6 Graphs w formacie QCH
Group:		Documentation
Requires:	qt6-doc-common = %{version}
BuildArch:	noarch

%description -n Qt6Graphs-doc-qch
Qt6 Graphs documentation in QCH format.

%description -n Qt6Graphs-doc-qch -l pl.UTF-8
Dokumentacja do biblioteki Qt6 Graphs w formacie QCH.

%package -n Qt6Graphs-examples
Summary:	Examples for Qt6 Graphs library
Summary(pl.UTF-8):	Przykłady do biblioteki Qt6 Graphs
Group:		X11/Development/Libraries
BuildArch:	noarch

%description -n Qt6Graphs-examples
Examples for Qt6 Graphs library.

%description -n Qt6Graphs-examples -l pl.UTF-8
Przykłady do biblioteki Qt6 Graphs.

%prep
%setup -q -n qtgraphs-everywhere-src-%{version}

%build
# Make sure arg-less sub-invocations will follow our parallel build setting
export CMAKE_BUILD_PARALLEL_LEVEL="%__jobs"
%{?with_samurai:export SAMUFLAGS="%{_smp_mflags}"}
export VERBOSE=1
export CFLAGS="%{rpmcflags}"
export CXXFLAGS="%{rpmcxxflags}"
export LDFLAGS="%{rpmldflags}"

%cmake -B build \
	-GNinja \
	-DBUILD_SHARED_LIBS=ON \
	-DBUILD_WITH_PCH=%{__ON_OFF pch} \
	%{?with_samurai:-DCMAKE_MAKE_PROGRAM:FILEPATH=/usr/bin/samu} \
	-DCMAKE_INSTALL_PREFIX=%{_prefix} \
	-DINSTALL_ARCHDATADIR=%{qt6dir} \
	-DINSTALL_BINDIR=%{qt6dir}/bin \
	-DINSTALL_LIBDIR=%{_libdir} \
	-DINSTALL_LIBEXECDIR=%{qt6dir}/libexec \
	-DINSTALL_DATADIR=%{_datadir}/qt6 \
	-DINSTALL_DOCDIR=%{_docdir}/qt6-doc \
	-DINSTALL_INCLUDEDIR=%{_includedir}/qt6 \
	-DINSTALL_EXAMPLESDIR=%{_examplesdir}/qt6 \
	-DINSTALL_MKSPECSDIR=%{qt6dir}/mkspecs \
	-DINSTALL_PLUGINSDIR=%{qt6dir}/plugins \
	-DINSTALL_QMLDIR=%{qt6dir}/qml \
	-DINSTALL_SYSCONFDIR=%{_sysconfdir}/qt6 \
	-DINSTALL_TRANSLATIONSDIR=%{_datadir}/qt6/translations \
	%{?with_samurai:-DNinja_EXECUTABLE:FILEPATH=/usr/bin/samu} \
	-DQT_BUILD_EXAMPLES=OFF \
	-DQT_DISABLE_RPATH=TRUE \
	-DQT_GENERATE_SBOM:BOOL=OFF

%{__cmake} --build build --verbose %{_smp_mflags}

%if %{with doc}
export QT_PLUGIN_PATH="$(pwd)/build/qtbase/%{_lib}/qt6/plugins"
%{__cmake} --build build --target docs --verbose %{_smp_mflags}
%endif

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT{%{_sysconfdir}/qt6,%{_bindir},%{_pkgconfigdir},%{qt6dir}/libexec}

DESTDIR=$RPM_BUILD_ROOT %{__cmake} --install build/

%if %{with doc}
DESTDIR=$RPM_BUILD_ROOT %{__cmake} --build build/ --target install_docs
%endif

mkdir -p $RPM_BUILD_ROOT%{_examplesdir}/%{name}
cp -a examples/* $RPM_BUILD_ROOT%{_examplesdir}/%{name}

%clean
rm -rf $RPM_BUILD_ROOT

%post	-n Qt6Graphs -p /sbin/ldconfig
%postun	-n Qt6Graphs -p /sbin/ldconfig

%files -n Qt6Graphs
%defattr(644,root,root,755)
%{_libdir}/libQt6Graphs.so.*.*.*
%ghost %{_libdir}/libQt6Graphs.so.6
%{_libdir}/libQt6Graphs2DImpl.so.*.*.*
%ghost %{_libdir}/libQt6Graphs2DImpl.so.6
%{_libdir}/libQt6GraphsWidgets.so.*.*.*
%ghost %{_libdir}/libQt6GraphsWidgets.so.6
%dir %{qt6dir}/qml/QtGraphs
%{qt6dir}/qml/QtGraphs/Graphs.qmltypes
%{qt6dir}/qml/QtGraphs/libgraphsplugin.so
%dir %{qt6dir}/qml/QtGraphs/designer
%{qt6dir}/qml/QtGraphs/designer/*.qml
%{qt6dir}/qml/QtGraphs/designer/qtgraphs.metainfo
%{qt6dir}/qml/QtGraphs/designer/qtgraphs2d.metainfo
%dir %{qt6dir}/qml/QtGraphs/designer/default
%{qt6dir}/qml/QtGraphs/designer/default/*.qml
%dir %{qt6dir}/qml/QtGraphs/designer/images
%{qt6dir}/qml/QtGraphs/designer/images/*.png
%{qt6dir}/qml/QtGraphs/qmldir
%dir %{qt6dir}/qml/QtGraphs2D
%dir %{qt6dir}/qml/QtGraphs2D/impl
%{qt6dir}/qml/QtGraphs2D/impl/Graphs2DImpl.qmltypes
%{qt6dir}/qml/QtGraphs2D/impl/PointMarker.qml
%{qt6dir}/qml/QtGraphs2D/impl/ZoomAreaDelegate.qml
%{qt6dir}/qml/QtGraphs2D/impl/libqtgraphs2dimplplugin.so
%{qt6dir}/qml/QtGraphs2D/impl/qmldir

%files -n Qt6Graphs-devel
%defattr(644,root,root,755)
%{_libdir}/libQt6Graphs.so
%{_libdir}/libQt6Graphs2DImpl.so
%{_libdir}/libQt6GraphsWidgets.so
%{_libdir}/libQt6Graphs.prl
%{_libdir}/libQt6Graphs2DImpl.prl
%{_libdir}/libQt6GraphsWidgets.prl
%{_includedir}/qt6/QtGraphs
%{_includedir}/qt6/QtGraphs2DImpl
%{_includedir}/qt6/QtGraphsWidgets
%{_libdir}/cmake/Qt6BuildInternals/StandaloneTests/QtGraphsTestsConfig.cmake
%{_libdir}/cmake/Qt6Graphs
%{_libdir}/cmake/Qt6Graphs2DImpl
%{_libdir}/cmake/Qt6GraphsPrivate
%{_libdir}/cmake/Qt6GraphsWidgets
%{_libdir}/cmake/Qt6GraphsWidgetsPrivate
%{_libdir}/cmake/Qt6Qml/QmlPlugins/Qt6Graphsplugin*.cmake
%{_libdir}/cmake/Qt6Qml/QmlPlugins/Qt6qtgraphs2dimplplugin*.cmake
%{qt6dir}/metatypes/qt6graphs_metatypes.json
%{qt6dir}/metatypes/qt6graphs2dimpl_metatypes.json
%{qt6dir}/metatypes/qt6graphswidgets_metatypes.json
%{_pkgconfigdir}/Qt6Graphs.pc
%{_pkgconfigdir}/Qt6Graphs2DImpl.pc
%{_pkgconfigdir}/Qt6GraphsWidgets.pc
%{qt6dir}/mkspecs/modules/qt_lib_graphs.pri
%{qt6dir}/mkspecs/modules/qt_lib_graphs_private.pri
%{qt6dir}/mkspecs/modules/qt_lib_graphs2dimpl.pri
%{qt6dir}/mkspecs/modules/qt_lib_graphswidgets.pri
%{qt6dir}/mkspecs/modules/qt_lib_graphswidgets_private.pri
%{qt6dir}/modules/Graphs.json
%{qt6dir}/modules/Graphs2DImpl.json
%{qt6dir}/modules/GraphsWidgets.json

%if %{with doc}
%files -n Qt6Graphs-doc
%defattr(644,root,root,755)
%{_docdir}/qt6-doc/qtgraphs

%files -n Qt6Graphs-doc-qch
%defattr(644,root,root,755)
%{_docdir}/qt6-doc/qtgraphs.qch
%endif

%files -n Qt6Graphs-examples
%defattr(644,root,root,755)
%{_examplesdir}/%{name}
