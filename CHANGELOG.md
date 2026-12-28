# Changelog

## v1.1.22

### Fixed
- **Large Whole-Number JSON Serialization (`#6`):** Restored the AVM2 `json.rs` patch in Mugetsu 3.0.0 so whole numbers >= `2^28` (such as `CharItemID`) serialize without `.0` and `Event` built-in getters are skipped cleanly — fixing `world.myAvatar.houseitems`, inventory/bank parsing, and Auto class selection.
- **Game HTTP Timeouts:** Restored 15s connect / 30s read timeouts in `frontend-utils/src/backends/navigator.rs` so stalled AQW login/API requests fail cleanly instead of hanging.
- **Release Metadata & Patch:** Updated `mugetsu-base.txt`, `build-info.txt`, and `patches/skua.patch` for Mugetsu 3.0.0.

Update from v1.1.x through **Manager → Updater**. If you use v1.0.53 or earlier, download the Windows ZIP and extract it into a separate folder.


## v1.1.21

### Updated
- **Mugetsu 3.0.0 (Ruffle 0.8.0):** Upgraded the built-in renderer to Mugetsu 3.0.0 — bringing 1.2–3x higher frame rates, 20–30% lower RAM and VRAM usage, smooth scrolling menus with frame interpolation, Windows audio device switching, download retries, and graphics driver crash recovery, with VibeSkuffle's Skua bridge and right-click Graphics API menu (`Auto`, `Vulkan`, `DirectX 12`, `OpenGL`) integrated.

### Fixed
- **Army Queue Multi-Squad Transition:** Isolated each Army Queue squad into its own `--host-instance` with `--unattended` and bounded `Logout()` wait on script exit so Squad 2+ starts reliably after Squad 1 finishes.
- **Right-Click Context Menu Crash:** Fixed an out-of-bounds panic in Mugetsu 3.0.0's right-click menu when Graphics API was set to `Auto`.
- **Windows Sandbox / Software GPU Reset Hints:** Added staging belt mapping failure hints (`staging belt`, `Failed to get mapped range`) to GPU reset handling.

Update from v1.1.x through **Manager → Updater**. If you use v1.0.53 or earlier, download the Windows ZIP and extract it into a separate folder.


## v1.1.20

### Fixed
- **Member Accounts on Full Servers (Artix):** Fixed `IsServerBlacklistedForRelogin` and `GetBlacklistReason` in `ScriptServers.cs` so full-server filtering (`PlayerCount >= MaxPlayers`) only applies to non-member accounts, allowing Membership accounts to join full servers like `Artix` when launching or auto-relogging.

Update from v1.1.x through **Manager → Updater**. If you use v1.0.53 or earlier, download the Windows ZIP and extract it into a separate folder.


## v1.1.19

### Fixed
- **Mugetsu Display Refresh Crash:** Fixed `Request::Refresh` in Mugetsu (`app.rs`) to settle the render and present threads before reconfiguring the GPU surface when restoring from minimized or switching back to a hidden tab — preventing `wgpu` crashes and black-screen relogins on laptops and multi-client setups.

### Improved
- **Manager Update Notification:** Made the Manager update toast and banner stand out with a high-contrast emerald green highlight.

Update from v1.1.x through **Manager → Updater**. If you use v1.0.53 or earlier, download the Windows ZIP and extract it into a separate folder.


## v1.1.18

### Fixed
- **Tab Switching, Minimize & Grid View Stability:** Moved background throttle and visibility updates out of the synchronous `WndProc` handler onto the UI dispatcher with coalescing, rate-limited background memory trimming to at most once per minute instead of every tab switch, and removed an async `SWP_SHOWWINDOW` / `SW_HIDE` race on minimize — preventing 0 FPS stalls, black-screen crashes, and unexpected relogins across multi-client sessions.

Update from v1.1.x through **Manager → Updater**. If you use v1.0.53 or earlier, download the Windows ZIP and extract it into a separate folder.


## v1.1.17

### Fixed
- **Built-in Wiki & Website Sidebar:** Restored `RegisterWebsitePanel()` and `DisposeWebsitePanel()` lifecycle hooks in the client window so in-game wiki and website links open the sidebar again.
- **Advanced Skills Rule Editor:** Replaced the read-only property grid in the skill rule editor dialog (`Edit Selected Skill`) with editable controls (`Use Rule`, `Skip`, `Wait`, `Health`, `Mana`, `Party HP`, and `Aura` with `#` stacks / `s` seconds remaining toggle).

Update from v1.1.x through **Manager → Updater**. If you use v1.0.53 or earlier, download the Windows ZIP and extract it into a separate folder.


## v1.1.16

### Added
- **Application Volume Bar** in the client toolbar with a mute toggle, slider, and volume percentage readout. Adjusts audio for that client and its game/browser processes and remembers your volume and mute state across restarts.
- **Auto-Mute Headless Tabs** (on by default; right-click the volume bar to toggle). Tabs automatically mute when entering Headless Mode or Auto Headless and restore your previous volume when shown again.
- **Manager Update Notifications:** The Manager now checks GitHub in the background on startup and shows a toast and banner with a **View Update** shortcut when a new VibeSkuffle release is available.
- **Aura Time Remaining (`s`)** option in Advanced Skills (toggle between `#` stacks and `s` seconds remaining on Single Aura and Multi-Aura rules).

### Fixed
- **Keep game proportions** in Toolbar Fullscreen now remembers its toggle state across launches instead of resetting to off.
- **Deleted hotkeys stay deleted:** Removing or unbinding default hotkeys in Options → Hotkeys no longer brings them back on the next restart.
- **Saved target FPS (`Set FPS`)** in Options → Game is now re-applied after login instead of reverting to the default frame rate.
- **Advanced Skills editing:** Clearing or typing in numeric skill rule fields (Timeout, Health, Mana, Party HP, Wait) now overwrites the existing value cleanly without snapping back, and saving an edited skill set refreshes the Saved Skills list on the UI thread.
- Clarified **UI Animation Frame Rate** vs. game **Set FPS** and Mugetsu's **Frame interpolation** in Options.

Update from v1.1.x through **Manager → Updater**. If you use v1.0.53 or earlier, download the Windows ZIP and extract it into a separate folder.


## v1.1.15

- Open the built-in AQW Wiki Enhanced popup for instant search, item ownership, hover previews, Armory and farm goals.
- The popup syncs each character's inventory and bank, shows the synced character name, and hides the name in Streamer Mode.
- The wiki article and popup reflow as the sidebar resizes. Short windows can scroll through the popup.
- Use **Keep game proportions** in Toolbar Fullscreen with the wiki sidebar open or closed.

AQW Wiki Enhanced is by Chaos Eye and contributors. [Upstream project](https://github.com/60GHz/aqw-wiki-enhanced)

Update from v1.1.x through **Manager → Updater**. If you use v1.0.53 or earlier, download the Windows ZIP and extract it into a separate folder.


## v1.1.14

- Open AQW wiki links, character pages, and other game website links in a resizable sidebar. Wiki and character pages adapt to narrow panes. Use **Open in browser** to open the current page in your default browser.
- The sidebar has **Back** and **Forward** buttons. Hold either button to jump directly to a page in its history. **Ctrl + mouse wheel** shows the current zoom percentage.
- **Toolbar Fullscreen** (`Ctrl + Shift + F11`) keeps the VibeSkuffle toolbar visible while hiding the Windows taskbar, title bar, and account tabs. **Exit fullscreen** returns to the window. With the sidebar open, turn on **Keep game proportions** to fit the game without stretching it.
- Streamer Mode displays **VibeSkuffleUser** above the character and in the portrait.

Update from v1.1.x through **Manager → Updater**. If you use v1.0.53 or earlier, download the Windows ZIP and extract it into a separate folder.

## v1.1.13

- Fixed a crash when opening **Cosmetics** again after closing it. The catalog now waits for the window to load before sorting and updating pagination.
- **Load…** in the Plugins window now opens `%APPDATA%\VibeSkuffle\plugins`. VibeSkuffle loads its bundled plugins from the install folder and its user-installed plugins from its own AppData folder.
- Use **Import from VibeSkua…** to bring over a selected plugin and its saved options from the old shared folder. Import keeps existing VibeSkuffle options and uses the bundled DLL for plugins that ship with VibeSkuffle.

Update from v1.1.x through **Manager → Updater**. If you use v1.0.53 or earlier, download the Windows ZIP and extract it into a separate folder.

## v1.1.12

- Set the default graphics API in the Manager's **Accounts** tab before launching the game. The setting applies to new game windows and saved per-account choices still take precedence.
- **Automatic** is the default for fresh installs. It starts with Vulkan on AMD Radeon and DirectX 12 on other Windows adapters. If you already have a graphics setting, select **Automatic** in Manager to switch to GPU-based selection.
- The right-click **Graphics API** menu can switch to Vulkan, DirectX 12, or OpenGL in tabs opened without a saved account. The choice lasts until the tab closes. Tabs launched with a saved account still save the choice per account.
- The tab host now shows a timeout if a game window takes more than 30 seconds to open. Startup dialogs no longer count as game windows, and other queued launches can continue while a slow tab is still starting.

Update from v1.1.x through **Manager → Updater**. If you use v1.0.53 or earlier, download the Windows ZIP and extract it into a separate folder.

## v1.1.11

- Fixed a client crash on opening the ButlerV5 roster. The roster now adds the **Stop following** button once and handles roster-opening errors on the UI thread.
- Rebuilt the Windows package with local build paths removed from the shipped binaries.

Update through **Manager → Updater** from v1.1.0 or v1.1.1. For v1.0.53 and earlier, download the ZIP and extract it into a separate folder.

## v1.1.1

- Fixed a crash when opening Mugetsu’s right-click menu with automatic graphics selected. The menu now displays **Automatic** and leaves the explicit graphics API choices available.

## v1.1.0

### Added

- **Quick Account Launch** in the client tab bar. Press `Ctrl+Shift+L` to find and launch accounts or groups into tabs or separate windows. Accounts already running or launching are skipped.
- **Per-account scripts** in the Manager. Assign a script or inherit the Manager default. The Manager flags an assigned file that goes missing.
- **Manager Task Scheduler** with recurring and daily jobs, ordered script queues, optional client restarts between scripts, and run history.
- **OMNISCOPE** for live game telemetry and searchable game data. FFDec now includes a portable Java 21 runtime.
- **Auto Anti-Lag** for background tabs, with an option to restore visuals when a tab is shown again.

### Fixed

- Runtime-listed quest and script drops get inventory-pickup priority over automatic AC banking and non-AC rejection.
- Manager batches use the server selected when you click Start. An eligible selected server gets the first attempt, with fallback available after an unsuccessful attempt.
- The renderer detects output-device changes and attempts to reopen audio while preserving its mixer.
- The Manager opens larger and remembers its size, maximized state, tag visibility, and Accounts grid layout.
- Replaced the monocle with shutter shades on Windows executables, tray icons, and custom title bars. The Manager uses magenta and the client uses neon green.

### Updated

- **VibeSkua 2.1.6 and Avalonia 12.** Includes the expanded hotkey editor, configurable server-latency indicators, and updates to notifications, gameplay stats, inventory tools, quest loading, ButlerV5, and Android Remote desktop integration.
- **Mugetsu 2.0.3 with the VibeSkuffle bridge.** Includes upstream fixes for frame interpolation, visual effects, high-resolution room colors, and DX12 capture.
- **Watch Dog.** The upstream watchdog handles general script stalls when enabled. VibeSkuffle’s login recovery, empty-room recovery, and Rescue Allies remain available.

### Installation and verification

Extract v1.1.0 into a separate folder. The v1.0.53 updater rejects the new Java and FFDec file paths.

The Astral Ephemerite Essence farm, the Artix/Swordhaven launch scenario, and audio switching across physical and virtual devices still need live verification. Crowd Mode and full Auto Anti-Lag coordination with CoreBots and Butler remain open.

## v1.0.53 (2026-11-08) - empty-room fix that actually triggers

- The Watch Dog's empty-room rule from v1.0.52 never fired for the reported case: the character counted as loaded while the room had no monsters. It now also treats a map with no monsters at all as empty: after 90 seconds with a script running it jumps to the current cell, twice, and the third time rejoins the room if the character is not loaded. The Watch Dog logs when it first suspects an empty room. `SKUA_EMPTY_ROOM_SECONDS` still sets the time (0 = off). Thanks to Ramon Douglas for the video. See the [release notes](docs/RELEASE-v1.0.53.md).

## v1.0.52 (2026-11-08) - empty-room fix and Skip Cutscenes

- **Watch Dog empty-room rule:** when a script is running but the character stays "not loaded" in its room for 90 seconds (no avatar, no monsters: a rare AQW load glitch, often after "Please slow down. Last action was too soon!"), it jumps to the current cell, the same fix as Jump > Current by hand, then joins the room again, three tries. `SKUA_EMPTY_ROOM_SECONDS` sets the time, 0 = off. Thanks to Ramon Douglas for the report.
- **Skip Cutscenes** no longer leaves the world hidden after a cutscene (it looked like Lag Killer turning itself on). See the [release notes](docs/RELEASE-v1.0.52.md).

## v1.0.51 (2026-11-08) - memory restart switch and 8192 MB default

- New **Memory** tab in the Watch Dog window: a switch to turn the game window's memory restarts off completely (the memory limit and the "PC low on RAM" rule), for PCs with little RAM that would rather run at 100% memory use than be restarted and logged back in. Saved as `SKUA_MEMORY_LIMIT_MB=off` in `ruffle-options.txt` (also `myalt: SKUA_MEMORY_LIMIT_MB=off` for one account); it takes effect within about 30 seconds.
- The default memory limit is now **8192 MB** (4000 MB in v1.0.5, 1650 MB in v1.0.4). A window that stops answering is still restarted. See the [release notes](docs/RELEASE-v1.0.51.md).

## v1.0.6 (2026-11-08) - hotfix: 8192 MB memory restart (never published; included in v1.0.51)

- The game window now restarts for memory at **8192 MB** (4000 MB in v1.0.5, 1650 MB in v1.0.4), so busy windows are no longer restarted and logged back in over and over. `SKUA_MEMORY_LIMIT_MB` still overrides it. Nothing else changed since v1.0.5. See the [release notes](docs/RELEASE-v1.0.6.md).

## v1.0.5 (2026-11-07) - 4000 MB memory restart, Accept AC Drops, Watch Dog rescue changes and Game-Only Full Screen

- The game window restarts for memory at 4000 MB (it was 1650 MB in v1.0.4, which restarted busy windows about every 30 minutes and logged the account back in each time); `SKUA_MEMORY_LIMIT_MB` still overrides it.
- Accept AC Drops no longer asks again and again for drops the server refuses (full stacks, items already owned or in the bank): they are rejected, like in Pickup AC Drops And Send To Bank. Banking no longer stops after three pickups of the same item.
- Watch Dog, with changes from Noxus2k-AQW (GitHub discussion #2): an Accounts tab with Can help and Request help, optional helper cooldown, helper death limit, helpers use their CoreBots Boss class and gear (switchable), rescue calls survive the caller's death and last until it leaves the map, and a hold limit.
- New Game-Only Full Screen (Shift+F11). The release ZIP now has only the two exes at the top and everything else in `source`. See the [release notes](docs/RELEASE-v1.0.5.md).

## v1.0.4 (2026-11-03) - VibeSkua 2.1.2, Calendar, Game Size and 1650 MB memory restart

- Updated to VibeSkua 2.1.2 (`d622a57`): redesigned Army Control Map Travel with presets and history, Army Queue drag-and-drop, Relogin Fallback and Relogin Watchdog options, script downloads at startup, redesigned Search Scripts and Scheduler, Junk Items filters and quantities, and refused drops staying listed until accepted.
- New Calendar window (Tools & Helpers) with daily and weekly reset countdowns and the AQW boosts; new Game Size button and Grid View layout button; follow groups in the tab strip; Account drop-downs in the Script Loader and CoreBots options.
- The game window restarts at 1650 MB of memory (was 6000 MB), out of combat, at most once per 30 minutes; `SKUA_MEMORY_LIMIT_MB` still overrides it.
- Watch Dog relogs "One Time Quest Only" spam; Pickup AC Drops And Send To Bank is faster and skips AC drops the bank already holds; Army Control counts accounts with no script as "none"; the Updater page scrolls. See the [release notes](docs/RELEASE-v1.0.4.md).

## v1.0.3 (2026-10-30) - Grid View start option, toasts, Auto Headless and account switcher

- New Manager option **Open Grid View when starting 2 or more accounts** (off by default); Start All, Start Selected, groups and the "in new window" starts open the client window in Grid View when they launch two or more accounts.
- Manager toasts: short messages that need no answer slide in at the bottom right instead of an OK dialog; failures stay longer with a red bar. Long or multi-line messages stay dialogs.
- Game options get a **Headless** tab with Auto Headless (background tabs, Grid View counts as showing, minimized window, showing a tab ends headless) and an account drop-down with Save/Cancel for per-account options.
- `Ctrl+K` command palette, `F11` borderless full screen (also a hotkey action), Grid View tiles keep the game's proportions, Login All skips clients already in game.
- Watch Dog notices band under the tab strip with amber and red tab icons; Army Control shows whether every client has the same script loaded; Army Queue squads can be reordered by dragging.
- Server list shows coloured ping and a loading placeholder; Reset Scripts renames the Scripts folder instead of deleting it.
- Window titles and the updater use VibeSkuffle's own version number; scripts still see the upstream VibeSkua version.
- Fixed a garbled dash in the Rescue Allies "Live rescue status unavailable" text. See the [release notes](docs/RELEASE-v1.0.3.md).

## v1.0.2 (2026-10-28) - Quality of life, VibeSkua 2.1.1 and Mugetsu 1.6.0

- Watch Dog shows live requester and helper status, death and timer progress, and per-requester cooldowns; the built-in and standalone native UI use the same format.
- Watch Dog restarts a script that VibeSkua's own re-login left stopped, with a grace period, no restart after a manual stop, the existing restart limits, and a log line naming the path used.
- Minimizing no longer leaves a "pillar" of the clients on the desktop (child windows are hidden on minimize).
- *Reject Non AC Drops* and *Pickup AC Drops And Send To Bank* moved to Drops & Looting. Saved settings are unchanged.
- ButlerV5 gets a **Release everyone** button that releases every butler of every account (two clicks to confirm).
- Script Loader's loaded-script card has a right-click menu to open the folder or copy a sanitized path and the script's SHA256. Army Misc Options tooltips show per-account On/Off/missing-report counts.
- Manager -> Updater -> Preview Support Report: a reviewable, allowlisted summary you can copy or save. Nothing is uploaded.
- Client updates default to stable releases; *Include preview releases* is an explicit saved choice and never downgrades.
- Launches have saved 0-60 second spacing and a Cancel Remaining Launches button; Army Queue keeps its own delay.
- Updated to VibeSkua 2.1.1 (`a3c8cac`) and Mugetsu 1.6.0. See the [release notes](docs/RELEASE-v1.0.2.md).

## v1.0.1 (2026-10-26) - Script compatibility hotfix and renderer improvements

- Restored Flash-compatible XML text escaping for Ruffle callback string results. Inventory/bank checks can recognize encoded item names such as `Crag &amp; Bamboozle`, fixing a cause of Leery Exchange selecting the birthday-pet fallback instead of the Crag route. Outgoing arguments and event values remain raw; script files are unchanged.
- Headless mode suppresses redraw/interpolation wake-ups and restores a fresh picture when shown. GPU admission runs before bitmap-cache updates, with completion-aware tracking and paced retries during loading and gameplay. Synchronous offscreen work retains its backpressure; memory cleanup uses a bounded GPU wait.
- Added optional headless spare-texture budgets, command-segment thresholds, and p95/p99 diagnostics. Worker/visible-memory defaults remain unchanged. Fixed the serial-tessellation switch for rescaled shapes.
- Validation: 27 script-text checks, seven renderer policy/queue checks, native 1/4/9-window comparisons, bridge tests and private-room combat/headless smoke tests. Package integrity is verified by the actual updater. Full Leery gameplay requires pet-owner confirmation; an early unexplained nine-window test exit and pre-existing DXGI shutdown reports remain documented. No overnight/cross-hardware guarantee. See [release notes](docs/RELEASE-v1.0.1.md) and [renderer measurements](docs/RENDERER-PERFORMANCE.md).

## v1.0.0 (2026-10-26) — Stable

- Army option changes publish their confirmed state immediately and notify the tab host to refresh without waiting for either polling interval. Periodic reporting/refresh remains as a fallback; account confirmations are still required before Pending clears.

- Fixed Options → Watch Dog showing only a title: registered WatchDogViewModel with its view in the application's templates and added the missing shield menu icon. Regression coverage now opens it through the actual menu command and WindowService.

- Updated the upstream base to VibeSkua 2.1.0 plus main through `630c952`, retaining Ruffle, tab/grid order, per-account controls, AC banking, script-folder defaults, Butler isolation and the independent Manager updater.
- Added Options → Watch Dog with Rescue Allies and Rescue Settings tabs. Shared rescue delay and death count are adjustable, defaulting to 15 minutes or 10 deaths. Existing settings migrate without changing switches or exclusions.
- Reorganized Current Drops into six equal-size buttons in three paired rows, with consistent icons and spacing.
- Added Download / Update UltrasLW in Search Scripts: fresh GitHub download every click, archive validation, folder-only replacement, rollback, concurrent-install protection and searchable installed scripts.
- Added actual account-state feedback to Army Control → Misc Options: green On, red Off, amber Mixed/Pending, gray Unknown; added Aggro Monsters. Changes target all accounts in the host.
- Packaging includes the Manager dependency manifest and the new upstream animation dependency.

- Fixed rescue returns to the helper's own house using AQW's house command; normal map transfers cannot enter house rooms.

Validation: 68 rescue checks, 19 installer/army-feedback checks, 33 updater/drop/Butler/context-label regression checks, and 4 immediate-report checks pass. The actual Options menu/WindowService path resolves the Watch Dog view correctly. Actual rendered client views verify uniform drop buttons at 420/620 px, the built-in settings tab, and a two-tab native Avalonia plugin window with bidirectional settings synchronization. Saved-account private-room idle rescue, real combat, return to its starting house and remaining idle pass. The clean reconstructed upstream client builds. Full native WPF interaction, multiple real-account Army commands and overnight runs remain manual checks.


## v1.0.0-beta9.5 (2026-10-25) - shared Rescue Allies and idle helpers

- Shared Rescue Allies master switch across updated Watch Dog and VibeSkuffle clients, with live control updates.
- Separate saved per-account helper eligibility; excluded accounts can still receive help.
- Idle logged-in accounts can rescue without a running/loaded script.
- Preserve script state: pause/resume the same run where supported, keep paused scripts paused, restart only an original running script on older Skua hosts, and return idle helpers idle.
- Respect manual stops, new scripts, logouts, account/server changes and manual combat stops.
- Restore original room/cell and combat preferences; exact-room transfers work between private rooms of the same map, with bounded retries for transfer cooldowns.
- Shared preferences use atomic writes, a cross-process mutex, file notifications and polling fallback. Defaults: master off, account eligibility on.
- Prevent stale bulk game-option snapshots from changing shared rescue preferences.
- Keep legacy watchdog recovery aware of a script temporarily stopped for rescue; clean old calls on account changes.
- Fixed packaging so an older Manager dependency cannot overwrite the newer client dependency.

Validation: 43 targeted rescue checks, 31 existing regression checks, client/Manager builds and a Watch Dog build against Skua 1.4.5 interfaces pass. Actual saved-account idle rescue joined a private room, killed a real monster, returned to its exact original private room and remained idle. Full stock-client game co-loading and native WPF rescue-window interaction have not been exercised in this session.


## v1.0.0-beta9 (2026-10-25)

**VibeSkuffle v1.0.0-beta9** brings VibeSkua 2.0.9, better control of drops, a more useful grid view, persistent Butler assignments, and a VibeSkuffle-specific client updater.

### VibeSkua 2.0.9 + Cosmetics

- Updated from VibeSkua 2.0.7 to **2.0.9**, including upstream main fixes through `d71afc9`.
- Bundled the new **Cosmetics** plugin by NinjaXz and Lord Exelot: preview cosmetic appearances and manage saved outfit loadouts. These are visual changes; they do not give you ownership of an item.
- Included upstream fixes for quest registration and processing, scheduler cancellation and playlist saving, script start/stop controls, script downloads, the property-grid collection viewer, and runtime helpers.
- Included upstream improvements to tray hiding/restoration, tab startup queues, grid positioning, and graceful client shutdown to reduce ghost tray icons.

### Automatic AC banking and better drop controls

- **Options → Game → Drops & Looting → Pickup AC Drops and Send to Bank** is a saved toggle that works even when no script is running.
- The existing **Current Drops → Pickup AC Only and Send to Bank** button stays right where it was.
- AC acceptance and banking wait until the player is out of combat. The banking transaction suppresses new attacks/skills, rechecks combat, waits for inventory acknowledgement, and uses bounded retries instead of repeatedly hammering the same drop.
- Pending transfers stay tied to the current login session so a logout or account change cannot carry old work into the next session.
- Added **Reject Non-AC Drops** as a saved automatic option.
- Added **Reject All** and **Reject All Except AC** to Current Drops. Rejection can happen during combat.
- Current Drops refreshes as automatic actions remove items and shows the banking status.

### Tabs and grid view

- **Drag account tabs to reorder them.** Grid view follows the same order, and the order is saved for later launches.
- The dragged tab fades while moving, with an accent marker showing whether it will land before or after another tab.
- Reordering in grid view keeps grid view active.
- Replaced the garbled characters beside usernames with a proper close icon and tooltip.

### Per-account right-click controls

Right-click the game to control that account without leaving grid view:

- **Start / Stop Script**.
- **Headless** and **Lag Killer** toggles.
- **Restart Client**, keeping its login and script.
- A script information row above Start/Stop: **Running: filename**, **Selected: filename**, or **No script selected**. Long names show their full text on hover.

The headless overlay has account controls and the script-name display too.

### ButlerV5: keep the assignment through interruptions

- Followers retain their master assignment when the master temporarily disappears, instead of abandoning it after a short offline window.
- Saved follower assignments restore after a client restart or login. Explicit stops, releases and declined orders remain respected.
- Master rosters no longer expire simply because more than 30 minutes have passed.
- Account changes clear the previous account's assignment state; disabling/re-enabling Butler preserves the saved assignment.
- VibeSkuffle loads its own bundled ButlerV5 directly, rather than overwriting the shared plugin copy used by another client. Script compilation references that same bundled version.
- Added guards around VibeSkuffle-specific login/server features for stock hosts. Full mixed-client following still needs more testing; this is not a claim that every Skua/VibeSkua combination is verified.

### Manager and updates

- **Manager → Updater now checks VibeSkuffle's GitHub releases** for client updates, including beta versions. It no longer points the client updater at upstream VibeSkua.
- Updates verify the application file hashes, stage the replacement, and keep rollback copies if installation fails.
- Script updates keep their existing source. Client updates leave scripts, saved accounts/settings, graphics preferences, alerts and custom plugins alone.
- **Launcher discovers active VibeSkuffle processes**, including ones started outside that Manager, and removes stopped processes from the list.
- Closing the Launcher model does not terminate discovered accounts. Explicit Stop/Kill All uses the improved shutdown handling.
- Reworked **Info** into readable sections with current build details, project links and credits.

### Shared script folder

- Scripts now default to **`%APPDATA%\Skua\Scripts`**.
- Old absolute paths under `%APPDATA%\VibeSkua\Scripts` resolve to the Skua folder when the matching file exists. Custom script paths still work.
- Settings and accounts remain under `%APPDATA%\VibeSkua`.

### Install / update

**Coming from Beta8 or earlier: install this one manually.** Close VibeSkuffle, extract the ZIP into a new folder, and run `VibeSkuffle.Manager.exe`. Accounts/settings stay in AppData. Copy your old `ruffle-options.txt` and `alerts.txt` into the new folder if you want to keep those folder-specific preferences. After this release, the new Manager updater can install compatible future release packages.

Requires the **[.NET 10 Desktop Runtime (x64)](https://dotnet.microsoft.com/download/dotnet/10.0)**. Mugetsu 1.5.1 is bundled.

### Checked for this release

Client, Manager, ButlerV5, Cosmetics and Mugetsu builds pass. **55 automated checks** cover the application package, update rollback/preservation, combat guards, drop handling, saved options, follower persistence, and script-label states. A saved-account test confirmed login on 2.0.9, both bundled plugins, the running-script label and the game bridge in a private room. The actual Info view was rendered and checked.

Still needs longer/manual validation: a real AC item transfer, overnight following, mixed stock-client following, and the new drag/menu interactions. The earlier live bank-loaded flag did not confirm, so a successful live AC transfer is not claimed here.

**Full changes:** [CHANGELOG.md](https://github.com/Aeoniian/VibeSkuffle/blob/main/CHANGELOG.md). **Source and build instructions:** [VibeSkuffle](https://github.com/Aeoniian/VibeSkuffle).


## v1.0.0-beta8 (2026-10-23)

- Now based on **VibeSkua v2.0.7** (`8774d1c`): Army Queue (squads run one after another, each account with its
  own script and options), VibeSkua's own auto-relogin watchdog (reacts the moment the connection drops, tells
  your own Log Out / Change Server apart from a drop, treats a server-forced logout as a drop), webhook health
  pings, confirmations before removing accounts.
- Our watchdog and VibeSkua's relogin work together: with Auto Relogin on, VibeSkua logs back in and the
  watchdog starts the script again once; ours only steps in when that gets stuck, and claims a relog before
  stopping the script so the two never log in at once. After you click Log Out or Change Server in game,
  neither logs the account back in.
- Army Queue clients (which close when their script stops) no longer close when a recovery stops the script
  for a relog, game window restart or Rescue Allies; they wait for the recovery to settle and close once the
  script has really finished. Tested: a drop mid-run, VibeSkua relogged, the script ran again and finished, the
  client closed and the queue completed.
- Tested on 2.0.7: drop with Auto Relogin off (watchdog relogs at 3 minutes, script restarted without the
  options window), drop with Auto Relogin on (VibeSkua relogs in 10 s, one script restart, no second login),
  logging out on purpose (stays logged out), whole-client restart.
- ButlerV5: an account whose client Windows won't let ButlerV5 inspect (for example one running as
  administrator) is no longer counted as offline and hidden from the roster.
- ButlerV5: when the roster is empty it now lists the other accounts it found and why each isn't shown (logged
  out, client closed, process ID now belongs to another program, file left from an earlier session).
- ButlerV5: each account rewrites its status file at least once a minute, so a client that's been running a
  while without changes is never mistaken for a leftover from an earlier session.
- Fix: **Current Drops → Pickup AC Only and Send to Bank** picked the AC drops up but banked none of them.
  A picked-up item leaves the drop list a moment before it shows in the inventory, and the button checked too
  early; it now waits for the items (up to 10 seconds) before sending them to the bank.

## v1.0.0-beta7 (2026-10-21)

- **Graphics tab** in the menu bar (between Diagnostics and Plugins) with Mugetsu's settings: Edge smoothing
  (Flash-style / MSAA), Frame interpolation, Show FPS, Open Mugetsu's log folder. A change applies to every
  account at once and is kept for game windows started later. It also shows the account's graphics API.
- **Right-click the game** to switch that account between **Vulkan**, **DirectX 12** and **OpenGL**. It's
  saved for that account in `ruffle-options.txt` and the game window restarts, logging back in and starting its
  script again. If the new API doesn't start within 90 seconds it goes back by itself (with a Discord alert).
  Mugetsu itself only offers OpenGL on Linux; VibeSkuffle offers it on Windows too (tested on an NVIDIA card).
- An account's own option line in `ruffle-options.txt` now replaces the same option from the line for
  everyone (before, both were passed and the game window could refuse to start).
- The daily summary counts graphics switches and switches that were undone.

## v1.0.0-beta6 (2026-10-21)

- **Mugetsu 1.5.1** (was 1.4.0), the Windows build. What's new in Mugetsu:
  [1.5.0](https://github.com/mugetsu-aqw/mugetsu/releases/tag/v1.5.0) ·
  [1.5.1](https://github.com/mugetsu-aqw/mugetsu/releases/tag/v1.5.1)
  - **Flash-style edge smoothing** (new default): smooth edges the way Flash Player drew them instead of
    MSAA; about the same look on Medium/High and much faster on laptops and built-in graphics (right-click the
    game → Edge smoothing → MSAA for the old way). 1.5.1 fixes small holes in some shapes and too-thick outlines
    on squashed shapes.
  - **Right-click menu on the game** with Mugetsu's settings: Frame interpolation, Edge smoothing, Show FPS,
    Open log folder. In VibeSkuffle it leaves out Graphics (VibeSkuffle sets that in `ruffle-options.txt`, and
    Mugetsu restarting itself would lose the game) and Full screen (the game is inside the tab window).
  - Frame interpolation costs much less; animated effects at many sizes (torches, spells) stop rebuilding
    their shapes every frame.
  - (1.5.1's Linux version isn't used: VibeSkuffle is Windows-only.)

## v1.0.0-beta5.0.1 (2026-10-21)

- Hotfix: the game plays at **24 FPS** by default (Options → Game → Set FPS), AQW's own frame rate. It was 30,
  which plays the animations faster than intended. The Set FPS option is applied when the game loads, and turning
  headless mode off goes back to it instead of 30. If you saved your options before, your saved value stays.

## v1.0.0-beta5 (2026-10-21)

- Now based on **VibeSkua v2.0.6** (`14b0fdb`): script pinning, scheduler queue reordering, Skua Nexus webhook,
  account name in the script options title, Select All in the Manager, faster script search and options window.
- VibeSkua 2.0.6 asks for a script's options before starting it. Watchdog restarts (after a relog, a game-window
  restart or a whole-client restart) use the saved options instead, so an unattended account never waits on that
  window. Tested with a script that has options: relog → restarted, whole-client restart → running again in 8 s.
- **Discord alerts** (`alerts.txt`): a message when the watchdog needs a person, and a **daily summary** of what
  it fixed per account (also: right-click a tab → Watchdog Summary). Off unless you add a webhook.
- Builds write `build-info.txt` (VibeSkua version and patch hash) and keep `alerts.txt`; release zips leave out
  `alerts.txt` and account-specific lines in `ruffle-options.txt`.

## v1.0.0-beta4 (2026-10-20)

- **Rescue Allies sees questline-locked bosses:** helpers borrow the stuck account's quest progress while helping
  (client-side only, like ButlerV5's quest clone) and put their own back exactly as it was before their scripts
  start again, so their scripts never see quests as done that aren't.
- A restarted script that finishes by itself while the game is fine isn't started again and again.
- Tested: the full "out of sync" escalation (relog → game window restart → whole-client restart with its script).
- README: credits for the VibeSkua, ButlerV5 and Skua authors and contributors.
- New companion: [Watch Dog](https://github.com/Aeoniian/Watch-Dog), the in-game part of this watchdog as a plugin
  for normal Skua and VibeSkua (not needed here, it's built in).

## v1.0.0-beta3 (2026-10-20)

Now based on **VibeSkua v2.0.5** (`2fc9bb5`): the Manager's account context menu, tab → Add to Group, live
settings sync, faster first login (socket policy preloading), webhook dashboard snapshots. No conflicts with
VibeSkuffle's changes. From three nights / two days of 6-account runs:

- **Scripts restart reliably after a relog.** The watchdog now waits until the account has been in game for a few
  seconds, starts the script, checks 15 s later that it is really running, and tries up to 3 times. A script that
  stopped a moment *before* the game was seen as gone (the usual case after a game-window restart) is now counted
  as running; a script that was stopped or finished while the game carried on is not.
- **"Communication with server has been lost"** left on screen (auto relogin off or given up): logs back in after
  1 minute. The log no longer fills with "Connection lost detected" ten times a second.
- **Out of sync with the server:** a second stuck-script / quest-error relog within 45 minutes restarts the game
  window; a third restarts the whole client (the tab window starts it again with its login and script), at most
  once per 2 hours per account. New tab menu item **Restart Client (keeps login and script)**.
- **Rescue Allies** (Game Option, off by default): accounts help an account on the same server that keeps dying,
  then go back and restart their scripts.
- **Ignore Script Reject Else** (Game Option): scripts can't throw away drops they didn't ask for.
- **Current Drops → Pickup AC Only and Send to Bank.**
- **ButlerV5 Summon all** (and the per-row Summon/Follow buttons) work for accounts on another server: they log in
  on the master's server right away and follow.
- Building / close-all: tab windows are marked as closing on purpose and closed first, so no client starts itself
  again mid-build. An existing VibeSkua download is moved to the new base version automatically.
- README: requirements split into 1 account and Armying (6 accounts), with the multi-day VRAM/RAM numbers.

## v1.0.0-beta2 (2026-10-18)

From the first overnight run (6 accounts running FarmerJoeDoAll):

- **ButlerV5 followers re-follow** after the master restarts: automatic re-logins return to the same server and
  room; a follower whose master is on another server logs in there after 30 s (max once per 5 min); a master's
  followers list survives a client restart (30 min).
- **"Quest Complete Failed: Missing Quest Progress"** spam (5 in 2 min) while a script runs → relog, script restarts.
- **Stuck script check:** a running script with no kills, drops, quests, gold or movement for
  `SKUA_STUCK_SCRIPT_MINUTES` (default 15, 0 = off) → relog, script restarts (max once per 20 min).
- A re-login sitting on a blank screen for 5 minutes is started over (one account sat logged out for 75 minutes).
- Scripts now restart after every kind of knock-out (a timing mix-up skipped some).
- The "logged out for 3 minutes" check could fire right away after a restart (a leftover timer).
- PC low on RAM (under 10% free): the biggest game window restarts when out of combat.
- Memory restarts at most once per 30 minutes (a too-low limit can't loop); the limit is re-read at each start;
  `name: ...` lines in `ruffle-options.txt` apply to one account; `SKUA_*` settings there also reach VibeSkuffle.
- **Settings file fix:** saves only write the changed settings onto the current file (the Manager's accounts could
  be wiped by another program's stale copy), an abandoned lock no longer leads to blank settings, a `.bak` is kept.
- Building: closes clients before the tab window (so they don't restart themselves mid-build) and keeps
  `login-watchdog.log` / `host-recovery.log`.

## v1.0.0-beta (2026-10-17)

First public build. Based on VibeSkua `239b20d` and Mugetsu v1.4.0 (Ruffle `fda41800`).

### Player
- VibeSkua talks to Mugetsu over two named pipes instead of hosting Flash (ExternalInterface bridge,
  docked child window, headless mode). About 0.2 ms per call.
- Two AS3 `JSON.stringify` fixes so game data matches Flash (whole numbers without ".0"; Event getters skipped).
- The game's web requests time out (15 s to connect, 30 s without data). Ruffle had no timeout, so a login
  request AQW never answered could hang forever.
- DirectX 12 by default (`--graphics dx12` in `ruffle-options.txt`).
- Each game window writes its own log (`%LOCALAPPDATA%\ruffle\log\skua-*.log`, 25 MB cap, 3 days). Crashes
  go to `skua-crash-*.log` (kept 14 days) instead of a dialog box.
- New "trim" command: frees unused shapes, spare GPU textures and allocator memory.

### Recovery (unattended runs)
- Login watchdog for stuck "Authenticating…" / "Connecting…" / "Loading Character Data…" screens:
  resets the login screen, then restarts the game window. Avoids the stuck server for 3 minutes, spreads
  logins over 0–5 s, and backs off to 1 minute after 6 tries and 10 minutes after 12. Never gives up.
- Logs back in after 3 minutes out of game with nothing happening. Logouts you asked for are respected.
- Game window crash: restarted (30 s pause if it keeps crashing), logged back in, script restarted.
- Game window freeze: 30-second heartbeat; 3 missed → restarted.
- Client crash: the tab window starts it again with the same login and script (max 5 per account per 30 min).
- Tab window crash: every client starts itself again; the first one opens a new tab window and the others join it
  (max 3 per account per 30 min; not when you close the window yourself).
- Memory limit (`SKUA_MEMORY_LIMIT_MB`, default 6000): restart when out of combat, at most once per 30 min.
  Can be set per account.
- Whatever knocked the account out, a script that was running starts again once it's back in game.
- `--run-script` waits up to 5 minutes for the login.
- Windows doesn't sleep while the tab window is open.
- Log caps: `login-watchdog.log` 1 MB, ButlerV5 debug logs 10 MB.

### Memory
- Background accounts are trimmed when they go to the background and every 10 minutes after
  (headless accounts too). 6 idle accounts: ~5.4 GB → ~2.5 GB with DirectX 12.
- Background tabs: 2 fps / low quality only while in game, full speed while logging in.

### Army / ButlerV5
- ButlerV5 "Log in all": logs in the other logged-out accounts on the clicker's server, skips accounts in
  game, retries, and shows progress.
- ButlerV5 finds VibeSkuffle accounts (it only looked for processes named "skua").
- Army Login All reaches background tabs; accounts already in game are left alone; a dead character
  is no longer treated as logged out.
- Army messages and hotkeys reach clients docked in the tab window and only this install's clients.
- "Jump all to map": the cursor starts in the box, the title is shown correctly, and an empty box is ignored.

### Fixes (also in VibeSkua)
- Packet Interceptor "Connect" now waits for the server list instead of reusing the old login token.
- The game loader's "load game" request is answered every time (it was answered once, so a restarted
  player stayed blank).
- The build no longer force-closes every running VibeSkua.
