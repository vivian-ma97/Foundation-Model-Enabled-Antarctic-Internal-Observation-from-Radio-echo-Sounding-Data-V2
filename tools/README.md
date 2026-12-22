[Home](../README.md)  /  [中文导航](../guide/zh.md)

# Maintaining RES-Foundation

The repository has two entry points. GitHub displays the Markdown [home page](../README.md). The [interactive library](../index.html) is a self-contained file with the same catalog, English and Chinese controls, Figure 1 from the manuscript, and a measured radar profile. Open it in a browser after downloading it. Its search and reading notes need no server.

## Where changes belong

| File | Edit here |
|:--|:--|
| [Library](../catalog/library.json) | Paper metadata, chapter membership, data records, project links and bilingual descriptions |
| [Paper directories](../papers/) | Reading notes between the Abstract heading and the end-of-notes marker |
| [Figure 1](../assets/foundation-model-roadmap.png) | The original review figure, also embedded directly in the interactive file |
| [Field profile](../guide/gambit.md) | Measurement details and plotting parameters for 20090109_04_019 |
| [Interface](site.html) | HTML, styles, language strings and interactions |
| [Builder](build.py) | Markdown layout, navigation, reading guide, citation export and page assembly |

## Rebuild

From the repository root, run `python tools/build.py` with Python 3.9 or later. Only the standard library is needed. The builder rewrites navigation and citations around the reading notes, creates the chapter and resource indexes, exports [papers.csv](../catalog/papers.csv) and embeds the current data in the site. Review the Git diff before publishing.

- Choose one primary group per item. The four observation groups `a`, `b`, `c`, `d` correspond to Sections III-A through III-D. Use `m` for shared methods. Additional reading paths belong in `also`.
- For a new paper, assign a unique integer ID and DOI. Copy the metadata structure of an existing record and use a new short filename in its group directory. Enter the review reference number only after checking the manuscript. A zero denotes further reading.
- For a bilingual editorial note use the metadata fields `summary` and `scope` (English first, Chinese second), along with `region`, `regionCN`, `status` and `added`. The builder generates its entire page, so edit the catalog for these entries. The RIS export selects papers whose `added` date matches `checked`.
- For a reading record without those fields, create the paper Markdown file with `## Abstract` and `## Conclusion` headings. Use original notes or excerpts you have permission to distribute. The first build adds navigation and the end-of-notes marker.
- The fields `old` and `originalTitle` preserve source filenames and titles in the [original index](../guide/records.md). Keep these IDs fixed and omit the two fields for new papers.
- For each dataset or project, record the provider, landing page and short descriptions in English and Chinese. Set `paper` to the matching ID only if the source documents the relationship. Otherwise use `null`. A project page may be a preview, and a dataset may require registration.
- After rebuilding, check a source link and each new resource link. Open the interactive file, switch languages, filter by a target and search for one of the new titles. A second build with unchanged inputs should leave the same files.

## Radar profile

The rendered chart and profile coordinates are included. The standard build needs no radar file. To regenerate the plot from the original frame, run `python tools/plot_profile.py /path/to/Data_img_02_20090109_04_019.mat` using NumPy, SciPy and Matplotlib. Then rebuild the site. The file picks are plotted in two-way travel time. No model inference is involved.

## Provenance and publication

The [original index](../guide/records.md) maps 70 source filenames to 67 papers and three alternate records. Markdown links are relative. The interactive site and CSV export use the GitHub repository and branch specified in [library.json](../catalog/library.json). Update these fields and rebuild if the repository moves.

GitHub Pages can serve the root `index.html` when the repository owner chooses to publish that branch and folder. The Markdown library does not require Pages.
