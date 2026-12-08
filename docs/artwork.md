# Artwork

The illustrations were generated with the built-in Codex image generator and exported as WebP for the README and examples.

## [README banner](images/clear-explanation.webp)

> Generate a polished wide horizontal GitHub README banner (landscape ~3:1 composition) for a tool that explains difficult ideas. An editorial still life photographed from a slight overhead angle on warm ivory paper. On the left a small cluster of overlapping cobalt pencil marks and folded note paper; at center three clearly ordered slim blue index cards step forward; on the right one crisp blue block with a single vivid coral dot. Direction of the progression is obvious without arrows. Keep every main object in the middle half of the canvas height so it reads when cropped into a wide banner. Crisp shadows, subtle tactile material, restrained composition, deep ultramarine, coral, and cream. Full-bleed background, high-end educational publishing identity. No letters, words, numbers, logos, gradients, or interface mockups.

## [Fraction bars](images/thirds-and-fourths.webp)

> Create a clean landscape editorial illustration for a GitHub documentation example on a warm ivory paper background. Overhead view of two equal-length horizontal navy paper strips aligned at both ends on a neutral tabletop, one directly above the other. TOP strip has exactly three equal-width sections, separated by exactly two straight partition lines. BOTTOM strip has exactly four equal-width sections separated by exactly three straight partition lines. The leftmost section of each is filled coral and the remainder pale cream with navy outlines. The top coral section extends visibly farther right than the bottom one. Keep both strips straight, clearly separated, fully in frame, and identical in total length and height. Soft paper texture, crisp geometry, large margins. No text, labels, numbers, icons, hands, or other objects.

## Animated diagrams

Each GIF uses a short sequence of labeled frames. It plays once and holds the final frame. The written examples cover the same information.

- [Plain-language explainers](plain-language-explainers.md) · [Entanglement](images/entanglement.gif) and [browser caching](images/browser-cache.gif)
- [Subject guide examples](subject-guide-examples.md) · [Sky colors](images/sky-colors.gif), [class averages](images/class-averages.gif), [DNS lookup](images/dns-lookup.gif), and [Tokyo verb forms](images/tokyo-tense.gif)

To regenerate the GIFs, use Python with [Pillow](https://pillow.readthedocs.io/) 10.1 or later. This dependency is for regenerating artwork.

```sh
python -m pip install Pillow
python scripts/render_examples.py
```
