# Plan: Employee Engagement Survey Infographic

## Topic
Employee engagement survey results analysis — general topic (not tied to the attrition project).

## Format
Single-page HTML/CSS infographic (self-contained, no build step, web-friendly, matches existing `contact.html` pattern in repo).

## Output file
`engagement_survey_infographic.html`

## Content sections (more in-depth than min/max/mean/median, kept simple)
1. **Overview card** — total responses, response rate, overall engagement score (1–5), engagement band.
2. **Participation by department** — horizontal bar chart of response counts per department (reach/coverage, not just an average).
3. **Statement scores** — ranked horizontal bars of top-3 and bottom-3 survey statements (average agreement 1–5) with score labels.
4. **Sentiment distribution** — diverging stacked bar: Positive / Neutral / Negative share of all responses.
5. **Department × statement heatmap** — grid of average scores by department for 4 key statements, color-coded.
6. **Insights & recommendations** — 3 short takeaways with actions.

## Visual approach
Pure CSS bars (no external charting library), color palette: deep teal primary, amber accent, neutral grays, green/amber/red for sentiment. Responsive single column on mobile, two-column on desktop.

## Verification
Open the HTML file to confirm it renders; check for syntax issues.
