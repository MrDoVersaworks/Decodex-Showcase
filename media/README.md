# Media Guide

This repository is designed so product media can be added without manually editing the main README.

## Images

| Folder | Use |
|---|---|
| images/screenshots/ | Genuine screenshots of the extension and product interfaces |
| images/architecture/ | Approved architecture and workflow diagrams |
| images/other/ | Additional product visuals |
| images/video-thumbnails/ | Custom poster images for externally hosted videos |

Use clear filenames such as semantic-viewport-typescript.png. The README gallery is refreshed automatically after media is pushed.

## Videos

| Folder | Use |
|---|---|
| videos/product-demo/ | Product walkthroughs |
| videos/technical-demo/ | Engine and technical demonstrations |
| videos/other/ | Founder introduction or other approved recordings |

Supported direct upload formats are MP4, WEBM and MOV. The automation extracts a representative frame from each video, adds a Decodex branded title treatment, and uses it as a clickable thumbnail in the README. Generated posters are stored separately in the repository assets folder. You can replace an automatically generated poster by uploading a custom JPG with the same base filename into images/video-thumbnails/. Custom posters are included automatically when uploaded.

For large videos, use Google Drive or another stable host. Add external links to videos/EXTERNAL_VIDEO_LINKS.md and provide a custom poster image in images/video-thumbnails/. Set the video permission to the intended audience and test the link while signed out.

## Media quality and privacy

Only upload genuine current product captures. Do not make a mockup look like a live feature. Remove personal information, customer data, tokens, API keys, private URLs and sensitive system details before uploading.

GitHub is not intended to be the primary host for large video files. Prefer external hosting for larger recordings.
