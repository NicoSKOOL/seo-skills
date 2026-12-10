# Page-type templates

Replace every example value with facts from the page. Drop any field the page doesn't support.
`BIZ` = the business `@id` (homepage URL + `#business`). `PAGE` = this page's canonical URL. `HOME` = the homepage URL.

## Homepage / site-wide ID card
```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "RoofingContractor",
      "@id": "https://jimsroofing.example/#business",
      "name": "Jim's Roofing",
      "url": "https://jimsroofing.example/",
      "logo": "https://jimsroofing.example/logo.png",
      "telephone": "+61 3 9000 0000",
      "address": { "@type": "PostalAddress", "streetAddress": "12 Smith St", "addressLocality": "Melbourne", "addressRegion": "VIC", "postalCode": "3000", "addressCountry": "AU" },
      "areaServed": { "@type": "City", "name": "Melbourne" },
      "sameAs": ["https://www.facebook.com/jimsroofing"]
    },
    {
      "@type": "WebSite",
      "@id": "https://jimsroofing.example/#website",
      "url": "https://jimsroofing.example/",
      "name": "Jim's Roofing",
      "publisher": { "@id": "https://jimsroofing.example/#business" }
    }
  ]
}
```
Service-area business with no public address: leave out `streetAddress`/`postalCode`, keep locality and `areaServed`. Not local (SaaS, online shop): use `Organization`.

## Service page
```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Service",
      "@id": "PAGE#service",
      "name": "Gutter Cleaning",
      "serviceType": "Gutter cleaning",
      "description": "One or two sentences from the page.",
      "url": "PAGE",
      "provider": { "@id": "BIZ" },
      "areaServed": { "@type": "City", "name": "Melbourne" },
      "offers": { "@type": "Offer", "priceCurrency": "AUD", "price": "180", "description": "Single storey, from" }
    }
  ]
}
```
`offers` only if the page shows a price. Several visible prices: an array of Offers.

## Location / suburb page (no office there)
Same as Service page, with `"areaServed": { "@type": "Place", "name": "Brighton, VIC" }` and `name` like "Roofing in Brighton".

## Branch with a real office
```json
{ "@type": "RoofingContractor", "@id": "PAGE#branch", "name": "Jim's Roofing Brighton", "address": { "...": "the real branch address" }, "telephone": "...", "parentOrganization": { "@id": "BIZ" } }
```

## About / team page
```json
{
  "@context": "https://schema.org",
  "@graph": [
    { "@type": "AboutPage", "@id": "PAGE#webpage", "url": "PAGE", "name": "About Jim's Roofing", "about": { "@id": "BIZ" }, "isPartOf": { "@id": "HOME#website" } },
    {
      "@type": "Person",
      "@id": "PAGE#jim",
      "name": "Jim Carter",
      "jobTitle": "Owner and licensed roofer",
      "image": "https://jimsroofing.example/jim.jpg",
      "worksFor": { "@id": "BIZ" },
      "sameAs": ["https://www.linkedin.com/in/jimcarter"]
    }
  ]
}
```
One Person per person shown on the page. Licences or qualifications shown on the page:
```json
"hasCredential": { "@type": "EducationalOccupationalCredential", "name": "VBA registered plumber (roofing)", "credentialCategory": "licence", "identifier": "12345" }
```

## Blog post
```json
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "BlogPosting",
      "@id": "PAGE#article",
      "headline": "How often should you clean your gutters?",
      "datePublished": "2026-10-01",
      "dateModified": "2026-10-15",
      "image": "https://jimsroofing.example/blog/gutters.jpg",
      "mainEntityOfPage": "PAGE",
      "author": { "@id": "https://jimsroofing.example/about/#jim" },
      "publisher": { "@id": "BIZ" }
    }
  ]
}
```
If the author has no Person `@id` yet, use `{ "@type": "Person", "name": "...", "url": "author page" }` and tell the user to add Person schema to the About page.

## Product
```json
{
  "@type": "Product",
  "@id": "PAGE#product",
  "name": "...", "image": "...", "description": "...", "sku": "...",
  "brand": { "@type": "Brand", "name": "..." },
  "offers": { "@type": "Offer", "price": "49.00", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": "PAGE", "seller": { "@id": "BIZ" } }
}
```
`aggregateRating`/`review` only if those reviews are visible on this product page.

## Category / listing page
```json
{ "@type": "CollectionPage", "@id": "PAGE#webpage", "url": "PAGE", "name": "...", "isPartOf": { "@id": "HOME#website" } }
```

## Contact page
```json
{ "@type": "ContactPage", "@id": "PAGE#webpage", "url": "PAGE", "name": "Contact Jim's Roofing", "about": { "@id": "BIZ" }, "isPartOf": { "@id": "HOME#website" } }
```

## Add-ons (add to the page's @graph)
FAQPage, only with the questions and answers visible on the page, word for word:
```json
{ "@type": "FAQPage", "@id": "PAGE#faq", "mainEntity": [
  { "@type": "Question", "name": "Question text", "acceptedAnswer": { "@type": "Answer", "text": "Answer text" } } ] }
```
BreadcrumbList:
```json
{ "@type": "BreadcrumbList", "@id": "PAGE#breadcrumb", "itemListElement": [
  { "@type": "ListItem", "position": 1, "name": "Home", "item": "https://jimsroofing.example/" },
  { "@type": "ListItem", "position": 2, "name": "Gutter Cleaning", "item": "PAGE" } ] }
```
