# Neuply

All rights reserved. This page describes the screenshots in this folder. See the repository [LICENSE](../LICENSE).

Neuply is a calm iPhone helper for getting thoughts onto the page before sorting them. The screenshots show a brain dump, four groups, one next step, and a quiet timer. The character on the screens is [Pip](../08-pip/README.md).

![Approved Neuply mockup above the same screens in the iPhone simulator](assets/01-mockup-vs-app.png)

The top row is the approved mockup. The bottom row is the app in the iPhone simulator.

**Skills shown:** product design, SwiftUI interface, accessibility, privacy by design.

## What was built

The folder holds twelve screenshots. They show these screens.

| Screen | File |
|---|---|
| Mockup compared with the simulator | `assets/01-mockup-vs-app.png` |
| Hello, with Pip | `assets/02-hello.png` |
| Today | `assets/03-today.png` |
| Brain dump | `assets/04-dump.png` |
| Sorted groups and one next step | `assets/05-sorted.png` |
| Focus timer | `assets/06-focus.png` |
| Context file for an AI chat | `assets/07-context.png` |
| Prompt starters | `assets/08-prompts.png` |
| Short lessons | `assets/09-learn.png` |
| Settings | `assets/10-settings.png` |
| Today in dark mode | `assets/11-dark-mode.png` |
| Sorted screen at the largest text size | `assets/12-large-text.png` |

The visible flow is dump, then sort into Do, Ideas, Worries, and Notes, then one next step on a 5, 10, or 15 minute ring. The context screen writes an about-me note. The prompt screen offers starting points. The lessons screen says the cards are not medical advice.

## Screens

<table>
<tr>
<td width="33%" align="center"><img src="assets/02-hello.png" alt="Hello screen with Pip" width="220"><br>Pip says hello.</td>
<td width="33%" align="center"><img src="assets/04-dump.png" alt="Brain dump screen" width="220"><br>One thought per line.</td>
<td width="33%" align="center"><img src="assets/05-sorted.png" alt="Sorted groups and one next step" width="220"><br>Do, Ideas, Worries, and Notes.</td>
</tr>
<tr>
<td width="33%" align="center"><img src="assets/06-focus.png" alt="Focus timer with Pip" width="220"><br>One step and a ring timer.</td>
<td width="33%" align="center"><img src="assets/07-context.png" alt="Context file for an AI chat" width="220"><br>An about-me note to copy.</td>
<td width="33%" align="center"><img src="assets/11-dark-mode.png" alt="Today screen in dark mode" width="220"><br>The same Today screen in dark mode.</td>
</tr>
</table>

## What the write-up records

These points are the written account that came with the screenshots. This folder does not include a test log or the source.

- The app is a SwiftUI prototype. It is not on the App Store.
- A cloud simulator run recorded 33 passing tests on build 15. That was 27 unit tests and 6 tap-through tests.
- The AI rewrite is a stand-in that returns the same answer, and a test checks that.
- The captures include light mode, dark mode, and the largest text size. They are simulator screens, not a physical phone.

## Evidence in the repo

The evidence is the twelve PNG files in `assets/`. The sample text on the screens is example text.

## What this does not prove

A simulator screenshot is not a result from a physical phone. The missing test log means this page cannot show the 33 passes itself. No user study is in this folder. Neuply is a helper, not a medical tool.
