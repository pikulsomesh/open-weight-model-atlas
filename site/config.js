// Site-wide settings. The only file that may hold identifying links.
// An anonymous deploy (for double-blind review) replaces this file with
// config.anonymous.js; nothing else in site/ names a person, account or repo.
window.ATLAS_CONFIG = {
  anonymous: false,
  // Link shown in the footer ("source code"). Empty string hides it.
  repoUrl: "https://github.com/pikulsomesh/open-weight-model-atlas",
  // Opt-in sharing of browser speed measurements as a prefilled GitHub issue.
  // Empty string hides the button (copy-to-clipboard stays available).
  issueUrl: "https://github.com/pikulsomesh/open-weight-model-atlas/issues/new",
  // Public address of the site, with a trailing slash. The RSS feed needs absolute links;
  // empty string = no feed.
  siteUrl: "https://pikulsomesh.github.io/open-weight-model-atlas/",
  // The paper (arXiv page) behind the atlas. Empty string = "coming soon" on the About page.
  paperUrl: "",
  // Newest snapshot with a permanent DOI, shown on the Data page.
  archive: { snapshot: "2026-12.2", doi: "10.5281/zenodo.25891124" },
  // Citation shown on the Data page.
  citation: { author: "Mohapatra, Somesh", bibAuthor: "Somesh Mohapatra", url: "https://pikulsomesh.github.io/open-weight-model-atlas/" },
};
