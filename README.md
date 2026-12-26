# Grounded Variables

**Values your code depends on, each defined by one sentence and kept current from the page that states it.**

A Grounded Variable is a value your code depends on that someone else changes: a tax limit, a VAT rate, the latest Python version, a vendor's newest model, how long a free plan keeps an unused database. You define it by what it means, not by where it sits on a page. [Grounder](https://grounder.dev/variables) finds the page that states it, works out which value your sentence means, and keeps it current, with the line from the page as proof.

This repo is a public catalog of ready-made ones, as JSON, refreshed daily: 401(k) and IRS limits, minimum wages, VAT and interest rates, the latest Python, Go and Rust versions, the current Node.js LTS, the current Anthropic and OpenAI models, and when 17 free plans pause or delete an unused project. To make your own, see [Any page, any value](#any-page-any-value).

Read them as web pages, grouped by topic, at [grounder.dev/constants](https://grounder.dev/constants). One page is built on them: [what happens to your free project when you stop using it](https://grounder.dev/free-plans).

Until December 2026 this repo was called `live-constants`. Old links lead here, and every fact keeps its name.

## One sentence, one value

You write:

> The maximum elective deferral an employee can contribute to a 401(k) plan for the current tax year, in US dollars, not counting catch-up contributions.

The [IRS page](https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-401k-and-profit-sharing-plan-contribution-limits) that answers it states more than a dozen dollar amounts: $17,000 for SIMPLE 401(k) plans, $8,000 and $11,250 in catch-up contributions, a $72,000 overall limit, $19,500 in a worked example from 2020, and the answer. You get one value:

```python
us_401k_elective_deferral_limit = 24500  # USD
```

with the line from the page that says so: *"The limit on employee elective deferrals (for traditional and safe harbor plans) is: $24,500 in 2026, subject to cost-of-living adjustments"*.

When a new limit takes effect, the value follows it. The name and the sentence stay the same, so the code that reads it doesn't change.

## Why not hardcode it, scrape it or ask a chatbot?

- **Hardcode it** and it is right the day you type it and wrong on a day nobody tells you about: a `MAX_401K = 23000` in a payroll script, a `VAT = 0.19` in a checkout, a `model="..."` that was the newest when you wrote it.
- **Scrape it** and you get whatever sits at a position on a page. A redesign breaks the scraper, and it can't tell this year's limit from next year's announced one, or the base limit from the catch-up limit printed next to it.
- **Ask a chatbot** and you can get two answers if you ask twice, and both may be from its training year.
- **Make it a Grounded Variable** and it answers the sentence: one value for every reader, so a redesign that still states the value doesn't break it.

## Any page, any value

A Grounded Variable can be a number, a version, a name, a date, a yes/no or a short sentence, from any page Grounder can read: a competitor's plan price, a vendor's free-tier limit, whether a product is in stock, a company's current CEO. Give the page that states it when you know it. If you don't, describe the value and Grounder looks for the page.

How often that works, in our own test of December 2026: with the page given, 29 of 29 numbers were right, and 16 of 20 sentences were answered, none of them wrong. When Grounder had to find the page, 25 of 30 numbers and 19 of 35 sentences started without help; one of those numbers was wrong, and some of the sentences were only partly right. [Details](https://grounder.dev/variables/docs#reliability).

This catalog takes each fact from its official source because the catalog is a public reference. To keep your own, [declare them on Grounder](https://grounder.dev/variables/docs#declare): private on any plan, or public on a paid one. In the API they are plain variables: `/v1/variables`, `/v/{name}` and the MCP tool `get_variable`.

## The catalog

Every value links to its source. `Changed` is the date the value last changed in this catalog, which started on 2026-12-10.

<!-- facts:start -->
### US tax, payroll and benefits

| Fact | Value | Source | Changed |
|---|---|---|---|
| `us_401k_elective_deferral_limit` | $24,500 | [irs.gov](https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-401k-and-profit-sharing-plan-contribution-limits) | 2026-12-10 |
| `us_ira_contribution_limit` | $7,500 | [irs.gov](https://www.irs.gov/retirement-plans/plan-participant-employee/retirement-topics-ira-contribution-limits) | 2026-12-10 |
| `us_irs_business_mileage_rate` | $0.76 / mile | [irs.gov](https://www.irs.gov/tax-professionals/standard-mileage-rates) | 2026-12-10 |
| `us_social_security_wage_base` | $184,500 | [ssa.gov](https://www.ssa.gov/oact/cola/cbb.html) | 2026-12-10 |
| `us_social_security_cola` | 3.6% | [ssa.gov](https://www.ssa.gov/oact/cola/latestCOLA.html) | 2026-12-10 |
| `us_federal_minimum_wage` | $7.25 / hour | [dol.gov](https://www.dol.gov/agencies/whd/minimum-wage) | 2026-12-10 |
| `us_poverty_guideline_one_person` | $15,960 / year | [aspe.hhs.gov](https://aspe.hhs.gov/topics/poverty-economic-mobility/poverty-guidelines) | 2026-12-10 |

### UK and EU tax and wages

| Fact | Value | Source | Changed |
|---|---|---|---|
| `uk_vat_standard_rate` | 20% | [gov.uk](https://www.gov.uk/vat-rates) | 2026-12-10 |
| `uk_national_living_wage` | £12.71 / hour | [gov.uk](https://www.gov.uk/national-minimum-wage-rates) | 2026-12-10 |
| `uk_income_tax_personal_allowance` | £12,570 | [gov.uk](https://www.gov.uk/income-tax-rates) | 2026-12-10 |
| `germany_vat_standard_rate` | 19% | [europa.eu](https://europa.eu/youreurope/business/taxation/vat/vat-rules-rates/index_en.htm) | 2026-12-10 |
| `france_vat_standard_rate` | 20% | [europa.eu](https://europa.eu/youreurope/business/taxation/vat/vat-rules-rates/index_en.htm) | 2026-12-10 |

### Central bank rates and inflation

| Fact | Value | Source | Changed |
|---|---|---|---|
| `us_fed_funds_target_upper` | 4.25% | [federalreserve.gov](https://www.federalreserve.gov/monetarypolicy/openmarket.htm) | 2026-12-10 |
| `ecb_deposit_facility_rate` | 2.75% | [ecb.europa.eu](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/key_ecb_interest_rates/html/index.en.html) | 2026-12-24 |
| `uk_bank_rate` | 4% | [bankofengland.co.uk](https://www.bankofengland.co.uk/monetary-policy/the-interest-rate-bank-rate) | 2026-12-10 |
| `us_cpi_12_month_change` | 3.7% | [bls.gov](https://www.bls.gov/cpi/) | 2026-12-10 |

### Postage and fees

| Fact | Value | Source | Changed |
|---|---|---|---|
| `us_forever_stamp_price` | $0.82 | [usps.com](https://www.usps.com/business/prices.htm) | 2026-12-10 |

### Software versions

| Fact | Value | Source | Changed |
|---|---|---|---|
| `python_latest_version` | 3.15.3 | [python.org](https://www.python.org/downloads/) | 2026-12-10 |
| `nodejs_lts_version` | v26.15.1 | [nodejs.org](https://nodejs.org/en) | 2026-12-19 |
| `go_latest_version` | 1.27.5 | [go.dev](https://go.dev/dl/) | 2026-12-10 |
| `rust_latest_version` | 1.101.0 | [doc.rust-lang.org](https://doc.rust-lang.org/stable/releases.html) | 2026-12-25 |
| `postgresql_latest_version` | 19.0 | [postgresql.org](https://www.postgresql.org/) | 2026-12-10 |
| `kubernetes_latest_version` | 1.38.0 | [kubernetes.io](https://kubernetes.io/releases/) | 2026-12-18 |
| `ubuntu_latest_lts` | 26.04.1 | [ubuntu.com](https://ubuntu.com/download/server) | 2026-12-10 |

### AI models

| Fact | Value | Source | Changed |
|---|---|---|---|
| `anthropic_latest_opus_model_id` | claude-opus-5-6 | [platform.claude.com](https://platform.claude.com/docs/en/about-claude/models/overview) | 2026-12-23 |
| `openai_flagship_model` | GPT-6.3 Astra | [platform.openai.com](https://platform.openai.com/docs/models) | 2026-12-13 |

### What free plans do when nobody uses them

| Fact | Value | Source | Changed |
|---|---|---|---|
| `neon_free_sleep_minutes` | 5 minutes | [neon.com](https://neon.com/docs/introduction/scale-to-zero) | 2026-12-25 |
| `render_free_web_sleep_minutes` | 15 minutes | [render.com](https://render.com/docs/free) | 2026-12-25 |
| `render_free_postgres_expiry_days` | 30 days | [render.com](https://render.com/docs/free) | 2026-12-25 |
| `render_free_postgres_grace_days` | 14 days | [render.com](https://render.com/docs/free) | 2026-12-25 |
| `codespaces_idle_stop_minutes` | 30 minutes | [docs.github.com](https://docs.github.com/en/codespaces/about-codespaces/understanding-the-codespace-lifecycle) | 2026-12-25 |
| `codespaces_delete_days` | 30 days | [docs.github.com](https://docs.github.com/en/codespaces/setting-your-user-preferences/configuring-automatic-deletion-of-your-codespaces) | 2026-12-25 |
| `streamlit_sleep_hours` | 12 hours | [docs.streamlit.io](https://docs.streamlit.io/deploy/streamlit-community-cloud/manage-your-app) | 2026-12-25 |
| `supabase_free_pause_days` | 7 days | [supabase.com](https://supabase.com/docs/guides/platform/free-project-pausing) | 2026-12-25 |
| `zilliz_free_suspend_days` | 7 days | [docs.zilliz.com](https://docs.zilliz.com/docs/free-and-serverless-clusters) | 2026-12-25 |
| `qdrant_free_suspend_weeks` | 1 week | [qdrant.tech](https://qdrant.tech/documentation/cloud/create-cluster/) | 2026-12-25 |
| `qdrant_free_delete_weeks` | 4 weeks | [qdrant.tech](https://qdrant.tech/documentation/cloud/create-cluster/) | 2026-12-25 |
| `weaviate_free_suspend_days` | 7 days | [docs.weaviate.io](https://docs.weaviate.io/cloud/manage-clusters/create) | 2026-12-25 |
| `weaviate_free_delete_days` | 30 days | [docs.weaviate.io](https://docs.weaviate.io/cloud/manage-clusters/create) | 2026-12-25 |
| `redis_cloud_free_delete_days` | 14 days | [support.redislabs.com](https://support.redislabs.com/hc/en-us/articles/34131767970450-Preventing-Database-Deletion-Due-to-Inactivity-in-Redis-Cloud) | 2026-12-25 |
| `upstash_free_delete_days` | 30 days | [upstash.com](https://upstash.com/docs/redis/help/faq) | 2026-12-25 |
| `mongodb_atlas_free_pause_days` | 30 days | [mongodb.com](https://www.mongodb.com/docs/atlas/pause-terminate-cluster/) | 2026-12-25 |
| `pythonanywhere_free_web_app_expiry_months` | 1 month | [help.pythonanywhere.com](https://help.pythonanywhere.com/pages/FreeAccountsFeatures/) | 2026-12-25 |
| `github_scheduled_workflow_disable_days` | 60 days | [docs.github.com](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/disable-and-enable-workflows) | 2026-12-25 |
| `dropbox_basic_inactive_months` | 12 months | [dropbox.com](https://www.dropbox.com/terms) | 2026-12-25 |
| `google_account_inactive_years` | 2 years | [support.google.com](https://support.google.com/accounts/answer/12418290) | 2026-12-25 |
| `oracle_always_free_idle_days` | 7 days | [docs.oracle.com](https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm) | 2026-12-25 |

Updated 2026-12-26.
<!-- facts:end -->

## Use it

**From this repo, no key.** [`facts.json`](https://raw.githubusercontent.com/rozetyp/grounded-variables/main/facts.json) is rebuilt every day:

```bash
curl -s https://raw.githubusercontent.com/rozetyp/grounded-variables/main/facts.json | jq '.facts.us_401k_elective_deferral_limit.value'
# 24500
```

```python
import json, urllib.request
facts = json.load(urllib.request.urlopen(
    "https://raw.githubusercontent.com/rozetyp/grounded-variables/main/facts.json"))["facts"]
limit = facts["us_401k_elective_deferral_limit"]["value"]   # 24500
```

Besides `value` and `unit`, each fact carries its catalog `area`, its defining sentence (`question`), its `source` page and `quote`, when it was last read (`checked_at`) and last changed (`changed_at`), and `rechecking`, which is true when the latest read was held back and the last confirmed value is shown instead.

**Live, one value at a time.** Every fact here is a public [Grounded Variable](https://grounder.dev/variables), readable with any [free key](https://grounder.dev/#start). A read returns the bare value, and the `X-Variable-Safe: true|false` header tells you whether it is safe to use right now:

```bash
curl -H "Authorization: Bearer $GROUNDER_API_KEY" https://grounder.dev/v/uk_national_living_wage
# 12.71
```

**In an AI agent.** [Connect Grounder over MCP](https://grounder.dev/connect) and the `get_variable` tool reads any of these by name, so an agent quotes the current figure instead of the one it was trained on.

## How a value gets here

- Each fact is read from the page linked in the catalog, every day.
- Each value is the one in effect that day, not one only announced for later.
- A number, version or name is published only when its quote, taken from the fact's own source page, contains it.
- A value that Grounder marks unsafe, that its quote doesn't contain, or that comes from another site is not published. The last confirmed value stays and the fact is marked `rechecking`.
- Every new fact's first value is checked against its source before it is published.
- Every value change is a commit, a line in [CHANGELOG.md](CHANGELOG.md) and a public review issue.

## Request a fact

[Open a request](../../issues/new?template=request-a-fact.yml) with the sentence that defines the value and, if you know it, the page that states it.

## Limits

- Values are read from the linked pages, not reviewed by a tax or legal professional. Nothing here is advice. If a value disagrees with its source, the source is right, and please open an issue.
- `facts.json` is rebuilt once a day and Grounder re-reads each catalog source once a day, so a value can be up to two days behind its page. Variables you declare yourself can be checked more often.

## License

MIT for the scripts and workflow that build the catalog. The facts are public information from the sources linked beside each one.
