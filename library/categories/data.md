# Data and analytics

Reports, dashboards, imports, pipelines, metrics and reconciliation.

## Research

Pin down one wrong cell, chart, date range, filter and expected total. Translate the metric into unit, row grain, population, window, time zone and rounding rule. Trace the visible label through the semantic model, query or notebook to source columns, joins and refresh jobs. Identify the first stage where observed keys or totals diverge.

- “Our numbers doubled” may be join fan-out, duplicate ingestion or an aggregate summed at the wrong grain. Compare row counts, distinct business keys and subtotals before and after each join. Two different purchases can have the same amount.
- “The end of the month is off” needs event time versus processing time, inclusive boundaries and late data. Compare a boundary row before and after time-zone conversion.
- “The sheet looks stale” may be a failed partition, cached result or filter. Compare source freshness, job watermark and view refresh.

For a new report identify a trusted worked example and output format. Favor the existing SQL, dataframe or BI stack. Preserve the user's local-only requirements.

## Advice

Suggest a targeted correction to the first divergent stage and explain the impact on downstream reports, historical comparability and whether backfill is required. Distinguish fixing ingestion from redefining a metric. Avoid blanket deduplication and production reprocessing in a diagnostic prompt.

Propose a tiny fixture with independently computed totals. For example, two distinct orders of 10 each still sum to 20 when one has two tags. Check a missing value, a row exactly at the agreed window boundary and repeat ingestion. Assert expected values and counts by group as well as overall, with a second run from a clean state.
