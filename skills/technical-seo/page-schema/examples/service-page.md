# Example: a service page (Jim's Roofing, gutter cleaning)

Input: [`tests/fixtures/gutter-cleaning.html`](../tests/fixtures/gutter-cleaning.html). It has the two most common mistakes: a site-wide LocalBusiness block with no `@id` and self-given review stars, and Article schema on a service page.

**Verdict:** service page. Fix the plugin's business block (add `@id`, use RoofingContractor, remove the rating). Remove Article. Add Service + FAQPage. No review markup for the testimonial; no breadcrumbs (none shown).

## This page only
```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Service",
      "@id": "https://jimsroofing.example/gutter-cleaning/#service",
      "name": "Gutter Cleaning",
      "serviceType": "Gutter cleaning",
      "description": "Our team clears gutters and downpipes on single and double storey homes across Melbourne, and sends you before and after photos.",
      "url": "https://jimsroofing.example/gutter-cleaning/",
      "provider": {
        "@id": "https://jimsroofing.example/#business"
      },
      "areaServed": {
        "@type": "City",
        "name": "Melbourne"
      },
      "offers": [
        {
          "@type": "Offer",
          "priceCurrency": "AUD",
          "price": "180",
          "description": "Single storey homes, from"
        },
        {
          "@type": "Offer",
          "priceCurrency": "AUD",
          "price": "260",
          "description": "Double storey homes, from"
        }
      ]
    },
    {
      "@type": "FAQPage",
      "@id": "https://jimsroofing.example/gutter-cleaning/#faq",
      "mainEntity": [
        {
          "@type": "Question",
          "name": "How often should gutters be cleaned?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "Twice a year for most Melbourne homes, more often if you have overhanging trees."
          }
        },
        {
          "@type": "Question",
          "name": "Do I need to be home?",
          "acceptedAnswer": {
            "@type": "Answer",
            "text": "No. We just need access to the yard."
          }
        }
      ]
    }
  ]
}
</script>
```

## The ID card (homepage or site-wide header, once)
```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "RoofingContractor",
      "@id": "https://jimsroofing.example/#business",
      "name": "Jim's Roofing",
      "url": "https://jimsroofing.example/",
      "telephone": "+61 3 9000 0000",
      "address": {
        "@type": "PostalAddress",
        "streetAddress": "12 Smith St",
        "addressLocality": "Melbourne",
        "addressRegion": "VIC",
        "postalCode": "3000",
        "addressCountry": "AU"
      },
      "areaServed": {
        "@type": "City",
        "name": "Melbourne"
      }
    },
    {
      "@type": "WebSite",
      "@id": "https://jimsroofing.example/#website",
      "url": "https://jimsroofing.example/",
      "name": "Jim's Roofing",
      "publisher": {
        "@id": "https://jimsroofing.example/#business"
      }
    }
  ]
}
</script>
```

**Check it:** Schema Markup Validator lists Service, FAQPage, RoofingContractor, WebSite with 0 errors. Rich Results Test shows FAQ for this page and Local business on the homepage; Service doesn't show there, which is normal.
