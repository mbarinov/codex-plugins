# Crypto Investing Report Output Contract

Use this contract for standalone HTML reports generated from workflow summaries and supplied tables.

## Required Sections

1. Title, timestamp, scope, and source posture.
2. Executive conclusion or research-priority summary.
3. Evidence and freshness table.
4. Main workflow output: ranked candidates, diligence view, tokenomics table, risk register, monitor changes, or memo sections.
5. Key risks, disconfirmers, and missing inputs.
6. Next workflow or data-refresh requests.
7. Appendix tables or support data links.

## HTML Safety

Use local inline CSS only. Do not include external JavaScript, external CSS, remote images, iframe content, or tracker pixels. Escape all user-supplied text, source names, table values, titles, and notes.

## QA

Check that the opening viewport has the conclusion, source posture, and most important caveat. Tables should remain readable on narrow screens, and missing data should be visible rather than hidden in an appendix.

