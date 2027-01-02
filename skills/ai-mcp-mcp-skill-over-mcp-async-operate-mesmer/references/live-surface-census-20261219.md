# Live surface census — mesmer (2026-12-19, GQ-05 wave 3)

Read-only primo reads via primo-ssh in the refresh act. No service started; no binary invoked (mesmer `--version` is not a safe bounded probe — L06).

- Binary: primo `~/.local/opt/mesmer/bin/mesmer`, sha256 `bfc9fc748a9e92757fc7f5bab0bc56d8e3fe10f0304c0cbcd31dc51a20725c6e`, 6,549,856 B, dated 2026-12-15. Backups: `mesmer.bak-20261211-pre-feature-landing`, `mesmer.bak-20261215-xdg`.
- Agent card: primo `~/.local/opt/mesmer/specs/agent-card.json` — version 0.2.0, generated 2026-12-16, gunsmith 0.8.0, sourceCommit `e7b1a35`, invocation `~/.local/opt/mesmer/bin/mesmer`, socket `/run/user/1000/mesmer.sock`, transport socket-activated, era `2026-07-28`, registry `io.github.NTRanch/mesmer`, 15 tools: canon_show, composite_deliver, consent_profile_amend, consent_profile_create, consent_profile_get, consent_revoke, engagement_respond, envelope_check, playlist_create, playlist_show, playlist_start, session_close, session_open, theme_pack_deliver, theme_pack_show.
- Server.json: primo `~/.local/opt/mesmer/specs/server.json` — exists (contrary to the stale skill), 0.2.0, same provenance; declares env `MESMER_DATA_DIR` (profiles/playlists) and `MESMER_STATE_DIR` (disclosure log; unset = log stays in data dir).
- Mirror: primo `~/.GH/NTRanch/mesmer`, branch main, HEAD `764c7f9` (card regen on top of `e7b1a35` XDG-config commit), clean status, full tree; Cargo.toml version 0.2.0, rmcp =3.8.0, edition 2024. Tests include r1–r6 plus `r7_state_dir.rs` and `apps.rs`.
- Units: `mesmer.socket` enabled + active, ListenStream `%t/mesmer.sock`, SocketMode 0600, Accept=yes; `mesmer@.service` ExecStart `~/.local/opt/mesmer/bin/mesmer`, env MESMER_DATA_DIR=`%h/.local/share/mesmer`, MESMER_STATE_DIR=`%h/.local/state/mesmer`.
- Posture verified against card/tree: consent-gated, disclose-before-deliver fail-closed, pure decide() gate in `src/gate.rs`, revocation total — unchanged contract, restated exactly in SKILL.md spine.
