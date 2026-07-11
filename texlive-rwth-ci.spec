%global tl_name rwth-ci
%global tl_revision 78586

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.2
Release:	%{tl_revision}.1
Summary:	LaTeX templates using CI of RWTH Aachen University
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/rwth-ci
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/rwth-ci.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/rwth-ci.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/rwth-ci.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
The RWTH-CI-Bundle is the official LaTeX bundle of RWTH Aachen
University to use their Corporate Identity within LaTeX.

