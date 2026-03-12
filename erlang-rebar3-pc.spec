Summary:	Port compiler plugin for rebar3
Name:		erlang-rebar3-pc
Version:	1.15.0
Release:	1
License:	MIT
Group:		Development/Tools
Source0:	https://repo.hex.pm/tarballs/pc-%{version}.tar
# Source0-md5:	0e38f5da19a4682aa78e078da97fbab5
URL:		https://hex.pm/packages/pc
BuildRequires:	erlang >= 2:17
BuildRequires:	erlang-rebar3
BuildRequires:	rpmbuild(macros) >= 2.035
Requires:	erlang-rebar3
%{?erlang_requires}
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%define		_enable_debug_packages	0

%description
Port compiler plugin for rebar3.

%prep
%setup -q -T -c -a 0 -n pc-%{version}
tar -xzf contents.tar.gz

%build
export REBAR_OFFLINE=1
rebar3 compile

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{_libdir}/erlang/lib/pc-%{version}
cp -rp _build/default/lib/pc/* $RPM_BUILD_ROOT%{_libdir}/erlang/lib/pc-%{version}

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc LICENSE README.md
%{_libdir}/erlang/lib/pc-%{version}
