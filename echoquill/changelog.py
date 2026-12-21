"""In-app changelog shown in Settings -> What's New."""

TEXT = r"""EchoQuill - Complete Change History
Every tagged release, newest first. Pro (2.x) and Free (1.x).
For anything not listed, see the Releases page on GitHub.

============================================================
ECHOQUILL PRO
============================================================

v2.66.7  (2026-12-19)
    Dictation fix - EchoQuill now uses an NVIDIA graphics card only if one is installed AND working; otherwise it uses the CPU automatically. Adding or removing a graphics card no longer breaks voice-to-text.

v2.66.6  (2026-10-23)
    Channel Watcher — the "Check now" button on each channel / playlist / keyword-search tab now checks ONLY the source open on that tab: it scans just that one for new videos, processes just its items, and shows the result on the same tab ("Checking this source…" → "Done — N new" / "Nothing new"). The main-window Check now still scans everything.

v2.66.5  (2026-10-23)
    Channel Watcher — "Check now" is now on every add/edit tab too, not just the main window. After you add or save a channel, playlist, or keyword search, the Check now button is right there to scan immediately (it scans all sources, so add/save the new one first and it's included).

v2.66.4  (2026-10-23)
    Channel Watcher — the per-source Pause/Resume, Focus, Wipe and Delete buttons on each edit tab now always show their result, immediately. The button relabels (Pause ⇄ Resume) and the confirmation line under it updates BEFORE the list refreshes, so even if the background list refresh hiccups, you still see exactly what happened. Pressing Pause/Resume no longer looks like it does nothing.

v2.66.3  (2026-10-23)
    Channel Watcher — double-click goes back to the edit tab, no pop-up. Double-clicking a channel (e.g. ShaneHummus), playlist, or keyword search opens that source's edit tab exactly like it used to — the 2.66.2 pop-up window is gone. The per-source actions from that pop-up now sit on the edit tab itself, as a "This source:" button row: Pause / Resume, ★ Focus, Wipe its results, Open folder, and Delete this channel — each acting on just the source you opened. The main window still keeps only the global "Pause all / Resume all" plus the run controls.

v2.66.2  (2026-10-23)
    Channel Watcher per-channel actions moved onto each channel. The main window now keeps only the global "Pause all / Resume all" (plus run controls); the per-channel Delete, Pause/Resume, Wipe, and Focus buttons are gone from it. Double-click any channel (e.g. ShaneHummus) to open its own panel with Pause/Resume, Edit, ★ Focus, Open folder, Wipe results, and Delete — all for just that channel.

v2.66.1  (2026-10-23)
    Folder picking is now a dropdown of your real folders, everywhere you save.
    (1) Ask AI → "Save as .txt…" now pops a folder chooser: a dropdown listing every existing subfolder in your Transcriptions folder (plus "(main folder)"), editable to type a new name, with Browse for anywhere else. No more silent dump into the main folder. Saving to the same file still stacks answers.
    (2) Channel Watcher — the Folder box when adding a channel, playlist, or search is now that same dropdown of existing folders instead of a blank box you had to guess at. Leave it blank (or pick "(main folder)") for the root. Type a new name to create one (backslashes still nest).

v2.65.0  (2026-10-20)
    Per-app tone is now pick-from-a-list. Settings → AI Enhancement → Per-app tone: the two boxes are now dropdowns. The app box lists common programs PLUS whatever you have open right now (so you can just pick Outlook, Slack, Word, Chrome, etc.), and the instruction box offers ready-made tones (Professional, Formal email, Casual, Text-message, Concise, Bullet points, Technical, and more). Both are still editable — type your own if you want. Reminder: per-app tone needs AI Enhancement on, and it matches by program, so browser tabs (Gmail, Outlook web) all count as your browser.

v2.64.1  (2026-10-20)
    Dictation pause now HOLDS instead of typing mid-sentence. When you pause ~3 seconds, EchoQuill still transcribes and punctuates that sentence in the background, but it now caches it quietly instead of typing it into your document. Nothing is shown and nothing is typed until you press the pill to stop — then the whole thing drops in at once, cleanly punctuated. Cancel discards the held text. (The pause length is still "dictation_pause_seconds"; turn pause-segmenting off entirely with "dictation_segment_on_pause".)

v2.63.0  (2026-10-19)
    Two additions:
    (1) Channel Watcher — "Pause all" button. A master switch next to Stop that pauses EVERY source at once: scheduled scans and queue processing both stop until you click "Resume all". Each source keeps its own paused/active state, so resuming puts everything back exactly as it was. "Check now" is ignored while paused and tells you so.
    (2) Settings → Transcription → "Where files are saved". Browse to any folder on any drive (e.g. E:\EchoQuill) for where EchoQuill saves transcripts, Q&A, downloaded video/audio, narrations and the watcher log — to keep large video files off your C: drive. New files go to the new location; files already saved are not moved automatically. "Reset to default" returns to Documents\EchoQuill.

v2.62.0  (2026-10-17)
    Dictation now punctuates and segments itself. Two things, both on by default:
    (1) Every dictation ends with punctuation + a trailing space, so stopping mid-thought leaves a clean break and the next dictation starts after a space instead of jamming into the last word. (new "auto_end_punctuation" setting)
    (2) While you're dictating, pausing for 3 seconds finalizes the current sentence — punctuation and space dropped in — WITHOUT stopping the mic, so you can keep talking and it starts a fresh sentence. Clicking the black pill (or the hotkey) still ends dictation completely. Pause length is adjustable ("dictation_pause_seconds"); turn the behavior off with "dictation_segment_on_pause".

v2.61.0  (2026-10-13)
    Watcher now prints the REAL reason a channel returns nothing instead of the generic "possibly blocked." The scan was catching the yt-dlp fetch error and silently continuing, so every empty result looked identical. Each channel tab now logs its actual error (or "returned 0 items (no error)"), so a block, a challenge, or a real bug can be told apart.

v2.60.0  (2026-10-13)
    Installer ALWAYS lays down a fresh desktop shortcut carrying the app emblem and the current version, every update - no checkbox, no asking. The version is read live from version.txt at build time (it had been hard-coded and stale).

v2.59.0  (2026-10-13)
    Routed EVERY app network call (update check, DataForSEO web research, license activate/validate, AI OAuth refresh, model-list refresh, feedback, ElevenLabs TTS) through a stdlib HTTP helper that yt-dlp cannot break. See 2.58 for the root cause.

v2.58.0  (2026-10-13)
    Fix "AI request failed: 'Urllib3PercentREOverride' object has no attribute 'sub'" on the Q&A / Ask-AI. Root cause: yt-dlp monkey-patches the urllib3 library; the AI call used `requests`, which rides on urllib3, so once the video engine loaded in-process the AI calls broke. The AI call now uses Python's built-in HTTP, independent of urllib3.

v2.57.0  (2026-10-13)
    Auto-install the Deno JavaScript runtime into AppData and put it on PATH. YouTube now requires a JS runtime to solve its challenge; without it downloads get throttled/blocked even on a current engine. First launch downloads Deno once (~40 MB), refreshed ~monthly.

v2.56.0  (2026-10-13)
    Video engine (yt-dlp) now tracks the NIGHTLY channel and hot-reloads in place, and is refreshed right before every scheduled watcher scan - so YouTube fixes land within hours, with no app restart. Falls back to stable if nightly can't be reached.

v2.55.0  (2026-10-13)
    Watcher skips videos you already have in the folder BEFORE downloading/transcribing them, using the title from the queue. The folder check used to run only at the very end, so a re-added channel re-downloaded everything and discarded the duplicates - wasting bandwidth, proxy, and Whisper time.

v2.54.0  (2026-10-13)
    Crash-safe state files. The app hard-exits on close and saved state non-atomically, so an update interrupting a write could truncate a file - which on next launch read as empty and got overwritten blank. Every state file (watcher channels, settings, question sets, dictionary, favorites, folders, history) now writes atomically (temp + replace) with a .bak and recovery, so a kill mid-write can't wipe your data.

v2.53.0  (2026-10-13)
    Stop yt-dlp from wiping your cookies. yt-dlp overwrites whatever cookie file it's handed; the app pointed it straight at yours, so a blocked run could empty it. yt-dlp now gets a throwaway copy; your real file is kept separately and never written to.

v2.52.0  (2026-10-13)
    Auto-repair a cookies.txt that isn't valid Netscape format (missing header or a JSON export), and run without cookies rather than failing every video when it can't be used.

v2.51.0  (2026-10-13)
    Strip untraversable PATH entries (e.g. a Cua computer-use driver folder) before download. Such an entry made Windows throw WinError 448 when yt-dlp searched PATH for ffmpeg, killing every download before it started.

v2.50.0  (2026-10-13)
    Fix "tuple index out of range" on silent / music-only videos. The voice-activity filter finds no speech and faster-whisper raises; it now retries without VAD and, if there's truly no speech, saves the description/text instead of failing the whole video.

v2.48.0  (2026-10-13)
    Research project: its own AI-model picker (defaults to gpt-oss:120b, with each model's cost shown), a larger desktop-sized window, and a wrapping filter row so controls no longer run off-screen.

v2.47.0  (2026-10-13)
    Research runs to completion without draining your Ollama budget or wedging the account: free concurrency-429s retry patiently, real quota/limit errors wait a cooldown and resume, and failed sources are re-attempted until done.

v2.45.0  (2026-10-13)
    Research engine overhaul: set Ollama num_ctx so large prompts aren't silently truncated (the real cause of empty answers on big question sets), pack sources by size into far fewer AI calls, cap retries, add an optional per-run call ceiling, add checkpoint/resume + pause so a huge project never re-runs from scratch, and save projects under Documents\EchoQuill\ResearchProjects\<name>.

v2.35.3  (2026-08-13)
    Fix "The page needs to be reloaded" YouTube errors. Root cause: the app shipped a yt-dlp auto-updater (to keep the video engine current with YouTube) but it was NEVER called - so the app was frozen on the bundled yt-dlp and broke when YouTube changed. The updater now runs at startup: it activates any newer yt-dlp already downloaded and fetches the latest in the background (checked ~every 12h). This is NOT caused by the tab-rename or country-check updates - those don't touch downloading. Also note: the "Could not copy Chrome cookie database" errors mean Chrome was open (locked cookie DB) - use an exported cookies.txt file instead of live-browser cookies so it works with Chrome running.

v2.35.2  (2026-08-13)
    Enforce the country on the exit IP. Removing the bad "sessid" param (2.32.8) fixed most of it, but DataImpulse's cr.us occasionally still leaks a non-US IP (that AS40403 UK provider). The verify step now checks the exit IP's actual country via ipinfo and REJECTS + rotates any IP whose country doesn't match your setting (US by default) - so a GB/Scotland IP gets tossed and it fires a new one until it gets a real US IP. The Test button reports it too. (Puerto Rico still counts as US - it's a US territory - so it won't be rejected.)

v2.35.1  (2026-08-13)
    Renamed the watcher's second tab to "Add channel / keyword / playlist" to reflect all three source types.

v2.35.0  (2026-08-13)
    Channel watcher can now watch PLAYLISTS. New "Add a playlist" sub-tab (next to Add a channel / Search by keyword): paste a YouTube playlist URL and it pulls the playlist's videos through the same pipeline - transcribe, question set, save options, folder, optional keyword filter, and "Newest N" cap. Playlists show a ▤ marker in the list, dedupe against a seen-list, and support edit / pause / focus / wipe / delete just like channels and searches. They also run through the same verified-proxy + rotation and fair-queue ordering.

v2.34.1  (2026-08-13)
    Fix "SSLV3_ALERT_HANDSHAKE_FAILURE" video/audio download errors. That is a TLS cipher rejection by the video's server, NOT a bad IP - which is why rotating IPs didn't help (every IP hit the same handshake wall). Downloads now pass legacy_server_connect, so servers that only offer legacy TLS/RSA key exchange connect instead of failing. Also: the audio download (fetch_audio_info) was never hardened - it now gets the same resume/retries/chunk/timeout treatment as the video download.

v2.34.0  (2026-08-13)
    EVERY transcribe path now uses the same verify-before-download + rotate-on-block proxy procedure. Before, only the Channel watcher and Auto-batch verified the IP and rotated on a bad/blocked one; the single-video transcriber and the "Batch: many URLs" window just attached the proxy and hoped - so a bad IP failed with no recovery (the one-off failures you hit). Now all four - single video, batch URLs, Channel watcher, Auto-batch - fire a fresh IP, verify it, hold it for the download, and rotate + retry on a block/SSL drop (up to your verify-tries), then release it. One shared helper, identical behavior everywhere.

v2.33.0  (2026-08-13)
    Fair queue + Focus + Randomize - so every source gets processed, not just the ones at the top.
    - FAIR by default: the queue now takes one video per source in turn (round-robin) instead of draining the first source before touching the next. A search at the BOTTOM of your list now makes progress every cycle instead of starving.
    - PROCESSING ORDER toggle (Schedule tab): Fair - spread across sources (default) · In order - top to bottom (the old behavior) · Random.
    - ★ FOCUS button (Channels tab): select a source and Focus it to push its videos to the FRONT of the queue until it's caught up; click again to un-focus. Focused sources show a ★ and always go first, regardless of the order mode.
    - RANDOMIZE button (next to Wipe): shuffles the pending queue on demand.

v2.32.8  (2026-08-13)
    FIX: proxy ignored your US country setting and returned other countries (e.g. England). Cause was mine: the proxy username had a ";sessid.xxxx" parameter to pin the IP - but DataImpulse has NO such parameter (sticky IPs are PORT-based, ports 10000-20000). That invalid parameter made DataImpulse discard the whole parameter string, INCLUDING your "cr.us" country, so you got a random-country IP. Now the username is just "login__cr.us" (valid, honored), and the IP is pinned the correct way with a sticky port. So Country = us now actually gives US IPs, and verify + download still share the same IP.

v2.32.7  (2026-08-13)
    watcher.log moved to your visible EchoQuill folder (base output folder, e.g. Documents\EchoQuill\watcher.log) instead of the hidden AppData dir - easy to find, and the "Open log file…" button points there. The old AppData copy is deleted automatically on first run.

v2.32.6  (2026-08-13)
    SSL / dropped-connection errors now rotate the IP instead of giving up. An "SSL UNEXPECTED_EOF" or connection-reset mid-download is almost always a flaky proxy exit IP, not a real problem - so it's now treated like a block: clear cache -> fire a new IP -> verify -> retry the video RIGHT THEN (up to your verify-tries), before falling back to the later-cycle retry. Genuine "not available"/"private"/format errors still do NOT rotate (a new IP wouldn't help).

v2.32.5  (2026-08-13)
    A failed video download is no longer abandoned. When the transcript saves but the full-video download fails (e.g. "SSL UNEXPECTED_EOF … Giving up after 20 retries" - a mid-transfer connection drop, common on a proxy), the item is now flagged and the watcher retries JUST that video on later cycles - spaced by your "retry failed every N minutes" and paced like everything else - until it lands. So it keeps coming back for it tomorrow / next run instead of leaving it. (It skips the retry if the video is already on disk, verifies/rotates the proxy IP for the retry, and clears the flag once saved.)

v2.32.4  (2026-08-13)
    FIXES vanishing channels/searches. A running scan or download cycle loaded the whole watcher file once and held it for minutes (the pacing gaps between videos), then saved that stale copy back - erasing any channel or search you added while it was running. Every write is now atomic: edits (add / delete / pause / wipe / edit) reload-modify-save under a lock, the scan merges its results into the CURRENT file instead of overwriting it, and each finished video updates just its own queue item. Adding sources mid-run is now safe.

v2.32.3  (2026-08-13)
    FIXES the "75 results, kept 0" search bug. The old code fetched each video's upload date one-by-one and, for date-sorted results, broke the whole loop the moment one looked older than your window - so a single bad date reading dropped all 75 hits. Now YouTube filters by date SERVER-SIDE via its own search-filter token (validated against YouTube's known tokens): your Upload window maps to today / this week / this month / this year (YouTube has no exact N-day option, so 60/90 days uses "this year"). It's faster (no per-video lookups) and it actually returns results. Type and duration are still filtered locally.

v2.32.2  (2026-08-13)
    Search diagnostics so we can SEE why a search returns what it does. The log now reports, per search: the raw number of results YouTube returned, then how many were kept vs dropped and why ("kept 12 · dropped: type 3, duration 0, upload-window 8"), plus the actual error text if the search call itself failed. Also stopped double-quoting the query in the log (it now shows your keyword exactly as typed). This is on top of the 2.32.0 search fix (ytsearchdate is unsupported in this yt-dlp; relevance uses ytsearch, upload-date uses YouTube's date-sorted results URL).

v2.32.1  (2026-08-13)
    The live monitor bar at the bottom of the Channel watcher now shows the destination folder on a second line ("folder: …\Transcriptions\…"), matching what the activity log already shows. So you can see where the current video is going in both places.

v2.32.0  (2026-08-13)
    THE reason keyword searches returned nothing - fixed - plus manage/pause/wipe controls.
    - SEARCH FIX: the pinned yt-dlp does NOT support "ytsearchdate", and the Sort default is "Upload date" - so every date-sorted search raised an unsupported-scheme error that got swallowed into "0 results". Now relevance uses ytsearch and "Upload date" uses YouTube's own date-sorted results URL. Searches actually return now. (And a search only creates its folder once it downloads something - that's why no folder appeared when it returned 0.)
    - Quotes were NOT being applied automatically - the quotes you saw in the list were just my cosmetic display. Removed them. To force an exact phrase, type the quotes yourself in the Keyword box (e.g. "programmatic seo") and they pass straight to YouTube.
    - Every video now logs its destination folder ("folder: …\Transcriptions\…") so you can see where each one lands without hunting.
    - New per-source buttons: Pause / Resume (stops/starts scanning; Resume also un-retires an expired search) and "Wipe its results" (clears that source's queue + seen-list so it re-pulls fresh; on-disk files are left alone). Editing a search now un-retires it and restarts its lifespan. Retired vs paused is shown in the list.

v2.31.3  (2026-08-12)
    - FORCE RESIDENTIAL: the mobile IPs were my doing, not yours. The username was getting ";type.mobile" appended because the di_mobile setting DEFAULTED to on (copied from the DataImpulse skill example) and saved into your config. A one-time migration now forces it OFF, so you get residential IPs. You can still turn mobile on deliberately in Settings if you ever want it.
    - NO MORE OVERLAPPING RUNS: a background timer check and a manual "Check now" could run at the same time - two scans hitting the queue file and the shared proxy IP at once, which corrupted the watched-list counts (showing 0 despite work done) and could clobber an in-progress download's IP. Scans + processing now run as one serialized cycle; if one is already running, the other is skipped.
    - The "new results" badge now also clears when the already-open Channel watcher window gets focus, not only when a new one is opened.

v2.31.2  (2026-08-12)
    - Live monitor is back pinned at the VERY BOTTOM of the Channel watcher (constant bar), where it was. The run controls and status stay above the activity log.
    - The watcher.log (and the on-screen log) now explicitly show "clearing cache before firing a new IP…" for every IP attempt, followed by firing / verifying / verified-or-not - the full proxy procedure is recorded.
    - The watched-list stats now update LIVE: as each video finishes (or when you stop), the ✓done / queued counts and the hover stats refresh immediately, instead of only after a whole run ends.
    - Exact-phrase search: you can type double quotes in the Keyword box (e.g. "medium parasite seo") and they pass straight through to YouTube, which honors quoted exact phrases. No change was needed - it already works.

v2.31.1  (2026-08-12)
    Fixes a brand-new search wrongly reporting "already seen", and makes the proxy steps fully visible.
    - SEARCH/SCAN ON A VERIFIED IP: when the proxy is on, a scan now verifies a live IP BEFORE searching, so a keyword search isn't silently run through a blocked IP (which returned 0 results and then mislabeled it "already seen"). That's why "Programmatic SEO" looked already-seen on its first run - it was blocked, not seen.
    - HONEST LOG WORDING: a search now logs "found N result(s), M new queued", or "0 results — search returned nothing (blocked, or nothing matched your Type / Duration / Upload-window)". No more calling an empty result "already seen".
    - VISIBLE PROXY STEPS: the log now narrates the whole procedure per IP - "[IP 1/3] clearing cache…", "firing a new residential IP…", "verifying exit IP…", "verified ✓ <ip> · <geo> · residential · <carrier>", or "NOT verified (…) — starting over". You can now see the cache clear and each rotation.
    - RESIDENTIAL WORDING: removed the "residential/mobile" framing from the proxy checkbox and notes; the Settings mobile toggle is now clearly labeled "Advanced: request mobile IPs (off = residential, recommended)".

v2.31.0  (2026-08-12)
    Proxy: rotate on bot-block, residential by default, clearer logging - and the live monitor is back where it belongs.
    - ROTATE ON BLOCK: when the proxy is on and YouTube bot-blocks a download ("Sign in to confirm you're not a bot"), it now rotates to a fresh verified IP and retries - up to your verify-tries (default 3) DIFFERENT IPs - before concluding it likely needs fresh cookies. Previously it verified one IP and gave up on the first block.
    - RESIDENTIAL BY DEFAULT: the "Mobile IPs" toggle now defaults OFF. DataImpulse's residential plan is residential; the old default appended ";type.mobile", asking for a mobile IP from a residential product - a mismatch that also hurt big downloads. If your saved setting still has Mobile IPs checked, uncheck it in Settings ▸ Channel watcher / Transcription proxy.
    - HONEST LOGGING: the "proxy IP verified" line now shows the mode (residential/mobile) AND the carrier/ISP (org) from ipinfo, so you can see exactly what you got - not just a label.
    - The live monitor ("Video 2/5 · Transcribing …") now sits with the run controls above the activity log, not orphaned at the bottom.

v2.30.3  (2026-08-12)
    You can now review the watcher's activity after the fact. Every run's log lines (including "video save failed: …") are written to watcher.log in your EchoQuill app-data folder, and the Channels tab has an "Open log file…" button next to the Activity log. So even if you look away, the record is there. (The file caps at ~2 MB and rolls over to watcher.log.old.)

v2.30.2  (2026-08-12)
    Fix half-finished video downloads (leftover .PART files). Video saves are large transfers; a single dropped connection (common over a proxy) aborted them with no retry, leaving a .part - and because the transcript still saved, dedup then skipped the video forever so it never finished. Now downloads resume the .part, retry hard (20x + fragment retries), transfer in 10 MB chunks, and use a 60s socket timeout, so a blip no longer kills the whole download. If a video save still fails, its orphaned .part/.ytdl files are cleaned up instead of left behind.

v2.30.1  (2026-08-12)
    Watcher tweaks. (1) Fixed the doubled log lines - every "Scanning…/nothing new" was printed twice because the log was delivered both directly and through the window listener; now it's delivered once. (2) On the Channels tab the run controls (Check now / Stop / Clear queue / …) and the status line now sit ABOVE the activity log, and the log is smaller - the channel/search list takes the extra room instead. The live monitor line stays pinned at the very bottom.

v2.30.0  (2026-08-12)
    Channel watcher re-laid-out into four real tabs, and added to Settings.
    - The watcher window is now four tabs: (1) "Channels / keyword searches" - the shared list on top and a big activity LOG filling the rest; (2) "Add a channel or keyword" - the add/edit forms (Add a channel / Search by keyword sub-tabs); (3) "Schedule & pacing"; (4) "Proxy". Moving the tall forms off the list page means the log is finally full-size and always visible.
    - The live monitor line and the run controls (Check now / Stop / Clear queue / Test notification / Close) are now a CONSTANT bar pinned at the bottom - visible and usable from every tab.
    - Double-click a row on tab 1 to edit: it jumps to the Add tab, opens the right sub-tab (channel vs search), and fills the form. Saving jumps you back to the list.
    - Settings now has a "Channel watcher" tab (right after Transcription) with an Open button, so you can launch it from the main Settings tabs.

v2.29.1  (2026-08-12)
    Smart-proxy hardening: clear state between IPs. Per the DataImpulse skill rule that "IP rotation and browser state are separate," the proxy now wipes yt-dlp's on-disk cache (nsig/player tokens) AFTER releasing an IP and BEFORE firing a new one - the no-browser equivalent of a fresh context - so a new IP never reuses state minted under the previous IP.

v2.29.0  (2026-08-12)
    Search by keyword (topic subscriptions) + smart proxy.
    - SEARCH BY KEYWORD: the Channel watcher's Channels tab now has two sub-tabs - "Add a channel" and "Search by keyword" - feeding one shared list. A search follows a TOPIC across all of YouTube: it re-runs on the timer, queues only NEW matches (deduped), and pipelines them like a channel.
    - Filters: Type as checkboxes (Video/Shorts/Live default on; Playlist/Channel present but not matched in this version), Upload window (Any / 7 / 30 / 60 / 90 days), Duration (Any / under 4 / 4-20 / over 20 min), Sort (Relevance / Upload date), Newest N.
    - LIFESPAN: a search auto-retires after 1 / 3 / 5 / 7 / 14 / 30 / 60 / 90 days (or No expiry) so a hot-topic watch doesn't run forever. The list shows a live countdown ("5d left", "expired").
    - SMART PROXY (verify-before-execute, from the DataImpulse skill): when the proxy is on, each run pins a fresh IP with a sessid, VERIFIES that exact IP before any download, and if it fails it rotates to a new IP and re-verifies - up to 3 tries. Only a verified IP is used. If all 3 fail it does NOT download on a bad IP; it pauses and requeues for the next cycle. The verified IP is held for the video (same sessid), then released so the next video gets a fresh verified IP.

v2.28.2  (2026-08-12)
    Settings now uses REAL native tabs (the same tab widget as the Channel watcher), not the box strip. Sections are grouped into 8 clean top tabs - General, Dictation, Transcription, AI, Meeting, Read aloud, Account, Help - and groups that hold several sections (Dictation, Account, Help) get a second row of sub-tabs. Tabs size to their text and sit on the left; they no longer stretch across the whole window. Opening a specific section (from the tray, etc.) still jumps straight to it.
    Channel watcher: the channel list now shows 8 rows (was 6).

v2.28.1  (2026-08-12)
    Polish pass on the tabs, the watcher, and naming.
    - SETTINGS TABS look like real tabs now: filled segmented tabs with a clear blue active tab and hover, flush together and wrapping to a second row - not the loose boxes from 2.28.0 (the inactive tabs used to blend into the bar).
    - CHANNEL WATCHER layout: the channel list is now a compact 6-row box with its own scrollbar, and the log below is much bigger and grows with the window - easier to watch what is happening.
    - LOG NOW FILLS IN: previously the log stayed empty during a background (timer) run because only the "Check now" button was wired to it. Every run - timer or manual - now streams into the open window's log, including per-step lines ("Downloading audio…", "Transcribing…", "waiting 600s before next video…").
    - RENAMED to "Channel watcher" everywhere (tray menu, pill menu, transcriber button) - it was "Watched channels" in some places.

v2.28.0  (2026-08-12)
    Tabs everywhere - less clutter, more room.
    - SETTINGS: the big left sidebar is gone. Sections are now a tab bar across the top that wraps onto a second row when it runs out of width, so every section is one click away and the content area is wider. Opening a specific section (e.g. from the tray) still jumps straight to it.
    - AUTO-BATCH: split into two tabs - "Build list" (paste box + Build-from-columns + Load .xlsx) and "Run options" (question set, transcript source, save options, pacing). The Start/Stop controls and the progress log stay visible below the tabs.
    - AUTO-BATCH LIVE MONITOR: same big status line as the watcher - shows the current video and phase ("Video 3/12: transcribing…"), turns green on Done, amber on Stop.

v2.27.9  (2026-08-12)
    Notifications fixed + tabbed watcher + badges.
    - NOTIFICATIONS NOW FIRE ON REAL COMPLETIONS. The bug: a finished video announced from a background worker thread, but the toast could only be drawn from the main thread, so it silently failed (while the Test button, which runs on the main thread, worked). Completions now route through the main-thread queue - a finished video pops the same blue toast as Test.
    - RED-DOT BADGE: when new results land, a red dot appears on the floating pill AND on the tray/taskbar icon. It clears the moment you open the watcher. This is the backup for any toast you miss.
    - TABBED WATCHER: the long scroll is gone. The window now has tabs - Channels, Schedule & pacing, Proxy - while the live monitor and the log stay visible at all times below the tabs. Schedule tab makes it obvious those four boxes belong to Save schedule; Proxy tab states it saves instantly.

v2.27.8  (2026-08-12)
    Watcher polish. (1) The live monitor line now WORD-WRAPS - long video titles carry to the next line instead of getting cut off, so you see the whole thing without widening the window. (2) Clarified the proxy checkbox: it saves the instant you tick it (labeled "saves instantly - not part of Save schedule"). The four boxes above it - check-every hours, retry minutes, per-cycle, and gap seconds - are the ones tied to the Save schedule button.

v2.27.7  (2026-08-12)
    Big watcher upgrade - visibility + control.
    - LIVE MONITOR: a big status line at the top of the run area shows exactly where it is in real time - "Video 2/5 · Transcribing · <title>", or a countdown "Waiting 8m 12s before video 3/5", or "Idle". No more guessing whether it's working.
    - Per-channel STATS: each channel row now shows downloaded count, last-7-days count, and when the last one finished (e.g. "✓12 · 7d:3 · last 2h ago · 4 queued"). Hover a channel for a full breakdown.
    - EDIT a channel: double-click any watched channel to load it into the form, change anything, Save changes. No longer static.
    - SKIP already-downloaded: before downloading, it checks the target folder - if that video's transcript is already there (ignoring the date prefix), it skips it. Re-runs won't re-download.
    - Clearer LOG: the log now says what it's doing per channel - "Scanning <url>… 3 new video(s) queued" / "nothing new (already seen)."
    - Whole watcher window now SCROLLS (right-side scrollbar) so nothing gets cut off.
    - "Test notification" button to confirm toasts fire on your PC.
    - Proxy gateway tooltip now explains 823 vs 824: this app uses SOCKS5 (port 824); your dashboard's 823 is the HTTP port - same proxy, don't change it.

v2.27.6  (2026-08-12)
    Notifications now actually fire on a successful watcher run. Two bugs: (1) the "Check now" button in the watcher window had NO notification code at all - it does now. (2) The background path relied on the Windows tray balloon, which silently does nothing on many machines - replaced with our own always-on-top toast (bottom-right, click to dismiss, auto-closes) so it can't fail quietly. You'll get a toast whenever new videos finish, whether it ran on the timer or from Check now.

v2.27.5  (2026-08-12)
    Fixes the watcher window not opening. Root cause: the watcher window was tied ("transient") to the app's hidden background window, so on Windows it got created but never shown - no error, just nothing. It now forces itself to the front like every other window. Also: (1) added "Watched channels…" to the pill's right-click menu (a third way in, next to Transcribe video / URL). (2) Widened the transcriber window and shortened one label so the "Watched channels…" and "Ask AI about this video" buttons no longer get their text cut off.

v2.27.4  (2026-08-11)
    Channel watcher pacing + controls. (1) Multi-video runs are now PACED so YouTube doesn't bot-flag the batch: default 600 sec (10 min) between each video, and at most 5 per cycle - both editable in the watcher window. (Before, it fired every queued video at once, which got them all flagged.) (2) "Run downloads through the proxy" checkbox right in the watcher - toggles your residential/mobile IP without leaving the window; lets you safely shorten the gap. (3) "Stop" button halts after the current video. (4) "Clear queue" empties everything waiting (keeps your channels), so you can wipe a bad batch. (5) If the watcher fails to open, you now get an on-screen error instead of a silent nothing.

v2.27.3  (2026-07-16)
    Proxy: hover tooltips on every field so you know what to type. The key one - State is the FULL state NAME (New York, Florida, North Carolina), NOT the 2-letter code; capitals and spaces don't matter, the app converts it. Also explained on hover: Username, Password, Country (2-letter code), Gateway, Mobile-vs-residential, and the "target a specific location" toggle.

v2.27.2  (2026-07-16)
    Channel watcher: (1) added a "Watched channels..." button in the transcriber (row of Batch / Auto-batch buttons) - a second way in, not just the tray menu. (2) Auto-retry and check timing are now YOUR choice: set "Check for new every N hours" and "Retry failed every N minutes" right in the watcher window (defaults 6 h / 30 min). (3) Bundled the new watcher/pipeline/proxy modules explicitly in the build - if the tray item wasn't opening, a missing-module bundle was the likely cause; this ensures they ship.

v2.27.1  (2026-07-16)
    Proxy/Transcription UI fixes. (1) The Transcription tab now SCROLLS - it was in the no-scroll list, so the proxy fields under the checkbox were cut off and invisible. (2) Moved the PROXY section up (right under "Open the transcriber"); SIGN IN / cookies now sits at the bottom. (3) The proxy's location targeting (country/state) is now OPTIONAL - hidden behind a "Target a specific location" checkbox. By default it just uses your country nationally, nothing to fiddle with.

v2.27.0  (2026-07-16)
    Channel watcher (new) - tray menu -> "Watched channels...". Add channels to watch, each with its own types (Videos/Shorts/Lives), optional keyword, question set, folder, save options, and transcript source. The app checks them (every ~6 hours while running, plus a "Check now" button) and queues any NEW uploads - deduped against a per-channel seen list. New videos run the full pipeline; anything that fails (e.g. a bot-throttle) stays in a PERSISTENT queue and auto-retries with backoff (30m -> 2h -> 6h -> daily), while permanently-gone videos are marked "unavailable" and skipped. Deleting a watch (with a confirmation) also wipes its stored data. A desktop tray notification pops when new results land, and the window shows done/pending/retrying/unavailable counts.

v2.26.0  (2026-07-16)
    Optional DataImpulse proxy for downloads (Settings -> Transcription -> PROXY). Enter username/password, country/state, and mobile vs residential - it builds the DataImpulse username for you (base__cr.us;state.x;type.mobile). "Save & Test proxy" verifies the exit IP and geography THROUGH the proxy before it is ever used (verify-before-execute, per the DataImpulse procedure). When enabled + verified, every download routes through it (yt-dlp socks5) - dodges datacenter-VPN blocks and raises YouTube's limits. Off by default; the password is stored in Windows Credential Manager.

v2.25.0  (2026-07-16)
    Auto-batch: new "Transcript source" dropdown - defaults to "Whisper (accurate)". The second option, "YouTube captions (fast)", pulls the video's EXISTING captions instead of downloading and transcribing (fast, no media download, like the online transcript sites), and falls back to Whisper automatically if a video has no captions. Whisper stays the default and still works on every site.

v2.24.0  (2026-07-16)
    Column builder "Add from" now has a Source dropdown - "YouTube channel" or "Search YouTube". (1) Keyword box: when fetching a channel, keep only videos whose TITLE contains your word(s) - it over-scans the channel to find enough matches. (2) Search YouTube: type any query, pick how many, and it fills the URL + Title columns with the top results. Both work the same as the channel fetch and respect your sign-in cookies.

v2.23.0  (2026-07-16)
    Auto-batch: new "Comments" checkbox (OFF by default). When on, it saves the video's comments - author, like count, timestamp, and replies, top-sorted (~200) - to its own dated "<name> - Comments.txt". It's slow, so it's opt-in per run.

v2.22.1  (2026-07-16)
    FIX "Save video" failing on YouTube with "Requested format is not available". The video download now uses a robust mp4-first format chain (mp4 video + m4a audio -> best mp4 -> best video+audio merged -> best) and points yt-dlp at the bundled ffmpeg so it can actually merge the streams. Audio and transcription were never affected; this fixes saving the full video file.

v2.22.0  (2026-07-16)
    (1) Column builder: new "Folder -> all rows" button - type one folder in the Folder column's first row, click it, and it is copied to every URL row (no typing it 50 times). (2) All auto-saved files are now date-stamped at the front, YYYY-MM-DD- (transcript, Q&A, kept video, kept audio), so they sort by day. (3) The video description now goes INSIDE the transcript file (when "Video Description" is on) instead of a second file - one file per video, with a clear divider: "===== VIDEO DESCRIPTION =====" then "===== TRANSCRIPTION =====". Applies to Auto-batch and the single transcriber.

v2.21.0  (2026-07-16)
    (1) Scrape a whole YouTube channel into your list. In "Build from columns" there's a new Channel row: paste a channel URL or @handle, pick Videos / Shorts / Lives and how many (5 / 10 / 15 / All / Other), hit Fetch, and it fills the URL and Title columns straight from the channel (metadata only - no downloads). Then Start as usual. (2) Throttling for long runs: in Auto-batch set "Pause every N videos for S seconds" (default 5 / 60; set 0 to disable). During each pause the Whisper model is unloaded and memory is released, so a big batch stays lean instead of bloating - not fast, but steady and clean.

v2.20.9  (2026-07-16)
    (1) Auto-batch: new "Open folder" button that opens your Transcriptions folder. (2) New "Video Description" checkbox (OFF by default) in both Auto-batch and the single transcriber's keep-files row: when on, it saves each video's description as "<name> - Description.txt" (or "No video description" if the video has none). The Save video / Save audio / Video Description checkboxes now sit on their own row so nothing is crowded.

v2.20.8  (2026-07-16)
    REVERT the video download engine to this morning's working state. (1) Removed today's download-path changes (the 30s socket timeout, retries, live progress hook, and the Vimeo client fallback) - the download code is now byte-for-byte identical to before I touched it. (2) Pinned yt-dlp to 2026.7.4, the exact engine version that downloaded the video at 11:44 AM, so a future build can't silently swap it. Everything else stays: presets, Ask AI, Auto-batch, the column builder, memory cleanup, etc.

v2.20.7  (2026-07-16)
    Vimeo: don't force a single player client. EchoQuill now TRIES each client in turn - android, ios, web, macos - and uses the first that works. The mobile clients handle unlisted links without a login (how it downloaded before), so this restores the working behavior and fixes both the "macos 401" and the "web client needs login" errors from the last two builds.

v2.20.6  (2026-07-16)
    FIX Vimeo downloads failing with "401 Unauthorized". A newer yt-dlp changed its default Vimeo client to "macos", which needs an OAuth token that unlisted videos reject. EchoQuill now forces the "web" client (viewer JWT) plus a vimeo.com Referer for any vimeo.com link, in both the audio and the video download paths - so unlisted Vimeo links (vimeo.com/ID/HASH) download again.

v2.20.5  (2026-07-16)
    Fixed the presets/sets windows. Buttons no longer get cut off - Add, Edit, Delete, Done (and Save set) are pinned to the bottom of the window and always visible, no matter the size. The questions list now has real vertical AND horizontal scrollbars. And you can HOVER any question - in both the questions list and the set checklist - to read the full text in a popup. Everything fits inside the window without resizing it.

v2.20.4  (2026-07-16)
    Split the presets UI so nothing is crowded. The "Presets" button by the transcriber now opens JUST your questions (add / edit / delete) - the same simple screen as elsewhere. "Manage sets" in Auto-batch opens JUST the sets: tick questions, type a name, and "Save set" sits right next to the name box. A small "Add/edit questions" link is on the sets window too. Two small single-purpose windows instead of one busy combined one.

v2.20.3  (2026-07-16)
    Rebuilt the presets manager to be dead simple, in two clearly separated sections. TOP - "Your questions": your master list. Type a question, click "Add question" - done. Edit or delete the ones you added. BOTTOM - "Question sets (optional)": tick questions, type a set name, click "Save set". No more mixing up "add a question to the list" with "build a set" - each has its own obvious button.

v2.20.2  (2026-07-16)
    Presets: you can ADD a new question directly inside the Presets & Sets manager - a dedicated "Add a new question" box (Ctrl+Enter or the Add button), and the button is now clearly labeled "Add / edit questions…". Adding works in every presets area now, not just editing.

v2.20.1  (2026-07-16)
    Reliability + feedback. (1) Downloads (URL transcribe, save video/audio, Auto-batch) now show LIVE progress - percent and speed - in the status line, instead of sitting silent. (2) A 30-second network timeout means a stalled download (e.g. a Vimeo link that won't respond) now fails with a clear message instead of hanging forever with no sign of life. (3) If a transcription is cancelled or errors - or you close the transcriber window - its Whisper model is unloaded and memory is reclaimed, so an aborted or stuck job can no longer leave RAM tied up and drag the whole app down.

v2.20.0  (2026-07-16)
    Reach your Ask-AI presets and question SETS without transcribing a video first. (1) New "⚙ Presets" button next to the ? in Transcribe video/audio. (2) New "⚙ Manage sets…" button in Auto-batch, next to the Question set dropdown. Both open a standalone manager where you add/edit your questions AND build, load, edit, or delete named sets (the sets Auto-batch runs) - so you can tweak your batch questions any time, between runs.

v2.19.6  (2026-07-16)
    Auto-batch "Clear all" now resets all three areas in one click: the one-line-per-video list at the top, the Question set dropdown (back to none), and the progress log at the bottom.

v2.19.5  (2026-07-16)
    Auto-batch: added a "Clear all" button that wipes both the URL list and the progress log in one click, so you can line up and run another batch without closing the window or stopping anything.

v2.19.4  (2026-07-16)
    Window behavior. (1) The column builder ("Build your list") now closes automatically when you press Start - nothing left open behind you; the list is already carried into Auto-batch. (2) "Auto-batch + Ask AI" and the column builder now open IN FRONT of the transcriber instead of behind it (brought to the front and focused on open).

v2.19.3  (2026-07-16)
    Column builder / Auto-batch fixes. (1) Start no longer requires saving first - that gate is removed (a stray auto-event was also silently un-marking the save, which is why Start seemed dead even after you saved). (2) Start now reliably carries the list over: it fills the Auto-batch box, brings that window to the front, and starts the run (pick a question set there first if you haven't). (3) Added a "Load .xlsx" button on the Auto-batch window itself, so you can upload a saved list straight into it - no need to go through the column builder.

v2.19.2  (2026-07-16)
    Column builder polish. (1) Pasted columns now count INSTANTLY - the URL/Title/Folder counts update the moment you paste, no keystroke needed (switched to the text box's own change event). (2) Auto-normalizer cleans Title and Folder names (never the URL): a colon becomes " -", parentheses are dropped, and characters that break Windows files/folders (/ \ * ? " < > |) become "-", applied to each folder level. It runs automatically on Save/Start, and the cleaned values fill back into the boxes so what you see is exactly what gets saved and used.

v2.19.1  (2026-07-16)
    Rebuilt the Auto-batch column builder the way it should work: THREE tall paste boxes side by side - URLs, Titles, Folders - each with its own horizontal AND vertical scrollbar. Paste a whole column at once (10 URLs, then 10 titles, then 10 folders); line N of each box lines up as video N. Live counts under the boxes flag if a column is uneven. A small ✕ clears one column; "Clear all" wipes everything. Separate "Save" (writes the .xlsx backup) and "Start" (still gated - only after a save). Same window size as Auto-batch.

v2.19.0  (2026-07-16)
    Auto-batch upgrades. (1) New "Build from columns" button (top-right of Auto-batch) opens a bigger pop-up with an editable 3-column grid - URL, Title, Folder - that scrolls both ways so you can check long URLs and lots of rows. Paste three columns straight out of Excel/Sheets to fill it instantly. Save (pick a folder and type a name - no extension needed) writes a real .xlsx backup AND loads the rows into Auto-batch ready to Start; "Load .xlsx" reopens a saved list to re-run. (2) Memory: after each video and after the question loop the finished transcript/audio are dropped and garbage-collected, and the Whisper model is unloaded when the whole batch finishes - lighter RAM with no speed cost.

v2.18.0  (2026-07-16)
    AI providers leveled up. (1) New "OpenAI Codex (subscription)" provider - use GPT-5.5 on your ChatGPT plan with NO API key, through the local Codex CLI (install Codex and run "codex login" once; works on this PC only). (2) OpenRouter added as a first-class provider - one key, hundreds of models. (3) "Refresh" button pulls the provider's live model list straight into the dropdown, so you never type a model name. (4) "Test" button fires one tiny call and shows a check or the exact error - for any provider, Codex included.

v2.17.0  (2026-07-16)
    Auto-batch + Ask AI (new). Paste a block of videos, one per line as "URL | Title | folder\subfolder" (title and folder optional; blank title uses the video's own title). For each video in turn, EchoQuill downloads and SAVES the video and the audio, transcribes and saves the transcript, then runs one of your saved question SETS against that video and saves the answers as a "<name> - Q&A.txt" - all into that line's folder, created as deep as you type (each backslash = a nested level). Live progress line + Stop button; each video's answers come only from its own transcript. Opens from the new "Auto-batch + Ask AI..." button next to Batch in the video transcriber.

v2.16.3  (2026-07-16)
    Save dialogs now default to the correct folder. Transcript "Save as .txt" opens in your Transcriptions folder, pre-filled with the video's title; Export and Export-audio default to your EchoQuill folder. (Meeting and Read-aloud saves already did.) Verified every "Open folder" button opens its own feature's folder.

v2.16.2  (2026-07-16)
    Meeting tab gets the same power presets as the video Ask AI: an "Ask several..." batch dialog - tick multiple preset questions, run them in a row, each answer drops into the recording box. Save a checked group as a named SET and reload it anytime.

v2.16.1  (2026-07-16)
    FIX - installers were not publishing. The CI "create release" step got a 404 (the workflow token could not create releases). Added contents:write permission + an explicit token so releases publish and the in-app updater sees new versions again.

v2.16.0  (2026-07-16)
    Ask AI power presets (video transcriber): (1) "Auto-save answers" checkbox (default on). (2) "Ask several..." batch dialog - tick multiple preset questions and run them in a row, each saved to the Q&A file. (3) Saved question SETS - save a checked group as a named set and reload it anytime.

v2.15.10  (2026-07-16)
    Ask-AI preset manager: Add and Edit now use a wide multi-line block box (was a cramped field). Applies to the video transcriber Ask AI and Meeting presets.

v2.15.9  (2026-07-16)
    Left-menu scrollbar is now a SMALL fixed ~40px blue thumb that slides as you scroll. Draggable, always visible.

v2.15.8  (2026-07-16)
    Left menu now has an ALWAYS-visible blue scrollbar (no more auto-hide). Any mode.

v2.15.7  (2026-07-16)
    All scrollbars now accent-blue (light + dark); right-click pill menu dismisses on click-away; phone-share token lengthened.

v2.15.0  (2026-07-16)
    Settings cleanup + What's New. Scroll panes auto-hide when content fits (no more pointless bars on Stats/License/About); the text-box sections (Transcription, History, Help, Feedback, Dictionary) drop the outer pane so only the box's own scrollbar shows - no more double bars. Help updated with Meeting, Read aloud & phone. New 'What's New' section shows the full changelog (Pro + Free) in a scrollable box; CHANGELOG.md added.

v2.14.2  (2026-07-16)
    FIX - the standalone Read-aloud window was missing the '🎙 Convert to audio' button (its layout had reverted in an earlier reset while the instructions still referenced it). Restored: 'Load a document' + 'Convert to audio' sit together above the text box, matching the Settings section.

v2.14.1  (2026-07-16)
    (1) Read-aloud clarity - plain 1-2-3 instructions, 'Open a document' -> 'Load a document', 'Text to convert to audio' label, clearer tooltips. (2) Recent transcriptions now work like the Clips tray: drag a line onto any text box to drop it, or click to paste into your last app.

v2.14.0  (2026-07-15)
    'Listen on my phone' - a button in Read-aloud shows a QR code; scan it on a phone on the same WiFi to open a little page listing your narrations (stream or download). Local-network only, random-token URL, Range/seek streaming, no accounts, no cloud, no matching logins needed.

v2.13.5  (2026-07-15)
    fix double scrollbar in Meeting and Read-aloud - those sections no longer sit inside an outer scroll pane, so the transcript box's own internal scrollbar is the only one (matches the standalone windows).

v2.13.4  (2026-07-15)
    Read-aloud layout - 'Open a document' and 'Convert to audio' now sit together right above the text (natural open->convert flow); Voice + Load voices on their own row. Window width unchanged.

v2.13.3  (2026-07-15)
    'Save narrations to...' - point Read-aloud at any folder (e.g. a OneDrive/Drive/Dropbox synced folder) so MP3s appear on your phone automatically. Becomes the default; 'Use default' disconnects back to Documents/EchoQuill/Narration. In both the window and Settings.

v2.13.2  (2026-07-15)
    Read-aloud gets a clear '🎙 Convert to audio' button (Play no longer secretly generates) + the 2.13.1 fixes (unique temp file per render; right-click menu parented to the clicked field).

v2.13.1  (2026-07-15)
    fix two Read-aloud bugs - (1) 'Permission denied ...readaloud.wav' on a 2nd transcript: each render now writes a unique temp file and the player deletes the previous one (the open file was locked). (2) crash-log 'bad window path name' on right-click: the Cut/Copy/Paste menu is now parented to the field you clicked instead of a possibly-closed window.

v2.13.0  (2026-07-15)
    Read-aloud audio player - Play/Pause, Stop, and a seekable timeline you can drag to scrub/relisten. Built on Windows MCI (ctypes/winmm) - no new deps, no ffmpeg. Audio is generated once (one charge); pause/seek/replay are free. In both the window and the Settings section.

v2.12.6  (2026-07-15)
    scrollbars app-wide - one clean piece (no arrow buttons), medium-gray auto-sizing thumb that's visible on light AND dark (was white/invisible in light mode), accent colour while dragging.

v2.12.5  (2026-07-15)
    Read-aloud cost guard - live character counter + a 'this is N characters (~N ElevenLabs credits), generate anyway?' confirmation before any generation over 5k chars, in both the window and the Settings section. Stops surprise credit burns.

v2.12.4  (2026-07-15)
    CRITICAL - make the event loop unkillable. _poll only caught queue.Empty, so ANY exception in a window/handler killed the whole loop (dictation + every menu action dead, pill still visible). Now each event is isolated; crashes are logged to crash.log and the app keeps running. Adds tk report_callback_exception logging.

v2.12.3  (2026-07-15)
    FIX blank Settings panel - _build_read_aloud used helptip without importing it (NameError aborted the whole section build). Add scripts/check_undefined.py (pyflakes) + CI guard so a missing import can never blank a panel again.

v2.12.2  (2026-07-15)
    fix Read-aloud playback/save - drop ffmpeg entirely (raw PCM -> winsound for Play, direct MP3 concat for Save); every failure now pops a dialog and writes tts_error.log. This fixes 'made N chunks then nothing happened'.

v2.12.1  (2026-07-15)
    add 'Read aloud' as its own section in the Settings sidebar (next to Meeting), in addition to the existing tray + overlay shortcuts

v2.12.0  (2026-07-15)
    Read aloud (Text-to-speech) - paste text or open a .txt/.md/.docx/.pdf, pick an ElevenLabs voice, Play or Save as MP3 into Documents/EchoQuill/Narration. Pro, bring-your-own ElevenLabs key (kept in Credential Manager). Menu entries in tray + overlay.

v2.11.0  (2026-07-15)
    delete folders + folder controls in the edit dialog (add/remove/delete, migrates on save); preset dropdowns show full text on hover + Meeting menu truncated to compact width; copy/paste + right-click fixed in all fields (direct clipboard handlers, selection captured before menu opens)

v2.10.0  (2026-07-14)
    Ask AI re-binds to current video (fix cross-video mix-up); folders in Clips + Recent (custom 30-char dialog); Clips folder + Save/Open; standardized button bars; Meeting preset word-wrap + pinned Ask

v2.9.3  (2026-07-14)
    Ask AI about this video now reads the video's title + URL + full transcript (not the description). Answers plainly with only what's present - no 'not found'/negative filler, no invented links. Plus: saved Q&A blocks are separated by two rows of 50 asterisks.

v2.9.2  (2026-07-14)
    Approved batch: fix Ollama Cloud model list (kimi-k2.7 -> kimi-k2.7-code, verified against ollama.com; default -> qwen3.5), raise AI timeout 45->180s (gpt-oss:120b/thinking models were timing out). Ask AI presets: manager moved to the BOTTOM of the dropdown (add/edit/delete your own; defaults locked). Add Clear + Open-folder to 'Ask AI about this video'. Real always-visible right-side scrollbar on every text box (safe wrapper, no freeze).

v2.9.1  (2026-07-14)
    Revert the self-updating yt-dlp engine (2.8.0). Evidence: the YouTube download code is byte-identical to the last known-good version, so the only thing that changed was the engine version. The auto-updater force-swapped the bundled yt-dlp for the newest (most locked-down) copy on every launch. Back to the bundled engine; removed the Update-engine/Restart UI. Cookies paste box kept.

v2.9.0  (2026-07-14)
    Quality pass (2.9.0): verified every UI button/handler is wired (whole-app static scan, now enforced in CI so a broken build can't publish). Confirmed Ollama Cloud (ollama.com/api, gpt-oss:20b), Meeting Ask-AI presets, and Clips folders are all correctly hooked up. Restart button + simplified single sign-in retained. No new features - correctness + coherence.

v2.8.3  (2026-07-14)
    Clarify cookies: use the extension's 'Export All Cookies' so ONE file covers every logged-in site (YouTube AND Skool), since they use different cookies. v2.8.3

v2.8.2  (2026-07-14)
    Add a real Restart button after engine updates (shows only when a restart is needed; app relaunches itself). Simplify Transcription: one sign-in method (paste cookies, covers YouTube+Skool+member-only) instead of two overlapping ones. Clarify that the 'do not edit' header in cookies is normal. v2.8.2

v2.8.1  (2026-07-14)
    Fix right-click Cut/Copy/Paste: menu now calls grab_release (it was flashing shut on Windows) and focuses the field so Paste lands there. Also bind middle-click. Right-click paste works in all text fields now. v2.8.1

v2.8.0  (2026-07-14)
    Self-updating video engine: EchoQuill now pulls the latest yt-dlp (pure-python wheel) into AppData and uses it, auto-refreshing on launch + an 'Update engine now' button — so YouTube changes stop breaking downloads. Redo YouTube cookies as a paste box with Save/Clear (paste exported cookies straight in). v2.8.0

v2.7.7  (2026-07-14)
    YouTube auth: Chrome locks/encrypts its cookie DB (yt-dlp #7271). Add a Cookies file (cookies.txt) option in Settings > Transcription (most reliable, works around Chrome), prefer it over browser cookies, and give a plain-language error pointing to Firefox or a cookies.txt. v2.7.7

v2.7.6  (2026-07-14)
    YouTube 'confirm you're not a bot' errors now show plain guidance in the transcriber + batch: turn on Settings > Transcription > Sign in via browser. (This is YouTube's anti-bot escalation; cookies-from-browser is the fix and is already supported.) v2.7.6

v2.7.5  (2026-07-14)
    CRITICAL: define _preset_add_current/_preset_remove_current (the +/trash buttons referenced them but they were never added). Their absence threw AttributeError while building the Meeting panel, blanking the entire Settings window from Meeting onward (incl. AI Enhancement). Settings renders fully again. v2.7.5

v2.7.4  (2026-07-14)
    Fix Ollama Cloud default model (was a non-Ollama 'gemini-3' id -> real gpt-oss:20b + catalog ids). Add +/trash inline preset save/remove to the video 'Ask AI about this video' (parity with Meeting). v2.7.4

v2.7.3  (2026-07-14)
    HOTFIX: revert the auto-scrollbar in dark_text — packing a scrollbar inside the yscrollcommand callback caused an infinite Tk geometry loop that froze the whole app (windows wouldn't open, menu/quit dead). Text boxes scroll via wheel again; will re-add visible scrollbars the safe wrapped way later. v2.7.3

v2.7.2  (2026-07-14)
    Clips vault (Pro): folders in the Favorites tab — a Folder filter + per-clip move-to-folder (type a name to create). Meeting: inline + save / trash-remove preset buttons instead of a separate manage dialog. v2.7.2

v2.7.1  (2026-07-14)
    Fix AI 404 with Ollama Cloud: ollama.com only serves the native /api/chat (not OpenAI /v1). New ai_call routes native for ollama.com and any /api base; OpenAI-compat otherwise. Ollama Cloud default + saved URLs migrated to https://ollama.com/api. Applies to dictation cleanup, Ask-AI and the editor. v2.7.1

v2.7.0  (2026-07-14)
    Tooltips: only one open at a time, always closes on leave (poll catches missed leaves). Real visible auto-scrollbars on every text box. Meeting: '?' help by the title, clearer 'Name this meeting/recording' label. Ask AI replaces Summarize in Meeting + preset-question dropdown (with add/remove your own) in both Meeting and the video transcriber. v2.7.0

v2.6.6  (2026-07-14)
    Perf + UX: Recent transcriptions now lazy/paged (only the visible page is parsed — snappy with thousands). Every text box scrolls internally (wheel scrolls the text, not the page) app-wide. v2.6.6

v2.6.5  (2026-07-14)
    Meeting tab overhaul: tooltips everywhere, Name required before Start, Save opens in Meetings folder, added Copy/Open-folder/Clear (parity with transcriber), fixed-height text box so action buttons are always visible + internal scrolling, temp-file cleanup after screen recording, add Clips subfolder. v2.6.5

v2.6.4  (2026-07-13)
    Meeting capture fix: init COM multithreaded (MTA) on the WASAPI thread and pick the loopback device robustly - fixes 'Nothing captured'. Clearer diagnostics (no-audio vs silence). v2.6.4

v2.6.3  (2026-07-13)
    Installer: per-user install (PrivilegesRequired=lowest) so silent auto-updates need no admin - fixes 'DeleteFile failed code 5 Access denied' in Program Files. Add Meeting/Record to the pill + tray menus. Make Meeting a Pro feature (free shows it locked with Upgrade to Pro). v2.6.3

v2.6.2  (2026-07-13)
    Fix Meeting recording error 0x800401F0 (CoInitialize the WASAPI capture thread). Organize output into one Documents/EchoQuill folder with subfolders (Transcriptions, Meetings); meeting transcripts + recordings save to Meetings. v2.6.2

v2.6.1  (2026-07-13)
    Meeting/Record: add 'Also capture the screen' — records desktop video (ffmpeg gdigrab) + system audio, muxes to MP4, and transcribes. Turns it into a full Zoom/Meet/webinar recorder, not just audio. Bundles ffmpeg via imageio-ffmpeg. v2.6.1

v2.6.0  (2026-07-13)
    New Meeting/Record tab: capture system audio (+ optional mic) and transcribe locally - works for calls, webinars, and any playing video incl. Skool (no URL). Adds AI 'Summarize' + save. Sidebar reordered: General, then services A-Z (incl. Meeting), then History/Stats, then License/Help/Feedback/About. v2.6.0

v2.5.8  (2026-07-13)
    Transcriber layout: put Keep audio / Keep video checkboxes and Find in transcript on one row (fills the empty right side). v2.5.8

v2.5.7  (2026-07-13)
    Keep video file: now downloads the video FIRST (before the long transcription) so the signed Skool link is still valid, with visible status and a saved-file note. Uses a mergeless 'best' format so it works without extra ffmpeg steps. v2.5.7

v2.5.6  (2026-07-13)
    Transcriber: optional 'Name this transcript' box. Leave blank for the video's own title; type a name and the transcript (and any kept audio/video) saves under it automatically - ideal for Skool videos that have no title. v2.5.6

v2.5.5  (2026-07-13)
    Transcriber: add 'Keep audio file' and 'Keep video file' checkboxes (default OFF). Keeps the downloaded audio and/or downloads the full video into the transcripts folder, with Skool Referer + browser-cookies support. v2.5.5

v2.5.4  (2026-07-13)
    Skool support: auto-add Referer/Origin for skool.com and .m3u8 (signed HLS), plus optional 'Sign in via browser' (yt-dlp cookies-from-browser) for member-only videos. Settings > Transcription dropdown + help text. v2.5.4

v2.5.3  (2026-07-13)
    Update install now runs the installer via a hidden waiter that starts only AFTER EchoQuill has fully exited - fixes the green banner 'close all instances' / app-not-closing race. Fixes both the banner and the About button routes. v2.5.3

v2.5.2  (2026-07-13)
    Recent transcriptions: drop the static caption line, add a hover '?' help next to the title (consistent with the other windows). Real per-icon tooltips remain. v2.5.2

v2.5.1  (2026-07-13)
    Fix tooltips not showing inside scrolling lists (ignore the spurious mouse-leave when the tip window maps; delayed cursor-anchored tooltip). Add tooltips across all windows: transcriber, batch, Ask AI, recent-transcriptions paging/tabs/delete, clips tabs/close. v2.5.1

v2.5.0  (2026-07-13)
    Recent transcriptions now works like the Clips tray: per-row star/edit/delete icons, a Recent/Favorites tab (Favorite pulls up only favorites), real search box with placeholder, tooltips. Clips search bar redone the same way (placeholder, no bare emoji) + row tooltips. v2.5.0

v2.4.9  (2026-07-12)
    Editor: clean layout (Save/Cancel + Ask AI never overlap), the AI instruction is now an obvious bordered field with placeholder, visible status feedback, and a tooltip. Tooltips + clear hints on all Ask AI buttons. v2.4.9

v2.4.8  (2026-07-12)
    Fix update install loop: hard-exit on update (frees single-instance mutex + file locks instantly), relaunched copy waits out the stale lock, exit immediately when installer launches. v2.4.8

v2.4.7  (2026-07-12)
    Favorite is now a real toggle (click again to un-favorite). Help '?' is a hover tooltip next to the title (no click, no 'New here?'). v2.4.7

v2.4.6  (2026-07-12)
    Edit dialog: Save always visible, opens beside the tray, + Ask AI (rewrite/reformat/answer in place). Remove ping watchdog window; installer relaunches silently. v2.4.6

v2.4.5  (2026-07-12)
    In-app update banner + Install button in Settings; auto-check on every open; drop floating desktop badge. v2.4.5

v2.4.4  (2026-07-12)
    Recent transcriptions: fit buttons, double/right-click edit, right-click menu, ★ favorites. v2.4.4

v2.4.3  (2026-07-12)
    Fix update checker: point Pro at echoquill-pro repo (was reading free repo, so Pro never saw updates). v2.4.3

v2.4.2  (2026-07-12)
    Edit on the visible top toolbar (Newer/Older/page line); edit clips in the tray (✎)

v2.4.1  (2026-07-12)
    Edit button visible (moved left, wider window)

v2.4.0  (2026-07-12)
    '?' help icons on Clips, Transcriber, and Ask AI windows (how-to incl. drag/click paste + admin note)

v2.3.3  (2026-07-12)
    trigger public build (auto-update now fully one-click from GitHub)

v2.3.2  (2026-07-12)
    Pro auto-update identical to free (GitHub download+install) — one-click the moment the repo is public

v2.3.1  (2026-07-12)
    Pro updates point to GitHub (not Lemon Squeezy) — opens the Pro releases page to grab the installer

v2.3.0  (2026-07-12)
    auto update-check twice daily + green corner badge

v2.2.3  (2026-07-12)
    edit transcription text and save it (Recent transcriptions → Edit)

v2.2.2  (2026-07-09)
    v2.2.2 CRITICAL: API/license keys persist across updates — load() resolves the vault; bundle keyring Windows backend

v2.2.1  (2026-07-09)
    drag-and-drop audio/video upload → auto-transcribe (Pro)

v2.2.0  (2026-07-09)
    light/dark/system theme + optional audio recording history (budget + zip export)

v2.1.7  (2026-07-09)
    Edit button for dictionary entries

v2.1.6  (2026-07-09)
    manage transcriptions — multi-select, Select all, Delete selected, Delete all (paged)

v2.1.5  (2026-07-09)
    FIX Recent transcriptions freeze (self._pro used before assignment); safe close + empty state

v2.1.4  (2026-07-09)
    Stop button on batch transcription too

v2.1.3  (2026-07-09)
    Stop button on the transcriber

v2.1.2  (2026-07-06)
    keys stored in Windows Credential Manager (survive updates); docs updated

v2.1.1  (2026-07-06)
    remove pointless 'Search the web instead' button from Ask AI

v2.1.0  (2026-07-06)
    Pro build unlocks all features unconditionally (no license limit until a store exists)

v2.0.9  (2026-07-06)
    separate engine per window (no freeze); Ask AI save-answer (title - question, appends, stays open); key strip; batch own engine one-at-a-time

v2.0.8  (2026-07-06)
    clearer checkbox label 'Format dictation with AI'

v2.0.7  (2026-07-06)
    Pro update check reads public version manifest (works for private builds, no embedded token)

v2.0.6  (2026-07-06)
    current model lineup with thinking labels + fast defaults; timeout 20

v2.0.5  (2026-07-06)
    AI enhancement fails fast (6s)

v2.0.4  (2026-07-06)
    AI opt-in for dictation; keep_alive latency fix; GLM; slimmer AI panel; ask_ai keep_alive

v2.0.3  (2026-07-06)
    Ask AI copy button always visible + confirmation; AI settings note about local-model speed

v2.0.2  (2026-07-06)
    optional Administrator mode + elevated-app warning

v2.0.1  (2026-07-06)
    installer refreshes the Windows icon cache

v2.0.0  (2026-07-06)
    EchoQuill Pro v2.0.0 — license activation, unlimited transcriptions, Favorites, unlimited clips, Ask AI with timestamps

============================================================
ECHOQUILL FREE
============================================================

v1.23.0  (2026-07-16)
    PARITY with Pro - brings Free up to date. NEW: Read aloud (Text-to-speech) with the audio player, Save-to-folder, and 'Listen on my phone' (QR over local WiFi). Reliability: crash-proof event loop + crash.log; copy/paste + right-click menu fix. UX: app-wide clean auto-hiding scrollbars (no more double/pointless bars); Recent transcriptions drag/click like the Clips tray. Help updated (Meeting, Read aloud & phone); new 'What's New' changelog section + CHANGELOG.md.

v1.22.0  (2026-07-15)
    delete folders + folder controls in the edit dialog; Meeting preset dropdown hover + truncate; copy/paste + right-click fixed in all fields

v1.21.0  (2026-07-14)
    folders in Clips + Recent (custom 30-char dialog); Clips folder + Save/Open; standardized button bars; Meeting preset word-wrap + pinned Ask

v1.20.2  (2026-07-14)
    Approved batch: fix Ollama Cloud model list (kimi-k2.7 -> kimi-k2.7-code, verified against ollama.com; default -> qwen3.5), raise AI timeout 45->180s (gpt-oss:120b/thinking models were timing out). Ask AI presets: manager moved to the BOTTOM of the dropdown (add/edit/delete your own; defaults locked). Add Clear + Open-folder to 'Ask AI about this video'. Real always-visible right-side scrollbar on every text box (safe wrapper, no freeze).

v1.20.1  (2026-07-14)
    Revert the self-updating yt-dlp engine (2.8.0). Evidence: the YouTube download code is byte-identical to the last known-good version, so the only thing that changed was the engine version. The auto-updater force-swapped the bundled yt-dlp for the newest (most locked-down) copy on every launch. Back to the bundled engine; removed the Update-engine/Restart UI. Cookies paste box kept.

v1.20.0  (2026-07-14)
    Quality pass (2.9.0): verified every UI button/handler is wired (whole-app static scan, now enforced in CI so a broken build can't publish). Confirmed Ollama Cloud (ollama.com/api, gpt-oss:20b), Meeting Ask-AI presets, and Clips folders are all correctly hooked up. Restart button + simplified single sign-in retained. No new features - correctness + coherence.

v1.19.3  (2026-07-14)
    Clarify cookies: use the extension's 'Export All Cookies' so ONE file covers every logged-in site (YouTube AND Skool), since they use different cookies. v1.19.3

v1.19.2  (2026-07-14)
    Add a real Restart button after engine updates (shows only when a restart is needed; app relaunches itself). Simplify Transcription: one sign-in method (paste cookies, covers YouTube+Skool+member-only) instead of two overlapping ones. Clarify that the 'do not edit' header in cookies is normal. v1.19.2

v1.19.1  (2026-07-14)
    Fix right-click Cut/Copy/Paste: menu now calls grab_release (it was flashing shut on Windows) and focuses the field so Paste lands there. Also bind middle-click. Right-click paste works in all text fields now. v1.19.1

v1.19.0  (2026-07-14)
    Self-updating video engine: EchoQuill now pulls the latest yt-dlp (pure-python wheel) into AppData and uses it, auto-refreshing on launch + an 'Update engine now' button — so YouTube changes stop breaking downloads. Redo YouTube cookies as a paste box with Save/Clear (paste exported cookies straight in). v1.19.0

v1.18.7  (2026-07-14)
    YouTube auth: Chrome locks/encrypts its cookie DB (yt-dlp #7271). Add a Cookies file (cookies.txt) option in Settings > Transcription (most reliable, works around Chrome), prefer it over browser cookies, and give a plain-language error pointing to Firefox or a cookies.txt. v1.18.7

v1.18.6  (2026-07-14)
    YouTube 'confirm you're not a bot' errors now show plain guidance in the transcriber + batch: turn on Settings > Transcription > Sign in via browser. (This is YouTube's anti-bot escalation; cookies-from-browser is the fix and is already supported.) v1.18.6

v1.18.5  (2026-07-14)
    CRITICAL: define _preset_add_current/_preset_remove_current (the +/trash buttons referenced them but they were never added). Their absence threw AttributeError while building the Meeting panel, blanking the entire Settings window from Meeting onward (incl. AI Enhancement). Settings renders fully again. v1.18.5

v1.18.4  (2026-07-14)
    Fix Ollama Cloud default model (was a non-Ollama 'gemini-3' id -> real gpt-oss:20b + catalog ids). Add +/trash inline preset save/remove to the video 'Ask AI about this video' (parity with Meeting). v1.18.4

v1.18.3  (2026-07-14)
    HOTFIX: revert the auto-scrollbar in dark_text — packing a scrollbar inside the yscrollcommand callback caused an infinite Tk geometry loop that froze the whole app (windows wouldn't open, menu/quit dead). Text boxes scroll via wheel again; will re-add visible scrollbars the safe wrapped way later. v1.18.3

v1.18.2  (2026-07-14)
    Clips vault (Pro): folders in the Favorites tab — a Folder filter + per-clip move-to-folder (type a name to create). Meeting: inline + save / trash-remove preset buttons instead of a separate manage dialog. v1.18.2

v1.18.1  (2026-07-14)
    Fix AI 404 with Ollama Cloud: ollama.com only serves the native /api/chat (not OpenAI /v1). New ai_call routes native for ollama.com and any /api base; OpenAI-compat otherwise. Ollama Cloud default + saved URLs migrated to https://ollama.com/api. Applies to dictation cleanup, Ask-AI and the editor. v1.18.1

v1.18.0  (2026-07-14)
    Tooltips: only one open at a time, always closes on leave (poll catches missed leaves). Real visible auto-scrollbars on every text box. Meeting: '?' help by the title, clearer 'Name this meeting/recording' label. Ask AI replaces Summarize in Meeting + preset-question dropdown (with add/remove your own) in both Meeting and the video transcriber. v1.18.0

v1.17.6  (2026-07-14)
    Perf + UX: Recent transcriptions now lazy/paged (only the visible page is parsed — snappy with thousands). Every text box scrolls internally (wheel scrolls the text, not the page) app-wide. v1.17.6

v1.17.5  (2026-07-14)
    Meeting tab overhaul: tooltips everywhere, Name required before Start, Save opens in Meetings folder, added Copy/Open-folder/Clear (parity with transcriber), fixed-height text box so action buttons are always visible + internal scrolling, temp-file cleanup after screen recording, add Clips subfolder. v1.17.5

v1.17.4  (2026-07-13)
    Meeting capture fix: init COM multithreaded (MTA) on the WASAPI thread and pick the loopback device robustly - fixes 'Nothing captured'. Clearer diagnostics (no-audio vs silence). v1.17.4

v1.17.3  (2026-07-13)
    Installer: per-user install (PrivilegesRequired=lowest) so silent auto-updates need no admin - fixes 'DeleteFile failed code 5 Access denied' in Program Files. Add Meeting/Record to the pill + tray menus. Make Meeting a Pro feature (free shows it locked with Upgrade to Pro). v1.17.3

v1.17.2  (2026-07-13)
    Fix Meeting recording error 0x800401F0 (CoInitialize the WASAPI capture thread). Organize output into one Documents/EchoQuill folder with subfolders (Transcriptions, Meetings); meeting transcripts + recordings save to Meetings. v1.17.2

v1.17.1  (2026-07-13)
    Meeting/Record: add 'Also capture the screen' — records desktop video (ffmpeg gdigrab) + system audio, muxes to MP4, and transcribes. Turns it into a full Zoom/Meet/webinar recorder, not just audio. Bundles ffmpeg via imageio-ffmpeg. v1.17.1

v1.17.0  (2026-07-13)
    New Meeting/Record tab: capture system audio (+ optional mic) and transcribe locally - works for calls, webinars, and any playing video incl. Skool (no URL). Adds AI 'Summarize' + save. Sidebar reordered: General, then services A-Z (incl. Meeting), then History/Stats, then License/Help/Feedback/About. v1.17.0

v1.16.17  (2026-07-13)
    Transcriber layout: put Keep audio / Keep video checkboxes and Find in transcript on one row (fills the empty right side). v1.16.17

v1.16.16  (2026-07-13)
    Keep video file: now downloads the video FIRST (before the long transcription) so the signed Skool link is still valid, with visible status and a saved-file note. Uses a mergeless 'best' format so it works without extra ffmpeg steps. v1.16.16

v1.16.15  (2026-07-13)
    Transcriber: optional 'Name this transcript' box. Leave blank for the video's own title; type a name and the transcript (and any kept audio/video) saves under it automatically - ideal for Skool videos that have no title. v1.16.15

v1.16.14  (2026-07-13)
    Transcriber: add 'Keep audio file' and 'Keep video file' checkboxes (default OFF). Keeps the downloaded audio and/or downloads the full video into the transcripts folder, with Skool Referer + browser-cookies support. v1.16.14

v1.16.13  (2026-07-13)
    Skool support: auto-add Referer/Origin for skool.com and .m3u8 (signed HLS), plus optional 'Sign in via browser' (yt-dlp cookies-from-browser) for member-only videos. Settings > Transcription dropdown + help text. v1.16.13

v1.16.12  (2026-07-13)
    Update install now runs the installer via a hidden waiter that starts only AFTER EchoQuill has fully exited - fixes the green banner 'close all instances' / app-not-closing race. Fixes both the banner and the About button routes. v1.16.12

v1.16.11  (2026-07-13)
    Recent transcriptions: drop the static caption line, add a hover '?' help next to the title (consistent with the other windows). Real per-icon tooltips remain. v1.16.11

v1.16.10  (2026-07-13)
    Fix tooltips not showing inside scrolling lists (ignore the spurious mouse-leave when the tip window maps; delayed cursor-anchored tooltip). Add tooltips across all windows: transcriber, batch, Ask AI, recent-transcriptions paging/tabs/delete, clips tabs/close. v1.16.10

v1.16.9  (2026-07-13)
    Recent transcriptions now works like the Clips tray: per-row star/edit/delete icons, a Recent/Favorites tab (Favorite pulls up only favorites), real search box with placeholder, tooltips. Clips search bar redone the same way (placeholder, no bare emoji) + row tooltips. v1.16.9

v1.16.8  (2026-07-12)
    Editor: clean layout (Save/Cancel + Ask AI never overlap), the AI instruction is now an obvious bordered field with placeholder, visible status feedback, and a tooltip. Tooltips + clear hints on all Ask AI buttons. v1.16.8

v1.16.7  (2026-07-12)
    Fix update install loop: hard-exit on update (frees single-instance mutex + file locks instantly), relaunched copy waits out the stale lock, exit immediately when installer launches. v1.16.7

v1.16.6  (2026-07-12)
    Favorite is now a real toggle (click again to un-favorite). Help '?' is a hover tooltip next to the title (no click, no 'New here?'). v1.16.6

v1.16.5  (2026-07-12)
    Edit dialog: Save always visible, opens beside the tray, + Ask AI (rewrite/reformat/answer in place). Remove ping watchdog window; installer relaunches silently. v1.16.5

v1.16.4  (2026-07-12)
    In-app update banner + Install button in Settings; auto-check on every open; drop floating desktop badge. v1.16.4

v1.16.3  (2026-07-12)
    Recent transcriptions: fit buttons, double/right-click edit, right-click menu, ★ favorites. v1.16.3

v1.16.2  (2026-07-12)
    Edit on the visible top toolbar (with page count); edit clips directly in the tray (✎)

v1.16.1  (2026-07-12)
    Edit button moved to left of the transcriptions bar so it's never clipped off-screen; wider window

v1.16.0  (2026-07-12)
    '?' help icon on the Clips tray and Transcriber windows with how-to (click/drag to paste, admin-rights note)

v1.15.0  (2026-07-12)
    auto update-check twice daily + green corner badge (hover to see version, click to update)

v1.14.2  (2026-07-12)
    edit transcription text and save it (Recent transcriptions → Edit)

v1.14.1  (2026-07-09)
    v1.14.1 CRITICAL: API key now persists across updates — load() resolves the Credential Manager vault (was returning a marker string, causing 401); bundle keyring Windows backend

v1.14.0  (2026-07-09)
    light/dark/system theme + optional audio recording history (budget + zip export)

v1.13.23  (2026-07-09)
    Edit button for dictionary entries

v1.13.22  (2026-07-09)
    manage transcriptions — multi-select, Select all, Delete selected, Delete all

v1.13.21  (2026-07-09)
    harden Recent transcriptions window (safe close, empty state, no crash)

v1.13.20  (2026-07-09)
    Stop button on batch transcription too

v1.13.19  (2026-07-09)
    Stop button on the transcriber to cancel an in-progress transcription

v1.13.18  (2026-07-06)
    store API/license keys in Windows Credential Manager so they survive updates; docs updated

v1.13.17  (2026-07-06)
    transcription windows use their own engine (never block dictation); AI key whitespace-stripped

v1.13.16  (2026-07-06)
    clearer checkbox label 'Format dictation with AI'

v1.13.15  (2026-07-06)
    current model lineup (GLM-5.2, DeepSeek-V4, Qwen3.5, GPT-5.4, Claude, Gemini-3-flash) with thinking labels, fast defaults, timeout back to 20; AI stays optional for dictation

v1.13.14  (2026-07-06)
    AI enhancement fails fast (6s) so a misconfigured provider can't stall dictation

v1.13.13  (2026-07-06)
    AI only formats dictation when opted in; keep_alive fixes Ollama cold-start latency; GLM provider; slimmer AI panel

v1.13.12  (2026-07-06)
    optional Administrator mode + auto-warning when dictating into elevated apps

v1.13.11  (2026-07-06)
    installer refreshes the Windows icon cache so version badges update

v1.13.10  (2026-07-06)
    press ESC to cancel an in-progress dictation

v1.13.9  (2026-07-06)
    reopening Settings now reliably brings the existing window to the front

v1.13.8  (2026-07-06)
    update relaunch hardened — watchdog restart + /CURRENTUSER for silent per-user installs

v1.13.7  (2026-07-06)
    AI defaults now STRUCTURE output — email layout, bullet-pointed notes, document paragraphs (formatting, not tone)

v1.13.6  (2026-07-05)
    installer also sweeps leftover echoquill_ temp audio from any prior version

v1.13.5  (2026-07-05)
    unsaved-changes prompt, auto context tones, temp cleanup, restore missing _time_at

v1.13.4  (2026-07-05)
    v1.13.4 CRITICAL: fix dictation crash (raw before assignment); silent auto-relaunching updates; inline per-app tone fields; settings layout fix

v1.13.3  (2026-07-05)
    self-cleaning installer — auto-closes app, sweeps old temp unpacks and stale autostart, upgrades in place

v1.13.2  (2026-07-05)
    folder-format build to reduce antivirus false positives; portable download becomes a zip

v1.13.1  (2026-07-05)
    in-app Feedback page; expanded README comparison table

v1.13.0  (2026-07-05)
    v1.13: one-click updates, URL normalizing (Shorts fix), timestamps on search, per-app tone editor, keep-awake, export-all, first-run welcome

v1.12.0  (2026-07-05)
    v1.12: voice-command recognition overhaul — vocabulary-primed decoding, beam search for commands, web shortcuts (youtube, gmail, zillow...)

v1.11.6  (2026-07-05)
    Settings: Save button only on tabs with settings; README install section; upgrade links to echo-quill.com

v1.11.5  (2026-07-05)
    Upgrade links point to echo-quill.com

v1.11.4  (2026-07-05)
    Clips tray rebuilt: working search, paste-to-last-app on click, true carry-and-drop drag

v1.11.3  (2026-07-05)
    Free tier: clip history capped at 10 (Pro: unlimited + Favorites)

v1.11.2  (2026-07-05)
    Upgrade path: Pro link in settings sidebar, transcriber windows, and limit message ($5/mo, $39/yr)

v1.11.1  (2026-07-05)
    Free tier: 5 lifetime video transcriptions; dictation unlimited forever
"""


import re as _re
_parts = TEXT.split("ECHOQUILL FREE")
PRO_COUNT = len(_re.findall(r"(?m)^v\d", _parts[0]))
FREE_COUNT = len(_re.findall(r"(?m)^v\d", _parts[1])) if len(_parts) > 1 else 0
