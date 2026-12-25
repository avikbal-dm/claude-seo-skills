# Growth Operating System v1.1.1

A small correction release. It brings 2 more skills in line with current search guidance.

## Changed

- `structured-data-engine`: no longer recommends FAQ markup to win a search feature. Google stopped showing FAQ rich results on 7 May 2026 and no longer shows HowTo results. FAQPage schema is now described as valid but optional.
- `cited-framework`: the Technical Foundation audit no longer counts a missing llms.txt as a gap, because Google says its Search does not use the file. It now checks that key pages are indexed in Google and Bing.

## Sources

- [Google to no longer support FAQ rich results](https://searchengineland.com/google-to-no-longer-support-faq-rich-results-476957), Search Engine Land
- [Changes to HowTo and FAQ rich results](https://developers.google.com/search/blog/2023/08/howto-faq-changes), Google Search Central
- [Optimizing for generative AI features](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), Google Search Central

## Unchanged

The other 11 modules are the same as in v1.1.0.
