# Google Analytics 4 Skills Index (English)

Configure Google Analytics 4 measurement, analyze acquisition and engagement, explore journeys and manage attribution, privacy and integrations.

## Collection

- **[Web and app streams and the measurement ID](./data-streams/SKILL.md)**
  - Match a Google tag to its web destination or register a mobile app with Firebase.
  - `Collection` · `Data streams` · `Add stream` · `Measurement ID`
- **[Enhanced measurement switches and automatic events](./enhanced-measurement/SKILL.md)**
  - Map web interactions to collected events and spot duplicate page views.
  - `Collection` · `Enhanced measurement` · `Settings`
- **[Site search parameters and form interactions](./search-and-forms/SKILL.md)**
  - Capture custom query keys and distinguish form starts, submits and accepted leads.
  - `Collection` · `Enhanced measurement` · `Settings` · `view_search_results` · `form_submit`
- **[Cross-domain measurement and linker checks](./cross-domain/SKILL.md)**
  - Preserve the same visitor and session across tagged domains and trace lost linker parameters.
  - `Collection` · `Configure tag settings` · `Configure your domains` · `_gl`
- **[Unwanted referrals from payment gateways](./unwanted-referrals/SKILL.md)**
  - Keep third-party return hops from replacing a campaign source.
  - `Collection` · `Configure tag settings` · `List unwanted referrals` · `ignore_referrer`
- **[Internal IP rules and permanent data filters](./internal-traffic/SKILL.md)**
  - Test an office network label before excluding incoming events from the property.
  - `Collection` · `Configure tag settings` · `Define internal traffic` · `traffic_type`
- **[Developer traffic and debug exclusions](./developer-traffic/SKILL.md)**
  - Keep DebugView usable while removing debug sessions from production reporting.
  - `Collection` · `Create filter` · `Developer traffic` · `debug_mode`
- **[Session timeout and engaged session timer](./session-timers/SKILL.md)**
  - Separate idle gaps that start new sessions from the time threshold for engagement.
  - `Collection` · `Configure tag settings` · `Adjust session timeout` · `session_start` · `engagement_time_msec`

## Events

- **[Create an event from matching interactions](./create-event/SKILL.md)**
  - Derive a second event from selected page views while retaining the original signal.
  - `Events & Fields` · `Create event` · `Create without code`
- **[Modify event names, parameters and rule order](./modify-event/SKILL.md)**
  - Correct incoming events in place and control which changes later rules receive.
  - `Events & Fields` · `Events` · `Modify event`
- **[Key events and counting methods](./key-events/SKILL.md)**
  - Mark an outcome and decide how repeated occurrences contribute within one session.
  - `Events & Fields` · `Events` · `Recent events / Key events` · `Conversions`
- **[Event, user and item custom dimensions](./custom-dimensions/SKILL.md)**
  - Expose collected parameters and user properties as selectable report fields.
  - `Events & Fields` · `Custom dimensions` · `Create custom dimension` · `form_id` · `items`
- **[Custom metrics and units of measurement](./custom-metrics/SKILL.md)**
  - Aggregate numeric event parameters with consistent units and access restrictions.
  - `Events & Fields` · `Custom metrics` · `Create custom metric`
- **[Calculated metrics and formula fields](./calculated-metrics/SKILL.md)**
  - Build a reusable ratio from existing totals and choose its display unit.
  - `Events & Fields` · `Calculated metrics` · `Create calculated metric` · `Formula`
- **[Custom channel groups and UTM rule order](./channel-groups/SKILL.md)**
  - Classify tagged campaigns with first-match rules and compare historical channel assignments.
  - `Events & Fields` · `Channel groups` · `Create new channel group` · `utm_source` · `utm_medium`

## Reports

- **[Realtime overview and user snapshots](./realtime/SKILL.md)**
  - Check incoming traffic and distinguish a random user snapshot from a selected debug device.
  - `Reports` · `Realtime overview` · `Realtime overview and user snapshots`
- **[User acquisition versus traffic acquisition](./acquisition-scope/SKILL.md)**
  - Choose First user or Session dimensions when a returning visitor changes channels.
  - `Reports` · `Acquisition` · `User acquisition / Traffic acquisition`
- **[Event frequency and page or screen views](./engagement-events/SKILL.md)**
  - Trace repeat activity and isolate an interaction by page path.
  - `Reports` · `Engagement` · `Events / Pages and screens`
- **[Landing pages and session sources](./landing-page/SKILL.md)**
  - Identify entry URLs and evaluate downstream outcomes by channel.
  - `Reports` · `Engagement` · `Landing page`
- **[Content groups in Pages and screens](./content-groups/SKILL.md)**
  - Roll up URLs by section using the built-in content_group parameter.
  - `Reports` · `Pages and screens` · `Content group` · `content_group`
- **[Ecommerce purchases and item quantities](./ecommerce-purchases/SKILL.md)**
  - Separate item views, cart additions, units purchased and transactions.
  - `Reports` · `Monetization` · `Ecommerce purchases`
- **[Retention overview and return cohorts](./retention-overview/SKILL.md)**
  - Read day-based retention curves separately from engagement among returning users.
  - `Reports` · `Retention` · `Retention overview`

## Report Tools

- **[Date ranges and weekday-matched comparisons](./report-dates/SKILL.md)**
  - Choose consecutive periods or match weekdays to avoid mistaking a weekend effect for a trend.
  - `Report Tools` · `Date picker (top right)` · `Compare`
- **[Comparison conditions and saved subsets](./report-comparisons/SKILL.md)**
  - Combine multiple dimension values and compare slices side by side.
  - `Report Tools` · `Add comparison` · `+ Create new`
- **[Detail report dimensions, metrics and charts](./customize-report/SKILL.md)**
  - Change the default dimension, sort order and charts and save a reusable copy.
  - `Report Tools` · `Detail report` · `Customize report (pencil)`
- **[Summary cards and the Reports snapshot](./reports-snapshot/SKILL.md)**
  - Create a card in a detail report and place it on the property’s opening report.
  - `Report Tools` · `Summary cards` · `+ Create new card`
- **[Report Library and published collections](./report-library/SKILL.md)**
  - Place saved reports into topics and restore missing navigation sections.
  - `Report Tools` · `Collections` · `Create new collection`
- **[Report links, PDF, CSV and Google Sheets](./share-export/SKILL.md)**
  - Choose a live report link or a portable copy and account for tabular row limits.
  - `Report Tools` · `Share this report` · `Report links, PDF, CSV and Google Sheets`
- **[Custom insights and anomaly alerts](./custom-insights/SKILL.md)**
  - Evaluate a fixed threshold or an unexpected change and notify property users.
  - `Report Tools` · `Insights` · `View all insights`
- **[Sampling, privacy thresholds and data quality](./data-quality/SKILL.md)**
  - Read the quality indicator and choose a date adjustment that addresses the actual limitation.
  - `Report Tools` · `Open exploration` · `Data quality indicator (upper right)` · `Sampling` · `Thresholding`

## Explore

- **[Free-form tables and tab settings](./free-form/SKILL.md)**
  - Import fields into Variables and arrange a cross-tab with local filters.
  - `Explore` · `Free form` · `Variables / Tab settings`
- **[Free-form charts and breakdowns](./visualizations/SKILL.md)**
  - Switch chart types and remap dimensions, axis metrics and time intervals.
  - `Explore` · `Tab settings` · `Visualization`
- **[Funnel entry rules and ordered steps](./funnel-steps/SKILL.md)**
  - Distinguish open entry, consecutive events and time-limited progression.
  - `Explore` · `Steps` · `Edit`
- **[Trended funnels, elapsed time and next actions](./funnel-diagnostics/SKILL.md)**
  - Locate a drop-off by date and inspect what users did immediately after each step.
  - `Explore` · `Tab settings` · `Visualization`
- **[Forward paths and reverse paths from an ending point](./path-exploration/SKILL.md)**
  - Expand subsequent actions or trace the steps immediately before an outcome.
  - `Explore` · `Path exploration` · `Start over` · `Ending point`
- **[Cohort inclusion and return calculations](./cohort-exploration/SKILL.md)**
  - Compare standard, rolling and cumulative return criteria by acquisition week.
  - `Explore` · `Template gallery` · `Cohort exploration`
- **[User lifetime, acquisition and percentiles](./user-lifetime/SKILL.md)**
  - Compare lifetime value distributions for users active in a selected window.
  - `Explore` · `Template gallery` · `User lifetime`
- **[Data retention for longer explorations](./data-retention/SKILL.md)**
  - Extend eligible event history from two to fourteen months and separate user resets from event expiry.
  - `Explore` · `Data retention` · `Data retention for longer explorations`

## Segments & Audiences

- **[User, session and event segments](./segment-scopes/SKILL.md)**
  - Control which surrounding interactions survive the same condition.
  - `Segments & Audiences` · `Segments` · `Create a new segment`
- **[Sequence segments and audience creation](./sequence-audience/SKILL.md)**
  - Require ordered steps within a time limit and reuse the user rule for ongoing membership.
  - `Segments & Audiences` · `User segment` · `Add sequence`
- **[Segment overlap and exclusive intersections](./segment-overlap/SKILL.md)**
  - Read a Venn diagram and turn an intersecting group into a reusable user segment.
  - `Segments & Audiences` · `Template gallery` · `Segment overlap`
- **[Audience membership and exclusion groups](./audiences/SKILL.md)**
  - Set the condition scope, exclusion policy and duration for a rolling audience.
  - `Segments & Audiences` · `New audience` · `Create a custom audience`
- **[Audience entry and refresh triggers](./audience-triggers/SKILL.md)**
  - Generate an event when a user qualifies and control repeat triggers for existing members.
  - `Segments & Audiences` · `Audience trigger` · `+ Create new`
- **[Predictive audiences and model eligibility](./predictive-audiences/SKILL.md)**
  - Choose an eligible prediction template and diagnose unavailable purchase or churn estimates.
  - `Segments & Audiences` · `Suggested audiences` · `Predictive`

## Ads & Links

- **[Key event attribution paths and touchpoints](./attribution-paths/SKILL.md)**
  - Separate channels that initiate, assist and close paths to a key event.
  - `Advertising & Links` · `Key events` · `Key event attribution paths`
- **[Attribution models and last-click comparison](./attribution-models/SKILL.md)**
  - Compare fractional channel credit with paid and organic last click for one outcome.
  - `Advertising & Links` · `Attribution` · `Attribution models` · `Model comparison`
- **[Reporting attribution and lookback windows](./attribution-settings/SKILL.md)**
  - Control eligible touchpoints and distinguish retroactive model changes from future windows.
  - `Advertising & Links` · `Events` · `Attribution settings`
- **[Google Ads linking and auto-tagging](./google-ads/SKILL.md)**
  - Connect the intended Ads customer and keep campaign identifiers through redirects.
  - `Advertising & Links` · `Google Ads links` · `Google Ads linking and auto-tagging`
- **[Search Console links and report publication](./search-console/SKILL.md)**
  - Match a verified site to one web stream and reveal query and landing-page reports.
  - `Advertising & Links` · `Search Console links` · `Search Console links and report publication`
- **[BigQuery daily and streaming exports](./bigquery-export/SKILL.md)**
  - Choose a dataset location, stream coverage and delivery cadence for raw events.
  - `Advertising & Links` · `BigQuery links` · `events_intraday` · `Streaming`

## Admin

- **[DebugView timeline and parameter inspection](./debugview/SKILL.md)**
  - Isolate one debug device and inspect events, key events and current user properties.
  - `Diagnostics & Admin` · `DebugView` · `debug_mode`
- **[Google signals and regional collection](./google-signals/SKILL.md)**
  - Control regional signals collection and diagnose missing demographics.
  - `Diagnostics & Admin` · `Data collection` · `Google signals data collection`
- **[Blended, observed and device-based reporting](./reporting-identity/SKILL.md)**
  - Compare identity methods and determine whether a privacy threshold still applies.
  - `Diagnostics & Admin` · `Reporting identity` · `User-ID`
- **[Consent mode signals by data stream](./consent-settings/SKILL.md)**
  - Trace missing analytics storage, advertising and personalization signals to their source.
  - `Diagnostics & Admin` · `Consent settings` · `Consent Mode` · `ad_storage`
- **[Data deletion requests and cancellation window](./data-deletion/SKILL.md)**
  - Limit a deletion to specific fields and preview its effect before the grace period closes.
  - `Diagnostics & Admin` · `Data deletion requests` · `Schedule data deletion request`
- **[Account and property roles and data restrictions](./access-management/SKILL.md)**
  - Grant access at the intended level and trace inherited roles or missing financial metrics.
  - `Diagnostics & Admin` · `Account access management / Property access management` · `Account and property roles and data restrictions`
- **[Account and property change history](./change-history/SKILL.md)**
  - Find who changed a setting and inspect its previous and current values.
  - `Diagnostics & Admin` · `Account change history / Property change history` · `Account and property change history`
