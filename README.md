<a href="https://nheer.com/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/header-light.png">
    <img src="assets/header-dark.png" width="100%" alt="Niklas Heer, platform engineering and developer tools. Ansbach, Germany.">
  </picture>
</a>

I'm an Engineering Manager at [Tradebyte](https://www.tradebyte.com). I lead the team that builds our internal developer platform.

I wanted to tick off Markdown checklists in the terminal, so I wrote [tdx](https://github.com/niklas-heer/tdx). I wanted a programmable editor. I ended up writing the editor and the language.

My dad couldn't remember which Anno game he liked best. I tried to help him find it. [That got a little out of hand.](https://nheer.com/posts/2026/12/2026-12-15_hafenkrone/)

### Four projects to try

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://hafenkrone.heer.family/"><img src="assets/hafenkrone.jpg" width="100%" alt="Kapland's harbour, farms and red roofs, with Hafenkrone's building menu open"></a>
      <p><strong><a href="https://github.com/niklas-heer/hafenkrone">Hafenkrone</a></strong> · A peaceful city builder for my dad's iPad. A shortage of wool is quite enough trouble for one island.</p>
      <a href="https://hafenkrone.heer.family/">Play in German</a> · <a href="https://nheer.com/projects/hafenkrone/">See the island</a>
    </td>
    <td width="50%" valign="top">
      <a href="https://morrow-lang.org/#game"><img src="assets/morrow.png" width="100%" alt="Five creatures following a rule written in Morrow as they forage for food"></a>
      <p><strong><a href="https://github.com/morrow-lang/morrow">Morrow</a></strong> · A language you can embed in an app. Change one rule and see how many creatures survive 100 turns.</p>
      <a href="https://morrow-lang.org/#game">Change the rule</a> · <a href="https://youtu.be/xMgkaCNFiqE">Watch 0:55</a>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://zeile.nheer.com/#studio"><img src="assets/zeile.webp" width="100%" alt="Zeile showing the source of the file switcher beside a preview of the unsaved files filter"></a>
      <p><strong><a href="https://github.com/niklas-heer/zeile">Zeile</a></strong> · A native editor for Linux and macOS. Open the file switcher's source, change it and try it without restarting.</p>
      <a href="https://zeile.nheer.com/#studio">Try the plugin editor</a> · <a href="https://youtu.be/-THCfU3mV8U">Watch 4:35</a>
    </td>
    <td width="50%" valign="top">
      <a href="https://kindred-demo.niklas-heer.workers.dev"><img src="assets/kindred.webp" width="100%" alt="Kindred's family tree showing portraits and coats of arms for an invented royal family"></a>
      <p><strong><a href="https://github.com/niklas-heer/kindred">Kindred</a></strong> · A family tree you host yourself. Relatives can put a name to an old photograph and tell the story behind it.</p>
      <a href="https://kindred-demo.niklas-heer.workers.dev">Explore the demo</a> · <a href="https://youtu.be/UoeDqWzIjes">Watch 0:55</a>
    </td>
  </tr>
</table>

### How the projects fit together

In Zeile, change `ONLY_UNSAVED` to `true` and the file switcher hides everything you've saved. I use the same language, Morrow, for the booking rule in [Yearwood](https://nheer.com/projects/yearwood/) and the Linux recipes in [Lithra](https://nheer.com/projects/lithra/).

<a href="https://morrow-lang.org/">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/morrow-map-dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/morrow-map-light.png">
    <img src="assets/morrow-map-dark.png" width="100%" alt="Morrow powers Zeile's file switcher, Yearwood's booking rule and Lithra's Linux recipes.">
  </picture>
</a>

I built [Focal](https://github.com/niklas-heer/focal) and [Takewise](https://github.com/niklas-heer/takewise) in Rust with GPUI. I used Takewise to record the voiceovers for [Focal's film](https://youtu.be/RAGhqeU2rJ0) and [its own](https://youtu.be/6kujiHjqDhg).

### Building platforms

At Tradebyte I've led up to 26 people across three teams and grown our platform team from five engineers to eleven. In one year we brought 17 applications onto our self-service platform using AWS, Kubernetes, GitLab CI and Argo CD.

My [homelab](https://nheer.com/projects/homelab/) started with a chat app for my parents. Today it also runs my [programming language benchmarks](https://speed-comparison.vercel.app/). I use Pulumi with Python to provision the machines on Hetzner Cloud.

[My website](https://nheer.com/projects/nheer-io/) runs on Cloudflare Workers. Every three hours a Worker updates my reading, listening and project stats in D1.

### Selected writing

- [A city builder for my dad, in 1.12 billion tokens](https://nheer.com/posts/2026/12/2026-12-15_hafenkrone/)
- [Stopping rogue scripts before they run](https://nheer.com/posts/2026/12/2026-12-10_stopping-rogue-scripts-before-they-run/)
- [Why my parents use my homelab](https://nheer.com/posts/2026/09/2026-09-07_homelab-for-the-family/)

### Recent activity

<!-- activity:start -->
| On GitHub | [28 public projects](https://nheer.com/projects/) |
| :--- | :--- |
| Recent commits | [dotfiles](https://github.com/niklas-heer/dotfiles) · [Hafenkrone](https://github.com/niklas-heer/hafenkrone) · [nheer.com](https://github.com/niklas-heer/nheer.io) |
| Releases | [Zeile v1.6.0](https://github.com/niklas-heer/zeile/releases/tag/v1.6.0) · [Morrow v1.4.1](https://github.com/morrow-lang/morrow/releases/tag/v1.4.1) |
| Films | [Zeile](https://youtu.be/-THCfU3mV8U) · [Morrow](https://youtu.be/xMgkaCNFiqE) |
<!-- activity:end -->

I distribute most of my tools through [Homebrew](https://github.com/niklas-heer/homebrew-tap) or my [Arch Linux repository](https://github.com/niklas-heer/arch-repo). I manage my macOS and Linux [dotfiles](https://github.com/niklas-heer/dotfiles) with chezmoi and record engineering decisions with [vrdx](https://github.com/niklas-heer/vrdx).

[All projects](https://nheer.com/projects/) · [Writing](https://nheer.com/posts/) · [Reading](https://nheer.com/reading/) · [LinkedIn](https://linkedin.com/in/niklas-heer-b89364b8) · [YouTube](https://www.youtube.com/@NiklasHeer) · [Bluesky](https://bsky.app/profile/nheer.bsky.social) · [X](https://twitter.com/niklas_heer)
