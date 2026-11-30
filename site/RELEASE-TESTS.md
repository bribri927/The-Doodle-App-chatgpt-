# V2.5 homepage polish — release checks

- 500 distinct catalog IDs and artwork SHA-256 hashes; 500 artwork PNGs and 500 thumbnail PNGs verified by Pillow. Artwork dimensions match catalog.
- Artwork and catalog retained unchanged from the 500-page release candidate.
- Inline JavaScript passed Node syntax check.
- Homepage: grade-band shortcuts, grouped collection cards, unified legacy gaming/anime/street-art filters, A–Z alphabetical sort, dynamic collection counts, low-resolution labels, larger artwork cards.
- Browser navigation failed with ERR_BLOCKED_BY_ADMINISTRATOR; alternate in-memory browser test timed out. Visual rendering, user interactions, printing and downloads have not been certified. Test on Windows before publishing.
- Physical print proofing and educational review remain pending. Mixed native resolutions retained.

## Windows acceptance checklist
1. Extract ZIP. Open index.html in Edge or Chrome with its sibling folders intact.
2. Confirm 500 count, brand banner and grade cards. Choose Alphabet Street Art: 26 results in A–Z order.
3. Browse Gaming, Anime & Manga, Off the Wall and Mindful Moments; confirm results and preview images.
4. Search wheelchair basketball; preview, favorite, download PNG; visit Favorites.
5. Browse holiday directory and Christmas; verify grade and complexity filters.
6. Print a portrait and landscape page; choose Save as PDF in print dialog; check margins and image clarity.
7. Only then copy website files into a cloned repository, commit and push. Preserve .git and existing workflow files. Check Pages deployment configuration first.
