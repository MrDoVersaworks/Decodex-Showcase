# Media upload guide

Upload assets into the folders below. The repository workflow automatically refreshes the media sections in the root README when files are added or changed.

## Images

- `images/screenshots/` — genuine product screenshots.
- `images/architecture/` — approved, high-level diagrams.
- `images/other/` — other approved product visuals.

Supported formats: PNG, JPG/JPEG, WEBP and GIF. Images in these folders are displayed in the root README gallery automatically.

## Videos

- `videos/product-demo/` — end-user product walkthroughs.
- `videos/technical-demo/` — demonstrations of the engine or technical behaviour.
- `videos/other/` — other approved video material.

Supported formats: MP4, WEBM and MOV. Videos are automatically added as clickable links in the root README. GitHub is not a video-hosting service; keep repository videos small (ideally below 50 MB). For larger recordings, host them on Google Drive or retain the LinkedIn post and add the share link to `videos/EXTERNAL_VIDEO_LINKS.md`.

For Drive links, ensure access is set to the intended audience (for example, anyone with the link can view) and test the link in a signed-out/private browser window before adding it.

## Before uploading

1. Use real product captures; do not create mock screenshots that imply unfinished functionality is live.
2. Remove personal data, customer information, API keys, tokens, email addresses and other secrets.
3. Do not upload source code, database exports, logs containing sensitive data, or security-sensitive architecture.
4. Use descriptive filenames, e.g. `extension-semantic-view.png` or `typescript-translation-walkthrough.mp4`.
5. Add only material approved for public viewing.
