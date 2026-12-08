<p align="center">
  <a href="https://nheer.com">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
      <source media="(prefers-color-scheme: light)" srcset="assets/header-light.png">
      <img src="assets/header-dark.png" width="100%" alt="Niklas Heer: Less friction. More building. Engineering Manager at Tradebyte and developer tools maker.">
    </picture>
  </a>
</p>

<p align="center">
  <a href="https://nheer.com">Website</a> ·
  <a href="https://nheer.com/projects">Projects</a> ·
  <a href="https://nheer.com/posts">Writing</a> ·
  <a href="https://nheer.com/reading">Reading</a> ·
  <a href="https://www.youtube.com/@NiklasHeer">YouTube</a> ·
  <a href="https://bsky.app/profile/nheer.bsky.social">Bluesky</a> ·
  <a href="https://twitter.com/niklas_heer">X</a>
</p>

I lead Platform Engineering at [Tradebyte](https://www.tradebyte.com), where we build an Internal Developer Platform to help engineering teams ship software with less friction.

Outside work, I build open-source tools with a shared shape: **local-first, one binary, plain files you can read in Git, and usable by people and coding agents alike.** I like small, focused utilities. This occasionally escalates into building a shell, or a programming language.

### Start here

<table>
  <tr>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/niklas-heer/focal">Focal</a></strong><br/>
      Review Markdown and agent edits in a calm, native Mac editor you open from the terminal. Word-by-word diffs, review notes and untouched file saving.<br/>
      <sub><a href="https://youtu.be/RAGhqeU2rJ0">Watch 55s film</a> · <a href="https://nheer.com/projects/focal/">Project page</a></sub>
    </td>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/niklas-heer/tdx">tdx</a></strong><br/>
      Tick off your <code>todo.md</code> checklists from the terminal with Vim-style keys, sections, filters and scriptable JSON. Your tasks stay plain Markdown.<br/>
      <sub><a href="https://youtu.be/Z2-yN1zXzK4">Watch 59s film</a> · <a href="https://nheer.com/projects/tdx/">Project page</a></sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/niklas-heer/sceno">Sceno</a></strong><br/>
      Declarative architecture diagrams in KDL that people and agents can validate and fix. Exports SVG, PNG, PDF, HTML and slide decks.<br/>
      <sub><a href="https://nheer.com/projects/sceno/">Project page</a> · <a href="https://nheer.com/posts/2026/07/2026-07-19_diagrams-that-explain-themselves/">Read the story</a></sub>
    </td>
    <td width="50%" valign="top">
      <strong><a href="https://github.com/niklas-heer/kindred">Kindred</a></strong><br/>
      A self-hosted family tree the whole family can share and add to: portraits, stories, photographs, a daily quiz and printable books.<br/>
      <sub><a href="https://youtu.be/UoeDqWzIjes">Watch 55s film</a> · <a href="https://kindred-demo.niklas-heer.workers.dev">Live demo</a> · <a href="https://nheer.com/projects/kindred/">Project page</a></sub>
    </td>
  </tr>
</table>

### Coding agents & developer workflows

| Tool | What it solves |
| :--- | :--- |
| [**Morrow**](https://github.com/morrow-lang/morrow) | Tiny, statically typed, sandboxed language you can embed in 17 host languages or run as capability-gated scripts and typed configs. Static permission audits, stepped execution and bit-for-bit replay. ([Site](https://morrow-lang.org) · [Playground](https://morrow-lang.org/playground)) |
| [**Slateyard**](https://github.com/niklas-heer/slateyard) | Coordinate parallel coding agents locally with expiring task leases, isolated Git worktrees and sandboxed Lua automations. |
| [**Latchrun**](https://github.com/niklas-heer/latchrun) | Give approved commands scoped secrets from 1Password or `pass` without handing agents the vault. Replay-safe. |
| [**vrdx**](https://github.com/niklas-heer/vrdx) | Engineering decision records in Markdown with stable IDs, explicit replacement chains, a local dashboard and agent context. |
| [**repot**](https://github.com/niklas-heer/repot) | Keep every Git checkout organised, current and portable: parallel status, fast-forward-only sync and an inline fuzzy picker. |
| [**Sceno**](https://github.com/niklas-heer/sceno) | Architecture diagrams in KDL with layout diagnostics and fix hints that agents can check in a loop. |

### Terminal, shell & desktop craft

| Tool | What it solves |
| :--- | :--- |
| [**tdx**](https://github.com/niklas-heer/tdx) | Fast terminal todo manager for plain Markdown files, with Vim keys and `jq`-ready JSON output. |
| [**zdeck**](https://github.com/niklas-heer/zdeck) | Fish-style completions, Up-key history recall and a fuzzy file picker wrapped around your real `.zshrc`. |
| [**Focal**](https://github.com/niklas-heer/focal) | Native macOS Markdown editor written in Rust on GPUI. Live rendering, diagrams in place and review notes for agents. |
| [**Kipferl**](https://github.com/niklas-heer/kipferl) | Write small CLI apps in a PocketPy Python subset and ship them as one standalone native executable. |
| [**Quirl**](https://github.com/niklas-heer/quirl) | A Rust shell that keeps your Bash habits, adds Nushell-style typed data pipelines and embeds Lua. |
| [**Keywink**](https://github.com/niklas-heer/Keywink) · [**Omarchy**](https://github.com/niklas-heer/omarchy-keywink) | Press one shortcut, then single keys to launch apps and actions on macOS or Omarchy Hyprland. Shared JSON config. |

### Self-hosted apps, media & off the clock

- [**Sideporch**](https://github.com/niklas-heer/sideporch): self-hosted team chat in one Rust binary and one data directory, with Slack import and Lua automations. ([Live demo](https://sideporch-demo.fly.dev))
- [**Takewise**](https://github.com/niklas-heer/takewise): record voiceover to picture on a Mac with a timed teleprompter and local `whisper.cpp` take checks. ([59s film](https://youtu.be/6kujiHjqDhg))
- [**speed-comparison**](https://github.com/niklas-heer/speed-comparison): one π calculation across 75 implementations, with pinned toolchains and raw samples. ([Interactive site](https://speed-comparison.vercel.app/))
- [**Shoalow**](https://shoalow.fly.dev): a deep-sea card game for 2 to 10 players in the browser, with bots.
- [**Overhead Overdrive**](https://overhead-overdrive.vercel.app): a 3D overhead-projector racing game set in my old school. ([The story behind it](https://nheer.com/posts/2026/09/2026-09-04_projector-racing/))
- [**Spokn**](https://github.com/niklas-heer/spokn-tts): a macOS text-to-speech panel with karaoke-style highlighting. Swift and AppKit, no cloud.

Most CLI tools and macOS apps install from [**homebrew-tap**](https://github.com/niklas-heer/homebrew-tap) (`brew tap niklas-heer/tap`) or my signed [**`[nheer]` Arch / Omarchy repo**](https://github.com/niklas-heer/arch-repo). Every project has pictures, short films, write-ups and live stats at [**nheer.com/projects**](https://nheer.com/projects).

### Usually within reach

**Building tools:** Rust · Go · Python · TypeScript · Swift · Lua<br/>
**Building platforms:** AWS · Docker · Kubernetes · [dotfiles](https://github.com/niklas-heer/dotfiles)<br/>
**Away from the keyboard:** [A book](https://nheer.com/reading). Often followed by another book.
