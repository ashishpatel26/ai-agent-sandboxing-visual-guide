# Contributing

Thanks for helping. Corrections matter most: this guide is only useful if it is right.

## Report a mistake

Open a [correction issue](https://github.com/ashishpatel26/ai-agent-sandboxing-visual-guide/issues/new?template=correction.yml) with the topic name, what is wrong, and a source if you have one. If you ran a listing and got a different result, please paste what you saw.

## Suggest a topic

Open a [topic request](https://github.com/ashishpatel26/ai-agent-sandboxing-visual-guide/issues/new?template=topic.yml). A good topic fits on one page and can be explained with one picture.

## Pull requests

You can edit `content/`, `code/`, `diagrams/still/`, `scripts/`, `site/app.js`, `site/style.css`, `index.html` and the written parts of `README.md`.

Please do not edit `parts/`, `images/`, `diagrams/*.svg`, `interview-questions.md`, `site/book.js`, or the topic list and code tables in `README.md`. They are generated, so manual changes would be overwritten.

The example output for each listing lives in `RUNS` in `scripts/animate.py`.

To rebuild the generated files and check every local link, install [uv](https://docs.astral.sh/uv/) and run:

```bash
uv run scripts/build.py
```

By contributing, you agree that your work is shared under [CC BY 4.0](LICENSE).
