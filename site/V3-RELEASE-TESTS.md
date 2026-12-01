# The Doodle Factory V3.0 — release candidate

## Verified during integration
- 500 original coloring catalog entries and corresponding artwork and thumbnails preserved.
- 320 unique activity IDs, 320 distinct worksheet PDF hashes, 320 teacher PDFs, 320 previews and 320 two-page print packets.
- 80 activities per grade band; 24 per original collection and 8 per new collection.
- Eight historical Secret Codes IDs normalized without changing original PDF content.
- All 640 source PDFs opened and rendered; US Letter dimensions verified; all 320 two-page packets generated.
- JavaScript syntax checked.
- Isolated Chromium DOM test with embedded local assets: homepage, 20 collection tiles, Activity Lab result count, grade filtering, collection filtering, worksheet preview, PDF link paths, search and pagination passed without JavaScript exceptions. Screenshot inspected. This was not a live-server or GitHub Pages test.

## Test in Codespaces before merging
1. Extract the release archive into a NEW preview folder; do not overwrite the current production site yet.
2. Run `python3 -m http.server 8000 --directory v3-preview` and open the forwarded private port.
3. Verify homepage shows 820 resources; grade links show corresponding results; Activity Lab shows 320 activities.
4. Test search across both studios and filter by grade and collection. Check all 20 categories.
5. Open a coloring preview; check that its existing print/download settings still work.
6. Open an activity, its separate solution and its combined two-page packet. Test printing and downloading from the browser PDF viewer.
7. Save an activity and a coloring page to favorites, refresh, and verify both appear in the factory favorites. Check recently viewed.
8. Check mobile layout and keyboard navigation.
9. Review the quality and age suitability of the worksheets, especially visual puzzles and older-grade difficulty. Physical print testing and independent puzzle-content verification remain pending.
10. Publish only after approval. Preserve the previous main commit as rollback. The existing workflow deploys the `site/` directory, so replace it on a separate branch and commit only extracted files (not the ZIP).

No changes have been made to the live repository in this integration turn.

## Incremental update package
The V3 update ZIP is an overlay for the published V2.5 `site/` directory. It intentionally excludes the unchanged coloring artwork, thumbnails, brand assets and catalog. In Codespaces, copy the existing `site/` into `v3-preview/`, then unzip the overlay into `v3-preview/` with overwrite enabled. Do not extract the overlay into an empty folder. The root index becomes the Factory homepage, and the existing coloring experience moves to `coloring.html`.
