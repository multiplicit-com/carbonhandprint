---
item_list: countries
wide: true
layout: page
accent: blue
title: Where the Paris Agreement stands
lede: The 2015 Paris Agreement is still the backbone of global climate action. Ten years on, here are the facts on where it stands, updated after COP31 in November 2026.
permalink: /paris-agreement/
description: Where the Paris Agreement stands, country by country, including national climate plans, the US withdrawal and COP31.
---

<p class="jump">On this page: <a href="#the-state-of-play-late-2026">State of play</a> · <a href="#countries">Country by country</a> · <a href="#the-paris-agreement-in-the-news">In the news</a> · <a href="#articles-on-the-paris-agreement">Our articles</a> · <a href="/events/">Climate talks and deadlines</a></p>

## The agreement in one paragraph

Adopted in December 2015, the Paris Agreement commits almost every country to holding warming "well below" 2 °C above pre-industrial levels, and to pursuing efforts to limit it to 1.5 °C. Each country sets its own targets, called nationally determined contributions (NDCs), and is expected to strengthen them every five years. Progress is checked by a "global stocktake".

{% include htimeline.html items=site.data.paris_timeline label="Paris Agreement timeline" %}

For every COP since Paris, and the dates still to come, see [Climate talks and deadlines](/events/).

## The state of play, late 2026

**The plans don't add up yet.** The UN's latest synthesis covers new plans from 154 countries, about 71% of global emissions. Together with current policies elsewhere, they point to global emissions about **6% below 2019 levels by 2035**. Staying near 1.5 °C needs roughly a **60%** cut over the same period. Projected warming by 2100 is 2.1 to 3.2 °C. ([Climate Home News](https://climatechangenews.com/2026/10/27/national-climate-plans-now-promise-half-the-emission-cuts-expected-by-un))

**1.5 °C will be overshot.** It is now widely accepted that warming will pass 1.5 °C, at least temporarily. The debate has moved to how far and for how long, and how quickly temperatures can be brought back down.

**The United States has left.** President Trump signed an order to withdraw on 20 January 2025, and US withdrawal took effect on 27 January 2026. In January 2026 the administration also announced it would leave the UN climate convention (UNFCCC) itself. ([Harvard EELP](https://eelp.law.harvard.edu/tracker/paris-climate-agreement))

**COP31 made progress but no headline deal.** The summit in Antalya, Türkiye (9 to 22 November 2026) became the longest COP on record. Countries agreed decisions on a just transition, adaptation, climate finance and carbon markets, and launched the second global stocktake, which concludes in 2028. But the presidency's overarching "Antalya pact" was rejected by the EU, the UK and climate-vulnerable nations, chiefly because it did not mention fossil fuels. Around 80 countries backed a separate pledge to get 35% of final energy from electricity by 2035. ([UNFCCC](https://unfccc.int/news/cop31-delivers-important-progress-across-negotiations-and-action-agenda-advancing-implementation-but), [Carbon Brief](https://www.carbonbrief.org/cop31-key-outcomes-agreed-at-the-un-climate-talks-in-antalya))

## Country by country {#countries}

Climate news only makes sense with some local context. Each country page sets out where that country stands, using the independent assessments of [Climate Action Tracker](https://climateactiontracker.org/countries/), a research project that rates whether each government's targets and policies fit the Paris goals. Each page also gathers our articles and news for that country. The European Union has its own page, because it makes one joint pledge for its members.

{% include countrygrid.html %}

## The warming in one picture {#xkcd}

One of the clearest pictures of how fast the planet is warming is a comic. Randall Munroe's *Earth Temperature Timeline* runs from the last ice age, about 22,000 years ago, to today, and shows how unusual the recent rise is. It is very tall, so it opens in a scrolling panel.

<details class="xkcd">
<summary>Show the comic</summary>
<div class="xkcd-scroll"><img src="https://imgs.xkcd.com/comics/earth_temperature_timeline.png" alt="xkcd comic 1732, Earth Temperature Timeline: a hand-drawn chart of global average temperature from 20,000 BCE to the present, with notes on human history alongside. The line stays within a narrow band for thousands of years, then shoots up at the very end." loading="lazy" referrerpolicy="no-referrer"></div>
</details>

<p class="credit">Comic by Randall Munroe, <a href="https://xkcd.com/1732/">xkcd.com/1732</a> (2016), used under a <a href="https://xkcd.com/license.html">Creative Commons Attribution-NonCommercial 2.5 licence</a>.</p>

## What it means for the rest of us

Global deals set the direction, but they are delivered by millions of decisions at every level: national energy policy, a council's transport plan, a company's product design, a household's choice of boiler. When the international talks stall, those decisions matter even more. Telling your MP or councillor that you want stronger climate plans is one of the most useful things anyone can do. [Here's why it works](/articles/2026/11/why-telling-your-mp-about-climate-works/).

## Articles on the Paris Agreement

{% assign paris = site.posts | where_exp: "p", "p.tags contains 'paris-agreement'" %}
{% if paris.size > 0 %}
<ul class="postlist">
{% for post in paris %}{% include postitem.html post=post %}
{% endfor %}</ul>
{% else %}
<p class="meta">Articles coming soon.</p>
{% endif %}

## The Paris Agreement in the news

<div class="loadmore" data-step="8" data-years>{% include newscards.html tag="paris-agreement" %}</div>

<p class="meta">Last updated 26 November 2026.</p>

