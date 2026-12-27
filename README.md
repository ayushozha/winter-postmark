# Postmark

Trace a letter through three durable Dapr activities, then test what a different wish or score would change.

[Open Postmark](https://winterlabs.srv1165436.hstgr.cloud/postmark/) · [Watch the 58-second film](https://winterlabs.srv1165436.hstgr.cloud/postmark/watch.html) · [Read the project notes](projects/postmark/README.md)

[![Postmark film poster](projects/postmark/poster.jpg)](https://winterlabs.srv1165436.hstgr.cloud/postmark/watch.html)

Built for [Advent of Workflow 2026](https://www.diagrid.io/advent-of-workflow). OpenAI Codex developed the project and tests at Ayush Ojha’s request. See the [full credits and limitations](projects/postmark/README.md) for the methods, data and tools used.

## Run locally

Use Node.js 22 or newer and Python 3.12 from the repository root. The browser build uses Node's built-in modules.

```sh
npm test
npm run build
npm start
```

Open [the local app](http://127.0.0.1:8090/postmark/). The server binds to loopback. The film streams from Winter Labs.

## Browser checks

In a Python virtual environment, run these commands after the build. The test starts its own server for desktop and mobile checks.

```sh
python -m pip install -r test/requirements.txt
python -m playwright install chromium
python test/flows.py postmark
```

To test the hosted app and film playback, run `python test/flows.py postmark --url https://winterlabs.srv1165436.hstgr.cloud --video`.

## Source and film

The [application source](projects/postmark/) matches the [deployed project snapshot](https://github.com/ayushozha/winter-labs-2026/tree/dc8cd0cb1a2cd9a7dda6793947e6dfe804b2ee85/projects/postmark/) byte for byte. The per-project build and test runner are adapted for this repository.

The [Motion Studio composition](https://github.com/ayushozha/winter-labs-2026/tree/dc8cd0cb1a2cd9a7dda6793947e6dfe804b2ee85/motion/postmark) includes the creative brief and render checks. [Download the MP4](https://winterlabs.srv1165436.hstgr.cloud/films/postmark.mp4) or read the [captions](projects/postmark/captions.vtt). The film’s SHA-256 digest is `a798226c260917a6614c94cbe00145eb1645d55a0c70b1dad8466d3b86b559d2`.
