---
title: "WeatherNext 3"
category: "projects"
date: 2026-09-06
tags: ["project", "weathernext-3"]
aliases: ["WeatherNext 3"]
---

# WeatherNext 3

WeatherNext 3 is Google's global ensemble weather forecast service for researchers, developers and weather-dependent businesses.

**Development line:** project:weathernext-3 · thread weathernext-3  
**Last event:** 2026-09-06 · 5 dated since 2026-07-29 · **Researched:** 2026-12-11 · confidence: high

## What it is

WeatherNext 3 is Google's operational global ensemble forecast service. Forecast data comes through BigQuery, Earth Engine and Cloud Storage.

It supplies:

- station temperature and dew point
- surface fields
- atmospheric fields
- precipitation
- energy variables

Real-time access is request-gated, the service is experimental, and the model is not open source. Use it for data integration or research, and keep official alerts as the safeguard. For self-hosted inference, use WeatherNext 2.

## Development line

- **2026-07-29 — WeatherNext 3 update.** Google deprecated the WeatherNext Gen and WeatherNext Graph forecast datasets. Active workflows go to WeatherNext 2 or WeatherNext 3.
- **2026-08-31 — WeatherNext 3 update.** Google release notes recorded the WeatherNext 3 v3.0 launch. It brings hourly live-satellite initialization, a 64-member ensemble, and forecast datasets on Cloud Storage, BigQuery and Earth Engine.
- **2026-09-03 — WeatherNext 3 update.** Google announced WeatherNext 3 product integrations and developer access through Google Cloud data services.
- **2026-09-06 — Google's WeatherNext 3 ditches physics simulations and learns weather directly from live satellite data.** Google Research and DeepMind are releasing WeatherNext 3. The model skips traditional physics simulations and learns directly from real-time satellite data. It produces hourly forecasts at up to five-kilometer resolution, five times more detailed than its predecessor. Google says regions in Africa, Latin America and the Asia-Pacific that have lacked accurate forecasts should gain the most.
- **2026-09-06 — Google teaches WeatherNext 3 to build forecasts using fresh satellite imagery.** Google has integrated the model into Search, Gemini and Maps. It uses fresh satellite data to recalculate the weather every hour. Temperature and humidity reach 5 km resolution, five times finer than the previous version. Gains are expected where local meteorological models are weaker: Africa, Latin America and the Asia-Pacific region.
- **2026-09-06 — further detail on this date.**
  - The live-satellite input supplements traditional historical analysis. It does not replace every physics-derived input. Resolution depends on the variable: station-trained temperature and dew point reach about 5 km, gridded surface fields about 10 km, and atmospheric pressure-level fields about 25 km. (2026-09-03) — <https://blog.google/innovation-and-ai/models-and-research/google-deepmind/introducing-weathernext-3/?trk=public_profile__posts-text>
  - Google named the rollout surfaces: Search, the Gemini app, Google Maps, Google Maps Platform Weather API and Google Earth Engine. Developers can also query forecasts in BigQuery or Earth Engine and bulk-download them from Cloud Storage. (2026-09-03) — <https://blog.google/innovation-and-ai/models-and-research/google-deepmind/introducing-weathernext-3/?trk=public_profile__posts-text>
  - Google states that key surface variables can be visualized at 5 km resolution. It says the global picture is roughly five times sharper than WeatherNext 2. (2026-09-03) — <https://blog.google/innovation-and-ai/models-and-research/google-deepmind/introducing-weathernext-3/?trk=public_profile__posts-text>
  - The schedule states that WeatherNext 3 is initialized every hour from live geostationary satellite mosaics and ECMWF analysis. (undated) — <https://developers.google.cn/weathernext/guides/dissemination>
  - The model page lists live geostationary satellite mosaics and ECMWF HRES analysis as the WeatherNext 3 inputs. (undated) — <https://developers.google.com/weathernext/guides/models>

## What changed

2026-07-29 — Google deprecated the WeatherNext Gen and WeatherNext Graph forecast datasets and moved active workflows to WeatherNext 2 or WeatherNext 3.

2026-08-31 — Google release notes listed WeatherNext 3 v3.0. It has hourly initialization, live satellite input, multi-resolution outputs, a 64-member ensemble, and forecast-data delivery through Cloud Storage, BigQuery and Earth Engine.

2026-09-03 — Google announced WeatherNext 3 integrations in Search, Gemini, Maps, Google Maps Platform Weather API and Earth Engine.

## How to use this

1. Request allowlist access with the Google Account or service-account email that will read the real-time operational datasets.
  — <https://developers.google.com/weathernext/guides/access-forecast>
2. Pick the platform by the job: Cloud Storage for full-ensemble or raw data, Earth Engine for geospatial analysis and mapping, BigQuery for SQL joins with business data.
  — <https://developers.google.com/weathernext/guides/access-forecast>
3. Run a platform starter query or notebook, and select the dataset resolution and variables you need. Check the experimental-data terms for real-time forecasts.
  — <https://developers.google.com/weathernext/guides/access-forecast>

## Best practices

- Match the resolution to the variable: 5 km for station temperature and dew point, 10 km for gridded surface fields, 25 km for pressure-level fields.
  — <https://developers.google.com/weathernext/guides/models>
- For accumulated precipitation, sum the WeatherNext 3 one-hour fields. Do not reuse the WeatherNext 2 six-hour aggregation logic.
  — <https://developers.google.com/weathernext/guides/models>
- Do not make WeatherNext 3 the only source for severe-weather decisions. Defer to official meteorological and emergency alerts.
  — <https://developers.google.com/weathernext/guides/models>
- If you need self-hosted inference, choose WeatherNext 2, because WeatherNext 3 is not open source.
  — <https://developers.google.com/weathernext/guides/osmodel>

## Superseded by this

- The WeatherNext Gen and WeatherNext Graph forecast datasets are deprecated for active workflows. Google directs those workflows to WeatherNext 2 or WeatherNext 3.
  — <https://developers.google.com/weathernext/release-notes>
- WeatherNext 2 field naming and six-hour precipitation accumulation do not carry over unchanged to WeatherNext 3 pipelines.
  — <https://developers.google.com/weathernext/guides/models>

## Still unknown

- Google documents allowlist access but does not guarantee approval timing or availability for a specific account.
- The public documentation does not establish that every consumer surface has the same rollout timing or field coverage in every region.

## Sources

| source | title | read |
|---|---|---|
| https://blog.google/innovation-and-ai/models-and-research/google-deepmind/introducing-weathernext-3/?trk=public_profile__posts-text | Introducing WeatherNext 3, our most advanced and accurate global weather AI model | 2026-12-11 |
| https://developers.google.com/weathernext/guides/models | WeatherNext 3 | 2026-12-11 |
| https://developers.google.com/weathernext/guides/access-forecast | Quick start: Accessing WeatherNext forecasts | 2026-12-11 |
| https://developers.google.com/weathernext/guides/osmodel | Open source models | 2026-12-11 |
| https://developers.google.com/weathernext/release-notes | Release notes | 2026-12-11 |
| https://developers.google.com/earth-engine/datasets/catalog/projects_gcp-public-data-weathernext_assets_weathernext_3_0_0_0p05deg?hl=zh-cn | WeatherNext 3 \(0.05°\) | 2026-12-11 |
| https://developers.google.cn/weathernext/guides/dissemination | Dissemination schedule | 2026-12-11 |

## Agent brief {#agent-brief}

- **Subject:** project:weathernext-3, thread weathernext-3, 5 dated events 2026-07-29 → 2026-09-06.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
