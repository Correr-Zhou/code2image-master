# Typst · Text, illustrations, equations and multipage layout

When a collection of experimental figures needs repeated caption edits, replacement illustrations or extra pages, define the type area, column widths, page numbering and text styles in the `.typ` file. Keep illustrations in separate files and edit text and equations directly in the source document. The inputs include the `.typ` file, the fonts actually used and the referenced local assets.

## Source document and captions

First set the paper size and type area with `#set page("a4", margin: 18mm, numbering: "1")`. For a two-column information block, you can use `#grid(columns: (1fr, 2fr), gutter: 6mm, [Item], [Description])`. Use `figure` for illustrations and their captions in the body text so the figures can be numbered. For example, use `#figure(image("schematic.svg", width: 85%), caption: [Cross section of the apparatus]) <apparatus>` and refer to the figure in the text with `@apparatus`. If you will need to revise the lettering in an illustration, keep the source files used to generate it as well. You can write equations directly in the body text as `$ E = m c^2 $`. [Page layout](https://typst.app/docs/reference/layout/page/) · [Grid](https://typst.app/docs/reference/layout/grid/) · [Figures and captions](https://typst.app/docs/reference/model/figure/)

## Compilation and delivery

1. Prepare the Typst CLI and record the output of `typst --version`. Use `typst fonts` to check the font families specified in the source. You can add fonts supplied with the project at compile time with `--font-path fonts`. If you use additional template packages, you also need to retain their exact versions and keep the package resources available. Font fallback changes text widths, line breaks and pagination. [Text and fonts](https://typst.app/docs/reference/text/text/)
2. `typst compile book.typ book.pdf` outputs the whole document, retaining text and vector elements that scale. For pages that can be enlarged individually on the web, you can use `typst compile book.typ 'page-{p}.svg'`. Page-by-page export preserves the layout. The `.typ` file holds the cross-references, pagination rules and equation source for the whole book. [PDF](https://typst.app/docs/reference/pdf/) · [SVG](https://typst.app/docs/reference/svg/)
3. `typst compile --ppi 200 book.typ 'page-{p}.png'` produces a raster image for each page. The actual paper dimensions and PPI determine the output dimensions of each page. Save the `.typ` file, assets and font declarations separately so you can lay out the pages again or export at another resolution. [PNG](https://typst.app/docs/reference/png/)

