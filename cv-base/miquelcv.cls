%% miquelcv.cls — Custom CV class for Miquel Gómez Corral
%% Compatible with both Spanish and English versions
\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{miquelcv}[2025/01/01 Miquel CV Class]

\LoadClass[10pt,a4paper]{article}

%% ─── PACKAGES ──────────────────────────────────────────────────────────────
\RequirePackage[T1]{fontenc}
\RequirePackage[utf8]{inputenc}
\RequirePackage[a4paper, top=1.4cm, bottom=1.4cm, left=1.6cm, right=1.6cm]{geometry}
\RequirePackage{xcolor}
\RequirePackage{tikz}
\RequirePackage{array}
\RequirePackage{tabularx}
\RequirePackage{multirow}
\RequirePackage{enumitem}
\RequirePackage{hyperref}
\RequirePackage{graphicx}
\RequirePackage{parskip}
\RequirePackage{microtype}
% Some extractors (pypdf, PyMuPDF) keep the fi ligature as one character,
% so "Artificial" stops matching. Set f-ligatures as plain letters.
\DisableLigatures[f]{encoding = *, family = *}
% Give every font a ToUnicode map, so a reader never has to guess letters from glyph names.
% pdfLaTeX does this by default; LuaLaTeX needs it switched on.
\ifdefined\directlua
  \protected\def\pdfglyphtounicode{\pdfextension glyphtounicode }
  \input{glyphtounicode}
  \pdfvariable gentounicode=1
\fi
\RequirePackage{lmodern}
\RequirePackage{calc}
\RequirePackage{ifthen}
\RequirePackage{etoolbox}
\RequirePackage{dashrule}
\RequirePackage{eso-pic}
\RequirePackage{fontawesome5}
\RequirePackage{accsupp}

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
  urlcolor=cvdarkblue, % darker than cvblue: small link text needs the contrast in print
  linkcolor=cvdarkblue,
  pdfborder={0 0 0}
}

%% ─── TEXT FLOW ──────────────────────────────────────────────────────────────
% Parsers match whole words: a hyphen break turns "LangGraph" into two tokens.
\hyphenpenalty=10000
\exhyphenpenalty=10000
\AtBeginDocument{\raggedright}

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

% Starred hook: draw on the timeline's own page only, or the lines repeat on page 2.
% A timeline must not run across a page break.
\newcommand{\drawtimelinelines@draw}[3]{%
  \edef\tempcolor{\csname firstdotcolor@#1\endcsname}%
  \ifx\tempcolor\dotgreentoken
    \AddToShipoutPictureBG*{%
      \begin{tikzpicture}[remember picture, overlay]
        \draw[dotgreen, line width=1.5pt] (cvdot-#1-1.center) -- (cvdot-#1-2.center);
        \ifnum#2>2
          \draw[cvlightblue, line width=1.5pt] (cvdot-#1-2.center) -- (cvdot-#1-#2.center);
        \fi
      \end{tikzpicture}%
    }%
  \else
    \AddToShipoutPictureBG*{%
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
% Title, company, date and place stay together on one line with no wide gap:
% a right-aligned date reads as a second column and text extractors detach it.
\newcommand{\cvsep}{\enspace\textperiodcentered\enspace}
\newcommand{\cventry}[6]{%
  \begin{tabular}[t]{@{}c >{\raggedright\arraybackslash}p{\dimexpr\linewidth-0.87cm\relax}@{}}
    \cvdot[#3] &
    {\textbf{#4}%
    \ifthenelse{\equal{#5}{}}{}{\textit{ #5}}%
    {\small\color{cvgray}\cvsep #1\ifthenelse{\equal{#2}{}}{}{\cvsep #2}}%
    \par\vspace{2pt} {\small #6}}%
  \end{tabular}%
  \vspace{0pt}%
}

%% ─── CONTACT LINK WITH ICON ─────────────────────────────────────────────────
% Usage: \cvlink{\faLinkedin}{LinkedIn}{https://...}{handle}
% People see icon + handle. A text reader gets the label instead of the icon
% ("LinkedIn: handle", or the icon's own name), never a junk character (measured).
\newcommand{\cvlink}[4]{%
  \BeginAccSupp{method=plain,ActualText={#2: }}{\color{cvdarkblue}#1}\EndAccSupp{}%
  \enspace\href{#3}{#4}%
}
% Repository link that closes a project description: icon and the word "Code" on one
% line, full URL in the link target.
% The label is a command so a CV in another language can rename it.
\newcommand{\cvcodelabel}{Code}
\newcommand{\cvcode}[1]{\mbox{\cvlink{\faGithub}{GitHub}{#1}{\cvcodelabel}}}

%% ─── PROJECT ────────────────────────────────────────────────────────────────
% Usage: \cvproject{name}{context or stack}{description}
\newcommand{\cvproject}[3]{%
  {\textbf{#1}}\ifthenelse{\equal{#2}{}}{}{{\small\color{cvgray}\cvsep #2}}\par
  \vspace{1pt}{\small #3}\par\vspace{6pt}%
}

%% ─── EXPERIENCE TAGS ─────────────────────────────────────────────────────────
% Chips sit close together: wider padding reads as column gaps and scatters the stack.
% Fixed text height and depth: every chip gets the same box on the same baseline,
% whether or not its word has tall letters or descenders.
\newcommand{\techchip}[1]{%
  \tikz[baseline=(chip.base)]\node (chip)[
    rounded corners=1.5pt,
    fill=cvbgright,
    inner xsep=2.4pt,
    inner ysep=1.6pt,
    text height=5pt,
    text depth=1.4pt,
    outer sep=0pt,
    text=cvdarkblue,
    font=\scriptsize
  ] {#1};\hspace{3pt}\ignorespaces
}

\newcommand{\techstack}[1]{%
  \par\vspace{0pt}%
  {\footnotesize#1}%
  \par\vspace{0pt}%
}

%% ─── BULLET LIST ─────────────────────────────────────────────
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
