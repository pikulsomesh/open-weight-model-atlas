# Snapshot DOI (Zenodo)

The paper cites a DOI for snapshot 2026-12. Until it exists, `\snapdoi` in `main.tex` prints a red placeholder.

1. Create a Zenodo personal access token (Zenodo > Applications > Personal access tokens,
   scopes `deposit:write` and `deposit:actions`). Save it as the repository secret `ZENODO_TOKEN`.
2. Run the `release-snapshot` workflow (Actions tab) with the defaults and `zenodo_sandbox` on.
   This is a dry run on sandbox.zenodo.org.
3. Run it again with `zenodo_sandbox` off and `upload_to_zenodo` on. The job summary shows the
   reserved DOI and a link to the draft. The draft holds: snapshot JSON, raw ingest inputs
   (run 48736974820; its artifact expires 2027-03-11, so archive before then), source at
   `cd2fa04`, Croissant record with the DOI, datasheet, raw manifest, offline-rebuild report,
   licenses and SHA-256 checksums.
4. Check the draft on Zenodo and press Publish. Publishing is permanent: files can no longer change.
5. Put the DOI in `\snapdoi` (paper-dmlr/main.tex), in `CITATION.cff` (`doi:`), and in the
   repository Croissant record, then rebuild the PDF.
