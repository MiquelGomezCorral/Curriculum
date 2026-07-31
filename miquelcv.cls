%% miquelcv.cls — Custom CV class for Miquel Gómez Corral
%% Compatible with both Spanish and English versions
\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{miquelcv}[2025/01/01 Miquel CV Class]

\LoadClass[10pt,a4paper]{article}

%% ─── PACKAGES ──────────────────────────────────────────────────────────────
\RequirePackage[T1]{fontenc}
\RequirePackage[utf8]{inputenc}
\RequirePackage[a4paper, top=1.2cm, bottom=1.2cm, left=1.2cm, right=1.2cm]{geometry}
\RequirePackage{xcolor}
\RequirePackage{tikz}
\RequirePackage{array}
\RequirePackage{tabularx}
\RequirePackage{multirow}
\RequirePackage{enumitem}
\RequirePackage{fontawesome5}
\RequirePackage{hyperref}
\RequirePackage{graphicx}
\RequirePackage{paracol}
\RequirePackage{parskip}
\RequirePackage{microtype}
\RequirePackage{lmodern}
\RequirePackage{calc}
\RequirePackage{ifthen}
\RequirePackage{etoolbox}
\RequirePackage{dashrule}
\RequirePackage{eso-pic}

\usetikzlibrary{shapes.geometric, positioning}

%% ─── COLORS ─────────────────────────────────────────────────────────────────
\definecolor{cvblue}{RGB}{96, 155, 195}       % Section titles / headings
\definecolor{cvlightblue}{RGB}{194, 208, 227}       % Section titles / headings
\definecolor{cvlighterblue}{RGB}{216, 232, 250}       % Section titles / headings
\definecolor{cvdarkblue}{RGB}{56, 94, 135}    % Name
\definecolor{cvgray}{RGB}{100, 100, 100}      % Date/location text
\definecolor{cvlightgray}{RGB}{220, 220, 220} % Lines/rules
\definecolor{cvbgright}{RGB}{237, 245, 252}   % Right column background
\definecolor{dotgreen}{RGB}{123, 201, 122}      % Active/current job dot
\definecolor{dotlightgreen}{RGB}{176, 232, 162}      % Active/current job dot
\definecolor{dotgray}{RGB}{180, 180, 180}     % Past job dot

%% ─── HYPERREF SETUP ─────────────────────────────────────────────────────────
\hypersetup{
  colorlinks=true,
  urlcolor=cvblue,
  linkcolor=cvblue,
  pdfborder={0 0 0}
}

%% ─── NO PAGE NUMBERS ────────────────────────────────────────────────────────
\pagestyle{empty}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0pt}

%% ─── FONTS ──────────────────────────────────────────────────────────────────
\renewcommand{\familydefault}{\sfdefault}

%% ─── SECTION STYLE ──────────────────────────────────────────────────────────
% Section title with blue text and full-width rule underneath
\newcommand{\cvsection}[1]{%
  \vspace{6pt}%
  {\color{cvblue}\large\bfseries\MakeUppercase{#1}}%
  \vspace{4pt}%
  {\color{cvlightgray}\hrule height 0.8pt}%
  \vspace{6pt}%
}

%% ─── TIMELINE ────────────────────────────────────────────────────────────────
\newcounter{cventrycount}
\newcounter{cvlineid}

\newcommand{\cvdot}[1][cvblue]{%
  \stepcounter{cventrycount}%
  \ifnum\value{cventrycount}=1
    \expandafter\gdef\csname firstdotcolor@\thecvlineid\endcsname{#1}%
  \fi
  \begin{tikzpicture}[baseline={([yshift=-3.0pt] cvdot-\thecvlineid-\thecventrycount.center)}, remember picture]
    \ifstrequal{#1}{dotgreen}{%
      \node[circle, fill=dotlightgreen, draw=dotgreen, line width=1.2pt, inner sep=0pt, minimum size=10pt] (cvdot-\thecvlineid-\thecventrycount) at (0,0) {};
    }{%
      \node[circle, fill=cvlighterblue, draw=cvlightblue, line width=1.2pt, inner sep=0pt, minimum size=10pt] (cvdot-\thecvlineid-\thecventrycount) at (0,0) {};
    }%
  \end{tikzpicture}%
}

\newcommand{\newtimeline}{%
  \setcounter{cventrycount}{0}%
  \stepcounter{cvlineid}%
}

\def\dotgreentoken{dotgreen}

\newcommand{\drawtimelinelines@draw}[3]{%
  \edef\tempcolor{\csname firstdotcolor@#1\endcsname}%
  \ifx\tempcolor\dotgreentoken
    \AddToShipoutPictureBG{%
      \begin{tikzpicture}[remember picture, overlay]
        \draw[dotgreen, line width=1.5pt] (cvdot-#1-1.center) -- (cvdot-#1-2.center);
        \ifnum#2>2
          \draw[cvlightblue, line width=1.5pt] (cvdot-#1-2.center) -- (cvdot-#1-#2.center);
        \fi
      \end{tikzpicture}%
    }%
  \else
    \AddToShipoutPictureBG{%
      \begin{tikzpicture}[remember picture, overlay]
        \draw[cvlightblue, line width=1.5pt] (cvdot-#1-1.center) -- (cvdot-#1-#2.center);
      \end{tikzpicture}%
    }%
  \fi
}

\newcommand{\drawtimelinelines}[1][cvlightgray]{%
  \ifnum\value{cventrycount}>1
    \begingroup
      \edef\temp{%
        \noexpand\drawtimelinelines@draw{\thecvlineid}{\thecventrycount}{#1}%
      }%
      \temp
    \endgroup
  \fi
  \setcounter{cventrycount}{0}%
}

%% ─── EXPERIENCE / EDUCATION ENTRY ───────────────────────────────────────────
% Usage: \cventry{date}{location}{dot-color}{title}{company}{description}
\newcommand{\cventry}[6]{%
  \begin{tabular}[t]{@{}c p{12.1cm}@{}}
    \cvdot[#3] &
    {\small\textbf{#4}%
    \ifthenelse{\equal{#5}{}}{}{\textit{ #5}}%
    \hfill {\small\color{cvgray}#2, \textit{\small #1}}%
    \par\vspace{2pt} {\footnotesize #6}}%
  \end{tabular}%
  \vspace{0pt}%
}

%% ─── EXPERIENCE TAGS ─────────────────────────────────────────────────────────
\newcommand{\softskills}[1]{%
  \par\vspace{0pt}%
  {\scriptsize\color{cvgray}#1}%
  \par\vspace{0pt}%
}

\newcommand{\techchip}[1]{%
  \tikz[baseline=(chip.base)]\node (chip)[
    rounded corners=1.5pt,
    fill=cvbgright,
    inner xsep=4pt,
    inner ysep=0pt,
    minimum height=2.7ex,
    align=center,
    outer sep=0pt,
    text=cvdarkblue,
    font=\scriptsize
  ] {#1};%
}

\newcommand{\techstack}[1]{%
  \par\vspace{0pt}%
  {\footnotesize#1}%
  \par\vspace{0pt}%
}

%% ─── CONTACT ITEM ───────────────────────────────────────────────────────────
\newcommand{\contactitem}[2]{%
  {\small\textbf{#1}}\newline
  {\small #2}\par\vspace{4pt}%
}

%% ─── RIGHT SECTION TITLE ────────────────────────────────────────────────────
\newcommand{\rightsection}[1]{%
  \vspace{16pt}%
  {\color{cvblue}\normalsize\bfseries\MakeUppercase{#1}}%
  \vspace{2pt}%
  {\color{cvlightgray}\hrule height 0.6pt}%
  \vspace{4pt}%
}

%% ─── BULLET LIST (right column) ─────────────────────────────────────────────
\newenvironment{cvlist}{%
  \begin{itemize}[leftmargin=1em, itemsep=1pt, topsep=0pt, parsep=0pt]
  \small
}{%
  \end{itemize}
}

%% ─── SKILLS ROW ─────────────────────────────────────────────────────────────
% \skillrow{Level}{techs...}
\newcommand{\skillrow}[2]{%
  \textbf{\small #1:} {\small #2}\par\vspace{2pt}%
}
